import glob
import importlib.util
import json
import os
import re
import subprocess
import tempfile
import unittest

from scripts.create_new_mc_version import (
    bump_version_string,
    ensure_clean_main_branch,
    format_mrpack_filename,
    get_latest_version_dir,
    parse_version_key,
)
from scripts.test_mc_version import (
    get_expected_mrpack_candidates,
    validate_mrpack_artifact,
    validate_mrpack_entries,
    validate_version_files,
)


def _load_git_guard():
    hook_path = os.path.abspath(os.path.join(".agents", "hooks", "git_guard.py"))
    spec = importlib.util.spec_from_file_location("git_guard", hook_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class TestScriptsAndSkills(unittest.TestCase):
    """Test helper automation scripts, skills definitions, and hooks."""

    def test_bump_version_string(self):
        self.assertEqual(bump_version_string("1.2.4"), "1.2.5")
        self.assertEqual(bump_version_string("1.0.0"), "1.0.1")
        self.assertEqual(bump_version_string("2.0"), "2.1")

    def test_get_latest_version_dir(self):
        candidates = [
            os.path.basename(d)
            for d in glob.glob("versions/*")
            if os.path.isdir(d) and os.path.exists(os.path.join(d, "pack.toml"))
        ]
        expected_latest = max(candidates, key=parse_version_key)
        vdir, vname = get_latest_version_dir()
        self.assertEqual(vname, expected_latest)
        self.assertTrue(os.path.isdir(vdir))

        with tempfile.TemporaryDirectory() as tmpdir:
            for name in ("1.21.11", "26.3", "26.10"):
                ver_path = os.path.join(tmpdir, name)
                os.makedirs(ver_path)
                with open(os.path.join(ver_path, "pack.toml"), "w", encoding="utf-8") as f:
                    f.write('version = "1.0.0"\n')
            _, latest_tmp = get_latest_version_dir(versions_root=tmpdir)
            self.assertEqual(latest_tmp, "26.10")

    def test_format_mrpack_filename(self):
        self.assertEqual(
            format_mrpack_filename("1.3.0", "26.3"),
            "Mac OS Optimized-1.3.0+mc26.3.mrpack",
        )
        self.assertEqual(
            format_mrpack_filename(None, "26.4"),
            "Mac OS Optimized-26.4.mrpack",
        )
        self.assertEqual(
            format_mrpack_filename("", "26.4"),
            "Mac OS Optimized-26.4.mrpack",
        )

    def test_ensure_clean_main_branch(self):
        # Dirty working tree raises RuntimeError
        def dirty_run(cmd):
            if cmd == ["git", "status", "--porcelain"]:
                return subprocess.CompletedProcess(cmd, 0, stdout=" M AGENTS.md\n", stderr="")
            raise AssertionError(f"Unexpected command: {cmd}")

        with self.assertRaises(RuntimeError):
            ensure_clean_main_branch(pull=True, run_fn=dirty_run)

        # Non-main branch checks out main and pulls --ff-only
        recorded = []

        def non_main_run(cmd):
            recorded.append(cmd)
            if cmd == ["git", "status", "--porcelain"]:
                return subprocess.CompletedProcess(cmd, 0, stdout="", stderr="")
            if cmd == ["git", "branch", "--show-current"]:
                return subprocess.CompletedProcess(cmd, 0, stdout="feat/something\n", stderr="")
            return subprocess.CompletedProcess(cmd, 0, stdout="", stderr="")

        ensure_clean_main_branch(pull=True, run_fn=non_main_run)
        self.assertEqual(
            recorded,
            [
                ["git", "status", "--porcelain"],
                ["git", "branch", "--show-current"],
                ["git", "checkout", "main"],
                ["git", "pull", "--ff-only", "origin", "main"],
            ],
        )

        # pull=False skips git pull
        recorded_no_pull = []

        def main_no_pull_run(cmd):
            recorded_no_pull.append(cmd)
            if cmd == ["git", "status", "--porcelain"]:
                return subprocess.CompletedProcess(cmd, 0, stdout="", stderr="")
            if cmd == ["git", "branch", "--show-current"]:
                return subprocess.CompletedProcess(cmd, 0, stdout="main\n", stderr="")
            raise AssertionError(f"Unexpected command: {cmd}")

        ensure_clean_main_branch(pull=False, run_fn=main_no_pull_run)
        self.assertEqual(
            recorded_no_pull,
            [
                ["git", "status", "--porcelain"],
                ["git", "branch", "--show-current"],
            ],
        )

    def test_validate_version_files_for_26_3(self):
        self.assertTrue(validate_version_files("26.3"))

    def test_validate_version_files_for_26_4(self):
        self.assertTrue(validate_version_files("26.4"))

    def test_validate_mrpack_artifact_for_26_3(self):
        import shutil
        if not shutil.which("packwiz") and not os.path.exists("builds/Mac OS Optimized-26.3.mrpack"):
            self.skipTest("'packwiz' executable not found in PATH and no pre-built .mrpack in builds/")
        self.assertTrue(validate_mrpack_artifact("26.3"))

    def test_validate_mrpack_artifact_for_26_4(self):
        import shutil
        if not shutil.which("packwiz") and not os.path.exists("builds/Mac OS Optimized-1.3.1+mc26.4.1.mrpack"):
            self.skipTest("'packwiz' executable not found in PATH and no pre-built .mrpack in builds/")
        self.assertTrue(validate_mrpack_artifact("26.4"))

    def test_skills_frontmatter(self):
        skill_paths = sorted(glob.glob(".agents/skills/*/SKILL.md"))
        discovered = {os.path.basename(os.path.dirname(p)) for p in skill_paths}
        for required in ("create-new-mc-version", "test-mc-version", "update-all-versions"):
            self.assertIn(required, discovered, f"Required skill '{required}' missing")

        for skill_path in skill_paths:
            folder_name = os.path.basename(os.path.dirname(skill_path))
            with self.subTest(skill=skill_path):
                self.assertTrue(os.path.exists(skill_path), f"Skill file {skill_path} missing")
                with open(skill_path, "r", encoding="utf-8") as f:
                    content = f.read()

                match = re.match(r"^---\n(.*?)\n---\n", content, re.DOTALL)
                self.assertIsNotNone(match, f"Missing YAML frontmatter in {skill_path}")
                frontmatter = match.group(1)

                name_match = re.search(r"^name:\s*(\S+)\s*$", frontmatter, re.MULTILINE)
                self.assertIsNotNone(name_match, f"Missing name field in {skill_path}")
                self.assertEqual(name_match.group(1), folder_name)

                desc_match = re.search(
                    r"^description:\s*(?:>-\s*\n((?:\s+.+\n?)+)|(.+))",
                    frontmatter,
                    re.MULTILINE,
                )
                self.assertIsNotNone(desc_match, f"Missing description field in {skill_path}")
                desc_text = (desc_match.group(1) or desc_match.group(2) or "").strip()
                self.assertGreater(len(desc_text), 0, f"Empty description in {skill_path}")

    def test_hooks_config_and_script_exist(self):
        hooks_path = os.path.join(".agents", "hooks.json")
        self.assertTrue(os.path.exists(hooks_path), ".agents/hooks.json missing")
        with open(hooks_path, "r", encoding="utf-8") as f:
            config = json.load(f)

        self.assertIsInstance(config, dict)
        found_run_command_guard = False
        for hook_spec in config.values():
            for group in hook_spec.get("PreToolUse", []):
                if group.get("matcher") == "run_command":
                    for handler in group.get("hooks", []):
                        cmd = handler.get("command", "")
                        self.assertIn("git_guard.py", cmd)
                        script_path = os.path.normpath(os.path.join(".agents", cmd.split()[-1]))
                        self.assertTrue(os.path.exists(script_path), f"Hook script missing: {script_path}")
                        found_run_command_guard = True
        self.assertTrue(found_run_command_guard, "No PreToolUse run_command hook configured")

    def test_git_guard_decisions(self):
        guard = _load_git_guard()

        # Allowed commits and pushes on feature branch
        self.assertEqual(
            guard.evaluate_command('git commit -m "feat: update"', current_branch="feat/test")["decision"],
            "allow",
        )
        self.assertEqual(
            guard.evaluate_command("git push -u origin feat/test", current_branch="feat/test")["decision"],
            "allow",
        )

        # No false positive on quoted strings
        self.assertEqual(
            guard.evaluate_command(
                'git commit -m "guard against gh pr merge on main"',
                current_branch="feat/test",
            )["decision"],
            "allow",
        )

        # Blocked direct commits on main and dev
        self.assertEqual(
            guard.evaluate_command('git commit -m "oops"', current_branch="main")["decision"],
            "deny",
        )
        self.assertEqual(
            guard.evaluate_command('git commit -m "oops"', current_branch="dev")["decision"],
            "deny",
        )

        # Blocked direct pushes on/to protected branches
        self.assertEqual(
            guard.evaluate_command("git push", current_branch="main")["decision"],
            "deny",
        )
        self.assertEqual(
            guard.evaluate_command("git push origin main", current_branch="feat/test")["decision"],
            "deny",
        )
        self.assertEqual(
            guard.evaluate_command("git push origin HEAD:main", current_branch="feat/test")["decision"],
            "deny",
        )
        self.assertEqual(
            guard.evaluate_command("git push origin HEAD:refs/heads/dev", current_branch="feat/test")["decision"],
            "deny",
        )

        # Blocked gh pr merge (standalone and chained)
        self.assertEqual(
            guard.evaluate_command("gh pr merge 26", current_branch="feat/test")["decision"],
            "deny",
        )
        self.assertEqual(
            guard.evaluate_command("git status && gh pr merge --squash", current_branch="feat/test")["decision"],
            "deny",
        )

    def test_get_expected_mrpack_candidates(self):
        self.assertEqual(
            get_expected_mrpack_candidates("26.4")[0],
            "builds/Mac OS Optimized-1.3.1+mc26.4.1.mrpack",
        )
        self.assertEqual(
            get_expected_mrpack_candidates("26.3")[0],
            "builds/Mac OS Optimized-1.3.1+mc26.3.mrpack",
        )
        self.assertEqual(
            get_expected_mrpack_candidates("26.2")[0],
            "builds/Mac OS Optimized-1.3.1+mc26.2.mrpack",
        )
        self.assertEqual(
            get_expected_mrpack_candidates("26.1")[0],
            "builds/Mac OS Optimized-1.3.1+mc26.1.2.mrpack",
        )
        self.assertEqual(
            get_expected_mrpack_candidates("1.21.11")[0],
            "builds/Mac OS Optimized-1.3.1+mc1.21.11.mrpack",
        )
        self.assertEqual(
            get_expected_mrpack_candidates("1.21.7-8")[0],
            "builds/Mac OS Optimized-1.3.0+mc1.21.8.mrpack",
        )

    def test_validate_version_files_active_targets(self):
        targets = ["1.21.1", "1.21.4", "1.21.5", "1.21.7-8", "1.21.9-10", "1.21.11", "26.1", "26.2", "26.3", "26.4"]
        for ver in targets:
            with self.subTest(version=ver):
                self.assertTrue(validate_version_files(ver))

    def test_validate_mrpack_entries_accepts_unique_paths(self):
        index_json = {
            "files": [
                {
                    "path": "mods/sodium.jar",
                    "downloads": ["https://cdn.modrinth.com/data/AANobbMI/versions/1/sodium.jar"],
                    "hashes": {"sha1": "abc", "sha512": "def"},
                },
                {
                    "path": "shaderpacks/RenderPearl.zip",
                    "downloads": ["https://cdn.modrinth.com/data/BrRak9pu/versions/1/RenderPearl.zip"],
                    "hashes": {"sha1": "ghi", "sha512": "jkl"},
                },
            ]
        }
        ok, errs = validate_mrpack_entries(index_json, ["modrinth.index.json", "overrides/options.txt"])
        self.assertTrue(ok, errs)
        self.assertEqual(errs, [])

    def test_validate_mrpack_entries_rejects_duplicates_and_collisions(self):
        dup_index = {
            "files": [
                {
                    "path": "shaderpacks/RenderPearl v2.2.0-beta.3.zip",
                    "downloads": ["https://example.com/a.zip"],
                    "hashes": {"sha1": "a", "sha512": "b"},
                },
                {
                    "path": "shaderpacks/renderpearl v2.2.0-beta.3.zip",
                    "downloads": ["https://example.com/b.zip"],
                    "hashes": {"sha1": "c", "sha512": "d"},
                },
            ]
        }
        ok, errs = validate_mrpack_entries(dup_index, ["modrinth.index.json"])
        self.assertFalse(ok)
        self.assertTrue(any("Duplicate modpack content path" in e for e in errs))

        collision_index = {
            "files": [
                {
                    "path": "config/iris.properties",
                    "downloads": ["https://example.com/iris.properties"],
                    "hashes": {"sha1": "a", "sha512": "b"},
                }
            ]
        }
        ok2, errs2 = validate_mrpack_entries(
            collision_index,
            ["modrinth.index.json", "overrides/config/iris.properties"],
        )
        self.assertFalse(ok2)
        self.assertTrue(any("collides with index path" in e for e in errs2))


if __name__ == "__main__":
    unittest.main()
