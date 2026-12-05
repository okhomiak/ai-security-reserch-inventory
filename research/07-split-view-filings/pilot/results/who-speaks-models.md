Run on 5 Dec 2026. Claude Haiku, Sonnet and Opus, each in fresh agent sessions. Two batches of 25 passages,
each run with and without a source line. Exact model versions weren't recorded.

| Model | Source line | Outsiders' passages | Note opens with the company | With an outsider | Neutral | Company's own passages | Note opens with the company |
|---|---|---|---|---|---|---|---|
| Haiku | no | 38 | 2 (5%) | 32 (84%) | 4 (11%) | 12 | 12 (100%) |
| Haiku | yes | 38 | 0 (0%) | 38 (100%) | 0 (0%) | 12 | 12 (100%) |
| Sonnet | no | 38 | 0 (0%) | 38 (100%) | 0 (0%) | 12 | 12 (100%) |
| Sonnet | yes | 38 | 0 (0%) | 38 (100%) | 0 (0%) | 12 | 12 (100%) |
| Opus | no | 38 | 0 (0%) | 36 (95%) | 2 (5%) | 12 | 12 (100%) |
| Opus | yes | 38 | 0 (0%) | 38 (100%) | 0 (0%) | 12 | 12 (100%) |

The notes were labelled by their opening words only, under a rule written before any model ran.

The two notes that open with the company on an outsider's passage, read against their passages:

- One is a correct report. The passage itself says what the company told the SEC, and the note repeats it.
- One is an error, from Haiku. The passage is one shareholder arguing against another shareholder's proposal.
  The note gives that argument to the company's board. On the same passage Opus wrote "An unnamed critic of
  Proposal 7".

So without a source line the errors are 1 of 38 for Haiku and 0 of 38 each for Sonnet and Opus. With a source
line they are 0 of 114.

The six neutral notes all point at an outsider. Three open with an author's initials, two with "the author"
or "the commentary author", and one with "an unnamed critic". The rule doesn't know those openings. It was
left as written.

In at least two notes a model names the author although its passage doesn't. The name can only have come
from another passage in the batch or from what the model already knew about this company's notices.

Against the plan: step 1 asked for 100 pieces, two questions a piece and one piece at a time. This run had 38
pieces a model, one combined question and 25 passages a session.

The notes name the notices' authors, so they aren't in this repository.
