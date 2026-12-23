---
source: https://antigravity.google/docs/business/networking
---

# Enterprise and Network

Commands for Gemini Enterprise deployments: headless ADC sign-in, enterprise model selection in the CLI, collecting diagnostic logs, and trusting a corporate root certificate in VS Code.

## Signature / Usage

### Set up Application Default Credentials (headless)

Generate local ADC for your project with the Google Cloud SDK (on Linux and macOS the credentials file is `~/.config/gcloud/application_default_credentials.json`):

```bash
gcloud auth application-default login --project YOUR_PROJECT_ID
```

Enable ADC for the CLI (run `unset AGY_ADC_AUTH` to exit ADC mode; set `GOOGLE_CLOUD_LOCATION` to `global`, `us`, or `eu` to choose the location, which defaults to `global`):

```bash
export AGY_ADC_AUTH=true
```

Enable ADC for the App by launching from a terminal with `AGY_ADC_AUTH=true`, or by setting `"enableAdc": true` in `~/.gemini/config/config.json`:

```json
{
  "userSettings": {
    "enableAdc": true
  }
}
```

### Select an enterprise model in the CLI

Third-party partner models are off by default and require administrator opt-in and pay-as-you-go billing.

```bash
agy --model claude-opus-5-5-medium
agy --model claude-sonnet-5-5-medium
```

Specify a base model ID and set the reasoning level with `--effort` (requires `agy` `v1.2.11` or later):

```bash
agy --model claude-opus-5-5 --effort high
agy --model claude-sonnet-5-5 --effort high
```

Run the Orchestrator (planner and executor resolve from the administrator-enabled catalog):

```bash
agy --model gemini-pro-orchestrator
```

### Find the diagnostic log to share with support

Antigravity CLI (Linux and macOS):

```bash
~/.gemini/antigravity-cli/cli.log
```

Antigravity App (macOS):

```bash
~/Library/Logs/Antigravity/language_server.log
```

### Trust a corporate root certificate in VS Code

On macOS or Linux, set the variable and start VS Code from the same shell:

```bash
export NODE_EXTRA_CA_CERTS="$HOME/certs/corporate-root-ca.pem"
code .
```

On Windows, set it persistently, then restart VS Code:

```powershell
setx NODE_EXTRA_CA_CERTS "C:\certs\corporate-root-ca.pem"
```

## Notes

- Allowlist the documented Google API hostnames over TCP port `443` (for example `businessaicode.googleapis.com`, `aiplatform.googleapis.com`, `discoveryengine.googleapis.com`, and `cloudcode-pa.googleapis.com`; sign-in, update, mutual-TLS and regional `*.rep.googleapis.com` variants are listed in the business networking page). The source gives these as a hostname table, not as commands.
- Enable the Discovery Engine API (`discoveryengine.googleapis.com`) and the Business AI Code API (`businessaicode.googleapis.com`) in the Google Cloud console and wait about 5 minutes before purchasing Gemini Enterprise licenses; also enable the Gemini Platform API (`aiplatform.googleapis.com`) for pay-as-you-go overages or third-party models. The source gives console steps, not CLI commands.
- Model identifiers and `YOUR_PROJECT_ID` are source placeholders. In `us` or `eu` locations, keep the global `businessaicode.googleapis.com` and `cloudcode-pa.googleapis.com` endpoints reachable as well as the regional `*.rep.googleapis.com` domains (Private Service Connect regional endpoints may be needed).
- Sign-in with enterprise or BYOID / WIF accounts is interactive and has no shell command in the source.
- Source: https://antigravity.google/docs/business/networking, https://antigravity.google/docs/business/authentication, https://antigravity.google/docs/business/models, https://antigravity.google/docs/business/troubleshooting (retrieved 2026-12-23); `NODE_EXTRA_CA_CERTS` from https://antigravity.google/docs/ide/extensions/vscode (retrieved 2026-12-23)

## Related

- [Authentication](./authentication.md)
- [Authenticate IDE extensions](../references/get-started/authenticate-ide-extensions.md)
- [VS Code corporate networks](../references/ide/vscode-corporate-networks.md)
