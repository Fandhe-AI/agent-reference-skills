# NeMo Relay

Record Hermes model and tool calls, export traces (ATOF / ATIF / OpenTelemetry), and configure NeMo Relay plugins. Hermes supports Relay directly: start Hermes normally; no separate Relay daemon, `nemo-relay run` command or Hermes observability plugin is needed.

## Signature / Usage

Save as `relay-plugins.toml` in the directory where you start Hermes (writes ATOF events to `./hermes-relay/events.jsonl`):

```toml
version = 1

[[components]]
kind = "observability"
enabled = true

[components.config]
version = 4
enable_full_payloads = false

[components.config.atof]
enabled = true

[[components.config.atof.sinks]]
type = "file"
output_directory = "./hermes-relay"
filename = "events.jsonl"
mode = "append"
```

On macOS or Linux, select the file and run Hermes:

```bash
export HERMES_NEMO_RELAY_PLUGINS_TOML="$PWD/relay-plugins.toml"
hermes chat --oneshot -q "Use the terminal tool to run pwd, then report the result."
```

Check the output:

```bash
wc -l ./hermes-relay/events.jsonl
tail -n 1 ./hermes-relay/events.jsonl | python3 -m json.tool
```

## Options / Props

| Output | What it contains | Choose it for |
|---|---|---|
| ATOF | Individual scope start/end events and marks, written incrementally as JSONL | Inspecting recorded fields, debugging a run, custom collectors |
| ATIF | A completed trajectory in JSON, written when the top-level agent scope closes | Offline analysis, evaluation or training datasets |
| OpenTelemetry / OTLP | Traces sent to an OTLP collector (logs and metrics configured separately) | Phoenix or another observability backend |

| OpenTelemetry projection | Use it for |
|---|---|
| `openinference` | OpenInference-compatible agent, model and tool spans (Phoenix) |
| `gen_ai` | Standard OpenTelemetry GenAI fields; omits Relay-specific attributes by default (`attribute_mappings` can add selected fields) and leaves out non-metric marks |
| `full` | Relay's scope hierarchy, metadata and non-metric marks |

| Relay plugin | What it adds | Changes live calls? |
|---|---|---|
| `observability` | ATOF and ATIF files, or OpenTelemetry export | No |
| `pii_redaction` | Removes detected sensitive values from observability copies before export | No |
| `pricing` | Estimates model-call costs from configured prices and reported usage | No |
| `resource_metrics` | CPU, memory, process, disk, network and supported GPU measurements (polling is off until enabled) | No |
| `adaptive` | Prompt-cache planning, request hints, other adaptive features | Can (it can change outgoing model requests) |

NeMo Switchyard (model routing), NeMo Guardrails (tool-call checks) and Response Cache (caching) are separately installed NVIDIA plugins, not bundled with Hermes. Use releases compatible with Relay 1.0 and follow their installation instructions.

Arize Phoenix export (add under the existing observability component; start Phoenix with `docker run -d --rm --name hermes-relay-phoenix -p 127.0.0.1:6006:6006 arizephoenix/phoenix:latest`):

```toml
[components.config.opentelemetry]
enabled = true

[[components.config.opentelemetry.endpoints]]
type = "openinference"
endpoint = "http://127.0.0.1:6006/v1/traces"
transport = "http_binary"
service_name = "hermes-agent"

[components.config.opentelemetry.endpoints.resource_attributes]
"openinference.project.name" = "hermes-relay"
```

ATIF trajectories:

```toml
[components.config.atif]
enabled = true
agent_name = "Hermes Agent"
model_name = "unknown"
output_directory = "./hermes-relay"
filename_template = "trajectory-{session_id}.json"
```

Redact common values from exports (a second component in the same file):

```toml
[[components]]
kind = "pii_redaction"
enabled = true

[components.config]
version = 1

[[components.config.profiles]]
mode = "builtin"
priority = 80

[components.config.profiles.builtin]
action = "redact"
detector = "email"

[[components.config.profiles]]
mode = "builtin"
priority = 90

[components.config.profiles.builtin]
action = "redact"
detector = "api_key"
```

Load a dynamic plugin (manifest path is relative to the configuration file; plugin fields go under `[plugins.dynamic.config]`):

```toml
[[plugins.dynamic]]
manifest = "./plugins/example/relay-plugin.toml"
```

Continuous gateway sessions (rotate the Relay session scope; the defaults leave segmentation disabled):

```yaml
gateway:
  telemetry:
    session_segments:
      on_compaction: false
      max_turns: 0
```

Hermes's optional shared metrics (bounded usage counters, separate from Relay exporters):

