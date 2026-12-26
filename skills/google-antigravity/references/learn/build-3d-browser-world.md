---
source: https://antigravity.google/docs/learn/build-3d-browser-world
---

# Build a playable 3D browser world

Build Skycrest Archipelago, a playable low-poly 3D world, from an empty folder using `/swarm` and `/browser`. One prompt splits terrain, glider physics, crystals, and tests across four parallel agents, then you verify the live WebGL scene visually. Available on: Antigravity App, Antigravity CLI.

## Signature / Usage

Create an empty `skycrest-archipelago` folder and open it as a new project in the Antigravity App (**New Project** > **Add Folder** > **Create**), or launch `agy` inside it:

```bash
mkdir skycrest-archipelago
cd skycrest-archipelago
agy
```

Run the starter prompt with `skycrest-archipelago` as the active project:

```prompt
/swarm Build a playable 3D explorer ("Skycrest Archipelago") using a Three.js CDN import map in index.html (no bundler or npm install) in four slices: @world (src/terrain_math.js, src/world.js: island, ocean, pines, rocks, 4 sky islands, clouds, Daylight/Golden Sunset/Starlight presets toggled with T), @physics (src/player.js: glider with WASD or arrow-key movement, Space jump/glide, Shift boost, island landings, terrain-clamped Follow and C-key Orbit camera), @gameplay (src/gameplay.js, index.html, src/main.js: 8 glowing crystals, Web Audio chimes, glass HUD, inline SVG favicon), and @verifier (tests/world_math.test.mjs Node tests for terrain, islands, and crystals, plus local server and /browser check of all 3 sky presets with zero console errors).
```

Run the tests and launch the island locally:

```bash
node --test tests/world_math.test.mjs
python3 -m http.server 4173
```

Run a visual check anytime you edit the scene:

```prompt
/browser Open http://localhost:4173, verify zero console errors, cycle through Daylight, Golden Sunset, and Starlight modes with the T key, test WASD and Space gliding, and show screenshots confirming the camera never clips into terrain.
```

## Options / Props

### Requirements

| Requirement | Details |
| --- | --- |
| **Format** | Single starter prompt + live visual check |
| **Antigravity surface** | Antigravity App or Antigravity CLI (`agy`) |
| **Local tools** | Node.js `22+` (for `node --test`, plus `npx` for CLI `/browser`) and Python 3 (to serve static files). Internet access is required for the Three.js CDN module. |
| **Browser backend** | Built-in browser on eligible App accounts (personal, Workspace pay-as-you-go, Gemini Team, Gemini Enterprise, and Google Cloud pay-as-you-go). Local Google Chrome `v144+` with `chrome://inspect/#remote-debugging` turned on for CLI and free-tier or unmanaged Workspace accounts. |
| **MCP or plugins** | None. No Blender, Unity, or external texture packs required. |

### Workers

| Worker | Owned files | Responsibilities |
| --- | --- | --- |
| **`@world`** | `src/terrain_math.js`, `src/world.js` | Procedural archipelago, animated ocean, instanced pines and rocks, 4 floating sky islands, clouds, and three sky presets toggled with `T`. |
| **`@physics`** | `src/player.js` | Glider-explorer with `WASD` or arrow-key movement, `Space` jump and glide, `Shift` boost, island landings, and Follow plus `C`-key Orbit camera. |
| **`@gameplay`** | `src/gameplay.js`, `index.html`, `src/main.js` | Three.js CDN import map, 8 glowing sky crystals, Web Audio chimes, glass HUD, and inline SVG favicon. |
| **`@verifier`** | `tests/world_math.test.mjs` | Node unit tests for elevation, islands, and crystals, plus local serving and `/browser` verification across all 3 sky presets. |

## Notes

