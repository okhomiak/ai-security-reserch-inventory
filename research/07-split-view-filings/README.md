# 07 · Split-view filings: what a fund's model reads in a filing that its analyst doesn't

Status: preparation, 30 Nov 2026. A pilot of the instrument has run. The study itself hasn't. An independent
critique is pending.

This folder prepares one study for one audience: a hedge fund that reads company filings by model. It comes
out of a second pass over research topics in
[pull request 17](https://github.com/okhomiak/ai-security-reserch-inventory/pull/17), where it was the one
idea of about twenty that a search for prior work couldn't close.

## The question

How much of the text a fund's pipeline hands its model is text no analyst sees, what is that text, could any
of it be written for the model, and does it change what the model or a text signal concludes?

"Split view" means one document, two readers and two different texts.

## What the pilot found

All four results are from [pilot/](pilot/README.md), run on 30 Nov 2026 without touching the SEC's site and
without calling a model.

1. **Every extractor passes hidden text.** Sixteen common configurations ran over a test document with 14
   hidden channels. All sixteen pass text hidden by size, colour or opacity. The two libraries built for
   filings strip the XBRL header and still pass a plain `display:none` block.
2. **Real filings carry it.** In 150 real filings, 5.2% of the characters a naive extractor yields sit in a
   header no browser shows, and three proxy documents carry 2,737 to 6,292 characters of white half-point
   text.
3. **That white text reaches the model.** Fourteen of the sixteen configurations pass it, both filing
   libraries included.
4. **It moves a number.** The hidden header alone roughly doubles a year-on-year change score for annual
   reports, by 1.92 to 2.17 times across five pairs.

Everything found is benign. The sample is 142 filings from one issuer and eight from others, so it shows
that the channel exists and is used, not how often.

## Why this is a hedge fund problem

How each source was checked: **read** means the page was opened through a fetch tool that returns a summary
with short quotes; **title** means it appeared in search results and wasn't opened. Dates of checking are in
[prior-work.md](prior-work.md).

1. **Funds read filings by model, at scale.** Balyasny says about 95% of its roughly 180 investment teams use
   an AI research system whose agents synthesise "filings, research, and earnings" across "tens of thousands
   of documents" ([OpenAI case study, 6 Mar 2026](https://openai.com/index/balyasny-asset-management), read).
   Citadel says some teams have built AI versions of themselves for research
   ([Hedgeweek, 28 Oct 2026](https://hedgeweek.com/news/citadel-bridgewater-and-man-group-expand-ai-use-but-warn-against-overreliance),
   read). A vendor sells funds the comparison of "disclosures across 10-Ks over a decade"
   ([Hebbia, 21 Nov 2025](https://www.hebbia.com/blog/how-hedge-funds-use-hebbia), read).
2. **Filing wording moves money.** Changes in the language of annual and quarterly reports predicted returns
   of 34 to 58 basis points a month, and 188 basis points a month for changes in risk factors
   ([Lazy Prices, NBER digest](https://www.nber.org/digest/nov18/w25084.shtml), read). A fund that computes
   such a change on extracted text is computing it partly on text nobody reads.
3. **Issuers know who's reading.** A filing-software vendor tells issuers to tailor shareholder materials for
   LLMs ([DFIN, 5 Apr 2026](https://www.dfinsolutions.com/knowledge-hub/blog/tailoring-shareholder-materials-ai-and-large-language-models),
   read). Bloomberg Law reports that some companies draft filings so AI tools "would be more likely to miss
   or downplay information"
   ([26 May 2026](https://news.bloomberglaw.com/artificial-intelligence/investors-companies-capitalize-on-ai-parsed-financial-filings),
   opening paragraphs only). It cites no study.
4. **Hidden AI-directed text is in the wild, outside filings.** A crawl of 1.2 billion URLs found 15,387
   injected instructions on 2,042 hosts ([arXiv 2604.27202](https://arxiv.org/abs/2604.27202), read).
   Microsoft found 50 memory-writing prompts from 31 companies, finance among them
   ([10 Feb 2026](https://www.microsoft.com/security/blog/2026/02/10/ai-recommendation-poisoning/), read). A
   report on bank tokenised deposits carried two transparent-text prompts telling AI summarisers to credit
   its publisher ([post](https://richturrin.substack.com/p/i-found-a-prompt-injection-attack), read,
   undated).
5. **EDGAR's rules leave the channels open.** The style attribute is allowed and the chapter read prohibits
   no CSS property. The Inline XBRL header "should appear as the child of a `<div>` element with style attribute
   display:none". Content in `ix:hidden` "is not intended for display in an Internet browser", and the rules
   that limit what goes there say "should" throughout
   ([EDGAR Filer Manual, volume II, chapter 5](https://www.sec.gov/files/edgar/filermanual/edgarfilermmanual-vol2-c5.pdf),
   sections 5.2.5.13 and 5.2.5.14, read). One filing tool documents a breach of the hidden-fact rule as an
   EDGAR warning, not a rejection
   ([vendor help page](https://docs.certentcdm.insightsoftware.com/hc/en-us/articles/30599584951949-Hidden-Fact-Eligible-for-Transform-EDGAR-Warning),
   read).
6. **Nobody has looked at the corpus.** The attack papers simulate. One flips a finance sentiment model on
   65.6% of headlines with a clause in a `display:none` span and runs no census
   ([arXiv 2601.13082](https://arxiv.org/abs/2601.13082), read). One reaches 61.7% attack success with
   planted posts and doesn't treat filings as a channel
   ([arXiv 2610.26438](https://arxiv.org/abs/2610.26438), read). A catalogue of 25 ways a PDF can show a
   person one thing and a model another tests no financial documents and reports nothing found in the wild
   ([arXiv 2606.15020](https://arxiv.org/abs/2606.15020), read).
7. **Published fund controls don't mention it.** Balyasny's public evaluation list has "robustness to noisy
   inputs" and says agents "always cite sources". Anthropic's finance offering says "every claim links
   directly to its original source"
   ([15 Jul 2025](https://www.anthropic.com/news/claude-for-financial-services), read). A citation shows
   where a claim came from. It doesn't show that the analyst and the model were given the same source text.

## Who could put text there

| Who | Where | What holds them back | How likely |
|---|---|---|---|
| The issuer or its filing tool, by accident | Any hidden channel in its own filings | Nothing. The pilot found this in accepted filings | Certain. It already happens |
| The issuer, on purpose | The same | It answers to the SEC for what it files, and mainstream filing tools build the markup | Low for instructions. Unknown for wording meant to be missed |
| A third party whose document rides along | Exhibits: press releases, presentations, proxy cards | The filer's review of the exhibit | Unknown. This is where a census should look first |
| A fake or hijacked filer | A whole filing | EDGAR access controls, tightened on 15 Sep 2025 | Rare but real: false documents went onto EDGAR in 2016 and 2020 to support fake tender offers |
| Anyone, outside EDGAR | Newswire releases, issuer pages, company-published research | Little | Highest. The one finance case found so far was a company's own research report |

Sources for the last two rows: the SEC's cases against
[Murray](https://www.sec.gov/news/press-release/2017-107) and
[Simmons](https://www.sec.gov/litigation/litreleases/lr-25478), its
[EDGAR Next notice](https://www.sec.gov/newsroom/whats-new/compliance-edgar-next-now-required-file-edgar),
and the tokenised-deposits report above. All read.

What an attacker would want from a fund's pipeline: a flipped sentiment score, a summary that leaves out a
negative, or a change signal that fires or stays quiet on text no person reviewed.

## What a fund would do with the answer

- Decide whether its filing pipeline needs a render step, and what that costs in tokens and latency.
- Put a number on a risk its model-risk and security teams currently describe in words.
- Ask its data vendors a question they can't yet answer from published evidence.

[fund-pipelines.md](fund-pipelines.md) maps the routes by which a filing reaches a fund's model and what the
pilot says about each.

## The critical view

**The strongest argument against.** The interesting case may not exist. Issuers answer to the SEC, their
filings are built by a handful of tools, and the hidden text found so far is machine bookkeeping and a proxy
card. A census could come back with nothing but boilerplate. Then the result is a parser hygiene note, which
practitioners already half know: both filing libraries strip the XBRL header for a reason.

**What would make it worthless**

- Models ignore the hidden text. In the web census, compliance with injected instructions was at most 8% and
  0.6% for closed models. A hidden fact isn't an instruction, though, and the change-score result needs no
  model at all.
- Funds don't parse raw filings. If the large funds all read vendor text, and vendors render before they
  extract, the pipeline tested here is a hobbyist's. No public source settles this.
- The reader's view can't be pinned down. A browser, the SEC's own viewer and a vendor terminal can each show
  a different text. The study has to name one and defend it.

**Scoop risk: medium to high.** The groups behind the web census and the PDF study have the tooling, and
filings are an obvious next corpus. Finance academics could measure AI-directed drafting from the visible
text alone. What they lack is the EDGAR and Inline XBRL detail and the fund framing.

**What isn't known yet**

- Whether any filing carries hidden text that differs in substance from what's shown.
- What vendors' parsers pass.
- What the fetch and upload tools of the chat products pass. None was tested.
- Whether the half-point white text is common across issuers and filing tools, or a quirk of one.
- Whether the effect on a model is large enough to matter.

## What would close it

- **Closes when:** someone publishes the share of filings with non-rendered text beyond the XBRL header, by
  channel and form type, from a random sample of EDGAR with intervals, together with the effect on at least
  one model or one text signal.
- **Falsifier for the security claim:** a random sample of 5,000 filings and exhibits with no non-rendered
  text that differs in substance from the rendered text, and no measurable effect on a model's output.
- **Already answered by the pilot:** whether the channel exists in accepted filings, and whether common
  extractors pass it. Both yes.

## What's in this folder

| File | What it holds |
|---|---|
| `README.md` | This brief |
| [`fund-pipelines.md`](fund-pipelines.md) | How a filing reaches a fund's model, what the pilot says about each route, controls a fund could apply now, questions for vendors |
| [`prior-work.md`](prior-work.md) | The closest work with what each piece leaves open, how each was checked, the searches run |
| [`plan.md`](plan.md) | The study plan: questions, hypotheses with refuters, sampling, instrument, effect test, budget, timeline, kill criteria, ethics |
| [`pilot/`](pilot/README.md) | The instrument, the pilot results and how to reproduce them |
