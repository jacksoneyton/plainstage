# Using this with different AI tools

`AGENTS.md` holds all the instructions. Everything else on this page only gets a tool to read it.

| Tool | How it finds the instructions |
|------|-------------------------------|
| Codex, Cursor, GitHub Copilot, OpenCode | They read `AGENTS.md` themselves |
| Claude Code | `CLAUDE.md` imports `AGENTS.md`. Recent versions can read `AGENTS.md` directly, but not in every session, so the import stays. |
| Gemini CLI | `.gemini/settings.json` names `AGENTS.md` |
| Aider | `.aider.conf.yml` loads the entry files. Add a stage's inputs with `/read`. |
| Anything else that can open files | Start with: "Read AGENTS.md and follow it." |
| Chat windows and models that cannot open files | Use `pack`, below |

Do not put rules in the tool files. A rule that lives in only one of them is invisible to every other tool.

## Local models

**Check the context window first.** Ollama picks a default from your GPU memory, and below 24 GiB that is 4k tokens. Its documentation recommends at least 64k for agents. Set it with `OLLAMA_CONTEXT_LENGTH=64000 ollama serve`, and check it with `ollama ps`. When the window is too small, the start of the prompt can be dropped without an error, and the model looks as if it is ignoring its instructions.

**When 64k does not fit on your hardware**, give the model one stage at a time instead of letting it explore:

    python method/stage.py pack <run> --max-tokens 6000 > prompt.txt

`pack` puts the rules, the current stage's contract and only the input sections it lists into one prompt, and reports the size of each. Add source files with `--add path/to/file`. Save the reply as the stage's output file, and check it before you mark the stage `done`.

**Smaller models** do better with one step per session, and with a stronger model or a person at Plan and Verify.
