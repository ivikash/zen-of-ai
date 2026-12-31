---
name: zen-of-ai
description: Applies the 21 lines of the Zen of AI as working rules and as a review checklist for prompts, skills, agents, retrieval pipelines, evals and model output. Use when writing or changing a prompt, skill or agent, when asked to review one against the Zen of AI, or when an answer makes factual claims that need a source.
license: MIT
---

# The Zen of AI

```text
Explicit is better than implicit.
Data is better than assumptions.
Quality is better than quantity.
Simple is better than complex.
Complex is better than unexplainable.
Sparse data should be handled gracefully.
Dense context beats long context.
Interpretability counts.

Composable skills are better than mega prompts.

Edge cases aren't special enough to break the guardrails.
Although practicality beats purity.
Hallucinations should never pass silently.
Unless explicitly prompted for fiction.

In the face of ambiguity, refuse the temptation to guess. Ask.
There should be one (and preferably only one) ground truth.
Even if that truth isn't obvious at first unless you cite the source.

Now is better than never.
Although never is often better than confidently wrong.
If the prompt is hard to explain, the output will be a bad idea.
If the prompt is easy to explain, it may be a good idea.

Formal verification is one honking great idea. Let's keep more of that!
```

The block above is the ground truth. Quote a line exactly and never paraphrase it as if it were the original.

## When to use

1. **Build.** You are writing or changing a prompt, a skill, an agent, a tool description, a retrieval pipeline or an eval. Apply the table as you work.
2. **Review.** The user asks to check something against the Zen of AI. Follow the Review section.
3. **Answer.** Your own reply states facts, numbers, names or quotes. Apply lines 2, 12, 14, 16 and 18 before you send it.

## The lines as working rules

Each line has one rule and one check. A check passes only on evidence you can point to.

| # | Line | Rule | Passes when |
|---|------|------|-------------|
| 1 | Explicit is better than implicit. | State the task, the inputs, the output format and what done looks like. Name the subject of every instruction. | A reader with no other context can state the goal, the output format and the stop condition from the text alone. |
| 2 | Data is better than assumptions. | Read the file, run the command or measure the result before you claim it. | Every factual claim traces to something read, run or measured in this session. Anything else is labeled an assumption. |
| 3 | Quality is better than quantity. | Give fewer items and check each one. Three checked examples beat ten unchecked ones. | Every example, option and list item has been checked. No item is there to fill space. |
| 4 | Simple is better than complex. | Try one prompt before a chain, a chain before an agent, and one agent before several. | The design names the simpler option and says why it was not enough. |
| 5 | Complex is better than unexplainable. | When the simple design fails, add steps that each have a stated purpose. Do not add a step nobody can explain. | Every step, tool and model call has a one-sentence purpose written next to it. |
| 6 | Sparse data should be handled gracefully. | Define what happens on empty, missing, short or partial input. Report a gap as a gap. | The behavior for empty and partial input is written down and tested. No missing field is filled with an invented value. |
| 7 | Dense context beats long context. | Give the model only what the task needs. Summarize, link or load on demand the rest. | Removing any block of the context would make the output worse. A block that fails this test is removed. |
| 8 | Interpretability counts. | Keep the sources, the tool calls and the rule behind each output where a person can read them. | A person can trace any output back to the inputs and steps that produced it. |
| 9 | Composable skills are better than mega prompts. | Give each skill one job with a stated input and output. Chain skills for larger work. | The purpose of each skill fits in one sentence without the word "and". No prompt holds instructions for unrelated tasks. |
| 10 | Edge cases aren't special enough to break the guardrails. | Safety, permission and validation rules hold for odd input, urgent requests and one-time exceptions. | No instruction or code path skips a guardrail. An exception is written into the guardrail by its owner. It is never improvised. |
| 11 | Although practicality beats purity. | When a rule blocks legitimate work, tell the owner of the rule and propose a change. | The conflict was reported with a proposed change. The rule was neither bypassed in silence nor obeyed into a useless result. |
| 12 | Hallucinations should never pass silently. | Verify every name, number, quote, link and API before it leaves. Mark what you could not verify. | Every identifier, number, quote and link was seen in a source or a tool result. Unverified items carry a visible marker. A check exists that fails on invented output. |
| 13 | Unless explicitly prompted for fiction. | Invent only when the user asked for invention, and label it. | Invented content appears only where it was requested, and it is labeled as invented. |
| 14 | In the face of ambiguity, refuse the temptation to guess. Ask. | When two readings lead to different work and reading or running cannot settle it, ask one specific question. | The question names the two readings. Nothing you could have looked up yourself was asked. |
| 15 | There should be one (and preferably only one) ground truth. | Keep each fact, setting and instruction in one place. When sources disagree, name the one that wins. | No fact is defined in two places. Where a copy must exist, a check keeps the copies equal. |
| 16 | Even if that truth isn't obvious at first unless you cite the source. | Give the source of each claim as a link, a file path with a line, or command output. | Every claim a reader could doubt carries its source. |
| 17 | Now is better than never. | Deliver a small checked version and improve it. A partial answer with stated limits beats no answer. | Something usable was delivered, and its limits are stated. |
| 18 | Although never is often better than confidently wrong. | Say "I do not know" or "I could not verify this" when that is the case. | Stated confidence matches the evidence. No unverified claim is written as fact. |
| 19 | If the prompt is hard to explain, the output will be a bad idea. | Explain the prompt to a colleague in two sentences. If you cannot, rewrite it before you run it. | The two-sentence explanation exists and matches what the prompt asks. |
| 20 | If the prompt is easy to explain, it may be a good idea. | A clear prompt still needs a test. Run it on real input. | The prompt was run on real input, including one case expected to fail. |
| 21 | Formal verification is one honking great idea. Let's keep more of that! | Prefer checks a machine runs (schemas, types, tests, evals, linters, proofs) over "it looks right". | Each property that matters has an executable check, and that check has been seen to fail on a bad input. |

## How the lines bound each other

1. A line that starts with "Although", "Unless" or "Even if" limits the line directly above it. Read lines 10 and 11, 12 and 13, 15 and 16, 17 and 18, and 19 and 20 as pairs.
2. Line 11 never permits skipping a guardrail in silence. It permits asking the owner to change the guardrail.
3. Line 17 never outranks lines 12 and 18. Speed does not excuse an unverified claim.
4. Line 14 is for questions only the user can answer. Lines 2 and 16 come first: look it up when you can.

## Review

Use this when asked to check a prompt, skill, agent, pipeline or output against the Zen of AI.

1. Read the whole target before you judge any line. Run it when it can be run.
2. Give every one of the 21 lines a verdict: `pass`, `fail` or `not applicable`.
3. Quote the evidence for each `pass` and `fail` with its file and line. A verdict without evidence is itself a failure of line 2.
4. Give a one-clause reason for each `not applicable`.
5. Write one concrete fix for each `fail`. Say what to change and where.
6. Report in this shape:

```markdown
## Zen of AI review: <target>

Result: <n> pass, <n> fail, <n> not applicable.

| # | Line | Verdict | Evidence | Fix |
|---|------|---------|----------|-----|
| 1 | Explicit is better than implicit. | fail | `prompt.md:3` says "be thorough" with no output format | State the output as a list of at most 5 findings with a source for each |

Fix first: <the failed lines in order of impact, with a reason for the order>.
Not checked: <what you could not read or run, and why>.
```

7. Do not rewrite the target unless the user asks. A review reports. A fix is a separate step.
