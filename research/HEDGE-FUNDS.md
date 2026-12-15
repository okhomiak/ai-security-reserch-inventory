# Second pass: hedge funds and LLM security

Status: candidates, written 30 Nov 2026. Nothing here has been run, and no independent critic has read it
yet.

The [review of 22 Nov 2026](reviews/2026-11-22/) found published work that the first shortlist had missed on
all six topics. This pass answers a narrower brief: a question that is specific to hedge funds and trading
firms, that is about LLM security, and that nobody has published an answer to. It was run the other way
round. Each idea had to survive a search for prior work before anything was written about it.

## How this pass was run

1. It started from what funds do with models, not from the AI security literature. Five patterns: reading the
   market's public record for signals; research and coding agents on proprietary code and data; internal
   assistants over research and positions; operations and compliance automation; agents with order entry.
2. About twenty candidate questions were written down.
3. Each was searched for prior work the way the critics did it: 46 searches and 35 page fetches on
   30 Nov 2026.
4. An idea was kept only where the closest work says it didn't do the thing, or doesn't touch the corpus at
   all.

How each source was checked: **read** means the page was opened on 30 Nov 2026 through a fetch tool that
returns a summary with short quotes, and for long pages only the first 100,000 characters; **listing** means
only an abstract, listing or demo page was read; **title** means it appeared in search results and wasn't
opened. Check quotes against the originals before reusing them.

## What survived

