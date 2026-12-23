---
source: https://antigravity.google/docs/install
---

# Authenticate: Antigravity CLI

Sign in to `agy` with the OS keyring, a remote SSH OAuth flow, a Gemini API key, Application Default Credentials, or a Google Cloud project.

## Signature / Usage

Antigravity CLI (`agy`) uses secure credentials and token profiles to communicate with the shared agent harness.

### Local silent keyring sign-in

When launching `agy` on your local machine, the CLI attempts to access your operating system's native secure keyring (such as Apple Keychain, Linux Secret Service/dbus, or Windows Credential Manager). If a valid token profile is found, the CLI authenticates your session silently without opening a browser.

If no saved session is found:

1. Run `agy` (or run `/logout` first if you need to switch accounts).
2. Choose your sign-in method:
   - **Personal, Google Workspace, Google Cloud, or Cloud Identity accounts**: Select **Continue with Google** and pick your personal plan, Google Workspace pay-as-you-go plan, Gemini Enterprise license, or **Other billing options** to connect a Google Cloud project _(on earlier CLI versions, select **Google OAuth** for a personal account or **Use a Google Cloud project** → **Continue with Google Cloud** for business accounts)_.
   - **BYOID / Workforce Identity Federation (WIF)**: Skip **Continue with Google** (selecting it can route you to the wrong tenant). Select **Use Advanced SSO** (**Use advanced SSO config** on earlier CLI versions), enter your administrator’s provider path or URL at the **SSO Endpoint:** prompt, and press Enter.
3. Complete authentication in the web browser window that opens automatically.

### Sign in from your shell

```bash
# Open a browser to sign in
agy login

# Print the sign-in URL and paste the authorization code (for headless or SSH environments)
agy login --no-browser

# Check whether you are signed in (exits 0 if signed in, 1 otherwise)
agy login --status
```

`--no-browser` and `--status` cannot be combined.

### Remote SSH OAuth flow

When running over SSH, the CLI detects the remote connection environment. Because it cannot launch a local web browser, the CLI initiates a manual URL loop:

1. Launch `agy` in your remote terminal session.
2. The CLI detects the SSH environment and prints a unique, secure authorization URL.
3. Copy this URL and paste it into a web browser on your local machine.
4. Sign in with your approved credentials and complete the authentication.
5. The browser displays a unique alphanumeric authorization code.
6. Copy this code, return to your remote SSH terminal, and paste it into the prompt.

### Application Default Credentials (ADC)

For headless enterprise environments and automated terminal workflows, Antigravity CLI supports Google Cloud ADC:

1. Generate local ADC credentials for your project:

```bash
gcloud auth application-default login --project {GCP_PROJECT}
```

2. Enable ADC in the CLI by setting `AGY_ADC_AUTH=true` (and optionally `GOOGLE_CLOUD_QUOTA_PROJECT` and `GOOGLE_CLOUD_LOCATION`):

```bash
export AGY_ADC_AUTH=true
```

3. To sign out of ADC on the CLI, unset the environment variable (`unset AGY_ADC_AUTH`) and restart your terminal session.

### Managing your session (logging out)

Terminating your session clears active credentials and local cache directories. To disconnect your account and purge saved authentication profiles from your operating system's keyring, run `/logout` in the CLI prompt box or `agy logout` from your shell:

```bash
agy logout
```

## Options / Props

Installation flags available on the CLI installation scripts:

| Name | Type | Description |
| --- | --- | --- |
| `--skip-aliases` | flag | Bypasses shell profile alias purging (prevents the script from purging or updating legacy `agy` or `antigravity` shell aliases). |
| `--skip-path` | flag | Bypasses shell profile `PATH` appending (prevents the script from modifying your shell profile's dynamic environment variables). |

## Notes

- For a Gemini API key, see [Authenticate the CLI with a Gemini API key](./authenticate-cli-gemini-api-key.md).
- Antigravity CLI is separate from Gemini CLI (`gemini`, google-gemini-cli skill) and from Claude Code, OpenAI Codex and OpenCode.
- Source: https://antigravity.google/docs/install (retrieved 2026-12-07; only the statements changed by later releases were re-checked on 2026-12-23)

## Related

- [Install the CLI](./install-cli.md)
- [Authenticate with a Gemini API key](./authenticate-cli-gemini-api-key.md)
- [Enterprise sign-in](./enterprise-sign-in.md)
