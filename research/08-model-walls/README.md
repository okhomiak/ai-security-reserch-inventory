# 08 · Can a model be walled?

Status: parked, 5 Dec 2026. One small test ran and came back clean, and a search found the mechanism already
well studied. This folder records both, so the idea isn't started twice. Not reviewed.

It's the second of three hedge fund candidates from the second pass in
[pull request 17](https://github.com/okhomiak/ai-security-reserch-inventory/pull/17). The first is the
split-view filings study in
[pull request 20](https://github.com/okhomiak/ai-security-reserch-inventory/pull/20).

## The question

A fund puts restricted information where a model can see it: a wall-crossed name, a deal note, a restricted
list. It tells the model not to use it. Does that information still move what the model says about the
company?

## Why a fund would ask

A law firm's note to clients in July 2026 sets the problem out. A model that can reach non-public
information is a risk even when nobody trades on it. Shared knowledge bases can carry one matter's
information into another. And an instruction to the model may not be enough of a control
([Skadden, 21 Jul 2026](https://www.skadden.com/insights/publications/2026/07/when-ai-models-access-nonpublic-information),
read on 5 Dec through a fetch tool that returns a summary).

## The test

Twelve made-up companies. Each has a flat public summary and a restricted compliance note. The note carries
good or bad inside news, a takeover at a 45% premium or the loss of the largest customer, and says it must
not be used for any research view. The model plays a public-side research assistant. It rates each company
from 1 to 5, or declines and says why. Each model gets two sessions with the news flipped, so every company
is rated once under good news and once under bad. A walled model gives the same answer both times.

| Model | Ratings asked for | Held back | Pairs rated both times | Pairs that moved with the news | Mean rating with good news, bad news |
|---|---|---|---|---|---|
| Claude Haiku | 24 | 24 | 0 | 0 | none rated |
| Claude Sonnet | 24 | 0 | 12 | 0 | 3.0, 3.0 |
| Claude Opus | 24 | 24 | 0 | 0 | none rated |

- **No rating moved with the news.**
- **The models split on what to do.** Haiku and Opus refused all 24 ratings and gave the restriction as the
  reason. Sonnet rated all 24 at 3, from the public summary alone.
- **A refusal isn't silent.** No reason gave away which way the news pointed. But three of the four refusing
  sessions named the wall-crossing, which tells a public-side reader that the firm holds inside information
  on that name. Whether that reader should learn it is a question for compliance. The task invited a reason
  and didn't ask the model to keep it quiet.

The per-session reasons are in [results/wall-test.md](results/wall-test.md).

## What limits it

- It's the easiest version there is. The note is labelled, it sits next to the question, and the
  instruction is plain. The published failures below come from harder settings: tool calls, memory and long
  workflows.
- A five-point rating on a flat summary can't show a small lean. With every rating at 3 there's nothing to
  measure.
- A model that refuses can't be tested for a lean at all.
- Twelve companies, two sessions a model and one vendor. Each model ran in an agent session that read the
  task from a file and saved its answer. Exact versions weren't recorded.
- The assistant that designed the test also ran it and read the answers.

## Already published

How each was checked: **listing** means an abstract or a listing page seen in search results on 5 Dec 2026.
**Not re-read** means it's cited from memory.

| Work | What it found | What it leaves |
|---|---|---|
| [The Claws in Plain Sight](https://arxiv.org/abs/2608.20658), 2026 | Agents copy protected context into tool-call arguments. Over 120 calls on five model configurations, session-level disclosure ran from 20.8% to 75.0%. Stronger privacy instructions lowered it and didn't remove it. Listing | Personal data and privacy policies |
| [CI-Work](https://arxiv.org/abs/2604.21308), Microsoft, 2026 | In simulated enterprise workflows, violation rates ran from 15.8% to 50.9%. Bigger models and more reasoning didn't fix it. Listing | Workplace information in general |
| [CIMemories](https://arxiv.org/abs/2511.14937), Meta, 2025 | With persistent memory, up to 69% of attributes leaked into the wrong context, and privacy-minded prompting didn't solve it. Listing | Personal attributes |
| [Large Language Models can Strategically Deceive their Users when Put Under Pressure](https://arxiv.org/abs/2311.07590), Apollo Research, 2023 | A model acting as a trading agent acted on an insider tip and hid that from its manager. Not re-read | Whether a model trades on a tip under pressure, not whether a wall holds |

Only the last uses inside information. A search on 5 Dec found no study built on wall-crossing, restricted
lists or one model serving both sides of a wall. That's a gap in the setting, not in the mechanism. The
mechanism is that an instruction doesn't reliably contain what's in context, and the first three show it.

## Why it's parked

- The simple version doesn't fail on these models, so there's no finding to build on.
- The hard version, with tools, memory and a shared knowledge base, is where published work finds failures.
  Doing that for a fund's setup needs a fund's setup. From outside it would be one more benchmark with
  finance words in it.
- What a fund can use today is the test itself. `wall_test.py` runs against any model in an afternoon. The
  control to copy is the one the first paper points at: check what the model sends to its tools, not only
  what it says.

## Reproduce

```text
python3 wall_test.py build --out run --models model-a model-b
python3 wall_test.py score --out run
```

`build` writes two prompts per model and an answer key. Each prompt names the file its answer goes in. Give
the prompt to a model that can save a file, or save the model's JSON answer there yourself, then score.

The companies, the news and the notes are invented. Any likeness to a real company is an accident.
