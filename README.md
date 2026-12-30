<div align="center">

![AvatarForge: a purple A mark beside the tagline 'Downloaded character in, reviewed VRChat Unity project out. Shape keys, weights and secondary bones survive.' with chips for XPS, MMD, VRM, Source/SFM, FBX round-trip and Unity prefab](docs/presentation/hero.png)

[![Verify](https://github.com/SenjuWoo/AvatarForge/actions/workflows/verify.yml/badge.svg)](https://github.com/SenjuWoo/AvatarForge/actions/workflows/verify.yml)
[![CodeQL](https://github.com/SenjuWoo/AvatarForge/actions/workflows/codeql.yml/badge.svg)](https://github.com/SenjuWoo/AvatarForge/actions/workflows/codeql.yml)
[![Release](https://img.shields.io/github/v/release/SenjuWoo/AvatarForge?color=91e8c2)](https://github.com/SenjuWoo/AvatarForge/releases/latest)
[![Python](https://img.shields.io/badge/python-3.10%2B-5B4BA8)](pyproject.toml)
[![Platform](https://img.shields.io/badge/platform-Windows%20x64-f0c887)](#install)
[![License: MIT](https://img.shields.io/badge/license-MIT-91e8c2)](LICENSE)

**[Install](#install)** · **[Workflow](#the-normal-workflow)** · **[Formats](#formats)** · **[CLI](#cli-and-checks)** · **[AI](#optional-ai-and-ultimate-ai-starter-bundle)** · **[How it works](#how-it-works)** · **[Changelog](CHANGELOG.md)**

</div>

AvatarForge is a local workbench that turns a downloaded character into a reviewed Unity project for VRChat. Give it a Blender file, an XNALara or XPS mesh, an MMD `.pmx` or `.pmd`, a VRM, a Source or Source Filmmaker export, or a ZIP from SmutBase, SFMLab, or a similar gallery. Conversion runs on your machine through Blender. Shape keys, skin weights, and secondary bones stay in the export, then AvatarForge prepares a prefab and preview scene for the VRChat SDK.

Normal conversions use **no AI, account, or API credits**. A mesh with no rig still needs an armature before it can become a Humanoid avatar. `needs_review` means the files exist and the report lists what to inspect. AvatarForge does not upload the avatar.

## What you get

- **Nothing silently dropped.** Weighted bones, secondary bones (hair, breasts, butt, tail, clothing) and shape keys are kept. The exported FBX is imported back into Blender and checked for every required bone, every expected weighted bone and every shape-key group.
- **One local interface.** Browse to a model, folder or ZIP, pick Preserve, PC balanced or Mobile candidate, review the preview and checks, then prepare Unity.
- **A Unity project, not just an FBX.** Humanoid import with a calibrated T-pose (or a Generic preview for rigs that are not human), reconstructed materials, restored shape-key values, selected PhysBones, a prefab and a `Preview.unity` scene, and a VRChat descriptor when the SDK is present.
- **Your source stays untouched.** Every conversion writes into a new `outputs/<job>/` folder, source file hashes are checked before and after, embedded Blender scripts are never enabled, and Blender runs with an isolated profile.
- **Honest verdicts.** `ready`, `needs_review` and `blocked` say what was checked. VRChat SDK build validation is recorded separately.
- **Pinned, checksummed tools.** The installer downloads official archives, verifies their checksums before extraction and keeps everything under `.runtime/`. No global PATH, model, trust or AI-provider settings change.

![Terminal: a generated test mannequin (2336 vertices, 24 bones, 3 shape keys) is converted with the balanced preset; the job completes with 4560 triangles, 2 materials, 24 of 24 bones weighted, 3 shape keys and 2 textures, hair and breast PhysBone candidates, no missing required Humanoid bones, an FBX reimport that retained every required bone and shape key, and the source file unchanged](docs/presentation/screenshot-convert.png)

The same conversion's `model.fbx`, imported back into Blender and rendered. The middle panel draws every exported bone, with the hair and breast chains in orange; the right column shows the exported Smile and Blink shape keys at full weight:

![Blender 5.3 render of the converted model.fbx: a textured mannequin in T-pose with 4560 triangles, 2 materials and 2 textures; the same model from a three-quarter view with all 24 exported bones drawn, 5 of them secondary hair and breast bones; and face close-ups, neutral and with the Smile and Blink shape keys at 1.0](docs/presentation/conversion-render.png)

The test mannequin is built by [`docs/presentation/demo_model.py`](docs/presentation/demo_model.py) and rendered by [`docs/presentation/render_fbx.py`](docs/presentation/render_fbx.py), so both images can be regenerated. Its verdict is `needs_review` only because that checkout had no importer add-ons installed (`addon_path_missing`).

![AvatarForge local interface with a generated test model](docs/ui-preview.jpg)

## Install

**[Download the current release](https://github.com/SenjuWoo/AvatarForge/releases/latest)** → extract the ZIP into its own folder → double-click **INSTALL-TOOLS.bat**. That installs the verified conversion tools and opens the local interface. After setup, use **START-HERE.bat**.

On Windows, use a short installation/output path. The bundled Blender cannot reliably save and reopen ordinary texture paths of 260 or more characters. AvatarForge blocks failed texture exports and explains how to shorten the path; it preserves the source and diagnostic output.

Keep the application in its own folder, outside AI skill directories. **Connect AI** in the interface, or **CONNECT-AI.bat**, registers the optional local tools. Skill folders receive only the small AvatarForge usage skill.

After updating AvatarForge, close its interface and start it again; reload or restart connected AI clients so their local server loads the updated engine.

This distribution is the complete checkout/ZIP, not a standalone Python wheel. Windows 10/11 x64 is the one-click target. Python 3.10+ can run the CLI on other platforms when compatible Blender/importers are already installed.

### Tools and installation

The Windows installer downloads pinned official archives and verifies their published/recorded checksums before extraction. Tools stay under `.runtime/`; no global PATH, model, trust or AI-provider settings are changed. Re-running installation verifies its local install receipts.

Blender, SourceIO, Source Tools, MMD Tools, VRM and XPS importer downloads can be installed locally. Unity and the VRChat SDK are obtained through their official channels. Unity project creation uses official VPM and the supported editor version, with a new short project path under `%USERPROFILE%\AvatarForgeProjects\`.

The maintained XPS extension is GPL and installs from its pinned official source. Legacy XPS addons with unverified redistribution terms are linked separately. VRCFury uses its own distribution terms and official installer. The full list, licenses and links are in [docs/dependencies.md](docs/dependencies.md). No supplied character model or user Unity project is included in this repository.

Existing Unity project: add `unity/Packages/dev.senjuwoo.avatarforge/package.json` using **Package Manager → Add package from disk**, then **AvatarForge → Import conversion folder**. The importer creates new assets and preserves existing scene work.

## The normal workflow

1. Browse to a model, its folder, or a ZIP. Choose the intended file when a pack contains several models.
2. Choose **Preserve**, **PC balanced** or **Mobile candidate**, then **Convert model**.
3. Review the preview, bone/shape-key checks, material issues and suggested secondary motion roots.
4. Select the roots you want simulated, then **Prepare Unity prefab & scene**. Wait for the Unity import verdict, then **Open Unity project**. Inspect the prepared avatar and run the official SDK checks.

**Do not import the whole output folder into Unity Assets.** Dragging in `model.fbx` alone skips AvatarForge's material reconstruction, rig calibration, authored shape values and selected PhysBones. `model.blend` belongs outside Assets; Unity may try to launch Blender to import it. For an existing project, add the included Unity package from disk and use **AvatarForge → Import conversion folder**. Open the generated `Preview.unity` scene or `Avatar.prefab`.

A converted FBX normally contains **no animation clips**. This avatar workflow exports bind/rest geometry; VRChat tracking and default playable layers drive a valid prepared Humanoid rig. Blender drivers, constraints and cloth are not Unity animation clips. A Generic creature retains every limb but needs its own animation/controller work.

Project creation and import completion are separate steps. A kept project after a timeout is diagnostic output, not a prepared avatar. Open it, let imports finish, then use the AvatarForge import menu; the app also offers a retry into a new project. The button reports completion only when a current Unity verdict references actual saved prefab and scene files. See [workflow and troubleshooting](docs/workflow.md).

Every conversion writes into a new `outputs/<job>/` folder. Source files are read without enabling embedded Blender scripts; their main file hashes are checked before/after conversion. Background Blender uses an isolated profile. Recent jobs survive an app restart.

If Unity shows overlapping avatars or extra limbs, open the generated `Preview.unity` scene by itself. **Open Unity** does this automatically when the project has no unsaved scene work; otherwise it preserves that work and reports the scene to open.

Supported Blender shaders bake automatically on the local CPU. A surface that is not a single Principled shader is baked from its visible color, and from its emission when the surface actually emits. Custom transparent or holdout graphs retain their source shader and receive a review item; they are not flattened into opaque materials. Proven constant channels become material scalars instead of redundant maps; varying color, alpha and surface detail remain at the chosen resolution. Advanced controls can force compatible materials to bake or choose texture extraction only. PC uses 2K bakes and mobile uses 1K. Preserve keeps source textures. A complex shader bakes at the largest source image edge, capped at 4096, and the report says when that cap applied. Importer paths, humanoid overrides, outfit selection and scale can also be specified there.

## What it does

- Imports supported native formats and pinned external importers; detects model candidates instead of executing downloaded SFM rig scripts.
- Resolves available textures, extracts PNGs, caps texture size by preset and flattens supported UDIM sets with UV metadata.
- Selects the mesh-linked character armature, exports bind/rest pose and reports nonportable controls, cloth and constraints.
- Preserves weighted bones, secondary bones and shape keys. Empty FBX skin binding records are removed without deleting bones or changing weighted matrices. It verifies the actual exported FBX by importing it back into Blender, including selected mesh vertex/triangle counts and a check that every expected weighted bone remains weighted.
- Captures authored shape-key values before removing source drivers and restores those values on the saved Unity prefab. Supported deletion masks retain every shape frame and an unmasked mesh backup in the saved Blender file.
- Exports `model.blend`, `model.fbx`, textures, a preview, a conversion manifest and diagnostic logs.
- Maps common Source/Valve, Blender, MMD and conventional humanoid names, with explicit overrides for ambiguity. When extra spine bones leave the neck or a shoulder off the mapped chest, those three bones are parented directly to UpperChest, or to Chest when UpperChest is absent, without moving their bind pose.
- Configures compatible Unity Humanoid import or retains a Generic preview for other rigs, reconstructs materials, creates a prefab/preview scene and adds a VRChat descriptor when the SDK is present.
- Calibrates Unity's Humanoid T-pose and independently checks the saved importer and prepared prefab pose. Missing or ambiguous mappings remain review items.
- Keeps Unity's bone/Transform optimizations disabled so secondary bones remain addressable. Verifies bones, named blendshapes and weighted-bone names again after Unity import.
- Imports Blender's authored blendshape normals with legacy recalculation disabled, and enables streaming mipmaps on referenced mipmapped textures for the SDK handoff.
- Creates selected PhysBone components on secondary roots; it does not infer source simulator tuning from a bone name.
- Bakes supported complex shaders from the source render UV map into export UV0, and offers shape-preserving Unity optimization using established tools. See the dependency and validation documents for the exact installed/tested combinations.

## Downloads it is meant to open

Gallery sites are sources, not file formats. SmutBase and SFMLab packs are usually Blender, FBX, Source, or a ZIP of those. XNALara galleries publish `.xps`, `.mesh`, and `.ascii`. MMD models use `.pmx` or `.pmd`. Store packs can include Blender/FBX sources or an existing Unity package; use an existing Unity package in its intended project rather than treating the store name as a model format. VRoid and similar tools publish `.vrm`. DAZ and game rips often arrive as a Blender file with a generated control rig. AvatarForge picks the importer from the file you select. A ZIP is extracted into a new folder so a pack with several models does not silently convert the wrong one.

Unrigged meshes import and export. They need an armature and skin weights before a Humanoid avatar can be validated. AvatarForge does not invent a humanoid rig for arbitrary geometry.

## Formats

| Input | Route |
|---|---|
| `.blend`, `.fbx`, `.glb`, `.gltf`, `.obj`, `.stl`, `.ply` | Blender native import |
| Source/SFM `.mdl`, Source 2 `.vmdl_c` | SourceIO; companion files/materials must be available |
| Source `.smd`, `.dmx` | Blender Source Tools; matching SMD `.vta` morph sidecars import automatically |
| MMD `.pmx`, `.pmd` | MMD Tools |
| `.vrm` | VRM Add-on for Blender |
| XNALara/XPS `.xps`, `.mesh`, `.ascii` | Pinned GPL XPS extension with Blender 5.0+; legacy addons can use Advanced controls |
| `.dae` | Blender 4.5 importer, or convert to FBX/glTF; Blender 5.0 and later ship no Collada importer |
| ZIP packs from model sites | Extracted into a new folder, then select the model |

For a differently named VTA, set `vta_filepath` in Advanced options; `vta_mesh` selects its reference mesh when several meshes exist. Morph names and nonzero deformation are checked, followed by actual FBX preservation.

## Presets and preservation

**Preserve** skips polygon reduction and texture downscaling. Source-authored visibility and supported deletion masks still determine the exported outfit. **PC balanced** targets 70,000 triangles and 2K textures. **Mobile candidate** targets 15,000 triangles and 1K textures. These are conversion targets, not guaranteed VRChat performance ranks.

Blender decimates only meshes that can be reduced without discarding their shape keys. Protected facial/body meshes use the managed Unity Mesh Simplifier. Meshes with more than four skin influences per vertex remain intact because that reducer cannot represent their weights. A failed preservation check keeps the original mesh and reports the reason. Bones are never deleted merely to meet a performance budget. Complex avatars may still exceed bone, material, texture or PhysBone limits.

Set `target_triangles` in Advanced options for a custom PC/mobile target; the same target carries into Unity. Preserve rejects reduction targets. The Unity verdict shows actual triangles and a distinct-texture storage estimate, which is not a running-client VRAM measurement.

`ready` means the stage's recorded checks passed. `needs_review` means an artifact exists with explicit open items. `blocked` means a required capability or integrity check failed. VRChat SDK build validation is recorded separately; no avatar is uploaded automatically.

## Optional AI and Ultimate AI Starter Bundle

AvatarForge works independently. It pairs with [Ultimate-AI-Starter-Bundle](https://github.com/SenjuWoo/Ultimate-AI-Starter-Bundle) when you want an AI to inspect a report, select meshes, supply a bone map or repair a difficult source in Blender/Unity. No bundle fork or extra always-on engine server is required.

![AvatarForge Connect AI panel with client selection and optional project scope](docs/ai-connect.jpg)

Click **Connect AI**, choose your installed clients and connect. Connect AI checks the local server, backs up configuration changes, merges only AvatarForge's server, and preserves other servers, model choices, tool filters and trust. Client activation is verified after its restart or reload. For project-only access, enter that project folder; unsupported project scopes are reported without changing global settings.

Reviewed Windows adapters cover Codex, Claude Code/Desktop, Cursor, Gemini CLI, GitHub Copilot, VS Code, Windsurf/Devin, OpenCode and Hermes. Hermes uses its installed configuration API and requires the app/gateway to be closed. Unknown clients can use the generated generic stdio entry. A web-only chat needs a compatible local bridge; changing the AI model does not require re-registering AvatarForge.

The small built-in MCP server exposes seven tools: doctor, scan, convert, job, cancel, prepare Unity and action status. Job/status replies are compact by default; request `details=true` only for a full manifest. The generic entry is:

```json
{
  "mcpServers": {
    "avatarforge": {
      "command": "<AvatarForge folder>/.runtime/python/python.exe",
      "args": ["<AvatarForge folder>/run.py", "mcp"]
    }
  }
}
```

Use the client's native configuration format for that entry. For live repair, enable only the bundle's `engine-blender` / `engine-unity` profiles for the relevant project. Their addons/editors must actually be running; installing a server alone is not an editor connection.

Provider format references and configuration/backup behavior: [AI integration](docs/ai-integration.md). Moving the app requires running **Connect AI** again; the owned server paths are updated. Converted blend files use relative texture paths, and new job and tool receipts survive moving the application.

## CLI and checks

| Need | Command (from the AvatarForge folder) |
|---|---|
| Open the local interface | `run.py ui [--port N] [--no-browser] [--output DIR]` |
| Tool paths, presets and formats; `--full` adds the dependency catalog | `run.py doctor [--full]` |
| List model candidates in a file, folder or ZIP | `run.py scan <path>` |
| Convert one model into a new job folder | `run.py convert <model> [--preset preserve\|balanced\|mobile] [--options options.json] [--output DIR] [--blender blender.exe]` |
| Prepare a fresh VRChat SDK Unity project from a completed conversion | `run.py unity <conversion folder>` |
| Register the MCP server with AI clients | `run.py connect [--providers auto\|codex claude-code ...] [--project DIR]` |
| Run the stdio MCP server | `run.py mcp [--output DIR]` |
| Every command with its arguments, as JSON | `run.py capabilities` |
| Version | `run.py --version` |
| Check that every pinned download is unchanged | `tools/check_pins.py [--json] [--all]` |

```powershell
.\.runtime\python\python.exe run.py doctor
.\.runtime\python\python.exe run.py scan "C:\Models\Character"
.\.runtime\python\python.exe run.py convert "C:\Models\Character\model.blend" --preset balanced
.\.runtime\python\python.exe -m unittest discover -s tests -v
```

`convert` prints the final job record on stdout as one JSON document, and the job id and folder on stderr as soon as it starts; it exits 1 when the job does not complete. With `--json`, errors are one JSON object on stdout as well (`error`, `fix`, `next`, `exit`); wrong arguments exit 2.

`run.py` without a command opens the interface only at a terminal. A shortcut, scheduled task or script must call `run.py ui`, as START-HERE.bat does; otherwise it gets the help text and exit code 2.

The real Blender regression generates its own humanoid/secondary-bone/shape-key/UDIM fixture:

```powershell
blender.exe --background --factory-startup --disable-autoexec --python-exit-code 1 --python tests/blender_smoke.py -- validation/blender-smoke
```

![Terminal: python -m unittest discover runs 56 tests with OK, tools/check_contract.py prints AVATARFORGE_CONTRACT_PASS 0.2.8, and node --check web/app.js passes](docs/presentation/screenshot-tests.png)

CI ([Verify](.github/workflows/verify.yml)) runs on a fresh Windows runner: the standard-library tests, the distribution contract, a PowerShell installer parse and receipt/recovery regression, then installs the pinned Blender and importers and runs the real Blender preservation, add-on and format suites. A [weekly run](.github/workflows/pins.yml) checks that every pinned download still serves the pinned file. [CodeQL](.github/workflows/codeql.yml) analyses the Python with every default query. See [VALIDATION.md](VALIDATION.md) for observed engine versions, tested paths and remaining runtime gaps.

## How it works

```mermaid
flowchart LR
  SRC["Model, folder or ZIP (read-only)"] -->|"scan: candidates, safe ZIP extraction"| PICK["chosen model"]
  PICK -->|"background Blender, isolated profile, no embedded scripts"| CONV["import · texture/UDIM · bake · rig selection · preset reduction"]
  CONV --> OUT[("outputs/job: model.blend, model.fbx, textures, preview, report.json")]
  OUT -->|"FBX reimport check: bones, weights, shape keys"| OUT
  OUT -->|"prepare Unity: VPM project + AvatarForge package"| UNITY["Humanoid or Generic import · materials · shape values · PhysBones"]
  UNITY --> PREFAB["Avatar.prefab + Preview.unity"]
  PREFAB -->|"you run the VRChat SDK checks and upload"| VRC["VRChat"]
```

- **Deterministic and local.** The UI binds only to `127.0.0.1`; commands need its random session token, a loopback Host header and a matching browser Origin when present. AI and live-editor MCP are optional repair tools.
- **Argv arrays only.** Model names and paths are never composed into shell commands.
- **Archives are untrusted.** Extraction checks canonical containment, rejects unsafe names and links, and streams each member.
- **Verdicts name their evidence.** A conversion verdict covers the Blender/FBX stage; a Unity verdict references the saved prefab and scene; SDK build validation and upload stay with you.

More detail: [workflow and troubleshooting](docs/workflow.md), [VRChat requirements](docs/vrchat-requirements.md), [dependencies and licenses](docs/dependencies.md), [AI integration](docs/ai-integration.md), [validation evidence](VALIDATION.md), [changelog](CHANGELOG.md).

Third-party dependency/source licenses remain with their authors; AvatarForge's own code is MIT.
