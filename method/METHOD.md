# Method

How this template works, for people and agents who maintain it. Agents doing ordinary work do not need this file.

## Layers

An agent reads down until it knows enough.

| Layer | File | Answers |
|-------|------|---------|
| 0 | `AGENTS.md`, `STATE.md` | Where am I, and what was going on? |
| 1 | `CONTEXT.md` | Which workflow does this work need? |
| 2 | `workflows/<name>/<stage>/CONTEXT.md` | What do I do in this stage? |
| 3 | `project/`, `decisions/`, a stage's `references/` | Which rules apply? |
| 4 | `runs/<run>/` | What am I working on? |

Layers 0 to 3 stay the same from run to run. Layer 4 is new every time.

## Principles

1. **One stage, one job.** Each stage has one output that a person can judge.
2. **Files are the only shared state.** Nothing that matters lives only in a chat, a vendor's memory feature or a database. Any model can pick up where another stopped.
3. **Every output can be edited.** The next stage uses the file as the person left it.
4. **Load less.** A stage lists its inputs. An agent that wants more should say why.
5. **One home per fact.** Other files point to it.
6. **Contracts route, they do not teach.** Keep them under 80 lines. Put knowledge in `project/` or `references/`.
7. **Learn from the rules, not from old runs.** Past outputs are records, not examples to copy.
8. **Evidence before claims.** A result counts when the command and its output are written down.

## Loops

Stages run forward, and Verify or Review can send work back. The status lines carry the loop: the current stage is always the first one not marked `done`, so setting a stage and everything after it to `draft` is enough. The failures stay in the Verify file, where Build reads them. After three failed attempts a person decides, because a model that has failed three times is usually missing information.

## Parallel work

Parallel work is optional. Any stage must also work with one agent doing the parts in order.

- Split only work whose parts need nothing from each other.
- Give each worker its part, the inputs that part needs, and one place to write: `{run}/parts/NN-<part>.md`, plus the source files the plan assigned to it.
- No two workers write to the same file. Workers that change source files at the same time each need their own git worktree or copy.
- Workers get no more permissions than the agent that started them, and they do not start workers of their own.
- One agent merges the parts into the stage's output, runs the full checks, and does the audit.
- Start with two to four workers. Every worker costs tokens, and merging costs more as they grow.

Workers can be subagents, separate terminals, different models, or new sessions run one after another.

## Which model for which stage

The contracts are the same for every model. A reasonable split when you have several: a stronger model for Plan and Verify, a smaller or local one for Build steps that the plan describes well. Verify gains most from a model that did not do the building.

## Where the ideas come from

The layers, stage contracts, gates, audits and file handoffs come from ICM. This template departs from ICM in four ways: the rules are in `AGENTS.md` so any tool can use them, stages can be reopened when a later one fails, outputs sit together under `runs/<run>/` so overlapping work does not mix, and `STATE.md` and `decisions/` carry information between sessions.

From Ruflo it takes:

| Idea in Ruflo | Form here |
|---------------|-----------|
| Quality gates and acceptance criteria traced to tests | Audit tables, the spec's numbered criteria and the Verify table |
| Check-in and check-out for work that spans sessions | `STATE.md` |
| Numbered architecture decisions | `decisions/` |
| Pick the smallest setup that can do the job | The size table in `AGENTS.md` |
| One owner per file, and worktrees for parallel writers | Parallel work, above |
| Replan when an assumption fails | Going back a stage |

It leaves out the server, daemon, hooks, vector memory, consensus protocols, learning features and automatic swarms. They tie a project to one runtime, or keep state where a person cannot read it.
