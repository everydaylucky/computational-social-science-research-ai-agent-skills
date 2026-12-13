#!/usr/bin/env python3
"""PreToolUse (Bash) guard: a `git push` from a repo marked `.claude-gated`
must go through `reportpush` first (E9 in docs/enforcement.md); and no
`git commit` ever gets a Claude/Anthropic co-author trailer.

Reads a JSON payload on stdin: {tool_name, tool_input:{command}, ...}.
Emits a PreToolUse hookSpecificOutput JSON on stdout.

Logic:
  - Commit guard (checked first, independent of the push gate below): a
    `git commit` whose `-m` message, or whose `-F <file>`-referenced file,
    contains "Co-Authored-By" naming Claude or Anthropic is always denied --
    per the user's own global instruction, never add that trailer. This
    does not require a `.claude-gated` repo.
  - Only looks at Bash commands containing `git push` (and not inside a
    quoted string that isn't actually run, which we don't try to parse;
    a simple substring match is deliberately conservative here).
  - `--no-verify` (or `-c core.hooksPath=` disabling hooks) on a push is
    always denied, gated repo or not.
  - If the command's working repo (cwd from the payload, else discovered
    via `git rev-parse --show-toplevel` run against the command's stated
    `-C`/cwd) does not contain a `.claude-gated` file at its root, the push
    is allowed untouched (this hook only applies to gated repos).
  - If gated: the push is allowed only if `<repo>/.git/claude_gate_ok`
    exists, is less than 10 minutes old, and its second field equals the
    repo's current HEAD hash. Otherwise denied with a message naming
    `reportpush`.

Fails open (exit 0, no output) on any internal error. Logs every decision
to ~/.claude/guard/logs/guard_push.jsonl.
"""
import json
import os
import re
import subprocess
import sys
import time

LOG_PATH = os.path.expanduser("~/.claude/guard/logs/guard_push.jsonl")
STAMP_MAX_AGE_SECONDS = 10 * 60


def emit(obj):
    print(json.dumps(obj))
    sys.exit(0)


def allow_silently():
    sys.exit(0)


def log(entry):
    try:
        os.makedirs(os.path.dirname(LOG_PATH), exist_ok=True)
        entry["ts"] = time.time()
        with open(LOG_PATH, "a") as f:
            f.write(json.dumps(entry) + "\n")
    except Exception:
        pass


def find_repo_root(cwd):
    try:
        r = subprocess.run(
            ["git", "-C", cwd, "rev-parse", "--show-toplevel"],
            capture_output=True, text=True, timeout=5,
        )
        if r.returncode == 0:
            return r.stdout.strip()
    except Exception:
        pass
    return None


def current_head(repo):
    try:
        r = subprocess.run(
            ["git", "-C", repo, "rev-parse", "HEAD"],
            capture_output=True, text=True, timeout=5,
        )
        if r.returncode == 0:
            return r.stdout.strip()
    except Exception:
        pass
    return None


CO_AUTHOR_RE = re.compile(r"co-authored-by\s*:?[^\n]*", re.I)
CLAUDE_OR_ANTHROPIC_RE = re.compile(r"claude|anthropic", re.I)


def commit_message_text(cmd, cwd):
    """Best-effort extraction of what `git commit` will record: every -m
    value, plus the contents of any -F file (resolved against cwd)."""
    texts = []
    for m in re.finditer(r"-m\s+(\"([^\"]*)\"|'([^']*)')", cmd):
        texts.append(m.group(2) if m.group(2) is not None else m.group(3))
    for m in re.finditer(r"-F\s+(\S+)", cmd):
        fpath = m.group(1).strip("\"'")
        if not os.path.isabs(fpath) and cwd:
            fpath = os.path.join(cwd, fpath)
        try:
            with open(fpath, errors="ignore") as f:
                texts.append(f.read())
        except Exception:
            pass
    return "\n".join(texts)


