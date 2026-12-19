# opensourceit

**An agent skill that turns "I wish this app were open source" into a real
open-source project.**

Point your AI coding agent at any app, and opensourceit walks it through a
careful, clean-room process: check whether an open-source alternative already
exists, study the app from public information only, write a functional spec in
its own words, assemble the rebuild from open-source parts with licence checks,
plan the architecture, build and test it in slices, and get the repository ready
for other people to use and contribute to.

It works in Claude Code, Google Antigravity, and any agent that reads the
[Agent Skills](https://agentskills.io) format or an `AGENTS.md` file.

> It rebuilds **what an app does**, never **what it owns**. No code, text,
> images, icons, fonts, names or branding are taken from the original.

## Why another "clone" skill?

There are good app-cloning skills already. They aim at a product you own and
sell. opensourceit aims at a project everyone can own.

| | Typical clone skill | opensourceit |
| --- | --- | --- |
| First question | How do I copy this? | Does an open-source version already exist? Should I use or contribute to it instead? |
| Parts | Whatever stack gets you there | Open-source building blocks first, each with its licence recorded and checked |
| Output | A rebranded product to launch | A repository with a licence, contributor guide, provenance log and good first issues |
| Privacy defaults | Up to you | Local-first, bring your own model or key, no telemetry |
| Legal record | A rebrand sweep | A clean-room log of every source, a spec as the wall between research and build, a licence check, a release checklist |

The research behind this, done in December 2026:

- [Replica](https://github.com/Jakeschincariol/replica-skill) (MIT): eleven Claude skills from recon to deploy, with a strong focus on selling the clone.
- [Remaster](https://github.com/thenavidm/remaster) (Apache-2.0): one skill plus a Node CLI that measures a site's design and gates the rebuild.
- [BAMA](https://github.com/daveebbelaar/bama) (MIT): skills for researching, cloning and building native macOS apps.
- [ai-app-cloner](https://github.com/Birkenpapier/ai-app-cloner) (MIT): screenshots to an Expo app.

All of them help rebuild an app. None starts with prior art, composes from
open-source parts with licence compatibility checks, or treats "ready for an
open-source community" as the finish line. That's the gap opensourceit fills.

## How it works

Nine phases. Each one writes a file into an `opensourceit/` folder in your
project and ends at a gate the agent has to pass before moving on.

```
0 intake -> 1 prior art -> 2 recon -> 3 spec -> 4 building blocks
  -> 5 architecture -> 6 build + test -> 7 identity -> 8 release
```

| Phase | What happens | File |
| --- | --- | --- |
| 0 Intake | Target, scope, platform, mode | `osi.json` |
| 1 Prior art | Searches GitHub and curated lists; scores candidates; decides use, contribute, fork or build | `PRIOR_ART.md` |
| 2 Recon | Studies the app from public docs, pages, reviews and videos; logs every source | `RECON.md`, `CLEANROOM_LOG.md` |
| 3 Spec | Functional spec and feature matrix in its own words, plus the open-source angle | `SPEC.md`, `features.csv` |
| 4 Building blocks | Maps each feature to open-source components; checks licences | `BUILDING_BLOCKS.md` |
| 5 Architecture | Components, data flow, provider interface, safety model, build order | `ARCHITECTURE.md` |
| 6 Build + test | Walking skeleton, then one tested slice per must-have feature | your code |
| 7 Identity | An original name and look, with the checks to run | |
| 8 Release | Licence, README, CONTRIBUTING, Code of Conduct, SECURITY, CI, issue drafts, legal checklist | `LEGAL_CHECKLIST.md` |

Modes: `full` (0 to 8), `plan` (0 to 5), `contribute` (when prior art finds a
project worth joining), `feature` (one feature into an app you already have).

The build phases work from the spec alone, in a fresh session where the agent
supports it. That separation between the research side and the build side is
the classic clean-room method, and the log makes it auditable.

## Install

### Claude Code

As a plugin:

```
/plugin marketplace add ansarbuilds/opensourceit
/plugin install opensourceit@opensourceit
```

Or copy the skill folder:

```bash
git clone https://github.com/ansarbuilds/opensourceit.git
sh opensourceit/scripts/install.sh claude          # ~/.claude/skills/opensourceit
```

For one project only, copy `skills/opensourceit` into that project's
`.claude/skills/`.

### Google Antigravity

Antigravity reads Agent Skills from `.agents/skills/` in your workspace, or
globally from `~/.gemini/config/skills/`.

```bash
sh opensourceit/scripts/install.sh antigravity     # ~/.gemini/config/skills/opensourceit
# or, per workspace:
mkdir -p .agents/skills && cp -R opensourceit/skills/opensourceit .agents/skills/
```

### Other agents (Codex, Gemini CLI, Cursor, OpenCode, ...)

Many agents read the shared `~/.agents/skills/` folder; check your agent's docs.

```bash
sh opensourceit/scripts/install.sh agents          # ~/.agents/skills/opensourceit
```

If your agent reads `AGENTS.md` but not skills, add this line to your
project's `AGENTS.md`:

```
When asked for an open-source version of an app, follow ~/.agents/skills/opensourceit/SKILL.md phase by phase.
```

No agent at all? Paste `skills/opensourceit/SKILL.md` at the start of a chat.
You lose the helper script, but the method works.

`sh scripts/install.sh` with no argument installs to all three global locations.
Start a new agent session afterwards.

## Use it

Ask in plain words:

- "Make an open-source version of Skydive for my Mac."
- "Is there an open-source alternative to Notion's database view? If not, plan one."
- "Plan an open-source rebuild of this app so contributors can pick it up: <url>"
- "Add an open-source take on Linear's command menu to my app."

## The helper script

`skills/opensourceit/scripts/osi.py` is standard-library Python 3.10+. Nothing to install.

```bash
osi.py init "Target" --url https://target.example     # create opensourceit/ from templates
osi.py prior-art "voice agent that controls a Mac"    # search GitHub (uses gh or GITHUB_TOKEN)
osi.py licenses opensourceit/BUILDING_BLOCKS.md       # licence compatibility check
osi.py licenses --scan . --project Apache-2.0         # also check installed node and Python packages
osi.py sweep .                                        # find the target's name or domain in your code
osi.py parity opensourceit/features.csv               # how much of the spec is done
osi.py gate .                                         # release-readiness check
```

## Worked example

[`examples/skydive/`](examples/skydive/) is a full `plan`-mode run on OpenAI
Skydive (the voice agent in the ChatGPT Mac app, launched 14 December 2026),
done on 19 December 2026. The most useful result came from phase 1: within
five days, at least two mature, MIT-licensed open-source alternatives existed,
so the skill's recommendation was "use or contribute", not "build". The spec,
building blocks and architecture are still there, as a checklist for comparing
those projects and a source of contribution ideas.

## Repository layout

```
skills/opensourceit/
  SKILL.md            the skill: phases, gates, rules
  references/         detailed guides, read phase by phase
  templates/          the files each phase fills in
  scripts/osi.py      helper script
examples/skydive/     worked example
tests/                tests for the script and the skill's structure
scripts/install.sh    installer for Claude Code, Antigravity and ~/.agents
AGENTS.md, CLAUDE.md  instructions for agents working in this repo
.claude-plugin/       Claude Code plugin manifest
```

## Fine print

- **Not legal advice.** The skill explains the clean-room line, records
  provenance and flags questions for a lawyer. If money, a company or a public
  launch depends on it, talk to one where you live.
- **Public information only.** Public pages and your own account, within their
  terms. No decompiling, no network sniffing, no getting past logins,
  paywalls, DRM or bot checks.
- **Clean-room protects against copyright claims, not patents.** The legal
  checklist asks about patents for unusual core features.
- **You decide what goes public.** The skill prepares a release; making a repo
  public, publishing a package or posting a launch waits for your yes.

## Contributing

New worked examples are the most useful contribution. See
[CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE) © 2026 Mohamed Ansar
