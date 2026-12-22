# Spec

Turn the request into a statement of what must be true when the work is finished.

## Inputs

| File | Section | Why |
|------|---------|-----|
| `{run}/run.md` | All | The request |
| `project/brief.md` | All | Purpose and limits of the project |
| `decisions/README.md` | All | Choices to respect. Open only the ones that apply. |

## Process

1. Restate the problem in two or three sentences, and say who has it.
2. Look at the existing code or data the request touches, and note how it behaves today.
3. List the acceptance criteria, numbered AC1, AC2 and so on. Each one is something a person or a command can check as true or false.
4. List the constraints, the failure cases and what is out of scope.
5. List open questions. Give each a recommended answer, so the person can reply "yes to all".

## Audit

| Check | Passes when |
|-------|-------------|
| Checkable | Every criterion names an observable result, with no "fast", "clean" or "easy" left undefined |
| Failure covered | At least one criterion covers bad input or a failure |
| What, not how | No criterion prescribes an implementation the person did not ask for |

## Output

`{run}/01-spec.md` with: Problem, Today, Acceptance criteria, Constraints, Out of scope, Open questions.

## Gate

Human. The person agrees that these criteria describe what they want.
