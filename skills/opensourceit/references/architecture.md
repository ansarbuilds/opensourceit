# Phase 5: Architecture

Keep it to what SPEC.md needs. Open-source projects die of complexity before
they die of missing features.

## ARCHITECTURE.md outline

1. **Overview diagram** (text or Mermaid): components and arrows.
2. **Components**: one paragraph each, with the features (F-ids) it serves and
   the building block it uses.
3. **Data flow**: what data goes where, and what leaves the device. Default to
   nothing leaving the device unless the user configures a remote provider.
4. **Provider abstraction**: one interface for models/services, with at least a
   local option and an OpenAI-compatible option. No vendor lock-in.
5. **Storage**: what is stored, where, for how long, encrypted or not.
6. **Permissions and safety**: OS permissions needed and why; which actions need
   user confirmation; the stop control; what is logged.
7. **Extension points**: plugins, MCP, scripts, config.
8. **Platform matrix**: what runs where, and what is planned.
9. **Build order**: walking skeleton first, then one vertical slice per `must`
   feature, then `should`. Each slice is shippable.
10. **Testing approach**: unit, integration, end-to-end, and how to test
    anything that touches the OS or a model (fakes, recorded fixtures).

## Defaults that make an app feel open

- Configuration in a plain file the user can read.
- No account required. No telemetry by default; if any, opt-in and documented.
- Works offline where the feature allows.
- Every network call is to a host the user chose.
- Logs are local and can be turned off.
