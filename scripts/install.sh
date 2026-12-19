#!/bin/sh
# Install the opensourceit skill for one or more AI coding agents.
#
#   sh scripts/install.sh                 # all known global locations
#   sh scripts/install.sh claude          # ~/.claude/skills
#   sh scripts/install.sh antigravity     # ~/.gemini/config/skills
#   sh scripts/install.sh agents          # ~/.agents/skills (shared by several agents)
#   sh scripts/install.sh project DIR     # DIR/.claude/skills and DIR/.agents/skills
#
# It copies skills/opensourceit into each location. Re-run to update.
set -eu

here=$(cd "$(dirname "$0")/.." && pwd)
src="$here/skills/opensourceit"
[ -f "$src/SKILL.md" ] || { echo "Can't find $src/SKILL.md" >&2; exit 1; }

copy_to() {
  dest="$1/opensourceit"
  mkdir -p "$1"
  rm -rf "$dest"
  cp -R "$src" "$dest"
  echo "Installed to $dest"
}

target="${1:-all}"
case "$target" in
  claude)      copy_to "$HOME/.claude/skills" ;;
  antigravity) copy_to "$HOME/.gemini/config/skills" ;;
  agents)      copy_to "$HOME/.agents/skills" ;;
  project)
    dir="${2:?usage: install.sh project DIR}"
    copy_to "$dir/.claude/skills"
    copy_to "$dir/.agents/skills" ;;
  all)
    copy_to "$HOME/.claude/skills"
    copy_to "$HOME/.gemini/config/skills"
    copy_to "$HOME/.agents/skills" ;;
  *) echo "Unknown target: $target (claude, antigravity, agents, project DIR, all)" >&2; exit 1 ;;
esac
echo "Start a new agent session to pick it up."
