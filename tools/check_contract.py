"""Small distribution/version/privacy contract; no editor installation needed."""
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from avatarforge import __version__



def version(text):
    """Comparable (release, is-stable) key; a prerelease sorts below its release."""
    number, _, prerelease = text.partition("-")
    return tuple(int(part) for part in number.split(".")), not prerelease


def accepts(expression, pinned):
    """VPM ranges as the catalog uses them: exact, ^x.y.z and space-separated comparisons."""
    for part in expression.split():
        operator, wanted = re.fullmatch(r"(>=|<=|<|>|\^|)(.+)", part).groups()
        have, want = version(pinned), version(wanted)
        if not {">=": have >= want, "<=": have <= want, "<": have < want, ">": have > want, "": have == want,
                "^": have >= want and have[0][0] == want[0][0]}[operator]:
            return False
    return True


unity_package = json.loads((ROOT / "unity/Packages/dev.senjuwoo.avatarforge/package.json").read_text())
assert unity_package["version"] == __version__
assert f'version = "{__version__}"' in (ROOT / "pyproject.toml").read_text()
catalog = json.loads((ROOT / "avatarforge/dependencies.json").read_text())
for name, entry in catalog["dependencies"].items():
    if "download_url" in entry:
        assert entry["download_url"].startswith("https://"), name
        assert re.fullmatch(r"[0-9a-f]{64}", entry.get("sha256", "")) or re.fullmatch(r"[0-9a-f]{128}", entry.get("sha512", "")), name
assert catalog["dependencies"]["vrchat_base"]["version"] == catalog["dependencies"]["vrchat_sdk"]["version"]
assert catalog["dependencies"]["vrchat_sdk"]["unity_version"].startswith(unity_package["unity"] + "."), "The importer package names another Unity"
packages = {entry["unity_package"]: entry for entry in catalog["dependencies"].values() if "unity_package" in entry}
for name, entry in packages.items():
    for needed, expression in entry.get("vpm_dependencies", {}).items():
        assert accepts(expression, packages[needed]["version"]), f"{name} {entry['version']} needs {needed} {expression}, pinned {packages[needed]['version']}"
upstreams = json.loads((ROOT / "upstreams.json").read_text(encoding="utf-8")) if (ROOT / "upstreams.json").exists() else {"upstreams": []}
for row in upstreams["upstreams"]:
    pin = catalog["dependencies"].get(row["id"])
    if pin and "tested" in row:
        known = {pin.get(key) for key in ("version", "ref", "commit")}
        assert row["tested"] in known, f"upstreams.json names {row['id']} {row['tested']}, the catalog pins {pin.get('version')}"
for required in ("START-HERE.bat", "INSTALL-TOOLS.bat", "CONNECT-AI.bat", "skills/avatarforge/SKILL.md", "run.py", "web/index.html", "web/app.js", "web/style.css", "tools/Install.ps1", "LICENSE", "README.md"):
    assert (ROOT / required).is_file(), required
assert (ROOT / "unity/Packages/dev.senjuwoo.avatarforge/LICENSE.md").read_bytes() == (ROOT / "LICENSE").read_bytes(), "Standalone Unity package must retain the same MIT notice"
if (ROOT / ".git").exists():
    tracked = subprocess.check_output(["git", "ls-files"], cwd=ROOT, text=True).splitlines()
    for name in tracked:
        assert not name.startswith((".runtime/", ".local/", "outputs/", "validation/", ".validation/", ".codex/", ".agents/", "dist/")), name
        assert Path(name).suffix.lower() not in {".blend", ".fbx", ".glb", ".gltf", ".obj", ".dae", ".vrm", ".pmx", ".pmd", ".xps", ".mesh", ".ascii", ".smd", ".vta", ".dmx", ".vtf", ".vmt", ".mdl", ".vmdl_c", ".vvd", ".vtx", ".unitypackage"}, name
print("AVATARFORGE_CONTRACT_PASS", __version__)
