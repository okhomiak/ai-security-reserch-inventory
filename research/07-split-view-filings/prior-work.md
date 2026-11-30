# Prior work and search log: split-view filings

Checked 30 Nov 2026, in two passes on the same day.

How each entry was checked: **read** means the page was opened through a fetch tool that returns a summary
with short quotes, and for long pages only the first 100,000 characters; **listing** means only an abstract,
listing or demo page was read; **title** means it appeared in search results and wasn't opened. Nothing here
was read in full by a person. Check quotes against the originals before reusing them.

## Closest work

| Work | Date | What it did | What it leaves open | Checked |
|---|---|---|---|---|
| [Indirect Prompt Injection in the Wild](https://arxiv.org/abs/2604.27202), CISPA and others | 29 Apr 2026 | Scanned 1.2 billion URLs from a web crawl. Found 15,387 injected instructions on 11,722 pages and 2,042 hosts. About 70% sit in non-rendered channels. Ran 5,200 model tests: compliance up to 8% for small models and 0.6% for closed ones | No financial category. No filings, press releases or issuer pages. Looks for instructions, not for hidden facts | Read |
| [What Users See Is Not What Models Read](https://arxiv.org/abs/2606.15020), Tulane | 2026 | Catalogues 25 gaps between what a PDF shows and what extractors read. Every service tested exposed 12 to 21 of them | PDF only, no HTML or Inline XBRL. Nothing found in the wild. No financial documents | Read |
| [Adversarial News and Lost Profits](https://arxiv.org/abs/2601.13082), Liechtenstein and Reykjavik | 19 Jan 2026 | Simulated a clause hidden in a `display:none` span in news headlines: a finance sentiment model flipped on 65.6% of them. Reports that of four scraping libraries only one strips some hidden tags | Headlines, not filings. No census. Says it is "not aware of whether news vendors" sanitise. An older sentiment model, not an LLM pipeline | Read |
| [Fake News, Real Crashes](https://arxiv.org/abs/2610.26438), Texas A&M | 19 Oct 2026 | Planted posts move an LLM trading agent: 61.7% attack success for fabricated facts against 13.8% for prompt-style injection | Visible text on social and news channels. Filings aren't treated as a channel. No census | Read |
| [Who Is Prompt-Injecting Coding Agents?](https://arxiv.org/abs/2611.28763) | Nov 2026 | By its title: a census of hidden AI-directed text on GitHub | A different corpus | Title |
| [Measuring Real-World Prompt Injection Attacks in LLM-based Resume Screening](https://arxiv.org/abs/2605.28999) | May 2026 | By its title: a census in CVs | A different corpus | Title |
| [PhantomLint](https://arxiv.org/abs/2508.17884) | Aug 2025 | By its title: detection of hidden LLM prompts in structured documents | Read it for the detection method before building more of the instrument | Title |
| [Auditable LLM Extraction of Financial Data from SEC 10-K Filings with Inline XBRL Validation](https://neurips.cc/virtual/2026/166661) | NeurIPS 2026 | Uses the issuer's XBRL facts to check what a model extracted from eight annual reports | Uses the tags as ground truth. Doesn't look at hidden facts or at any difference between rendered and extracted text | Listing |
| [Lazy Prices](https://www.nber.org/digest/nov18/w25084.shtml), Cohen, Malloy and Nguyen | 2018 | Year-on-year changes in report wording predict returns: 34 to 58 basis points a month, 188 for risk-factor changes | Its sample starts in 1995. Whether hidden markup contaminates such measures in today's filings isn't its question | Read (digest) |

## The rules and the data

| Source | What it gives | Checked |
|---|---|---|
| [EDGAR Filer Manual, volume II, chapter 5](https://www.sec.gov/files/edgar/filermanual/edgarfilermmanual-vol2-c5.pdf) | Allowed HTML and Inline XBRL. Style attribute allowed. No CSS property prohibited in the part read. Header in a `display:none` block (5.2.5.13). Hidden facts "not intended for display", with "should" rules on what may be hidden (5.2.5.14). Comments allowed. Scripts and external references barred | Read twice, first 100,000 of 104,013 characters |
| [EDGAR Filer Manual, volume II, chapter 6](https://www.sec.gov/files/edgar/filermanual/edgarfilermmanual-vol2-c6.pdf) | Validation errors in XBRL are treated as warnings and the attachments are usually removed. Nothing on hidden facts | Read |
| [Vendor help page on the hidden-fact warning](https://docs.certentcdm.insightsoftware.com/hc/en-us/articles/30599584951949-Hidden-Fact-Eligible-for-Transform-EDGAR-Warning) | EDGAR reports facts hidden against rule 5.2.5.14 as a warning | Read |
| [Accessing EDGAR Data](https://www.sec.gov/os/accessing-edgar-data), SEC | At most 10 requests a second. Declare a user agent with a contact. Index files and daily archives are published. "The SEC does not allow botnets or automated tools to crawl the site" | Read |
| [EDGAR Next notice](https://www.sec.gov/newsroom/whats-new/compliance-edgar-next-now-required-file-edgar), SEC | From 15 Sep 2025, filing needs individual Login.gov credentials and multifactor authentication | Read |
| SEC cases against [Murray](https://www.sec.gov/news/press-release/2017-107) and [Simmons](https://www.sec.gov/litigation/litreleases/lr-25478) | A fake tender offer for Fitbit filed on EDGAR in November 2016 through an account opened in someone else's name. False documents filed through EDGAR in 2020 to support a fake offer for BlueLinx | Read |

## Evidence about funds and issuers

| Source | What it says | Checked |
|---|---|---|
| [OpenAI case study on Balyasny](https://openai.com/index/balyasny-asset-management), 6 Mar 2026 | About 95% of roughly 180 investment teams use an in-house AI research system that synthesises "filings, research, and earnings". Evaluation includes "robustness to noisy inputs" | Read |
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

## Searches

**First pass, 30 Nov 2026.** Forty-six searches across about twenty fund ideas. The ones aimed at this topic:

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

**Second pass, 30 Nov 2026.** Fourteen searches and thirteen pages opened:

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

None returned a count of hidden or machine-only text in filings, and none returned a test of filing-specific
extractors against hidden text. The search for accounting research on hidden markup in filings returned
nothing on the subject.

**Not run.** One query against the SEC's own full-text search, for AI-directed phrases in filings. The
session blocked the request. A starting list of phrases is in [plan.md](plan.md).

## Before starting, search again for

- "EDGAR" or "SEC filings" with "hidden text", "prompt injection", "split view" or "machine-readable only" on
  arXiv and SSRN from December 2026 onward.
- Follow-ups to the web census and the PDF study that add new corpora.
- Finance and accounting working papers on firms writing for AI readers.
- Vendor posts on how they parse filings: Bloomberg, FactSet, AlphaSense, Hebbia, Daloopa.
- Issues and changelogs in edgartools and unstructured that mention hidden text.

## Read in full before the detailed run

1. The web census, for its taxonomy of hiding techniques and its validation method.
2. The PDF split-view study, for the dual-view idea and its scanner.
3. PhantomLint, for a detector that may replace the pilot's classifier.
4. EDGAR Filer Manual chapter 5 and the EDGAR XBRL Guide, as documents, not through a summary.
5. Lazy Prices, for its four similarity measures.
