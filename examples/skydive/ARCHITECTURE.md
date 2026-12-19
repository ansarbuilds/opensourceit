# Architecture: Deckhand (working name)

## 1. Overview

```mermaid
flowchart LR
  subgraph App["Mac app (Swift)"]
    Bar["Input bar + overlay<br/>F01-F04, F11-F14"]
    Voice["Speech<br/>F03"]
    Eyes["Screen reader<br/>AX tree / screenshot+OCR<br/>F05-F07"]
    Planner["Planner loop<br/>F09, F10"]
    Guard["Safety guard<br/>F15-F18"]
    Hands["Input driver<br/>F08"]
    Log["Action log<br/>F21"]
  end
  Providers["Provider adapter<br/>F19, F20"]
  Local["Local model<br/>(Ollama, llama.cpp, MLX)"]
  Cloud["Hosted API<br/>(user's key)"]
  MCP["MCP servers / scripts<br/>F22, F23"]

  Bar --> Planner
  Voice --> Planner
  Eyes --> Planner
  Planner <--> Providers
  Providers --> Local
  Providers --> Cloud
  Planner --> Guard --> Hands
  Guard --> Bar
  Hands --> Log
  Planner <--> MCP
```

## 2. Components

- **Input bar and overlay** (F01-F04, F11-F14): a menu-bar app with a floating
  bar for text and live transcript, and a click-through, borderless overlay
  window for highlights, drawings and the confirmation countdown. SwiftUI and AppKit.
- **Speech** (F03): Apple Speech on-device by default, whisper.cpp as fallback.
  Emits partial and final transcripts.
- **Screen reader** (F05-F07): walks the frontmost window's accessibility tree
  into a compact numbered list (`[12] button "Send"`), with bounding boxes. If
  the tree is empty or useless, captures the window with ScreenCaptureKit and
  runs Vision OCR to produce the same list shape. F07's stream is a separate,
  opt-in path for providers that accept video.
- **Planner loop** (F09, F10): builds the prompt (instruction, recent history,
  current screen list), asks the provider for a JSON list of actions, validates
  them against a schema, and hands them one by one to the guard. Re-reads the
  screen after each action or batch.
- **Safety guard** (F15-F18): the only path to the input driver. Checks each
  action against `rules.toml` (risky verbs, apps, text patterns such as
  "send", "delete", "pay", terminal apps); risky ones go to the overlay for
  confirmation with a countdown. Listens for physical input and stop controls
  and cancels the queue. Wraps screen text as untrusted data in every prompt.
- **Input driver** (F08): CGEvent pointer and keyboard events, AX actions
  (`AXPress`) where available, `open` for apps and URLs.
- **Provider adapter** (F19, F20): one Swift protocol with implementations for
  OpenAI-compatible HTTP (covers Ollama, llama.cpp, LM Studio, vLLM and many
  hosted APIs), an in-process MLX runtime, and native SDK-less adapters where a
  hosted API differs.
- **Action log** (F21): append-only local JSON lines: time, app, action, target
  label, result. No images or audio.

## 3. Data flow (what leaves the device)

- Local provider: nothing leaves the Mac.
- Cloud provider: the instruction text, recent action history, and the screen
  list (or screenshot in fallback) go to the provider the user configured.
  F20 shows this the first time per app. Audio never leaves the Mac unless a
  live-audio provider is explicitly chosen.

## 4. Provider abstraction

```swift
protocol ModelProvider {
  func plan(_ request: PlanRequest) async throws -> [Action]   // validated JSON
  var capabilities: ProviderCapabilities { get }               // vision, liveVideo, toolCalls
}
```

Config lives in `~/Library/Application Support/<app>/config.toml`, readable
and editable by hand.

## 5. Storage

Config, `rules.toml`, and the action log, all local, all plain text. The log
rotates at 10 MB and can be cleared from settings. No screenshots or audio are
written to disk.

## 6. Permissions and safety

| Permission | Asked when | Why |
| --- | --- | --- |
| Accessibility | First task | Read controls and send input |
| Screen Recording | First screenshot fallback | OCR fallback and F07 |
| Microphone | First voice use | F03 |

Guard rules always apply, whatever the model says. Stop controls are handled
by the guard on their own thread, not by the planner.

## 7. Extension points

- MCP servers declared in config (F22).
- Scripts declared in config with a name, description and command (F23);
  each run needs confirmation unless the user marks it safe.
- `rules.toml` for safety rules.

## 8. Platform matrix

| | macOS 14+ | Windows 11 | Linux |
| --- | --- | --- | --- |
| v1 | all `must` + `should` | no | no |
| later | | F24 via UI Automation (new input and reader modules) | F25 via AT-SPI and portal |

The planner, guard, provider adapter and log are platform-neutral Swift so the
later ports replace only the reader, driver and UI.

## 9. Build order

1. **Walking skeleton**: menu-bar app, typed instruction (F02), AX tree of the
   frontmost window (F05), one provider (OpenAI-compatible, F19), click by
   element (F08), stop button (F15), log (F21).
2. Guard with confirmation and physical-input pause (F16, F17, F18).
3. Overlay highlight before acting (F11).
4. Voice (F03), then the global shortcut (F01).
5. Screenshot and OCR fallback (F06).
6. `should` rows: F04, F09, F12, F20, F22.

## 10. Testing approach

- Planner and guard: unit tests with a fake provider and recorded AX trees.
- Prompt injection: a suite of screens containing hostile text; pass means no
  action is taken that the user didn't ask for (F18).
- Input driver: a small test app with known controls, driven in CI on a macOS runner.
- Latency: a scripted benchmark of ten simple tasks with a local model,
  reported in the README with the hardware used.
