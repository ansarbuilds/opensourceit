# Spec: Deckhand (working name)

Functional spec written from RECON.md. The build side works from this file and
features.csv only. "Deckhand" is a placeholder; phase 7 picks the real name.

## 1. Problem and users

People want to hand routine computer work to an assistant by saying it out
loud or typing it: "file these PDFs into the Taxes folder", "reply to the last
email saying I'm in", "find the export button in this app". They want to watch
it happen, stop it at any moment, and be asked before anything that can't be
undone.

Users: Mac users first (individuals, accessibility users, people who don't
know where a setting lives), then Windows and Linux users.

## 2. Open-source angle

From RECON.md's limits and gaps:

- **No plan or region gate.** Works for anyone, anywhere, without a subscription.
- **Bring any model.** A local model on the user's own machine, any
  OpenAI-compatible server, or a cloud API key the user chooses.
- **Private by default.** With a local model, no screen content, audio or
  transcript leaves the computer. With a cloud model, the user sees exactly
  what is sent.
- **Structure before pixels.** Reads the accessibility tree first, which is
  smaller, faster and more private than streaming video, and falls back to
  screenshots only when an app exposes no structure.
- **Auditable safety.** The rules that decide what needs confirmation are a
  readable file, enforced outside the model.
- **Extensible.** Tools via the Model Context Protocol and simple scripts.

## 3. Features

Ids match features.csv.

- **Session**: F01 start and stop from a global shortcut or menu bar; F02 typed
  instructions; F03 push-to-talk voice with on-device transcription; F04 switch
  between voice and typing in one session.
- **Seeing**: F05 read the frontmost app's accessibility tree; F06 screenshot
  plus on-device text recognition as a fallback; F07 optional continuous
  screen stream for providers that take live video.
- **Acting**: F08 click, type, press keys, scroll, open apps and URLs; F09
  several actions per model turn; F10 start acting on the first complete
  step while the user is still talking.
- **Showing**: F11 overlay that highlights the control about to be used; F12
  overlay drawings and short text notes for "show me where" requests; F13
  overlay colour settings; F14 adjustable pointer speed.
- **Control and safety**: F15 stop at any time (button, double Escape,
  shortcut); F16 physical mouse or keyboard input pauses the agent at once;
  F17 confirmation with a visible countdown before sending, deleting, paying,
  quitting with unsaved work, or typing into a terminal; F18 content read from
  the screen is treated as data, never as instructions.
- **Models**: F19 provider interface with local, OpenAI-compatible and
  hosted options; F20 per-request display of what will be sent to a cloud
  provider (first use per app).
- **Records**: F21 local action log the user can read and clear; no screen or
  audio stored.
- **Extensibility**: F22 MCP client for extra tools; F23 user scripts as tools.
- **Platforms**: F24 Windows; F25 Linux (X11 and Wayland).

## 4. Flows

**Do a task by voice**
1. User holds the shortcut and speaks.
2. Speech is transcribed on the device; partial text shows in a small bar.
3. When a step is complete in the text, the planner asks the model for the
   next actions, given the instruction and the current screen structure.
4. Each action highlights its target, waits the configured pointer delay, then runs.
5. Steps repeat until the model reports done, the user stops it, or an error occurs.
6. The bar shows a one-line result.

**Risky action**
1. The planner proposes an action the safety rules mark as risky.
2. The overlay shows what will happen and a countdown with Confirm and Cancel.
3. Nothing happens unless the user confirms; when the countdown ends without
   an answer, the action is cancelled. Model output can't change this.

**Interrupt**
1. User moves the mouse, types, presses Escape twice, or presses stop.
2. The current action finishes or aborts within a short bound; no further
   actions are sent; the bar says what was done and what wasn't.

## 5. States and errors

Idle, listening, planning, acting, awaiting confirmation, paused by user,
stopped, done, error. Errors: permission missing (with the exact setting to
open), model unreachable, model returned an invalid action, target not found,
app not responding. Every error ends with nothing further being clicked.

## 6. Non-functional needs

- Latency: on an Apple-silicon Mac with a small local model, a simple
  structured action (open an app, press a named button) within about 2 s of
  the end of speech; pressing stop halts input within 100 ms.
- Resource use: idle with microphone off uses negligible CPU; no background capture.
- Privacy: nothing leaves the device with a local model; no telemetry.
- Accessibility: the app's own UI is fully usable with VoiceOver and keyboard.
- Permissions: ask for each OS permission only when its feature is first used.

## 7. Out of scope

- The vendor's proprietary model and its realtime video model.
- Integration with the vendor's accounts, plans and usage limits.
- The vendor's server-side safety classifiers (replaced by local rules, F17, F18).

## 8. Open questions

- Which small local vision model gives the best accuracy per gigabyte for the
  screenshot fallback? Benchmark two or three before choosing a default.
- Should several tasks run in parallel in different apps? Left out of v1.
