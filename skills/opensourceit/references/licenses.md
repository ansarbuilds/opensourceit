# Licences

Not legal advice. This is the working knowledge needed to avoid obvious
mistakes; when in doubt, ask the user to check with a lawyer.

## Picking the project's licence

| Goal | Licence |
| --- | --- |
| Most people and companies can use it, simplest | MIT |
| Same, plus an explicit patent grant | Apache-2.0 (default for anything with real users) |
| Changes to the files must stay open, app can be combined freely | MPL-2.0 |
| Any distributed derivative must stay open | GPL-3.0-or-later |
| Same, and also for network services (self-hosted SaaS alternatives) | AGPL-3.0-or-later |

Ask the user if they have a preference. If not, suggest Apache-2.0 for apps,
MIT for small tools and skills.

## Compatibility at a glance

"OK" means a dependency under the row licence can generally be used in a
project under the column licence. It is a simplification: how the code is
linked, bundled or distributed matters.

| Dependency \ Project | MIT | Apache-2.0 | MPL-2.0 | GPL-3.0 | AGPL-3.0 |
| --- | --- | --- | --- | --- | --- |
| MIT, BSD, ISC, Zlib, 0BSD, Unlicense | OK | OK | OK | OK | OK |
| Apache-2.0 | OK | OK | OK | OK | OK |
| MPL-2.0 | OK (keep MPL files MPL) | OK (same) | OK | OK | OK |
| LGPL-2.1/3.0 | Dynamic link only | Dynamic link only | Dynamic link only | OK | OK |
| GPL-2.0-only | No | No | No | No (GPL-2.0-only is not GPL-3 compatible) | No |
| GPL-2.0-or-later | No | No | No | OK | OK |
| GPL-3.0 | No | No | No | OK | OK |
| AGPL-3.0 | No | No | No | OK (GPL-3.0 sec. 13; AGPL terms apply) | OK |
| No licence | No | No | No | No | No |
| Source-available (BSL, SSPL, Elastic, Commons Clause) | No | No | No | No | No |

Model weights and datasets have their own licences. A permissive code licence
says nothing about the weights it downloads. Record weights as their own row.

## What to ship

- `LICENSE` with the full licence text and the copyright holder.
- `THIRD_PARTY_NOTICES` (or NOTICE for Apache-2.0 projects) listing bundled
  dependencies and their licences when you redistribute them.
- Keep every upstream copyright header you vendor or fork.
