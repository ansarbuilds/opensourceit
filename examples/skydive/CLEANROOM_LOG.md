# Clean-room log: Skydive

Provenance record. One row per source read during recon. Facts only, in our
own words.

| # | Date | Source (URL) | Type | What we took from it (facts) | Read by |
| --- | --- | --- | --- | --- | --- |
| S1 | 2026-12-19 | https://openai.com/index/meet-skydive/ | Vendor announcement | How sessions start; voice and text input, switchable; can start before the instruction ends; transparent overlay with drawings and text; live desktop video instead of screenshots; click, type, navigate; stop button, double Escape, shortcut; user input takes priority; review pause before sends and permanent deletes; adjustable cursor speed; real-time safety checks; data retention statement; vendor speed claims; plans and regions; usage limits | recon session |
| S2 | 2026-12-19 | https://9to5mac.com/2026/12/14/openai-launches-skydive-a-new-way-to-control-your-mac-by-voice-with-chatgpt/ | Press | Launch date 14 Dec 2026; part of the ChatGPT Mac app; starts from an icon by the profile; live feed of the whole desktop; can circle the control to use; model named at launch; separate from Codex background computer use | recon session |
| S3 | 2026-12-19 | https://www.techrepublic.com/article/news-openai-skydive-chatgpt-mac-voice-control/ | Press, IT view | Needs screen recording permission, a separate permission for clicking and typing, and the microphone only for voice; a shortcut to switch to typing; moving the mouse can pause it but some actions may continue; whole-screen visibility risk on work Macs; no admin controls described; Windows planned | recon session |
| S4 | 2026-12-19 | https://www.macstories.net/news/sky-acquired-by-openai/ | Press, background | OpenAI bought Software Applications Incorporated, maker of the Sky Mac assistant, in Oct 2025; plans to integrate Sky's capabilities | recon session |
| S5 | 2026-12-19 | https://www.macstories.net/stories/sky-for-mac-preview/ | Press, background | Sky (2025 preview): floating window on a hotkey, reads any window's contents, custom tools from Shortcuts, shell scripts, AppleScript and prompts, confirmations for system-app actions. Background only: no source says Skydive reuses Sky | recon session |
| S6 | 2026-12-19 | https://mjtsai.com/blog/2025/06/03/sky-preview/ | Commentary, background | Users' privacy concerns about sending screen contents to a cloud model; scepticism about non-deterministic automation | recon session |
| S7 | 2026-12-19 | GitHub search results listed in PRIOR_ART.md | Prior art | What open alternatives exist, their licences and approaches (not used as a spec source) | recon session |

## Separation

- Recon side (phase 2): this session, reading S1 to S7.
- Build side (phases 4 to 6): in a real run, a fresh session given only SPEC.md
  and features.csv. In this worked example the same session wrote phases 4 and
  5 for demonstration; no code was written.

## Things deliberately not done

- No download, install, decompiling or inspection of the ChatGPT app or its bundle.
- No capture of its network traffic.
- No use of any account. Nothing behind a login was read.
- Open alternatives' code was not read for the spec; only their READMEs, for prior art.
