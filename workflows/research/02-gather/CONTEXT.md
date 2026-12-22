# Gather

Collect evidence for each smaller question, without drawing conclusions yet.

## Inputs

| File | Section | Why |
|------|---------|-----|
| `{run}/01-question.md` | All | What to look for, and what counts |
| `{run}/04-review.md` | Problems | Gaps to fill on a second pass, if present |

## Process

1. Take one question at a time.
2. For each finding, record the claim, the source with its link or file path, its date, and how far you trust it.
3. Look for evidence against the first answer you find.
4. If you cannot open sources, say so. Mark anything from memory as "unsourced".
5. Say what you could not find.

## Parallel

Optional. One part per question. Follow `method/METHOD.md`, section "Parallel work".

## Audit

| Check | Passes when |
|-------|-------------|
| Sourced | Every finding has a source you opened, or is marked "unsourced" |
| Covered | Every question has findings or an explicit "nothing found" |
| Conflicts kept | Sources that disagree are both listed |

## Output

`{run}/02-gather.md` with one section per question, then Not found.

## Gate

Auto. Mark it `done` when the audit passes.
