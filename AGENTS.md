# MacOS Optimized Modpack

Fabric-based Minecraft modpack tuned for macOS and Apple Silicon, managed with [packwiz](https://packwiz.infra.link/) (`pack.toml`, `index.toml`, `.pw.toml`), exported as Modrinth `.mrpack` archives, and validated with Python 3 `unittest` (`tests/`).

## Version Directories

- **Active targets (10):** `1.21.1`, `1.21.4`, `1.21.5`, `1.21.7-8` (MC `1.21.8`), `1.21.9-10` (MC `1.21.10`), `1.21.11`, `26.1` (MC `26.1.2`), `26.2`, `26.3`, `26.4` (MC `26.4.1`).
- **Frozen / legacy:** `1.21.6` — leave unchanged unless explicitly requested.
- Each `versions/<ver>/` directory is independent; update and refresh each touched directory separately.

## Pack Invariants

- Run `packwiz refresh` inside `versions/<ver>/` after **any** file change in that directory so `index.toml` and `pack.toml` hashes stay in sync.
- `config/iris.properties` `shaderPack=` must match an installed `.pw.toml` `filename` in `shaderpacks/` (or `(off)` / `(internal)`).
- No duplicate Modrinth `mod-id`s or target filenames within a single version directory.
- `versions.fabric` in `pack.toml` must be plain SemVer (`^\d+\.\d+\.\d+$`).
- Exported `.mrpack` archives go in `builds/` as `Mac OS Optimized-<pack_ver>+mc<game_ver>.mrpack`.

## Commands

- **Offline test suite (required before commit/PR):**
  ```bash
  python3 -m unittest discover tests -v
  ```
- **Validate version & `.mrpack` (offline if `.mrpack` exists in `builds/`; network if dry-run exporting):**
  ```bash
  python3 scripts/test_mc_version.py <ver>     # single version
  python3 scripts/test_mc_version.py --all     # all version dirs
  python3 scripts/test_mc_version.py <ver> --serve
  ```
- **Packwiz (run inside `versions/<ver>/`; `migrate`, `update`, and `modrinth export` require network):**
  ```bash
  packwiz refresh
  packwiz update --all -y
  packwiz modrinth export -o "../../builds/Mac OS Optimized-<pack_ver>+mc<game_ver>.mrpack"
  ```

## Release & PR Rules

- Default branch is `main`. Branch and merge guards (no direct commits/pushes to `main`/`dev`, no `gh pr merge`) are enforced by `.agents/hooks.json` (human merge gate).
- Every release or pack update must add a dated Keep a Changelog header (`## [<pack_ver>] - YYYY-MM-DD`) in `CHANGELOG.md` below `## [Unreleased]`.
- PR descriptions must follow `.github/pull_request_template.md`.
