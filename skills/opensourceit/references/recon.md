# Phase 2: Recon

Goal: understand what the target does, from the outside, well enough to write
a functional spec. Read [clean-room.md](clean-room.md) first.

## Order of sources

1. Official announcement or launch post, and the product page.
2. Help centre and docs: these list features, limits and settings precisely.
3. Pricing and availability: who can use it, where, on which platforms, and
   what it costs. This is where the open-source angle usually comes from.
4. Release notes and changelog: what changed and what is new.
5. Public API or SDK reference, if any.
6. Independent coverage: reviews, press, IT/security write-ups (these often
   list permissions and risks the vendor leaves out).
7. Public user feedback: reviews, forums, Reddit, HN. What do people want that
   it doesn't do?
8. Public demo videos: watch for states, timings and edge cases.
9. The user's own hands-on use, if they have an account, with them present.

Stop when new sources stop adding features. For a small app that is often six
to ten sources.

## What to capture in RECON.md

Write in your own words. Short quotes are fine only when marked as quotes and
logged; keep them to a phrase.

- **One-paragraph summary**: what it is, who it is for.
- **Capabilities**: a flat list, one line each.
- **Flows**: the main things a user does, step by step, including how it starts
  and how it stops or is interrupted.
- **States**: empty, loading, working, waiting for confirmation, error, offline.
- **Platform integration**: OS permissions, APIs it must be using (as an
  inference, marked as such), background behaviour, shortcuts.
- **Inputs and outputs**: voice, text, files, screen, network.
- **Safety and privacy model**: what it confirms, what it stores, what it sends.
- **Limits**: speed, quotas, regions, plans, platforms, models.
- **Gaps and complaints**: what users or reviewers say is missing or wrong.
- **Unknowns**: what the public sources don't say. Don't fill these with guesses.

## Logging

Every source gets a row in CLEANROOM_LOG.md: date, URL, type, what you took
from it (facts, never wording). If you mark something as an inference, say
what it was inferred from.
