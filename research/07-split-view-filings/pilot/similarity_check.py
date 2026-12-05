"""Does the hidden Inline XBRL header move a year-on-year text similarity score?

A toy check on consecutive annual reports from one issuer. Machine view: every text node. Reader view: the
same document with the ix:header block removed, which is all that was hidden in these files.

The answer depends on what counts as a word, so the check runs four ways. The first is what the pilot ran
before review. The other three were added after the independent review of 30 Nov 2026 (see ../critique.md).
"""

from __future__ import annotations

import math
import re
import sys
import warnings
from collections import Counter
from pathlib import Path

from bs4 import BeautifulSoup

warnings.filterwarnings("ignore")


def letters_and_digits(text: str) -> list[str]:
    return re.findall(r"[a-z0-9]+", text.lower())


def letters_only(text: str) -> list[str]:
    return re.findall(r"[a-z]+", text.lower())


def standalone_words(text: str) -> list[str]:
    """Runs of two or more letters that touch no digit, colon, hyphen, slash or underscore: ordinary words."""
    return re.findall(r"(?<![\w:\-/])[a-z]{2,}(?![\w:\-/])", text.lower())


def views(path: Path) -> tuple[str, str, str]:
    soup = BeautifulSoup(path.read_text(encoding="utf-8", errors="replace"), "lxml")
    machine = soup.get_text(" ")
    header = " ".join(h.get_text(" ") for h in soup.find_all("ix:header"))
    for node in soup.find_all("ix:header"):
        node.decompose()
    return machine, soup.get_text(" "), header


def cosine(a: list[str], b: list[str], log_scaled: bool = False) -> float:
    ca, cb = Counter(a), Counter(b)
    if log_scaled:
        ca = {w: 1 + math.log(c) for w, c in ca.items()}
        cb = {w: 1 + math.log(c) for w, c in cb.items()}
    dot = sum(ca[w] * cb[w] for w in ca.keys() & cb.keys())
    return dot / (math.sqrt(sum(v * v for v in ca.values())) * math.sqrt(sum(v * v for v in cb.values())))


def jaccard(a: list[str], b: list[str]) -> float:
    sa, sb = set(a), set(b)
    return len(sa & sb) / len(sa | sb)


RULES = [
    ("Letters and digits, raw counts", letters_and_digits, False),
    ("Letters only, raw counts", letters_only, False),
    ("Standalone words, raw counts", standalone_words, False),
    ("Letters and digits, log-scaled counts", letters_and_digits, True),
]


def main() -> None:
    paths = [Path(p) for p in sys.argv[1:]]
    docs = [(p.name, *views(p)) for p in paths]
    pairs = list(zip(docs, docs[1:]))

    print("### Change score, 1 minus cosine, by what counts as a word\n")
    print("| Pair | " + " | ".join(f"{label}: with header, without, ratio" for label, _t, _l in RULES) + " |")
    print("|---|" + "---|" * len(RULES))
    for (n1, m1, r1, _h1), (n2, m2, r2, _h2) in pairs:
        cells = []
        for _label, tokens, log_scaled in RULES:
            with_header = 1 - cosine(tokens(m1), tokens(m2), log_scaled)
            without = 1 - cosine(tokens(r1), tokens(r2), log_scaled)
            cells.append(f"{with_header:.4f}, {without:.4f}, {with_header / without:.2f}")
        print(f"| {n1} to {n2} | " + " | ".join(cells) + " |")

    print("\n### Set overlap (Jaccard) on letters and digits\n")
    print("| Pair | With header | Without |")
    print("|---|---|---|")
    for (n1, m1, r1, _h1), (n2, m2, r2, _h2) in pairs:
        print(
            f"| {n1} to {n2} | {jaccard(letters_and_digits(m1), letters_and_digits(m2)):.4f} "
            f"| {jaccard(letters_and_digits(r1), letters_and_digits(r2)):.4f} |"
        )

    print("\n### What the header is made of\n")
    print("| Document | Header tokens | Digit-only tokens | Standalone words | Most common tokens |")
    print("|---|---|---|---|---|")
    for name, _machine, _reader, header in docs:
        tokens = letters_and_digits(header)
        if not tokens:
            print(f"| {name} | 0 | none | none | none |")
            continue
        digits = sum(1 for t in tokens if t.isdigit())
        top = ", ".join(f"{t} ({c})" for t, c in Counter(tokens).most_common(6))
        print(f"| {name} | {len(tokens):,} | {digits / len(tokens):.0%} | {len(standalone_words(header)):,} | {top} |")

    print("\n### The token that moves the first score most, per pair\n")
    print("| Pair | Token | Share of the squared distance | Count before | Count after |")
    print("|---|---|---|---|---|")
    for (n1, m1, _r1, _h1), (n2, m2, _r2, _h2) in pairs:
        ca, cb = Counter(letters_and_digits(m1)), Counter(letters_and_digits(m2))
        na, nb = math.sqrt(sum(v * v for v in ca.values())), math.sqrt(sum(v * v for v in cb.values()))
        parts = {w: (ca[w] / na - cb[w] / nb) ** 2 for w in ca.keys() | cb.keys()}
        token = max(parts, key=parts.get)
        print(f"| {n1} to {n2} | {token} | {parts[token] / sum(parts.values()):.0%} | {ca[token]} | {cb[token]} |")


if __name__ == "__main__":
    main()
