# Phase 4: Building blocks

An open-source project is strongest when it is mostly well-known open parts
put together well. For each feature in features.csv, find what already solves
it before writing anything.

## Order of preference

1. **Platform APIs** (OS frameworks, browser APIs). No dependency, best fit.
2. **Mature permissive libraries** (MIT, BSD, Apache-2.0, ISC, Zlib, MPL-2.0 at
   file level). Check the last release and open issues.
3. **Copyleft libraries** (LGPL, GPL, AGPL) only when the project licence and
   the user's goal allow it. See [licenses.md](licenses.md).
4. **Write it yourself** when nothing fits or the dependency would be heavier
   than the feature.

## Common capability map

These are starting points to check, not endorsements. Confirm each project's
current licence and activity before recording it.

| Capability | Places to look |
| --- | --- |
| Local LLM inference | llama.cpp, Ollama, MLX (Apple silicon), vLLM, LM Studio (app is closed; its server API is compatible) |
| Model-agnostic API layer | OpenAI-compatible Chat Completions as the common interface, LiteLLM, provider SDKs behind one adapter |
| Open-weight models | Check the model licence itself: Apache-2.0 and MIT weights exist; Llama, Gemma and some others use custom licences with conditions |
| Speech to text | whisper.cpp, faster-whisper, Vosk, platform speech APIs |
| Text to speech | Piper, Kokoro, platform TTS |
| Agent tools and plugins | Model Context Protocol (MCP) servers and SDKs |
| Desktop UI automation | macOS Accessibility (AXUIElement), Windows UI Automation, Linux AT-SPI |
| Screen capture | macOS ScreenCaptureKit, Windows Graphics Capture, PipeWire (Linux) |
| OCR / vision | Apple Vision framework, Tesseract, PaddleOCR |
| Desktop app shell | SwiftUI/AppKit, Tauri, Electron, Qt (check licence), Flutter |
| Web app | Next.js, SvelteKit, Remix, Django, Rails, FastAPI |
| Auth | Auth.js, Lucia-style patterns, Keycloak, Authentik, Ory |
| Database | SQLite, PostgreSQL, DuckDB |
| Sync / local-first | Automerge, Yjs, CRDT-based stores, PowerSync, ElectricSQL |
| Search | SQLite FTS5, Meilisearch, Typesense, Tantivy |
| Payments (if needed) | Use the provider's official SDK; never reuse the target's keys |
| Icons and fonts | Lucide, Phosphor, Tabler; Inter, IBM Plex, Noto, Source Sans 3 |

## BUILDING_BLOCKS.md table

Use exactly these columns so `osi.py licenses` can read it:

```
| Feature | Component | URL | License | Last release | Why |
```

`License` takes an SPDX id (`MIT`, `Apache-2.0`, `GPL-3.0-only`...), `platform`
for OS frameworks, `none` for no licence, or `custom` for anything else (then
explain in Why).