```yaml
telemetry:
  shared_metrics:
    enabled: true
    send: false
```

Migrate an older setup:

```bash
hermes migrate relay
hermes migrate relay --all-profiles
```

## Notes

- NeMo Relay is not the same as [Hermes Relay](../messaging/relay.md) (connects a Hermes gateway to messaging platforms).
- Hermes uses `nemo-relay>=1.0,<2`, installed on Python 3.14 for macOS (Apple silicon), Linux (glibc and musl, x86_64 or ARM64) and Windows (x86_64 or ARM64). Intel Macs and Android/Termux are not supported; a missing Relay binding does not prevent Hermes from running, but recording and middleware are unavailable.
- Relay records work passing through the `AIAgent` conversation path (CLI, TUI, Desktop, dashboard, ACP, messaging gateway, API server, scheduled and batch jobs, the Python library). Trace names include `hermes.session`, `hermes.turn`, `hermes.logical_llm_call` (with a child per provider attempt, such as `openai.chat_completions`) and tool scopes such as `terminal`. Slash commands, message delivery, voice transcription and scheduler bookkeeping are not recorded; an external MCP server call records only the Hermes-level request and result.
- Besides observability, model and tool calls run through Relay middleware, which configured plugins can use to inspect or modify requests and results.
- Relay plugins are separate from Hermes plugins: configure them in Relay's `plugins.toml`, not with `hermes plugins enable`. Observability redaction changes exported copies only, and does not sanitize response-cache contents.
- Configuration: without an override Relay reads its user file and then its system file; `HERMES_NEMO_RELAY_PLUGINS_TOML` replaces the user file (the system file still takes precedence). Relative output paths use Hermes's working directory (use absolute paths for services). Removing the override does not turn off a user or system exporter; `OTEL_SDK_DISABLED=true` disables Relay's OTLP exporters but not ATOF or ATIF. The first hosted agent initializes one Relay plugin host per process, so agents in a process share middleware, exporter destinations, plugin code and credentials; use separate Hermes processes for different destinations or trust settings. Restart Hermes after changing configuration; `hermes doctor` shows the effective paths and validation findings.
- With the observability component enabled, standard OTLP endpoint environment variables can configure automatic export without an explicit endpoint block; explicit endpoints and automatic exporters can coexist. Different projections must use separate destinations.
- Privacy: ATOF, ATIF and OpenTelemetry can include prompts, responses, tool arguments and results, working directories, metadata and error details. `enable_full_payloads = false` reduces repeated history, not sensitive content. The Phoenix example binds to localhost with no authentication.
- Enforcement coverage: Hermes can continue without Relay plugins after initialization fails, and skips managed recording and middleware for a later overlapping turn in one session or a model/tool call nested inside an active managed callback. Do not treat this integration as the only security boundary.
- Migration: the former `observability/nemo_relay` Hermes plugin and the `HERMES_NEMO_RELAY_ATOF_*` / `HERMES_NEMO_RELAY_ATIF_*` variables are no longer the configuration path. `hermes update` migrates supported legacy variables; `hermes migrate relay` writes `<hermes home>/relay-plugins.toml`, sets the override in that agent's `.env` and comments out the old variables. Remove the former plugin entry from `plugins.enabled` yourself.
- Shared metrics `send: false` does not disable Relay exporters; configuring a Relay exporter does not enable shared metrics.
- Source: https://hermesagent.com/docs/integrations/nemo-relay (pinned to v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23; condensed, Windows PowerShell variants and the troubleshooting table are not reproduced; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24)

### v1.0.8 additions

- Requires Relay 1.0 (`nemo-relay>=1.0,<2`).
- Upgrading from Relay 0.11 (test the new configuration and plugins before switching traffic; a 1.0 deployment cannot be downgraded to 0.11):
  - Review existing `gen_ai` `attribute_mappings`: Relay 1.0 now exports those mapped fields.
  - Replace native and worker plugin bundles with releases built for Relay 1.0; older bundles cannot load.
  - If you made an ID-specific exception for an unsigned plugin, add the approved `artifact_sha256` to that trust rule.
  - Remove built-in `nemo_guardrails` components. The separate Guardrails plugin checks tool calls through a hooks server; it does not replace the old model input/output checks.
  - Move `adaptive.response_cache` settings to the separate Response Cache plugin; leaving the old section in place fails validation.
  - If a custom pricing catalog defines cache-write prices, replace `cache_write_per_million` and `cache_write_1h_per_million` with `cache_write_rates`.

## Related

- [Built-in Plugins](../features/built-in-plugins.md)
- [Integrations Overview](./overview.md)
