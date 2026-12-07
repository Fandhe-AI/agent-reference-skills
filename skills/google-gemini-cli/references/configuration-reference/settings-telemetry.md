---
source: https://geminicli.com/docs/reference/configuration
---

# telemetry

Configures logging and metrics collection for Gemini CLI. The source points to the Telemetry documentation for more information.

## Signature / Usage

Snippet taken from https://geminicli.com/docs/reference/configuration (Example `settings.json`).

```json
  "telemetry": {
    "enabled": true,
    "target": "local",
    "otlpEndpoint": "http://localhost:4317",
    "logPrompts": true
  },
```

## Options / Props

Properties of the `telemetry` object:

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `enabled` | boolean | — | Whether or not telemetry is enabled. |
| `traces` | boolean | — | Whether detailed traces with large attributes (like tool outputs and file reads) are captured. Defaults to `false`. |
| `target` | string | — | The destination for collected telemetry. Supported values are `local` and `gcp`. |
| `otlpEndpoint` | string | — | The endpoint for the OTLP Exporter. |
| `otlpProtocol` | string | — | The protocol for the OTLP Exporter (`grpc` or `http`). |
| `otlpHeaders` | object | — | Custom headers to send with OTLP Exporter requests. |
| `logPrompts` | boolean | — | Whether or not to include the content of user prompts in the logs. |
| `outfile` | string | — | The file to write telemetry to when `target` is `local`. |
| `useCollector` | boolean | — | Whether to use an external OTLP collector. |

## Notes

- Environment variables `GEMINI_TELEMETRY_*` and `OTLP_GOOGLE_CLOUD_PROJECT` override these settings; see the environment variables page.
- Source: https://geminicli.com/docs/reference/configuration (v0.72.1, retrieved 2026-12-07)

## Related

- [environment-variables](./environment-variables.md)
- [ide / privacy / billing](./settings-ide-privacy-billing.md)
