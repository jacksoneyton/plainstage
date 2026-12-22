# Plan

Decide how to meet the spec, in steps that can each be checked.

## Inputs

| File | Section | Why |
|------|---------|-----|
| `{run}/01-spec.md` | All | What must be true at the end |
| `project/conventions.md` | All | Rules the design must follow |
| `project/commands.md` | All | How each step will be checked |
| `decisions/README.md` | All | Choices to respect |
| `{run}/04-verify.md` | Failures | What went wrong last time, if present |

## Process

1. Describe the approach in a short paragraph. If there was a real alternative, name it and say why it lost.
2. Break the work into steps. For each: the files it touches, the criteria it serves, and the command or action that proves it works.
3. Order the steps so the project still works after each one.
4. Mark which steps are independent. Two steps are independent only if they share no files and neither needs the other's result.
5. List the assumptions that would change the plan if they are wrong, and test the cheapest ones now.
6. Record a decision, using `method/templates/decision.md`, for any choice that would be costly to undo.

## Audit

| Check | Passes when |
|-------|-------------|
| Covered | Every criterion in the spec is served by at least one step |
| Provable | Every step names a check that can fail |
| Smallest | No step exists that serves no criterion |

## Output

`{run}/02-plan.md` with: Approach, Steps (table: number, change, files, criteria, check, independent), Assumptions, Decisions.

## Gate

Human. The person agrees with the approach and with any new decision.
