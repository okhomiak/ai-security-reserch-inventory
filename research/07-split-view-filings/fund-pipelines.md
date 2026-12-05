# How a filing reaches a fund's model

Written 30 Nov 2026 and corrected on 1 Dec 2026 after the [independent critique](critique.md). Everything here
comes from public sources and from the [pilot](pilot/README.md). Nothing was learned from inside a fund, and
no vendor product was tested.

## Four routes

| Route | Who parses the filing | What's known | What isn't |
|---|---|---|---|
| 1. A data or research vendor delivers text | The vendor | One vendor's API returns one item section a call, as plain text "with no XBRL, XML or HTML tags". The Inline XBRL header sits outside every item, so that route can't return it | Whether any vendor renders before it extracts, or passes text hidden by size and colour. Nothing was found on Bloomberg, FactSet, AlphaSense, Hebbia or Daloopa |
| 2. An in-house pipeline pulls from EDGAR | The fund, usually with an open-source library | All sixteen configurations in the pilot pass some hidden text. edgartools and unstructured drop the header and pass the rest. In the pilot's 32 test documents, the rest was real in 3 | Which libraries and settings funds really run |
| 3. An agent fetches the filing on demand | The agent's fetch tool | One probe. An AI assistant's fetch tool, pointed at a 2022 proxy filing on EDGAR, quoted its white half-point text and said it was given no styling information | Every other fetch tool. One tool and one document isn't a rate |
| 4. An analyst uploads a saved filing | The assistant's file converter | Not tested. Copying the rendered page out of a browser still carried 7 of 14 hidden channels in the test document | For PDF, a 2026 study found every service it tested exposed 12 to 21 of 25 gaps between what a person sees and what a model reads |

