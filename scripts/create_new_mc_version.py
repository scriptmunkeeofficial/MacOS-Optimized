#!/usr/bin/env python3
"""Script to automate the creation and packaging of a new Minecraft modpack version."""

import argparse
import glob
import os
import re
import shutil
import subprocess
import sys
import tomllib


def run_cmd(cmd, cwd=None, check=True):
    """Run command with output echoing."""
    print(f"==> Running: {' '.join(cmd) if isinstance(cmd, list) else cmd}")
    res = subprocess.run(
        cmd,
        cwd=cwd,
        shell=isinstance(cmd, str),
        check=check,
        text=True,
        capture_output=True,
    )
    if res.stdout:
        print(res.stdout.strip())
    if res.stderr:
        print(res.stderr.strip(), file=sys.stderr)
    return res


def parse_version_key(version_name):
    """Return numeric sort key for a Minecraft version directory name."""
    return [int(x) for x in re.findall(r"\d+", version_name)]


def get_latest_version_dir(versions_root="versions"):
    """Find the most recent version directory under versions_root."""
    candidates = []
    for p in glob.glob(os.path.join(versions_root, "*")):
        if os.path.isdir(p) and os.path.exists(os.path.join(p, "pack.toml")):
            name = os.path.basename(p)
            candidates.append((p, name))

    candidates.sort(key=lambda item: parse_version_key(item[1]))
    if not candidates:
        raise RuntimeError(f"No version directories found in {versions_root}/")
    return candidates[-1]


def bump_version_string(ver_str):
    """Bump patch version string: e.g. 1.2.4 -> 1.2.5."""
    parts = ver_str.strip().split(".")
    if parts:
        try:
            parts[-1] = str(int(parts[-1]) + 1)
            return ".".join(parts)
        except ValueError:
            pass
    return ver_str + ".1"


def format_mrpack_filename(pack_version, game_version):
    """Format the canonical .mrpack output filename."""
    if pack_version:
        return f"Mac OS Optimized-{pack_version}+mc{game_version}.mrpack"
    return f"Mac OS Optimized-{game_version}.mrpack"


def ensure_clean_main_branch(pull=True, run_fn=run_cmd):
    """Ensure working tree is clean, switch to main, and optionally fast-forward pull."""
    status_res = run_fn(["git", "status", "--porcelain"])
    if status_res.stdout.strip():
        raise RuntimeError(
            "Working tree has uncommitted changes. Commit or stash them before creating a new version branch."
        )

    branch_res = run_fn(["git", "branch", "--show-current"])
    if branch_res.stdout.strip() != "main":
        run_fn(["git", "checkout", "main"])

    if pull:
        run_fn(["git", "pull", "--ff-only", "origin", "main"])


