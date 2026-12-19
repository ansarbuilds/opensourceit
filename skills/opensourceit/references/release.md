# Phase 8: Release-ready

The goal is a repository a stranger can understand in a minute, run in five,
and contribute to in an afternoon.

## Files

| File | What goes in it |
| --- | --- |
| LICENSE | Full licence text, year, holder |
| README.md | What it does (one line), why open (the angle), a screenshot or GIF of your own app, install, quick start, privacy, status and limits, roadmap, credits, "not affiliated with" line if the target is named |
| CONTRIBUTING.md | Dev setup, how to run tests, how to pick an issue, commit and PR rules |
| CODE_OF_CONDUCT.md | Contributor Covenant 2.1 is the usual choice (link or include) |
| SECURITY.md | How to report a vulnerability privately |
| THIRD_PARTY_NOTICES / NOTICE | Bundled dependencies and their licences |
| .github/ISSUE_TEMPLATE/ | Bug report and feature request |
| .github/workflows/ | CI that runs the tests on every PR |
| opensourceit/ | Keep SPEC.md, features.csv, BUILDING_BLOCKS.md, ARCHITECTURE.md and CLEANROOM_LOG.md. They are the project's design record and provenance. RECON.md may stay if it is in your own words |

## Good first issues

Turn each remaining `should` and `could` row into an issue draft: title, the
acceptance criterion, which component it touches, and a hint where to start.
Don't create issues on GitHub without the user's yes; write them to
`opensourceit/ISSUES.md`.

## Before going public

- `osi.py gate .` passes.
- LEGAL_CHECKLIST.md is ticked, and any "ask a lawyer" items are answered.
- The git history holds nothing from the target (a sweep of the working tree
  doesn't see deleted files: if something was ever committed and removed, the
  history needs rewriting before the repo goes public).
- Commit author emails are ones the user is happy to publish (GitHub noreply
  addresses are a good default).
- The user says yes. Making a repo public, publishing to a registry and posting
  a launch are theirs to approve.
