# Recon: Skydive

Written in our own words from public sources. Citations point to rows in
CLEANROOM_LOG.md. Inferences are marked "(inferred)".

## Summary

Skydive is a mode of OpenAI's ChatGPT desktop app for macOS, launched on
14 Dec 2026 [S1, S2]. You tell it what you want done, by voice or by typing,
and it operates your Mac for you: it watches the screen and clicks, types and
moves between apps, or draws on the screen to show you where to click [S1].

## Capabilities

- Start a session from an icon in the app's sidebar, the Dock, or a keyboard shortcut [S1].
- Take instructions by voice or text, and switch between them in one session [S1, S3].
- Begin the first step while the user is still describing the rest [S1, S2].
- Watch the whole desktop continuously, as video, including while it acts [S1, S2].
- Click, type and navigate across any app [S1].
- Draw annotations (for example, circle a control) and show text on a
  transparent overlay; overlay colours can be changed [S1, S2].
- Accept feedback and redirection mid-task [S1].
- Adjustable pointer speed, from easy to follow to as fast as possible [S1].

## Flows

1. **Start**: user presses the shortcut (or clicks the icon); the session begins listening or waiting for text [S1].
2. **Instruct**: user speaks or types; the agent may begin before they finish [S1].
3. **Act**: the agent watches, then clicks and types; the user watches and can comment [S1].
4. **Confirm**: before certain actions, such as sending a message or permanently deleting files, it pauses for review for a few seconds [S1].
5. **Interrupt**: the user moves the mouse (takes control back), clicks stop, presses Escape twice, or presses the start shortcut [S1]. Some actions may continue after a mouse move [S3].
6. **Finish**: the agent reports by on-screen text or voice (inferred from S1's mention of text replies).

## States

Idle, listening, working (acting), paused for review, interrupted by the user,
blocked by a safety check, finished [S1]. Error states are not described.

## Platform integration

- macOS permissions: screen recording; a separate permission to click and
  type; microphone only for voice [S3].
- Runs inside the ChatGPT desktop app, not as a separate app [S1, S2].
- Live desktop video is sent to the model; voice goes in as audio [S1, S3].

## Inputs and outputs

- In: microphone audio, typed text, a live video of the desktop [S1, S3].
- Out: pointer movements, clicks, keystrokes, overlay drawings and text, voice [S1].

## Safety and privacy model

- Real-time checks on what it is about to say or do, able to block an action [S1].
- Review pause before outward or destructive actions [S1].
- The vendor says screen images, video and audio are not kept, but
  transcripts, text summaries of the screen and action records may be kept
  when a safety check flags something [S1, S3].
- Whole-screen visibility means anything open on screen reaches the vendor [S3].

## Limits

- Plans: ChatGPT Pro outside the EEA, UK and Switzerland, and Business Premium
  everywhere; Windows not yet [S1, S2].
- Usage: counts against the plan's shared allowance, roughly 2.7 to 25 hours a
  week depending on plan and speed tier; idle listening also counts [S1, S3].
- Speed: vendor claims over 10 times faster than its previous computer use,
  and similar benchmark accuracy with shorter task times (vendor figures) [S1, S3].
- Page loads and app rendering still limit speed; pinch to zoom wasn't
  available at launch [S1, S3].
- One vendor's models only [S1, S2].

## Gaps and complaints

- Paid top-tier plans only, region-limited, macOS-only at launch [S1].
- Screen and voice go to a cloud service [S3, S6].
- No admin controls described for companies [S3].
- Stopping isn't always immediate [S3].

## Unknowns

- How it finds controls (accessibility data, pixels, or both).
- Whether it can run several tasks or windows at once.
- Whether it has plugins, tools or scripting (its 2025 predecessor Sky did,
  [S5], but no source says Skydive does).
- How the review pause decides which actions count as risky.
