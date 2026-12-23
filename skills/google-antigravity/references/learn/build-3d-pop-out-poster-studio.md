---
source: https://antigravity.google/docs/learn/build-3d-pop-out-poster-studio
---

# Build a 3D pop-out poster studio

Build a zero-dependency Node.js studio, powered by Nano Banana 3, that splits a flat poster into four floating 3D layers you can tilt, relight, edit one at a time, and save as a standalone 3D web card. The guide practices `/rewind` (or **Undo** in the App), `/btw`, and `/copy`. Available on: Antigravity App, Antigravity CLI.

## Signature / Usage

Create an empty `popout-poster-studio` folder and open it as a new project in the Antigravity App (**New Project** > **Add Folder** > **Create**), or create and enter it in your terminal:

```bash
mkdir popout-poster-studio && cd popout-poster-studio
```

Then launch `agy` inside it:

```bash
agy
```

Run the starter prompt with `popout-poster-studio` as the active project:

```prompt
Build a 3D Pop-Out Poster Studio in this folder with zero-dependency Node.js 22+ (ESM) and plain HTML/CSS/JS:
1) src/nanoBananaClient.mjs calling gemini-nano-banana-3 on the v1beta Interactions API (/v1beta/interactions) to split a flat poster into 4 PNG layers (Layer 0 opaque background, Layers 1-3 transparent cutouts) and edit one layer in place using GEMINI_API_KEY;
2) server.mjs on 127.0.0.1:4180 with CSP headers, /api/health, /api/samples, /api/decompose, /api/edit-layer, and /api/export-html;
3) a dark gallery browser UI with mouse-tilted 3D depth, Flat 2D Original, Spread 3D Layers, Edit Any Layer (with an editable swap prompt box, Edit Layer Live button, and bundled zero-key Calico Cat / Shiba Inu Layer 2 sample preview), Warm Lantern / Moonlit Mist / Studio Print lighting, layer toggles, and Save Web Card export;
4) a bundled 4-layer Kyoto sample poster (plus the Shiba Inu Layer 2 variant) for zero-key preview and node:test unit tests.
Run npm test and confirm everything passes.
```

Try a bold visual experiment, then roll it back (see Notes):

```text
Add a loud neon CRT scanline glitch filter over the whole poster.
```

Draft a layer-swap prompt off your main thread and copy the raw Markdown answer to your clipboard (CLI):

```text
/btw Write a one-line Nano Banana 3 prompt to swap the calico cat on Layer 2 for a smiling Shiba Inu.
/copy btw
```

Run the unit tests and start the local server:

```bash
npm test
node server.mjs
```

## Options / Props

### Requirements

| Requirement | Details |
| --- | --- |
| **Format** | Single starter prompt + `/rewind` visual experiment + `/btw` and `/copy btw` layer edit |
| **Antigravity surface** | Antigravity App or Antigravity CLI (`agy`) |
| **Local tools** | Node.js `22+` (for built-in `http`, `fetch`, and `node --test`). Zero external npm packages required. |
| **API key (optional)** | A `GEMINI_API_KEY` from Google AI Studio (with API billing enabled) if you want live `gemini-nano-banana-3` layer splits and layer edits on your own posters. The bundled Kyoto sample works with no API key. |
| **MCP or plugins** | None. Everything works out of the box with no extra MCP setup. |

### Studio modules

| Studio module | What Antigravity builds |
| --- | --- |
| **`src/nanoBananaClient.mjs`** | Targets `gemini-nano-banana-3` on `/v1beta/interactions` without forcing `background: "transparent"` on layer splits so Layer 0 stays an opaque background and Layers 1 to 3 return transparent PNG cutouts. |
| **`server.mjs` (`127.0.0.1:4180`)** | Loopback static and API server with strict CSP headers, `/api/health`, `/api/samples`, `/api/decompose`, `/api/edit-layer`, and `/api/export-html`. |
| **Browser gallery UI & tests** | Smooth 3D mouse tilt, **Flat 2D Original**, **Spread 3D Layers**, **Edit Any Layer** (including bundled Calico Cat and Shiba Inu Layer 2 previews), three lighting presets, **Save Web Card**, and `node --test` coverage. |

## Notes

- Source: https://antigravity.google/docs/learn/build-3d-pop-out-poster-studio (retrieved 2026-12-23)
- Rewinding a turn, `/btw`, and the build itself work on all plans. The build runs in a single thread on **Gemini 4 Hydrogen (`Medium`)**, or **Orchestrator** on paid Google AI Pro, Google AI Ultra, and Gemini Enterprise plans. The Orchestrator page also lists Gemini Team plans and Google Workspace pay-as-you-go; see [Orchestrator](../get-started/orchestrator.md).
- Nano Banana 3 is built into Antigravity for personal Google Accounts, and the agent uses it to generate assets during the build. Live poster splits and edits inside your local studio are optional, need your own `GEMINI_API_KEY`, and use billed API calls. Keep the key in an environment variable, not in the project files.
- For the image model and the Interactions API themselves, see the google-gemini-api skill or https://ai.google.dev/gemini-api/docs/image-generation.
- Antigravity `/rewind`, `/btw`, and `/copy` are separate from the same-named commands in Claude Code, OpenAI Codex, and OpenCode (see the anthropic-claude-code, openai-codex, and opencode-usage skills).

