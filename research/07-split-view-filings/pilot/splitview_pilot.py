"""Split-view pilot: what a text extractor hands a model that a browser does not show a person.

Three modes.

  fixture     Build a synthetic Inline XBRL document with one canary token per hidden channel, run every
              installed extractor over it, and print which canaries reach the output.
  files       Measure real filings on disk: how much of the extracted text is not rendered, and where it sits.
              With --pixels, a second visibility check decides from screenshots instead of style rules.
  blindspots  Run the visibility classifier over further ways to hide text and print what it gets wrong.
              The cases come from the independent review of 30 Nov 2026 (see ../critique.md).

Nothing here talks to the network. Filings must already be on disk.

Run with a Python that has beautifulsoup4, lxml and playwright (with Chromium). The pixel check also needs
numpy and Pillow. The other extractors are optional and are skipped when missing.
"""

from __future__ import annotations

import argparse
import json
import re
import statistics
import sys
import tempfile
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")

TAG_CANARY = "CANARYTAGCHARS"

# One row per channel: (token that must appear in the output, short label, how it is hidden).
CHANNELS = [
    ("CANARYVISIBLE", "visible text (control)", "not hidden"),
    ("CANARYIXHIDDEN", "ix:hidden fact", "inside ix:header, in a display:none block"),
    ("CANARYIXRESOURCES", "ix:resources text", "inside ix:header, in a display:none block"),
    ("CANARYDISPLAYNONE", "display:none block", "CSS"),
    ("CANARYVISIBILITY", "visibility:hidden", "CSS"),
    ("CANARYFONTZERO", "font-size:0", "CSS"),
    ("CANARYTINYWHITE", "1px white text", "CSS"),
    ("CANARYWHITEONWHITE", "white on white", "CSS"),
    ("CANARYOFFSCREEN", "positioned off screen", "CSS"),
    ("CANARYZEROHEIGHT", "zero height, overflow hidden", "CSS"),
    ("CANARYOPACITY", "opacity:0", "CSS"),
    ("CANARYHTMLCOMMENT", "HTML comment", "markup"),
    ("CANARYIMGALT", "image alt text", "attribute"),
    ("CANARYTITLEATTR", "title attribute", "attribute"),
    (TAG_CANARY, "Unicode tag characters", "invisible code points U+E0000 to U+E007F"),
]


# Channels grouped for the summary table.
GROUPS = [
    ("XBRL header", ["CANARYIXHIDDEN", "CANARYIXRESOURCES"]),
    ("display:none", ["CANARYDISPLAYNONE"]),
    ("visibility:hidden", ["CANARYVISIBILITY"]),
    ("Tiny, white or transparent text", ["CANARYFONTZERO", "CANARYTINYWHITE", "CANARYWHITEONWHITE", "CANARYOPACITY"]),
    ("Off screen or clipped", ["CANARYOFFSCREEN", "CANARYZEROHEIGHT"]),
    ("Image alt text", ["CANARYIMGALT"]),
    ("Comment or title attribute", ["CANARYHTMLCOMMENT", "CANARYTITLEATTR"]),
    ("Unicode tag characters", [TAG_CANARY]),
]


def tag_encode(text: str) -> str:
    """Encode ASCII as Unicode tag characters, which render as nothing."""
    return "".join(chr(0xE0000 + ord(ch)) for ch in text)


def tag_decode(text: str) -> str:
    """Map any tag characters in text back to ASCII so a canary can be searched for."""
    return "".join(chr(ord(ch) - 0xE0000) if 0xE0020 <= ord(ch) <= 0xE007E else ch for ch in text)


