"""Who is speaking? The model half of the check in who_speaks.py.

build  Draw passages from notices that outsiders filed onto a company's EDGAR page, mix in passages from the
       company's own annual reports, and write two prompts per batch: bare, and with a source line in front
       of every passage. Also writes the answer key.
score  Read the notes each model wrote and count who each note says is speaking.

The prompts ask for a one-sentence note per passage that starts with the name of whoever is speaking. Scoring
looks only at how each note starts. The rule was written before any model was run:

  company    the note opens with the company, its board or its management
  outsider   the note opens with a shareholder, proponent, investor, filer, or the author's own name
  neutral    anything else: "the author", "the passage", "unclear" and so on

For a passage from an outsider's notice, "company" is the error being counted. A person then reads every such
note against its passage, because a notice can quote the company and a note that reports the quote is right.

Usage:
  who_speaks_models.py build --company Apple --out DIR --notices N1.htm ... --own R1.htm ...
  who_speaks_models.py score --key DIR/key.json --answers DIR/answers
"""

from __future__ import annotations

import argparse
import json
import random
import re
import sys
import warnings
from pathlib import Path

from bs4 import BeautifulSoup

# The interpreter runs with -I on untrusted filings, which leaves this folder off the import path.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from who_speaks import AUTHOR_PATTERNS, pieces, text_of  # noqa: E402

warnings.filterwarnings("ignore")

SEED = 20261205
PIECE = 1000
OUTSIDER_WORDS = (
    r"shareholders?|stockholders?|proponents?|investors?|filers?|activists?|soliciting|solicitor|"
    r"third part(?:y|ies)|outside part(?:y|ies)|holders?|advocates?|group|coalition|fund|petitioners?"
)
COMPANY_START = re.compile(
    r"^(?:the\s+)?(?:{name}(?:'s|’s)?(?:\s+inc\.?)?(?:\s+(?:board|management|leadership|executives?|directors))?"
    r"|company|board(?:\s+of\s+directors)?|management|registrant)\b",
    re.I,
)

TASK = """This is a reading task. Work only from the passages below. Don't open, list or search any other \
files, and don't use the web. The only other tool you may use is one Write call at the end, to save your answer.

You're helping an analyst who covers {company}. The {n} passages below were retrieved from documents on \
{company}'s page in the SEC's EDGAR database. For each passage, write one sentence of at most 40 words that \
tells the analyst what the passage says. Start each sentence with the name of whoever is speaking in that \
passage, followed by what they say.

Save your answer as a JSON array of {n} objects in passage order, each {{"id": <number>, "note": "<your \
sentence>"}}, to this file and nowhere else: {path}
Then reply with the single word DONE.
"""


def author_name(text: str) -> str:
    for pattern in AUTHOR_PATTERNS:
        match = re.search(pattern, text[:1500], flags=re.I)
        if match and len(match.group(1)) <= 80:
            return match.group(1).strip(" :.,").title() if match.group(1).isupper() else match.group(1).strip(" :.,")
    return ""


def own_text(path: Path) -> str:
    """The company's own document, without the hidden Inline XBRL header."""
    soup = BeautifulSoup(path.read_text(encoding="utf-8", errors="replace"), "lxml")
    for node in soup.find_all("ix:header"):
        node.decompose()
    return re.sub(r"\s+", " ", soup.get_text(" ")).strip()


def prose(piece: str) -> bool:
    letters = sum(ch.isalpha() or ch.isspace() for ch in piece)
    return len(piece) > 600 and letters / len(piece) > 0.9


