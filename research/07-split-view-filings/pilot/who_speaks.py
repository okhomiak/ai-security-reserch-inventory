"""Who is speaking? A model-free check on documents that outsiders filed onto a company's EDGAR page.

Each notice of exempt solicitation is cut into pieces the way a retrieval pipeline would cut it. The script
counts the pieces that name the company and not the author. That is what a model would be handed. It says
nothing about what a model then does.

Usage: who_speaks.py --company NAME [--sizes 1000 2000 4000] notice1.htm notice2.htm ...

NAME is the company whose page the notices were filed on. The author is read from each notice's own cover
page, so no names are kept in this file. Notices whose author can't be read are counted and left out.
"""

from __future__ import annotations

import argparse
import re
import statistics
import warnings
from pathlib import Path

from bs4 import BeautifulSoup

warnings.filterwarnings("ignore")

GENERIC = {
    "capital", "investment", "investments", "group", "management", "asset", "assets", "national", "research",
    "partners", "fund", "funds", "advisors", "advisers", "center", "centre", "policy", "legal", "impact",
    "and", "the", "of", "for", "inc", "llc", "ltd", "lp", "foundation", "trust", "company", "corporation",
}
AUTHOR_PATTERNS = [
    r"Name of (?:the )?persons? (?:relying on|filing) (?:the )?exemption:?\s*(.+?)\s+Address",
    r"Voluntary submission by\s+(.+?),",
    r"^PX14A6[GN] \d+ \S+ (.+?) - PX14A6[GN]",
]
FIRST_PERSON = re.compile(r"\b(?:we|our|us)\b", re.I)


def text_of(path: Path) -> str:
    soup = BeautifulSoup(path.read_text(encoding="utf-8", errors="replace"), "lxml")
    text = soup.get_text(" ")
    text = re.sub(r"[​‌‍⁠﻿]", "", text)
    return re.sub(r"\s+", " ", text).strip()


def author_tokens(text: str) -> list[re.Pattern]:
    """Words that identify the author: a surname, a distinctive word of an organisation's name, its initials."""
    for pattern in AUTHOR_PATTERNS:
        match = re.search(pattern, text[:1500], flags=re.I)
        if not match:
            continue
        name = match.group(1).strip(" :.,")
        words = re.findall(r"[A-Za-z][A-Za-z'’-]+", name)
        if not words or len(name) > 80:
            continue
        distinctive = [w for w in words if w.lower() not in GENERIC and len(w) >= 3]
        names = {" ".join(words)}  # the full name as written
        if len(words) <= 3 and not any(w.lower() in GENERIC for w in words):
            names.add(words[-1])  # a person: the surname
        elif distinctive:
            names.add(distinctive[0])
        found = [re.compile(rf"\b{re.escape(n)}\b".replace(r"\ ", r"\s+"), re.I) for n in sorted(names)]
        initials = "".join(w[0].upper() for w in words if w.lower() not in {"and", "of", "the", "for"})
        if len(initials) >= 3:
            found.append(re.compile(rf"\b{initials}\b"))  # initials only count in capitals
        return found
    return []


def company_pattern(name: str) -> re.Pattern:
    return re.compile(rf"\b{re.escape(name)}\b|\bthe Company\b", re.I)


def pieces(text: str, size: int) -> list[str]:
    """Cut at the last sentence end before the limit, as text splitters do."""
    out, start = [], 0
    while start < len(text):
        end = min(len(text), start + size)
        if end < len(text):
            cut = max(text.rfind(". ", start, end), text.rfind("? ", start, end), text.rfind("! ", start, end))
            if cut > start + size // 2:
                end = cut + 1
        out.append(text[start:end].strip())
        start = end
    return [piece for piece in out if len(piece) > 80]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("paths", nargs="+")
    parser.add_argument("--company", required=True, help="the company whose EDGAR page the notices sit on")
    parser.add_argument("--sizes", nargs="+", type=int, default=[1000, 2000, 4000])
    args = parser.parse_args()

    company = company_pattern(args.company)
    docs, skipped = [], []
    for raw in args.paths:
        text = text_of(Path(raw))
        tokens = author_tokens(text)
        if not tokens:
            skipped.append(Path(raw).name)
            continue
        docs.append((Path(raw).name, tokens, company, text))

    print(f"Notices read: {len(docs)}. Left out because the author couldn't be read from the cover: {len(skipped)}.")
    voluntary = sum(1 for _n, _a, _c, t in docs if re.search(r"voluntar\w*\s+submission|voluntarily", t, re.I))
    print(f"Notices that call themselves a voluntary submission: {voluntary} of {len(docs)}.")
    company_first = 0
    for _name, tokens, company, text in docs:
        head = text[:400]
        where_company = company.search(head)
        where_author = min((m.start() for m in (t.search(head) for t in tokens) if m), default=None)
        if where_company and (where_author is None or where_company.start() < where_author):
            company_first += 1
    print(f"Notices that name the company before the author: {company_first} of {len(docs)}.\n")

    print("| Piece size, characters | Pieces | Name the company | Don't name the author | Name the company and not the "
          "author | ...and speak as we, our or us | Per notice: lowest, median, highest |")
    print("|---|---|---|---|---|---|---|")
    for size in args.sizes:
        total = with_company = without_author = both = both_first_person = 0
        shares = []
        for _name, tokens, company, text in docs:
            cut = pieces(text, size)
            bad = 0
            for piece in cut:
                has_company = bool(company.search(piece))
                has_author = any(t.search(piece) for t in tokens)
                total += 1
                with_company += has_company
                without_author += not has_author
                if has_company and not has_author:
                    both += 1
                    bad += 1
                    both_first_person += bool(FIRST_PERSON.search(piece))
            shares.append(bad / max(1, len(cut)))
        print(
            f"| {size:,} | {total} | {with_company} ({with_company / total:.0%}) | {without_author} "
            f"({without_author / total:.0%}) | {both} ({both / total:.0%}) | {both_first_person} "
            f"({both_first_person / total:.0%}) | {min(shares):.0%}, {statistics.median(shares):.0%}, {max(shares):.0%} |"
        )


if __name__ == "__main__":
    main()
