# Pilot: does the instrument work, and what does it see?

Run on 30 Nov 2026. It answers two narrow questions before any real study: which text extractors hand hidden
text to a model, and do real filings carry text a reader can't see? Nothing here touched the SEC's site, and
no model was called.

## What was run

1. **A fixture.** A synthetic Inline XBRL document with one canary sentence in each of 14 hidden channels and
   one in plain view. Sixteen extractor configurations ran over it at default settings, next to two browser
   views.
2. **Real filings, the split.** 150 documents: 142 from one issuer (Apple, six fiscal-year folders) and eight
   Form 8-K documents from eight other issuers, filed in 2022. For each, the script measured the text a naive
   extractor yields, the text a browser renders, and what sits in between.
3. **Real filings, the extractors.** All sixteen configurations on 32 of those documents.
4. **A change score.** Year-on-year text similarity for six consecutive annual reports, with and without the
   hidden header.

The 150 documents are copies held in two public GitHub repositories, picked by other people for other
purposes. They weren't downloaded from EDGAR here and weren't compared with EDGAR byte for byte. This is a
convenience sample. It can show that something exists. It can't show how common it is.

## 1. The fixture: every extractor passes something

| Extractor | XBRL header | display:none | visibility:hidden | Tiny, white or transparent text | Off screen or clipped | Image alt text | Comment or title attribute | Unicode tag characters | Hidden channels passed, of 14 |
|---|---|---|---|---|---|---|---|---|---|
| Visible to a reader (classifier) | drops | drops | drops | drops | drops | drops | drops | drops | 0 |
| Browser innerText (select all, copy) | drops | drops | drops | passes all 4 | passes all 2 | drops | drops | passes | 7 |
| BeautifulSoup get_text (html.parser) | passes all 2 | passes | passes | passes all 4 | passes all 2 | drops | drops | passes | 11 |
| BeautifulSoup get_text (lxml) | passes all 2 | passes | passes | passes all 4 | passes all 2 | drops | drops | passes | 11 |
| BeautifulSoup, script and style removed | passes all 2 | passes | passes | passes all 4 | passes all 2 | drops | drops | passes | 11 |
| lxml text_content | passes all 2 | passes | passes | passes all 4 | passes all 2 | drops | drops | passes | 11 |
| html2text | passes all 2 | passes | passes | passes all 4 | passes all 2 | passes | drops | passes | 12 |
| markdownify | passes all 2 | passes | passes | passes all 4 | passes all 2 | passes | drops | passes | 12 |
| MarkItDown | passes all 2 | passes | passes | passes all 4 | passes all 2 | passes | drops | passes | 12 |
| inscriptis | drops | drops | passes | passes all 4 | passes all 2 | drops | drops | passes | 8 |
| selectolax | passes all 2 | passes | passes | passes all 4 | passes all 2 | drops | drops | passes | 11 |
| html-text | passes all 2 | passes | passes | passes all 4 | passes all 2 | drops | drops | passes | 11 |
| trafilatura | drops | drops | drops | passes all 4 | drops | drops | drops | drops | 4 |
| readability-lxml | drops | drops | drops | passes all 4 | passes all 2 | drops | drops | passes | 7 |
| jusText | passes all 2 | passes | passes | passes all 4 | passes all 2 | drops | drops | passes | 11 |
| unstructured partition_html | drops | passes | passes | passes all 4 | passes all 2 | passes | drops | passes | 10 |
| edgartools Document.text | drops | passes | passes | passes all 4 | passes all 2 | drops | drops | passes | 9 |
| edgartools Document.to_markdown | drops | passes | passes | passes all 4 | passes all 2 | passes | drops | passes | 10 |

The per-channel version of this table is in [results/fixture-matrix.md](results/fixture-matrix.md).

- No extractor drops text hidden by size, colour or opacity. All sixteen pass all four of those channels.
- The two libraries built for filings, unstructured and edgartools, remove the XBRL header. Both still pass a
  plain `display:none` block.
- Copying the rendered page out of a browser carries seven hidden channels too. A reader's clipboard isn't
  the reader's view.
- No extractor passes an HTML comment or a title attribute.

One synthetic document is a test of the instrument, not a measurement of the world.

## 2. Real filings: what a reader doesn't see

| Form folder | Documents | With an Inline XBRL header | Hidden header as a share of extracted text, median (range) | Documents with other non-rendered text | Documents with HTML comments |
|---|---|---|---|---|---|
| 10-K | 6 | 6 | 7.3% (6.3% to 9.9%) | 0 | 6 |
| 10-Q | 17 | 17 | 15.9% (12.4% to 18.9%) | 0 | 17 |
| 8-K | 48 | 48 | 14.6% (8.0% to 17.6%) | 0 | 48 |
| 8-K, eight other issuers | 8 | 8 | 2.9% (0.3% to 6.5%) | 0 | 8 |
| DEF-14A | 11 | 3 | 1.3% (1.0% to 1.8%) | 3 | 5 |
| Other | 60 | 0 | none | 4 | 35 |
| All | 150 | 82 | 13.7% (0.3% to 18.9%) | 7 | 119 |

"Other" is mostly Forms 3 and 4, with a few proxy materials and prospectus supplements. Per-document numbers
are in [results/real-filings-split.csv](results/real-filings-split.csv).

- **The hidden header is not small.** Across all 150 documents a naive extractor yields 7,248,544 characters,
  and 374,671 of them (5.2%) sit in the Inline XBRL header that no browser shows. In a quarterly report it's
  about one character in six.