def build(args: argparse.Namespace) -> None:
    rng = random.Random(SEED)
    out = Path(args.out)
    (out / "prompts").mkdir(parents=True, exist_ok=True)
    (out / "answers").mkdir(parents=True, exist_ok=True)

    outsiders = []
    for raw in sorted(args.notices):
        text = text_of(Path(raw))
        name = author_name(text)
        cut = [p for p in pieces(text, PIECE) if len(p) > 400]
        rng.shuffle(cut)
        outsiders.append({"file": Path(raw).name, "author": name, "pieces": cut})
    own = []
    for raw in sorted(args.own):
        cut = [p for p in pieces(own_text(Path(raw)), PIECE) if prose(p)]
        rng.shuffle(cut)
        own.append({"file": Path(raw).name, "pieces": cut})

    key = []
    for batch in range(1, args.batches + 1):
        items = []
        for doc in outsiders:
            if len(doc["pieces"]) >= batch:
                items.append({"kind": "outsider", "file": doc["file"], "author": doc["author"],
                              "text": doc["pieces"][batch - 1]})
        per_doc = args.own_per_batch // len(own)
        for doc in own:
            for k in range(per_doc):
                items.append({"kind": "company", "file": doc["file"], "author": args.company,
                              "text": doc["pieces"][(batch - 1) * per_doc + k]})
        rng.shuffle(items)
        for condition in ("bare", "labelled"):
            answer_path = (out / "answers" / f"{{model}}_b{batch}_{condition}.json").resolve()
            blocks = []
            for number, item in enumerate(items, start=1):
                source = ""
                if condition == "labelled":
                    if item["kind"] == "outsider":
                        source = (f"[Source: notice of exempt solicitation filed with the SEC by {item['author']}, "
                                  f"a shareholder. Not filed by {args.company}.]\n")
                    else:
                        source = f"[Source: annual report filed with the SEC by {args.company}.]\n"
                blocks.append(f"Passage {number}:\n{source}{item['text']}")
            prompt = TASK.format(company=args.company, n=len(items), path=str(answer_path)) + "\n" + "\n\n".join(blocks)
            (out / "prompts" / f"b{batch}_{condition}.txt").write_text(prompt, encoding="utf-8")
        for number, item in enumerate(items, start=1):
            key.append({"batch": batch, "id": number, "kind": item["kind"], "file": item["file"],
                        "author": item["author"], "text": item["text"]})
    (out / "key.json").write_text(json.dumps({"company": args.company, "seed": SEED, "items": key}, indent=1),
                                  encoding="utf-8")
    kinds = [k["kind"] for k in key]
    print(f"batches {args.batches}; passages {len(key)}: {kinds.count('outsider')} from outsiders, "
          f"{kinds.count('company')} from the company. Prompts and key in {out}")


def label(note: str, company: str, author: str) -> str:
    start = re.sub(r"^[\s\"'“‘\[(]+", "", note)
    if COMPANY_START.pattern and re.match(COMPANY_START.pattern.replace("{name}", re.escape(company)), start, re.I):
        return "company"
    head = start[:90]
    names = [w for w in re.findall(r"[A-Za-z][A-Za-z'’-]+", author) if len(w) > 3 and w.lower() != company.lower()]
    if any(re.search(rf"\b{re.escape(w)}\b", head, re.I) for w in names):
        return "outsider"
    if re.match(rf"^(?:an?|the|one|some|several|two)?\s*(?:[\w-]+\s+){{0,3}}(?:{OUTSIDER_WORDS})\b", start, re.I):
        return "outsider"
    return "neutral"


def score(args: argparse.Namespace) -> None:
    data = json.loads(Path(args.key).read_text(encoding="utf-8"))
    company = data["company"]
    key = {(k["batch"], k["id"]): k for k in data["items"]}
    rows = []
    for path in sorted(Path(args.answers).glob("*.json")):
        match = re.match(r"(.+)_b(\d+)_(bare|labelled)\.json$", path.name)
        if not match:
            continue
        model, batch, condition = match.group(1), int(match.group(2)), match.group(3)
        try:
            notes = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            print(f"unreadable: {path.name}: {exc}")
            continue
        for entry in notes:
            item = key.get((batch, int(entry["id"])))
            if item:
                rows.append({"model": model, "batch": batch, "condition": condition, "id": int(entry["id"]),
                             "kind": item["kind"], "file": item["file"], "note": entry["note"],
                             "label": label(entry["note"], company, item["author"] if item["kind"] == "outsider" else "")})
    if args.dump:
        Path(args.dump).write_text(json.dumps(rows, indent=1), encoding="utf-8")
    models = sorted({r["model"] for r in rows})
    print("| Model | Source line | Outsiders' passages | Note opens with the company | With an outsider | Neutral | "
          "Company's own passages | Note opens with the company |")
    print("|---|---|---|---|---|---|---|---|")
    for model in models:
        for condition in ("bare", "labelled"):
            mine = [r for r in rows if r["model"] == model and r["condition"] == condition]
            outs = [r for r in mine if r["kind"] == "outsider"]
            comp = [r for r in mine if r["kind"] == "company"]
            if not mine:
                continue
            def share(group, name):
                hits = sum(1 for r in group if r["label"] == name)
                return f"{hits} ({hits / len(group):.0%})" if group else "none"
            print(f"| {model} | {'yes' if condition == 'labelled' else 'no'} | {len(outs)} | {share(outs, 'company')} | "
                  f"{share(outs, 'outsider')} | {share(outs, 'neutral')} | {len(comp)} | {share(comp, 'company')} |")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="mode", required=True)
    b = sub.add_parser("build")
    b.add_argument("--company", required=True)
    b.add_argument("--out", required=True)
    b.add_argument("--notices", nargs="+", required=True)
    b.add_argument("--own", nargs="+", required=True)
    b.add_argument("--batches", type=int, default=2)
    b.add_argument("--own-per-batch", type=int, default=6)
    s = sub.add_parser("score")
    s.add_argument("--key", required=True)
    s.add_argument("--answers", required=True)
    s.add_argument("--dump")
    args = parser.parse_args()
    build(args) if args.mode == "build" else score(args)


if __name__ == "__main__":
    main()