def create_new_version(target_mc_version, pull=True):
    """Execute complete workflow for generating the new Minecraft version."""
    repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    os.chdir(repo_root)

    target_dir = os.path.join("versions", target_mc_version)
    if os.path.exists(target_dir):
        print(f"Error: Target version directory '{target_dir}' already exists!", file=sys.stderr)
        sys.exit(1)

    prev_path, prev_name = get_latest_version_dir()
    print(f"Baseline version selected: {prev_name} ({prev_path})")

    # Step 1: Ensure clean up-to-date main and create feature branch
    branch_name = f"feat/{target_mc_version}"
    print(f"\n[Step 1] Preparing main and creating feature branch: {branch_name}")
    ensure_clean_main_branch(pull=pull)
    run_cmd(["git", "checkout", "-b", branch_name])

    # Step 2: Copy previous version directory to new version directory
    print(f"\n[Step 2] Copying {prev_path} to {target_dir}")
    shutil.copytree(prev_path, target_dir)

    # Step 3: Commit the copy change into the new branch
    print(f"\n[Step 3] Staging and committing baseline copy for {target_mc_version}")
    run_cmd(["git", "add", target_dir])
    run_cmd(["git", "commit", "-m", f"Baseline copy from {prev_name} for Minecraft {target_mc_version}"])

    # Step 4: Automated Migration
    print("\n[Step 4] Updating pack.toml version and migrating via packwiz")
    pack_toml_path = os.path.join(target_dir, "pack.toml")
    with open(pack_toml_path, "r", encoding="utf-8") as f:
        content = f.read()

    current_pack_ver = re.search(r'version\s*=\s*"([^"]+)"', content)
    if current_pack_ver:
        new_pack_ver = bump_version_string(current_pack_ver.group(1))
        content = re.sub(r'version\s*=\s*"[^"]+"', f'version = "{new_pack_ver}"', content, count=1)
        with open(pack_toml_path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Bumped modpack version: {current_pack_ver.group(1)} -> {new_pack_ver}")

    # packwiz refresh must run immediately after pack.toml update
    print("\nRefreshing pack index after pack.toml update...")
    run_cmd(["packwiz", "refresh"], cwd=target_dir)

    print("\nRunning packwiz migrate...")
    run_cmd(["packwiz", "migrate", "minecraft", target_mc_version, "-y"], cwd=target_dir)

    print("\nRunning packwiz update --all...")
    run_cmd(["packwiz", "update", "--all", "-y"], cwd=target_dir)

    print("\nRunning packwiz refresh...")
    run_cmd(["packwiz", "refresh"], cwd=target_dir)

    print("\nCommitting migration changes...")
    run_cmd(["git", "add", target_dir])
    run_cmd(["git", "commit", "-m", f"Migrate to Minecraft {target_mc_version} and update dependencies"])

    # Step 5: Pack integrity tests (CHANGELOG.md is updated in Step 7)
    print("\n[Step 5] Running pack integrity tests before packaging")
    run_cmd([sys.executable, "-m", "unittest", "tests/test_packs.py", "-v"])

    # Step 6: Export and validate .mrpack artifact
    with open(pack_toml_path, "rb") as f:
        pack_data = tomllib.load(f)
    pack_ver = pack_data.get("version")
    game_ver = pack_data.get("versions", {}).get("minecraft") or target_mc_version
    mrpack_name = format_mrpack_filename(pack_ver, game_ver)

    os.makedirs("builds", exist_ok=True)
    export_path = f"../../builds/{mrpack_name}"
    print(f"\n[Step 6] Exporting Modrinth pack to {export_path}")
    run_cmd(["packwiz", "modrinth", "export", "-o", export_path], cwd=target_dir)

    print(f"\nValidating exported archive for {target_mc_version}...")
    run_cmd([sys.executable, "scripts/test_mc_version.py", target_mc_version])

    # Step 7: Remaining manual/agent steps
    print(f"\nSuccessfully created and packaged Minecraft {target_mc_version} on branch '{branch_name}'.")
    print(f"Modpack artifact generated at: builds/{mrpack_name}")
    print("\n[Step 7] Remaining steps before pushing/opening a PR:")
    print("  1. Audit `git diff HEAD~1` (core macOS/performance mods, iris.properties, Fabric loader SemVer).")
    print(f"  2. Add a dated `## [{pack_ver}] - YYYY-MM-DD` section to CHANGELOG.md below `## [Unreleased]`.")
    print("  3. Run the full test suite: `python3 -m unittest discover tests -v`.")
    print(f"  4. Commit CHANGELOG.md, push `{branch_name}`, and open a PR targeting `main` using .github/pull_request_template.md.")


def main():
    parser = argparse.ArgumentParser(
        description="Automate creation and packaging of a new Minecraft modpack version."
    )
    parser.add_argument("mc_version", help="Target Minecraft version (e.g. 26.4)")
    parser.add_argument(
        "--no-pull",
        action="store_true",
        help="Skip `git pull --ff-only origin main` when preparing the main branch",
    )
    args = parser.parse_args()
    create_new_version(args.mc_version.strip(), pull=not args.no_pull)


if __name__ == "__main__":
    main()
