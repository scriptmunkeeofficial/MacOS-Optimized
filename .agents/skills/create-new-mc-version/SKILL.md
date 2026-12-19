---
name: create-new-mc-version
description: >-
  Automates creating, migrating, auditing, packaging, and verifying a new Minecraft modpack version using packwiz.
  Use when the user invokes '/create-new-mc-version <mc_version>' or asks to add support for a new Minecraft version.
---

# Create New Minecraft Modpack Version (`/create-new-mc-version`)

Adds support for a new Minecraft version `<mc_version>` on a dedicated feature branch.

## Recommended: Automation Script

Run the helper script first (pass `--no-pull` when working offline or without pulling `origin/main`):

```bash
python3 scripts/create_new_mc_version.py <mc_version>
```

The script handles Steps 1–6 below: verifying a clean up-to-date `main`, creating `feat/<mc_version>`, copying and committing the latest baseline version, bumping `pack.toml`, running `packwiz refresh` / `migrate` / `update --all -y` / `refresh`, committing migration changes, running `tests/test_packs.py`, exporting `builds/Mac OS Optimized-<pack_ver>+mc<game_ver>.mrpack`, and running `scripts/test_mc_version.py <mc_version>`.

Complete the **Post-Migration Audit** and **Step 7** manually after the script finishes.

## Manual Workflow (Exact Step Order)

### Step 1: Prepare `main` & Branch
Ensure the working tree is clean, update `main`, and branch off it:
```bash
git checkout main && git pull --ff-only origin main
git checkout -b feat/<mc_version>
```

### Step 2: Copy Latest Baseline Version
Copy the numerically highest directory in `versions/` (e.g., `versions/26.3`) to `versions/<mc_version>`:
```bash
cp -r versions/<prev_version> versions/<mc_version>
```

### Step 3: Commit Baseline Copy
```bash
git add versions/<mc_version>
git commit -m "Baseline copy from <prev_version> for Minecraft <mc_version>"
```

### Step 4: Packwiz Migration
Inside `versions/<mc_version>/`:
1. Bump `version` in `pack.toml` (e.g., `1.3.0` -> `1.3.1`).
2. Run `packwiz refresh` immediately after editing `pack.toml`.
3. Run `packwiz migrate minecraft <mc_version> -y`.
4. Run `packwiz update --all -y`.
5. Run `packwiz refresh` to regenerate `index.toml`.

### Post-Migration Audit (Mandatory Before Committing or Opening PR)
Inspect `git diff` (or `git diff HEAD~1` after running the helper script) and check:
- **Core mods retained:** Verify critical performance/macOS mods (e.g., Fabric API, Sodium, Iris, Lithium, retiNO, CMD + Delete) were not silently dropped or skipped by `packwiz migrate`.
- **Fabric loader format:** Ensure `versions.fabric` in `pack.toml` is plain SemVer (`^\d+\.\d+\.\d+$`).
- **Shaderpack config sync:** If any shaderpack `.pw.toml` `filename` changed, update `config/iris.properties` `shaderPack=` to match and re-run `packwiz refresh`.
- **Remapping compatibility:** For obfuscated `1.21.x` versions, verify jars are properly remapped (not Mojang-mapped unremapped builds).

If any core mod is missing or incompatible, stop and report the exact gap before proceeding.

Commit the migration changes:
```bash
git add versions/<mc_version>
git commit -m "Migrate to Minecraft <mc_version> and update dependencies"
```

### Step 5: Pack Integrity Tests
Run pack-only tests before `CHANGELOG.md` is updated:
```bash
python3 -m unittest tests/test_packs.py -v
```

### Step 6: Package & Validate `.mrpack`
Inside `versions/<mc_version>/`, export using the canonical naming format:
```bash
packwiz modrinth export -o "../../builds/Mac OS Optimized-<pack_ver>+mc<game_ver>.mrpack"
```
Then validate the exported archive from the repo root:
```bash
python3 scripts/test_mc_version.py <mc_version>
```

### Step 7: Changelog, Full Tests & PR
1. Add a dated Keep a Changelog release header (`## [<pack_ver>] - YYYY-MM-DD`) in `CHANGELOG.md` immediately below `## [Unreleased]`, listing updated mods, shaders, resource packs, and configs.
2. Run the full test suite (must pass with zero errors):
   ```bash
   python3 -m unittest discover tests -v
   ```
3. Commit `CHANGELOG.md` on `feat/<mc_version>`.
4. Push the branch (`git push -u origin feat/<mc_version>`) and open a Pull Request targeting `main` formatted per `.github/pull_request_template.md`.
5. Stop at the human merge gate (do not merge with `gh pr merge`).
