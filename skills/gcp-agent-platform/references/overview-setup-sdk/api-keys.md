---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/api-keys
---

# Get a Google Cloud API key for Gemini

Authenticate to Gemini on Agent Platform with a Google Cloud API key or Application Default Credentials. Use an API key for testing and ADC for production. The page covers express mode keys (the fastest route) and standard Google Cloud API keys for existing users with a billing account.

## Signature / Usage

### Store the key in an environment variable (Linux/macOS)

Find your shell:

```bash
echo $SHELL
```

Add the export line to `.bashrc` (for `/bin/bash`) or `.zshrc` (for `/bin/zsh`):

```bash
export GOOGLE_API_KEY=YOUR_API_KEY
```

Apply the change. For `/bin/bash`:

```bash
source ~/.bashrc
```

For `/bin/zsh`:

```bash
source ~/.zshrc
```

## Notes

- Express mode API keys: the fastest route, created for you automatically in an express mode account, for developers with a `@gmail.com` Google Account, whether new to Google Cloud (a no-cost 90-day trial environment) or existing (link an existing billing account). Requests target projectless endpoints and don't generate customer-accessible Data Access (`DATA_READ`) audit logs. View and manage the keys on the **API Keys** page in Agent Studio.
- Standard Google Cloud API keys: for existing Google Cloud users with a billing account; a Google Workspace account uses a standard key or application default credentials. Standard keys attribute all requests in `DATA_READ` audit logs to a single bound service account.
- Hard coding an API key is acceptable only temporarily for initial testing; it is not secure.
- Warnings from the source: others with your key can use your project's quota and access tuned models and files; add API key restrictions to limit the surface area; use Application Default Credentials when you need per-caller audit attribution; do not check API keys into source control; client-side applications (Android, Swift, web, Dart/Flutter) risk exposing API keys, and the Google AI client SDKs are not recommended in production apps that call the API directly from mobile and web apps.
- On Windows the source says to create the `GOOGLE_API_KEY` variable in the Environment Variables settings.
- The source also shows opening `.bashrc` / `.zshrc` with `touch` and `open`, the Console path to create a key, and the API quickstart REST example (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/api-keys (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [gcp-auth.md](./gcp-auth.md)
- [express-mode-overview.md](./express-mode-overview.md)
- [authentication.md](./authentication.md)