### Roll an experiment back

- App: hover the glitch turn in the conversation, click **Undo**, and leave **Revert file changes** checked to roll back both chat history and workspace files (uncheck it to keep your code edits and rewind only the conversation). Other Learn pages call this action **Revert**; see [Context windows and tokens](./context-and-tokens.md).
- CLI: run `/rewind` (alias `/undo`), select the glitch prompt itself with ↑/↓, and press Enter. Files and history return to the state right before that turn, and the prompt is pre-filled so you can tweak and re-run it.
- CLI, conversation only: press Esc twice on an empty prompt to open the chat-only rewind picker (↑/↓ and Enter). In full-screen `altScreenMode: "always"`, Esc twice opens transcript mode, where you press r twice to rewind.
- Both `/rewind` and **Undo** return to the state _before_ the turn you pick. Pick the glitch turn (turn 2) to return to the first clean build; picking turn 1 rewinds before the initial build.

### Swap a layer

- App: run the same `/btw` question to open a **Side Question** tab, then copy the answer.
- Paste the prompt into **Edit Layer Prompt** inside **Edit Any Layer** and click **Edit Layer Live** (or use the bundled zero-key sample preview). The sky (Layer 0), Torii gate (Layer 1), and KYOTO title (Layer 3) stay untouched.

### Check the studio

- In the App, Antigravity runs the unit tests during the build and can start or restart the server on port `4180` from the conversation. Export `GEMINI_API_KEY` before launching if you want live edits. Open `http://127.0.0.1:4180`.
- Moving the cursor tilts the poster with zero console errors. **Spread 3D Layers** fans the four layers apart, and **Flat 2D Original** flips back.
- Adjust **Layer Spacing**, **Tilt Strength**, and **3D Angle**, switch between **Warm Lantern**, **Moonlit Mist**, and **Studio Print**, and click **Save Web Card** to export a standalone HTML file.
- Optional: upload a PNG, JPEG, or WebP poster and click **Split Live** or **Edit Layer Live** to run `gemini-nano-banana-3` on your own artwork.

### Why this prompt works

- **Rewind instead of patching**: patching over a rejected visual turn leaves stale CSS and assumptions in the context window; rewinding removes them from both files and history.
- **`/btw` and `/copy btw`**: keep the side prompt out of the main history, and copy exact Markdown without dragging across wrapped terminal lines, even after you dismiss the card.
- **Opaque Layer 0 with transparent cutouts**: leaving `background: "transparent"` off the layer-split call while setting `mime_type: "image/png"` returns a filled-in background plus clean cutouts.
- **Zero-key sample and unit tests**: let Antigravity verify request builders, layer extraction, HTML-escaped export, and routing before you spend API calls.
- **Safe loopback defaults**: `127.0.0.1:4180`, strict CSP headers, and escaped exports guide Antigravity to safe DOM rendering, path guards, and in-memory API key handling.

### Make it yours

Floating shadow-box paper theater (quick tweak):

```prompt
Add a Paper Theater toggle that puts a dark wooden shadow-box frame around the poster and casts soft paper-theater shadows from each floating cutout onto the layer behind it as you move the mouse.
```

Phone tilt motion mode (quick tweak):

```prompt
Add a Phone Tilt toggle that tilts the 3D pop-out poster automatically using the motion sensors on phones and tablets, plus a Center View button to reset the angle.
```

One-click before-and-after layer strip (intermediate):

```prompt
Add a Save Layer Strip button that draws a clean horizontal breakdown image showing the original flat poster on the left followed by each separated transparent layer on a dark checkerboard card, ready to save as a PNG and share online.
```

### Troubleshooting

- **Port `4180` is already in use**: the verification server from the build step may still be listening. Open `http://127.0.0.1:4180` directly, ask Antigravity to restart the studio on another port, or run `PORT=4181 node server.mjs` from the terminal.
- **Live poster splitting returns an authentication error**: confirm `GEMINI_API_KEY` is exported in the same shell or session where `server.mjs` started (or paste it into the live split panel if your UI includes a key input). The bundled samples work without a key.
- **No browser updates after restarting the server**: confirm the local server is still listening and hard-refresh `http://127.0.0.1:4180`.

## Related

- [Managing conversations](../cli/conversations.md)
- [/btw](../cli/command-btw.md)
- [CLI slash commands](../cli/reference-slash-commands.md)
- [Context windows and tokens](./context-and-tokens.md)
- [Build a live bouncing-ball odds game](./build-live-bouncing-ball-odds-game.md)
