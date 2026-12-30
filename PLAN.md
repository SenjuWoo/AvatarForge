# Plan (open work only)

| Id | Task | Waits for |
|---|---|---|
| A1 | Prepare a Unity project from a conversion with SDK 3.10.7 (preserve and balanced preset): VPM resolve, compile, import verdict, SDK validation and a local build. Record it in `VALIDATION.md` | Unity 2022.3.22f1 |
| A2 | In the same session raise NDMF and Modular Avatar together, then Avatar Optimizer, d4rk Avatar Optimizer and unity-mcp, and lift their holds in `upstreams.json` | A1 |
| A3 | Run `INSTALL-TOOLS.bat` from a downloaded release ZIP on a clean Windows account, Unity tools included | the 0.2.10 release |
| A4 | Convert a real `.mdl` with materials and a Source 2 `.vmdl_c` with SourceIO 6.1.0 | a model that may be used for tests |
| A5 | Add a generated PMX model to `tests/blender_formats.py`; no suite converts one | - |
| A6 | Raise Python to the current 3.14 embeddable and test mcp-for-blender 2.7 in a live session | - |
| A7 | Move to Unity 6: SDK 3.11, `unity_version`, and the package ranges that end below 3.11 | stable SDK 3.11 and VRChat naming Unity 6 as required |
| A8 | Drop .NET 8 | a stable VPM CLI for a newer .NET |
