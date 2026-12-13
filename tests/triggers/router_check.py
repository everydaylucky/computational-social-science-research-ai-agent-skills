"""Check a routes table against every prompt in prompts.tsv without calling a
model: copies the installed router into a private temp folder with the given
table, feeds each prompt, and reports per skill whether the router names the
expected skill (should-trigger rows) and stays silent about it (should-not rows).
Usage: python3 router_check.py [routes.tsv]  (default: the installed table)"""
import csv, json, os, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
GUARD = os.path.expanduser("~/.claude/hooks/guard")
routes = sys.argv[1] if len(sys.argv) > 1 else os.path.join(GUARD, "skill_routes.tsv")

tmp = tempfile.mkdtemp(prefix="router_check_", dir=os.path.expanduser("~"))
try:
    for name in ("skill_router.py", "_common.py"):
        shutil.copy(os.path.join(GUARD, name), tmp)
    shutil.copy(routes, os.path.join(tmp, "skill_routes.tsv"))
    env = dict(os.environ, GUARD_HOME=tmp)
    stats = {}
    for i, r in enumerate(csv.DictReader(open(os.path.join(HERE, "prompts.tsv")), delimiter="\t")):
        payload = {"prompt": r["prompt"], "session_id": "router-check-%d" % i,
                   "hook_event_name": "UserPromptSubmit"}
        out = subprocess.run(["python3", os.path.join(tmp, "skill_router.py")],
                             input=json.dumps(payload), capture_output=True, text=True, env=env).stdout
        ctx = json.loads(out)["hookSpecificOutput"].get("additionalContext", "") if out.strip() else ""
        hit = ('skill "%s"' % r["skill"]) in ctx  # router message: call the Skill tool with skill "<name>"
        s = stats.setdefault(r["skill"], [0, 0, 0, 0])  # yes-hit, yes-total, no-hit, no-total
        if r["expect"] == "yes":
            s[0] += hit; s[1] += 1
            if not hit:
                print("MISS  %-22s %s" % (r["skill"], r["prompt"][:90]))
        else:
            s[2] += hit; s[3] += 1
            if hit:
                print("EXTRA %-22s %s" % (r["skill"], r["prompt"][:90]))
    print("\n%-24s %8s %8s" % ("skill", "routed", "wrong"))
    for k, (a, b, c, d) in sorted(stats.items()):
        print("%-24s %4d/%-3d %4d/%-3d" % (k, a, b, c, d))
finally:
    shutil.rmtree(tmp, ignore_errors=True)