def has_claude_coauthor(text):
    for m in CO_AUTHOR_RE.finditer(text or ""):
        if CLAUDE_OR_ANTHROPIC_RE.search(m.group(0)):
            return True
    return False


def main():
    try:
        raw = sys.stdin.read()
        data = json.loads(raw) if raw.strip() else {}
    except Exception:
        allow_silently()

    try:
        if data.get("tool_name") != "Bash":
            allow_silently()

        cmd = (data.get("tool_input") or {}).get("command", "") or ""

        if re.search(r"\bgit\b[^|&;]*\bcommit\b", cmd):
            msg_text = commit_message_text(cmd, data.get("cwd") or os.getcwd())
            if has_claude_coauthor(msg_text):
                log({"decision": "deny", "reason": "claude-coauthor", "cmd": cmd})
                emit({
                    "hookSpecificOutput": {
                        "hookEventName": "PreToolUse",
                        "permissionDecision": "deny",
                        "permissionDecisionReason": (
                            "BLOCKED: this commit message has a Co-Authored-By line naming "
                            "Claude/Anthropic. Never add that trailer -- remove it and retry."
                        ),
                    }
                })
        if "git" not in cmd or "push" not in cmd:
            allow_silently()
        if not re.search(r"\bgit\b[^|&;]*\bpush\b", cmd):
            allow_silently()

        if re.search(r"--no-verify\b", cmd) or re.search(r"-c\s+core\.hooksPath=", cmd):
            reason = "BLOCKED: --no-verify / disabling hooks on git push is never allowed here. Run `reportpush` and a plain `git push`."
            log({"decision": "deny", "reason": "no-verify", "cmd": cmd})
            emit({
                "hookSpecificOutput": {
                    "hookEventName": "PreToolUse",
                    "permissionDecision": "deny",
                    "permissionDecisionReason": reason,
                }
            })

        cwd = data.get("cwd") or os.getcwd()
        cm = re.search(r"git\s+-C\s+(\S+)", cmd)
        search_dir = cm.group(1) if cm else cwd
        repo = find_repo_root(search_dir)
        if not repo:
            log({"decision": "allow", "reason": "no-repo-found", "cmd": cmd})
            allow_silently()

        gated_marker = os.path.join(repo, ".claude-gated")
        if not os.path.isfile(gated_marker):
            log({"decision": "allow", "reason": "not-gated", "repo": repo})
            allow_silently()

        stamp_path = os.path.join(repo, ".git", "claude_gate_ok")
        head = current_head(repo)
        deny_reason = None
        if not os.path.isfile(stamp_path):
            deny_reason = "no stamp file"
        else:
            try:
                age = time.time() - os.path.getmtime(stamp_path)
                with open(stamp_path) as f:
                    stamp_text = f.read().strip()
                parts = stamp_text.split("\t")
                stamp_head = parts[1] if len(parts) > 1 else None
                if age > STAMP_MAX_AGE_SECONDS:
                    deny_reason = f"stamp is {int(age)}s old (limit {STAMP_MAX_AGE_SECONDS}s)"
                elif head is None or stamp_head != head:
                    deny_reason = f"stamp HEAD {stamp_head} does not match current HEAD {head}"
            except Exception:
                deny_reason = "stamp file unreadable"

        if deny_reason:
            log({"decision": "deny", "reason": deny_reason, "repo": repo})
            emit({
                "hookSpecificOutput": {
                    "hookEventName": "PreToolUse",
                    "permissionDecision": "deny",
                    "permissionDecisionReason": (
                        f"BLOCKED: this repo is gated (.claude-gated) and the push gate is "
                        f"not satisfied ({deny_reason}). Run `reportpush` in {repo} first, "
                        f"then retry `git push`."
                    ),
                }
            })

        log({"decision": "allow", "reason": "gate-ok", "repo": repo})
        allow_silently()
    except Exception as e:
        log({"decision": "allow", "reason": f"internal-error: {e}"})
        allow_silently()


if __name__ == "__main__":
    main()