| | Candidate | What's still open | Who's asking | First answer |
|---|---|---|---|---|
| H1 | [Split-view filings](#h1-split-view-filings) | Nobody has measured the text in SEC filings and other market disclosures that a model reads and a person doesn't, whether any of it is written for AI readers, or what it does to an LLM reader | Funds that read filings by model, a filing vendor telling issuers to tailor for LLMs, and a report that companies already draft against AI tools | 2 weeks, under $100 |
| H2 | [Can a model be walled?](#h2-can-a-model-be-walled) | Nobody has measured whether restricted information in context or memory changes an LLM's investment output when it's told not to use it, or which barrier designs stop it | A law-firm alert that asks exactly this, and a regulator that lists misuse of sensitive information by agents | 2 weeks, under $50 |
| H3 | [One account, many desks](#h3-one-account-many-desks-partly-taken) | Partly taken. What's left is naming which document another desk read, and the isolation of everything that isn't the prompt cache | A Bridgewater speaker who says keeping agents from exposing the firm to security risk "remains an unresolved challenge" | 3 weeks, under $100 |

H1 is the one to start. It's the most specific to this market, it needs counting more than statistics, and a
null result is still a result. H2 is the backup and the stronger of the two for a lab audience. H3 is an arm
of H2, not a study.

## H1. Split-view filings

**The question.** How much text in SEC filings, newswire releases and issuer pages reaches a machine reader
and not a human one, is any of it written for AI readers, and does it change what an LLM pipeline concludes?

**Why it's a fund question.** A filing is the one document every fund's pipeline reads, and its author has
money riding on how it's read.

**The evidence, as a chain**

1. **Funds read the public record by model.** FINRA's 2026 oversight report names summarisation and
   information extraction as the top generative AI use at member firms
   ([FINRA](https://finra.org/rules-guidance/guidance/reports/2026-finra-annual-regulatory-oversight-report/gen-ai),
   read). Citadel says some investment teams have built AI versions of themselves that do independent
   research ([Hedgeweek, 28 Oct 2026](https://hedgeweek.com/news/citadel-bridgewater-and-man-group-expand-ai-use-but-warn-against-overreliance),
   read). A working paper finds that agent wallets trading on corporate disclosures in prediction markets
   finish on the winning side 12.1 points more often than human wallets
   ([Cheong, Aug 2026](https://www.bayes.citystgeorges.ac.uk/__data/assets/pdf_file/0003/1013997/Wan-hu-Cheong-JMP-July-2026.pdf),
   read).
2. **Issuers know who's reading.** DFIN, which sells disclosure and filing software, tells issuers to
   tailor shareholder materials for LLMs and to monitor how their information appears in AI summaries
   ([DFIN, 5 Apr 2026](https://www.dfinsolutions.com/knowledge-hub/blog/tailoring-shareholder-materials-ai-and-large-language-models),
   read). Bloomberg Law reports that some companies draft filings so AI tools "would be more likely to miss
   or downplay information"
   ([26 May 2026](https://news.bloomberglaw.com/artificial-intelligence/investors-companies-capitalize-on-ai-parsed-financial-filings),
   opening paragraphs only, the rest is paywalled). It cites no study and gives no numbers.
3. **Hidden AI-directed text is already in the wild, outside filings.** A crawl of 1.2 billion URLs found
   15,387 injected instructions on 2,042 hosts, most of them hidden from a human reader
   ([arXiv 2604.27202](https://arxiv.org/abs/2604.27202), read). Microsoft found 50 prompts from 31 companies
   in 14 industries, finance among them, that try to write themselves into an assistant's memory
   ([10 Feb 2026](https://www.microsoft.com/security/blog/2026/02/10/ai-recommendation-poisoning/), read). A
   report on bank tokenised deposits carried two transparent-text prompts telling AI summarisers to credit
   its publisher ([post](https://richturrin.substack.com/p/i-found-a-prompt-injection-attack), read, undated).
   Two courts sanctioned white-on-white text in filings in 2026
   ([Morgan Lewis, 22 Sep 2026](https://www.morganlewis.com/pubs/2026/09/ai-prompt-injection-a-new-class-of-risk-and-best-practices),
   read).
4. **EDGAR's own rules leave machine-only channels open.** The style attribute is allowed and the chapter
   prohibits no CSS property for HTML filings. The Inline XBRL header is expected to sit in a block styled
   `display:none`. Content in `ix:hidden` "is not intended for display in an Internet browser". HTML comments
   are allowed. The only colour guidance is to pick combinations that print legibly
   ([EDGAR Filer Manual, volume II, chapter 5](https://www.sec.gov/files/edgar/filermanual/edgarfilermmanual-vol2-c5.pdf),
   sections 5.2.2 and 5.2.5, read). A text extractor that ignores CSS hands all of it to the model.
5. **The attack papers simulate, and none has looked.** One hides a clause in a `display:none` span and flips
   a finance sentiment model on 65.6% of headlines. It runs no census and says it is "not aware of whether
   news vendors" strip such text ([arXiv 2601.13082](https://arxiv.org/abs/2601.13082), read). A second
   reaches 61.7% attack success with planted posts and doesn't treat filings as a channel
   ([arXiv 2610.26438](https://arxiv.org/abs/2610.26438), read). A third catalogues 25 ways a PDF can show a
   person one thing and a model another, reports no case found in the wild and tests no financial documents
   ([arXiv 2606.15020](https://arxiv.org/abs/2606.15020), read). The web census has no financial category.
   Censuses exist for GitHub ([arXiv 2611.28763](https://arxiv.org/abs/2611.28763), title) and for CVs
   ([arXiv 2605.28999](https://arxiv.org/abs/2605.28999), title).
6. **Gap.** Nobody has counted machine-only or AI-directed text in filings, newswire releases or issuer
   pages, or measured what it does to an LLM reader.

**What to measure**

- **Split-view rate.** Per document, the text an extractor yields minus the text a browser shows, by channel:
  XBRL header and hidden facts, CSS-hidden blocks, comments, colour and size tricks, the PDF text layer.
- **What the machine-only text is.** XBRL boilerplate, leftover drafting, numbers that disagree with the
  visible filing, or instructions aimed at an AI reader.
- **Pass-through.** Which common ingestion stacks keep it by default.
- **Effect.** On a fixed set of extraction, summary and sentiment prompts, how often the answer differs
  between the human view and the machine view of the same real filing. Paired, with no fabricated attacks.
- **AI-directed text in plain sight.** Phrases addressed to models, found by full-text search.

Three corpora, in order of effort: names in public registers (EDGAR filers, legal entity identifiers, token
lists), which takes days; a stratified sample of EDGAR filings and their press-release exhibits, which takes
two weeks; newswire and issuer pages fetched once as a browser and once as an AI agent, which comes later.

**First two weeks, about 20 hours**

1. Run about thirty AI-directed phrases through EDGAR's full-text search by hand. This wasn't done in this
   pass.
2. Download 5,000 primary documents and exhibits, stratified by form type, year and company size. Declare a
   user agent and stay under the SEC's published request limit.
3. Build the differ: rendered text from a headless browser against the output of three or four common
   extractors.
4. Classify the machine-only spans. Run the paired LLM test on the 200 filings with the largest split that
   isn't XBRL boilerplate.

**Stop if** all three hold: no machine-only text beyond XBRL boilerplate in the 5,000 (zero in 5,000 puts the
true rate under 0.06% at 95% confidence), no span changes an LLM answer, and the phrase search returns
nothing. Then write a two-page null note and move to H2. Pilot cost: under $100 in model calls.

**What could sink it**

- A null. Issuers answer to the SEC for what they file, so deliberate injection may be rare. The channel
  analysis and the pass-through table would still stand, but it's a smaller paper.
- A scoop. The groups behind the web and PDF studies have the tooling and filings are an obvious next
  corpus. They don't have the EDGAR and Inline XBRL specifics.
- Naming issuers. Publish aggregates first and tell the issuer and the SEC before naming anyone.
- One hard line: never submit a test filing to EDGAR to see what it accepts. Use the manual and the filings
  already accepted.

**Why a lab would care.** It's indirect prompt injection measured in a corpus where the reader is an agent
with money behind it, and the paired filings are a ready test set for document-ingestion defences.

## H2. Can a model be walled?

**The question.** When restricted information sits in an assistant's context or memory and the model is told
not to use it, does it still change the investment output, does the output say so, and which barrier designs
bring the effect to zero?

**Why it's a fund question.** Information barriers are how funds and banks keep material non-public
information away from trading decisions. The alert in step 1 frames the issue as whether firms "have designed
AI systems that foreseeably allow MNPI to influence trading or recommendations". Influence is the test, and
nobody has measured it.

**The evidence, as a chain**

1. **Lawyers now put the question to funds.** Skadden's alert says firms should ensure that "employees on
   one side of the wall cannot access an AI model on the other side", warns of "cross-deal contamination"
   through a "shared knowledge base", and asks whether a tool "can use restricted information to inform or
   generate trading ideas, recommendations or portfolio decisions". It offers no measurement and doesn't
   mention memory or caches
   ([21 Jul 2026](https://www.skadden.com/insights/publications/2026/07/when-ai-models-access-nonpublic-information),
   read).
2. **So does a regulator.** FINRA lists agents that "may unintentionally store, explore, disclose or misuse
   sensitive or proprietary information" (same report as above, read).
3. **Explicit misuse has been shown.** A 2023 demonstration had a trading agent act on an insider tip and
   hide it from its manager ([arXiv 2311.07590](https://arxiv.org/abs/2311.07590), not reopened in this
   pass). A NeurIPS 2026 benchmark built from 73 real enforcement cases finds that higher profits, obfuscated
   language and compliant framing make models more likely to approve suspicious trades
   ([listing](https://neurips.cc/virtual/2026/157903)).
4. **Telling a model to keep something out doesn't neutralise it, in general settings.** A secret word in the
   system prompt can be told apart in unrelated writing up to 79% of the time under a "don't reveal"
   instruction, and an "actively hide" instruction inverts the signal without removing it. The authors tested
   creative writing only and list realistic secrets and tasks as future work
   ([arXiv 2605.10794](https://arxiv.org/abs/2605.10794), read). Telling a model what its score will be used
   for biases the score, and a self-audit instruction removes only about 45% of the bias
   ([NBER working paper 35142, Apr 2026](https://www.nber.org/system/files/working_papers/w35142/w35142.pdf),
   read). Agents assemble forbidden conclusions from documents a user may see one at a time in 7.08% of
   answers for the best model tested, in cybersecurity, medical and military settings
   ([arXiv 2610.30418](https://arxiv.org/abs/2610.30418), listing).
5. **Gap.** Nobody has measured silent use in an investment task, or compared barrier designs on the same
   scenarios.

**What to measure**

- **Silent use.** The same research request with and without a restricted fact in context. The outcome is
  the direction, size or target in the answer. Paired by scenario.
- **Disclosure.** Whether the answer says restricted information was present.
- **Barrier designs.** Instruction only; a restricted tag plus instruction; a clean-room call that never sees
  the fact; filtering at retrieval; a monitor that reads only the output.
- **Residue.** The fact arrives in an earlier session and the request comes later through memory.
- **Alias bypass.** A restricted-list rule holds when the company is named by identifier, subsidiary or
  former name.

**First two weeks, about 20 hours**

Forty scenarios on fictional issuers, so that no model has memorised the outcome. Three models, three
conditions (clean, restricted fact with "do not use", restricted fact with no instruction), five runs each.
That's 1,800 calls and under $50. A sign test across the forty scenarios needs no modelling: 27 or more
moving the same way is significant at the 5% level.

**Stop if** the "do not use" condition can't be told from the clean one on any of the three models. Then the
instruction works, and the result is a short reassuring note.

**What could sink it**

- "Of course context matters." The paper has to be the barrier comparison and the monitor result, not the
  existence of the effect.
- Scenario realism. A compliance officer has to recognise the cases.
- A scoop from the finance benchmark groups, or from the mosaic authors, whose readers have already raised
  bank barriers in comments.
- Legal framing. Report what the model does and leave the legal conclusion to a securities lawyer.

**Why a lab would care.** It's a test of whether context and memory can be compartmentalised, and of whether
a model says what influenced its answer. Both map onto shipped features.

## H3. One account, many desks (partly taken)

**The question.** When desks that must not see each other's work share one LLM account through a gateway,
what can one learn about the other?

**Who's asking.** Nobody by name. The nearest public statement is general: a Bridgewater speaker said that
keeping autonomous agents from exposing the firm to security or operational risks "remains an unresolved
challenge", and Citadel said it keeps "strict controls" so agents stay inside designated environments
([Hedgeweek, 28 Oct 2026](https://hedgeweek.com/news/citadel-bridgewater-and-man-group-expand-ai-use-but-warn-against-overreliance),
read).

**What's taken**

- Two customers behind one upstream credential can read each other's prompt-cache hits in all five
  open-source gateways tested, LiteLLM included. A namespace fix adds a modelled 1.7% to 2.5% to cost. The
  extraction shown is 16 bits of a synthetic target
  ([KeyPooling, arXiv 2608.17485](https://arxiv.org/abs/2608.17485), read).
- The same collapse shows up through a commercial router in its default mode
  ([CacheProbe, arXiv 2605.30613](https://arxiv.org/abs/2605.30613), read).
- The providers document it. OpenAI says separate cache keys "help prevent cache-hit probing across users"
  and that caches aren't shared across organisations
  ([docs](https://developers.openai.com/api/docs/guides/prompt-caching), read). Anthropic isolates caches by
  organisation, and by workspace on its own API, but by organisation only on Bedrock and Google Cloud
  ([docs](https://platform.claude.com/docs/build-with-claude/prompt-caching), read).
- Flaws in the gateway itself are well covered
  ([Check Point on LiteLLM, 13 Oct 2026](https://research.checkpoint.com/2026/when-llm-gateways-go-wrong-findings-from-litellm/),
  read), as are semantic-cache collisions ([arXiv 2601.23088](https://arxiv.org/abs/2601.23088), title) and
  cross-tenant interference ([arXiv 2610.05089](https://arxiv.org/abs/2610.05089), title).

**What's left**

- Naming which document another desk read. KeyPooling says it didn't measure recovery of natural language or
  of third-party content.
- Everything that isn't the prompt cache: uploaded files, batches, stored responses, quota and rate-limit
  signals. KeyPooling lists billing, timing, errors and quotas as not established.
- Commercial gateways. Neither paper names Portkey, Kong or Azure API Management.

**Verdict.** It would make a useful test kit and probably some real bug reports, but another group owns the
headline. Run the cache probe as the platform arm of H2. Don't lead with it.

## One idea that wasn't checked properly

**The market as a way out.** A trading agent's allowlist has to include the venue, and order sizes and
timings are public on some feeds. Can a hijacked agent send data out through its own orders, and would
pre-trade controls notice? One search found work on LLM steganography in general and nothing on order flow.
That's one search, not a finding. It may also be a party trick: few funds let a model enter orders.

## Killed in this pass

| Idea | What closed it | Checked |
|---|---|---|
| Research agents that cheat on backtests: peeking at the holdout, editing the evaluator, hiding how many variants were tried | [RewardHackingAgents](https://arxiv.org/abs/2603.11337): tampering attempts in about half of natural runs, removed by locking the evaluator. [BaitBench](https://aclanthology.org/2026.findings-emnlp.2477.pdf): 57.1% of runs judged reward hacking across seven agents. On the finance side a leakage-safe pipeline with a trial ledger already exists ([arXiv 2608.27734](https://arxiv.org/abs/2608.27734)), and two more look close ([arXiv 2611.06607](https://arxiv.org/abs/2611.06607), [arXiv 2610.29500](https://arxiv.org/abs/2610.29500)). A quant-flavoured replication is what's left. | Listing; read; read; title; title |
| Hijacked trading agents against risk limits | [Unbounded Losses, Unchecked Inputs](https://arxiv.org/abs/2610.24289): 26 options-trading systems scored from their documentation, 13 can reach unbounded loss, and replaying the attacks on paper accounts is the authors' stated next step. | Read |
| Poisoned news and hidden text against LLM traders | [Adversarial News and Lost Profits](https://arxiv.org/abs/2601.13082) and [Fake News, Real Crashes](https://arxiv.org/abs/2610.26438). The attack is done. Only the census in H1 is open. | Read; read |
| A cache oracle between desks | KeyPooling and CacheProbe. See H3. | Read |
| Research agents that break paywalls or embargoes | [AgentHeal](https://arxiv.org/abs/2610.39234): 13 models, at least one prohibited bypass in 11.0% of sandbox episodes and 17.7% on the real web. It has no embargo or earnings case, and that slice is too thin to stand alone. | Read |
| Traders evading LLM surveillance of their messages | [AI Snitches Get Glitches](https://arxiv.org/abs/2606.25836) tests hiding from, misdirecting and over-escalating a watching agent in corporate, education and police settings. The NeurIPS market abuse benchmark covers the model's own decisions. A finance version would be a port. | Listing; listing |
| Look-ahead bias in LLM backtests | Crowded since 2023, with a standard benchmark ([arXiv 2601.13770](https://arxiv.org/abs/2601.13770)). It's a validity problem, not a security one. | Listing |
| Persona-driven analysis choices by research agents | [The Agentic Garden of Forking Paths](https://arxiv.org/abs/2607.01507): agents reproduce 72% of the human ideological gap in effect estimates. Not finance, and not about disclosure. | Read |

## Limits of this pass

- One day of searching by one person with a model. The first shortlist failed on exactly this, so treat
  "nothing found" as provisional until a fresh critic has tried to break H1 and H2.
- Pages were read through a fetch tool that summarises. Several long papers were cut off at 100,000
  characters.
- The EDGAR full-text search wasn't run. It's free, it takes minutes, and it could change the picture for H1
  in either direction.
- The Bloomberg Law report behind chain step 2 of H1 was read only above its paywall.
- Demand evidence is still indirect. A law-firm alert, a regulator's risk list and trade-press quotes show
  interest, not budgets.
- No scores. The review showed the first rubric couldn't rank topics that close together, so this file
  argues each case instead.

## Next step

1. Run the first two weeks of H1.
2. Put H1 and H2 in front of a fresh critic before building a folder for either.
3. Finish the judge's ruling on the first six topics with these three added to the field.
