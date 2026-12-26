---
source: https://antigravity.google/docs/learn/build-live-bouncing-ball-odds-game
---

# Build a live bouncing-ball odds game

Build BounceOdds, a live bouncing-ball prediction market game with play money, from an empty folder using `/plan` and `/browser`. One `/plan` prompt lets you approve the server physics, odds stream, rival bots, and Canvas UI before any code is written; unit tests and one `/browser` smoke check verify the result. Available on: Antigravity App, Antigravity CLI.

## Signature / Usage

Create an empty `bounce-odds` folder and open it as a new project in the Antigravity App (**New Project** > **Add Folder** > **Create**), or launch `agy` inside it:

```bash
mkdir bounce-odds && cd bounce-odds
agy
```

Run the starter prompt with `bounce-odds` as the active project:

```prompt
/plan Build a clean-room live bouncing-ball prediction market web game in Node.js and HTML5 Canvas with zero external npm dependencies or API keys. First present a short plan covering: (1) deterministic 2D pegboard physics on a local Node.js server (127.0.0.1, default port 3000 overridable via PORT) with npm start and npm test scripts, streaming live ball positions over Server-Sent Events, (2) dynamic Left vs. Right share pricing starting at $0.50 with three automated bot traders (Momentum, Contrarian, and Late Sniper) reacting on bounces, and (3) a single-screen dark Canvas UI with a glowing ball trail, live odds sparkline chart, buy/sell buttons, play-money balance, and a 5-Slot Arcade board toggle. After I approve the plan, build the app, run unit tests, and run one targeted /browser smoke check to confirm smooth bouncing, shifting odds, working trades, and zero console errors.
```

After you approve the plan and the build finishes, run the tests and start the server:

```bash
npm test
npm start
```

Run a smoke check anytime you edit the game:

```prompt
/browser Open http://127.0.0.1:3000, confirm the ball bounces smoothly and live odds update over Server-Sent Events, place a 50-share play-money trade, toggle 5-Slot Arcade, and verify zero console errors.
```

## Options / Props

### Requirements

| Requirement | Details |
| --- | --- |
| **Format** | Single `/plan` starter prompt + review + targeted `/browser` smoke check |
| **Antigravity surface** | Antigravity App or Antigravity CLI (`agy`) |
| **Local tools** | Node.js `20.19+` (for built-in `http`, `node --test`, and Server-Sent Events, plus `npx` for CLI `/browser`). Zero external npm packages or API keys required. |
| **Browser backend** | Built-in browser on eligible App accounts (personal, Workspace pay-as-you-go, Gemini Team, Gemini Enterprise, and Google Cloud pay-as-you-go). Local Google Chrome `v144+` with `chrome://inspect/#remote-debugging` turned on for CLI and free-tier or unmanaged Workspace accounts. |
| **MCP or plugins** | None. Everything works out of the box with no external services. |

### What to check before approving the plan

| Plan slice | What to check |
| --- | --- |
| **1. Server physics & SSE** | Fixed-timestep 2D pegboard simulation on `127.0.0.1` with seeded randomness, anti-stall nudges on peg tops, and live Server-Sent Events streaming. |
| **2. Live odds & rival bots** | Dynamic Left vs. Right pricing starting at `$0.50` per share, exact buy/sell play-money settlement, and distinct rules for **Momentum**, **Contrarian**, and **Late Sniper** on each bounce. |
| **3. Canvas UI & verification** | Single-screen dark pegboard with glowing ball trail, real-time odds sparkline, trade tickets, **5-Slot Arcade** toggle, Node unit tests, and one `/browser` smoke check. |

## Notes

