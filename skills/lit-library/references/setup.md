# Setup

Steps 1, 2 and 4 are needed. Step 3 is optional. Step 5 is only for people who already run jobs on a university computing cluster that uses Slurm, and everyone else can skip it.

Two terms are used below. An API key is a password-like code that lets a program read and change your Zotero library on your behalf. WebDAV is a standard way to store files on a web server, which Zotero can use for PDFs instead of its own storage.

## 1. Install the command

Run `./install.sh --user` from the repository folder first (see the main README). It copies this skill to `~/.claude/skills/lit-library`, which the commands below use.

The script needs Python 3.10 or newer and three packages.

```bash
python3 -m venv ~/.venvs/lit
~/.venvs/lit/bin/pip install -r ~/.claude/skills/lit-library/scripts/requirements.txt
mkdir -p ~/.local/bin
printf '#!/bin/bash\nexec ~/.venvs/lit/bin/python ~/.claude/skills/lit-library/scripts/lit.py "$@"\n' > ~/.local/bin/lit
chmod +x ~/.local/bin/lit
```

## 2. Settings and keys

`~/.config/lit-library/config.env` (optional):

```
LIT_LIBRARY=~/literature
LIT_SECRETS_FILE=~/.config/lit-library/.env
LIT_WEBDAV_URL=https://app.koofr.net/dav/Koofr/zotero
```

The secrets file (make it readable only by you with `chmod 600`) may hold these lines. The script reads only these names, so the file can also hold other keys.

```
ZOTERO_API_KEY=...        # zotero.org/settings/keys, with library and write access
ZOTERO_LIBRARY_ID=...     # shown on the same page as "Your user ID for use in API calls"
OPENALEX_API_KEY=...      # optional, free at openalex.org/settings/api
WEBDAV_USER=...           # the WebDAV login, for Koofr the account email
WEBDAV_PASSWORD=...       # for Koofr an app password, not the account password
```

Then run `lit status` once. It creates the library folders.

## 3. Zotero MCP server (optional)

An MCP server is a small program that gives Claude Code extra tools. The `zotero-mcp-server` package lets Claude Code search your Zotero library directly during a conversation. The library commands above work without it. To add it, you can ask Claude Code to "install zotero-mcp-server in its own Python environment and register it for my user in Web API mode, reading the key from my secrets file". The commands it will run are below.

```bash
python3 -m venv ~/.venvs/zotero-mcp && ~/.venvs/zotero-mcp/bin/pip install zotero-mcp-server
cat > ~/.local/bin/zotero-mcp-run <<'EOF'
#!/bin/bash
set -a; . ~/.config/lit-library/.env; set +a
export ZOTERO_LOCAL=false
exec ~/.venvs/zotero-mcp/bin/zotero-mcp serve
EOF
chmod +x ~/.local/bin/zotero-mcp-run
claude mcp add zotero -s user -- ~/.local/bin/zotero-mcp-run
```

## 4. First sync

First copy `templates/note.md`, `templates/summary_zh.md` and `templates/vocab.example.md` into the library as `notes/_TEMPLATE.md`, `notes/_TEMPLATE_zh.md` and `vocab.md`, and edit the tag list in `vocab.md` to fit your field. Then run these commands.

```bash
lit zotero-pull --no-pdf        # copy Zotero entries into the catalog
lit zotero-annotations --full   # copy your existing highlights and notes
lit classify-export             # list papers without topic tags, for Claude to tag from vocab.md
```

## 5. Background watcher (optional, needs a Slurm cluster)

1. Copy `watcher/watch.sh` and `watcher/prompt.md` into `$LIT_LIBRARY/agent/`.
2. In `watch.sh`, set `LIT_LIBRARY`, the log path in the `#SBATCH --output` line, and `ACCOUNTS` (Slurm accounts to try in order).
3. Test one run without scheduling the next: `sbatch --wait --export=ALL,LIT_WATCH_NOCHAIN=1 --account=<account> watch.sh`.
4. Start it: `sbatch --account=<account> watch.sh`. Each run schedules the next one.
5. Stop it: `touch $LIT_LIBRARY/agent/STOP`, then cancel any waiting `lit-watch` job with `scancel`.

A run with nothing to do takes a few seconds of one CPU. Claude is called only when there is a question or a task.

## 6. A guide inside Zotero (optional)

`templates/zotero_guide_zh.example.md` is a guide in Chinese for the person who reads in Zotero. It explains the folders, the tags, the highlight colors and how to ask `@claude`. Translate or edit it, create a folder named `000 README` in Zotero (the name sorts it to the top of the folder list), and paste the guide into a standalone note in that folder.
