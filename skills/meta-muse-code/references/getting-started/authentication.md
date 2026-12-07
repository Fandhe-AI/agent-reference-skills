---
source: https://dev.meta.ai/docs/muse-code/auth
---

# Authentication

Muse Code needs a Meta credential before it can call the model. On first run it prompts you to choose how to authenticate: a browser sign-in or an API key. For scripts and CI, use an API key.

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

### Sign out

Remove the stored Meta credential with:

```bash
muse logout
```

## Notes

- MMA accounts need an API key: Meta Managed Account (MMA) users, who sign up through **Business & Enterprise** on the Model API sign-in screen, must authenticate with an API key. MMA accounts can't use the browser sign-in flow. Choose **Paste an API key** at first run, or set `META_API_KEY` in your environment.
- An API key always takes priority over a browser sign-in. Muse Code uses `META_API_KEY` if set, then a stored key, and only then a stored browser session. If an environment key hides a browser session you created, Muse Code tells you.
- `muse logout` clears the stored browser session and any stored key. It does **not** unset a `META_API_KEY` you exported in your environment. Remove that from your shell or secret store separately.
- Muse Code credentials are Meta credentials, separate from those of Claude Code (anthropic-claude-code-* skills), OpenAI Codex (openai-codex skill), and OpenCode (opencode-usage skill).
- Source: https://dev.meta.ai/docs/muse-code/auth (retrieved 2026-12-07)

## Related

- [Billing](./billing.md)
- [Subscriptions](./subscriptions.md)
- [Muse Code Overview](./overview.md)
