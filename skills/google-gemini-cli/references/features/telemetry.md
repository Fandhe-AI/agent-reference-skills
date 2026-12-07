---
source: https://geminicli.com/docs/cli/telemetry
---

# Observability with OpenTelemetry

Gemini CLI has built-in OpenTelemetry support, producing logs, metrics, and traces for every agent interaction. Data can be exported to any OpenTelemetry backend (Google Cloud, Jaeger, Prometheus, Datadog, etc.).

## Signature / Usage

Direct export to Google Cloud (recommended) in `.gemini/settings.json`:

```json
{
  "telemetry": {
    "enabled": true,
    "target": "gcp"
  }
}
```

Local file-based telemetry for development and debugging:

```json
{
  "telemetry": {
    "enabled": true,
    "target": "local",
    "outfile": ".gemini/telemetry.log"
  }
}
```

## Options / Props

Controlled through `.gemini/settings.json`; environment variables can override these settings.

| Setting | Environment Variable | Description | Values | Default |
| --- | --- | --- | --- | --- |
| `enabled` | `GEMINI_TELEMETRY_ENABLED` | Enable or disable telemetry | `true`/`false` | `false` |
| `traces` | `GEMINI_TELEMETRY_TRACES_ENABLED` | Enable detailed attribute tracing | `true`/`false` | `false` |
| `target` | `GEMINI_TELEMETRY_TARGET` | Where to send telemetry data | `"gcp"`/`"local"` | `"local"` |
| `otlpEndpoint` | `GEMINI_TELEMETRY_OTLP_ENDPOINT` | OTLP collector endpoint | URL string | `http://localhost:4317` |
| `otlpProtocol` | `GEMINI_TELEMETRY_OTLP_PROTOCOL` | OTLP transport protocol | `"grpc"`/`"http"` | `"grpc"` |
| `otlpHeaders` | `GEMINI_TELEMETRY_OTLP_HEADERS` | Custom headers for OTLP exporter requests | JSON/`key=value` | - |
| `outfile` | `GEMINI_TELEMETRY_OUTFILE` | Save telemetry to file (overrides `otlpEndpoint`) | file path | - |
| `logPrompts` | `GEMINI_TELEMETRY_LOG_PROMPTS` | Include prompts in telemetry logs | `true`/`false` | `true` |
| `useCollector` | `GEMINI_TELEMETRY_USE_COLLECTOR` | Use external OTLP collector (advanced) | `true`/`false` | `false` |
| `useCliAuth` | `GEMINI_TELEMETRY_USE_CLI_AUTH` | Use CLI credentials for telemetry (GCP target only) | `true`/`false` | `false` |
| - | `GEMINI_CLI_SURFACE` | Optional custom label for traffic reporting | string | - |

### Google Cloud telemetry prerequisites

1. Set your Google Cloud project ID. To send telemetry to a separate project (macOS/Linux):

```bash
export OTLP_GOOGLE_CLOUD_PROJECT="your-telemetry-project-id"
```

Windows (PowerShell):

```powershell
$env:OTLP_GOOGLE_CLOUD_PROJECT="your-telemetry-project-id"
```

To send telemetry to the same project as inference (macOS/Linux):

```bash
export GOOGLE_CLOUD_PROJECT="your-project-id"
```

Windows (PowerShell):

```powershell
$env:GOOGLE_CLOUD_PROJECT="your-project-id"
```

2. Authenticate with Google Cloud. Method A: Application Default Credentials (ADC), for service accounts or standard `gcloud` authentication. For user accounts:

```bash
gcloud auth application-default login
```

For service accounts (macOS/Linux):

```bash
export GOOGLE_APPLICATION_CREDENTIALS="/path/to/your/service-account.json"
```

Windows (PowerShell):

```powershell
$env:GOOGLE_APPLICATION_CREDENTIALS="C:\path\to\your\service-account.json"
```

Method B: CLI Auth (direct export only), the simplest method for local users; Gemini CLI uses the same OAuth credentials you used for login. Set `useCliAuth: true`:

```json
{
  "telemetry": {
    "enabled": true,
    "target": "gcp",
    "useCliAuth": true
  }
}
```

3. Ensure your account or service account has these IAM roles: Cloud Trace Agent, Monitoring Metric Writer, Logs Writer.
4. Enable the required Google Cloud APIs:

```bash
gcloud services enable \
  cloudtrace.googleapis.com \
  monitoring.googleapis.com \
  logging.googleapis.com \
  --project="$OTLP_GOOGLE_CLOUD_PROJECT"
```

### Viewing Google Cloud telemetry

- Logs: Logs Explorer (https://console.cloud.google.com/logs/)
- Metrics: Metrics Explorer (https://console.cloud.google.com/monitoring/metrics-explorer)
- Traces: Trace Explorer (https://console.cloud.google.com/traces/list)

A pre-configured Google Cloud Monitoring dashboard is available under Google Cloud Monitoring Dashboard Templates as "Gemini CLI Monitoring".

### Client identification

Gemini CLI includes identifiers in its `User-Agent` header (a prefix, plus a "surface" tag in the parenthetical metadata).

| Environment | User-Agent Prefix | Surface Tag |
| --- | --- | --- |
| Gemini Code Assist (Agent Mode) | `GeminiCLI-a2a-server` | `vscode` |
| Zed (via ACP) | `GeminiCLI-acp-zed` | `zed` |
| XCode (via ACP) | `GeminiCLI-acp-xcode` | `xcode` |
| IntelliJ IDEA (via ACP) | `GeminiCLI-acp-intellijidea` | `jetbrains` |
| Standard Terminal | `GeminiCLI` | `terminal` |

Example User-Agent: `GeminiCLI-a2a-server/0.34.0/gemini-pro (linux; x64; vscode)`

Custom identification via `GEMINI_CLI_SURFACE` (macOS/Linux):

```bash
export GEMINI_CLI_SURFACE="my-custom-tool"
```

Windows (PowerShell):

```powershell
$env:GEMINI_CLI_SURFACE="my-custom-tool"
```

When set, the value appears at the end of the `User-Agent` parenthetical: `GeminiCLI/0.34.0/gemini-pro (linux; x64; my-custom-tool)`

## Notes

- For boolean environment variables like `enabled`, setting the variable to `true` or `1` enables the feature.
- `useCliAuth` requires direct export (in-process exporters) and cannot be used when `useCollector` is `true`; if both are enabled, telemetry is disabled.
- Local telemetry: view logs and metrics in `.gemini/telemetry.log`. For advanced local setups (Jaeger or Genkit), see the Local development guide in the official docs.
- Common attributes on all data: `session.id`, `installation.id`, `active_approval_mode`, and `user.email` (when authenticated).
- This is Gemini CLI's own telemetry (`gemini_cli.*`), distinct from the telemetry of Claude Code (anthropic-claude-code-admin), OpenAI Codex (openai-codex) and OpenCode (opencode-usage).
- Source: https://geminicli.com/docs/cli/telemetry (v0.72.1, retrieved 2026-12-07)

## Related

- [Telemetry logs](./telemetry-logs.md)
- [Telemetry metrics and traces](./telemetry-metrics-traces.md)
- [ACP mode](./acp-mode.md)
