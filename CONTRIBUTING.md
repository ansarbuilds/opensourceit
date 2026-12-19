# Contributing to opensourceit

Thanks for helping. This project is a skill: instructions, templates and a
small script that AI coding agents follow. Most useful contributions are
improvements to that method, tested on a real app.

## Good first contributions

- **A worked example.** Run the skill (at least `plan` mode) on an app that
  isn't in `examples/` yet and add the `opensourceit/` folder it produced
  under `examples/<app>/`, with a short README. Different kinds of app teach
  the method different things: a web SaaS, a mobile app, a CLI, a game-like app.
- **Building-block entries.** Add well-maintained open-source components to
  `skills/opensourceit/references/building-blocks.md`, with their licence.
- **Harness notes.** Tested install steps for an agent the README doesn't
  cover yet.
- **Helper script.** New checks in `osi.py`, with tests.

## Setup

```bash
git clone https://github.com/ansarbuilds/opensourceit.git
cd opensourceit
python3 -m unittest discover -s tests -v
```

Python 3.10 or newer. No packages to install.

To try your changes in an agent, install from your clone:

```bash
sh scripts/install.sh project /path/to/a/test/project
```

## Rules

- Keep `SKILL.md` short and the frontmatter valid (the tests check it).
- `osi.py` stays standard-library only.
- Examples follow the clean-room rules they teach: facts in your own words,
  every source logged, nothing copied from the target.
- Don't add legal claims you can't source. Say "not legal advice" where it matters.
- One topic per pull request. Describe what changed and how you tested it.

## Reporting problems

Open an issue with the agent you used, the app you pointed it at, the phase
where it went wrong, and what it did. For security issues, see SECURITY.md.

By contributing, you agree that your contributions are licensed under the MIT
licence in LICENSE, and you follow the Code of Conduct.
