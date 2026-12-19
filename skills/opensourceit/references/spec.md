# Phase 3: Spec

SPEC.md is the wall between the recon side and the build side. Someone who has
never seen the target should be able to build from it.

## SPEC.md outline

1. **Problem and users**: who it is for and what they are trying to get done.
2. **Open-source angle**: why the open version is worth having. Take it from
   RECON.md's limits, price and gaps. Typical angles: runs locally, bring your
   own model or key, no account, no telemetry, works offline, available where
   the original is not (other OS, other regions), cheaper, extensible, auditable.
3. **Features**: grouped, each with an id that matches features.csv (F01, F02...).
4. **Flows**: numbered steps for each main flow, in neutral words.
5. **States and errors** for each flow.
6. **Non-functional needs**: latency targets, privacy, security, accessibility,
   resource use, supported platforms.
7. **Out of scope**: the `skip` rows and why.
8. **Open questions**: things recon could not answer. Decide them, or leave
   them for the user, but don't pretend to know.

## features.csv

Columns: `id,feature,priority,acceptance,status,notes`

- `priority`: `must`, `should`, `could`, `skip`.
- `acceptance`: one testable sentence. "Given..., when..., then..." works well.
- `status`: `todo`, `partial`, `done`, `skip`.
- `skip` rows still need a reason in `notes`.

Keep `must` tight: the smallest set that makes the app genuinely useful for the
same job. Five to twelve `must` rows is typical for a focused app.

## Writing rules

- Describe behaviour, not the target's UI text. "A button to stop the current
  task" not the target's label for it.
- No screenshots of the target in SPEC.md. Describe layouts in words or draw
  your own wireframes.
- Don't name the target's internal components. Name your own.
