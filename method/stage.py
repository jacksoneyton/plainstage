#!/usr/bin/env python3
"""Helper for staged work. Optional: everything here can be done by hand.

    python method/stage.py new <workflow> <short-name>   start a run
    python method/stage.py status                        show every run
    python method/stage.py mark <run> <stage> <status>   set draft, review or done
    python method/stage.py pack <run>                    print one prompt for the current stage
    python method/stage.py check                         check contracts, runs and placeholders

Needs Python 3.8 or later and nothing else.
"""
import argparse
import datetime
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATUSES = ("draft", "review", "done")
SECTIONS = ("Inputs", "Process", "Audit", "Output", "Gate")
MAX_CONTRACT_LINES = 80
MAX_ENTRY_LINES = 100
PLACEHOLDER = re.compile(r"\{\{[A-Z0-9_]+\}\}")
STAGE_NAME = re.compile(r"\d\d-[a-z0-9-]+")


def fail(message):
    sys.exit("error: " + message)


def read(path):
    return path.read_text(encoding="utf-8")


def write(path, text):
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def tokens(text):
    """Rough size: about four characters per token for English and code."""
    return (len(text) + 3) // 4


def headings(text):
    """Yield (line index, level, title), ignoring fenced code."""
    fenced = False
    for index, line in enumerate(text.splitlines()):
        if line.lstrip().startswith("```"):
            fenced = not fenced
        elif not fenced:
            match = re.match(r"(#{1,6})\s+(.*?)\s*$", line)
            if match:
                yield index, len(match.group(1)), match.group(2)


def section(text, title):
    """Return a heading and everything under it, or None."""
    found = list(headings(text))
    lines = text.splitlines()
    for position, (start, level, name) in enumerate(found):
        if name.lower() == title.lower():
            end = next((i for i, lv, _ in found[position + 1:] if lv <= level), len(lines))
            return "\n".join(lines[start:end]).strip()
    return None


def body(text, title):
    found = section(text, title)
    return "" if found is None else "\n".join(found.splitlines()[1:]).strip()


def front_matter(text):
    match = re.match(r"---\r?\n(.*?)\r?\n---(\r?\n|$)", text, re.S)
    if not match:
        return {}
    pairs = (line.split(":", 1) for line in match.group(1).splitlines() if ":" in line)
    return {key.strip(): value.strip() for key, value in pairs}


def set_field(text, key, value):
    if not front_matter(text):
        return "---\n{}: {}\n---\n{}".format(key, value, text)
    head, rest = re.match(r"(---\r?\n.*?\r?\n)(---.*)", text, re.S).groups()
    line = "{}: {}".format(key, value)
    head, count = re.subn(r"(?m)^{}\s*:.*$".format(re.escape(key)), line, head, count=1)
    return (head if count else head + line + "\n") + rest


def inputs(contract):
    """Return [(file, [sections] or None, optional)] from the Inputs table."""
    rows = []
    for line in body(contract, "Inputs").splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) < 3 or not cells[0].startswith("`"):
            continue
        wanted = None if cells[1].lower() == "all" else [s.strip() for s in cells[1].split(";")]
        rows.append((cells[0].strip("`"), wanted, "if present" in cells[2].lower()))
    return rows


def workflows():
    base = ROOT / "workflows"
    return sorted(p.name for p in base.iterdir() if p.is_dir()) if base.is_dir() else []


def stages(workflow):
    base = ROOT / "workflows" / workflow
    if not base.is_dir():
        fail("no workflow called '{}'. Available: {}".format(workflow, ", ".join(workflows())))
    return sorted(p.name for p in base.iterdir() if (p / "CONTEXT.md").is_file())


def contract_of(workflow, stage):
    return read(ROOT / "workflows" / workflow / stage / "CONTEXT.md")


def runs():
    base = ROOT / "runs"
    return sorted(p for p in base.iterdir() if (p / "run.md").is_file()) if base.is_dir() else []


def find_run(name):
    matches = [r for r in runs() if r.name == name] or [r for r in runs() if name in r.name]
    if len(matches) != 1:
        problem = "several runs match" if matches else "no run matches"
        fail("{} '{}'".format(problem, name))
    return matches[0]


def workflow_of(run):
    name = front_matter(read(run / "run.md")).get("workflow", "")
    if not name:
        fail("{}/run.md does not name its workflow".format(run.name))
    return name


