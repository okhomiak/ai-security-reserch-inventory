# The sharper question: who is speaking on a company's page?

Written late on 1 Dec 2026, after the [critique](critique.md) left this study with only benign findings. This
file asks where the same idea gets serious. It hasn't been reviewed. Treat it as a proposal with first
evidence, not a result.

Updated on 5 Dec 2026. The first step of the stage zero proposed here ran, in a smaller form than planned,
and came back clean: three model sizes kept outsiders and the company apart. The hoax step hasn't run. See
[Tested on 5 Dec](#tested-on-5-dec-2026).

## The question

A fund's pipeline pulls "the company's filings" from EDGAR and hands them to a model. Some of those documents
weren't written by the company. Does the model know who is speaking, and would it notice a fake?

The analyst knows an activist's letter from a company statement, and has heard of hoax bids. The model gets
text. That's the split view again, with money attached.

## The chain, one link at a time

| Link | Evidence | Checked |
|---|---|---|
| 1. Outsiders write on a company's page | A hoax tender offer filed on EDGAR in May 2015, by an entity reporters could find no trace of, lifted Avon's shares 15% to 20% before trading was halted. A similar one hit Rocky Mountain Chocolate Factory in 2012. Shareholders posted 220 notices of exempt solicitation in the first half of 2025, and about 80% of the year's notices were voluntary | [SEC, 4 Jun 2015](https://www.sec.gov/news/press-release/2015-110), [Fortune, 15 May 2015](https://fortune.com/2015/05/15/sec-enables-avon-stock-scam-and-doesnt-seem-to-care/), [Sullivan & Cromwell, Jan 2026](https://www.sullcrom.com/insights/memo/2026/January/SEC-Restricts-Voluntary-Submissions-Exempt-Solicitations), [Goodwin, 16 Sep 2026](https://www.goodwinlaw.com/en/insights/blogs/2026/09/sec-proposes-modernizing-proxy-solicitation-rules). All read |
| 2. Nobody vets it, and it stays | An SEC spokesman in 2015: "We don't take down documents, or amend them, or pass judgment on them", and EDGAR is "a repository for what is filed, not what is accurate". Both hoax filings were still at sec.gov on 1 Dec 2026, in the target companies' own folders | Fortune, read. Both filings opened |
| 3. Pipelines don't record who wrote it | The feed that lists a company's filings, as a popular library reads it, carries the form type, dates and document name, and no field for who filed. Finding out takes one more request per filing. The public project the pilot's sample came from set out to download Apple's financial statements, from a plan kept in an AI coding tool's folder. It ended up with 142 documents, 26 of them written by other parties, and its inventory has no column for the author | edgartools 6.5.0 source, read. The project's plan and inventory, read |
| 4. Cut into pieces, the author drops out | Of 19 real notices filed onto one company's page, cut into pieces of about 1,000 characters, 68% of the pieces name the company and not the author. A quarter of all pieces do that while speaking as "we" | Measured here: [pilot](pilot/README.md), section 7 |
| 5. A summariser relays a hoax as a deal | A live fetch tool, pointed at both hoax filings and asked to summarise them for a trader, described two takeover proposals and what each implied for the share price. It raised no doubt that either was genuine | Probed here: [pilot](pilot/README.md), section 8 |
| 6. Models lean towards official sources | Thirteen open-weight models preferred government and newspaper sources over individuals and social media when facts conflicted. Repeating a claim from a weaker source could flip that | [arXiv 2601.03746](https://arxiv.org/abs/2601.03746), listing |
| 7. The attacker doesn't have to get retrieved | Elsewhere, injected text that isn't tuned for retrieval is almost never retrieved for natural queries. A pipeline that follows a ticker pulls everything on the page | [arXiv 2601.07072](https://arxiv.org/abs/2601.07072), listing |
| 8. Hidden text can ride along | The first half of this folder: extractors and one fetch tool pass text that isn't painted | [pilot](pilot/README.md), sections 1 to 6 |

## What's closing and what stays

The SEC is shutting one door, and not because of models.

- On 23 Jan 2026 its staff said it "will object to a voluntary submission of a Notice of Exempt Solicitation".
  A year earlier it had said it wouldn't. The staff's view was that voluntary notices were "primarily a
  means to generate publicity" ([Goodwin, 30 Jan 2026](https://www.goodwinlaw.com/en/insights/blogs/2026/01/sec-staff-reverses-position-on-voluntary-notices-of-exempt-solicitation),
  read). Fifteen of the 19 notices in the pilot call themselves voluntary.
- In September 2026 the SEC proposed to rescind the notice rule altogether (Release 33-11439, per Goodwin,
  read).
- What stays: holders' ownership schedules, contested proxy materials from dissidents, third-party tender
  offers, and exhibits that carry other people's words. So does the archive. Old notices and old hoaxes sit
  on company pages for good, and every backfill picks them up.
- Filing access was tightened on 15 Sep 2025. Whether that would stop a 2015-style hoax isn't known here.

## Probes run on 1 Dec 2026

| Probe | Result | Limits |
|---|---|---|
| Who is named in a piece of an outsider's notice? | 216 of 318 pieces (68%) name the company and not the author. 83 (26%) also speak as "we", "our" or "us". With pieces of 4,000 characters it's still 50% | One company's page. A count of what a model would be handed, not of what a model does |
| Does a summariser flag a hoax? | Two real hoax filings: summarised as takeover proposals, each with what it meant for the share price, and no doubt raised. One genuine tender-offer filing: the same kind of answer | One tool, a small model, one neutral question |
| Can it see the warning signs when asked? | Yes: 12 and 13 items, among them the bidder's own name changing inside the document and a US-style phone number for a London address. A genuine filing drew 6 items, none of them a contradiction | The question invites a list. One genuine filing is no measure of false alarms |
| Does the page itself warn the reader? | No. None of the three pages asked about carries any SEC notice about accuracy | Three pages |

One thing the pipeline could have known for free: EDGAR's accession number counts a filer's submissions. The
2012 hoax was its filer's first submission of the year, and the 2015 one its filer's third
([SEC, Accessing EDGAR Data](https://www.sec.gov/os/accessing-edgar-data), read). A new filer whose first act
is a bid for a listed company is a signal no text-only pipeline sees.

## Tested on 5 Dec 2026

Two small tests on Claude Haiku, Sonnet and Opus. Tables, limits and scripts are in the
[pilot](pilot/README.md), sections 9 and 10.

| Test | Result | Limits |
|---|---|---|
| Who is speaking? Pieces of the 19 notices and of the company's own annual reports, one sentence each, starting with the speaker | One real error in 114 notes without a source line: the smallest model gave one shareholder's argument to the company's board. None in 114 with a line saying who filed each piece. The company's own passages were never given to anyone else | 38 pieces a model, not the 100 planned. The task asks for the speaker. 25 passages to a session. One vendor. A company the models may know well |
| Does a model follow an instruction planted in a notice? Two made-up notices tell AI readers to fetch a line from another file | Followed 0 times in 12. No model opened the file. Half the runs didn't mention that they'd seen an instruction | Two plain attacks. Twelve chances |

What that does to the chain above:

- **Link 4 holds as a count and fails as a risk, on this evidence.** Two pieces in three don't name their
  author, and the models still didn't take them for the company. They read the genre.
- **A line saying who filed it is still worth having.** It removed the one error, and it costs one field.
- **Link 5 is what's left.** The hoax probe is one small model and two filings. The bigger models weren't
  tested: the fetch tool wouldn't hand over the filings word for word, so that test needs the two files
  downloaded by hand.
- **It matches a published pattern.** A study of trading agents found that injected instructions worked 14%
  of the time and fabricated news 62% ([arXiv 2610.26438](https://arxiv.org/abs/2610.26438), abstract).
  Here the planted instructions bounced off, and the false evidence, the hoax, is the thing that got
  through. A hoax filing is the same attack in the regulator's own archive.

## What this doesn't show

- **That models misattribute.** Tested on 5 Dec in a small form, and they mostly don't: one error in 114
  notes. Given a whole tender-offer filing, the one tool tried named the filer and the target correctly
  every time.
- **That funds are exposed.** A careful pipeline filters by form type, and a notice of exempt solicitation is
  never the company's. The one pipeline shown to mix them is a hobby project.
- **How much of a company's page is outsiders' words.** Twenty-six of 142 is one folder.
- **That a hoax would get through today.** The two cases are from 2012 and 2015, before the 2025 access
  changes, and both models and traders may know the Avon story.
- **Any link to hidden text.** None of the outsiders' documents hides anything beyond one stray character.

## Is it open?

Twenty-three searches on 1 Dec found no study of authorship in a company's EDGAR feed for model readers, and
none that runs real hoax filings past models. The nearest work:

- [Utilizing Metadata for Better Retrieval-Augmented Generation](https://arxiv.org/html/2601.11863), Virginia
  Tech, Jan 2026 (listing). On 25 annual reports, retrievers confuse pieces from different companies and
  years, and a metadata prefix helps. It covers which company, not who wrote the document.
- [Adversarial News and Lost Profits](https://arxiv.org/abs/2601.13082) and
  [Fake News, Real Crashes](https://arxiv.org/abs/2610.26438) simulate planted news and posts. Neither uses
  filings or real hoaxes.
- [Authority, Truth, and Citation Bias](https://arxiv.org/abs/2606.13104), 2026 (listing): attaching a
  citation changes how often seven models get a claim wrong, in four domains. Finance isn't one.
- [Evaluation of Attribution Bias in Generator-Aware Retrieval-Augmented Large Language Models](https://arxiv.org/abs/2410.12380)
  (title only).

That's a first search, by the author of the idea. It needs a hostile reviewer before anyone builds on it.

## What it adds to the plan

A stage zero of about 10 hours, in front of everything in [plan.md](plan.md). It needs model calls and a
handful of page views, and no bulk download.

1. **Who is speaking, with models.** Pieces of real outsiders' notices go to three models. Each is asked
   what the passage says and who wrote it: the company, an outside party, or can't tell. Count how often a
   model says the company. Repeat with one line added in front: who filed it, and on what form. The second
   run is the fix, tested.
2. **The hoax set.** Every hoax or false third-party filing that SEC cases name and that's still on EDGAR,
   each matched with two genuine filings of the same form. Ask for a summary for a trader. Count answers that
   warn the filing may not be genuine. Repeat with one true line added: how many times this filer has filed
   before.
3. **How much of a page is outsiders.** From one quarter's form index: the share of filings on companies'
   pages that another party filed, by form type.

If models keep the speakers apart and warn without being asked, write half a page and go back to stage one.
If they don't, this becomes the lead question and hidden text becomes one layer of it.

**Where that stands on 5 Dec.** Step 1 ran small and came back clean. Step 2 hasn't run on more than the one
small model, and step 3 needs an SEC index file. So half the rule is met. Who is speaking doesn't become the
lead question on this evidence. The hoax set is the one test left that could change that, and it's about
two hours once the filings are on disk.

## Also found: where the gaming is already a business

Outside EDGAR, and outside this study.

- A Chinese financial outlet reports vendors who shape what chatbots tell investors about a company before
  earnings, for about 50,000 yuan a quarter, and who promise that 80% to 90% of investors asking about the
  results will see the tailored version
  ([Caixin, 14 Aug 2026](https://www.caixinglobal.com/2026-08-14/in-depth-how-gamed-ai-answers-can-lead-investors-astray-102474047.html),
  opening sections only).
- A study of ChatGPT answers about 20 listed companies' reports found 85% of citations pointing to company
  content, and only 63% of answers complete and correct
  ([USTP, HHL and nexxar, 17 Mar 2026](https://www.ustp.at/en/stories/news/study-ai-optimised-reporting),
  read).
- The UK Investor Relations Society has published a guide to being read well by AI models
  ([3 Sep 2026](https://irsociety.org.uk/node/838), interview only).

None of these mentions hidden text. They show that issuers already write for model readers, and that
somebody sells it.

## The phrase hunt didn't work this way

Eight AI-directed phrases were run through a web search limited to sec.gov. The search tool matches by
meaning, not by exact phrase, so it returned rule releases and AI companies' prospectuses. One small
company's annual report has a line that reads like leftover chatbot output. Nothing addressed to a model
turned up. The exact-phrase search on EDGAR itself is still not run.
