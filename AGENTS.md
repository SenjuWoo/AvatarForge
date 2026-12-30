# Working on AvatarForge

- Inspect status and the complete model/import/export flow before editing.
- Preserve source models, user Blender profiles and existing Unity projects.
- Keep normal conversions deterministic and local. AI and live-editor MCP are optional repair tools.
- Use argv arrays; never compose shell commands from model names or paths.
- Preserve shape keys, skin influences and secondary bones. New optimization must verify the actual output.
- `needs_review` is a useful verdict, not a failure to conceal. Do not call an export VRChat-ready without target-editor/SDK evidence.
- Downloads must be pinned, checksum-verified and installed into owned local folders. Preserve upstream licenses.
- Never commit `.runtime`, validation/output folders, character assets, user project files, credentials or personal paths.
- Run stdlib tests, the relevant real Blender regression, and Unity compile/import checks when those components change.
- Read `STATE.md` (traps, holds) and `PLAN.md` (open work) first. How good it is: `QUALITY.md`. Observed results: `VALIDATION.md`.

## Gate

```powershell
.\.runtime\python\python.exe -m unittest discover -s tests
.\.runtime\python\python.exe tools\check_contract.py
node --check web/app.js
powershell.exe -NoProfile -ExecutionPolicy Bypass -File tests\test_installer.ps1
blender.exe --background --factory-startup --disable-autoexec --python-exit-code 1 --python tests/blender_smoke.py -- validation/blender-smoke
blender.exe --background --factory-startup --disable-autoexec --python-exit-code 1 --python tests/blender_addons.py
blender.exe --background --factory-startup --disable-autoexec --python-exit-code 1 --python tests/blender_formats.py
```

`tools\Install.ps1 -Component launcher`, `core` and `extended` provide Python, Blender and the add-ons the suites read from `.runtime`.
Point `BLENDER_USER_CONFIG`, `BLENDER_USER_SCRIPTS` and `BLENDER_USER_EXTENSIONS` at an empty folder first, as `verify.yml` does.

## Moving a pin

1. Download the archive, take SHA256 and size from the bytes, and compare them with upstream's published digest.
2. Change `avatarforge/dependencies.json`, `tested` in `upstreams.json`, and `docs/dependencies.md`.
3. Install it with `tools\Install.ps1` over the old version (the installer extracts with Windows PowerShell 5.1), then run the gate.
4. A Blender add-on moves when the suites pass with it alone. A Unity package or SDK needs an import in a real project; when that cannot be run, say so in CHANGELOG, VALIDATION and QUALITY.
5. `python tools/check_pins.py --all`. A pin that stays back gets `hold` with the reason in `upstreams.json`.

## Release

1. Set the version in `avatarforge/__init__.py`, `pyproject.toml` and `unity/Packages/dev.senjuwoo.avatarforge/package.json`; add the CHANGELOG section.
2. Run the gate and `python tools/check_pins.py`. Commit. Update `QUALITY.md` from what ran, with that commit, and commit it.
3. Push and wait for the Verify and CodeQL runs of that commit to pass.
4. `python tools/package.py --output dist` on the clean commit. It writes the ZIP, `package-receipt.json` and `SHA256SUMS.txt`, and stops when a maintainer record is in the ZIP.
5. `git tag vX.Y.Z`, push the tag, then `gh release create vX.Y.Z dist/AvatarForge-X.Y.Z.zip dist/package-receipt.json dist/SHA256SUMS.txt --title "AvatarForge X.Y.Z" --notes-file <the CHANGELOG section>`.
6. Download the release into an empty folder with `gh release download`, compare it with `SHA256SUMS.txt`, and start `INSTALL-TOOLS.bat` from the extracted ZIP.
