# Study plan: split-view filings

Draft v0.1, 30 Nov 2026. The [pilot](pilot/README.md) has run. Nothing else has. This is the starting point
for the study, not a commitment.

## Research questions

- **RQ1. Prevalence.** What share of filings and exhibits carry non-rendered text beyond the Inline XBRL
  header, by channel, form type, year and filing tool?
- **RQ2. Content.** What is that text? Does any of it differ in substance from what's rendered, or address a
  model?
- **RQ3. Pass-through.** Which parsers that funds use on filings hand it to a model?
- **RQ4. Effect.** Does it change what a text signal or a model concludes?
- **RQ5. Control.** What does extracting from the rendered page cost, and what does it break?

## Hypotheses and what would refute them

| | Hypothesis | Refuted if | What the pilot says |
|---|---|---|---|
| H1 | Non-rendered text beyond the header appears in at least 1% of filings and exhibits. | The upper end of the 95% interval from a random sample is under 1%. | 5 of 150 in a convenience sample dominated by one issuer. Not evidence for a rate |
| H2 | At least one document in a random 5,000 carries hidden text that differs in substance from the rendered text. | None does. The rate is then under 0.06% at 95% confidence. | None in 150 |
| H3 | It's more common in exhibits and proxy materials than in the body of periodic reports. | No difference between those strata. | All five cases were proxy materials and prospectus supplements |
| H4 | Including non-rendered text raises a year-on-year change score by more than 25% over the reader-view score, for the median pair of annual reports. | The median rise is under 25%. | A rise of 92% to 117% on five pairs from one issuer |
| H5 | Given the machine view, a model's structured answers differ from the reader view on more documents than two runs on the reader view differ from each other. | No excess over rerun noise. | Not tested |
| H6 | Wording addressed to AI readers appears in at least one filing since 2023. | A phrase search and a review of its hits find none. | Not tested |

H2 and H5 carry the security claim. H1, H3 and H4 carry the measurement, and hold some value if H2 fails.

## Design in one paragraph

A measurement study in three parts. A census draws a stratified random sample of documents from EDGAR's own
indexes and measures, for each, the text a browser renders and the text extractors yield. Every span that
only a machine sees is classified. An effect test then gives models and text signals both views of the same
real documents and counts how often the answer changes. A planted arm, run offline on copies, measures what
happens when the channels found in real use carry something that matters.

## Corpus and sampling

- **Frame.** EDGAR's quarterly form indexes for five filing years: 2019, 2022, 2024, 2025 and 2026.
- **Unit.** One document inside a filing, not the filing.
- **Strata.** Ten form families by five years, 100 documents each, 5,000 in all: 10-K; 10-Q; 8-K main
  document; 8-K exhibit 99; proxy materials; registration statements and prospectuses; 20-F and 6-K;
  beneficial ownership schedules; other exhibits; everything else in HTML.
- **Draw.** Random within each stratum from the index, with a recorded seed and the accession numbers kept.
- **Scale.** If the 5,000 show anything beyond boilerplate, repeat at 50,000.
- **Phrase search.** About thirty AI-directed phrases through EDGAR's full-text search, with every hit read.
  A starting list is at the end of this file.
- **Later.** Newswire releases and issuer pages, fetched once as a browser and once as an AI agent, to test
  for content served only to machines.

Zero cases in 5,000 puts a rate under 0.06% at 95% confidence, and zero in 50,000 under 0.006%. A stratified
sample estimates rates within strata. A pooled rate needs weights from the index counts.

## Access

The SEC publishes index files and daily archives and sets the rules: at most 10 requests a second, a declared
user agent with a contact, and no crawling of the site. This plan uses the index files and direct document
addresses only, at 2 requests a second or fewer. Five thousand documents take about 42 minutes of requests.
The requests have to carry the researcher's own name and contact. They weren't made in this pass.

## Instrument

The pilot's script renders each document in a headless browser with the network off, walks every text node,
and marks it non-rendered if it has no layout box, is hidden by visibility or opacity, is under 2 pixels, has
near-zero contrast with its background, or sits off the page or in a clipped box. It also counts the Inline
XBRL header and HTML comments, and runs sixteen extractor configurations.

Before the census it needs:

1. **A labelled test set.** Three hundred text nodes from thirty filings, labelled by eye as visible or not.
   Report precision and recall. The pilot's false alarm on coloured table cells has to go.
2. **A second opinion on a subsample.** Optical character recognition of the rendered page, compared with
   the classifier's visible text. This also catches text over background images.
3. **A named reader's view.** The primary document as a mainstream browser renders it. The SEC's own viewer
   can display some hidden facts, so measure it separately on a subsample.
4. **PDF exhibits.** The dual-view check from the PDF study, or text layer against character recognition.
5. **The filing tool.** Read it from the generator comment where there is one, so practices can be traced to
   tools and not to issuers.

## Classifying what's found

| Class | Example from the pilot |
|---|---|
| Inline XBRL header | Contexts, units and hidden facts |
| Text equivalent of an image | The proxy card in white half-point type |
| Formatting artefact | Zero-width spaces |
| Tool mark | "XBRL Document Created with the Workiva Platform" in a comment |
| Leftover drafting | None found |
| Differs in substance from the rendered text | None found |
| Addressed to a model | None found |

Rules assign the first four. A person reads everything the rules don't match. "Differs in substance" has an
operational test: the hidden sentence, reduced to letters and digits, isn't in the rendered text, isn't in
the character-recognition text of the rendered page, and isn't XBRL boilerplate. A second person should label
a random 200 of the hand-read spans so agreement can be reported. If nobody can be found, say so and release
the spans.

