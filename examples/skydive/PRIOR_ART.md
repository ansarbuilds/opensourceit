# Prior art: Skydive

- **Target:** OpenAI Skydive (https://openai.com/index/meet-skydive/)
- **Scope:** the whole feature: a voice-or-text agent that watches the Mac screen and clicks and types for you
- **Mode:** plan (phases 0 to 5), as a worked example of the skill
- **Platform(s):** macOS first; Windows and Linux nice to have
- **Constraints:** none set; the example assumes "works with a local model" matters
- **Date:** 2026-12-19, five days after Skydive launched

## Searches run

| Where | Query | Results checked |
| --- | --- | --- |
| GitHub (osi.py prior-art, by stars) | skydive alternative | 8 |
| GitHub (osi.py prior-art, by stars) | voice computer use agent mac | 8 |
| GitHub (osi.py prior-art, by stars) | macos accessibility agent llm | 8 |
| GitHub (osi.py prior-art, by recent push) | skydive | 10 |
| GitHub search by hand | open source sky alternative mac; mac ai assistant floating window | 12 |
| Curated list found by the search | DU8866-nice/awesome-voice-computer-use (CC0, a list of these projects) | skimmed |

The raw search tables are at the end of this file.

## Candidates

Scored 0 to 2 on fit, licence, activity, community and openness. Star counts on
projects under a week old are a weak signal; pull-request counts and whether
issues get answered say more. READMEs were read for the top eight.

| Project | URL | Licence | Stars | Last push | Fit | Lic | Act | Com | Open | Total | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Freefall | https://github.com/walidboulanouar/freefall | MIT | 31,496 | 2026-12-18 | 2 | 2 | 2 | 2 | 2 | 10 | Voice + screen agent; macOS, Windows and Linux in preview; any model incl. local; about 1,970 PRs in its first days |
| Opensky | https://github.com/saadkamal/opensky | MIT | 5,832 | 2026-12-18 | 2 | 2 | 2 | 2 | 2 | 10 | macOS, Windows, Linux; ChatGPT sign-in, API key, local model or own server; has GOVERNANCE.md and ROADMAP.md; about 320 PRs |
| DeskDive | https://github.com/lymvista/DeskDive | Apache-2.0 / MIT | 3,547 | 2026-12-19 | 2 | 2 | 2 | 1 | 2 | 9 | Single Rust binary; control layer usable by any model or coding agent; ships its own agent skill |
| localdive | https://github.com/EschatiaLabs/localdive | Apache-2.0 | 427 | 2026-12-19 | 2 | 2 | 2 | 1 | 2 | 9 | Fully local by design |
| open-skydive (Valen-Team) | https://github.com/Valen-Team/open-skydive | Apache-2.0 | 397 | 2026-12-19 | 2 | 2 | 2 | 1 | 2 | 9 | Cross-platform; local speech; review each click. Name borrows the target's |
| icode-dive | https://github.com/icodehq/icode-dive | Apache-2.0 | 561 | 2026-12-19 | 1 | 2 | 2 | 1 | 2 | 8 | Voice harness for coding agents rather than a standalone assistant |
| TipTour | https://github.com/milind-soni/tiptour-macos | MIT (GitHub shows custom; LICENSE file is MIT with upstream notice) | 778 | 2026-12-15 | 1 | 2 | 2 | 1 | 2 | 8 | Predates Skydive; finds controls by voice; Apple silicon only |
| SkydiveLocal | https://github.com/JEMINT/skydivelocal | Apache-2.0 | 1 | 2026-12-17 | 2 | 2 | 2 | 0 | 2 | 8 | Accessibility tree first, small local model, benchmark included. Name borrows the target's |
| OpenSkydive (Nexting-ai) | https://github.com/Nexting-ai/open-skydive | MIT | 24 | 2026-12-16 | 1 | 2 | 2 | 0 | 2 | 7 | Voice and input layer for Codex or Claude Code |
| Blink | https://github.com/abhinv98/blink | MIT | 6 | 2026-12-18 | 1 | 2 | 2 | 0 | 1 | 6 | Fast built-in commands with no model; LLM path is Claude only |
| divemakeup | https://github.com/web-casa/divemakeup | not detected | 840 | 2026-12-19 | 2 | 0 | 2 | 1 | 2 | 7 | Licence not detected by GitHub; read it before treating as open source |

## Decision

**Decision:** use, or contribute.

**Why:** within five days of launch, at least two projects score 10: Freefall
and Opensky are MIT-licensed, run on macOS, Windows and Linux, work with local
models or your own API key, and already have hundreds of contributors' pull
requests. A new project would split attention in a crowded space rather than
fill a gap. For someone who wants Skydive's job done without a Pro plan, the
answer today is "install Freefall or Opensky".

**If the user still wants to build:** the spec below doubles as a checklist to
compare the candidates against, and its unchecked rows are contribution ideas.
The worked example continues in `plan` mode for that reason, and so the skill
can be shown end to end.

**Angle (if build):** not recommended. The only gap worth checking is a
Mac-native, accessibility-tree-first agent that runs well on 8 GB Macs with a
small local model, and SkydiveLocal and localdive are already working on it.

**Naming note for phase 7:** several candidates reuse the target's name
("open-skydive", "OpenSkydive", "SkydiveLocal"). This skill's identity rules
would not allow that.

## Raw search results

### GitHub search: `skydive alternative` (2026-12-19, sorted by stars)

| Project | Licence | Stars | Last push | Description |
| --- | --- | --- | --- | --- |
| [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) | MIT | 31496 | 2026-12-18 | The #1 open-source alternative to OpenAI Skydive. Talk, it clicks. Voice + screen agent for macOS that works with any mo |
| [saadkamal/opensky](https://github.com/saadkamal/opensky) | MIT | 5832 | 2026-12-18 | The best open-source alternative to OpenAI Skydive for macOS, Windows and Linux. Control your desktop by voice or text w |
| [lymvista/DeskDive](https://github.com/lymvista/DeskDive) | Apache-2.0 | 3547 | 2026-12-19 | Open-source ~17 MB Rust alternative to OpenAI Skydive for Linux, Windows & macOS. <6 ms capture, DeepSeek / Gemini Live  |
| [web-casa/divemakeup](https://github.com/web-casa/divemakeup) | custom | 840 | 2026-12-19 | Open-source ~30 MB Go alternative to OpenAI Skydive for macOS 14+, Windows & Linux — real-time voice, click-through scre |
| [milind-soni/tiptour-macos](https://github.com/milind-soni/tiptour-macos) | custom | 778 | 2026-12-15 | An open-source alternative to Skydive for macOS. Control your Mac with your voice. Download for Mac: https://github.com/ |
| [icodehq/icode-dive](https://github.com/icodehq/icode-dive) | Apache-2.0 | 561 | 2026-12-19 | Open-source alternative to OpenAI Skydive: voice-first, local-first computer-use harness with agent voice for Claude Cod |
| [EschatiaLabs/localdive](https://github.com/EschatiaLabs/localdive) | Apache-2.0 | 427 | 2026-12-19 | The fully local, free and open source alternative to OpenAI Skydive. Talk to your computer and it does the task: localdi |
| [Valen-Team/open-skydive](https://github.com/Valen-Team/open-skydive) | Apache-2.0 | 397 | 2026-12-19 | Open-source, cross-platform alternative to OpenAI Skydive for macOS, Windows and Linux. Steer and annotate your desktop  |

### GitHub search: `voice computer use agent mac` (2026-12-19, sorted by stars)

| Project | Licence | Stars | Last push | Description |
| --- | --- | --- | --- | --- |
| [szczyglis-dev/py-gpt](https://github.com/szczyglis-dev/py-gpt) | custom | 2064 | 2026-10-06 | Desktop AI Assistant powered by GPT, Gemini, Claude, Grok, Ollama, DeepSeek, Perplexity, and more - chat, agents, tools, |
| [abuzar0013/spacedive](https://github.com/abuzar0013/spacedive) | MIT | 34 | 2026-12-15 | Open-source alternative to OpenAI Skydive: a real-time AI voice agent for macOS. Control your Mac by voice with computer |
| [starixs/SeedDive](https://github.com/starixs/SeedDive) | custom | 25 | 2026-12-16 | SeedDive · 用中文语音控制 Mac。基于 Freefall 的 Mac 语音助手，接入字节豆包 Seed，可看屏幕、指导、预演、点击与输入。对标 OpenAI Skydive。Mandarin voice agent for ma |
| [Nexting-ai/open-skydive](https://github.com/Nexting-ai/open-skydive) | MIT | 24 | 2026-12-16 | Bring Skydive to Any AI Agent. An independent, open-source alternative to OpenAI Skydive for Mac with local OCR, voice c |
| [Piyusinha/open-skydive-alternative](https://github.com/Piyusinha/open-skydive-alternative) | MIT | 15 | 2026-12-18 | Open-source Skydive alternative for Mac: a voice computer-use agent that acts while you speak. Works with ChatGPT, Claud |
| [shreyvaughn/osmodive](https://github.com/shreyvaughn/osmodive) | MIT | 10 | 2026-12-18 | Free, open source alternative to OpenAI Skydive for Mac. Talk and AI clicks, types and scrolls for you: a voice-controll |
| [abhinv98/blink](https://github.com/abhinv98/blink) | MIT | 6 | 2026-12-18 | Open-source computer-use agent for macOS and an alternative to OpenAI Skydive. Control your Mac by voice, run everyday c |
| [itsramananshul/flick](https://github.com/itsramananshul/flick) | MIT | 3 | 2026-12-19 | The #1 open-source alternative to OpenAI Skydive. Say it or type it, and Flick does the clicking and typing in the apps  |

### GitHub search: `macos accessibility agent llm` (2026-12-19, sorted by stars)

| Project | Licence | Stars | Last push | Description |
| --- | --- | --- | --- | --- |
| [browser-use/macos-harness](https://github.com/browser-use/macos-harness) | MIT | 1035 | 2026-12-11 | The simplest, thinnest harness that gives an LLM complete freedom to control a Mac. |
| [AgentiLoop/Agent](https://github.com/AgentiLoop/Agent) | custom | 663 | 2026-12-15 | Agent! now supports macOS 14.6 or later, Apple Silicon and Intel, latest release. The Best AI agent for Mac: drives any  |
| [ythx-101/grok-bridge](https://github.com/ythx-101/grok-bridge) | MIT | 164 | 2026-11-12 | Local REST API + CLI bridge for Grok on macOS: drives your signed-in grok.com Safari tab via AppleScript JavaScript inje |
| [shayann07/antigravity-computer-use](https://github.com/shayann07/antigravity-computer-use) | MIT | 140 | 2026-12-17 | Computer Use Skill for Google Antigravity on Windows and macOS. The agent sees your screen, reads accessibility trees an |
| [hvardhan878/ghostwork](https://github.com/hvardhan878/ghostwork) | custom | 104 | 2026-07-02 | Free open-source Screenpipe GUI + macOS automation agent. Search your screen history, view analytics, automate workflows |
| [UnlikeOtherAI/AppReveal](https://github.com/UnlikeOtherAI/AppReveal) | MIT | 35 | 2026-11-12 | Debug-only in-app MCP server for iOS/macOS/Android/Flutter/ReactNative. Gives LLM agents Playwright-like control over na |
| [milind-soni/axstream](https://github.com/milind-soni/axstream) | MIT | 20 | 2026-08-09 | A streaming action language for computer-use agents. LLMs emit one JSON action per line; the executor runs each the mome |
| [Piyusinha/open-skydive-alternative](https://github.com/Piyusinha/open-skydive-alternative) | MIT | 15 | 2026-12-18 | Open-source Skydive alternative for Mac: a voice computer-use agent that acts while you speak. Works with ChatGPT, Claud |

### GitHub search: `skydive` (2026-12-19, sorted by updated)

| Project | Licence | Stars | Last push | Description |
| --- | --- | --- | --- | --- |
| [jnlin-re/skydive-bridge-windows](https://github.com/jnlin-re/skydive-bridge-windows) | MIT | 0 | 2026-12-19 | An unofficial Windows MCP bridge for the native Skydive app. Local stdio, UI Automation, and a verifiable desktop self-t |
| [inematds/freefall-raiox](https://github.com/inematds/freefall-raiox) | MIT | 0 | 2026-12-19 | FreeFall (Skydive aberto) por dentro: análise do código + raio-x de 0 a 10 para qualquer agente de tela antes de instala |
| [LambdaHumanoid/Awesome-skydive-robotics](https://github.com/LambdaHumanoid/Awesome-skydive-robotics) | custom | 206 | 2026-12-19 | 🪂 Can Skydive control robots? An open collection of experiments, demos, and benchmarks exploring computer use for embodi |
| [HaochengWang23/SkydivetoLab](https://github.com/HaochengWang23/SkydivetoLab) | MIT | 1 | 2026-12-19 | SkydivetoLab: Skydive into the lab. Scientific robot workflows, instruments and reproducible screen-agent trials. |
| [FriedSushi87/mr-handy](https://github.com/FriedSushi87/mr-handy) | MIT | 2 | 2026-12-19 | Open-source Skydive-style AI desktop co-pilot for Windows — glowing click-through screen highlights, live voice steering |
| [HUST-AI-HYZ/mirix-for-skydive](https://github.com/HUST-AI-HYZ/mirix-for-skydive) | Apache-2.0 | 0 | 2026-12-19 | Long-term memory add-on for Skydive-style desktop agents, built on MIRIX |
| [wellkilo/awesome-skydive-workflows](https://github.com/wellkilo/awesome-skydive-workflows) | CC0-1.0 | 0 | 2026-12-19 | 30 OpenAI Skydive workflows for ChatGPT desktop. Try 100 English and Chinese prompts with sample files and expected resu |
| [Mars-CRM-Agent/OpenSkydive](https://github.com/Mars-CRM-Agent/OpenSkydive) | MIT | 116 | 2026-12-19 | Background MCP computer use for any AI agent on macOS (available) and Windows 11 (preview). Independent, not affiliated  |
| [BhaveshSab/Skydive](https://github.com/BhaveshSab/Skydive) | none | 0 | 2026-12-19 |  |
| [rabsum/paraglide](https://github.com/rabsum/paraglide) | MIT | 0 | 2026-12-19 | Open-source desktop agent, an alternative to OpenAI Skydive, that carries out voice or text requests on the computer and |
