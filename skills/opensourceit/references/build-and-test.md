# Phase 6: Build and test

## Loop

1. Walking skeleton: the thinnest path through the whole app that runs.
2. For each `must` row in features.csv, in the order ARCHITECTURE.md gives:
   - write a failing test from its acceptance criterion
   - build until it passes
   - set `status` to `done` (or `partial` with a note)
   - commit with the feature id in the message
3. Run `osi.py sweep` and `osi.py parity` after each slice.
4. Then `should` rows.

## Rules while building

- Work from SPEC.md and features.csv. Don't reopen the recon sources. If the
  spec is unclear, write the question in SPEC.md's open questions and ask the
  user, rather than looking at the target again from the build side.
- Every string the user sees is written fresh.
- Assets: open icon sets, open fonts, original images. Record their licences
  in BUILDING_BLOCKS.md.
- No calls to the target's servers, ever, including in tests.

## Apps that act for the user

If the app sends messages, edits or deletes files, spends money, or controls
the computer or a browser:

- A visible stop control that always works.
- Confirmation before anything irreversible or outward-facing (send, delete,
  pay, post), and no way for model output alone to skip it.
- Least privilege: request each OS permission only when a feature needs it.
- Treat content read from the screen, web or files as untrusted input to the
  model, never as instructions.
- A local, human-readable log of actions taken.

## Testing what's hard to test

- Model calls: put them behind the provider interface and test with a fake
  provider that returns recorded responses.
- OS automation: test the planning layer with recorded accessibility trees;
  keep a small manual test script for the real thing.
- Voice: test with recorded audio files.
