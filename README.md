# plainstage

A project template that gives any AI the same directions. It works with Claude, Codex, Gemini, Cursor, and local models, because the instructions, plans and results are all plain Markdown files.

It is built on the [Interpretable Context Methodology](https://github.com/RinDig/Interpretable-Context-Methodology), with a few working practices from [Ruflo](https://github.com/ruvnet/ruflo).

## What it does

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
