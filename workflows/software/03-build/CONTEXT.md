# Build

Carry out the plan, one step at a time.

## Inputs

| File | Section | Why |
|------|---------|-----|
| `{run}/02-plan.md` | All | The steps |
| `{run}/01-spec.md` | Acceptance criteria; Constraints | What the steps are for |
| `project/conventions.md` | All | How to write the code |
| `project/commands.md` | All | How to run the checks |
| `{run}/04-verify.md` | Failures | What to fix on a second pass, if present |

Also read the source files named in the step you are on.

## Process

1. If `{run}/04-verify.md` lists failures, fix those first. Otherwise take the first unfinished step.
2. Make the change for that step only.
3. Run the step's check. Fix the cause of any failure before moving on.
4. Add the step to the output file: what changed, the command you ran and its result.
5. Repeat until every step is finished, then run the full test and lint commands.
6. If a step cannot be done as planned, stop. Small differences: note them and go on. If the approach is wrong, send the run back to Plan.

## Parallel

Optional. Use it only for steps the plan marks independent, and follow `method/METHOD.md`, section "Parallel work". One part per step.

## Audit

| Check | Passes when |
|-------|-------------|
| Complete | Every step is listed with a check result |
| Honest | Every result comes from a command run in this stage |
| In scope | Every changed file is named in the plan or explained under Differences |

## Output

The changed source files, and `{run}/03-build.md` with: Steps done, Differences from the plan, Full check results.

## Gate

Auto. Mark it `done` when the audit passes.