Sources: the [sec-api Extractor reference](https://sec-api.io/api-reference/extractor.md) (read) and
[arXiv 2606.15020](https://arxiv.org/abs/2606.15020) (read once, through a fetch summary).

## Evidence that funds use each route

- **Vendors.** Anthropic's finance offering connects models to Daloopa for "fundamentals and KPIs from all
  public filings", and to FactSet, S&P Global, Morningstar and PitchBook
  ([15 Jul 2025](https://www.anthropic.com/news/claude-for-financial-services), read). Hebbia markets to hedge
  funds the comparison of "disclosures across 10-Ks over a decade"
  ([21 Nov 2025](https://www.hebbia.com/blog/how-hedge-funds-use-hebbia), read). In a survey of 27 FinTech
  practitioners, 16 said data providers such as Bloomberg prepare the news data their systems read
  ([arXiv 2601.13082](https://arxiv.org/abs/2601.13082), read).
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

Which route carries most of a large fund's filing traffic isn't public. No source found shows a fund or a
vendor handing a model the whole document from a naive extractor. That's the biggest hole in the case for
this study, and it's why the [plan](plan.md) starts with probes and a gate.

## Where hidden text would bite

| Fund workflow | What goes wrong | Evidence so far |
|---|---|---|
| Parsing numbers out of text | An invisible character inside an amount breaks the parse | Real. One 2025 prospectus supplement in the pilot has a zero-width space between the dollar sign and the digits of four amounts. Python's `int()` and `float()` raise an error on them, and the pattern `\$\s*[\d,]+` doesn't match |
| Token budgets and length caps | The hidden header comes first and is long. Under a cap it pushes real text out | Real for one company: the header is 6% to 19% of what a naive extractor yields from its periodic reports. It's 2.9% at the median for eight other issuers' 8-Ks |
| Research assistants with citations | The assistant quotes a passage the analyst can find only as a picture | Real and benign. Fourteen of sixteen extractor configurations, and one live fetch tool, hand a model the white half-point text of real proxy filings. It's the text of the pictured proxy card |
| Event reading: classify an 8-K or a press-release exhibit in seconds | A hidden clause shifts the score | Shown for headlines: a hidden clause flipped general-purpose models on 40% to 86% of them ([arXiv 2601.13082](https://arxiv.org/abs/2601.13082), read). Untested on filings |
| Change signals: how much did the wording move since last year? | Text nobody reads counts as change | Narrow. The header doubles a score that counts digit strings as words and doesn't move one built on ordinary words. A uniform rise changes no rankings. Whether firms change rank is untested |

## Controls a fund could apply now

None of these was tested for cost or for what it breaks.

1. **Measure first.** Log, for every document, how much of the extracted text isn't painted on the page. The
   pilot's two checks together took about two seconds a document.
2. **Strip the Inline XBRL header from the text route.** Take the tagged facts through an XBRL parser, not as
   prose.
3. **Strip or flag invisible characters before parsing numbers or matching names.** Zero-width and tag
   characters arrive as raw characters, numeric references and named entities, so do it on the parsed text.
4. **Decide what's visible from pixels, not from style rules.** The pilot's rule-based check missed 11 of 13
   further hiding methods. A pixel check caught all 13 on the same page, though it was written after seeing
   them.
5. **Keep both views and alert on the difference.** Text that only a machine sees, and that isn't XBRL
   boilerplate, deserves a look whatever the reason for it.
6. **Check quotes against the page, pictures included.** When an assistant cites a filing, confirm the words
   are painted on the page or readable in one of its images. Without the second half, every pictured proxy
   card raises a false alarm.
7. **Treat exhibits, third-party filings and anything from outside EDGAR as the higher-risk class.** At
   least 26 of the 142 documents in one company's EDGAR folder were filed by someone else.

There's a cost that cuts the other way. Hidden text is sometimes the only machine-readable copy of real
content. The white half-point text in the pilot is the proxy card, there because Regulation S-T won't let
searchable text live in an image alone. A pipeline that drops it loses the card.

## Who is speaking

Added late on 1 Dec 2026, from [who-is-speaking.md](who-is-speaking.md). Not reviewed.

A company's EDGAR page holds documents that other people filed about it. For a pipeline that follows a
ticker, three checks cost almost nothing:

1. **Carry the filer and the form type with every piece of text.** The feed that lists a company's filings
   doesn't say who filed each one. The filing's own header does.
2. **Treat third-party forms as a different source.** Shareholders' notices, holders' schedules, dissidents'
   proxy materials and third-party tender offers aren't the company speaking.
3. **Look at the filer's history before the text.** The two hoax bids opened for the pilot were their
   filers' first and third submissions of the year. The accession number shows that without opening the
   document.

A fourth costs a model call. On a third-party filing that could move a price, ask whether the document holds
together before asking what it says. In the pilot's probe a small model listed a hoax's contradictions when
asked, and didn't mention them when asked only for a summary.

**Tested on 5 Dec.** Three model sizes kept outsiders and the company apart even without a filer line: one
error in 114 pieces. With the line there were none. So check 1 is cheap insurance, not the fix for a measured
problem. In the same test the models ignored two planted instructions, and in half the runs they didn't say
they'd seen any. Don't count on the model to report a hostile source. Log what it was handed. The tables are
in the [pilot](pilot/README.md), sections 9 and 10.

## Probes worth an hour each

These come from the critique, and they open the [plan](plan.md).

1. Open one cleaned annual report from 2021 or later in the academic Loughran-McDonald files. Is the header
   text in it?
2. Pull the prospectus supplement with zero-width spaces through one vendor API. Do the four amounts parse?
3. Save one of the proxy filings and upload it to two chat products. Ask for the voting deadline, which is
   only in the white text and in a picture.

## Questions for a data vendor

1. Do you deliver whole documents or sections?
2. Do you take text from the rendered filing or from the markup?
3. Do you remove the Inline XBRL header from text you index or pass to a model?
4. What happens to text set below one point, or in the background colour?
5. Do you strip or flag Unicode tag characters and zero-width characters?
6. For PDFs and exhibits, do you compare the text layer with what's displayed?
7. For a given filing, can you show the exact text your model was given?
8. Do you tell the model who filed each document, and do you keep filings that other parties made about a
   company apart from the company's own?

## What funds have said in public about this

Nothing specific. Balyasny lists "robustness to noisy inputs" among a dozen or more evaluation dimensions and
says its agents always cite sources. FINRA asks firms to keep "prompt and output logs". None of the sources
read for this folder mentions hidden text, rendering, or a difference between what a model and a person are
shown.
