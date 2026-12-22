# Verify

Test the result against the spec, as someone who did not build it.

Use a new session if you can, or a different model. The memory of building hides mistakes.

## Inputs

| File | Section | Why |
|------|---------|-----|
| `{run}/01-spec.md` | All | What must be true |
| `{run}/03-build.md` | All | What changed |
| `project/commands.md` | All | How to run the checks |
| `project/conventions.md` | Rules for the work | What the code must follow |

Also read the changed source files.

## Process

1. For each acceptance criterion, run something that would fail if it were not met. Record the command and the result.
2. Run the full test and lint commands.
3. Read the change for errors the tests miss: bad input, failures of outside services, leaked secrets, broken existing behaviour.
4. List each problem under Failures: what happens, how to reproduce it, and the criterion it breaks.
5. If there are failures, do not fix them here. Add one to `attempt:` in the status block. Then set the stage that caused them back to `draft`: Build for a mistake in the code, Plan for a wrong approach, Spec for a wrong requirement. Set every later stage to `draft` too, this one included.
6. If `attempt:` reaches 3, stop the loop. Set this file to `review` and tell the person what keeps failing.

## Audit

| Check | Passes when |
|-------|-------------|
| Covered | Every criterion has its own row, marked pass or fail, with evidence |
| Evidence | Each result comes from something run in this stage, or is marked "not run" with the reason |
| No false pass | A criterion marked "not run" counts as a failure unless the person accepts it |

## Output

`{run}/04-verify.md` with `attempt: 0` in the status block at first, then: Criteria (table: criterion, check, result, evidence), Failures, Notes.

## Gate

Auto. Mark it `done` when every criterion passes and Failures is empty.
