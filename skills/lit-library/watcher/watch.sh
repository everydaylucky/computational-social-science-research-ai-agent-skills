#!/bin/bash
#SBATCH --partition=standard
#SBATCH --time=00:30:00
#SBATCH --mem=4G
#SBATCH --cpus-per-task=1
#SBATCH --job-name=lit-watch
#SBATCH --output=lit-watch_%j.log   # set to $LIT_LIBRARY/agent/logs/watch_%j.log
# Literature watcher: every 5 minutes check Zotero for @claude questions and task tags; call Claude only if there is work.
# Stop: touch $LIT_LIBRARY/agent/STOP  (and scancel any pending lit-watch job)
LIT_LIBRARY=${LIT_LIBRARY:-$HOME/literature}
A=$LIT_LIBRARY/agent
LIT=$HOME/.local/bin/lit
export PATH=$HOME/.local/bin:$PATH
INTERVAL=${LIT_WATCH_INTERVAL:-5}
ACCOUNTS="${LIT_ACCOUNTS:-your_slurm_account}"   # accounts to try in order
[ -f $A/STOP ] && { echo "STOP file present, not running"; exit 0; }
echo "$(date '+%F %T') node $(hostname) account ${SLURM_JOB_ACCOUNT}"
# schedule the next run first, so one failure does not end the chain; skip if another watcher is already queued
[ -n "$LIT_WATCH_NOCHAIN" ] && others=1 || others=$(squeue -u $USER -n lit-watch -h -o %i | grep -v "^${SLURM_JOB_ID}$" | wc -l)
if [ "$others" -eq 0 ]; then
  for acct in $ACCOUNTS; do
    if out=$(sbatch --account=$acct --begin=now+${INTERVAL}minutes $A/watch.sh 2>&1); then echo "next: $out on $acct"; break; fi
    echo "submit on $acct failed: $out"
  done
fi
$LIT zotero-pull --no-pdf | tail -1
$LIT zotero-annotations | tail -1
$LIT zotero-tasks | tail -1
$LIT classify-export --limit 30 --name new | tail -1
open_q=$(grep -c '^- \[ \]' $LIT_LIBRARY/inbox.md 2>/dev/null || true)
untagged=$(($(wc -l < $A/new_in.tsv) - 1))
tasks=$(($(wc -l < $LIT_LIBRARY/agent/tasks.tsv) - 1))
echo "open questions ${open_q:-0}, tasks $tasks, untagged papers $untagged"
if [ "${open_q:-0}" -gt 0 ] || [ "$tasks" -gt 0 ] || [ "$untagged" -gt 0 ]; then
  cd $LIT_LIBRARY
  timeout 25m claude -p "$(cat $A/prompt.md)" --model sonnet --max-turns 80 \
    --permission-mode acceptEdits \
    --allowedTools "Read" "Write" "Edit" "Glob" "Grep" "Bash(lit:*)" "Bash(lit *)" "Bash($HOME/.local/bin/lit:*)" "Bash(grep:*)" "Bash(ls:*)" "Bash(sed:*)" "Bash(head:*)" "Bash(wc:*)" \
    2>&1 | tail -20
fi
echo "$(date '+%F %T') done"
