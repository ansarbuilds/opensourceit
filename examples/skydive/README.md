# Worked example: OpenAI Skydive

The opensourceit skill run on OpenAI's Skydive (a voice-and-text agent in the
ChatGPT Mac app that watches the screen and clicks and types for you), on
2026-12-19, five days after it launched. Mode: `plan` (phases 0 to 5). No code
was written and nothing of the target's was copied.

## What each phase produced

| Phase | File | Result |
| --- | --- | --- |
| 0 Intake | `osi.json`, top of `PRIOR_ART.md` | Target, scope, mode, sweep terms |
| 1 Prior art | [PRIOR_ART.md](PRIOR_ART.md) | 11 candidates scored. Two (Freefall, Opensky) score 10 of 10. **Decision: use or contribute, not build** |
| 2 Recon | [RECON.md](RECON.md), [CLEANROOM_LOG.md](CLEANROOM_LOG.md) | 7 logged public sources; capabilities, flows, states, permissions, privacy model, limits, unknowns |
| 3 Spec | [SPEC.md](SPEC.md), [features.csv](features.csv) | 25 features (13 must, 5 should, 7 could) plus 3 skipped on purpose; open-source angle from the recon's limits |
| 4 Building blocks | [BUILDING_BLOCKS.md](BUILDING_BLOCKS.md) | 17 components, mostly macOS platform APIs plus MIT libraries; licence check passes with 2 answered warnings |
| 5 Architecture | [ARCHITECTURE.md](ARCHITECTURE.md) | Components, data flow, provider interface, safety guard, build order from a walking skeleton |
| Legal | [LEGAL_CHECKLIST.md](LEGAL_CHECKLIST.md) | Clean-room items for phases 0 to 5 ticked; release items open, as expected in `plan` mode |

## What the run shows

- **Prior art changes the answer.** The most valuable output here is phase 1:
  open-source alternatives appeared within days, and at least two are mature
  enough that building a new one isn't the best use of anyone's time.
- **The spec is still useful.** features.csv works as a checklist to compare
  Freefall, Opensky and the others, and its unmet rows are contribution ideas.
- **Naming discipline matters.** Several alternatives reuse the target's name.
  Phase 7 of this skill would reject those names.

## Reproduce it

```bash
python3 ../../skills/opensourceit/scripts/osi.py parity features.csv
python3 ../../skills/opensourceit/scripts/osi.py licenses BUILDING_BLOCKS.md
python3 ../../skills/opensourceit/scripts/osi.py prior-art "skydive alternative" --sort stars
```

Search results and star counts will have moved on since 2026-12-19.
