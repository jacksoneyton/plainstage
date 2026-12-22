# Close

Hand the finished work to the person, and leave the project ready for the next session.

## Inputs

| File | Section | Why |
|------|---------|-----|
| `{run}/01-spec.md` | Problem; Acceptance criteria | What was wanted |
| `{run}/03-build.md` | All | What changed |
| `{run}/04-verify.md` | Criteria; Notes | What was proven |
| `STATE.md` | All | To update it |

## Process

1. Write a summary the person can use as a pull request description: what changed, why, how it was checked, and what to watch for.
2. Update documentation that the change made wrong.
3. Add anything learned that applies to later work to `project/conventions.md`, under Learned rules.
4. Update `STATE.md`: move this run to Done recently, and set Next.
5. Ask the person before you commit, push, merge or deploy, unless they already told you to.

## Audit

| Check | Passes when |
|-------|-------------|
| True | The summary claims nothing that Verify did not prove |
| Open items | Everything unfinished is listed |

## Output

`{run}/05-close.md` with: Summary, How it was checked, Open items.

## Gate

Human. The person accepts the work.
