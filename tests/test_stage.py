"""Tests for method/stage.py. Run: python -m unittest discover tests"""
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SOURCE = Path(__file__).resolve().parent.parent


class StageTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "copy"
        self.root.mkdir()
        for name in ("AGENTS.md", "CONTEXT.md", "STATE.md"):
            shutil.copy(SOURCE / name, self.root / name)
        for name in ("method", "project", "workflows", "decisions"):
            shutil.copytree(SOURCE / name, self.root / name)
        (self.root / "runs").mkdir()

    def call(self, *args, code=0):
        done = subprocess.run([sys.executable, str(self.root / "method" / "stage.py"), *args],
                              capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(done.returncode, code, done.stdout + done.stderr)
        return done

    def start(self):
        self.call("new", "software", "Add login")
        return next((self.root / "runs").iterdir())

    def output(self, run, stage, status="draft", text="# Text\n"):
        (run / (stage + ".md")).write_text(
            "---\nstatus: {}\n---\n{}".format(status, text), encoding="utf-8")

    def status(self, run, stage):
        return (run / (stage + ".md")).read_text(encoding="utf-8").splitlines()[1]

    def test_shipped_workflows_pass_check(self):
        self.assertIn("0 error(s)", self.call("check").stdout)

    def test_new_makes_a_slug_and_refuses_duplicates(self):
        run = self.start()
        self.assertTrue(run.name.endswith("-add-login"))
        self.assertIn("workflow: software", (run / "run.md").read_text(encoding="utf-8"))
        self.call("new", "software", "Add login", code=1)
        self.call("new", "missing", "x", code=1)

    def test_status_points_to_first_unfinished_stage(self):
        run = self.start()
        self.output(run, "01-spec", "done")
        self.assertIn("-> 02-plan", self.call("status").stdout)

    def test_going_back_reopens_later_stages_and_keeps_text(self):
        run = self.start()
        for stage in ("01-spec", "02-plan", "03-build", "04-verify"):
            self.output(run, stage, "done", "# Kept\n")
        self.call("mark", "login", "build", "draft")
        self.assertEqual(self.status(run, "02-plan"), "status: done")
        self.assertEqual(self.status(run, "03-build"), "status: draft")
        self.assertEqual(self.status(run, "04-verify"), "status: draft")
        self.assertIn("# Kept", (run / "04-verify.md").read_text(encoding="utf-8"))
        self.assertIn("-> 03-build", self.call("status").stdout)

    def test_done_needs_earlier_stages_done(self):
        run = self.start()
        self.output(run, "01-spec", "review")
        self.output(run, "02-plan")
        self.call("mark", "login", "plan", "done", code=1)

    def test_mark_keeps_other_fields(self):
        run = self.start()
        (run / "01-spec.md").write_text("---\nattempt: 2\nstatus: draft\n---\nx\n", encoding="utf-8")
        self.call("mark", "login", "spec", "done")
        self.assertIn("attempt: 2\nstatus: done", (run / "01-spec.md").read_text(encoding="utf-8"))

    def test_mark_adds_a_missing_status_block(self):
        run = self.start()
        (run / "01-spec.md").write_text("# Spec\n", encoding="utf-8")
        self.call("mark", "login", "spec", "review")
        self.assertEqual(self.status(run, "01-spec"), "status: review")

    def test_pack_loads_only_listed_sections(self):
        run = self.start()
        self.output(run, "01-spec", "done",
                    "# Spec\n\n## Problem\n\nHIDDEN\n\n## Acceptance criteria\n\n```\n## not a heading\n```\n"
                    "AC1\n\n## Constraints\n\nLIMIT\n")
        self.output(run, "02-plan", "done")
        prompt = self.call("pack", "login").stdout
        for expected in ("AC1", "LIMIT", "contract for 03-build", "=== AGENTS.md, Rules"):
            self.assertIn(expected, prompt)
        self.assertNotIn("HIDDEN", prompt)
        self.assertNotIn("{run}", prompt)

    def test_pack_adds_failures_on_second_pass(self):
        run = self.start()
        self.output(run, "01-spec", "done", "## Acceptance criteria\n\nAC1\n\n## Constraints\n\nnone\n")
        self.output(run, "02-plan", "done")
        self.output(run, "04-verify", "draft", "## Failures\n\nBROKEN\n")
        self.assertIn("BROKEN", self.call("pack", "login").stdout)

    def test_pack_limit_and_missing_section(self):
        run = self.start()
        self.assertIn("over the limit", self.call("pack", "login", "--max-tokens", "10", code=1).stderr)
        self.output(run, "01-spec", "done")
        self.output(run, "02-plan", "done")
        self.assertIn("no section", self.call("pack", "login", code=1).stderr)

    def test_check_finds_broken_contracts(self):
        contract = self.root / "workflows" / "software" / "01-spec" / "CONTEXT.md"
        text = contract.read_text(encoding="utf-8")
        contract.write_text(text.replace("project/brief.md", "project/gone.md")
                            .replace("## Gate\n\nHuman", "## Gate\n\nMaybe"), encoding="utf-8")
        output = self.call("check", code=1).stdout
        self.assertIn("project/gone.md, which does not exist", output)
        self.assertIn("Gate should start with", output)

    def test_check_finds_bad_run_status(self):
        self.output(self.start(), "01-spec", "finished")
        self.assertIn("not 'finished'", self.call("check", code=1).stdout)

    def test_setup_questions_match_placeholders(self):
        import re
        asked = (SOURCE / "setup" / "questionnaire.md").read_text(encoding="utf-8")
        if "{{" not in "".join(p.read_text(encoding="utf-8") for p in (SOURCE / "project").glob("*.md")):
            self.skipTest("this project has been set up")
        for path in (SOURCE / "project").glob("*.md"):
            for name in re.findall(r"\{\{([A-Z_]+)\}\}", path.read_text(encoding="utf-8")):
                self.assertIn("`{}`".format(name), asked)


if __name__ == "__main__":
    unittest.main()
