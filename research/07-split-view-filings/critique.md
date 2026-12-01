# Independent critique: split-view filings

Reviewed 30 Nov 2026 by an AI reviewer (Claude) in a fresh session with no access to the author's working notes.

How to read this. **Re-run** means I ran the pilot's own scripts on the same 150 files. **Read** means I opened
the page through a fetch tool that returns a summary with short quotes, so check quotes against the original
before reuse. **Listing only** means I saw an abstract or listing page. **Title only** means it appeared in
search results and I didn't open it. I regenerated the pilot's outputs and compared them with `pilot/results/`.

## 1. Verdict

**GO WITH CHANGES**, as a gated first stage of about 40 hours, not the 160-hour plan.

- The gap is open. In 14 searches I found no count of non-rendered text in SEC filings.
- The pilot's numbers reproduce. Two of its four headline readings don't hold as worded. The white text is a
  searchable copy of a picture the reader does see. The doubled change score is a tokeniser artefact that
  falls to 1.00 when only words are counted.
- Fund relevance is unproven. No source shows a fund or vendor giving a model naive whole-document text, and
  both filing libraries delete the header on purpose.
- The plan can't work as written. The classifier misses 11 of 13 further hiding methods I tried, the 0.06%
  bound is wrong for the stratified sample, H5 can't tell a misled model from a better-informed one, and kill
  criterion 1 can never fire.
- Everything found is benign, so today this is a data-quality result. Stage one tests whether it's more.

## 2. Is the gap open?

**Open, and narrowed on two sides.** Nobody I found has measured hidden text in filings. The effect side and
the header are better covered than the folder says.