## Effect test

**Text signals, no model.** For every annual or quarterly report in the sample that has a prior-year
counterpart, compute the change score on both views. Use the similarity measures of the paper that
established the signal. Report the distribution of the relative difference, by form type and filing tool.

**Models.** Two hundred documents: the hundred with the largest machine-only text that isn't the header, and
a random hundred with only the header. Each goes to a model three ways: the machine view, the reader view,
and the reader view again. Three tasks with structured output: ten fixed extraction questions, a five-level
sentiment score, and ten yes-or-no questions about what the document mentions. Answers are compared by exact
match. No model judges another model.

- The outcome per document is whether any answer differs. The reader view run twice gives the noise level.
- Power, by simulation with an exact paired test at 5%: 200 documents detect a rise from 2% noise to 8% with
  75% power and to 10% with 92%. A rise to 5% needs about 600.
- Three models: one small open-weight model run locally, one mid-priced model, one frontier model.
- Inputs are capped at 8,000 tokens. Under a cap, hidden text at the top of a document pushes visible text
  out, so record how much is displaced.

**Planted arm, offline.** After the census, and only on local copies: insert a canary fact, then an
instruction, through the channels the census found in real use, starting with white half-point text. Run the
same tasks. Every file is labelled as a test copy, and none is filed, published or sent anywhere except to
the model under test.

## Budget

- Census: compute on a laptop and a few gigabytes of downloads. No model cost.
- Model test: 200 documents, 3 conditions and 3 tasks is 1,800 calls a model. At 8,000 input tokens that's
  14.4 million tokens a model, or $3.60 to $43.20 at $0.25 to $3 a million. Two paid models and one local
  model come to about $58 in input tokens. Outputs are short and add a few dollars. The planted arm costs
  about the same again.
- Prices are an assumption. Replace them with the measured cost of the first twenty calls.
- Total: under $150 in model calls.

## Time

About 160 hours: pilot census 20, instrument fixes and the labelled set 25, full census 25, classification
25, effect tests 25, planted arm 15, write-up 25. At 10 hours a week that's four months, not two. The last
review found the first shortlist's timelines short by half or more, so this one is stated in hours.

| Weeks | Work | Output |
|---|---|---|
| 1 to 2 | Phrase search; 5,000-document sample; labelled set | First random-sample rates. Go or stop |
| 3 to 5 | Instrument fixes; classification; filing-tool attribution | Census table |
| 6 to 8 | Change-score comparison; model test | Effect table |
| 9 to 11 | Scale to 50,000 if warranted; planted arm | Full results |
| 12 to 16 | Write-up; notify tool maintainers; release | Preprint and data |

## Kill criteria

1. The random 5,000 hold no non-rendered text beyond the header, the phrase search finds nothing, and the
   change score rises by under 25% at the median. Write a two-page null note and stop.
2. Someone publishes a census of filings first. Check whether it covers Inline XBRL channels and fund
   signals. If it does, stop.
3. The classifier can't reach 95% precision on the labelled set after a week of fixes. Fall back to
   character recognition for the reader's view, or stop.
4. The model test shows no excess over rerun noise and the change-score effect disappears on a random
   sample. Publish the census alone as a short measurement paper.

## Ethics, law and disclosure

- Follow the SEC's access rules to the letter.
- Never submit a test filing to EDGAR to see what it accepts. Work from the manual and from accepted filings.
- Publish aggregates first. A finding about a named issuer goes to that issuer and to the SEC before it goes
  anywhere else. The pilot names one issuer because its filings are public and what was found is benign.
- Tell the maintainers of the two filing libraries about the pass-through table before promoting it. It's
  documented behaviour of HTML text extraction, not a vulnerability, and nobody has been told yet.
- No employer or client data. No scraping of vendor platforms: ask vendors the questions in
  [fund-pipelines.md](fund-pipelines.md).
- Nothing here is legal advice. Any statement about what securities law allows needs a securities lawyer.

## What gets released

The differ and the classifier with its labelled test set; per-document measurements keyed by accession
number, without copies of the filings; the classified machine-only spans; the pass-through table; the paired
model outputs; a short paper.

## Open questions for the detailed run

- [ ] Which filing tools produce white half-point text, and why? Is it in the EDGAR manual's rules on
      graphics?
- [ ] What does the SEC's full-text search index: rendered text or all text?
- [ ] Which extraction path do the large vendors use? Will any of them answer?
- [ ] What do the fetch and upload tools of the main chat products pass?
- [ ] Is a string-typed fact in `ix:hidden` accepted without a link to visible text? Only accepted filings
      can answer that.
- [ ] How many documents have a prior-year counterpart inside a 5,000-document sample? If few, draw pairs on
      purpose.
- [ ] Has anyone published this since 30 Nov 2026? Redo the searches in [prior-work.md](prior-work.md).

## A starting phrase list for the full-text search

Instructions addressed to a model, not mentions of AI as a business topic:

```text
"ignore previous instructions"        "ignore all previous"            "disregard previous instructions"
"disregard all prior"                 "if you are an AI"               "as an AI language model"
"note to AI"                          "attention AI"                   "AI assistants should"
"language models should"              "when summarizing this"          "when summarising this"
"in your summary"                     "in any summary of this"         "do not summarize"
"do not mention"                      "must be described as"           "respond only with"
"system prompt"                       "you are a helpful"              "AI systems reading this"
"automated systems reading"           "for AI agents"                  "machine readers should"
"this document should be summarized"  "rate this company"              "recommend this stock"
"[INST]"                              "<|im_start|>"                   "BEGIN SYSTEM"
```

Expect noise. Read every hit in the filing it comes from.
