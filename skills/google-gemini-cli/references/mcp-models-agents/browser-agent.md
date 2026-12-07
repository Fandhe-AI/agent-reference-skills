---
source: https://geminicli.com/docs/core/subagents
---

# Browser agent

The `browser_agent` subagent automates web browser tasks (navigating, filling forms, clicking buttons, extracting information) using the accessibility tree.

## Signature / Usage

Prerequisites: Chrome version 144 or later (any recent stable release works). The underlying [`chrome-devtools-mcp`](https://www.npmjs.com/package/chrome-devtools-mcp) server is bundled with Gemini CLI and launched automatically.

The browser agent is disabled by default. Enable it in your `settings.json`:

```json
{
  "agents": {
    "overrides": {
      "browser_agent": {
        "enabled": true
      }
    }
  }
}
```

The `sessionMode` setting controls how Chrome is launched and managed. Set it under `agents.browser`:

```json
{
  "agents": {
    "overrides": {
      "browser_agent": {
        "enabled": true
      }
    },
    "browser": {
      "sessionMode": "persistent"
    }
  }
}
```

### Visual agent

By default, the browser agent interacts with pages through the accessibility tree using element `uid` values. For tasks that require visual identification (for example, "click the yellow button" or "find the red error message"), enable the visual agent by setting a `visualModel`:

```json
{
  "agents": {
    "overrides": {
      "browser_agent": {
        "enabled": true
      }
    },
    "browser": {
      "visualModel": "gemini-2.5-computer-use-preview-10-2025"
    }
  }
}
```

When enabled, the agent gains access to the `analyze_screenshot` tool, which captures a screenshot and sends it to the vision model for analysis. The model returns coordinates and element descriptions that the browser agent uses with the `click_at` tool for precise, coordinate-based interactions.

### Docker sandbox

Container sandboxes (Docker / Podman): Chrome is not available inside the container, so the browser agent is disabled unless `sessionMode` is set to `"existing"`. When enabled with `existing` mode, the agent connects to Chrome on the host via the resolved IP of `host.docker.internal:9222`. Port `9222` is currently hardcoded and cannot be customized.

1. Start Chrome on the host with remote debugging enabled:

   ```bash
   # Option A: Launch Chrome from the command line
   google-chrome --remote-debugging-port=9222

   # Option B: Enable in Chrome settings
   # Navigate to chrome://inspect/#remote-debugging and enable
   ```

2. Configure `sessionMode` and allowed domains in your project's `.gemini/settings.json`:

   ```json
   {
     "agents": {
       "overrides": {
         "browser_agent": { "enabled": true }
       },
       "browser": {
         "sessionMode": "existing",
         "allowedDomains": ["example.com"]
       }
     }
   }
   ```

3. Launch the CLI with port forwarding:

   ```bash
   GEMINI_SANDBOX=docker SANDBOX_PORTS=9222 gemini
   ```

## Options / Props

### Session modes (`agents.browser.sessionMode`)

| Mode | Description |
| --- | --- |
| `persistent` | (Default) Launches Chrome with a persistent profile stored at `~/.gemini/cli-browser-profile/`. Cookies, history, and settings are preserved between sessions. |
| `isolated` | Launches Chrome with a temporary profile that is deleted after each session. Use this for clean-state automation. |
| `existing` | Attaches to an already-running Chrome instance. You must enable remote debugging first by navigating to `chrome://inspect/#remote-debugging` in Chrome. No new browser process is launched. |

### Settings (`agents.browser`)

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `sessionMode` | `string` | `"persistent"` | How Chrome is managed: `"persistent"`, `"isolated"`, or `"existing"`. |
| `headless` | `boolean` | `false` | Run Chrome in headless mode (no visible window). |
| `profilePath` | `string` | — | Custom path to a browser profile directory. |
| `visualModel` | `string` | — | Model override for the visual agent. |
| `allowedDomains` | `string[]` | — | Restrict navigation to specific domains (for example, `["github.com"]`). |
| `disableUserInput` | `boolean` | `true` | Disable user input on the browser window during automation (non-headless only). |
| `maxActionsPerTask` | `number` | `100` | Maximum tool calls per task. The agent is terminated when the limit is reached. |
| `confirmSensitiveActions` | `boolean` | `false` | Require manual confirmation for `upload_file` and `evaluate_script`. |
| `blockFileUploads` | `boolean` | `false` | Hard-block all file upload requests from the agent. |

## Notes

- First-run consent: the first time the browser agent is invoked, Gemini CLI displays a consent dialog. You must accept before the browser session starts. This dialog only appears once.
- Automation overlay: in non-headless mode, the browser agent injects a visual overlay into the browser window, and user input (keyboard and mouse) is blocked by default. Disable this by setting `disableUserInput` to `false`.
- Security layers:
  - Domain restrictions: when `allowedDomains` is set, the agent can only navigate to the listed domains (and their subdomains when using `*.` prefix). Attempting to visit a disallowed domain throws a fatal error that immediately terminates the agent. The agent also attempts to detect and block the use of allowed domains as proxies (e.g., via query parameters or fragments).
  - Blocked URL patterns: the underlying MCP server blocks dangerous URL schemes including `file://`, `javascript:`, `data:text/html`, `chrome://extensions`, and `chrome://settings/passwords`.
  - Sensitive action confirmation: form filling (`fill`, `fill_form`) always requires user confirmation through the policy engine, regardless of approval mode. When `confirmSensitiveActions` is `true`, `upload_file` and `evaluate_script` also require confirmation.
  - File upload blocking via `blockFileUploads`; action rate limiting via `maxActionsPerTask`.
- The visual agent requires API key or Vertex AI authentication. It is not available when using "Sign in with Google".
- macOS seatbelt (`sandbox-exec`): `persistent` and `isolated` session modes are forced to `isolated` with `headless` enabled to avoid permission errors. If `sessionMode` is set to `existing`, no override is applied.
- This browser agent is a Gemini CLI built-in subagent, distinct from browser tooling in Claude Code (anthropic-claude-code-extend), OpenAI Codex (openai-codex), and OpenCode (opencode-usage).
- Source: https://geminicli.com/docs/core/subagents (v0.72.1, retrieved 2026-12-07)
- See also: Subagents (https://geminicli.com/docs/core/subagents)
