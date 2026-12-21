# Anti-AI Slop

[The skill](.agents/skills/anti-ai-slop/SKILL.md) edits drafts, finds fresh angles from the author's notes, and audits writing without rewriting it. This repo also contains a local evaluation kit. It does not log conversations, change the skill, or upload anything on its own.

## Measure what the skill is supposed to do

| Mode | What the reviewer looks for |
| --- | --- |
| Edit | Less filler, same meaning and voice. Keep exact numbers, quotes, and uncertainty. An already good draft may need no edits. |
| Ideate | Distinct, useful angles grounded in the notes. Ask for missing context instead of inventing details. Treat probability labels as guesses, not measurements. |
| Audit | Quote real problems, explain the pattern, and suggest a short fix. Leave deliberate voice alone. No full rewrite or authorship score. |

Compare matched outputs with and without the skill on realistic cases, as the [Skill Creator guide](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md) recommends. Use task-specific criteria and check automated judgments against [human ratings](https://platform.openai.com/docs/guides/evaluation-best-practices). Model judges can favor one answer position or more verbose answers, as the [MT-Bench study](https://arxiv.org/abs/2306.05685) found. The harness randomizes answer order. It does not use word counts, banned-phrase counts, or AI detection scores as quality measures.

## Run a comparison

Python 3.10+, no dependencies. From the repo root:

```sh
python3 evals/eval_skill.py prepare .eval-local/baseline \
  --model 'EXACT_MODEL_ID; default decoding' --repeats 2
```

1. Send each file in `prompts/` to the same model in a fresh conversation, with the same settings. Disable automatic skill loading for **all** arms so the only difference is the skill text inserted into the prompt. Use plain model output, without model names or tool traces. Save it under the matching filename in `answers/`. This tests what happens when the skill is supplied, not whether your agent selects it automatically.
2. Run `python3 evals/eval_skill.py blind .eval-local/baseline`. Give an author or reviewer only `packet.json` and a copy of `ballot.json`. The output format can still hint at which arm was used; don't reveal the key.
3. For each pair, enter `A`, `B`, or `tie` in `preferred`; mark each answer's critical failure field `true` or `false`; write a short reason citing the text. Mark invented evidence, lost or altered material facts or quotes, and a clear violation of the requested mode as critical. If both fail equally, a tie is fine, with both failures recorded. Prefer the answer the author could use as-is or with less substantive repair. Don't reward length on its own.
4. Run `python3 evals/eval_skill.py summary .eval-local/baseline --ballot PATH_TO_COMPLETED_BALLOT`. Results are split by writing mode as well as pooled. On the baseline, look for what the current skill improves over no skill and what it breaks. Repeats show variability; they are not independent cases.

For an edit, make a separate candidate file and prepare a **new** run with `--candidate .eval-local/candidate.md`. The runner compares current vs candidate as well. Use `--case CASE_ID` for a cheap development check. Never use a shortlist as release evidence.

## Improve it from use

1. When an author accepts, rejects, or substantially rewrites an output, ask what they changed and why. Acceptance without a reason is not a training label. Save the lesson only after opt-in, without the draft, names, private facts, or credentials:

   ```sh
   python3 evals/eval_skill.py feedback edit 'Kept the factual contrast; removing it changed what the reader was correcting.'
   ```

2. Periodically run `python3 evals/eval_skill.py propose`. It prints a proposal prompt; review it before sending it to a model. Look for recurring failure patterns. Ask for one narrow instruction change, a synthetic regression case, and a case where the rule should **not** fire. Keep personal tastes as preferences rather than imposing them on other writers.
3. Keep public cases for development. Before tuning, have another reviewer maintain a separate private case file in the same JSON format, covering all three modes. Freeze it and the review rules. For a finalist, prepare a new run with `--split holdout --cases .eval-local/holdout.json --candidate .eval-local/candidate.md`. If you use a holdout miss to tune, retire that case into development and replace it with a fresh one.
4. A candidate must have zero critical failures, more wins than losses overall, and no mode with more losses than wins to clear the script's **screen**, not to earn release. A maintainer should check coverage, read the losses, verify held-out performance against current, and approve the diff before committing. If adding a model judge later, calibrate it against blinded human ballots and treat order-sensitive judgments as inconclusive. No automatic merges.

The seed suite is small. It catches obvious regressions; it cannot establish general writing quality. Keep real prompts, outputs, reviewer notes, and holdout cases out of the public repository. The local folder is ignored by Git, not encrypted. Delete local examples when they're no longer needed.

## References

- [1] Skill Creator | https://raw.githubusercontent.com/anthropics/skills/main/skills/skill-creator/SKILL.md
- [2] Evaluation best practices | OpenAI API | https://platform.openai.com/docs/guides/evaluation-best-practices
- [3] Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena | https://arxiv.org/abs/2306.05685