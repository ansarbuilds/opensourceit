# Legal and release checklist

Status for this worked example: `plan` mode, so only the clean-room items that
apply up to phase 5 are ticked. The rest stay open until a build exists.

Not legal advice. Tick each item or write why it doesn't apply.

## Clean room
- [x] Every recon source is public or the user's own account, and is logged in CLEANROOM_LOG.md
- [x] No decompiling, bundle/binary reading, network capture, or bypassing of logins, paywalls, DRM or bot checks
- [ ] The build side worked from SPEC.md and features.csv only
- [ ] No code, markup, styles, prompts or strings from the target in the project or its git history
- [ ] No images, icons, sounds, video or fonts from the target
- [ ] `osi.py sweep` is clean (allowed mentions listed in .osi-allow with reasons)

## Identity
- [ ] Project name is original: not the target's name, a pun on it, or "open-<target>"
- [ ] Name checked on GitHub, package registries and domains
- [ ] Trademark search done in software classes (9 and 42) where the user plans to launch
- [ ] Logo, palette and layout are not a look-alike of the target
- [ ] README says the project is independent and not affiliated with the target's maker, if it names the target

## Licences
- [ ] Project licence chosen and LICENSE added
- [ ] `osi.py licenses` passes, or each warning is answered in BUILDING_BLOCKS.md
- [ ] Model weights and datasets have compatible licences for the intended use
- [ ] THIRD_PARTY_NOTICES lists bundled dependencies

## Terms and privacy
- [ ] If the user used their own account during recon, its terms don't forbid building a competing product (or that source was dropped)
- [ ] The app's data handling is documented in the README
- [ ] Actions that send, delete, pay or control the computer ask for confirmation

## Questions for a lawyer (if money, a company or a public launch depends on it)
- [ ] Patents on the target's core feature
- [ ] Comparison or "alternative to X" marketing wording