def status_of(run, stage):
    path = run / (stage + ".md")
    return front_matter(read(path)).get("status", "no status") if path.is_file() else "not started"


def current_stage(run):
    return next((s for s in stages(workflow_of(run)) if status_of(run, s) != "done"), None)


def cmd_new(args):
    stages(args.workflow)
    slug = re.sub(r"[^a-z0-9]+", "-", args.name.lower()).strip("-")
    if not slug:
        fail("the name needs at least one letter or digit")
    run = ROOT / "runs" / "{}-{}".format(datetime.date.today().isoformat(), slug)
    if run.exists():
        fail("runs/{} already exists".format(run.name))
    template = read(ROOT / "method" / "templates" / "run.md")
    run.mkdir(parents=True)
    write(run / "run.md", template.replace("WORKFLOW", args.workflow).replace("TITLE", args.name))
    print("Created runs/{}/run.md".format(run.name))
    print("Write the request into it, then open workflows/{}/{}/CONTEXT.md".format(
        args.workflow, stages(args.workflow)[0]))


def cmd_status(_args):
    if not runs():
        print("No runs yet. Start one with: python method/stage.py new <workflow> <short-name>")
    for run in runs():
        workflow = workflow_of(run)
        current = current_stage(run)
        print("{}  ({})".format(run.name, workflow))
        for stage in stages(workflow):
            arrow = "->" if stage == current else "  "
            print("  {} {:<16} {}".format(arrow, stage, status_of(run, stage)))
        print()


def cmd_mark(args):
    run = find_run(args.run)
    names = stages(workflow_of(run))
    matches = [s for s in names if s == args.stage or s.split("-", 1)[1] == args.stage]
    if not matches:
        fail("no stage '{}'. Stages: {}".format(args.stage, ", ".join(names)))
    stage = matches[0]
    path = run / (stage + ".md")
    if not path.is_file():
        fail("runs/{}/{}.md does not exist yet".format(run.name, stage))
    position = names.index(stage)
    if args.status == "done":
        waiting = [s for s in names[:position] if status_of(run, s) != "done"]
        if waiting:
            fail("finish the earlier stage first: " + waiting[0])
    # Work that has changed or is not finished cannot support a later stage.
    later = [] if args.status == "done" else [
        s for s in names[position + 1:] if (run / (s + ".md")).is_file()]
    write(path, set_field(read(path), "status", args.status))
    print("{}: {}".format(stage, args.status))
    for name in later:
        target = run / (name + ".md")
        write(target, set_field(read(target), "status", "draft"))
        print("{}: draft (comes after {})".format(name, stage))


def cmd_pack(args):
    run = find_run(args.run)
    workflow = workflow_of(run)
    stage = current_stage(run)
    if stage is None:
        fail("every stage of {} is done".format(run.name))
    contract = contract_of(workflow, stage)
    run_path = "runs/" + run.name
    parts = [
        ("instructions",
         "You are doing one stage of a larger piece of work. You cannot open files. Everything "
         "you need is below. If something is missing, ask for it by file name. Follow the "
         "contract and reply with the full text of the output file."),
        ("AGENTS.md, Rules", section(read(ROOT / "AGENTS.md"), "Rules") or ""),
        ("contract for " + stage, contract.replace("{run}", run_path).strip()),
    ]
    for name, wanted, optional in inputs(contract):
        name = name.replace("{run}", run_path)
        path = ROOT / name
        if not path.is_file():
            if optional:
                continue
            fail("missing input: " + name)
        text = read(path)
        if wanted is None:
            parts.append((name, text.strip()))
            continue
        for title in wanted:
            found = section(text, title)
            if found is None and not optional:
                fail("{} has no section '{}'".format(name, title))
            if found is not None:
                parts.append(("{}, {}".format(name, title), found))
    for name in args.add:
        path = Path(name) if Path(name).is_absolute() else ROOT / name
        if not path.is_file():
            fail("no such file: " + name)
        parts.append((name, read(path).rstrip()))

    prompt = "\n\n".join("=== {} ===\n\n{}".format(label, text) for label, text in parts) + "\n"
    for label, text in parts:
        print("{:>7}  {}".format(tokens(text), label), file=sys.stderr)
    total = tokens(prompt)
    print("{:>7}  total, estimated tokens".format(total), file=sys.stderr)
    if args.max_tokens and total > args.max_tokens:
        fail("over the limit of {} tokens. Shorten the largest part above, or split the "
             "stage.".format(args.max_tokens))
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.stdout.write(prompt)


