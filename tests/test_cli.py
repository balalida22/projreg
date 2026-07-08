import json
import tempfile
import unittest
from pathlib import Path

from projreg.cli import main


class ProjRegCliTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.config = self.root / "config.json"
        self.home = self.root / "projects"

    def tearDown(self):
        self.tmp.cleanup()

    def run_cli(self, *args):
        return main(["--config", str(self.config), *args])

    def test_new_creates_git_repo_and_markdown(self):
        self.assertEqual(self.run_cli("init", "--project-home", str(self.home)), 0)
        self.assertEqual(
            self.run_cli(
                "new",
                "demo",
                "--what",
                "Demonstrates projreg.",
                "--how",
                "Uses the standard library.",
                "--build",
                "hand-written",
            ),
            0,
        )

        self.assertTrue((self.home / "demo" / ".git").exists())
        db = json.loads((self.home / ".projreg" / "projects.json").read_text())
        self.assertEqual(db["projects"][0]["name"], "demo")
        markdown = (self.home / "projects.md").read_text()
        self.assertIn("### Project-001: demo", markdown)
        self.assertIn("Demonstrates projreg.", markdown)

    def test_duplicate_name_is_rejected(self):
        self.assertEqual(self.run_cli("init", "--project-home", str(self.home)), 0)
        self.assertEqual(self.run_cli("new", "demo"), 0)
        self.assertEqual(self.run_cli("new", "demo"), 2)

    def test_ai_vibed_project_requires_prompt_in_doctor(self):
        self.assertEqual(self.run_cli("init", "--project-home", str(self.home)), 0)
        self.assertEqual(self.run_cli("new", "demo", "--build", "ai-vibed"), 0)
        self.assertEqual(self.run_cli("doctor"), 1)
        self.assertEqual(self.run_cli("prompt", "demo", "--text", "Build a CLI register."), 0)
        self.assertEqual(self.run_cli("doctor"), 0)

    def test_clone_rejects_duplicate_remote_under_different_name(self):
        source = self.root / "source.git"
        self.assertEqual(main(["--config", str(self.config), "init", "--project-home", str(self.home)]), 0)
        self.assertEqual(main(["--config", str(self.config), "new", "source"]), 0)
        self.assertEqual(main(["--config", str(self.config), "set", "source", "--remote", str(source)]), 0)
        self.assertEqual(main(["--config", str(self.config), "clone", str(source), "copy"]), 2)

    def test_add_registers_existing_direct_child(self):
        existing = self.home / "existing"
        self.assertEqual(self.run_cli("init", "--project-home", str(self.home)), 0)
        existing.mkdir()
        self.assertEqual(
            self.run_cli(
                "add",
                str(existing),
                "--what",
                "Already exists.",
                "--how",
                "Registered after creation.",
                "--build",
                "hand-written",
            ),
            0,
        )

        db = json.loads((self.home / ".projreg" / "projects.json").read_text())
        self.assertEqual(db["projects"][0]["name"], "existing")


if __name__ == "__main__":
    unittest.main()
