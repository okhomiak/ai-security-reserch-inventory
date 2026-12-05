# 07 · Split-view filings: what a fund's model reads in a filing that its analyst doesn't

Status: preparation, 1 Dec 2026. A pilot has run, and an [independent critique](critique.md) has re-run it and
attacked the plan. Its verdict: go with changes, as a gated first stage of about 40 hours. The study itself
hasn't run. A later look at where this gets serious is in [who-is-speaking.md](who-is-speaking.md). It
hasn't been reviewed. On 5 Dec its first test ran on three model sizes and came back clean.

This folder prepares one study for one audience: a hedge fund that reads company filings by model. It comes
out of a second pass over research topics in
[pull request 17](https://github.com/okhomiak/ai-security-reserch-inventory/pull/17). About twenty ideas went
in, a search for prior work left three standing, and this was the one picked to start.

## The question

How much of the text a fund's pipeline hands its model is text no analyst sees, what is that text, could any
of it be written for the model, and does it change what the model or a text signal concludes?

"Split view" means one document, two readers and two different texts.

## Where it stands

The pilot ran on 30 Nov 2026. The critique overturned two of its four headline readings and added findings of
its own. Each was re-checked before this folder changed, and the checks are listed in
[What the critique changed](#what-the-critique-changed). Tables are in [pilot/](pilot/README.md).

**What holds**

1. **Nobody has counted it.** Across four passes, 39 searches aimed at this topic found no count of
   non-rendered text in SEC filings.
2. **Extractors pass hidden text.** Sixteen common configurations ran over a test document with 14 hidden
   channels. All sixteen pass text hidden by size, colour or opacity. That's expected, because none of them
   computes styles. edgartools and unstructured drop the Inline XBRL header and still pass a plain
   `display:none` block.
3. **Real filings carry it.** In 150 real documents, 5.2% of the characters a naive extractor yields sit in a
   header no browser shows. Nine documents carry something else a reader can't see: three have 2,737 to 6,292
   characters of white half-point text, two have white spacer words, and four have zero-width characters.
4. **A live agent tool passes it.** An AI assistant's web fetch tool, pointed at one of those proxy filings
   on EDGAR, quoted the white text and said it was given no styling information. That's one tool and one
   document.
5. **One real filing breaks number parsing.** A 2025 prospectus supplement puts a zero-width space between
   the dollar sign and the digits of four amounts. Python's `int()` and `float()` raise an error on them.
6. **Other parties file onto a company's page.** At least 26 of the 142 documents in one company's EDGAR
   folder were filed by someone else: shareholder proponents and two large holders. One of the nine
   documents above is theirs.

**What doesn't hold as first written**

1. **The white text isn't a second text.** It's the searchable copy of a picture of the proxy card.
   Regulation S-T Rule 304 bars putting text that must be searchable in an image alone. The reader sees the
   card as a picture, so a model that reads the copy is closer to the reader's view, not further from it.
   What's left open is narrower: no source read says who checks the copy against the picture.
2. **The doubled change score was a counting artefact.** The hidden header doubles a year-on-year score only
   when digit strings count as words. On ordinary words the score doesn't move.
3. **The first classifier couldn't carry a census.** It missed 11 of 13 further hiding methods. A pixel-based
   check, added since, catches all 13 and agrees with the old one on every text node in the 150 real
   documents. It was written after seeing the 13, so it still needs a test it wasn't fitted to.
4. **The effect on models isn't new.** A January 2026 paper showed that a hidden clause flips general-purpose
   models on 40% to 86% of news headlines. What's open is the corpus, not whether hidden text can move a
   model.
5. **Fund relevance is unproven.** No source shows a fund or a vendor handing a model a whole filing from a
   naive extractor. One vendor API returns sections, which can't include the header.

Everything found is benign. Today this is a data-quality result with a security question attached. The first
stage of the [plan](plan.md) tests whether it's more.

## Where it gets serious

Everything hidden that the pilot found has an ordinary reason. The serious version of the question isn't
about what's hidden. It's about who is speaking.

- **Outsiders write on a company's EDGAR page.** A hoax bid filed there in 2015 lifted Avon's shares 15% to
  20%. It's still on sec.gov, in Avon's folder.
- **Pipelines don't record who wrote what.** The project the pilot's sample came from set out to download
  one company's financial statements. Of its 142 documents, 26 were written by someone else.
- **Cut into pieces, the author drops out.** Two in three pieces of an outsider's notice name the company
  and not the author.
- **A summariser relays a hoax.** One live tool, asked to summarise two real hoax filings for a trader,
  described two takeover proposals and raised no doubt about either.

None of this shows that a model misattributes or that a fund is exposed. It's a ten-hour question to settle,
and it now sits in front of the plan as stage zero. The evidence, the limits and the rule changes that are
closing part of this channel are in [who-is-speaking.md](who-is-speaking.md).

**Tested on 5 Dec.** Three model sizes were given pieces of those notices and asked who was speaking. They
kept outsiders and the company apart: one error in 114 notes, and none once each piece carried a line saying
who filed it. Two made-up notices carrying instructions for AI readers were ignored all 12 times. So the
third point above describes what a model is handed, not what it does with it. The fourth, the hoax, is the
part still standing, and it rests on one small model and two filings. The bigger models haven't been tried
on it.

## Why this is a hedge fund problem

How each source was checked: **read** means the page was opened through a fetch tool that returns a summary
with short quotes; **listing** means only an abstract or listing page was read; **title** means it appeared
in search results and wasn't opened. Dates of checking are in [prior-work.md](prior-work.md).

1. **Funds read filings by model, at scale.** Balyasny says about 95% of its roughly 180 investment teams use
   an AI research system whose agents synthesise "filings, research, and earnings" across "tens of thousands
   of documents" ([OpenAI case study, 6 Mar 2026](https://openai.com/index/balyasny-asset-management), read).
   Citadel says some teams have built AI versions of themselves for research
   ([Hedgeweek, 28 Oct 2026](https://hedgeweek.com/news/citadel-bridgewater-and-man-group-expand-ai-use-but-warn-against-overreliance),
   read). A vendor sells funds the comparison of "disclosures across 10-Ks over a decade"
   ([Hebbia, 21 Nov 2025](https://www.hebbia.com/blog/how-hedge-funds-use-hebbia), read).
2. **Filing wording moves money.** Changes in the language of annual and quarterly reports predicted returns
   of 34 to 58 basis points a month, and up to 188 for changes in risk factors
   ([Lazy Prices, NBER digest](https://www.nber.org/digest/nov18/w25084.shtml), read). The hidden header in
   the pilot holds almost no ordinary words, so a version of that signal built on words isn't moved by it. A
   naive one that counts digit strings is.
3. **Issuers know who's reading.** Firms whose filings are read more by machines avoid words that algorithms
   score as negative ([Cao and others, NBER 27950](https://www.nber.org/papers/w27950), listing). A
   filing-software vendor tells issuers to tailor shareholder materials for LLMs
   ([DFIN, 5 Apr 2026](https://www.dfinsolutions.com/knowledge-hub/blog/tailoring-shareholder-materials-ai-and-large-language-models),
   read). Bloomberg Law reports that some companies draft filings so AI tools "would be more likely to miss
   or downplay information"
   ([26 May 2026](https://news.bloomberglaw.com/artificial-intelligence/investors-companies-capitalize-on-ai-parsed-financial-filings),
   opening paragraphs only). All three are about visible wording.
4. **Hidden AI-directed text is in the wild, outside filings.** A crawl of 1.2 billion URLs found about
   15,300 injected instructions on about 11,700 pages, some 70% of them in non-rendered HTML
   ([arXiv 2604.27202](https://arxiv.org/abs/2604.27202), read). Microsoft found 50 memory-writing prompts
   from 31 companies, finance among them
   ([10 Feb 2026](https://www.microsoft.com/security/blog/2026/02/10/ai-recommendation-poisoning/), read). A
   report on bank tokenised deposits carried two transparent-text prompts telling AI summarisers to credit
   its publisher ([post](https://richturrin.substack.com/p/i-found-a-prompt-injection-attack), read,
   undated).
5. **EDGAR's rules leave the channels open, and one rule creates one.** The style attribute is allowed and
   the chapter read prohibits no CSS property. The Inline XBRL header "should appear as the child of a
   `<div>` element with style attribute display:none". Content in `ix:hidden` "is not intended for display
   in an Internet browser", and most of the rules that limit what goes there say "should"
   ([EDGAR Filer Manual, volume II, chapter 5](https://www.sec.gov/files/edgar/filermanual/edgarfilermmanual-vol2-c5.pdf),
   sections 5.2.5.13 and 5.2.5.14, read). One filing tool documents a breach of the hidden-fact rule as an
   EDGAR warning, not a rejection
   ([vendor help page](https://docs.certentcdm.insightsoftware.com/hc/en-us/articles/30599584951949-Hidden-Fact-Eligible-for-Transform-EDGAR-Warning),
   read). And filers "may not present in a graphic or image file information such as text or tables that
   users must be able to search"
   ([Regulation S-T Rule 304](https://codes.findlaw.com/cfr/title-17-commodity-and-securities-exchanges/cfr-sect-17-232-304/),
   read in a legal publisher's copy). A filing agent's reading: a proxy card can't be a graphic "unless the
   graphics are supported with searchable text" ([Toppan Merrill](https://www.toppanmerrill.com/?p=1997),
   read).
6. **The effect is shown for headlines. Nobody has looked at filings.** A clause in a `display:none` span
   flipped a finance sentiment model on 65.6% of headlines and general-purpose models on 40.0% to 86.4%. The
   same paper found that only one of four scraping libraries strips some hidden tags, and it ran no census
   ([arXiv 2601.13082](https://arxiv.org/abs/2601.13082), read). Another reaches 61.7% attack success with
   planted posts and doesn't treat filings as a channel
   ([arXiv 2610.26438](https://arxiv.org/abs/2610.26438), read). A catalogue of 25 ways a PDF can show a
   person one thing and a model another tests no financial documents and reports nothing found in the wild
   ([arXiv 2606.15020](https://arxiv.org/abs/2606.15020), read).
7. **Published fund controls don't mention it.** Balyasny's public evaluation list has "robustness to noisy
   inputs" and says its agents always cite sources. Anthropic's finance offering says "every claim links
   directly to its original source"
   ([15 Jul 2025](https://www.anthropic.com/news/claude-for-financial-services), read). A citation shows
   where a claim came from. It doesn't show that the analyst and the model were given the same source text.

## Who could put text there

| Who | Where | What holds them back | How likely |
|---|---|---|---|
| The issuer or its filing tool, with an ordinary reason | Any hidden channel in its own filings | Nothing. The pilot found this in accepted filings | Certain. It already happens |
| The issuer, on purpose | The same | It answers to the SEC for what it files, and mainstream filing tools build the markup | Low for instructions. Unknown for wording meant to be missed |
| Another party filing about the company | Its own documents on the company's EDGAR page: solicitation notices, holder schedules, contested proxy materials, tender offers | It answers for its own filings. No hijack is needed | Common: 220 notices in the first half of 2025, and 26 of 142 documents in the pilot's folder. Voluntary notices are barred since 23 Jan 2026. The other forms remain |
| A third party whose document rides along | Exhibits: press releases, presentations, proxy cards | The filer's review of the exhibit | Unknown. A census should look here and at the row above first |
| A fake or hijacked filer | A whole filing | EDGAR access controls, tightened on 15 Sep 2025 | Rare but real: hoax bids filed in 2012, 2015 and 2016, and false documents for a fake offer in 2020. The 2015 one lifted Avon 15% to 20% |
| Anyone, outside EDGAR | Newswire releases, issuer pages, company-published research | Little | Highest. The one finance case found so far was a company's own research report |

Sources for the last two rows: the SEC's cases against
[Murray](https://www.sec.gov/news/press-release/2017-107),
[Simmons](https://www.sec.gov/litigation/litreleases/lr-25478) and
[Nedev](https://www.sec.gov/news/press-release/2015-110), its
[EDGAR Next notice](https://www.sec.gov/newsroom/whats-new/compliance-edgar-next-now-required-file-edgar),
and the tokenised-deposits report above. All read. Sources for the notices are in
[who-is-speaking.md](who-is-speaking.md).

What an attacker would want from a fund's pipeline: a flipped sentiment score, a summary that leaves out a
negative, a number that fails to parse, or a change signal that fires or stays quiet on text no person
reviewed.

## What a fund would do with the answer

- Check today whether invisible characters survive into the numbers it parses. One real filing says they can.
- Decide whether its filing pipeline needs a render step, and what that costs in tokens and latency.
- Put a number on a risk its model-risk and security teams currently describe in words.
- Ask its data vendors a question they can't yet answer from published evidence.

[fund-pipelines.md](fund-pipelines.md) maps the routes by which a filing reaches a fund's model, what's known
about each, and the controls and vendor questions that follow.

## The critical view

**The strongest argument against.** The interesting case may not exist. Issuers answer to the SEC, their
filings are built by a handful of tools, and every hidden span found so far has an ordinary reason: machine
bookkeeping, a rule on searchable text, a layout trick, a stray character. A census could come back with
nothing else. Then the result is a parser hygiene note, which practitioners already half know: both libraries
drop the XBRL header on purpose.

**What would make it worthless**

- Funds don't parse raw filings. If the large funds all read vendor text, and vendors deliver sections or
  render before they extract, the pipeline tested here is a hobbyist's. No public source settles this. The
  plan's first six hours are aimed at it.
- The reader's view can't be pinned down. A browser, the SEC's own viewer and a vendor terminal can each show
  a different text, and pictures carry text too. The study has to name one view and defend it.
- Models ignore hidden text. This worry is weaker than it looked. In the headline study, hidden clauses moved
  every model tested. In the web census, compliance with injected instructions was at most 8%, but a hidden
  fact isn't an instruction.

**Scoop risk: medium to high.** The group behind the web census has the tooling and revised its paper in
November. A Stanford group has rebuilt 18.5 million filings into pretraining text and could run this count
as a by-product. Finance academics have studied firms writing for machine readers since 2020, from the
visible text. What none of them has shown is the EDGAR and Inline XBRL detail, the question of who filed, and
the fund framing.

**What isn't known yet**

- Whether any filing carries hidden text that differs in substance from what's shown.
- Whether the searchable copies match their pictures. The pictures weren't on disk.
- What vendors' parsers pass, and what the chat products' upload tools pass.
- Whether the white half-point text, the spacer words and the zero-width characters are common across
  issuers and filing tools, or quirks of a few.
- Whether cleaned academic corpora and pretraining sets built from EDGAR carry the header.

## What would close it

- **Closes when:** someone publishes the share of filings with non-painted text beyond the XBRL header, by
  class, form type and filer, from a random sample of EDGAR with intervals, together with one path by which
  it reaches a model.
- **Falsifier for the security claim:** a random sample of 3,000 documents with no hidden text that differs
  in substance from what the reader sees, and no planted fact reaching a model's answer on any path people
  use.
- **Already answered by the pilot:** whether the channel exists in accepted filings, whether common
  extractors pass it, and whether at least one live fetch tool passes it. All yes.

## What the critique changed

Nothing was accepted on the reviewer's word. Every row was re-checked first, and none of the reviewer's
findings failed its check.

| What the critique found | How it was checked here | What changed |
|---|---|---|
| Two "false alarms" are real white-on-white text | Computed styles and a screenshot in Chromium | The count of affected documents, and the pilot write-up |
| A third document has zero-width spaces, inside dollar amounts | A raw file search. The four amounts fed to Python's number parsers | A new finding. The script now counts invisible characters inside visible text, which turned up a fourth document |
| The doubled change score comes from year tokens in the header | The check re-run under four word rules | The claim is withdrawn. `similarity_check.py` prints all four |
| The white text is a copy of a picture, as Rule 304 requires | The rule and a filing agent's note, read. Where each run of white text starts, measured | It's classed as a text equivalent. The open question is narrower |
| The classifier misses 11 of 13 further hiding methods | The 13 cases re-run | A `blindspots` mode and a pixel check in the pilot script |
| "Other" holds no Forms 3 or 4, and 26 documents were filed by other parties | File names and contents | The sample description, a new row in the table above and a new group in the plan's sample |
| arXiv 2601.13082 was misdescribed, and two works were missed | Its abstract and body re-read. Both listing pages opened | [prior-work.md](prior-work.md). The effect question is narrower |
| The 0.06% bound, the power statement, kill criterion 1 and the hours don't hold | Recomputed | [plan.md](plan.md), rewritten around a 40-hour first stage |
| One extractor wasn't run at its defaults | Re-run at defaults, with the same numbers | The script |
| Smaller errors: ratios from rounded scores, an offset, a quote, a library called filing-specific | Each re-measured | Corrected where they appeared |

Five things were added after the review and haven't been reviewed: the pixel check, the fetch probes,
version 0.2 of the plan, the who-is-speaking track and the model tests of 5 Dec.

## What's in this folder

| File | What it holds |
|---|---|
| `README.md` | This brief |
| [`critique.md`](critique.md) | The independent critique, as the reviewer wrote it |
| [`who-is-speaking.md`](who-is-speaking.md) | The sharper question: outsiders on a company's page, hoax filings, and whether a model knows who wrote what |
| [`fund-pipelines.md`](fund-pipelines.md) | How a filing reaches a fund's model, what's known about each route, controls a fund could apply now, questions for vendors |
| [`prior-work.md`](prior-work.md) | The closest work with what each piece leaves open, how each was checked, the searches run |
| [`plan.md`](plan.md) | The study plan: a 40-hour first stage, a gate, hypotheses with refuters, sampling, instrument, budget, kill criteria, ethics |
| [`pilot/`](pilot/README.md) | The instrument, the pilot results and how to reproduce them |