def check_contract(workflow, stage, names):
    problems = []
    contract = contract_of(workflow, stage)
    titles = [title for _, _, title in headings(contract)]
    for wanted in SECTIONS:
        if wanted not in titles:
            problems.append("has no '{}' section".format(wanted))
    if len(contract.splitlines()) > MAX_CONTRACT_LINES:
        problems.append("is over {} lines".format(MAX_CONTRACT_LINES))
    if not STAGE_NAME.fullmatch(stage):
        problems.append("folder name should look like 01-name")
    if "`{{run}}/{}.md`".format(stage) not in body(contract, "Output"):
        problems.append("Output should name `{{run}}/{}.md`".format(stage))
    if not re.match(r"(Human|Auto)\b", body(contract, "Gate")):
        problems.append("Gate should start with Human or Auto")
    if not inputs(contract):
        problems.append("Inputs table is empty or cannot be read")
    for name, wanted, optional in inputs(contract):
        if name.startswith("{run}/"):
            source = name[len("{run}/"):-len(".md")]
            if source == "run":
                continue
            if source not in names:
                problems.append("reads {}, which no stage writes".format(name))
            elif source >= stage and not optional:
                problems.append("reads {} before it exists. Add 'if present'.".format(name))
            continue
        path = ROOT / name
        if not path.is_file():
            if not optional:
                problems.append("reads {}, which does not exist".format(name))
            continue
        for title in wanted or []:
            if section(read(path), title) is None:
                problems.append("reads section '{}', which {} does not have".format(title, name))
    return ["workflows/{}/{}: {}".format(workflow, stage, p) for p in problems]


def cmd_check(_args):
    errors, notes = [], []
    if len(read(ROOT / "AGENTS.md").splitlines()) > MAX_ENTRY_LINES:
        errors.append("AGENTS.md is over {} lines".format(MAX_ENTRY_LINES))
    routes = read(ROOT / "CONTEXT.md")
    for workflow in workflows():
        names = stages(workflow)
        if not names:
            errors.append("workflows/{} has no stages".format(workflow))
            continue
        if "workflows/{}/{}/CONTEXT.md".format(workflow, names[0]) not in routes:
            errors.append("CONTEXT.md does not route to workflows/{}".format(workflow))
        for stage in names:
            errors += check_contract(workflow, stage, names)
    for run in runs():
        workflow = front_matter(read(run / "run.md")).get("workflow", "")
        if workflow not in workflows():
            errors.append("runs/{}/run.md names an unknown workflow '{}'".format(run.name, workflow))
            continue
        for stage in stages(workflow):
            status = status_of(run, stage)
            if status not in STATUSES + ("not started",):
                errors.append("runs/{}/{}.md: status should be draft, review or done, not '{}'".format(
                    run.name, stage, status))
    left = sorted({"{} in {}".format(mark, path.relative_to(ROOT).as_posix())
                   for path in (ROOT / "project").glob("**/*.md")
                   for mark in PLACEHOLDER.findall(read(path))})
    if left:
        notes.append("Setup has not been finished. Still to fill in:\n  " + "\n  ".join(left))
    for note in notes:
        print(note)
    for error in errors:
        print("error: " + error)
    print("{} error(s)".format(len(errors)))
    sys.exit(1 if errors else 0)


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    new = commands.add_parser("new", help="start a run")
    new.add_argument("workflow")
    new.add_argument("name")
    new.set_defaults(run_command=cmd_new)
    commands.add_parser("status", help="show every run").set_defaults(run_command=cmd_status)
    mark = commands.add_parser("mark", help="set the status of a stage")
    mark.add_argument("run")
    mark.add_argument("stage")
    mark.add_argument("status", choices=STATUSES)
    mark.set_defaults(run_command=cmd_mark)
    pack = commands.add_parser("pack", help="print one prompt for the current stage")
    pack.add_argument("run")
    pack.add_argument("--add", action="append", default=[], metavar="FILE", help="include a file")
    pack.add_argument("--max-tokens", type=int, help="stop if the prompt is larger than this")
    pack.set_defaults(run_command=cmd_pack)
    commands.add_parser("check", help="check the setup").set_defaults(run_command=cmd_check)
    args = parser.parse_args()
    args.run_command(args)


if __name__ == "__main__":
    main()
