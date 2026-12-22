# plainstage

A project template that gives any AI the same directions. It works with Claude, Codex, Gemini, Cursor, and local models, because the instructions, plans and results are all plain Markdown files.

It is built on the [Interpretable Context Methodology](https://github.com/RinDig/Interpretable-Context-Methodology), with a few working practices from [Ruflo](https://github.com/ruvnet/ruflo).

## Why it exists

Every AI tool starts a project knowing nothing about it. You explain the goal, the rules and the commands, and most of that stays in one chat or one vendor's memory feature. Change tools, move to a local model, or come back a week later, and you explain it again.

The usual fix is one long instruction file. It grows with every correction, each tool wants its own copy, and the model has to read all of it for every task. Agent frameworks go the other way: they add a runtime, a database and their own vocabulary, and tie the project to them.

plainstage sits between the two. Directions, decisions and progress live in the repository as short Markdown files, and an agent reads only the ones its current step needs. You can open, edit, diff and version all of it.

## The foundation: ICM

The [Interpretable Context Methodology](https://github.com/RinDig/Interpretable-Context-Methodology) (ICM), created by Jake Van Clief, uses folder structure in place of an agent framework. Numbered folders are the stages of a job. A Markdown file in each one tells the agent what to read, what to do and what to write. Each stage's output is a plain file that you can open and correct before the next stage reads it. The [ICM paper](https://arxiv.org/abs/2603.16021) covers the reasoning.

It is called interpretable because nothing is hidden. If a result is wrong, you can open the instructions and the inputs that produced it.

### How plainstage uses it

| ICM idea | Where it is here |
|----------|------------------|
| Context in layers, read only as deep as needed | `AGENTS.md` and `STATE.md`, then `CONTEXT.md`, then one stage's contract, then the project rules and run files it lists |
| Stage contracts: inputs, process, outputs | `workflows/<workflow>/<stage>/CONTEXT.md` |
| Load named sections, not whole files | The Inputs table in every contract |
| Outputs are files that you can edit between stages | `runs/<run>/`, one file per stage |
| Checkpoints and audits | The Gate and Audit sections in every contract |
| Configure once with a questionnaire | `setup`, which fills in `project/` |

### Where it departs from ICM

- **Any AI tool.** ICM starts from `CLAUDE.md`. Here the rules are in `AGENTS.md`, and `pack` serves models that cannot open files.
- **Loops.** ICM is meant for work that moves forward in order, and its author calls automated branching awkward. Software needs to go from a failed test back to the build, so stages here can be reopened, with a limit of three attempts.
- **One folder per piece of work.** ICM keeps outputs inside each stage's folder. Here they sit together under `runs/`, so several features can be in progress without mixing.
- **Memory between sessions.** `STATE.md` and `decisions/` carry over what the next session needs to know.

## What it adds from swarms

A swarm is several agents working on one job at the same time. ICM uses a single agent. plainstage keeps that as the default and allows parallel workers **inside** a stage, never across stages, so you still review one result at each step.

```
          +-> worker A -> parts/03-api.md ----+
build ----+-> worker B -> parts/03-import.md -+--> one agent merges and checks -> 03-build.md
          +-> worker C -> parts/03-docs.md ---+
```

The Build and Gather stages allow this. The rules are adapted from [Ruflo](https://github.com/ruvnet/ruflo), a swarm framework:

- Split only work whose parts do not depend on each other.
- Every file has one writer. Workers that change code at the same time each get their own git worktree or copy.
- Workers get no more permissions than the agent that started them.
- One agent merges the parts, runs the full checks and answers for the result.
- Start with two to four workers, because each one costs tokens and merging takes effort.

**There is no swarm engine in this repository.** plainstage says how to divide and merge the work. Your AI tool starts the workers, or you do, with subagents, several terminals or different models. With a single local model, the same parts can be done one after another. Ruflo's server, shared memory database and automatic swarms are left out, because they would tie your project to one runtime and keep state where you cannot read it.

## What it helps with

| Problem | What the template does about it |
|---------|---------------------------------|
| You repeat yourself in every session and tool | Setup records the project's purpose, rules and commands once. `AGENTS.md` is the only rule file, and the other tool files point to it. |
| A new session does not know where the last one stopped | `STATE.md` and the run folder say what is done, what is next and what is blocked. |
| The agent builds the wrong thing | You approve the spec and the plan before any code is written. |
| The agent says "done" when it is not | Verify checks each acceptance criterion separately and records the command and its result. |
| Long prompts bury the instructions that matter | Each stage lists the files and sections to read, and nothing else. |
| A local model has a small context window | `pack` prints one prompt holding only what the current stage needs, with its estimated size. |
| Nobody remembers why something was built that way | `decisions/` records the choice, the alternatives and the reasons. |

## What it will not do

- **Make a weak model strong.** Clear instructions and small steps give it a better chance. They do not add ability.
- **Enforce anything.** These are instructions, and a model can ignore them. Where a rule must hold, use permissions, branch protection and CI.
- **Speed up small jobs.** For a throwaway script or a one-line fix, the files are overhead. The template tells agents to skip the stages for small changes, but you may not need the template at all.
- **Run agents for you.** There is no scheduler or server. Your AI tool does the work, and parallel work is only as good as that tool's support for it.
- **Stay accurate by itself.** Out-of-date files in `project/` mislead every model that reads them.

**How proven is it?** The helper script has automated tests. The workflows are new and have not been measured, so read the table above as what the design is for, not as benchmark results.

## How work flows

- **Small requests stay small.** The agent makes the change and runs the checks.
- **Larger work goes through stages.** Each stage lists what to read, what to do and what to write. You approve the ones where a wrong turn is expensive.
- **Any model can take over.** The state is in the files, so you can plan with one model, build with another, and verify with a third.
- **Failed checks go back.** Verify returns the work to the stage that caused the problem. After three attempts it stops and asks you.

```
request -> spec -> plan -> build -> verify -> close
            you     you      ^         |       you
                             +- failed-+
```

## Start a new project

1. Choose **Use this template** on GitHub, or copy this folder.
2. Open it in your AI tool and say `setup`. Eight questions fill in `project/`.
3. Ask for something.

To add it to an existing project, copy everything except `README.md`, `LICENSE`, `tests/` and `.github/`. If the project already has an `AGENTS.md`, `CLAUDE.md` or `.gitignore`, merge them by hand.

Say `status` to see where work stands, and `next` to continue it.

## Tools and local models

Most tools need no configuration. [method/tools.md](method/tools.md) covers each one, and explains the context window setting that local models usually need changed.

For a model that cannot open files, or has a small context window, this prints one self-contained prompt for the current stage:

    python method/stage.py pack <run> --max-tokens 6000

The script needs Python 3.8 or later and no packages. It is a convenience. Every step can also be done by hand.

## Change it

- **Rules for your project:** `project/conventions.md`
- **Rules for every agent:** `AGENTS.md`
- **A new kind of work:** `method/new-workflow.md`
- **How and why it works:** `method/METHOD.md`

## License

MIT. See [LICENSE](LICENSE) and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
