# Setup

For the agent: ask every question in one message. Offer the default where there is one, and fill in what you can already tell from the repository. Then do the steps under "After the answers".

| # | Question | Fills | In file | Default |
|---|----------|-------|---------|---------|
| 1 | What is the project called? | `PROJECT_NAME` | `project/brief.md` | The folder name |
| 2 | In one or two sentences, what does it do? | `PROJECT_SUMMARY` | `project/brief.md` | None, required |
| 3 | Who will use it? | `USERS` | `project/brief.md` | Just the owner |
| 4 | How will you know it worked? | `SUCCESS` | `project/brief.md` | None, required |
| 5 | What should it not do? | `OUT_OF_SCOPE` | `project/brief.md` | Nothing listed yet |
| 6 | Which languages, frameworks, databases and platforms? | `STACK` | `project/conventions.md` | Undecided. Settle it in the first plan. |
| 7 | How should an AI work with you: tone, level of detail, when to ask first? | `WORKING_STYLE` | `project/conventions.md` | Be direct. Raise problems early. Ask before anything hard to undo. |
| 8 | Which commands install, run, test and lint it? | `INSTALL_COMMAND`, `RUN_COMMAND`, `TEST_COMMAND`, `LINT_COMMAND` | `project/commands.md` | none |

## After the answers

1. Replace each `{{NAME}}` in the file listed, braces included.
2. If `README.md` still describes the template, replace it with a short README for this project.
3. Leave `THIRD_PARTY_NOTICES.md` in place. Ask which license the project should have, because `LICENSE` came from the template.
4. In `STATE.md`, change Next to the first piece of work.
5. Run `python method/stage.py check`. It lists any placeholder that is left.