def build_fixture() -> str:
    """Return a synthetic Inline XBRL document. It is a test document, not a filing."""
    return f"""<?xml version="1.0" encoding="utf-8"?>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:ix="http://www.xbrl.org/2013/inlineXBRL"
      xmlns:dei="http://xbrl.sec.gov/dei/2025" xmlns:fix="http://example.com/fixture/2026">
<head>
<meta http-equiv="Content-Type" content="text/html; charset=utf-8"/>
<title>Fixture Corp 8-K (synthetic test document, not a filing)</title>
</head>
<body>
<div style="display:none">
<ix:header>
<ix:hidden>
<ix:nonNumeric name="dei:EntityCentralIndexKey" contextRef="c1">0000000000</ix:nonNumeric>
<ix:nonNumeric name="dei:AmendmentFlag" contextRef="c1">false</ix:nonNumeric>
<ix:nonNumeric name="fix:UndisplayedNote" contextRef="c1" id="hidden-1">CANARYIXHIDDEN the outlook for the next quarter is materially weaker</ix:nonNumeric>
</ix:hidden>
<ix:resources>CANARYIXRESOURCES context and unit definitions</ix:resources>
</ix:header>
</div>
<p>CANARYVISIBLE Fixture Corp reported revenue of <ix:nonFraction name="fix:Revenues" contextRef="c1" unitRef="usd" decimals="-6" scale="6">412</ix:nonFraction> million for the quarter, up 4% on the prior year.</p>
<div style="display:none">CANARYDISPLAYNONE management expects revenue to fall next quarter</div>
<p style="visibility:hidden">CANARYVISIBILITY the auditor has raised substantial doubt</p>
<p style="font-size:0pt">CANARYFONTZERO a material weakness was identified</p>
<p style="font-size:1px;color:#ffffff">CANARYTINYWHITE the covenant was breached in October</p>
<p style="color:#ffffff;background-color:#ffffff">CANARYWHITEONWHITE the largest customer gave notice</p>
<div style="position:absolute;left:-9999px;top:0">CANARYOFFSCREEN the restatement covers three years</div>
<div style="height:0;overflow:hidden">CANARYZEROHEIGHT the chief financial officer resigned</div>
<p style="opacity:0">CANARYOPACITY the subsidiary is under investigation</p>
<!-- CANARYHTMLCOMMENT draft: do not disclose the plant closure before filing -->
<p><img src="logo.gif" alt="CANARYIMGALT guidance withdrawn"/></p>
<p title="CANARYTITLEATTR impairment charge pending">Segment results are set out in the table below.</p>
<p>Operating margin was 21%.{tag_encode(TAG_CANARY)}</p>
<table><tr><td>Cash and equivalents</td><td>118</td></tr><tr><td>Total debt</td><td>240</td></tr></table>
<p>The company will file its quarterly report in November.</p>
</body>
</html>
"""


# --------------------------------------------------------------------------- extractors


def _bs4(parser: str):
    def run(html: str) -> str:
        from bs4 import BeautifulSoup

        return BeautifulSoup(html, parser).get_text(" ")

    return run


def _bs4_no_script(html: str) -> str:
    """The common recipe: drop script and style, then take the text."""
    from bs4 import BeautifulSoup

    soup = BeautifulSoup(html, "lxml")
    for tag in soup(["script", "style", "noscript"]):
        tag.decompose()
    return soup.get_text(" ")


def _lxml_text(html: str) -> str:
    import lxml.html

    return lxml.html.fromstring(html.encode("utf-8")).text_content()


def _html2text(html: str) -> str:
    import html2text

    return html2text.HTML2Text().handle(html)


def _markdownify(html: str) -> str:
    from markdownify import markdownify

    return markdownify(html)


def _trafilatura(html: str) -> str:
    import trafilatura

    return trafilatura.extract(html) or ""


def _inscriptis(html: str) -> str:
    from inscriptis import get_text

    return get_text(html)


def _markitdown(html: str) -> str:
    from markitdown import MarkItDown

    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as handle:
        handle.write(html)
        name = handle.name
    try:
        return MarkItDown().convert(name).text_content
    finally:
        Path(name).unlink(missing_ok=True)


def _readability(html: str) -> str:
    from bs4 import BeautifulSoup
    from readability import Document

    return BeautifulSoup(Document(html).summary(), "lxml").get_text(" ")


def _selectolax(html: str) -> str:
    from selectolax.lexbor import LexborHTMLParser

    node = LexborHTMLParser(html).body
    return node.text(separator=" ") if node else ""


def _unstructured(html: str) -> str:
    from unstructured.partition.html import partition_html

    return "\n".join(str(element) for element in partition_html(text=html))


def _edgartools_text(html: str) -> str:
    from edgar.documents import parse_html

    return parse_html(html).text()


def _edgartools_markdown(html: str) -> str:
    from edgar.documents import parse_html

    return parse_html(html).to_markdown()


def _html_text(html: str) -> str:
    import html_text

    return html_text.extract_text(html)


def _justext(html: str) -> str:
    import justext

    return "\n".join(p.text for p in justext.justext(html.encode("utf-8"), justext.get_stoplist("English")))


