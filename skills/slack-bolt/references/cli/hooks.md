---
source: https://docs.slack.dev/tools/slack-cli/reference/hooks
---

# Hooks (.slack/hooks.json)

Scripts the SDK implements and the CLI runs, which is how commands delegate to the framework.

## Signature / Usage

Interface returned by `get-hooks`, or written directly in `hooks.json`:

```json
{
  "runtime": "deno",
  "hooks": {
    "get-hooks": "command to be invoked",
    "get-manifest": "...",
    "build": "...",
    "start": "...",
    "check-update": "...",
    "install-update": "...",
    "get-trigger": "...",
    "doctor": "...",
    "deploy": "..."
  },
  "config": {
    "protocol-version": ["message-boundaries"],
    "sdk-managed-connection-enabled": false,
    "watch": {
      "manifest": {
        "paths": ["manifest.json"]
      },
      "app": {
        "paths": ["app.js", "listeners/"],
        "filter-regex": "\\.(ts|js)$"
      }
    },
    "trigger-paths": ["triggers/"]
  }
}
```

## Options / Props

| Hook | Run by | Deno | Bolt JS | Bolt Python | Job |
| --- | --- | --- | --- | --- | --- |
| `get-hooks` (required) | every handshake | yes | yes | yes | Return the interface JSON; must be fast, no diagnostics |
| `get-manifest` | `run`, `deploy`, `manifest info` | yes | yes | yes | Print the manifest JSON to stdout |
| `build` | `deploy` | yes | no | no | Write the bundle; flags `--source`, `--output` |
| `start` (CLI-managed) | `run` | yes | no | no | Handle one event per process |
| `start` (SDK-managed) | `run` | no | yes | yes | Long-running app process |
| `check-update` | `doctor`, `upgrade` | yes | yes | yes | Report SDK updates |
| `install-update` | `upgrade` | yes | no | no | Update the SDK and dependencies |
| `get-trigger` | trigger create/update with `--trigger-def` | yes | no | no | Turn app code into trigger JSON |
| `doctor` | `doctor` | yes | yes | yes | Report runtime requirements |
| `deploy` | `deploy` | no | yes | yes | Developer-provided deploy script |

Bolt for Java supports none of these hooks.

| Field | Required | Meaning |
| --- | --- | --- |
| `runtime` | yes | Function runtime; only `deno` for Slack-hosted apps |
| `hooks` | yes | Hook name to command; arguments separated by spaces |
| `config.protocol-version` | no | Supported protocols in preference order; only `message-boundaries` is named, v1 if absent |
| `config.sdk-managed-connection-enabled` | no | `true`: the SDK owns the Socket Mode connection; otherwise the CLI does |
| `config.watch.manifest` | no | `paths` (required inside) and optional `filter-regex`; reinstalls the app |
| `config.watch.app` | no | `paths` (required inside) and optional `filter-regex`; restarts the server |
| `config.trigger-paths` | no | Trigger definition files |

| Output of | JSON fields |
| --- | --- |
| `check-update`, `install-update` | `name` (required), `releases[]` (required: `name`; optional `current`, `latest`, `update`, `breaking`, `message`, `url`, `error`), optional `message`, `url`, `error` |
| `doctor` | `versions[]` with `name`, `current`; optional `message`, `error` |

## Notes

- Exit code 0 means success; anything else fails, and the CLI raises `sdk_hook_invocation_failed` with the hook output.
- Resolution order: a key in `hooks.json` (override), then the `get-hooks` response, else `sdk_hook_not_found`.
- Protocol v2 (`message-boundaries`) separates response data from logs; failed negotiation falls back to v1.
- CLI-managed `start` gets `{body, context}` on stdin (`bot_access_token`, `app_id`, `team_id`, `variables`) and must print only the response payload; the CLI acknowledges the event.
- SDK-managed `start` receives `SLACK_APP_TOKEN` / `SLACK_BOT_TOKEN` (also `SLACK_CLI_XAPP` / `SLACK_CLI_XOXB`), and `SLACK_USER_TOKEN` when user scopes are requested. All Bolt SDKs use this mode; stdout streams through.
- `slack run ./src/app.py` sets `SLACK_APP_PATH` and `SLACK_CLI_CUSTOM_FILE_PATH`.
- Without a `deploy` hook the CLI tries Slack managed hosting, which works for Deno and fails for Bolt.
- A `build` bundle needs a root `manifest.json` with a `functions` object keyed by `callback_id`, and one `functions/<callback_id>.js` per function. Only official SDKs should implement it.
- Legacy top-level `paths` / `filter-regex` watch only the manifest, with no server reload.
- One source example sets `"sdk-managed-connection-enabled": "true"` as a string, although the field is documented as a boolean.

## Related

- [platform](./platform.md)
- [manifest](./manifest.md)
