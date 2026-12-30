"""Check that every pinned download in dependencies.json still serves the pinned bytes.

Each address must answer with the recorded size. GitHub's generated commit ZIPs send
no size and change when their repository is renamed, so those are downloaded and hashed;
--all does that for every pin (about 750 MB). Nothing is extracted or installed.
Exit code: 0 when every pin holds, 1 when one does not, 2 for wrong arguments.
"""
import argparse
import http.client
import hashlib
import json
from pathlib import Path
import sys
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
ATTEMPTS = 3


def request(url, method):
    """One response; only faults that can pass on their own are retried."""
    for attempt in range(1, ATTEMPTS + 1):
        try:
            return urlopen(Request(url, method=method, headers={"User-Agent": "AvatarForge-check-pins"}), timeout=60)
        except HTTPError as error:
            error.close()
            if attempt == ATTEMPTS or error.code < 500 and error.code != 429:
                raise
        except (URLError, TimeoutError, ConnectionError):
            if attempt == ATTEMPTS:
                raise
        time.sleep(2 * attempt)


def download(entry):
    """Digest and size of the served bytes; the content is never kept."""
    algorithm = "sha256" if entry.get("sha256") else "sha512"
    for attempt in range(1, ATTEMPTS + 1):
        digest, size = hashlib.new(algorithm), 0
        try:
            with request(entry["download_url"], "GET") as response:
                for block in iter(lambda: response.read(1024 * 1024), b""):
                    digest.update(block)
                    size += len(block)
            return algorithm, digest.hexdigest(), size
        except (http.client.IncompleteRead, ConnectionError, TimeoutError):
            if attempt == ATTEMPTS:
                raise
            time.sleep(2 * attempt)


def check(name, entry, everything=False):
    result = {"id": name, "version": entry.get("version"), "url": entry["download_url"], "ok": False, "checked": "size"}
    expected = entry.get("size_bytes")
    try:
        generated = urlsplit(entry["download_url"]).hostname == "codeload.github.com"
        size = None
        if not (everything or generated):
            with request(entry["download_url"], "HEAD") as response:
                size = response.headers.get("Content-Length")
        if size is None:
            result["checked"] = "hash"
            algorithm, digest, size = download(entry)
            if digest != entry[algorithm]:
                result["problem"] = f"{algorithm} differs from the pin"
                result["served"] = {algorithm: digest, "size_bytes": size}
                return result
        if expected is None:
            result["problem"] = "the pin records no size_bytes"
        elif int(size) != expected:
            result["problem"] = "size differs from the pin"
            result["served"] = {"size_bytes": int(size)}
        else:
            result["ok"] = True
    except HTTPError as error:
        result["problem"] = f"HTTP {error.code}"
    except (OSError, ValueError, http.client.HTTPException) as error:
        result["problem"] = "not reachable: " + type(error).__name__
    return result


def main():
    parser = argparse.ArgumentParser(description="Check every pinned download address, size and generated ZIP hash.")
    parser.add_argument("--json", action="store_true", help="One JSON object on stdout")
    parser.add_argument("--all", action="store_true", help="Download and hash every pin")
    parser.add_argument("--catalog", default=ROOT / "avatarforge" / "dependencies.json", type=Path)
    args = parser.parse_args()
    entries = json.loads(args.catalog.read_text(encoding="utf-8"))["dependencies"]
    pins = [check(name, entry, args.all) for name, entry in entries.items() if entry.get("download_url")]
    broken = [pin for pin in pins if not pin["ok"]]
    if args.json:
        print(json.dumps({"ok": bool(pins) and not broken, "checked": len(pins), "broken": len(broken), "pins": pins}, indent=2))
    else:
        for pin in pins:
            print(("ok     " if pin["ok"] else "BROKEN ") + f"{pin['id']} {pin['version']} ({pin['checked']})" + ("" if pin["ok"] else f": {pin['problem']}"))
        print(f"{len(pins) - len(broken)} of {len(pins)} pins hold.")
    sys.exit(0 if pins and not broken else 1)


if __name__ == "__main__":
    main()
