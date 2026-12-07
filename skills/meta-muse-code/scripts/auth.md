---
source: https://dev.meta.ai/docs/muse-code/auth
---

# Auth

Sign in, store an API key, authenticate in CI, sign out, and check subscription usage.

## Signature / Usage

### Sign in on first run

```bash
muse
```

Choose a browser sign-in or paste an API key. Reopen these options from an interactive session with `/login`.

### Use an API key from the environment

```bash
export META_API_KEY="<your-key>"
```

### Store an API key

```bash
muse auth set
```

### Authenticate in CI

```bash
META_API_KEY="$MUSE_KEY" muse exec "Run the test suite and summarize failures."
```

`MUSE_KEY` comes from your CI secret store.

### Sign out

```bash
muse logout
```

> **Warning**: `muse logout` clears the stored browser session and any stored key, but does not unset an exported `META_API_KEY`. Remove that from your shell or secret store separately.

### Check subscription usage

```bash
muse usage
```

Shows the five-hour and weekly allowance and reset times without starting a model turn.

### Open plan management

`/upgrade`

Run it in an interactive session to open Accounts Center in your browser.

## Notes

- Key priority: `META_API_KEY` first, then a stored key, then a stored browser session.
- Meta Managed Account (MMA) users must use an API key; the browser sign-in flow is not available to them.
- 3D asset creation requires a subscription and is not available with pay-as-you-go API keys.
- Muse Code is separate from Claude Code, OpenAI Codex and OpenCode; their credentials do not apply here.
- Source: https://dev.meta.ai/docs/muse-code/auth (retrieved 2026-12-07)

## Related

- [install.md](./install.md)
- [headless-ci.md](./headless-ci.md)
- [../references/getting-started/authentication.md](../references/getting-started/authentication.md)
