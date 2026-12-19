---
name: test-mc-version
description: >-
  Validates one, multiple, or all Minecraft modpack versions, checks exported .mrpack archives, or runs a local packwiz dev server without loading the Modrinth App.
  Use when the user invokes '/test-mc-version', asks to validate/verify modpack versions or .mrpack archives, or wants to test locally in Prism Launcher or MultiMC.
---

# Test Minecraft Modpack Version (`/test-mc-version`)

Validates packwiz manifests, hashes, and `.mrpack` archives—or serves a version over HTTP for live client testing without the Modrinth App.

## Usage

### 1. Fast Integrity & `.mrpack` Validation (Default)
```bash
python3 scripts/test_mc_version.py <mc_version>           # single version
python3 scripts/test_mc_version.py <v1> <v2>              # multiple versions
python3 scripts/test_mc_version.py --all                  # all directories under versions/
```

Checks performed per version:
- TOML syntax across all `*.toml` manifests.
- `pack.toml` ↔ `index.toml` SHA-256 hash match.
- Existence and SHA-256 match for every file referenced in `index.toml`.
- Exported `.mrpack` archive (prefers `builds/Mac OS Optimized-<pack_ver>+mc<game_ver>.mrpack`; dry-run exports to `/tmp` via `packwiz` if absent):
  - `modrinth.index.json` schema (`game == "minecraft"`, `files` list, `downloads`, `sha1`/`sha512`).
  - `versionId`, `minecraft`, and `fabric-loader` match `pack.toml`.
  - No duplicate case-insensitive content paths or `overrides/` path collisions.

### 2. Full Repository Unit Tests (Offline)
Runs pack integrity, changelog alignment, script/skill, and hook tests:
```bash
python3 -m unittest discover tests -v
```

### 3. Live Client Dev Server (`--serve`)
Accepts exactly one version argument (default port `8080`):
```bash
python3 scripts/test_mc_version.py <mc_version> --serve
python3 scripts/test_mc_version.py <mc_version> --serve --port <port>
```
*(Or inside `versions/<mc_version>/`: `packwiz serve --port 8080`.)*

Connect from Prism Launcher or MultiMC:
1. Create an instance matching the target Minecraft version and Fabric Loader.
2. Add [packwiz-installer](https://packwiz.infra.link/tutorials/installing/packwiz-installer/) pointing to `http://localhost:8080/pack.toml`.
3. Launch the instance to pull directly from your local repo.