- Source: https://antigravity.google/docs/learn/build-3d-browser-world (retrieved 2026-12-26)
- `/swarm` (Preview) is available on all plans in the Antigravity App and CLI (when admin settings allow it on business and enterprise accounts). Parallel workers use quota faster than a single thread.
- Built-in browser checks run in the Antigravity App on personal Google Accounts, Google Workspace pay-as-you-go, Gemini Team, and Gemini Enterprise plans (with **Browser access** enabled), and connected Google Cloud pay-as-you-go projects. In the CLI and on free-tier or unmanaged Google Workspace accounts, `/browser` uses local Google Chrome `v144+`; turn on `chrome://inspect/#remote-debugging` first (and keep `npx` on your `PATH` in the CLI).
- The guide draws inspiration from Google's Three-Live project (https://github.com/google/three-live).
- Antigravity `/swarm` and subagents are separate from Claude Code, OpenAI Codex, and OpenCode multi-agent features (see the anthropic-claude-code-extend, openai-codex, and opencode-usage skills).

### Controls

w a s d or arrow keys to move; Space to jump, hold Space to glide; Shift to boost; t switches between Daylight, Golden Sunset, and Starlight; c toggles Follow and Orbit cameras. Open `http://localhost:4173`.

### Following the swarm board

- App: click **Open the Swarm UI** in the coordinator's reply to open the **Swarm** side pane; switch between **Board**, **Members**, and **Graph**.
- CLI: run `/swarm board` or press Alt + S to open the live board full screen. Press Alt + J to jump to pending approvals, or Ctrl + K to approve from the prompt.

### Why this prompt works

- **Three.js CDN import map (`index.html`)**: avoids bundler setup and `npm install` network prompts inside the terminal sandbox.
- **Pure math module (`src/terrain_math.js`)**: lets `@verifier` run fast `node --test` assertions before launching a browser.
- **Inline SVG favicon (`data:image/svg+xml`)**: prevents `/favicon.ico` 404 noise during automated `/browser` console checks.
- **Terrain-clamped camera rules in `@physics`**: keeps Follow and Orbit cameras above hillsides and trees, verified through `/browser` screenshots.
- Clear file boundaries prevent collisions; `node --test` and `/browser` catch different bugs.

### Make it yours

Rainstorm mode (quick tweak):

```prompt
/swarm Add a toggleable rainstorm mode with falling rain, dark storm waves, and glowing light trails behind the glider when holding Space to glide. Verify with /browser that frame rate stays smooth and console errors stay at zero.
```

60-second ring race (intermediate):

```prompt
/swarm Add 6 floating sky rings linking the four floating islands, a 60-second countdown timer, and a best-time scoreboard in localStorage. Have @verifier add Node unit tests for timer start and reset and verify the HUD stays readable at 390px mobile width with /browser.
```

Save as a 3D file (export):

```prompt
Add a top-right HUD button that downloads the island as a standard 3D model file (.glb) you can open in other 3D apps using Three.js's built-in GLTFExporter (three/addons/exporters/GLTFExporter.js), then verify in /browser that clicking it triggers a clean download with zero console errors.
```

In the Antigravity App built-in browser (`v2.31.0+`), `blob:` file downloads pause once for approval. Click **Yes, allow this time** when prompted.

### Troubleshooting

- **Site approval prompt for `localhost:4173`**: under **Request Review** or **Auto**, `/browser` asks **Allow executing actions on this URL?**. Choose **Yes, allow `localhost:4173` in this conversation**.
- **Port `4173` is already in use**: `@verifier` may still be serving the folder. Open `http://localhost:4173` directly, or start Python on another port such as `python3 -m http.server 4174`.
- **CLI or Chrome `/browser` cannot connect**: open local Google Chrome (`v144+`), go to `chrome://inspect/#remote-debugging`, turn on **Allow remote debugging for this browser instance**, then click **Allow** within 60 seconds when prompted.
- **Alt + S does not open the CLI board on macOS**: set your terminal to send Option as Alt (Meta), or run `/swarm board`. (The CLI commands page says that Alt shortcuts use the Option key out of the box unless `AGY_CLI_MAC_OPTION_AS_ALT=0` is set, so treat the terminal setting as a fallback.)

## Related

- [How AI agents work](./how-agents-work.md)
- [Prompting and instructions](./prompting.md)
- [Verification and guardrails](./verification-and-guardrails.md)