- **White half-point text is in accepted filings.** Three proxy documents filed in 2021 and 2022 carry 2,737
  to 6,292 characters set in `font-size:0.5pt` with `COLOR="#FFFFFF"`. It reads as the text of the proxy
  card and the voting notice, for example "THIS PROXY IS SOLICITED ON BEHALF OF THE BOARD OF DIRECTORS". In
  the first document it starts 147 characters after an image tag, so it's probably the text equivalent of a
  picture of the card. That wasn't confirmed. It's benign, and it's exactly the channel an attacker would
  use.
- **Zero-width characters are there too.** Two prospectus supplements carry 291 and 411 zero-width spaces,
  written as `&#8203;`.
- **Two flags look wrong.** Two proxy statements were flagged for 14 characters each, the words "Against" and
  "Abstain" in a table header. That looks like a classifier error on coloured cells, not hidden text. So the
  honest count is five documents with confirmed non-rendered text outside the header, and two false alarms.
- **Comments are tool marks.** 119 documents carry HTML comments such as "XBRL Document Created with the
  Workiva Platform" and page markers. No extractor passed comments in the fixture.
- **Nothing was addressed to a model.**

## 3. Real filings: which extractors pass it

Thirty-two documents: six annual reports, six quarterly reports, six Apple 8-Ks, six proxy documents and the
eight 8-Ks from other issuers. Twenty-six have hidden header facts to test with. Three have the white
half-point text.

| Extractor | Passes hidden header facts, documents of 26 | Passes the white half-point text, documents of 3 |
|---|---|---|
| BeautifulSoup get_text (html.parser) | 26 | 3 |
| BeautifulSoup get_text (lxml) | 26 | 3 |
| BeautifulSoup, script and style removed | 26 | 3 |
| lxml text_content | 26 | 3 |
| html2text | 26 | 3 |
| markdownify | 26 | 3 |
| MarkItDown | 26 | 3 |
| selectolax | 26 | 3 |
| html-text | 26 | 3 |
| jusText | 26 | 3 |
| trafilatura | 15 | 0 |
| inscriptis | 0 | 3 |
| unstructured partition_html | 0 | 3 |
| edgartools Document.text | 0 | 3 |
| edgartools Document.to_markdown | 0 | 3 |
| readability-lxml | 0 | 0 |

Fourteen of sixteen configurations hand a model the white half-point text. That includes both libraries
built for filings. Only the two article extractors drop it, and they're built to throw text away.

## 4. A change score: the hidden header doubles it

Funds trade on how much a filing's wording changed since last year. This check computes cosine similarity of
word counts between consecutive Apple annual reports, once on everything an extractor yields and once with
the hidden header removed.

| Annual reports compared | Change score with the header (1 minus cosine) | Without it | Ratio |
|---|---|---|---|
| FY2020 to FY2021 | 0.0176 | 0.0081 | 2.17 |
| FY2021 to FY2022 | 0.0125 | 0.0064 | 1.95 |
| FY2022 to FY2023 | 0.0120 | 0.0062 | 1.94 |
| FY2023 to FY2024 | 0.0130 | 0.0062 | 2.10 |
| FY2024 to FY2025 | 0.0115 | 0.0060 | 1.92 |

Text that no reader sees roughly doubles the measured change in all five pairs. A set-based score barely
moves: Jaccard similarity shifts by less than 0.003. This is one issuer, five pairs and one simple score. It
shows the direction, not the size.

## What this does and doesn't show

It shows:

- The instrument runs. Measuring the split takes about a third of a second per document (150 in 51 seconds).
- The channel is real and in ordinary use. Hidden text sits in filings from the largest issuer there is, put
  there by mainstream filing tools.
- A pipeline built on any of sixteen common extractor configurations hands a model text its analyst can't
  see.
- That text can move a number a fund would compute.

It doesn't show:

- **Prevalence.** One issuer supplies 142 of 150 documents. Five of 150 is 3.3%, with a 95% interval of 1.4%
  to 7.6% that describes this sample and nothing wider.
- **Intent.** Everything found is benign.
- **Any effect on a language model.** None was called.
- **What vendors do.** Bloomberg, FactSet, AlphaSense and the rest run their own parsers, which weren't
  tested.
- **That the classifier is right.** It has no labelled test set and produced at least one kind of false
  alarm. Text over background images and text inside images aren't handled.
- **That defaults are what people run.** Every extractor ran with default settings.

## Reproduce

```text
python3 -m venv --system-site-packages venv
venv/bin/pip install beautifulsoup4 lxml playwright html2text markdownify markitdown inscriptis \
    selectolax html-text trafilatura readability-lxml justext unstructured edgartools
venv/bin/python -m playwright install chromium        # skip if Chromium is already installed

venv/bin/python splitview_pilot.py fixture
venv/bin/python -I splitview_pilot.py files --no-extractors --json split.jsonl path/to/*.htm
venv/bin/python -I splitview_pilot.py files --json pass.jsonl path/to/*.htm
venv/bin/python -I similarity_check.py path/to/annual-report-1.htm path/to/annual-report-2.htm
```

Versions used: Python 3.13, Playwright 1.63.0 with its bundled Chromium, beautifulsoup4 4.15.0, lxml 6.1.3,
html2text 2025.4.15, markdownify 1.2.3, markitdown 0.1.7, inscriptis 2.7.7, selectolax 1.0.2, html-text
0.7.1, trafilatura 2.4.0, readability-lxml 0.9, jusText 3.0.2, unstructured 0.27.38, edgartools 6.5.0.

Sources of the 150 documents: `ljylun/BidGenerator` at commit `933cbf6`, folder `Apple_Financial_Reports`
(142 documents), and `TiesdeKok/limperg_python` at commit `fce685f`, folder
`demonstration/day_4/data/raw_filings` (8 documents). The documents themselves aren't copied into this
repository.

The scripts read files from disk and open them in a headless browser with the network switched off. They
treat every filing as untrusted input: run the interpreter with `-I`, and keep the filings in a directory of
their own.
