# The Zen of AI

Python gave developers the Zen of Python 27 years ago in 1999 to keep code clean and maintainable. As we build more AI systems, we need a similar set of first principles.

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

This repository packages those 21 lines as an [Agent Skill](https://agentskills.io). A coding agent that loads the skill uses the lines in two ways: as rules while it builds, and as a checklist when it reviews.

## What the skill does

The skill turns each line into one rule and one check. A check passes only on evidence the agent can point to.

| # | Use | When it applies | What the agent does |
|---|-----|-----------------|---------------------|
| 1 | Build | The agent writes or changes a prompt, a skill, an agent, a tool description, a retrieval pipeline or an eval | Applies the 21 rules as it works |
| 2 | Review | You ask the agent to check something against the Zen of AI | Gives each of the 21 lines a verdict of pass, fail or not applicable, with quoted evidence and one fix for each fail |
| 3 | Answer | The agent's own reply states facts, numbers, names or quotes | Verifies each claim, cites its source and marks what it could not verify |

Three examples of a line as a rule:

| # | Line | Rule | Passes when |
|---|------|------|-------------|
| 7 | Dense context beats long context. | Give the model only what the task needs. | Removing any block of the context would make the output worse. |
| 12 | Hallucinations should never pass silently. | Verify every name, number, quote, link and API before it leaves. | Every one of them was seen in a source or a tool result, and unverified items carry a visible marker. |
| 21 | Formal verification is one honking great idea. Let's keep more of that! | Prefer checks a machine runs over "it looks right". | Each property that matters has an executable check that has been seen to fail on a bad input. |

The full table is in [skills/zen-of-ai/SKILL.md](skills/zen-of-ai/SKILL.md).

## Install

With the [skills CLI](https://github.com/vercel-labs/skills), which installs into Claude Code, Codex, Cursor and other agents:

```bash
npx skills add ivikash/zen-of-ai
```

By hand, copy the one folder into your agent's skills directory. For Claude Code:

```bash
git clone https://github.com/ivikash/zen-of-ai.git
cp -r zen-of-ai/skills/zen-of-ai ~/.claude/skills/
```

The skill is one Markdown file with no scripts and no network calls.

## Use

Ask in plain words. The agent loads the skill when the request matches.

```text
Review prompts/triage.md against the Zen of AI.
```

```text
Write a skill that summarizes support tickets. Follow the Zen of AI.
```

A review comes back in this shape. The example is illustrative, the file in it is made up, and it shows 3 of the 21 rows.

```markdown
## Zen of AI review: prompts/triage.md

Result: 12 pass, 5 fail, 4 not applicable.

| # | Line | Verdict | Evidence | Fix |
|---|------|---------|----------|-----|
| 1 | Explicit is better than implicit. | fail | `prompts/triage.md:3` says "be thorough" with no output format | State the output as a list of at most 5 findings with a source for each |
| 6 | Sparse data should be handled gracefully. | fail | No instruction covers a ticket with an empty body | Add "If the body is empty, reply `no content` and stop" |
| 13 | Unless explicitly prompted for fiction. | not applicable | The prompt asks for no invented content | |

Fix first: line 6, because empty tickets reach this prompt every day.
Not checked: the eval suite, because it is not in this repository.
```

## How the lines bound each other

A line that starts with "Although", "Unless" or "Even if" limits the line directly above it. Two cases matter most:

1. "Practicality beats purity" never permits skipping a guardrail in silence. It permits asking the owner of the guardrail to change it.
2. "Now is better than never" never outranks "Hallucinations should never pass silently". Speed does not excuse an unverified claim.

## Repository layout

| # | Path | What it holds |
|---|------|---------------|
| 1 | [skills/zen-of-ai/SKILL.md](skills/zen-of-ai/SKILL.md) | The skill: the 21 lines, one rule and one check for each line, and the review format |
| 2 | [scripts/check.py](scripts/check.py) | A check that the repository keeps one ground truth |
| 3 | [LICENSE](LICENSE) | The MIT License |

## Check

The 21 lines live in `SKILL.md`. This README carries a copy for readers. One command proves that the copy is identical, that the rules table holds every line word for word, and that the skill header is valid:

```bash
python3 scripts/check.py
```

The check needs Python 3 and nothing else. It exits with code 1 and names each failure when a copy differs.

## Contributing

Open an issue or a pull request. A change to a line of the Zen goes into `SKILL.md` first. Run the check before you push.

## Credit

The form comes from [PEP 20, The Zen of Python](https://peps.python.org/pep-0020/) by Tim Peters. Four lines of the Zen of AI keep his wording. The other 17 are rewritten for AI systems.

## Author

Vikash Agrawal

- [LinkedIn](https://linkedin.com/in/ivikash)
- [Instagram](https://instagram.com/decodingwithvikash)
- [X](https://x.com/know_vikash)
- [YouTube](https://youtube.com/@VikashAgrawal)

## License

[MIT](LICENSE)
