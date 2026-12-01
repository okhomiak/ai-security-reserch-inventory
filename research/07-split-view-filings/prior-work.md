# Prior work and search log: split-view filings

Checked 30 Nov and 1 Dec 2026, in five passes: two by the author, one by an independent reviewer, one by the
author to check the reviewer, and one by the author on the sharper question in
[who-is-speaking.md](who-is-speaking.md).

How each entry was checked: **read** means the page was opened through a fetch tool that returns a summary
with short quotes, and for long pages only the first 100,000 characters; **listing** means only an abstract,
listing or demo page was read; **title** means it appeared in search results and wasn't opened. Nothing here
was read in full by a person. Check quotes against the originals before reusing them.

The reviewer spot-checked 13 claims from this folder against their sources. The results are in section 7 of
the [critique](critique.md).

## Closest work

| Work | Date | What it did | What it leaves open | Checked |
|---|---|---|---|---|
| [Adversarial News and Lost Profits](https://arxiv.org/abs/2601.13082), Rizvani, Apruzzese and Laskov, accepted at IEEE SaTML | 19 Jan 2026 | The closest effect study in finance. A clause hidden in a `display:none` span in news headlines flipped FinBERT's sentiment on 65.6% of them, and flipped the general-purpose models on 40.0% to 86.4% (the abstract says six models, the body lists seven). A trading backtest lost up to 17.7 percentage points of annual return. Of four scraping libraries, only newspaper3k strips some hidden tags. Three trading platforms do no real cleaning. Of 27 practitioners surveyed, 16 said data providers prepare their news data | Headlines, not filings. No census of any corpus. Says "We are not aware of whether news vendors" sanitise | Read: abstract and body. The first version of this folder called it "an older sentiment model, not an LLM pipeline". That was wrong |
| [Indirect Prompt Injection in the Wild](https://arxiv.org/abs/2604.27202), Khodayari and others | 1 May 2026, revised 5 Nov 2026 | Scanned 1.2 billion URLs on 24.8 million hosts. Found about 15,300 injected instructions on about 11,700 pages. About 70% sit in non-rendered HTML. Ran 5,200 tests on 13 models: compliance up to 8% for smaller models | No financial category. No filings, press releases or issuer pages. Looks for instructions, not for hidden facts | Read: abstract, twice. The first pass also took 2,042 hosts and 0.6% for closed models from the body. Neither is in the abstract and the reviewer couldn't confirm them |
| [What Users See Is Not What Models Read](https://arxiv.org/abs/2606.15020), Tulane | 2026 | Catalogues 25 gaps between what a PDF shows and what extractors read. Every service tested exposed 12 to 21 of them | PDF only, no HTML or Inline XBRL. Nothing found in the wild. No financial documents | Read once. The reviewer couldn't open it |
| [Fake News, Real Crashes](https://arxiv.org/abs/2610.26438), Texas A&M | 19 Oct 2026 | Planted posts move an LLM trading agent: 61.7% attack success for fabricated facts against 13.8% for prompt-style injection | Visible text on social and news channels. Filings aren't treated as a channel. No census | Read once. The reviewer couldn't open it |
| [The Stanford EDGAR Filings Dataset](https://huggingface.co/papers/2606.18192), Bettencourt, Ding and Giesecke, arXiv 2606.18192 | 16 Jun 2026 | Rebuilds SEC filings as "layout-faithful MultiMarkdown" for pretraining. A 152-billion-token public snapshot, from an archive of 18.5 million filings. A forecasting benchmark and an OCR benchmark | The abstract says nothing on hidden content. Two questions follow: does the conversion keep non-rendered text, and so does pretraining data built from EDGAR carry it? A group that has rebuilt the whole corpus could run this census as a by-product | Listing. Found by the reviewer |
| [How to Talk When a Machine is Listening](https://www.nber.org/papers/w27950), Cao, Jiang, Yang and Zhang, NBER 27950 | Oct 2020 | Firms whose filings are read more by machines avoid words that algorithms score as negative, and their executives sound more positive to audio software | Visible wording only. It's the academic evidence that issuers write for machine readers, which the first version of this folder took from a vendor blog and a news piece | Listing. Found by the reviewer |
| [Lazy Prices](https://www.nber.org/digest/nov18/w25084.shtml), Cohen, Malloy and Nguyen | 2018 | Year-on-year changes in report wording predict returns: 34 to 58 basis points a month, up to 188 for risk-factor changes. Firms are sorted into quintiles by similarity | Its sample runs from 1995 to 2014, before Inline XBRL. Whether it counts numbers as terms wasn't established | Read: the digest by both, about half the paper by the reviewer |
| [Loughran-McDonald Stage One parse](https://www3.nd.edu/~mcdonald/Word_Lists_files/Documentation/Documentation_StageOne_10-X_Parse.pdf), Notre Dame | Undated | The standard academic cleaning of annual and quarterly reports. Deletes `<XBRL>` blocks and number-heavy tables, strips the remaining tags, keeps the text | Nothing on Inline XBRL or hidden text. Stripping tags keeps their contents, so header text may survive in the cleaned files. Nobody found has checked | Read by both |
| edgartools 6.5.0 and unstructured 0.27.38 | Installed 30 Nov 2026 | Both delete the Inline XBRL header on purpose. unstructured's source calls it "Inline XBRL hidden facts, contexts, and units" | Neither handles text hidden by style. Shows practitioners already know about the header | Read: installed source |
| [sec-api Extractor reference](https://sec-api.io/api-reference/extractor.md) | Undated | Returns one item section per call. Text output is "formatted plain text with no XBRL, XML or HTML tags" | Silent on hidden elements. The header sits outside every item, so section extraction can't return it | Read by both |
| [Who Is Prompt-Injecting Coding Agents?](https://arxiv.org/abs/2611.28763) | Nov 2026 | By its title: a census of hidden AI-directed text on GitHub | A different corpus | Title |
| [Measuring Real-World Prompt Injection Attacks in LLM-based Resume Screening](https://arxiv.org/abs/2605.28999) | May 2026 | By its title: a census in CVs | A different corpus | Title |
| [PhantomLint](https://arxiv.org/abs/2508.17884) | Aug 2025 | By its title: detection of hidden LLM prompts in structured documents | Read it for the detection method before building more of the instrument | Title |
| [Auditable LLM Extraction of Financial Data from SEC 10-K Filings with Inline XBRL Validation](https://neurips.cc/virtual/2026/166661) | NeurIPS 2026 | Uses the issuer's XBRL facts to check what a model extracted from eight annual reports | Uses the tags as ground truth. Doesn't look at hidden facts or at any difference between rendered and extracted text | Listing |
| [Google, AI threats in the wild](https://blog.google/security/prompt-injections-web/); [CrackedPDFs](https://arxiv.org/pdf/2607.19396); [a post on financial PDFs](https://dev.to/coridev/hidden-prompt-injections-in-financial-pdfs-and-where-a-scrub-step-fits-1kp8); [edgar-project issue 112](https://github.com/ss9077/edgar-project/issues/112) | 2026 | By their titles: a web measurement, a PDF benchmark and two practitioner notes on hidden instructions in financial documents | None looks like a count in filings. Open them before the detailed run | Title. Found by the reviewer |
| [Whose Facts Win?](https://arxiv.org/abs/2601.03746), Schuster, Gautam and Markert | 7 Jan 2026 | Thirteen open-weight models, synthetic sources. Models prefer government and newspaper sources to individuals and social media when facts conflict. Repeating a claim from a weaker source can reverse that | Not finance. Says nothing on what an official address does for a filing nobody vetted | Listing |
| [Overcoming the Retrieval Barrier](https://arxiv.org/abs/2601.07072), MBZUAI | 2026 | Injected text that isn't tuned for retrieval is almost never retrieved for natural queries. A tuned trigger gets near-100% retrieval across 11 benchmarks and 8 embedding models | A pipeline that follows a ticker has no such barrier. Not tested on filings | Listing |
| [Utilizing Metadata for Better Retrieval-Augmented Generation](https://arxiv.org/html/2601.11863), Virginia Tech | 17 Jan 2026 | On 25 annual reports cut into 4,490 pieces, retrievers confuse pieces from different companies and years. Prefixing metadata helps | Which company and which year, not who wrote the document. Annual reports only | Listing |
| [Authority, Truth, and Citation Bias](https://arxiv.org/abs/2606.13104), BITS Pilani, ICML 2026 | 2026 | 220,564 prompts, seven models, four domains. Attaching a citation, real or made up, changes how often models get a claim wrong | Finance isn't a domain. Effects on false claims are mixed | Listing |
| [Evaluation of Attribution Bias in Generator-Aware Retrieval-Augmented Large Language Models](https://arxiv.org/abs/2410.12380) | 2024 | By its title: how retrieval-augmented models treat authorship | Not opened | Title |

## The rules and the data

| Source | What it gives | Checked |
|---|---|---|
| [EDGAR Filer Manual, volume II, chapter 5](https://www.sec.gov/files/edgar/filermanual/edgarfilermmanual-vol2-c5.pdf) | Allowed HTML and Inline XBRL. Style attribute allowed. No CSS property prohibited in the part read. Header in a `display:none` block (5.2.5.13). Hidden facts "not intended for display", with mostly "should" rules on what may be hidden (5.2.5.14). Comments allowed. Scripts and external references barred | Read three times, first 100,000 of 104,013 characters |
| [Regulation S-T, Rule 304](https://codes.findlaw.com/cfr/title-17-commodity-and-securities-exchanges/cfr-sect-17-232-304/), 17 CFR 232.304 | Filers "may not present in a graphic or image file information such as text or tables that users must be able to search and/or download into spreadsheet form". Graphic material is "deemed part of the electronic filing". A narrative description or transcript of omitted graphics is too, but a good-faith one is "not subject to the civil liability and anti-fraud provisions" | Read: a legal publisher's copy, not the official one |
| [A filing agent on graphics](https://www.toppanmerrill.com/?p=1997), Toppan Merrill | Asks "Can a proxy card be created as a graphic in HTML?" and answers no, "unless the graphics are supported with searchable text". Doesn't say how that text is styled | Read by both |
| [EDGAR Filer Manual, volume II, chapter 6](https://www.sec.gov/files/edgar/filermanual/edgarfilermmanual-vol2-c6.pdf) | Validation errors in XBRL are treated as warnings and the attachments are usually removed. Nothing on hidden facts | Read |
| [Vendor help page on the hidden-fact warning](https://docs.certentcdm.insightsoftware.com/hc/en-us/articles/30599584951949-Hidden-Fact-Eligible-for-Transform-EDGAR-Warning) | EDGAR reports facts hidden against rule 5.2.5.14 as a warning | Read |
| [Accessing EDGAR Data](https://www.sec.gov/os/accessing-edgar-data), SEC | At most 10 requests a second. Declare a user agent with a contact. Index files and daily archives are published. "The SEC does not allow botnets or automated tools to crawl the site". An accession number holds the submitter's number, the year and a running count of that submitter's filings | Read twice |
| [EDGAR Next notice](https://www.sec.gov/newsroom/whats-new/compliance-edgar-next-now-required-file-edgar), SEC | From 15 Sep 2025, filing needs individual Login.gov credentials and multifactor authentication | Read |
| SEC cases against [Murray](https://www.sec.gov/news/press-release/2017-107) and [Simmons](https://www.sec.gov/litigation/litreleases/lr-25478) | A fake tender offer for Fitbit filed on EDGAR in November 2016 through an account opened in someone else's name. False documents filed through EDGAR in 2020 to support a fake offer for BlueLinx | Read |
| [One accepted proxy filing on EDGAR](https://www.sec.gov/Archives/edgar/data/320193/000119312522003593/d399129ddefa14a.htm), filed 6 Jan 2022 | The live copy of one of the pilot's three documents with white half-point text. Used for the fetch probe in [pilot/](pilot/README.md) | Read on 1 Dec 2026 |
| [SEC v. Nedev and others](https://www.sec.gov/news/press-release/2015-110), 4 Jun 2015 | A false tender offer for Avon, filed on EDGAR in May 2015 by an entity called PTG Capital Partners, "led to a 20-percent increase in the value of Avon stock". A false EDGAR filing in 2012 targeted Rocky Mountain Chocolate Factory | Read |
| The two hoax filings, still on EDGAR: [Avon, 2015](https://www.sec.gov/Archives/edgar/data/0000008868/000164016015000003/avptoc1.txt) and [Rocky Mountain Chocolate Factory, 2012](https://sec.gov/Archives/edgar/data/785815/000156465212000001/0001564652-12-000001.txt) | Both sit in the target company's folder. Used for the hoax probe in [pilot/](pilot/README.md), next to two genuine tender-offer filings | Read on 1 Dec 2026 |
| [Fortune on the Avon hoax](https://fortune.com/2015/05/15/sec-enables-avon-stock-scam-and-doesnt-seem-to-care/), 15 May 2015 | Shares rose nearly 15% before a halt. An SEC spokesman: "We don't take down documents, or amend them, or pass judgment on them", and EDGAR is "a repository for what is filed, not what is accurate". The filing called the bidder by two names | Read |
| Law firm notes on notices of exempt solicitation: [Goodwin, 30 Jan 2026](https://www.goodwinlaw.com/en/insights/blogs/2026/01/sec-staff-reverses-position-on-voluntary-notices-of-exempt-solicitation), [Sullivan & Cromwell, Jan 2026](https://www.sullcrom.com/insights/memo/2026/January/SEC-Restricts-Voluntary-Submissions-Exempt-Solicitations), [Goodwin, 16 Sep 2026](https://www.goodwinlaw.com/en/insights/blogs/2026/09/sec-proposes-modernizing-proxy-solicitation-rules) | A holder of more than $5 million who solicits must file a notice. Until 23 Jan 2026 the staff let others file one voluntarily. Then it said it "will object". 220 notices in the first half of 2025, with five proponents behind 113 of them. About 80% of 2025's notices looked voluntary. A September 2026 proposal, Release 33-11439, would rescind the notice rule | Read |
| [sec-api, notices dataset](https://sec-api.io/datasets/form-px14a6g-files) | About 3,600 notices since 1994, filed by "a soliciting person other than the registrant". Voluntary filers wanted their material "on the public EDGAR record alongside the registrant's proxy statement" | Read |
| [SEC v. Jindal](https://www.sec.gov/enforcement-litigation/litigation-releases/lr-26665), 7 Oct 2026 | A forged audit report, from a man posing as a registered auditor, went into an issuer's annual report | Read |

## Evidence about funds and issuers

| Source | What it says | Checked |
|---|---|---|
| [OpenAI case study on Balyasny](https://openai.com/index/balyasny-asset-management), 6 Mar 2026 | About 95% of roughly 180 investment teams use an in-house AI research system that synthesises "filings, research, and earnings". Evaluation includes "robustness to noisy inputs" | Read by both |
| [Anthropic, Claude for Financial Services](https://www.anthropic.com/news/claude-for-financial-services), 15 Jul 2025 | Bridgewater's AIA Labs quoted. Connectors to Daloopa, FactSet, S&P Global and others. "Every claim links directly to its original source" | Read |
| [Hebbia, how hedge funds use it](https://www.hebbia.com/blog/how-hedge-funds-use-hebbia), 21 Nov 2025 | Six fund workflows, including comparing disclosures across a decade of annual reports | Read |
| [Hedgeweek](https://hedgeweek.com/news/citadel-bridgewater-and-man-group-expand-ai-use-but-warn-against-overreliance), 28 Oct 2026 | Citadel, Bridgewater and Man Group on agents. Bridgewater: containing them "remains an unresolved challenge" | Read |
| [FINRA 2026 oversight report](https://finra.org/rules-guidance/guidance/reports/2026-finra-annual-regulatory-oversight-report/gen-ai) | Summarisation and extraction are the top use. Agent risks listed. No mention of prompt injection | Read |
| [DFIN](https://www.dfinsolutions.com/knowledge-hub/blog/tailoring-shareholder-materials-ai-and-large-language-models), 5 Apr 2026 | Advises issuers to tailor shareholder materials for LLMs | Read |
| [Bloomberg Law](https://news.bloomberglaw.com/artificial-intelligence/investors-companies-capitalize-on-ai-parsed-financial-filings), 26 May 2026 | Some companies draft filings so AI tools "would be more likely to miss or downplay information" | Opening paragraphs only |
| [Microsoft on recommendation poisoning](https://www.microsoft.com/security/blog/2026/02/10/ai-recommendation-poisoning/), 10 Feb 2026 | 50 prompts from 31 companies in 14 industries, finance included | Read |
| [Post on a tokenised-deposits report](https://richturrin.substack.com/p/i-found-a-prompt-injection-attack) | Two transparent-text prompts in a company's research PDF. Of four chat products tried, two followed them and one flagged them | Read, undated |
| [Morgan Lewis](https://www.morganlewis.com/pubs/2026/09/ai-prompt-injection-a-new-class-of-risk-and-best-practices), 22 Sep 2026 | Two court filings with white-on-white text in 2026. Says the risk "extends to contracts, diligence materials, regulatory submissions" and reports no case in a regulatory filing | Read |
| Reports that hidden text steers chat search and AI browsers ([heise](https://heise.de/-10222643), [Brave](https://brave.com/blog/unseeable-prompt-injections/)) | Background for the agent-fetch route | Title |
| [Caixin](https://www.caixinglobal.com/2026-08-14/in-depth-how-gamed-ai-answers-can-lead-investors-astray-102474047.html), 14 Aug 2026 | Vendors in China shape what chatbots tell investors about listed companies before earnings, for about 50,000 yuan a quarter. They promise that 80% to 90% of investors who ask will see the tailored version | Opening sections only. Paywalled |
| [USTP, HHL and nexxar](https://www.ustp.at/en/stories/news/study-ai-optimised-reporting), 17 Mar 2026 | Over 2,500 ChatGPT answers about 20 listed companies' reports. 85% of citations point to company content. 63% of fact-checked answers were complete and correct. HTML reports were cited about three times as often as PDFs | Read |
| [UK Investor Relations Society](https://irsociety.org.uk/node/838), 3 Sep 2026 | A guide for investor relations teams on being read well by AI models | Interview only. The guide is for members |
| [A proxy-research vendor on the Harvard governance forum](https://corpgov.law.harvard.edu/?p=179541) | Its tool ingests filings within an hour of publication for stewardship teams. By its own benchmark, general-purpose models are about 84% accurate on proxy statements | Read, undated. A vendor's claims about itself |

The reviewer re-opened only the Balyasny page in this table. The others were read once.

## Searches

**First pass, author, 30 Nov 2026.** Forty-six searches across about twenty fund ideas. The nine aimed at this
topic:

- prompt injection hidden text SEC EDGAR filings inline XBRL "ix:hidden" LLM financial analysis attack
- hidden instructions in earnings press releases 10-K filings manipulate LLM sentiment trading signal
  invisible text study 2026
- measurement hidden text SEC EDGAR filings "display:none" OR "white text" OR "zero font" census prompt
  injection corporate disclosures in the wild LLM readers
- indirect prompt injection in the wild web-scale measurement census crawl hidden instructions websites 2026
  study prevalence
- AI agent cloaking websites serve different content to AI crawlers measurement study prevalence 2026
- "inline XBRL" hidden facts OR "ix:hidden" LLM extraction errors 10-K HTML hidden content model reads differs
  from rendered filing
- hidden prompt injection found in analyst report OR "press release" OR "investor presentation" OR "annual
  report" white text instructs AI to recommend stock 2026
- companies draft filings so AI tools miss or downplay negative information LLM summarization obfuscation
  burial material weakness going concern study benchmark 2026
- EDGAR Filer Manual hidden text "display:none" not permitted OR prohibited HTML filings "ix:hidden" rules

**Second pass, author, 30 Nov 2026.** Fourteen searches and thirteen pages opened:

- hedge funds LLM read SEC filings 10-K 8-K AlphaSense Hebbia Fintool Daloopa Balyasny Bridgewater Claude
- extract text from SEC inline XBRL filing for LLM remove ix:header hidden tags edgartools sec-parser
  unstructured
- EDGAR Filer Manual "ix:hidden" restrictions which facts may be hidden "-sec-ix-hidden"
- fake EDGAR filing hoax tender offer filed by unknown filer
- SEC "Accessing EDGAR Data" fair access 10 requests per second declare user agent
- hidden text OR "HTML comments" OR "invisible text" in SEC EDGAR filings study accounting research
- "Lazy Prices" Cohen Malloy Nguyen changes to 10-K language predict returns
- ChatGPT search hidden text manipulation, LLM browsing tools and display:none
- event-driven hedge funds LLM parse 8-K earnings release seconds after filing
- EDGAR Next filer access changes 2025
- Anthropic "Claude for Financial Services" launch Bridgewater AIA Labs connectors
- Balyasny AI research assistant analysts filings
- Workiva DFIN Toppan Merrill share of SEC filings
- LLM web fetch tool html to markdown keeps hidden display:none text, AI browser, Brave Comet research

**Third pass, reviewer, 30 Nov and 1 Dec 2026.** Fourteen searches and ten pages read. They're listed in
section 9 of the [critique](critique.md).

**Fourth pass, author, 1 Dec 2026.** Two searches and eleven pages opened, to check the reviewer's findings
before accepting them: the abstract and body of arXiv 2601.13082, the abstract of arXiv 2604.27202, the
Stanford dataset listing, the NBER page for the Cao paper, the sec-api reference, the Stage One parse
documentation, the filing agent's article, Rule 304, and one filing on EDGAR.

- 17 CFR 232.304 "Graphic, image, audio and video material" Regulation S-T text
- "d399129ddefa14a.htm" Apple DEFA14A 2022 sec.gov Archives edgar data 320193

Across the four passes, 39 searches were aimed at this topic. None returned a count of hidden or machine-only
text in filings.

**Fifth pass, author, late 1 Dec 2026.** Twenty-three searches and 24 pages opened, for
[who-is-speaking.md](who-is-speaking.md).

Eight phrase searches limited to sec.gov. The search tool matched by meaning, not by exact phrase:

- "ignore previous instructions"
- "ignore all previous instructions"
- "if you are an AI" OR "if you are a large language model" OR "if you are an LLM"
- "as an AI language model"
- "note to AI" OR "attention AI" OR "AI assistants should" OR "AI systems reading this"
- "disregard previous instructions" OR "disregard all prior instructions" OR "disregard all previous
  instructions"
- "you are a helpful assistant"
- "when summarizing this" OR "in any summary of this document" OR "language models should" AI

Fifteen open searches:

- hidden prompt injection found in press release OR "investor presentation" OR "annual report" OR "white
  paper" invisible text instructs AI summarizers real case 2026
- generative engine optimization investor relations manipulate what ChatGPT says about stock hidden text
  llms.txt companies optimize filings for AI 2026
- pump and dump LLM poisoning manipulate AI chatbot stock recommendations fake articles penny stock 2026 SEC
  warning
- voluntary "notice of exempt solicitation" PX14A6G SEC staff C&DI 2025 who may file abuse publicity
- fake SEC filing EDGAR hoax false filing stock price moved 2024 OR 2025 OR 2026 fraudulent Form filed
  impersonating
- LLM RAG SEC filings misattribution filed by third party "subject company" activist statement attributed to
  company EDGAR pipeline
- indirect prompt injection through SEC EDGAR filing attacker files document trusted source LLM trading agent
  threat model
- do LLMs trust authoritative sources more prompt injection success source credibility official domain RAG
  study 2026
- Avon fake tender offer PTG Capital EDGAR filing 2015 SEC charges stock jumped hoax filing
- how many notices of exempt solicitation filed per year PX14A6G record number 2024 2025 voluntary filings
  increase data
- LLM confuses who is speaking retrieved chunks lose author attribution RAG "speaker attribution" OR "source
  attribution" financial documents proxy fight shareholder proposal study
- SEC EDGAR "does not verify" OR "not reviewed" accuracy of filings anyone can file Form ID subject company
  filings by third parties appear on company page
- "PTG Capital Partners" Avon Products tender offer filing sec.gov Archives edgar 2015 SC TO-C
- "PST Capital Group" Rocky Mountain Chocolate Factory tender offer 2012 sec.gov Archives edgar filing
- "SC TO-C" unsolicited proposal to acquire all outstanding shares press release sec.gov/Archives/edgar 2015
  OR 2016 OR 2019 third party tender offer pre-commencement communication (limited to sec.gov)

None of the 23 returned a study of who is speaking in a company's EDGAR feed, or a test of real hoax filings
on models. Four pages were opened and set aside as off the point: an investor alert on fake ownership forms
sent by email, an inspector general's alert on people posing as SEC staff, a spoofing case, and one small
company's annual report that a phrase search surfaced. About a dozen pages on sec.gov were opened in this
pass, one at a time, through the fetch tool.

**Not run.** A query against the SEC's own full-text search, for AI-directed phrases in filings. The session
blocked the request. A starting list of phrases is in [plan.md](plan.md). The web search limited to sec.gov,
tried in the fifth pass, is no substitute.

## Before starting, search again for

- "EDGAR" or "SEC filings" with "hidden text", "prompt injection", "split view" or "machine-readable only" on
  arXiv and SSRN from December 2026 onward.
- Follow-ups to the web census, the PDF study and the Stanford dataset that add hidden-content analysis.
- Finance and accounting working papers that cite the Cao paper and look at markup, not only wording.
- Vendor posts on how they parse filings: Bloomberg, FactSet, AlphaSense, Hebbia, Daloopa.
- Issues and changelogs in edgartools and unstructured that mention hidden text.
- "EDGAR" with "hoax filing", "third-party filing" or "subject company" next to "LLM" or "language model".
- Follow-ups to the metadata paper that add who filed a document, not only which company it's about.

## Read in full before the detailed run

1. Adversarial News and Lost Profits, for its threat model, its library analysis and its survey questions.
2. The web census, for its taxonomy of hiding techniques and its validation method.
3. The PDF split-view study, for the dual-view idea and its scanner.
4. PhantomLint, for a detector to compare with the pixel check in [pilot/](pilot/README.md).
5. EDGAR Filer Manual chapter 5, Regulation S-T Rule 304 and the EDGAR XBRL Guide, as documents, not through
   a summary.
6. Lazy Prices, for its four similarity measures and whether numbers count as terms.
7. The Stanford dataset paper, for how its conversion treats the Inline XBRL header and text hidden by style.
8. The SEC's complaint in the Avon case and the two hoax filings, as documents.
