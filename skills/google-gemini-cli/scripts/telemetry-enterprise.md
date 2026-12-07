---
source: https://geminicli.com/docs/local-development/
---

# Telemetry, Tracing, and Enterprise Settings

Commands for local tracing, Google Cloud telemetry setup, and enterprise state and settings control.

## Signature / Usage

### View traces in Genkit

```bash
npm run telemetry -- --target=genkit
```

### View traces in Jaeger

```bash
npm run telemetry -- --target=local
```

### Forward traces to Google Cloud

```bash
npm run telemetry -- --target=gcp
```

### Enable Google Cloud APIs for telemetry

```bash
gcloud services enable \
  cloudtrace.googleapis.com \
  monitoring.googleapis.com \
  logging.googleapis.com \
  --project="$OTLP_GOOGLE_CLOUD_PROJECT"
```

### Set the telemetry project

```bash
export OTLP_GOOGLE_CLOUD_PROJECT="your-telemetry-project-id"
```

```powershell
$env:OTLP_GOOGLE_CLOUD_PROJECT="your-telemetry-project-id"
```

### Isolate state per job

```bash
# Isolate state for a specific job
export GEMINI_CLI_HOME="/tmp/gemini-job-123"
gemini
```

```powershell
# Isolate state for a specific job
$env:GEMINI_CLI_HOME="C:\temp\gemini-job-123"
gemini
```

### Enforce a system settings file (PowerShell)

```powershell
Add-Content -Path $PROFILE -Value '$env:GEMINI_CLI_SYSTEM_SETTINGS_PATH="C:\ProgramData\gemini-cli\settings.json"'
```

### Tag the surface in telemetry

```bash
export GEMINI_CLI_SURFACE="my-custom-tool"
```

```powershell
$env:GEMINI_CLI_SURFACE="my-custom-tool"
```

## Notes

- The `npm run telemetry` scripts run from a checkout of the Gemini CLI repository (see local development).
- Complete the Google Cloud telemetry prerequisites (project ID, authentication, IAM roles, APIs) before using the `gcp` target.
- Collector logs are written under `~/.gemini/tmp/<projectHash>/otel/`.
- The enterprise wrapper script that exports `GEMINI_CLI_SYSTEM_SETTINGS_PATH` is a multi-line script in the official docs and is not reproduced here.
- Source: https://geminicli.com/docs/local-development/ (v0.72.1); https://geminicli.com/docs/cli/telemetry/ (v0.72.1); https://geminicli.com/docs/cli/enterprise/ (v0.72.1)

## Related

- [development.md](./development.md)
- [sandbox.md](./sandbox.md)
