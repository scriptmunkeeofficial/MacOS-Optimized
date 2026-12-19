---
name: update-all-versions
description: >-
  Coordinates adding, updating, or removing mods, shaderpacks, resource packs, or configs across multiple or all active Minecraft versions in a unified release.
  Use when rolling out a cross-version modpack update (e.g., adding a mod across all active versions or syncing configs/shaderpacks).
---

# Update All Active Minecraft Versions

Rolls out a unified release (e.g., `1.3.0` -> `1.3.1`) across active `versions/*` directories safely and consistently.

## Version Scope & Mapping

- **Active targets (10):** `1.21.1`, `1.21.4`, `1.21.5`, `1.21.7-8`, `1.21.9-10`, `1.21.11`, `26.1`, `26.2`, `26.3`, `26.4`
- **Frozen / legacy (skip unless asked):** `1.21.6`
- **Directory-to-MC mapping (check `pack.toml` `versions.minecraft`):**
  - `1.21.7-8` -> `1.21.8`
  - `1.21.9-10` -> `1.21.10`
  - `26.1` -> `26.1.2`
  - `26.4` -> `26.4.1`

Each directory is independent—never assume a jar, shaderpack, or config copied from one version works on another.

## Workflow

### 1. Branch From `main`
Create a dedicated feature branch off up-to-date `main`:
```bash
git checkout main && git pull --ff-only origin main
git checkout -b feat/v<pack_ver>-<short-slug>
```

### 2. Apply Changes Per Active Version
For each target `versions/<dir>/`:
1. Update `version` in `pack.toml` if releasing a unified pack version.
2. Add/update/remove requested mods, shaderpacks, resource packs, or configs using `packwiz` where possible.
3. Check compatibility:
   - Verify required Fabric Loader and Fabric API minimums; keep `versions.fabric` as plain SemVer (`^\d+\.\d+\.\d+$`).
   - On obfuscated `1.21.x` versions, verify the selected mod release is properly remapped (avoid unremapped Mojang-mapping builds).
   - Ensure no duplicate Modrinth `mod-id`s or target filenames (remove obsolete manifests when renaming).
   - If a shaderpack `.pw.toml` `filename` changes, update `config/iris.properties` `shaderPack=` to match.
4. Run `packwiz refresh` inside `versions/<dir>/`.

**Escalation rule:** If a requested mod/shaderpack has no compatible build, requires an incompatible loader/API bump, or exhibits a known macOS regression on a specific version, skip or pin that version and report the exact reason in the summary and `CHANGELOG.md` rather than forcing an unsafe build.

### 3. Export & Validate Archives
For each updated directory (reading `pack_ver` and `game_ver` from `pack.toml`):
```bash
cd versions/<dir> && packwiz modrinth export -o "../../builds/Mac OS Optimized-<pack_ver>+mc<game_ver>.mrpack"
```
Validate all version directories and archives from the repo root:
```bash
python3 scripts/test_mc_version.py --all
```

### 4. Update `CHANGELOG.md` & Run Full Tests
1. Add a dated unified release header (`## [<pack_ver>] - YYYY-MM-DD`) in `CHANGELOG.md` immediately below `## [Unreleased]`, noting Minecraft versions, Fabric Loader changes, package changes, skipped versions, and config updates.
2. Run:
   ```bash
   python3 -m unittest discover tests -v
   ```
3. Commit changes atomically, push the feature branch, and open a PR targeting `main` formatted per `.github/pull_request_template.md`. Stop at the human merge gate.
