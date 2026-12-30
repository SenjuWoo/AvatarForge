# State

Version 0.2.10. Gate, pin and release steps: `AGENTS.md`. Open work: `PLAN.md`.
How good it is: `QUALITY.md`.

## Map
`run.py` -> `avatarforge/app.py` (CLI, browser UI, MCP) -> `core.py` (jobs, tool
discovery, Unity preparation) -> `blender_worker.py` (runs inside Blender) and
`unity/Packages/dev.senjuwoo.avatarforge` (runs inside Unity).
`avatarforge/dependencies.json` is the catalog and the installer's pin list;
`tools/Install.ps1` puts the pins into `.runtime`.

## Dead ends and traps
- A commit ZIP from codeload.github.com changes its bytes when the repository is
  renamed, because the root folder carries the name. That broke fresh 0.2.8
  installations. `tools/check_pins.py` hashes those ZIPs every week.
- GitHub stops scheduled workflows after 60 days without repository activity.
- The XPS add-on's release asset uses LZMA entries. Python reads them, Windows
  PowerShell 5.1 does not, so its pin is the commit ZIP. Test a new pin through
  `tools/Install.ps1`, not only by unpacking it.
- The add-on suite only registers SourceIO. That passed with 6.1.0 while its
  new defaults hid body group parts from the export; `mdl_route` in
  `tests/blender_formats.py` covers it now.
- `vpm --version` creates `VRChatCreatorCompanion/Logs` in the user's local
  application data.
- `packages.vrchat.com` refuses requests without an identifying user agent; the
  same listing is at `vrchat.github.io/packages/index.json`.
- Meshia's native jobs corrupted memory with complex skinned models; it stays a
  link and is never installed.

## Holds
The Unity-side pins wait for an import in a real Unity 2022.3.22f1 project; the
reason for each is in `upstreams.json`. SDK 3.10.7 was adopted without that
import: see `PLAN.md`, A1.

## Current task
None. Open work: `PLAN.md`.
