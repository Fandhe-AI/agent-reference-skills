---
source: https://antigravity.google/docs/settings#object-settings
---

# Antigravity CLI object settings: permissions, statusLine, title, sandboxProxy, customModelsConfig, gcp, orchestrator, voice

`settings.json` keys whose values are JSON objects.

## Signature / Usage

```json
{
  "permissions": {
    "allow": ["command(git status)", "read_url(github.com)"],
    "ask": ["command(git push)"],
    "deny": ["write_file(.env)"]
  }
}
```

```json
{
  "sandboxProxy": {
    "http": {
      "address": "proxy.example.com:3128",
      "certFile": "/etc/ssl/certs/proxy-ca.pem"
    }
  }
}
```

```json
{
  "orchestrator": {
    "planner": "",
    "executor": ""
  }
}
```

```json
{
  "voice": {
    "voiceMode": "auto",
    "voice": "Fola",
    "fullDuplex": false,
    "volume": 80,
    "playbackSpeed": 1
  }
}
```

## Options / Props

`statusLine` and `title` properties:

| Property | Type / default | Description |
| --- | --- | --- |
| `command` | string | Shell command to run, through `sh -c` (`cmd /c` on Windows). It receives the session state as JSON on `stdin`. A leading `~` expands to your home directory. |
| `type` | string, default `"command"` | Optional. `"command"` is the only supported type. |
| `enabled` | boolean, default `true` | `false` stops running `command` but keeps it in `settings.json`. For `statusLine`, the built-in status line shows instead. |
| `padding` | integer, default `0` | `statusLine` only. Blank lines above the status line. |
| `stack_with_default` | boolean, default `false` | `statusLine` only. When `true`, shows your status line below the built-in one instead of replacing it. |

`orchestrator` properties (the models that Orchestrator mode uses for planning and execution):

| Property | Type / default | Description |
| --- | --- | --- |
| `planner` | string, default `""` | Model label or ID for the Orchestrator planner role. `""` uses the role's default model. |
| `executor` | string, default `""` | Model label or ID for the Orchestrator executor role. `""` uses the role's default model. |

`voice` properties (preferences for `/voice`, kept across sessions):

| Property | Type / default | Description |
| --- | --- | --- |
| `voiceMode` | string, default `"auto"` | What a bare `/voice` command starts: `"auto"` (live voice mode when available, otherwise dictation), `"live"`, or `"dictation"`. |
| `voice` | string, default `""` | Spoken voice name (`Fola`, `Arlo`, `Cleo`, `Finn`, `Gero`, `Lora`, `Neno`, `Olin`, or `Tari`). When unset, uses `Fola` or the voice shared with the Antigravity App. |
| `fullDuplex` | boolean, default `false` | Leaves the microphone open while the agent speaks. |
| `volume` | integer, `0`–`100` | Voice output volume percentage (`0` for silent). Omit to use the volume shared with the Antigravity App. |
| `playbackSpeed` | number, default `0` | Voice playback speed multiplier. Omit or set to `0` for `1x`. |

Other object-valued keys:

| Key | Description |
| --- | --- |
| `permissions` | Allow, ask, and deny rules for the agent's tools. Each rule is an `action(target)` string, such as `command(git status)` or `read_url(github.com)`, with no space before the opening parenthesis. A deny rule takes precedence over an ask rule, and an ask rule over an allow rule. The CLI ignores rules it can't parse. |
| `sandboxProxy` | Sends network traffic from sandboxed terminal commands through your own HTTP proxy instead of the CLI's built-in proxy. Applies only while the terminal sandbox is on, and your proxy then has to enforce any `read_url` rules. Set `address` (the proxy's `host:port`) together with `certFile` (the proxy's CA certificate), and `username` together with `password` if your proxy needs them. If either pair is incomplete, the CLI ignores `sandboxProxy`. |
| `customModelsConfig` | Adds models to `/model` when you use a Gemini API key. The CLI reads it only when `modelProvider` is `"gemini"` and `GEMINI_API_KEY` is set, and ignores it when you sign in with a Google Account. Each entry under `customModels` needs a `modelName` in the form `gemini-api://<base_url>/models/<model>`, and can set a `label` for `/model`. |
| `gcp` | Saved by the **Use a Google Cloud project** sign-in option: `project` is the project ID, and `location` is `global`, `us`, or `eu`. The CLI uses them to fill in the next sign-in, so you don't need to edit them. |

## Notes

- Available on: Antigravity CLI.
- `permissions` rules are the **Global** scope of `/permissions`; the CLI combines them with the rules in the **Project** and **Shared** scopes. See permissions-cli.md.
- `statusLine` and `title`: don't set these keys to `true` or `false`. The CLI reads a boolean as `{"enabled": true}` or `{"enabled": false}` without a `command`, so no script runs. To turn a script off and keep it, set `"enabled": false` inside the object. Script examples and the JSON that scripts receive are in the status line and terminal title references (cli/statusline.md, cli/title.md).
- `customModelsConfig` is separate from the Gemini API (google-gemini-api skill); it only adds model entries to the CLI's `/model` list.
- If an older configuration uses the legacy `live` key instead of `voice`, the CLI reads it when `voice` is absent and replaces it with `voice` the next time it saves `settings.json`.
- Source: https://antigravity.google/docs/settings (retrieved 2026-12-23)

## Related

- [settings-cli.md](./settings-cli.md)
- [settings-cli-options.md](./settings-cli-options.md)
- [permissions-cli.md](./permissions-cli.md)
- [sandbox-cli.md](./sandbox-cli.md)
- [../cli/statusline.md](../cli/statusline.md)
- [../cli/title.md](../cli/title.md)