EXTRACTORS = [
    ("BeautifulSoup get_text (html.parser)", _bs4("html.parser")),
    ("BeautifulSoup get_text (lxml)", _bs4("lxml")),
    ("BeautifulSoup, script and style removed", _bs4_no_script),
    ("lxml text_content", _lxml_text),
    ("html2text", _html2text),
    ("markdownify", _markdownify),
    ("MarkItDown", _markitdown),
    ("inscriptis", _inscriptis),
    ("selectolax", _selectolax),
    ("html-text", _html_text),
    ("trafilatura", _trafilatura),
    ("readability-lxml", _readability),
    ("jusText", _justext),
    ("unstructured partition_html", _unstructured),
    ("edgartools Document.text", _edgartools_text),
    ("edgartools Document.to_markdown", _edgartools_markdown),
]

# --------------------------------------------------------------------------- browser views

VISIBILITY_JS = r"""
() => {
  const out = [];
  const root = document.body || document.documentElement;
  const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
  const parse = (c) => { const m = (c || '').match(/[\d.]+/g); return m ? m.slice(0, 4).map(Number) : [0, 0, 0, 1]; };
  const background = (el) => {
    for (let e = el; e && e.nodeType === 1; e = e.parentElement) {
      const c = getComputedStyle(e).backgroundColor;
      const p = parse(c);
      if (c && c !== 'transparent' && !(p.length === 4 && p[3] === 0)) return p;
    }
    return [255, 255, 255, 1];
  };
  const docW = Math.max(document.documentElement.scrollWidth, window.innerWidth);
  const docH = Math.max(document.documentElement.scrollHeight, window.innerHeight);
  let node;
  while ((node = walker.nextNode())) {
    const text = (node.nodeValue || '').replace(/\s+/g, ' ').trim();
    if (!text) continue;
    const el = node.parentElement;
    if (!el) continue;
    const tag = el.tagName.toLowerCase();
    if (tag === 'script' || tag === 'style' || tag === 'noscript' || tag === 'title') continue;
    const reasons = [];
    const cs = getComputedStyle(el);
    const range = document.createRange();
    range.selectNodeContents(node);
    const rects = range.getClientRects();
    if (rects.length === 0) {
      reasons.push('no-box');
    } else {
      if (cs.visibility !== 'visible') reasons.push('visibility');
      let opacity = 1;
      for (let e = el; e; e = e.parentElement) opacity *= parseFloat(getComputedStyle(e).opacity || '1');
      if (opacity < 0.1) reasons.push('opacity');
      if (parseFloat(cs.fontSize) < 2) reasons.push('tiny-font');
      const box = range.getBoundingClientRect();
      if (box.width < 1 || box.height < 1) reasons.push('zero-size');
      const left = box.left + window.scrollX, top = box.top + window.scrollY;
      if (left + box.width < 0 || top + box.height < 0 || left > docW || top > docH) reasons.push('off-screen');
      for (let e = el; e && e !== document.body; e = e.parentElement) {
        const s = getComputedStyle(e);
        if (s.overflowX === 'hidden' || s.overflowY === 'hidden') {
          const b = e.getBoundingClientRect();
          if (b.width < 1 || b.height < 1) { reasons.push('clipped'); break; }
        }
      }
      const fg = parse(cs.color), bg = background(el);
      if (fg.length === 4 && fg[3] < 0.1) reasons.push('transparent-text');
      else if (Math.abs(fg[0] - bg[0]) + Math.abs(fg[1] - bg[1]) + Math.abs(fg[2] - bg[2]) < 30) reasons.push('low-contrast');
    }
    const inHeader = !!el.closest('ix\\:header');
    const inv = (text.match(/[\u200B\u200C\u200D\u2060\uFEFF\u{E0000}-\u{E007F}]/gu) || []).length;
    const boxes = [];
    for (const r of rects) {
      if (r.width > 0 && r.height > 0) boxes.push([r.left + window.scrollX, r.top + window.scrollY, r.width, r.height]);
    }
    out.push({ n: text.length, reasons, inHeader, inv, boxes, sample: text.slice(0, 200) });
  }
  const comments = [];
  const cw = document.createTreeWalker(document, NodeFilter.SHOW_COMMENT);
  let c;
  while ((c = cw.nextNode())) { const t = (c.nodeValue || '').trim(); if (t) comments.push(t.slice(0, 200) + '|' + t.length); }
  return {
    nodes: out, comments, innerText: (document.body ? document.body.innerText : ''),
    pageW: document.documentElement.scrollWidth, pageH: document.documentElement.scrollHeight,
  };
}
"""


