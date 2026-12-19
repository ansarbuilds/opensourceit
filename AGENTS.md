# AGENTS.md

Instructions for AI coding agents (Antigravity, Codex, Cursor, Gemini CLI,
Claude Code and others) working in this repository.

## If the user asks you to make an open-source version of an app

Follow the skill in [skills/opensourceit/SKILL.md](skills/opensourceit/SKILL.md),
phase by phase. Read each reference file it points to when you reach that
phase. Run the helper with `python3 skills/opensourceit/scripts/osi.py --help`.

## If you are changing this repository

- The skill is `skills/opensourceit/`. Keep `SKILL.md` under 500 lines and its
  frontmatter valid for the Agent Skills spec (agentskills.io): `name` must
  match the folder, `description` at most 1024 characters.
- Detailed guidance belongs in `references/`, fill-in files in `templates/`,
  code in `scripts/`. Keep references one level deep from SKILL.md.
- `scripts/osi.py` must stay standard-library Python 3.10+ with no packages.
- Run the tests before committing: `python3 -m unittest discover -s tests -v`.
- `examples/` holds worked runs. They are records of a run on a date; don't
  "update" their findings without re-running the phase.
- Never add the target app's code, assets or text to an example.
- Writing style: plain words, short sentences, no em dashes.
