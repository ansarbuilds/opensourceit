# Building blocks

**Project licence:** Apache-2.0

Apache-2.0 because the app acts on users' computers and may attract corporate
contributors; its explicit patent grant matters more here than for a small tool.

Licences checked on 2026-12-19 from each project's GitHub metadata and, where
GitHub couldn't classify it, its LICENSE file.

| Feature | Component | URL | License | Last release | Why |
| --- | --- | --- | --- | --- | --- |
| F01, F11-F13 | SwiftUI and AppKit (menu bar item, borderless overlay window) | https://developer.apple.com/documentation/appkit | platform | macOS 14+ | Native, small, no runtime |
| F01 | KeyboardShortcuts | https://github.com/sindresorhus/KeyboardShortcuts | MIT | pushed 2026-09-11 | User-configurable global shortcut, widely used |
| F03 | Apple Speech framework (on-device recognition) | https://developer.apple.com/documentation/speech | platform | macOS 14+ | Zero download for supported languages |
| F03 | whisper.cpp | https://github.com/ggml-org/whisper.cpp | MIT | pushed 2026-12-11 | Offline, multilingual fallback and on older macOS |
| F05, F08, F16 | Accessibility API (AXUIElement) and Quartz Event Services (CGEvent) | https://developer.apple.com/documentation/applicationservices/axuielement_h | platform | macOS 14+ | Reads controls and sends input; also observes physical input for F16 |
| F06, F07 | ScreenCaptureKit | https://developer.apple.com/documentation/screencapturekit | platform | macOS 14+ | Window or display capture, only during a session |
| F06 | Vision framework text recognition | https://developer.apple.com/documentation/vision | platform | macOS 14+ | On-device OCR with boxes |
| F19 | OpenAI-compatible Chat Completions client (written in-house, about 300 lines) | | Apache-2.0 | n/a | One interface for local servers and hosted APIs |
| F19 | Ollama (optional, user-installed local server) | https://github.com/ollama/ollama | MIT | pushed 2026-12-19 | Easiest local model runtime; spoken to over HTTP, not bundled |
| F19 | llama.cpp server (optional, user-installed) | https://github.com/ggml-org/llama.cpp | MIT | pushed 2026-12-19 | Alternative local runtime with the same API shape |
| F19 | mlx-swift (optional in-process runtime) | https://github.com/ml-explore/mlx-swift | MIT | pushed 2026-12-18 | Runs small models inside the app on Apple silicon |
| F19 | Open-weight vision-language model (user's choice) | | custom | varies | Each model has its own licence; the app downloads none by default |
| F22 | MCP Swift SDK | https://github.com/modelcontextprotocol/swift-sdk | Apache-2.0 AND MIT | pushed 2026-12-18 | Official SDK; mid-transition from MIT to Apache-2.0 |
| Updates | Sparkle | https://github.com/sparkle-project/Sparkle | MIT | pushed 2026-12-19 | Standard signed auto-update for Mac apps outside the App Store; GitHub shows "custom": LICENSE is MIT-style plus notices for bundled parts, to copy into THIRD_PARTY_NOTICES |
| UI font | Inter | https://github.com/rsms/inter | OFL-1.1 | 2024-11-19 | Open font for any text not using the system font |
| F24 | Windows UI Automation | https://learn.microsoft.com/windows/win32/winauto/entry-uiauto-win32 | platform | Windows 10+ | Windows equivalent of AXUIElement |
| F25 | AT-SPI and xdg-desktop-portal | https://gitlab.gnome.org/GNOME/at-spi2-core | LGPL-2.1-or-later | current | Linux accessibility and screen capture; used through system libraries |

## Licence notes

- **Open-weight model (custom):** the app never bundles weights. Settings show
  the licence of whichever model the user picks, and the README tells users
  that some popular open-weight models carry conditions beyond OSI licences.
- **AT-SPI (LGPL):** used by dynamic linking to the system library on Linux,
  which LGPL allows for an Apache-2.0 app. Only relevant if F25 is built.
- **Ollama and llama.cpp:** separate programs the user installs; the app talks
  to them over HTTP, so their licences don't affect ours (both are MIT anyway).
