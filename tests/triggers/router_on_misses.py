"""Feed the prompts a trigger run missed (outcome FN) to the installed skill
router and print what it injects. Usage: python3 router_on_misses.py results_X.tsv"""
import csv, json, os, subprocess, sys

ROUTER = os.path.expanduser("~/.claude/hooks/guard/skill_router.py")
rows = [r for r in csv.DictReader(open(sys.argv[1]), delimiter="\t") if r["outcome"] == "FN"]
for i, r in enumerate(rows):
    payload = {"prompt": r["prompt"], "session_id": "router-test-%d" % i,
               "hook_event_name": "UserPromptSubmit"}
    out = subprocess.run(["python3", ROUTER], input=json.dumps(payload),
                         capture_output=True, text=True).stdout
    print("%-20s | %s" % (r["skill"], r["prompt"][:90]))
    print("    router: %s" % (out.strip()[:200] or "(nothing)"))
