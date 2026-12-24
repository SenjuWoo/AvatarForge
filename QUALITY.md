# Quality assessment

How good the current version really is, scored from evidence. "Done" means the
tasks are finished; this file says whether the result is good. Re-assess after
every release or any change that touches what is scored here.

Version: 0.2.9
Commit: ca2cd2f4f8c2
Date: 2026-12-23
Assessor: owner session; scores from CI on the release commit, the published package and the results recorded in VALIDATION.md
Verdict: usable-with-gaps
Bar: a hand conversion by an experienced avatar author (Blender import, Cats-style cleanup, Unity and VRChat SDK setup); not compared side by side

| Dimension | Score | Evidence |
|---|---|---|
| Works as asked (every requested feature, end to end) | 4 | cmd: (0.2.9, CI on ca2cd2f) the native Blender suites convert generated PMX, XPS, SMD and VRM models to FBX and reimport them; run: (recorded for 0.2.8 and earlier) real character models through Blender and Unity. Gap: no avatar upload or in-game check |
| Output quality (look, feel, sound, craft against the bar) | 3 | seen: (recorded, not repeated for 0.2.9) prepared prefabs rendered from the front and the side. Gap: complex rigs and some materials come out as `needs_review`; one preserved model is rated VeryPoor by the SDK |
| Robustness (errors, edge cases, bad input, other mods/apps) | 4 | cmd: 56 standard-library tests and the installer recovery tests pass in CI: altered or missing files, occupied folders, archive paths, blocked exports. Gap: 0.2.8 could not be installed from scratch once an upstream repository was renamed, and nothing noticed it before the pin was checked by hand |
| Code and data health (structure, no dead or copied leftovers) | 3 | cmd: the contract check and CodeQL pass, 0 open alerts. The code itself was not reviewed for this version |
| Install, docs and packaging (a stranger can use it) | 4 | run: (0.2.9) a fresh Windows runner installs Blender and every importer from the pins; the published ZIP equals the local build and differs from 0.2.8 only in docs, version and the pin. Gap: `INSTALL-TOOLS.bat` from the downloaded ZIP was not run |
| Evidence (what was really run or seen, not assumed) | 3 | file: VALIDATION.md separates what ran for 0.2.9 (download check, CI) from older recorded results. The Unity part was last run for 0.2.8 |

Scores: 1 broken, 2 works in part, 3 works with clear gaps, 4 good with small
gaps, 5 matches the bar. A 4 or 5 needs evidence from running, seeing or
comparing the result, not from reading the code. The verdict can be no better
than the lowest score allows.

## Weakest points
- A pinned upstream archive can change under the same commit when its repository is renamed. Only a fresh install shows it, and CI runs one only when something is pushed.
- Complex rigs and custom materials need manual review after conversion.

## Not checked
- Unity preparation, the VRChat SDK build and any real character model on 0.2.9; the conversion code did not change.
- The full `INSTALL-TOOLS.bat` run from the 0.2.9 download, Unity tools included.

## Next to raise the score
- A scheduled CI run that downloads every pinned archive and checks its hash, so a moved upstream shows up before a user hits it.
