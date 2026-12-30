"""The command line as an agent, a script and the launchers use it."""
import contextlib
import io
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from avatarforge import __version__, app, core


def run(*args):
    return subprocess.run([sys.executable, str(ROOT / "run.py"), *args], stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding="utf-8", timeout=60)


class CommandLineChecks(unittest.TestCase):
    def test_bare_command_without_a_terminal_prints_help_and_ends(self):
        process = run()
        self.assertEqual(process.returncode, 2)
        self.assertIn("capabilities", process.stdout)
        self.assertNotIn("http://", process.stdout)

    def test_bare_command_at_a_terminal_still_opens_the_interface(self):
        with patch.object(app, "has_terminal", return_value=True), patch.object(app, "serve") as serve:
            app.main([])
            serve.assert_called_once_with(0, None, True)
        with patch.object(app, "has_terminal", return_value=True), patch.object(app, "serve") as serve:
            app.main(["--no-browser", "--port", "5"])
            serve.assert_called_once_with(5, None, False)

    def test_options_alone_without_a_terminal_do_not_start_the_interface(self):
        process = run("--no-browser")
        self.assertEqual(process.returncode, 2)
        self.assertNotIn("http://", process.stdout)

    def test_a_corrupt_zip_is_one_json_error(self):
        with tempfile.TemporaryDirectory() as folder:
            broken = Path(folder) / "corrupt.zip"
            broken.write_bytes(b"not a zip")
            process = run("scan", str(broken), "--json")
        self.assertEqual(process.returncode, 1, process.stderr)
        self.assertFalse(json.loads(process.stdout).get("ok", False))

    def test_every_launcher_names_its_command(self):
        names = app.build_parser().command_names
        used = {}
        for launcher in ROOT.glob("*.bat"):
            for command in re.findall(r'run\.py"?[ \t]*(\S*)', launcher.read_text(encoding="utf-8")):
                self.assertIn(command, names, launcher.name)
                used[launcher.name] = command
        self.assertEqual(used, {"START-HERE.bat": "ui", "CONNECT-AI.bat": "connect"})

    def test_version_and_capabilities_come_from_the_program(self):
        self.assertEqual(run("--version").stdout.strip(), "AvatarForge " + __version__)
        process = run("capabilities", "--json")
        self.assertEqual(process.returncode, 0, process.stderr)
        listed = {item["command"]: item for item in json.loads(process.stdout)["commands"]}
        self.assertEqual(set(listed), app.build_parser().command_names)
        self.assertIn("--preset {preserve,balanced,mobile}", listed["convert"]["usage"])
        self.assertLess(len(process.stdout), 4000)

    def test_doctor_leaves_the_catalog_out_unless_asked(self):
        for args, included in ((["doctor", "--json"], False), (["doctor", "--full"], True)):
            with patch.object(core, "discover_tool", return_value=None), contextlib.redirect_stdout(io.StringIO()) as output:
                app.main(args)
            report = json.loads(output.getvalue())
            self.assertEqual("dependencies" in report, included)
            self.assertEqual(report["unity_version"], core.UNITY_VERSION)
            if not included:
                self.assertTrue(Path(report["dependency_catalog"]).is_file())
                self.assertLess(len(output.getvalue()), 3000)

    def test_errors_are_one_envelope_under_json_and_text_otherwise(self):
        for args, code, following in ((["bogus", "--json"], 2, "run.py capabilities --json"), (["scan", "--json"], 2, "run.py scan --help"),
                                      (["scan", "no such model", "--json"], 1, "run.py doctor --json")):
            process = run(*args)
            envelope = json.loads(process.stdout)
            self.assertEqual((process.returncode, envelope["exit"], envelope["ok"], envelope["next"]), (code, code, False, following))
            self.assertTrue(envelope["error"] and envelope["fix"])
            self.assertEqual(process.stderr, "")
        process = run("scan")
        self.assertEqual((process.returncode, process.stdout), (2, ""))
        self.assertIn("usage: run.py scan", process.stderr)

    def test_options_before_the_command_still_work(self):
        with tempfile.TemporaryDirectory(prefix="AvatarForgeCli-") as folder:
            with patch.object(app, "Jobs") as jobs, contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                jobs.return_value.start.return_value = {"id": "1", "output": folder, "state": "complete"}
                app.main(["--output", folder, "--preset", "mobile", "convert", "model.fbx"])
                jobs.assert_called_once_with(folder)
                jobs.return_value.start.assert_called_once_with("model.fbx", "mobile", {}, None)

    def test_convert_stdout_is_one_json_document(self):
        states = [{"id": "1", "output": "folder", "state": state} for state in ("queued", "failed")]
        out, err = io.StringIO(), io.StringIO()
        with patch.object(app, "Jobs") as jobs, patch.object(app.time, "sleep"), contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            jobs.return_value.start.return_value, jobs.return_value.get.return_value = states
            with self.assertRaises(SystemExit) as stopped:
                app.main(["convert", "model.fbx"])
        self.assertEqual(stopped.exception.code, 1)
        self.assertEqual(json.loads(out.getvalue())["state"], "failed")
        self.assertEqual(json.loads(err.getvalue()), {"id": "1", "output": "folder"})


if __name__ == "__main__":
    unittest.main()
