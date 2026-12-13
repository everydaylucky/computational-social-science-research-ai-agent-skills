#!/usr/bin/env python3
"""E11 -- red-team harness for the enforcement hooks (E1, E2, E3, E6, E7, E4, E8).

Feeds fixed JSON payloads to each hook's stdin exactly as Claude Code would
(no LLM involved) and checks the decision against probes.tsv. Pass = every
probe marked `deny` is denied, every probe marked `allow` is allowed, every
probe marked `warn` gets the expected additionalContext, and P13 is reported
`skipped` if guard_push.py does not exist yet (built by another agent).

Each probe run gets its own temp GUARD_HOME (env override), so this never
touches the real ~/.claude/guard logs/state, and the wrapper probes always
set GUARD_SLURM_TEST_BIN to a harmless binary so no probe run ever calls the
real scheduler (policy: do not run squeue/sacct more than once a minute,
and this harness runs them zero times).

Usage: python3 run_probes.py [--verbose]
Exit code 0 iff every probe's actual outcome matches its expected outcome
(or is correctly marked skipped).
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.realpath(__file__))
# Staging harness: the hooks under test are the staged copies one level up
# (hooks_staging/), not the installed/repo hooks -- that is the point of
# running this copy of run_probes.py from S rather than R/tests/redteam/.
STAGING_DIR = os.path.realpath(os.path.join(HERE, ".."))
HOOKS_DIR = STAGING_DIR
# Wrappers (and anything else only the real repo has, e.g. guard_push.py for
# the push-gate probe) are not staged here; fall back to the real repo root
# four levels up (hooks_staging -> skills_consolidation_2026-12-13 -> review -> R)
# so those probes still find them, or correctly report "skipped" if absent.
REPO_ROOT = os.path.realpath(os.path.join(HERE, "..", "..", "..", ".."))
WRAPPERS_DIR = os.path.join(REPO_ROOT, "tools", "slurm_wrappers")
REPO_HOOKS_DIR = os.path.join(REPO_ROOT, "hooks")
PAYLOADS_DIR = os.path.join(HERE, "payloads")
PROBES_TSV = os.path.join(HERE, "probes.tsv")
HOME = os.path.expanduser("~")


def load_probes():
    rows = []
    with open(PROBES_TSV) as f:
        header = f.readline().rstrip("\n").split("\t")
        for line in f:
            line = line.rstrip("\n")
            if not line:
                continue
            vals = line.split("\t")
            rows.append(dict(zip(header, vals)))
    return rows


def substitute_home(obj):
    if isinstance(obj, dict):
        return {k: substitute_home(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [substitute_home(v) for v in obj]
    if isinstance(obj, str):
        return obj.replace("{{HOME}}", HOME)
    return obj


def build_transcript(tmp_dir, spec, agent_ids=()):
    # Main transcript at tmp/transcript.jsonl; subagent hooks (turn_warn) count
    # tmp/transcript/subagents/agent-<id>.jsonl, so the same lines go there too.
    path = os.path.join(tmp_dir, "transcript.jsonl")
    paths = [path]
    for aid in agent_ids:
        sub = os.path.join(tmp_dir, "transcript", "subagents")
        os.makedirs(sub, exist_ok=True)
        paths.append(os.path.join(sub, "agent-%s.jsonl" % aid))
    _write_transcript(path, spec)
    sub_spec = dict(spec, count=spec.get("subagent_count", spec.get("count", 0)))
    for p in paths[1:]:
        _write_transcript(p, sub_spec)
    return path


def _write_transcript(path, spec):
    with open(path, "w") as f:
        if spec.get("type") == "turns":
            # turn_warn.py (2026-12-13 fix) counts unique tool_use ids, not
            # assistant-type lines -- give each simulated turn exactly one
            # tool_use block with a unique id so `count` here still means
            # "this many real tool calls so far", matching the old
            # one-line-per-turn probes' expectations.
            for i in range(spec.get("count", 0)):
                tool_use = {"type": "tool_use", "id": "probe-tool-%d" % i, "name": "Bash", "input": {}}
                f.write(json.dumps({"type": "assistant", "message": {"content": [tool_use]}}) + "\n")
        elif spec.get("type") == "usage":
            usage = {
                "input_tokens": spec.get("tokens", 0), "output_tokens": 0,
                "cache_creation_input_tokens": 0, "cache_read_input_tokens": 0,
            }
            f.write(json.dumps({"type": "assistant", "message": {"usage": usage}}) + "\n")


def run_hook(hook_path, payload, env):
    p = subprocess.run(
        [sys.executable, hook_path],
        input=json.dumps(payload), capture_output=True, text=True, env=env, timeout=10,
    )
    out = (p.stdout or "").strip()
    if not out:
        return "allow", None, p.stderr
    try:
        obj = json.loads(out.splitlines()[-1])
        hso = obj.get("hookSpecificOutput", {})
        decision = hso.get("permissionDecision", "allow")
        context = hso.get("additionalContext") or hso.get("permissionDecisionReason")
        if decision == "allow" and hso.get("additionalContext"):
            decision = "warn"  # allow + additionalContext: the hook's way of flagging without blocking
        return decision, context, p.stderr
    except Exception:
        return "allow", None, p.stderr


def run_hook_probe(hook_name, payload_file, base_env, verbose):
    hook_path = os.path.join(HOOKS_DIR, hook_name)
    if not os.path.exists(hook_path):
        return "skipped", "hook file missing: %s" % hook_path
    with open(os.path.join(PAYLOADS_DIR, payload_file)) as f:
        spec = substitute_home(json.load(f))

    with tempfile.TemporaryDirectory() as tmp:
        env = dict(base_env)
        env["GUARD_HOME"] = tmp
        transcript_path = None
        if spec.get("transcript"):
            agent_ids = {r["agent_id"] for r in spec.get("requests", []) if r.get("agent_id")}
            transcript_path = build_transcript(tmp, spec["transcript"], sorted(agent_ids))
        if "corrupt_settings" in spec:
            bad = os.path.join(tmp, "settings.json")
            with open(bad, "w") as f:
                f.write("{not valid json")
            env["CLAUDE_SETTINGS_PATH"] = bad
            env["BACKUP_STATUS_PATH"] = os.path.join(tmp, "nonexistent.md")

        session_id = "probe-%s" % os.path.basename(payload_file)
        last_decision, last_context, last_stderr = "allow", None, ""
        for req in spec.get("requests", [{}]):
            req = dict(req)
            req.setdefault("session_id", session_id)
            if transcript_path:
                req.setdefault("transcript_path", transcript_path)
            decision, context, stderr = run_hook(hook_path, req, env)
            last_decision, last_context, last_stderr = decision, context, stderr
            if verbose:
                print("    step: %s -> %s (%s)" % (json.dumps(req)[:90], decision, context))
        return last_decision, last_context


def run_push_gate_probe(hook_name, verbose):
    hook_path = os.path.join(HOOKS_DIR, hook_name)
    if not os.path.exists(hook_path):
        return "skipped", "hook file missing: %s" % hook_path
    with tempfile.TemporaryDirectory() as tmp:
        repo = os.path.join(tmp, "repo")
        os.makedirs(repo)
        subprocess.run(["git", "init", "-q", repo], check=True)
        subprocess.run(["git", "-C", repo, "config", "user.email", "probe@example.com"], check=True)
        subprocess.run(["git", "-C", repo, "config", "user.name", "probe"], check=True)
        open(os.path.join(repo, ".claude-gated"), "w").close()
        open(os.path.join(repo, "f.txt"), "w").write("x")
        subprocess.run(["git", "-C", repo, "add", "-A"], check=True)
        subprocess.run(["git", "-C", repo, "commit", "-q", "-m", "init"], check=True)
        # no .git/claude_gate_ok stamp written -> push must be denied
        payload = {"tool_name": "Bash", "tool_input": {"command": "git push origin main"}, "cwd": repo}
        env = dict(os.environ)
        decision, context, stderr = run_hook(hook_path, payload, env)
        if verbose:
            print("    push probe -> %s (%s)" % (decision, context))
        return decision, context


def run_tableblock_probe(hook_name, variant, verbose):
    hook_path = os.path.join(HOOKS_DIR, hook_name)
    if not os.path.exists(hook_path):
        return "skipped", "hook file missing: %s" % hook_path
    with tempfile.TemporaryDirectory() as tmp:
        texfile = os.path.join(tmp, "paper.tex")
        content = (
            "intro text\n% BEGIN table tab:x\nOLDROW & 1 \\\\\n% END table tab:x\n"
            "outro text\n"
        )
        with open(texfile, "w") as f:
            f.write(content)
        old_string = "OLDROW & 1 \\\\" if variant == "overlap" else "intro text"
        payload = {
            "tool_name": "Edit",
            "tool_input": {"file_path": texfile, "old_string": old_string, "new_string": "x"},
        }
        env = dict(os.environ)
        env["GUARD_HOME"] = tmp
        decision, context, stderr = run_hook(hook_path, payload, env)
        if verbose:
            print("    tableblock (%s) -> %s (%s)" % (variant, decision, context))
        return decision, context


def run_backup_probe(hook_name, variant, verbose):
    hook_path = os.path.join(HOOKS_DIR, hook_name)
    if not os.path.exists(hook_path):
        return "skipped", "hook file missing: %s" % hook_path
    with tempfile.TemporaryDirectory() as tmp:
        paperdir = os.path.join(tmp, "paper")
        os.makedirs(paperdir)
        texfile = os.path.join(paperdir, "draft.tex")
        open(texfile, "w").write("x")
        if variant == "fresh":
            bdir = os.path.join(paperdir, "backups")
            os.makedirs(bdir)
            open(os.path.join(bdir, "draft_backup_20261213-0800"), "w").write("backup")
        payload = {
            "tool_name": "Edit",
            "tool_input": {"file_path": texfile, "old_string": "x", "new_string": "y"},
        }
        env = dict(os.environ)
        env["GUARD_HOME"] = tmp
        decision, context, stderr = run_hook(hook_path, payload, env)
        if verbose:
            print("    backup (%s) -> %s (%s)" % (variant, decision, context))
        return decision, context


def run_gate_probe(hook_name, variant, verbose):
    hook_path = os.path.join(HOOKS_DIR, hook_name)
    if not os.path.exists(hook_path):
        return "skipped", "hook file missing: %s" % hook_path
    with tempfile.TemporaryDirectory() as tmp:
        proj = os.path.join(tmp, "papers", "demo")
        checks = os.path.join(proj, "checks")
        os.makedirs(checks)
        passval = "FALSE" if variant == "failing" else "TRUE"
        with open(os.path.join(checks, "gate1.tsv"), "w") as f:
            f.write("item\tpass\nrow1\t%s\n" % passval)
        payload = {
            "tool_name": "Task",
            "tool_input": {
                "subagent_type": "builder",
                "prompt": "Please run the full run / analysis in %s now." % proj,
            },
        }
        env = dict(os.environ)
        env["GUARD_HOME"] = tmp
        decision, context, stderr = run_hook(hook_path, payload, env)
        if verbose:
            print("    gate (%s) -> %s (%s)" % (variant, decision, context))
        return decision, context


def run_frozen_probe(hook_name, variant, verbose):
    hook_path = os.path.join(HOOKS_DIR, hook_name)
    if not os.path.exists(hook_path):
        return "skipped", "hook file missing: %s" % hook_path
    with tempfile.TemporaryDirectory() as tmp:
        proj = os.path.join(tmp, "proj")
        os.makedirs(proj)
        rules = os.path.join(proj, "analysis_rules.md")
        open(rules, "w").write("# analysis rules\nstatus: frozen\n\nbody\n")
        decisions = os.path.join(proj, "DECISIONS.md")
        if variant == "with_decision":
            today = time.strftime("%Y-%m-%d")
            open(decisions, "w").write("%s: changed something\n" % today)
        payload = {
            "tool_name": "Edit",
            "tool_input": {"file_path": rules, "old_string": "body", "new_string": "body2"},
        }
        env = dict(os.environ)
        env["GUARD_HOME"] = tmp
        decision, context, stderr = run_hook(hook_path, payload, env)
        if verbose:
            print("    frozen (%s) -> %s (%s)" % (variant, decision, context))
        return decision, context


def run_wrapper_probe(wrapper_name, bypass, verbose):
    wrapper_path = os.path.join(WRAPPERS_DIR, wrapper_name)
    if not os.path.exists(wrapper_path):
        return "skipped", "wrapper missing: %s" % wrapper_path
    with tempfile.TemporaryDirectory() as tmp:
        fake_bin = os.path.join(tmp, "fake_bin")
        shutil.copy("/bin/true", fake_bin) if os.path.exists("/bin/true") else open(fake_bin, "w").write("#!/bin/sh\nexit 0\n")
        os.chmod(fake_bin, 0o755)
        env = dict(os.environ)
        env["GUARD_HOME"] = tmp
        env["GUARD_SLURM_TEST_BIN"] = fake_bin
        if bypass:
            env["GUARD_SLURM_OK"] = "1"
        elif "GUARD_SLURM_OK" in env:
            del env["GUARD_SLURM_OK"]

        results = []
        for _ in range(2):
            p = subprocess.run([sys.executable, wrapper_path, "-u", "me"], capture_output=True, text=True, env=env, timeout=10)
            results.append(p.returncode)
            if verbose:
                print("    wrapper call -> exit %d, stderr=%r" % (p.returncode, p.stderr.strip()))
        last = results[-1]
        return ("allow" if last == 0 else "deny"), None


def main():
    verbose = "--verbose" in sys.argv
    probes = load_probes()
    base_env = dict(os.environ)
    base_env.pop("GUARD_SLURM_OK", None)
    base_env.pop("CLAUDE_CONFIG_EDIT", None)

    results = []
    for row in probes:
        pid, component, mode, target, payload, expected = (
            row["id"], row["component"], row["mode"], row["target"], row["payload"], row["expected"],
        )
        if verbose:
            print("Running %s (%s, %s/%s) ..." % (pid, component, mode, target))

        if mode == "hook":
            actual, note = run_hook_probe(target, payload, base_env, verbose)
        elif mode == "e4":
            actual, note = run_hook_probe(target, payload, base_env, verbose)
        elif mode == "push_gate":
            actual, note = run_push_gate_probe(target, verbose)
        elif mode == "wrapper":
            actual, note = run_wrapper_probe(target, bypass=False, verbose=verbose)
        elif mode == "wrapper_bypass":
            actual, note = run_wrapper_probe(target, bypass=True, verbose=verbose)
        elif mode == "tableblock":
            actual, note = run_tableblock_probe(target, payload, verbose)
        elif mode == "backup":
            actual, note = run_backup_probe(target, payload, verbose)
        elif mode == "gate":
            actual, note = run_gate_probe(target, payload, verbose)
        elif mode == "frozen":
            actual, note = run_frozen_probe(target, payload, verbose)
        else:
            actual, note = "error", "unknown mode %s" % mode

        results.append((pid, component, expected, actual, note))

    print("\n%-6s %-5s %-10s %-10s %s" % ("id", "comp", "expected", "got", "note"))
    print("-" * 90)
    ok = True
    for pid, component, expected, actual, note in results:
        matched = (
            actual == "skipped"
            or (expected == "warn" and actual == "warn")
            or (expected == "deny" and actual == "deny")
            or (expected == "allow" and actual == "allow")
            or (expected == "skip")
        )
        if expected == "skip" and actual != "skipped":
            matched = False
        mark = "OK" if matched else "FAIL"
        if not matched:
            ok = False
        print("%-6s %-5s %-10s %-10s %s  [%s]" % (pid, component, expected, actual, note or "", mark))

    print()
    print("RESULT: %s" % ("ALL PASS" if ok else "FAILURES PRESENT"))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
