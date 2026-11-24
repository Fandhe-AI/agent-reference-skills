---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/api-keys
---

# Get a Google Cloud API key for Gemini

Authenticate to Gemini on Agent Platform with a Google Cloud API key or Application Default Credentials. Use an API key for testing and ADC for production. The page covers express mode keys (the fastest route) and standard Google Cloud API keys for existing users with a billing account.

## Signature / Usage

### Pass the key to one command (Linux/macOS)

Do not put the key in `.bashrc` or `.zshrc`: backups and sync of those files can copy it, and every process started from the shell inherits it (Notes). Keep it in your own secret store, or in a file outside your dotfiles and synced directories that only your user can read (mode `600`). Replace `PATH_TO_KEY_FILE` with the file's full path and `YOUR_COMMAND` with the command that needs the key. Use this for early tests too, instead of hard-coding the key (Notes).

Adapted (not in the official docs): instead of an `export` line in a startup file, `GOOGLE_API_KEY` is set for `YOUR_COMMAND` only, and nothing runs if the file cannot be read or is empty (Notes). With a secret store, replace `cat -- "$API_KEY_FILE"` with the store's read command.

```bash
API_KEY_FILE="PATH_TO_KEY_FILE"
( set +x; set +a; unset KEY; KEY=$(cat -- "$API_KEY_FILE") && [ -n "$KEY" ] &&
GOOGLE_API_KEY="$KEY" YOUR_COMMAND )
```

## Notes

- Express mode API keys: the fastest route, created for you automatically in an express mode account, for developers with a `@gmail.com` Google Account, whether new to Google Cloud (a no-cost 90-day trial environment) or existing (link an existing billing account). Requests target projectless endpoints and don't generate customer-accessible Data Access (`DATA_READ`) audit logs. View and manage the keys on the **API Keys** page in Agent Studio.
- Standard Google Cloud API keys: for existing Google Cloud users with a billing account; a Google Workspace account uses a standard key or application default credentials. Per the API Keys docs (https://docs.cloud.google.com/docs/authentication/api-keys), keys bound to a service account are authorization keys; standard keys don't authenticate a principal. Source inconsistency: the source says they "attribute all requests in Data Access (`DATA_READ`) audit logs to a single bound service account"; check the key type before relying on per-service-account audit.
- The source says "For initial testing, you can hard code an API key, but this should only be temporary since it is not secure". This page deliberately does not allow it, because a key written in code can stay in commit history or editor backups.
- Warnings from the source: others with your key can use your project's quota and access tuned models and files; add API key restrictions to limit the surface area; use Application Default Credentials when you need per-caller audit attribution; do not check API keys into source control; client-side applications (Android, Swift, web, Dart/Flutter) risk exposing API keys, and the Google AI client SDKs are not recommended in production apps that call the API directly from mobile and web apps.
- On Windows the source says to create the `GOOGLE_API_KEY` variable in the Environment Variables settings; that also keeps the key for later processes, so the same caution applies.
- Adapted from the official docs: the source's Linux/macOS steps find the shell with `echo $SHELL`, open `.bashrc` or `.zshrc` with `touch` and `open`, add `export GOOGLE_API_KEY=YOUR_API_KEY`, and reload with `source ~/.bashrc` or `source ~/.zshrc`. This page does not give them as steps, because a key in a startup file can reach dotfile backups or sync and is inherited by every child process. The source gives no per-process or secret-store procedure, so where the key is kept is left to you. In the example, `set +x` stops shell tracing from printing the key, `unset KEY` and `set +a` keep `KEY` out of the environment, and only `YOUR_COMMAND` receives `GOOGLE_API_KEY`.
- The source also shows the Console path to create a key, and the API quickstart REST example (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/api-keys (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [gcp-auth.md](./gcp-auth.md)
- [express-mode-overview.md](./express-mode-overview.md)
- [authentication.md](./authentication.md)