- Source: https://antigravity.google/docs/learn/build-live-bouncing-ball-odds-game (retrieved 2026-12-26)
- `/plan` is available on all plans in the Antigravity App, Antigravity CLI, and Antigravity IDE. The build runs in a single thread on any model, including **Gemini 4 Hydrogen (`Medium`)** on all plans, or **Orchestrator** on paid Google AI Pro, Google AI Ultra, and Gemini Enterprise plans. The Orchestrator page also lists Gemini Team plans and Google Workspace pay-as-you-go; see [Orchestrator](../get-started/orchestrator.md).
- In the CLI and on free-tier or unmanaged Google Workspace accounts, `/browser` connects to local Google Chrome `v144+`; turn on `chrome://inspect/#remote-debugging` first (and keep `npx` on your `PATH` in the CLI).
- The guide draws clean-room inspiration from the bouncemarket project (https://bouncemarket.minhanhday.com/).
- Antigravity `/plan` and `/browser` are separate from the planning and browser features of Claude Code, OpenAI Codex, and OpenCode (see the anthropic-claude-code, openai-codex, and opencode-usage skills).

### Review and approve the plan

- App: open the **Implementation Plan** artifact in the side pane, highlight any step to leave inline comments (for example, payout rules or the starting balance), then click **Proceed** (Cmd + Enter on macOS, Ctrl + Enter on Windows and Linux).
- CLI: run `/artifact` (or press Ctrl + R) to open the Artifact Picker, inspect `implementation_plan.md`, add inline comments if needed, and press y to approve. You can also reply in the prompt with tweaks before code is written.

### Play a few rounds

- In the App, Antigravity runs the unit tests during the build and can start or restart the server from the conversation. Open `http://127.0.0.1:3000`.
- **Left** and **Right** share prices update on every ricochet. Choose a share size (for example `10`, `25`, or `50`) and click **Buy Left**, **Buy Right**, or **Sell**.
- Toggle **5-Slot Arcade** in the header to add arcade bumpers and five bottom payout buckets (for example `L2`, `L1`, `MID`, `R1`, `R2`).

### Why this prompt works

- **`/plan` first**: physics tick rates, SSE payloads, pricing, bot reactions, and Canvas rendering share the same round lifecycle, so the plan locks that contract before any file is created.
- **Zero external npm dependencies**: avoids package downloads, build pipelines, and version drift.
- **Loopback server binding (`127.0.0.1`)**: keeps the game server restricted to your machine while reachable for `npm test` and `/browser`.
- **Seeded server-side physics**: prevents client desync and lets `node --test` assert reproducible drops and payout math.
- **One `/browser` check after unit tests**: catches UI, SSE, and console issues once the core logic is proven.

### Make it yours

Custom peg editor (quick tweak):

```prompt
Add a Custom Peg Editor mode between rounds so players can click the pegboard to place, move, or remove orange bumper pegs before the ball drops. Add a Reset Board button, keep existing unit tests passing, and verify in /browser that custom pegs deflect the ball and shift live odds with zero console errors.
```

Bounce chimes and mute toggle (quick tweak):

```prompt
Add subtle Web Audio API bounce chimes that play on each peg ricochet and shift slightly higher in pitch as the ball approaches the payout slots, plus a clean Mute button in the top bar. Verify in /browser that toggling mute works and console errors stay at zero.
```

Multi-ball chaos mode (intermediate):

```prompt
Add a toggleable 3-Ball Drop mode where three color-coded balls drop at once, live odds reflect the combined trajectories, and round settlement pays out across all three landings. Add Node unit tests for multi-ball settlement and confirm smooth rendering in /browser with zero console errors.
```

### Troubleshooting

- **Site approval prompt for `127.0.0.1:3000`**: under **Default**, **Auto**, or **Request Review**, `/browser` asks **Allow executing actions on this URL?**. Choose **Yes, allow `127.0.0.1:3000` in this conversation**. (App `v2.39.0+` has no separate **Default** preset; it is part of **Request Review**. See [App permissions](../customize/permissions.md).)
- **Port `3000` is already in use**: the verification server from the build step may still be running. Open `http://127.0.0.1:3000` directly, ask Antigravity to restart BounceOdds on another port, or run `PORT=3001 npm start` from the terminal.
- **CLI or Chrome `/browser` cannot connect**: open local Google Chrome (`v144+`), go to `chrome://inspect/#remote-debugging`, turn on **Allow remote debugging for this browser instance**, then click **Allow** within 60 seconds when prompted.
- **No live odds updates after opening the page**: confirm the local server is still listening, and hard-refresh the browser tab so the EventSource stream reconnects.

## Related

- [Plan (/plan)](../app-agent/plan.md)
- [Browser use](../app-agent/browser-use.md)
- [/browser](../cli/command-browser.md)
- [Verification and guardrails](./verification-and-guardrails.md)
- [Build a 3D pop-out poster studio](./build-3d-pop-out-poster-studio.md)
