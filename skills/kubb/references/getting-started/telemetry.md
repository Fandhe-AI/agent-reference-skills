# Telemetry

A description of the anonymous usage data the Kubb CLI collects (Kubb 5.40.0 / docs 5.x reference/telemetry). For each run, the CLI anonymously sends which command it was, which plugins and the shape of their options, how long it took, and whether it succeeded.

Telemetry is on by default. Set `DO_NOT_TRACK` or `KUBB_DISABLE_TELEMETRY` to `1` or `true` to turn it off.

## When requests are sent

A detached process sends the request, so the CLI exits without waiting. The request fails silently after 5 seconds, and being offline does not interrupt the run.

| Command | Sends one event |
|------|------|
| `kubb generate` | Once per run, after all configs finish, with each config's plugins. With `--watch`, only the first build |
| `kubb validate` | When validation finishes or fails |
| `kubb studio` | When the Studio command finishes or fails |

Each command prints a telemetry notice to stderr at startup. `--json` and runs by AI coding agents such as Claude Code / Cursor / Codex print no notice, but telemetry stays enabled. `--help` / `-h` / `--version` / `-v` neither print the notice nor send anything.

## 収集される情報

Each event is an OpenTelemetry OTLP trace with one span, sent as JSON to `https://otlp.kubb.dev/v1/traces`. The span is named after the command and has start and end times, an OK / error status, and random trace / span ids.

| Span attribute | Value | Example |
|------|------|------|
| `kubb.command` | The command | `"generate"` |
| `kubb.version` | The Kubb CLI version | `"5.0.0"` |
| `kubb.node_version` | The Node.js major version | `"22"` |
| `kubb.runtime` | The JavaScript runtime | `"node"`, `"bun"`, `"deno"` |
| `kubb.runtime_version` | The runtime major version | `"22"` |
| `kubb.platform` | The operating system | `"linux"`, `"darwin"`, `"win32"` |
| `kubb.ci` | Whether the run is in CI | `true` |
| `kubb.tty` | Whether stdin is a terminal, which usually means a person typed the command | `true` |
| `kubb.agent` | The AI coding agent that ran the command, when Kubb detects one | `"claude"` |
| `kubb.files_created` | Files generated. `0` outside `kubb generate`. | `47` |
| `kubb.status` | The outcome | `"success"`, `"failed"` |
| `kubb.plugins` | The plugin names, sorted | `["plugin-ts", "plugin-zod"]` |
| `kubb.plugin.<name>` | `true` for each plugin, such as `kubb.plugin.plugin-ts` | `true` |
| `kubb.plugin_options` | Each plugin's `name` and the shape of its options as a JSON string | `{ "name": "plugin-ts", "options": "{\"output\":{\"path\":\"string\",\"clean\":true},\"enumType\":\"asConst\"}" }` |

The resource attributes are `service.name: "kubb"`, `service.version` (the Kubb version), and `telemetry.sdk.language: "nodejs"`. The request headers are `Kubb-Telemetry-Version: 1` and `Kubb-Telemetry-Source: kubb-cli`.

`kubb.plugin_options` carries the shape of the options, not their values. Booleans, numbers, and enum-like strings (one alphanumeric word of at most 32 characters, such as `asConst` / `camelcase`) keep their values. Everything else becomes a type name: strings such as `output.path` / `baseURL` / `banner` become `"string"`, arrays `"array"`, and functions `"function"`. Strings under keys that suggest secrets, such as `token` / `password` / `apiKey`, are always `"string"`. Object keys are sent as written, so an options object keyed by file paths sends those keys.

## 収集されない情報

- The contents of the spec
- The input path, the project root, and generated file names
- Source code and generated code
- Identifiers of the user, machine, or project

The only exception is the object keys in `kubb.plugin_options`. Kubb does not read environment variables or credential files for telemetry.

## テレメトリーの無効化

Set `DO_NOT_TRACK` or `KUBB_DISABLE_TELEMETRY` to `1` or `true`. Nothing is sent and no notice is printed. `DO_NOT_TRACK` follows [Console Do Not Track](https://consoledonottrack.com/).

```bash
DO_NOT_TRACK=1 kubb generate
```

When a disabling variable is set, the CLI's security rules (`/docs/5.x/reference/security`) reject the telemetry host. `net.proxy` and `net.transport` do not apply because a separate process sends the request.

## Notes

- Source: https://kubb.dev/docs/5.x/reference/telemetry (kubb@5.40.0, docs/5.x/reference/telemetry.md, retrieved 2026-12-10)
- Migration (5.20 → 5.40): The payload was described in detail as OTLP with `kubb.*` span attributes (`kubb.agent` / `kubb.plugin_options` / the headers / `AbortSignal.timeout(5000)` were confirmed in `packages/cli/src/telemetry.ts`). The request timeout is 5 seconds, not 1 second. Sending happens in a separate process that does not wait for the CLI to exit, and the CLI exits without waiting (5.21.0, #4632). Only the shape of the options is sent, not their values (5.26.0, #4764). The notice is no longer printed for runs by AI coding agents (5.32.0, #4896). The `kubb mcp` send row and `mcpClient` are gone with the removal of `kubb mcp` (5.32.0).
- Field names such as `command` / `kubbVersion` on the 5.20.0 page were replaced by the `kubb.*` attribute names in 5.40.0.

## Related

- [introduction.md](./introduction.md)
- [troubleshooting.md](./troubleshooting.md)