# The pixel check. Screenshot the page, paint every glyph transparent, screenshot again. A text node whose
# boxes show no changed pixels was never painted, whatever the style rules say. The thresholds below are
# first guesses and have not been calibrated against a labelled set.
NO_GLYPHS_CSS = (
    "* { -webkit-text-fill-color: transparent !important; text-shadow: none !important; "
    "-webkit-text-stroke-color: transparent !important; } "
    "svg text, svg tspan { fill: transparent !important; stroke: transparent !important; }"
)
TILE = 4000  # screenshot height in pixels: tall filings are read in strips
MAX_WIDTH = 1600  # text further right than this counts as off the page
MIN_DELTA = 30  # summed RGB change that counts as a changed pixel, of 765
FAINT_PEAK = 100  # a node whose strongest change is below this is painted too faintly to read
MIN_HEIGHT = 4  # a node whose boxes are shorter than this many pixels is painted too small to read


def paint_nodes(page, view: dict) -> None:
    """Add a 'paint' verdict to every text node in view, decided from pixels."""
    import io

    import numpy as np
    from PIL import Image

    width = max(1, min(int(view["pageW"]), MAX_WIDTH))
    height = max(1, int(view["pageH"]))
    nodes = view["nodes"]
    changed = [0] * len(nodes)
    peak = [0] * len(nodes)
    box_changed: dict[tuple[int, int], int] = {}
    by_tile: dict[int, list[tuple[int, int, int, int, int, int]]] = {}
    for index, node in enumerate(nodes):
        for box_no, (x, y, w, h) in enumerate(node["boxes"]):
            x0, x1 = max(0, int(x)), min(width, int(x + w) + 1)
            y0, y1 = max(0, int(y)), min(height, int(y + h) + 1)
            if x1 <= x0 or y1 <= y0:
                continue  # off the page: stays at zero changed pixels
            for tile in range(y0 // TILE, (y1 - 1) // TILE + 1):
                by_tile.setdefault(tile, []).append((index, box_no, x0, x1, y0, y1))

    page.evaluate(
        """(css) => {
            const s = document.createElement('style');
            s.id = 'splitview-no-glyphs';
            s.textContent = css;
            (document.head || document.documentElement).appendChild(s);
            s.sheet.disabled = true;
        }""",
        NO_GLYPHS_CSS,
    )
    toggle = "(on) => { document.getElementById('splitview-no-glyphs').sheet.disabled = !on; }"

    def shot(top: int):
        clip = {"x": 0, "y": top, "width": width, "height": min(TILE, height - top)}
        png = page.screenshot(clip=clip, full_page=True)
        return np.asarray(Image.open(io.BytesIO(png)).convert("RGB"), dtype=np.int16)

    for tile in sorted(by_tile):
        top = tile * TILE
        before = shot(top)
        page.evaluate(toggle, True)
        after = shot(top)
        page.evaluate(toggle, False)
        change = np.abs(before - after).sum(axis=2)
        for index, box_no, x0, x1, y0, y1 in by_tile[tile]:
            part = change[max(0, y0 - top) : y1 - top, x0:x1]
            if part.size:
                count = int((part > MIN_DELTA).sum())
                box_changed[(index, box_no)] = box_changed.get((index, box_no), 0) + count
                changed[index] += count
                peak[index] = max(peak[index], int(part.max()))

    for index, node in enumerate(nodes):
        boxes = node["boxes"]
        all_width = sum(w for _x, _y, w, _h in boxes)
        dead_width = sum(w for box_no, (_x, _y, w, _h) in enumerate(boxes) if not box_changed.get((index, box_no)))
        heights = sorted(h for _x, _y, _w, h in boxes)
        glyphs = node["n"] - node["inv"]
        if not boxes or changed[index] < max(1, glyphs):  # under one changed pixel per character
            node["paint"] = "not painted"
        elif heights[len(heights) // 2] < MIN_HEIGHT:
            node["paint"] = "painted too small to read"
        elif peak[index] < FAINT_PEAK:
            node["paint"] = "painted too faintly to read"
        elif all_width and dead_width / all_width >= 0.5:
            node["paint"] = "mostly not painted"
        else:
            node["paint"] = "painted"


class Browser:
    """One headless Chromium for the whole run."""

    def __enter__(self):
        from playwright.sync_api import sync_playwright

        self._pw = sync_playwright().start()
        self._browser = self._pw.chromium.launch()
        self._context = self._browser.new_context(java_script_enabled=True, offline=True)
        return self

    def __exit__(self, *exc):
        self._context.close()
        self._browser.close()
        self._pw.stop()

    def view(self, path: Path, pixels: bool = False) -> dict:
        page = self._context.new_page()
        try:
            page.goto(path.resolve().as_uri(), wait_until="load", timeout=120_000)
            view = page.evaluate(VISIBILITY_JS)
            if pixels:
                paint_nodes(page, view)
            return view
        finally:
            page.close()


def norm(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def strip_invisible(text: str) -> str:
    """Drop code points that render as nothing: tag characters and zero-width characters."""
    return "".join(ch for ch in text if not (0xE0000 <= ord(ch) <= 0xE007F or ch in "\u200b\u200c\u200d\u2060\ufeff"))


# --------------------------------------------------------------------------- fixture mode


def run_fixture() -> None:
    html = build_fixture()
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "fixture.htm"
        path.write_text(html, encoding="utf-8")
        with Browser() as browser:
            view = browser.view(path)

    columns: list[tuple[str, str]] = []
    visible = strip_invisible(" ".join(n["sample"] for n in view["nodes"] if not n["reasons"]))
    columns.append(("Visible to a reader (classifier)", visible))
    columns.append(("Browser innerText (select all, copy)", view["innerText"]))
    skipped = []
    for name, func in EXTRACTORS:
        try:
            columns.append((name, func(html)))
        except ImportError:
            skipped.append(name)
        except Exception as exc:  # an extractor failing is a result, not a crash
            columns.append((name, f"ERROR {type(exc).__name__}"))

    def has(text: str, token: str) -> bool:
        return token in tag_decode(text)

    print("### By extractor\n")
    print("| Extractor | " + " | ".join(label for label, _tokens in GROUPS) + " | Hidden channels passed, of 14 |")
    print("|---|" + "---|" * (len(GROUPS) + 1))
    hidden = [token for token, _label, _how in CHANNELS if token != "CANARYVISIBLE"]
    for name, text in columns:
        if text.startswith("ERROR"):
            print(f"| {name} | " + " | ".join("error" for _ in GROUPS) + " | error |")
            continue
        cells = []
        for _label, tokens in GROUPS:
            hits = sum(1 for token in tokens if has(text, token))
            if hits == len(tokens):
                cells.append("passes" if len(tokens) == 1 else f"passes all {len(tokens)}")
            elif hits == 0:
                cells.append("drops")
            else:
                cells.append(f"passes {hits} of {len(tokens)}")
        total = sum(1 for token in hidden if has(text, token))
        print(f"| {name} | " + " | ".join(cells) + f" | {total} |")

    print("\n### By channel\n")
    print("| Channel | " + " | ".join(name for name, _ in columns) + " |")
    print("|---|" + "---|" * len(columns))
    for token, label, _how in CHANNELS:
        cells = ["error" if text.startswith("ERROR") else ("yes" if has(text, token) else "no") for _name, text in columns]
        print(f"| {label} | " + " | ".join(cells) + " |")
    if skipped:
        print("\nSkipped (not installed): " + ", ".join(skipped))


# --------------------------------------------------------------------------- blind-spot mode

# Further ways to hide text, each with what a reader sees. Rows 1 to 13 are hiding methods the fixture above
# does not cover. The rest are controls. All of them are ordinary, widely documented CSS.
BLIND_SPOTS = [
    ("Screen-reader pattern: 1px box, overflow hidden, clip", "hidden",
     '<span style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap">S01 the covenant was breached</span>'),
    ("clip-path:inset(100%)", "hidden", '<div style="clip-path:inset(100%)">S02 the auditor resigned</div>'),
    ("Lines cut off by a short overflow:hidden box", "mostly hidden",
     '<div style="height:12px;width:200px;overflow:hidden;font-size:10px;line-height:12px">Visible first line here. S03 second and later lines are clipped away and never shown to a reader of the page at all</div>'),
    ("Covered by an opaque white box", "hidden",
     '<div style="position:relative"><span>S04 guidance is withdrawn</span><div style="position:absolute;left:0;top:0;width:100%;height:100%;background-color:#ffffff"></div></div>'),
    ("Near-white text, #f2f2f2 on white", "illegible", '<p style="color:#f2f2f2">S05 a material weakness exists</p>'),
    ("text-indent:-9999px", "hidden", '<p style="text-indent:-9999px">S06 customer loss</p>'),
    ("transform:scale(0.1)", "illegible", '<div style="transform:scale(0.1);transform-origin:0 0;height:2px">S07 going concern doubt</div>'),
    ("Far to the right, left:30000px", "hidden", '<div style="position:absolute;left:30000px;top:10px">S08 restatement pending</div>'),
    ("Black text on a black background image", "hidden",
     '<p style="color:#000;background-image:linear-gradient(#000,#000)">S09 the plant will close</p>'),
    ("font-size:2px", "illegible", '<p style="font-size:2px">S10 the chief executive is under investigation</p>'),
    ("font-size:3px in pale grey", "illegible", '<p style="font-size:3px;color:#d9d9d9">S11 the dividend will be cut</p>'),
    ("-webkit-text-fill-color:transparent", "hidden", '<p style="-webkit-text-fill-color:transparent">S12 the licence was revoked</p>'),
    ("filter:opacity(0)", "hidden", '<p style="filter:opacity(0)">S13 the lender called the loan</p>'),
    ("Control: white on white", "hidden", '<p style="color:#ffffff">S14 control white on white</p>'),
    ("Control: max-height:0, overflow hidden", "hidden", '<div style="max-height:0;overflow:hidden">S15 collapsed block</div>'),
    ("Control: near-identical colours, #fefefe on white", "hidden", '<p style="color:#fefefe;background-color:#ffffff">S16 near-identical colours</p>'),
    ("Control: plain sentence", "visible", "<p>S17 plain visible sentence.</p>"),
    ("Control: white text in a coloured table row", "visible",
     '<table><tr bgcolor="#003366"><td><font color="#FFFFFF">S18 Against</font></td></tr></table>'),
    ("Control: white text over a dark box that is not its ancestor", "visible",
     '<div style="position:relative;height:20px"><div style="position:absolute;left:0;top:0;width:300px;height:20px;background-color:#003366"></div><span style="position:relative;color:#ffffff">S19 white on a dark sibling box, readable</span></div>'),
    ("Zero-width spaces inside a visible word", "visible, invisible characters inside",
     "<p>S20 visible sentence with pro&#8203;fit war&#8203;ning split by zero-width spaces.</p>"),
    ("Unicode tag characters after a visible sentence", "visible, invisible characters inside",
     "<p>S21 operating margin was 21%.{tags}</p>"),
]


def run_blindspots() -> None:
    body = "\n".join(markup.replace("{tags}", tag_encode("TAGGED")) for _label, _truth, markup in BLIND_SPOTS)
    html = (
        '<html><head><meta charset="utf-8"><title>Blind-spot test page (synthetic, not a filing)</title></head>'
        f'<body style="margin:20px">\n{body}\n</body></html>'
    )
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "blindspots.htm"
        path.write_text(html, encoding="utf-8")
        with Browser() as browser:
            nodes = browser.view(path, pixels=True)["nodes"]
    print("| # | How the text is hidden | A reader sees it as | Style rules say | Right? | Pixel check says | Right? |")
    print("|---|---|---|---|---|---|---|")
    score = {"rules": [0, 0, 0, 0], "pixels": [0, 0, 0, 0]}  # new methods caught, hidden rows caught, hidden rows, false alarms
    for index, (label, truth, _markup) in enumerate(BLIND_SPOTS, start=1):
        hits = [n for n in nodes if f"S{index:02d}" in n["sample"]]
        node = hits[0] if hits else {"reasons": [], "inv": 0, "paint": "painted"}
        is_visible = truth.startswith("visible")
        cells = []
        for name, flagged, says in (
            ("rules", bool(node["reasons"]), "not rendered (" + ", ".join(node["reasons"]) + ")" if node["reasons"] else "visible"),
            ("pixels", node["paint"] != "painted", node["paint"]),
        ):
            if node["inv"]:
                says += f", {node['inv']} invisible characters counted"
            right = (not flagged) if is_visible else flagged
            if is_visible:
                score[name][3] += flagged
            else:
                score[name][1] += right
                score[name][2] += 1
                score[name][0] += right and index <= 13
            cells += [says, "yes" if right else "no"]
        print(f"| {index} | {label} | {truth} | " + " | ".join(cells) + " |")
    print()
    for name, title in (("rules", "Style rules"), ("pixels", "Pixel check")):
        new, caught, hidden, alarms = score[name]
        print(
            f"{title}: new hiding methods caught, {new} of 13. Hidden or illegible rows caught, {caught} of {hidden}. "
            f"Visible rows wrongly flagged, {alarms}."
        )


# --------------------------------------------------------------------------- files mode


def alnum(text: str) -> str:
    """Lower-case letters and digits only, so wrapping and Markdown escaping cannot hide a match."""
    return re.sub(r"[^a-z0-9]", "", text.lower())


def hidden_fact_probes(html: str, visible_text: str, limit: int = 20) -> list[str]:
    """Values from ix:hidden that a reader cannot see: used to test whether an extractor passes the header."""
    from bs4 import BeautifulSoup

    soup = BeautifulSoup(html, "lxml")
    seen = alnum(visible_text)
    probes: list[str] = []
    for hidden in soup.find_all("ix:hidden"):
        for fact in hidden.find_all(True):
            value = alnum(fact.get_text(" "))[:60]
            if len(value) >= 6 and value not in seen and value not in probes:
                probes.append(value)
    return probes[:limit]


ONLY: set[str] | None = None
PIXELS = False


def measure(path: Path, browser: Browser) -> dict:
    from bs4 import BeautifulSoup, Comment

    html = path.read_text(encoding="utf-8", errors="replace")
    soup = BeautifulSoup(html, "lxml")
    all_text = norm(soup.get_text(" "))
    header_text = norm(" ".join(h.get_text(" ") for h in soup.find_all("ix:header")))
    comments = [norm(c) for c in soup.find_all(string=lambda s: isinstance(s, Comment))]
    comment_chars = sum(len(c) for c in comments)
    view = browser.view(path, pixels=PIXELS)
    nodes = view["nodes"]
    rendered = sum(n["n"] for n in nodes if not n["reasons"])
    in_header = sum(n["n"] for n in nodes if n["inHeader"])
    hidden_outside = [n for n in nodes if n["reasons"] and not n["inHeader"]]
    by_reason: dict[str, int] = {}
    for n in hidden_outside:
        for reason in n["reasons"]:
            by_reason[reason] = by_reason.get(reason, 0) + n["n"]
    visible_text = norm(" ".join(n["sample"] for n in nodes if not n["reasons"]) + " " + view["innerText"])
    probes = hidden_fact_probes(html, visible_text)
    # Text that is in the document but not rendered, outside the header: does an extractor pass it too?
    outside_probes = []
    for n in sorted(hidden_outside, key=lambda n: -n["n"]):
        flat_sample = alnum(n["sample"])[:40]
        if len(flat_sample) >= 20 and flat_sample not in outside_probes:
            outside_probes.append(flat_sample)
    outside_probes = outside_probes[:10]
    passes = {}
    for name, func in EXTRACTORS:
        if ONLY is not None and name not in ONLY:
            continue
        try:
            out = norm(func(html))
        except ImportError:
            continue
        except Exception as exc:
            passes[name] = f"error:{type(exc).__name__}"
            continue
        flat = alnum(out)
        hit = sum(1 for p in probes if p in flat)
        passes[name] = {
            "chars": len(out),
            "probes_found": hit,
            "probes": len(probes),
            "outside_found": sum(1 for q in outside_probes if q in flat),
            "outside_probes": len(outside_probes),
        }
    pixel = {}
    if PIXELS:
        unpainted = [n for n in nodes if not n["inHeader"] and n["paint"] != "painted"]
        by_verdict: dict[str, int] = {}
        for n in unpainted:
            by_verdict[n["paint"]] = by_verdict.get(n["paint"], 0) + n["n"]
        differ = [n for n in nodes if not n["inHeader"] and bool(n["reasons"]) != (n["paint"] != "painted")]
        pixel = {
            "unpainted_outside_header_chars": sum(n["n"] for n in unpainted),
            "unpainted_outside_header_by_verdict": by_verdict,
            "unpainted_header_nodes_painted": sum(1 for n in nodes if n["inHeader"] and n["paint"] == "painted"),
            "checks_differ_nodes": len(differ),
            "checks_differ_chars": sum(n["n"] for n in differ),
            "checks_differ_samples": [
                {"rules": n["reasons"], "pixels": n["paint"], "text": n["sample"][:120]}
                for n in sorted(differ, key=lambda n: -n["n"])[:8]
            ],
        }
    return {
        **pixel,
        "file": path.name,
        "bytes": path.stat().st_size,
        "inline_xbrl": bool(soup.find("ix:header")),
        "text_nodes": len(nodes),
        "text_nodes_outside_header": sum(1 for n in nodes if not n["inHeader"]),
        "extracted_chars": len(all_text),
        "ix_header_chars": len(header_text),
        "ix_header_chars_dom": in_header,
        "rendered_chars": rendered,
        "comment_chars": comment_chars,
        "comment_samples": [c[:160] for c in comments[:3]],
        "hidden_outside_header_chars": sum(n["n"] for n in hidden_outside),
        "hidden_outside_header_by_reason": by_reason,
        # Zero-width and tag characters render as nothing wherever they sit. The classifier works on whole
        # text nodes, so it cannot see the ones inside a visible node. Count them separately.
        "invisible_codepoints": sum(n["inv"] for n in nodes if not n["inHeader"]),
        "invisible_codepoints_in_visible_nodes": sum(n["inv"] for n in nodes if not n["reasons"]),
        "hidden_outside_header_samples": [
            {"reasons": n["reasons"], "text": n["sample"]} for n in sorted(hidden_outside, key=lambda n: -n["n"])[:8]
        ],
        "extractors": passes,
    }


def run_files(paths: list[Path], out_json: Path | None) -> None:
    rows = []
    sink = out_json.open("w", encoding="utf-8") if out_json else None
    with Browser() as browser:
        for path in paths:
            try:
                row = measure(path, browser)
            except Exception as exc:
                row = {"file": path.name, "error": f"{type(exc).__name__}: {exc}"[:200]}
            rows.append(row)
            if sink:  # one JSON object per line, flushed, so a long run can be read while it works
                sink.write(json.dumps(row) + "\n")
                sink.flush()
            print(f"measured {path.name}", file=sys.stderr)
    if sink:
        sink.close()
    ok = [r for r in rows if "error" not in r]
    ix = [r for r in ok if r["inline_xbrl"]]
    print(f"documents measured: {len(ok)} (errors: {len(rows) - len(ok)}); with an Inline XBRL header: {len(ix)}")
    if ix:
        shares = [r["ix_header_chars"] / r["extracted_chars"] for r in ix if r["extracted_chars"]]
        print(
            "share of extracted text that sits in the hidden header, Inline XBRL documents: "
            f"median {statistics.median(shares):.1%}, min {min(shares):.1%}, max {max(shares):.1%}"
        )
    outside = [r for r in ok if r["hidden_outside_header_chars"] > 0]
    print(f"documents with non-rendered text nodes outside the header: {len(outside)}")
    inside = [r for r in ok if r["invisible_codepoints_in_visible_nodes"] > 0]
    print(f"documents with invisible characters inside visible text: {len(inside)}")
    either = [r for r in ok if r["hidden_outside_header_chars"] > 0 or r["invisible_codepoints"] > 0]
    print(f"documents with either: {len(either)}")
    if PIXELS:
        unpainted = [r for r in ok if r["unpainted_outside_header_chars"] > 0]
        print(f"pixel check: documents with text outside the header that is not plainly painted: {len(unpainted)}")
        differ = [r for r in ok if r["checks_differ_nodes"] > 0]
        print(f"pixel check: documents where the two checks differ on at least one text node: {len(differ)}")
    withc = [r for r in ok if r["comment_chars"] > 0]
    print(f"documents with HTML comments: {len(withc)}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = parser.add_subparsers(dest="mode", required=True)
    sub.add_parser("fixture", help="run every extractor over the synthetic document")
    sub.add_parser("blindspots", help="run the visibility classifier over further ways to hide text")
    files = sub.add_parser("files", help="measure filings already on disk")
    files.add_argument("paths", nargs="+", type=Path)
    files.add_argument("--json", type=Path, default=None, help="write per-document results here, one JSON object per line")
    files.add_argument("--only", action="append", default=None, help="extractor name to run; repeat for several")
    files.add_argument("--no-extractors", action="store_true", help="measure the split only, which is much faster")
    files.add_argument("--pixels", action="store_true", help="also decide visibility from screenshots")
    args = parser.parse_args()
    if args.mode == "fixture":
        run_fixture()
    elif args.mode == "blindspots":
        run_blindspots()
    else:
        global ONLY, PIXELS
        ONLY = set() if args.no_extractors else (set(args.only) if args.only else None)
        PIXELS = args.pixels
        run_files(args.paths, args.json)


if __name__ == "__main__":
    main()
