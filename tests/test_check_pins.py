"""tools/check_pins.py against a real local HTTP server; no outside network."""
import hashlib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import threading
import unittest

ROOT = Path(__file__).resolve().parents[1]
CONTENT = b"pinned archive"
SHA256 = hashlib.sha256(CONTENT).hexdigest()


class PinChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.requests = []

        class Handler(BaseHTTPRequestHandler):
            def log_message(self, *_):
                pass

            def answer(self):
                cls.requests.append((self.command, self.path))
                found = self.path != "/gone.zip"
                self.send_response(200 if found else 404)
                if self.path != "/generated.zip":  # Commit ZIPs come without a size.
                    self.send_header("Content-Length", str(len(CONTENT) if found else 0))
                self.end_headers()
                if found and self.command == "GET":
                    self.wfile.write(CONTENT)

            do_GET = do_HEAD = answer

        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def run_tool(self, *options, **pins):
        base = f"http://127.0.0.1:{self.server.server_port}/"
        entries = {name: {"version": "1.0", "sha256": SHA256, "size_bytes": len(CONTENT), **pin, "download_url": base + pin["download_url"]}
                   for name, pin in pins.items()}
        entries["link_only"] = {"install_mode": "manual-link-only"}
        self.requests.clear()
        with tempfile.TemporaryDirectory(prefix="AvatarForgePins-") as folder:
            catalog = Path(folder) / "catalog.json"
            catalog.write_text(json.dumps({"dependencies": entries}), encoding="utf-8")
            process = subprocess.run([sys.executable, str(ROOT / "tools" / "check_pins.py"), "--json", "--catalog", str(catalog), *options],
                                     capture_output=True, text=True, timeout=60)
        report = json.loads(process.stdout)
        self.assertEqual(report["ok"], process.returncode == 0)
        return process.returncode, report, {pin["id"]: pin for pin in report["pins"]}

    def test_size_is_enough_when_the_server_states_it(self):
        code, report, _ = self.run_tool(good={"download_url": "good.zip"})
        self.assertEqual((code, report["checked"]), (0, 1))
        self.assertEqual(self.requests, [("HEAD", "/good.zip")])

    def test_gone_resized_and_unsized_pins_fail(self):
        code, report, pins = self.run_tool(good={"download_url": "good.zip"}, gone={"download_url": "gone.zip"},
                                           resized={"download_url": "good.zip", "size_bytes": 5},
                                           unsized={"download_url": "good.zip", "size_bytes": None})
        self.assertEqual((code, report["broken"]), (1, 3))
        self.assertTrue(pins["good"]["ok"])
        self.assertEqual(pins["gone"]["problem"], "HTTP 404")
        self.assertEqual(pins["resized"]["served"], {"size_bytes": len(CONTENT)})
        self.assertIn("size_bytes", pins["unsized"]["problem"])

    def test_generated_archive_without_a_size_is_hashed(self):
        code, _, pins = self.run_tool(same={"download_url": "generated.zip"}, renamed={"download_url": "generated.zip", "sha256": "0" * 64})
        self.assertEqual(code, 1)
        self.assertEqual((pins["same"]["ok"], pins["same"]["checked"]), (True, "hash"))
        self.assertEqual(pins["renamed"]["problem"], "sha256 differs from the pin")
        self.assertEqual(pins["renamed"]["served"]["sha256"], SHA256)

    def test_all_hashes_what_the_size_check_would_accept(self):
        changed = {"download_url": "good.zip", "sha256": None, "sha512": "0" * 128}
        self.assertEqual(self.run_tool(changed=changed)[0], 0)
        code, _, pins = self.run_tool("--all", changed=changed)
        self.assertEqual(code, 1)
        self.assertEqual(pins["changed"]["problem"], "sha512 differs from the pin")


if __name__ == "__main__":
    unittest.main()
