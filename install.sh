#!/usr/bin/env bash
# Install the skills and agents of this repository into Claude Code.
#   ./install.sh --user                 install into ~/.claude
#   ./install.sh --project <dir>        install into <dir>/.claude
#   --dry-run   show what would be copied
#   --force     replace existing items with the same name (a timestamped backup is kept)
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
dest=""; dry=0; force=0
while [ $# -gt 0 ]; do
  case "$1" in
    --user) dest="$HOME/.claude" ;;
    --project) shift; dest="$1/.claude" ;;
    --dry-run) dry=1 ;;
    --force) force=1 ;;
    -h|--help) sed -n '2,7p' "$0"; exit 0 ;;
    *) echo "unknown option $1"; exit 1 ;;
  esac
  shift
done
[ -n "$dest" ] || { sed -n '2,7p' "$0"; exit 1; }
stamp="$(date +%Y%m%d-%H%M)"

install_item() {  # $1 source, $2 target
  local src="$1" tgt="$2"
  if [ -e "$tgt" ]; then
    if [ "$force" -eq 0 ]; then echo "skip (exists): $tgt"; return; fi
    echo "replace: $tgt (backup ${tgt}_backup_$stamp)"
    [ "$dry" -eq 1 ] || mv "$tgt" "${tgt}_backup_$stamp"
  else
    echo "add: $tgt"
  fi
  [ "$dry" -eq 1 ] || cp -r "$src" "$tgt"
}

[ "$dry" -eq 1 ] || mkdir -p "$dest/skills" "$dest/agents"
for d in "$here"/skills/*/; do
  name="$(basename "$d")"; install_item "${d%/}" "$dest/skills/$name"
done
for f in "$here"/agents/*.md; do
  install_item "$f" "$dest/agents/$(basename "$f")"
done
echo "done. Templates stay in $here/templates; copy templates/project_profile.md into your project."
