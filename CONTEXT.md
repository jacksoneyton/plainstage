# Routing for staged work

Pick one workflow, then open the contract for the stage you are on. Do not read the other stages.

| The work is | Workflow | First stage |
|-------------|----------|-------------|
| Building or changing software, data pipelines, infrastructure or scripts | `software` | `workflows/software/01-spec/CONTEXT.md` |
| Answering a question, comparing options, or writing a report | `research` | `workflows/research/01-question/CONTEXT.md` |
| Something else you will repeat | Create one | `method/new-workflow.md` |

## Start a run

Run `python method/stage.py new <workflow> <short-name>`. Without Python, create `runs/<yyyy-mm-dd>-<short-name>/` and copy `method/templates/run.md` into it as `run.md`. Then write the person's request into `run.md` in their own words.

In every contract, `{run}` means that folder.

## Work through a run

1. The current stage is the first one whose file is missing or not marked `done`.
2. Read that stage's contract and only the files in its Inputs table. A row marked "if present" can be skipped when the file does not exist.
3. Follow the Process, then check every row of the Audit. Fix what fails.
4. Write the output file, starting with the status block below.
5. Follow the Gate. `Human` means set `status: review`, stop, and ask the person. `Auto` means set `status: done` and carry on.

```
---
status: draft
---
```

| Status | Meaning |
|--------|---------|
| `draft` | In progress, or reopened and must be redone |
| `review` | Waiting for the person |
| `done` | Finished. Set this on a Human gate only after the person says yes. |

## Go back a stage

When a stage shows that an earlier one was wrong, set the earlier stage and every later one that exists back to `draft`, or run `python method/stage.py mark <run> <stage> draft`. Keep their text, and add what went wrong. Then work forward again.
