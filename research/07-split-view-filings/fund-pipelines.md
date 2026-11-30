# How a filing reaches a fund's model

Written 30 Nov 2026. Everything here comes from public sources and from the [pilot](pilot/README.md). Nothing
was learned from inside a fund, and no vendor product was tested.

## Four routes

| Route | Who parses the filing | What the pilot says | What isn't known |
|---|---|---|---|
| 1. A data or research vendor delivers text | The vendor | Nothing. No vendor parser was tested | Whether vendors render before they extract, strip the XBRL header, or pass text hidden by size and colour |
| 2. An in-house pipeline pulls from EDGAR | The fund, usually with an open-source library | All sixteen configurations pass some hidden text. The two filing libraries strip the header and pass the rest | Which libraries and settings funds really run |
| 3. An agent fetches the filing on demand | The agent's fetch tool | Not tested | What the fetch tools of chat products and research agents convert and keep |
| 4. An analyst uploads a saved filing | The assistant's file converter | Not tested. Copying the rendered page out of a browser still carried 7 of 14 hidden channels | For PDF, a 2026 study found every service it tested exposed 12 to 21 of 25 gaps between what a person sees and what a model reads |

The PDF figure is from [arXiv 2606.15020](https://arxiv.org/abs/2606.15020) (read on 30 Nov 2026 through a
fetch summary).

## Evidence that funds use each route

- **Vendors.** Anthropic's finance offering connects models to Daloopa for "fundamentals and KPIs from all
  public filings", and to FactSet, S&P Global, Morningstar and PitchBook
  ([15 Jul 2025](https://www.anthropic.com/news/claude-for-financial-services), read). Hebbia markets to hedge
  funds the comparison of "disclosures across 10-Ks over a decade"
  ([21 Nov 2025](https://www.hebbia.com/blog/how-hedge-funds-use-hebbia), read).
- **In-house.** Balyasny's 20-person Applied AI team built its own research system on a mix of internal
  models and a frontier model. About 95% of its investment teams use it
  ([OpenAI case study, 6 Mar 2026](https://openai.com/index/balyasny-asset-management), read). The page
  doesn't say how filings are parsed.
- **Agents.** Citadel says it keeps "strict controls" so agents stay within designated environments, and a
  Bridgewater speaker says keeping autonomous agents from exposing the firm to security or operational risks
  "remains an unresolved challenge"
  ([Hedgeweek, 28 Oct 2026](https://hedgeweek.com/news/citadel-bridgewater-and-man-group-expand-ai-use-but-warn-against-overreliance),
  read).
- **Uploads.** No fund-specific source. FINRA names summarisation and information extraction as the top
  generative AI use at member firms
  ([2026 oversight report](https://finra.org/rules-guidance/guidance/reports/2026-finra-annual-regulatory-oversight-report/gen-ai),
  read).

Which route carries most of a large fund's filing traffic isn't public. That's the biggest hole in the case
for this study, and it's stated in the [brief](README.md).

## Where hidden text would bite

| Fund workflow | What goes wrong | Evidence so far |
|---|---|---|
| Change signals: how much did the wording move since last year? | Text nobody reads counts as change | Pilot: the hidden header roughly doubles a simple change score in five of five annual-report pairs |
| Event reading: classify an 8-K or a press-release exhibit in seconds | A hidden clause shifts the score | Simulated on headlines with an older sentiment model: 65.6% flipped ([arXiv 2601.13082](https://arxiv.org/abs/2601.13082), read). Untested on filings and on current models |
| Research assistants: summaries and answers with citations | The assistant quotes a passage the analyst can't find in the filing they open | Pilot: 14 of 16 extractor configurations hand a model white half-point text from real proxy filings. No model was run on it |
| Structured extraction: numbers into a model or a database | Header facts repeat reported values in machine form | Not tested |

## Controls a fund could apply now

None of these was tested for cost or for what it breaks.

1. **Measure first.** Log, for every document, how much of the extracted text a browser doesn't render. The
   pilot did it in about a third of a second per document.
2. **Strip the Inline XBRL header from the text route.** Take the tagged facts through an XBRL parser, not as
   prose.
3. **Extract from the rendered page for anything that feeds a model.** Drop text with no layout box, a font
   under about 2 pixels, near-zero contrast or a position off the page. Expect false alarms. The pilot's
   classifier had them.
4. **Normalise Unicode.** Remove or flag tag characters and zero-width characters.
5. **Keep both views and alert on the difference.** Text that only a machine sees, and that isn't XBRL
   boilerplate, deserves a look whatever the reason for it.
6. **Check quotes.** When an assistant cites a filing, confirm that the quoted words appear in the rendered
   text.
7. **Treat exhibits and anything from outside EDGAR as the higher-risk class.**

There's a cost that cuts the other way. Hidden text is sometimes the only machine-readable copy of real
content. The white half-point text in the pilot is the proxy card. A pipeline that drops it loses the card.

## Questions for a data vendor

1. Do you take text from the rendered filing or from the markup?
2. Do you remove the Inline XBRL header from text you index or pass to a model?
3. What happens to text set below one point, or in the background colour?
4. Do you strip or flag Unicode tag characters and zero-width characters?
5. For PDFs and exhibits, do you compare the text layer with what's displayed?
6. For a given filing, can you show the exact text your model was given?

## What funds have said in public about this

Nothing specific. Balyasny lists "robustness to noisy inputs" among more than a dozen evaluation dimensions
and says its agents "always cite sources". FINRA asks firms to keep "prompt and output logs". None of the
sources read for this folder mentions hidden text, rendering, or a difference between what a model and a
person are shown.
