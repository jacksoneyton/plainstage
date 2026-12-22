# Create a workflow

Create one when you expect to do the same kind of work at least three times.

1. Ask the person to walk through the last time they did it: what they started with, what they produced, and where they checked or changed course.
2. Split it into two to six stages. A stage boundary belongs where a person would want to look at the result, or where the next step needs different information.
3. Create `workflows/<name>/NN-<stage>/CONTEXT.md` for each stage from `method/templates/stage.md`.
4. In each Inputs table, list the least the stage needs. Name sections where a whole file is not needed.
5. Put stable knowledge that only one stage uses in `references/` inside that stage. Put knowledge that several stages use in `project/`.
6. Choose each Gate. Use Human where a wrong turn would be expensive later, and Auto where a check can decide.
7. Add a row to `CONTEXT.md`.
8. Run `python method/stage.py check`, then try the workflow on one real piece of work and adjust it.
