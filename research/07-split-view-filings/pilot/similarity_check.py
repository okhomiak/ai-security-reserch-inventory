"""Does the hidden Inline XBRL header move a year-on-year text similarity score?

A toy check on consecutive annual reports from one issuer. Machine view: every text node. Reader view: the
same document with the ix:header block removed, which is all that was hidden in these files.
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


def words(text: str) -> list[str]:
    return re.findall(r"[a-z0-9]+", text.lower())


def views(path: Path) -> tuple[list[str], list[str]]:
    soup = BeautifulSoup(path.read_text(encoding="utf-8", errors="replace"), "lxml")
    machine = words(soup.get_text(" "))
    for header in soup.find_all("ix:header"):
        header.decompose()
    reader = words(soup.get_text(" "))
    return machine, reader


def cosine(a: list[str], b: list[str]) -> float:
    ca, cb = Counter(a), Counter(b)
    dot = sum(ca[w] * cb[w] for w in ca.keys() & cb.keys())
    return dot / (math.sqrt(sum(v * v for v in ca.values())) * math.sqrt(sum(v * v for v in cb.values())))


def jaccard(a: list[str], b: list[str]) -> float:
    sa, sb = set(a), set(b)
    return len(sa & sb) / len(sa | sb)


def main() -> None:
    paths = [Path(p) for p in sys.argv[1:]]
    docs = [(p.name, *views(p)) for p in paths]
    print("| Pair | Words, machine view | Words, reader view | Cosine, machine | Cosine, reader | Jaccard, machine | Jaccard, reader |")
    print("|---|---|---|---|---|---|---|")
    for (n1, m1, r1), (n2, m2, r2) in zip(docs, docs[1:]):
        print(
            f"| {n1} to {n2} | {len(m2):,} | {len(r2):,} | {cosine(m1, m2):.4f} | {cosine(r1, r2):.4f} "
            f"| {jaccard(m1, m2):.4f} | {jaccard(r1, r2):.4f} |"
        )


if __name__ == "__main__":
    main()
