# Synthesize

Turn the evidence into the final piece.

## Inputs

| File | Section | Why |
|------|---------|-----|
| `{run}/01-question.md` | All | The question and the shape of the final piece |
| `{run}/02-gather.md` | All | The evidence |
| `project/conventions.md` | Working with the person | Tone and level of detail |
| `{run}/04-review.md` | Problems | What to fix on a second pass, if present |

## Process

1. Open with the answer to the main question, and how sure you are of it.
2. Support it with the findings that matter most. Cite each one.
3. Keep what sources say apart from what you infer.
4. Where sources conflict, say which you believe and why.
5. End with what would change the answer.

## Audit

| Check | Passes when |
|-------|-------------|
| Traceable | Every factual claim points to a finding in Gather |
| Answers first | The first paragraph answers the main question |
| Honest | Unsourced and uncertain claims are marked in the text |

## Output

`{run}/03-synthesize.md`, in the format that Question set.

## Gate

Auto. Mark it `done` when the audit passes.
