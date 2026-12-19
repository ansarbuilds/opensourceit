# Phase 1: Prior art

Before building anything, find out whether the open-source world already has
it. Three outcomes are common, and the first two are wins:

1. A mature project already does it. The user gets it today.
2. A healthy project does most of it. One good pull request beats a new repo.
3. Nothing fits. Now a new project has a reason to exist, and you can say why.

## Where to search

Search in this order and log what you checked in PRIOR_ART.md, even when it
finds nothing.

| Source | How |
| --- | --- |
| GitHub search | `osi.py prior-art "<plain description>"`, then again with "<target> alternative", "open source <target>", and the target's category words |
| GitHub topics | `topic:self-hosted`, `topic:<category>`, `topic:<target>-alternative` |
| awesome-selfhosted | github.com/awesome-selfhosted/awesome-selfhosted (by category) |
| OpenAlternative | openalternative.co, "alternatives to <target>" pages |
| AlternativeTo | alternativeto.net with the open-source licence filter |
| Category awesome lists | "awesome-<category>" repos on GitHub |
| Package registries | npm, PyPI, crates.io, Homebrew, F-Droid, Flathub for the category |
| Hacker News / Reddit | "Show HN" posts and threads asking for alternatives |

Search with what the app **does**, not only its name: "voice agent that
controls a Mac", not just "Skydive". A project that does the job but never
mentions the target is common and easy to miss.

New targets get clones fast. Sort by recently updated as well as by stars.

## How to score a candidate

Score each 0 to 2 and keep the notes short.

| Criterion | 0 | 1 | 2 |
| --- | --- | --- | --- |
| Fit | different job | some `must` features | most `must` features |
| Licence | none or source-available | copyleft that may limit the user's use | OSI-approved and fits the user's goal |
| Activity | no commits in 12 months | commits in last 12 months | commits in last 3 months, releases |
| Community | one person, no issues answered | a few contributors | several maintainers, issues answered |
| Openness | needs a proprietary service to work | optional proprietary service | runs fully on open parts |

A repo with no licence is **not** open source: nobody may legally reuse it.
"Source available" licences (BSL, SSPL, Commons Clause, Elastic License, most
"fair source") are not OSI-approved. Say so plainly in the table.

## Deciding

- **use**: top candidate scores 8 or more and covers the user's need. Tell them.
- **contribute**: a candidate scores 6 or more and is missing a few of the
  user's `must` features. Plan the pull requests.
- **fork**: a good fit, but abandoned (activity 0) or heading somewhere else.
  Only with an OSI licence, and keep its copyright notices.
- **build**: nothing reaches 6, or the user's angle is different enough that it
  wouldn't belong upstream (different platform, local-only, different licence,
  different audience). Write the angle in one sentence.

When the decision is `use` or `contribute`, ask the user before building.
They may still want their own project (to learn, or for a portfolio), and
that is their call, but they should make it knowing what exists.
