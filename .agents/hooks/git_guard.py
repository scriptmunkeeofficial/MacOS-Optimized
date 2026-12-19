#!/usr/bin/env python3
"""PreToolUse hook guarding against direct commits/pushes to default branches and gh pr merge."""

import json
import os
import re
import shlex
import subprocess
import sys

PROTECTED_BRANCHES = {"main", "dev"}
ENV_ASSIGN_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*=")

GIT_GLOBAL_VALUE_FLAGS = {
    "-C",
    "-c",
    "--git-dir",
    "--work-tree",
    "--namespace",
    "--super-prefix",
    "--config-env",
    "--exec-path",
}

GIT_PUSH_VALUE_FLAGS = {
    "--repo",
    "--receive-pack",
    "--exec",
    "-o",
    "--push-option",
}


def split_shell_segments(command_line):
    """Split a shell command string on unquoted operators (; && || | \\n)."""
    segments = []
    buf = []
    quote = None
    escaped = False
    i = 0
    length = len(command_line)

    while i < length:
        ch = command_line[i]
        if escaped:
            buf.append(ch)
            escaped = False
            i += 1
            continue

        if ch == "\\" and quote != "'":
            buf.append(ch)
            escaped = True
            i += 1
            continue

        if quote is not None:
            buf.append(ch)
            if ch == quote:
                quote = None
            i += 1
            continue

        if ch in ("'", '"'):
            quote = ch
            buf.append(ch)
            i += 1
            continue

        if ch in (";", "\n"):
            seg = "".join(buf).strip()
            if seg:
                segments.append(seg)
            buf = []
            i += 1
            continue

        if ch in ("&", "|"):
            if i + 1 < length and command_line[i + 1] == ch:
                seg = "".join(buf).strip()
                if seg:
                    segments.append(seg)
                buf = []
                i += 2
                continue
            if ch == "|":
                seg = "".join(buf).strip()
                if seg:
                    segments.append(seg)
                buf = []
                i += 1
                continue

        buf.append(ch)
        i += 1

    seg = "".join(buf).strip()
    if seg:
        segments.append(seg)
    return segments


def get_current_branch(cwd=None):
    """Return the current git branch name for cwd, or None if unavailable."""
    try:
        res = subprocess.run(
            ["git", "rev-parse", "--abbrev-ref", "HEAD"],
            cwd=cwd,
            capture_output=True,
            text=True,
            timeout=3,
            check=False,
        )
    except Exception:
        return None
    if res.returncode != 0:
        return None
    branch = res.stdout.strip()
    return branch or None


def _strip_env_assignments(tokens):
    idx = 0
    while idx < len(tokens) and ENV_ASSIGN_RE.match(tokens[idx]):
        idx += 1
    return tokens[idx:]


def _parse_git_subcommand(tokens, base_cwd):
    """Skip global git flags, returning (subcommand, remaining_tokens, effective_cwd)."""
    cwd = base_cwd
    idx = 1
    while idx < len(tokens):
        tok = tokens[idx]
        if tok == "-C" and idx + 1 < len(tokens):
            target = tokens[idx + 1]
            cwd = os.path.join(cwd, target) if cwd and not os.path.isabs(target) else target
            idx += 2
            continue
        if tok in GIT_GLOBAL_VALUE_FLAGS:
            idx += 2
            continue
        if any(tok.startswith(f"{flag}=") for flag in GIT_GLOBAL_VALUE_FLAGS):
            idx += 1
            continue
        if tok.startswith("-"):
            idx += 1
            continue
        return tok, tokens[idx + 1 :], cwd
    return None, [], cwd


def _extract_push_positionals(args):
    """Return positional arguments to `git push`, skipping flags and their values."""
    positionals = []
    idx = 0
    after_double_dash = False
    while idx < len(args):
        tok = args[idx]
        if after_double_dash:
            positionals.append(tok)
            idx += 1
            continue
        if tok == "--":
            after_double_dash = True
            idx += 1
            continue
        if tok in GIT_PUSH_VALUE_FLAGS:
            idx += 2
            continue
        if tok.startswith("-"):
            idx += 1
            continue
        positionals.append(tok)
        idx += 1
    return positionals


def _refspec_target_branch(refspec):
    """Return normalized target branch name from a git push refspec."""
    spec = refspec.lstrip("+")
    target = spec.split(":", 1)[1] if ":" in spec else spec
    if target.startswith("refs/heads/"):
        target = target[len("refs/heads/") :]
    return target


def evaluate_command(command_line, cwd=None, current_branch=None):
    """Evaluate a shell command line and return a PreToolUse decision dict."""
    if not command_line:
        return {"decision": "allow"}

    for segment in split_shell_segments(command_line):
        try:
            tokens = shlex.split(segment)
        except ValueError:
            continue

        tokens = _strip_env_assignments(tokens)
        if not tokens:
            continue

        executable = os.path.basename(tokens[0])

        if executable == "gh" and tokens[1:3] == ["pr", "merge"]:
            return {
                "decision": "deny",
                "reason": "Merging PRs via 'gh pr merge' is blocked by repository policy (human merge gate).",
            }

        if executable == "git":
            subcommand, sub_args, effective_cwd = _parse_git_subcommand(tokens, cwd)
            if subcommand == "commit":
                branch = current_branch if current_branch is not None else get_current_branch(effective_cwd)
                if branch in PROTECTED_BRANCHES:
                    return {
                        "decision": "deny",
                        "reason": f"Direct commits to '{branch}' are blocked. Create a feature branch first.",
                    }
            elif subcommand == "push":
                positionals = _extract_push_positionals(sub_args)
                refspecs = positionals[1:] if len(positionals) >= 2 else []

                if refspecs:
                    explicit_non_protected = False
                    for refspec in refspecs:
                        target = _refspec_target_branch(refspec)
                        if target in PROTECTED_BRANCHES:
                            return {
                                "decision": "deny",
                                "reason": f"Direct pushes to '{target}' are blocked. Push a feature branch instead.",
                            }
                        if target != "HEAD":
                            explicit_non_protected = True
                    if explicit_non_protected:
                        continue

                branch = current_branch if current_branch is not None else get_current_branch(effective_cwd)
                if branch in PROTECTED_BRANCHES:
                    return {
                        "decision": "deny",
                        "reason": f"Direct pushes while on '{branch}' are blocked. Push a feature branch instead.",
                    }

    return {"decision": "allow"}


def main():
    try:
        payload = json.load(sys.stdin)
        tool_args = payload.get("toolCall", {}).get("args", {})
        command_line = tool_args.get("CommandLine", "")
        cwd = payload.get("cwd")
        result = evaluate_command(command_line, cwd=cwd)
    except Exception:
        result = {"decision": "allow"}
    print(json.dumps(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