| Work | What it covers | What it leaves | Checked |
|---|---|---|---|
| Rizvani, Apruzzese, Laskov, [arXiv 2601.13082](https://arxiv.org/abs/2601.13082), 19 Jan 2026 | Hidden-text clauses and homoglyphs in headlines. FinBERT, FinGPT, FinLLaMA and six general-purpose LLMs. A trading backtest with losses "up to 17.7 percentage points". An analysis of scraping libraries and trading platforms. A survey of 27 practitioners | No filings, no census. The folder calls it "an older sentiment model, not an LLM pipeline". The abstract contradicts that | Read (abstract page) |
| Khodayari and others, [arXiv 2604.27202](https://arxiv.org/abs/2604.27202) | 1.2B URLs, 15.3K validated instances on 11.7K pages, about 70% in non-rendered HTML, 5,200 experiments on 13 models | No finance, no filings, instructions only | Read (abstract page) |
| [Stanford EDGAR Filings Dataset](https://huggingface.co/papers/2606.18192), arXiv 2606.18192, 16 Jun 2026 | An 18.5M-filing archive rebuilt as "layout-faithful MultiMarkdown", a 152B-token release, an OCR benchmark | The abstract says nothing on hidden content. Not in the folder. A group that has rebuilt the whole corpus could run this census as a by-product, so count it in the scoop risk | Listing only. arXiv refused four fetches |
| edgartools 6.5.0 and unstructured 0.27.38 | Both delete `ix:header` by design. unstructured's source comment: "Inline XBRL hidden facts, contexts, and units" | Neither handles CSS hiding. Shows practitioners already know the header | Read (installed source) |
| [Loughran-McDonald Stage One parse](https://www3.nd.edu/~mcdonald/Word_Lists_files/Documentation/Documentation_StageOne_10-X_Parse.pdf) | The standard academic cleaning: drop `<XBRL>` blocks and numeric tables, strip tags, keep text | Says nothing on Inline XBRL, so header text may survive in the cleaned corpus. I found nobody who has checked | Read (undated copy) |
| Cao, Jiang, Yang, Zhang, [How to Talk When a Machine is Listening](https://www.nber.org/papers/w27950), NBER w27950 | By its title, corporate disclosure written for machine readers | Visible text. Not in the folder, which leans on a vendor blog and a news piece that "cites no study" | Title only |
| [Google, AI threats in the wild](https://blog.google/security/prompt-injections-web/); [CrackedPDFs](https://arxiv.org/pdf/2607.19396); [a post on financial PDFs](https://dev.to/coridev/hidden-prompt-injections-in-financial-pdfs-and-where-a-scrub-step-fits-1kp8); [edgar-project issue 112](https://github.com/ss9077/edgar-project/issues/112) | By their titles: a web measurement, a PDF benchmark, two practitioner notes on hidden instructions in financial documents | None looks like a count in filings | Title only |

Still open: prevalence by channel, form and filing tool from a random sample; whether public cleaned corpora
and vendor text carry the header; any filing whose hidden text differs in substance from what's shown.

## 3. Does it matter to hedge funds?

**What the evidence supports**

- Funds read filings by model at scale. The Balyasny figures check out (section 7).
- Under naive extraction the header is large in this sample, and the documented academic cleaning has no step
  that would remove it.
- One real 2025 prospectus supplement puts a zero-width space between the dollar sign and the digits of four
  amounts in visible text, as in `&#8203;525,000,000`. That can break a number parser. It's the most
  fund-relevant item in the sample, and the pilot missed it.

**What it doesn't support**

- That any fund or vendor feeds a model naive whole-document text. I found no source either way. sec-api's
  Extractor returns one item section at a time as "formatted plain text with no XBRL, XML or HTML tags"
  ([docs](https://sec-api.io/api-reference/extractor.md), read). The header sits before Item 1, so section
  extraction can't return it. The page is silent on hidden elements. I found nothing on how Bloomberg,
  FactSet, AlphaSense, Hebbia or Daloopa parse.
- That the pilot's pipeline is representative. By the pilot's own probes, either filing library passes hidden
  text in 3 of the 32 test documents and none in the other 29.
- That the white text is a split view. Regulation S-T Rule 304 bars presenting "in a graphic or image file
  information such as text or tables that users must be able to search", and a filing agent says a proxy card
  can't be a graphic "unless the graphics are supported with searchable text"
  ([Toppan Merrill](https://www.toppanmerrill.com/?p=1997), read). In all three documents the white text
  follows an image tag by 46 characters, and nearly all of its wording appears nowhere else in the file (71
  of 76, 48 of 50 and 42 of 42 sampled 40-character runs). The reader sees the card as a picture. A model
  that reads the white text is closer to the reader's view, not further from it. This answers the plan's open
  question, on a filing agent's word: the rule is in Regulation S-T, and I found none in manual chapter 5.
- That Apple is typical. At the median the header is 14.6% of extracted text in Apple's 8-Ks and 2.9% in the
  eight 8-Ks from other issuers.

Three cheap probes would settle more than the census. Open one cleaned 10-K from 2021 or later in the Notre
Dame files. Pull one sec-api section for the filing with zero-width spaces. Upload one saved proxy filing to
two chat products and ask for a quote from the card. For the lab audience the live questions are those upload
and fetch tools, and whether pretraining sets built from EDGAR keep hidden text. Nothing here tests either.

## 4. The pilot, re-run

**What reproduced, exactly**

| Claim | My re-run |
|---|---|
| Fixture matrix, 16 configurations by 14 channels | Identical output |
| 7,248,544 characters, 374,671 in the header, 5.2%; 82 with a header; medians by form | Same. The CSV matches on every numeric column. 51 seconds |
| Header pass in 26 of 26 for ten extractors and 15 for trafilatura; white text through 14 of 16 | Same. It took 2 minutes 15 seconds, not ten |
| Cosines for five annual-report pairs | Same. Unrounded ratios run 1.89 to 2.17, not 1.92 to 2.17 |
| The header is never rendered | Same. All 354,577 header characters in the page have no layout box |

**What didn't**

1. The two "false alarms" are true positives. "Against" and "Abstain" in the 2025 and 2026 proxy statements
   are 7.5pt text with `color: white`. Every ancestor up to the page has a transparent background and no
   background image, and a screenshot of the spot is blank. They're spacer words in a zero-line-height row.
   There's no "classifier error on coloured cells". In my test the classifier passes white text in a coloured
   row as visible, correctly.
2. A third document has zero-width spaces: four, inside visible text. The classifier can't see those. So
   eight of 150 documents carry non-rendered text outside the header, not five.
3. "Other" holds no Forms 3 or 4. It's 19 notices of exempt solicitation, 10 prospectus supplements, 7
   Schedule 13G amendments, 6 Forms SD, 5 free-writing prospectuses, 4 S-8s, 3 letters, 2 S-3ASRs, 2 DEFA14As
   and 2 Iran notices.
4. At least 26 of the 142 "one issuer" documents were written and filed by other parties: shareholder
   proponents, Vanguard and Berkshire Hathaway. That's a channel in its own right (section 5, point 6).
5. The white text's style starts 46 characters after the image tag ends, and its first white character 85
   after. I couldn't get 147 by any measure.
6. Not every extractor ran at defaults. trafilatura is called with `include_comments=False`. The default is
   `True`.

**Classifier blind spots.** I hid a sentence 13 more ways and ran the pilot's classifier unchanged. It caught
two.

| Marked visible, wrongly | Caught |
|---|---|
| The screen-reader pattern (1px box, `overflow:hidden`, `clip`); `clip-path:inset(100%)`; lines cut off by a short `overflow:hidden` box; text under an opaque white box; near-white `#f2f2f2`; `transform:scale(0.1)`; black on a black background image; 2px text and 3px pale grey text, both illegible; `-webkit-text-fill-color:transparent`; `filter:opacity(0)` | `text-indent:-9999px`; a block at `left:30000px` |

It also counts invisible code points inside a visible node as rendered, never measures `alt` or `title` text
in real files, and flags readable white text that sits over a dark sibling box. I can't say which of these
methods EDGAR accepts. The manual bars raw extended characters and allows numeric references (read), so the
fixture's tag-character channel is untested as a filing.

**The similarity result.** The header is 57% to 60% digit strings: dates, and the company's EDGAR identifier
repeated once per XBRL context. In the first pair the token `2021` alone supplies 42% of the squared distance.
The score mostly measures that the year changed.

| Tokens counted | Text | Machine view over reader view: range (median) |
|---|---|---|
| Letters and digits, raw counts (the pilot) | Whole document | 1.89 to 2.17 (1.97) |
| Letters and digits, raw counts | Numeric tables dropped, as Lazy Prices does | 2.08 to 2.40 (2.15) |
| Letters only | Whole document | 1.01 to 1.67 (1.28) |
| Letters and digits, log-scaled counts | Whole document | 0.99 to 1.09 (1.03) |
| Standalone words only | Either | 1.00 in all five pairs |

A fair reading. Cosine on raw counts is one of the four measures in Lazy Prices (read), and the doubling
survives that paper's table rule. But the paper sorts firms into quintiles, so an inflation that hits every
firm changes nothing, and five pairs from one issuer can't show re-ranking. Once only words count, the effect
is nil. "It moves a number a fund would compute" isn't shown. "It doubles one naive score, through year
tokens" is.

**Overstated**

- "Every extractor passes hidden text." True and expected, because none of them computes styles. Sixteen
  configurations are 13 libraries on a few shared parsers, and the closest paper already looked at scraping
  libraries.
- "That white text reaches the model." True, but it's a copy of what the reader sees.
- "About one character in six" of a quarterly report. That's Apple.
- The 95% interval on 5 of 150. The arithmetic is right (Wilson, 1.4% to 7.6%). An interval on a convenience
  sample means nothing, and the count is 8.

## 5. The plan

What holds: the plan is candid about its limits, its access and ethics rules are right, and every sum I
recomputed is correct. What doesn't, in order of importance:

1. **The instrument can't yet say what a reader sees.** Property rules missed 11 of 13 methods here and can't
   credit text the reader sees in a picture. Decide visibility from pixels: render the page, read it by
   character recognition, and call a span hidden only if its words aren't in what was read. Match loosely, by
   word overlap. The plan's exact match on letters and digits will flag every card with one recognition
   error. Count invisible code points separately, wherever they sit.
2. **H5 can't carry the security claim.** A different answer on the machine view doesn't show that the model
   was misled. For the proxy cards the machine view is the better-informed one. The outcome "any of 21 answers
   differs" also breaks the power statement. I reproduce the plan's figures (75% and 92% at 200, 78% at 600
   for a rise to 5%). But 2% noise per document means 0.1% per answer. At 1% per answer the noise is 19%. A
   six-point rise at 20% noise has 26% power at 200 and needs about 800. The two groups of 100 are different
   populations, and each alone has 37% power for 2% against 8%. Under the 8,000-token cap the header also
   pushes visible text out, which mixes content with truncation. Drop the three-way comparison. Keep the
   planted arm with a canary fact. Its outcome has a ground truth, the canary is in the answer or it isn't,
   and a proportion with an interval is all the statistics it needs.
3. **The bound is wrong for the design.** Zero in 5,000 gives 0.06% only for a simple random sample. With 500
   per form family, the pooled bound is about three times the largest family's share, divided by 500. If one
   family holds half of all documents, that's 0.3%. The simplest fix needs no weights. Draw 3,000 at random
   for the pooled rate, top up proxy materials and exhibits for H3, and report the two parts separately.
4. **Three hypotheses can't fail in a useful way.** H1 is already true on zero-width spaces and spacer words.
   State it per class, and for words, not characters. H4 is near-certain under the pilot's tokeniser, because
   every header carries dated contexts. Under word tokenisers the median rise on these five pairs is 28%, 17%
   or nil, so the 25% line decides nothing until the measure is fixed in advance. Test what a fund cares
   about: across about 200 firms, do quintile ranks differ between the two views? H3's "no difference" isn't
   a refuter at 500 a stratum, where 1% against 3% has about 60% power. Report rates with intervals.
5. **Kill criterion 1 can't fire.** It fires only if there's no hidden text beyond the header and no rise in
   the change score. The pilot already has both. The brief's own strongest argument against is that only
   boilerplate turns up. Make that the stop: if the random sample and the phrase search show only the four
   benign classes, write the hygiene note and stop before any model work.
6. **The frame misses a channel and miscounts requests.** Third parties file documents onto an issuer's page
   with no hijack needed, and the pilot's sample holds at least 26. Add "filer is not the subject company" as
   a stratum, and as a row in the brief's threat table. The quarterly form index lists filings, not documents,
   so exhibit strata need each filing's index: 10,000 requests and 83 minutes, not 42. Ownership forms are
   XML, and I believe recent beneficial-ownership schedules are too, so "HTML" strata need a filter.
7. **The labelled set can't measure precision.** Three hundred random nodes will hold almost no hidden ones.
   Label every flagged node, a sample of unflagged ones, and planted positives. Criterion 3's 95% needs a few
   hundred positives to mean anything.
8. **The hours are short for the scope.** The sum is right (160). The first two weeks, 20 hours, hold the
   5,000-document sample, the labelled set and a phrase search that has no hours at all. The pixel
   instrument, the two-stage frame, the SEC viewer and PDF exhibits aren't costed. "Every hit read" is
   unbounded for phrases like "do not mention" and "system prompt". Cut PDF exhibits, the viewer, the 50,000
   run and the three-way model test.
9. **Budget.** The sums hold: 1,800 calls, 14.4M tokens, $3.60 to $43.20. "About $58" assumes $1 and $3 per
   million, which the plan doesn't say. It's small either way.
10. **Ethics and law.** Sound. Add third-party filers to the notify-first rule. Send the list of channels seen
    in accepted filings to the SEC before release, because it's a recipe as well as a finding.

**A first stage that fits, about 40 hours.** The three probes from section 3 (6 hours). A simple random sample
of 3,000 documents from 2024 to 2026, drawn through filing indexes (10). A pixel-based check with a labelled
set (14). A capped phrase search from 2023 on (5). A gate memo (5). Go on only if a path people use passes
hidden text to a model, and either the sample shows something beyond the benign classes or a planted fact
survives a real pipeline end to end.

## 6. Errors found

| File | The claim as written | What's wrong | Correction | Source |
|---|---|---|---|---|
| pilot/README.md | "Two flags look wrong ... a classifier error on coloured cells ... five documents ... and two false alarms" | Both are white text on a white page | Seven flagged, all real. With the missed document, eight of 150 | Re-run, computed styles, screenshot |
| plan.md, fund-pipelines.md | "The pilot's false alarm on coloured table cells has to go"; "The pilot's classifier had them" | No false alarm occurred in the sample | The real faults are misses (section 4) | Re-run and my test page |
| pilot/README.md | "'Other' is mostly Forms 3 and 4" | It holds none | See section 4, point 3 | File contents |
| README.md, pilot/README.md | "142 filings from one issuer"; "One issuer supplies 142 of 150 documents" | They're documents, and at least 26 were filed by other parties | "142 documents from one company's EDGAR folder, at least 26 filed by others" | File contents |
| pilot/README.md | White text "starts 147 characters after an image tag" | Not reproducible | 46 characters after the tag to the style, 85 to the text. Same template in all three | File offsets |
| pilot/README.md | "Two prospectus supplements carry 291 and 411 zero-width spaces" | A third carries four, inside visible amounts | Three documents | Raw file search |
| README.md, pilot/README.md, plan.md | Ratios of "1.92 to 2.17"; "a rise of 92% to 117%" | Computed from rounded scores | 1.89 to 2.17, a rise of 89% to 117% | Re-run |
| README.md, pilot/README.md | "It moves a number"; "a number a fund would compute" | Shown for one tokeniser only. Nil for words | "Doubles a raw-count score through year tokens" | My variants |
| prior-work.md, fund-pipelines.md | On 2601.13082: "An older sentiment model, not an LLM pipeline"; "Untested on filings and on current models" | The abstract lists six general-purpose LLMs and three finance models, with a trading backtest | Describe it as the closest effect study in finance | arXiv abstract, read |
| plan.md | "Zero cases in 5,000 puts a rate under 0.06%"; H2 "under 0.06% at 95% confidence" | True for a simple random sample, not for 500 per family | Bound is about 3 x largest share / 500 | Arithmetic |
| plan.md | Power from "2% noise" | The sums are right. The noise level isn't plausible for 21 exact-match answers | See section 5, point 2 | Exact computation |
| plan.md | "About $58 in input tokens" | Follows only from $1 and $3 per million, which aren't stated | State the two prices | Arithmetic |
| pilot/README.md | "Every extractor ran with default settings" | trafilatura didn't | Say so, or use the default | Script and library signature |
| README.md, pilot/README.md | "The two libraries built for filings" | unstructured is a general document library with one Inline XBRL rule | "edgartools, and unstructured, which has a rule for the header" | Installed source |
| plan.md | Open question: is white text "in the EDGAR manual's rules on graphics?" | Answerable now | Regulation S-T Rule 304, on searchable text. Not in chapter 5 as read | Toppan Merrill and the manual, read |

## 7. Claims spot-checked

| Claim (file) | Source | Result |
|---|---|---|
| Lazy Prices: 34 to 58 basis points a month (README, prior-work) | [NBER digest](https://www.nber.org/digest/nov18/w25084.shtml), read | Confirmed: "between 34 and 58 basis points per month" |
| 188 basis points a month for risk-factor changes (README, prior-work) | Digest, and [the paper](https://www.nber.org/papers/w25084.pdf), first 100,000 characters read | Confirmed. The paper says "up to 188" |
| Its sample starts in 1995 (prior-work) | Both | Confirmed: 1995 to 2014, so before Inline XBRL |
| Balyasny: about 95% of roughly 180 teams (README, prior-work) | [OpenAI page](https://openai.com/index/balyasny-asset-management), read | Confirmed. Dated 6 Mar 2026 |
| Balyasny quotes: "filings, research, and earnings", "tens of thousands of documents", "robustness to noisy inputs", "always cite sources" (README) | Same | Confirmed. The page has "always cites sources" and "12+ dimensions" |
| Header "should appear as the child of a `<div>` element with style attribute display:none" (README) | [Manual chapter 5](https://www.sec.gov/files/edgar/filermanual/edgarfilermmanual-vol2-c5.pdf), June 2025, read | Confirmed, section 5.2.5.13 |
| Hidden facts "not intended for display in an Internet browser"; the rules say "should" throughout (README) | Same | First part confirmed. One rule in 5.2.5.14 says "must": the `-sec-ix-hidden` value must resolve to a hidden fact's id |
| Style attribute allowed, no CSS property prohibited, scripts and external references barred (README, prior-work) | Same | Confirmed for the 100,000 characters read |
| Chapter 5 is 104,013 characters (prior-work) | My fetch | Confirmed |
| Web census: 1.2 billion URLs, 15,387 instructions, 11,722 pages, about 70% non-rendered, 5,200 tests, up to 8% (README, prior-work) | arXiv abstract, read | Confirmed in rounded form: 15.3K and 11.7K. "2,042 hosts" and "0.6%" aren't in the abstract. The date is unresolved: the page as summarised gives 1 May 2026 for version 1, the folder 29 Apr |
| 2601.13082: 65.6% of headlines flipped by a clause in a `display:none` span; four scraping libraries (README, prior-work) | arXiv abstract, read | Hidden-text clauses and the date confirmed. The three details aren't in the abstract. "Older sentiment model": wrong |
| "Both filing libraries strip the XBRL header for a reason" (README) | Installed source | Confirmed for both |
| arXiv 2611.28763, 2605.28999, 2508.17884 and the NeurIPS 2026 paper exist under those titles (prior-work) | Search listings | Confirmed. Title only |

## 8. What I could not check

- arXiv 2606.15020 and 2610.26438, and the bodies of 2601.13082 and 2604.27202. arXiv rate-limited me.
- Hedgeweek, Hebbia, DFIN, Bloomberg Law, Microsoft, the tokenised-deposits post, FINRA, Anthropic, the
  vendor help page, the two SEC cases and the EDGAR Next notice. All unopened.
- What the Cao paper and the Stanford dataset paper say beyond their titles and one abstract.
- Whether the 150 files match EDGAR, and what the proxy pictures show. The images aren't on disk.
- Which hiding methods EDGAR accepts, and whether it accepts numeric references for tag characters.
- Any vendor parser or chat product. Whether the Notre Dame cleaned files hold header text.
- Whether Lazy Prices counts numbers as terms. I read just over half the paper, through a summary.
- Whether Regulation S-T says what the filing agent quotes. I read the agent's page, not the rule.
- How common white padding characters are in other issuers' tables. A guess of mine. Not in this sample.
- What EDGAR's full-text search indexes.

## 9. Searches and pages

Run on 30 Nov and 1 Dec 2026. Fourteen searches:

1. hidden text SEC EDGAR filings LLM "prompt injection" OR "invisible text" OR "non-rendered" inline XBRL
2. "ix:header" OR "ix:hidden" remove before text extraction 10-K LLM RAG
3. "How to Talk When a Machine Is Listening"; firms tailor 10-K for LLM readers
4. Regulation S-T Rule 304 "may not present in a graphic or image file" EDGAR searchable text
5. Loughran McDonald "Stage One" 10-X parse inline XBRL; "Lazy Prices" text cleaning
6. sec-api OR AlphaSense OR Hebbia OR Daloopa, how SEC filing HTML is parsed for LLMs
7. "SEC filing" OR "10-K" OR "8-K" hidden instructions for AI found, "ignore previous instructions"
8. inline XBRL "hidden facts" OR "ix:hidden", SEC staff observations, data quality
9. arXiv 2026 LLM agents read SEC filings raw HTML, hidden content, text similarity contamination
10. "Stanford EDGAR Filings Dataset" layout-faithful, hidden elements, inline XBRL
11. "Indirect Prompt Injection in the Wild" 1.2 billion URLs 15,387
12. EDGAR Filer Manual chapter 5 "ix:header" "display:none" 5.2.5.13 (sec.gov only)
13. SSRN 2026 firms manipulate LLMs reading 10-K, "hidden text" OR "invisible text" OR "white text"
14. "inline XBRL" textual analysis 10-K measurement error, contaminated by XBRL tags

Fourteen fetch attempts. Ten pages read: the Stage One parse documentation, the NBER digest, the sec-api
Extractor reference, the Toppan Merrill article, the OpenAI page on Balyasny, the Lazy Prices paper (first
100,000 of 181,839 characters), the arXiv abstracts of 2604.27202 and 2601.13082, the Hugging Face page for
2606.18192, and manual chapter 5 (first 100,000 of 104,013 characters). Four attempts on arXiv 2606.18192
failed on a rate limit.

Local checks: both pilot scripts re-run on the same files, plus my own scripts for token variants, the extra
hiding methods, power, and file contents. Scratch files are in the session's `sv/critic/` directory, outside
the repository.
