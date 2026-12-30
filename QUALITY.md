# Quality assessment

How good the current version really is, scored from evidence. "Done" means the
tasks are finished; this file says whether the result is good. Re-assess after
every release or any change that touches what is scored here.

Version: 0.2.10
Commit: 72be88c4dc34
Date: 2026-12-30
Assessor: the agent that made the change; scores from what it ran on one Windows PC, no CI run on this commit yet
Verdict: usable-with-gaps
Bar: a hand conversion by an experienced avatar author (Blender import, Cats-style cleanup, Unity and VRChat SDK setup); not compared side by side

| Dimension | Score | Evidence |
|---|---|---|
| Works as asked (every requested feature, end to end) | 3 | cmd: the Blender suites convert generated blend, XPS, SMD/VTA, MDL and VRM models to FBX and reimport them, on 5.2.6 and 5.3.1; one CLI conversion completed. Gap: the Unity half was not run with the new SDK 3.10.7, and no avatar was uploaded |
| Output quality (look, feel, sound, craft against the bar) | 3 | cmd: bones, weights and morph distances of the generated models survive the FBX reimport. No model was looked at for this version; the renders in VALIDATION.md are older. Gap: complex rigs and some materials come out as `needs_review` |
| Robustness (errors, edge cases, bad input, other mods/apps) | 4 | cmd: 68 standard-library tests and the installer recovery tests (PowerShell 5.1 and 7) pass; upgrading 0.2.9 tools keeps the old folders; the pin check reports the renamed repository that broke 0.2.8. Gap: the weekly workflow has not run on GitHub |
| Code and data health (structure, no dead or copied leftovers) | 3 | cmd: the contract check passes and now compares package ranges and watched versions with the pins. The code was not reviewed as a whole, and CodeQL has not seen this commit |
| Install, docs and packaging (a stranger can use it) | 3 | cmd: `tools/Install.ps1` installed every pin it handles except the VPM tool itself; the ZIP builds without maintainer records. Gap: `INSTALL-TOOLS.bat` from a downloaded ZIP was not run, and nothing is published for this version |
| Evidence (what was really run or seen, not assumed) | 3 | file: VALIDATION.md names what ran and what did not for 0.2.10. SDK 3.10.7 was compared with 3.10.5 as files only |

Scores: 1 broken, 2 works in part, 3 works with clear gaps, 4 good with small
gaps, 5 matches the bar. A 4 or 5 needs evidence from running, seeing or
comparing the result, not from reading the code. The verdict can be no better
than the lowest score allows.

## Weakest points
- SDK 3.10.7 is adopted without a Unity import. A break there shows up only when a user prepares a project.
- Complex rigs and custom materials need manual review after conversion.
- SourceIO moved by a major version. The generated MDL has no textures, and Source 2 models were not tried.

## Not checked
- Unity preparation, the VRChat SDK build, and any real character model on 0.2.10.
- PMX conversion: no suite covers it, and the last manual check is older than Blender 5.2.6.
- The browser interface was started and its API tested, but not looked at.

## Next to raise the score
- `PLAN.md` A1: one full Unity preparation with SDK 3.10.7, recorded in VALIDATION.md.
