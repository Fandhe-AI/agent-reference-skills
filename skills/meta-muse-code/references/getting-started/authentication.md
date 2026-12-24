---
source: https://dev.meta.ai/docs/muse-code/auth
---

# Authentication

Muse Code needs a Meta credential before it can call the model. On first run it prompts you to choose how to authenticate: a browser sign-in or an API key. For scripts and CI, use an API key.

To use Muse models served from your own Google Cloud project or Microsoft Azure resource instead, with your cloud provider's credentials and billing, see [Cloud Providers](./cloud-providers.md).

## Signature / Usage

The first time you run Muse Code, start it in your project:

```bash
muse
```

On first run, Muse Code prompts you to authenticate and offers two options:

- **Sign in with your browser**: opens your web browser to approve the session, then returns you to the terminal.
- **Paste an API key**: paste a Meta API key directly, without the browser flow.

Muse Code stores the credential for you and resumes where you stopped. Reopen these options any time from an interactive session with `/login`.

### Use an API key

For a non-interactive environment, or to avoid the browser flow, authenticate with an API key. Set it in the environment:

```bash
export META_API_KEY="<your-key>"
```

Or store it with:

```bash
muse auth set
```

### Authenticate in CI

A pipeline has no browser, so provide `META_API_KEY` in the environment (from your CI secret store):

```bash
META_API_KEY="$MUSE_KEY" muse exec "Run the test suite and summarize failures."
```

### Send a safety identifier

Muse Code doesn't send a safety identifier unless you set one. If Meta requires a safety identifier on the team your API key belongs to, every Muse Code request fails with `HTTP 400` and the message "This request requires an end-user identifier." Set `MUSE_SAFETY_IDENTIFIER` in the environment before you start Muse Code:

```bash
export MUSE_SAFETY_IDENTIFIER="end-user-123"
```

Muse Code sends the value as `safety_identifier` on each model request. Use a stable, privacy-preserving value for the person or service running Muse Code, such as a hash of an internal user ID, and keep it to 64 characters. Don't use an email address or username.

### Sign out

Remove the stored Meta credential with:

```bash
muse logout
```

## Options / Props

| Environment variable | Description |
| --- | --- |
| `META_API_KEY` | Meta API key. Takes priority over a stored key and a stored browser session. |
| `MUSE_SAFETY_IDENTIFIER` | Value sent as `safety_identifier` on each model request, up to 64 characters. Requires Muse Code 1.4.15 or later. |

## Notes

- MMA accounts need an API key: Meta Managed Account (MMA) users, who sign up through **Business & Enterprise** on the Model API sign-in screen, must authenticate with an API key. MMA accounts can't use the browser sign-in flow. Choose **Paste an API key** at first run, or set `META_API_KEY` in your environment.
- An API key always takes priority over a browser sign-in. Muse Code uses `META_API_KEY` if set, then a stored key, and only then a stored browser session. If an environment key hides a browser session you created, Muse Code tells you.
- `muse logout` clears the stored browser session and any stored key. It does **not** unset a `META_API_KEY` you exported in your environment. Remove that from your shell or secret store separately.
- If `MUSE_SAFETY_IDENTIFIER` is blank, Muse Code prints a warning and sends no identifier.
- Muse Code credentials are Meta credentials, separate from those of Claude Code (anthropic-claude-code-* skills), OpenAI Codex (openai-codex skill), and OpenCode (opencode-usage skill).
- Source: https://dev.meta.ai/docs/muse-code/auth (retrieved 2026-12-24)

## Related

- [Billing](./billing.md)
- [Cloud Providers](./cloud-providers.md)
- [Subscriptions](./subscriptions.md)
- [Muse Code Overview](./overview.md)
