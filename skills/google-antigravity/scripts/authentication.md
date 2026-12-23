---
source: https://antigravity.google/docs/install
---

# Authentication

Commands and settings to sign in to Antigravity CLI with Application Default Credentials (ADC), a Gemini API key, `agy login`, or the ACP login flow, and to sign out.

## Signature / Usage

### Generate Application Default Credentials

```bash
gcloud auth application-default login --project {GCP_PROJECT}
```

### Enable ADC in the CLI

Optionally also set `GOOGLE_CLOUD_QUOTA_PROJECT` and `GOOGLE_CLOUD_LOCATION`.

```bash
export AGY_ADC_AUTH=true
```

To sign out of ADC on the CLI, run the following, then restart your terminal session:

```bash
unset AGY_ADC_AUTH
```

### Enable ADC in the App

Launch the App from a terminal with the following variable set, or enable `enableAdc` in `~/.gemini/config/config.json`:

```bash
export AGY_ADC_AUTH=true
```

```json
{
  "userSettings": {
    "enableAdc": true
  }
}
```

### Use a Gemini API key with the CLI

> **Warning**: Keep real keys out of shell profiles that are committed or shared. The values below are placeholders from the source.

Setting only `GEMINI_API_KEY` has no effect; the provider must also be set. First set `modelProvider` in `~/.gemini/antigravity-cli/settings.json`:

```json
{
  "modelProvider": "gemini"
}
```

Export your key (current shell only; add the same line to `~/.zshrc` or `~/.bashrc` to persist it):

```bash
export GEMINI_API_KEY="your-api-key"
```

Start the CLI:

```bash
agy
```

### Point the CLI to a custom Gemini-compatible endpoint

```bash
export GOOGLE_GEMINI_BASE_URL="https://your-endpoint.example.com"
```

### Sign out of the CLI

> **Warning**: This disconnects your account and purges saved authentication profiles from your operating system's keyring. Run it in the CLI prompt box.

```text
/logout
```

### Sign in and check status from the shell

```bash
# Open a browser to sign in
agy login

# Print the sign-in URL and paste the authorization code (for headless or SSH environments)
agy login --no-browser

# Check whether you are signed in (exits 0 if signed in, 1 otherwise)
agy login --status
```

`--no-browser` and `--status` cannot be combined.

### Sign out from the shell

> **Warning**: This clears active credentials and local cache directories.

```bash
agy logout
```

### Log in through ACP

```bash
agy acp --login
```

## Notes

- `modelProvider` accepts only `gemini`. If you unset `GEMINI_API_KEY` but leave `modelProvider` set to `gemini`, the CLI cannot start; remove `modelProvider` and restart to revert to account sign-in.
- The CLI reads the key only from `GEMINI_API_KEY` in the environment; `GOOGLE_API_KEY` and `.env` files have no effect.
- `/logout` has no effect when authenticating with `GEMINI_API_KEY` because there is no stored session to clear.
- `agy login` starts the browser sign-in from the shell. The choices made during an interactive sign-in (**Continue with Google** and its **Other billing options**, or **Use Advanced SSO** for BYOID / WIF) have no separate shell commands in the source; see the references.
- For SDK authentication commands, see `sdk-setup-and-run.md`.
- Source: https://antigravity.google/docs/install (retrieved 2026-12-23); `agy acp --login` from https://antigravity.google/docs/ide/extensions/acp (retrieved 2026-12-23)

## Related

- [Authenticate the CLI](../references/get-started/authenticate-cli.md)
- [Authenticate the CLI with a Gemini API key](../references/get-started/authenticate-cli-gemini-api-key.md)
- [ACP authentication](../references/ide/acp-authentication.md)
- [Authenticate IDE extensions](../references/get-started/authenticate-ide-extensions.md)
- [Authenticate the SDK](../references/get-started/authenticate-sdk.md)
