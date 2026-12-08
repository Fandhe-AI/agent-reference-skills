---
source: https://docs.grok.com/build/enterprise
---

# Auth and login

Sign in and out of the Grok Build CLIs (`grok`, `cursor-agent`, `origin`, `agent-sdk`) and supply API keys for scripts and CI.

## Signature / Usage

### grok sign in and out

Browser sign-in (opens your browser on first launch):

```bash
grok
```

Device-code sign-in for SSH sessions, containers, and headless hosts (RFC 8628). Grok prints a URL and a short user code; complete login on any device with a browser:

```bash
grok login --device-auth
```

Sign in, sign out and clear cached credentials:

```bash
grok login
grok logout
```

### API key for CI and scripts

Set `XAI_API_KEY`; no config file is needed:

```bash
export XAI_API_KEY="xai-..."
```

> **Warning**: never commit a real key. `xai-...` is a placeholder; load the real value from your secret store.

Check which login policy and configuration loaded:

```bash
grok inspect
```

### cursor-agent sign in (self-hosted workers)

```bash
cursor-agent login     # opens a browser
cursor-agent status    # the account this machine signs in as
cursor-agent logout    # clears the stored credential
```

On a headless machine, set `NO_OPEN_BROWSER=1` to print the login URL instead of opening a browser, or authenticate with an API key:

```bash
export CURSOR_API_KEY=your_api_key_here
cursor-agent worker start
```

> **Warning**: `--api-key <key>` passes a key on the command line, so another local user can read it from the process list. Prefer `CURSOR_API_KEY` or `--auth-token-file <path>`.

### Origin CLI sign in

Sign in through the browser and configure the git credential helper:

```bash
origin auth login
```

```bash
origin auth status
origin auth setup-git
origin auth logout
```

In CI, set `CURSOR_AUTH_TOKEN` or `CURSOR_API_KEY` instead of signing in. The CLI uses the first credential it finds: `CURSOR_AUTH_TOKEN`, then `CURSOR_API_KEY`, then a login stored by `origin auth login`.

> **Warning**: `origin auth token` prints the token `origin` sends with requests. Do not paste its output into logs, tickets, or chats.

### Agent SDK CLI sign in

```text
agent-sdk login [--api-key <key>] [--key-name <name>]
agent-sdk whoami [--json]
agent-sdk logout
```

`logout` removes the stored credential but doesn't revoke the key, so revoke it in the Grok Dashboard.

## Notes

- Source: https://docs.grok.com/build/enterprise (retrieved 2026-12-07)
- Source: https://docs.grok.com/build/overview (retrieved 2026-12-07)
- Source: https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/worker-reference (retrieved 2026-12-07)
- Source: https://docs.grok.com/build/agents-window/origin/cli/reference/commands (retrieved 2026-12-07)
- Source: https://docs.grok.com/build/agents-window/agent-sdk/reference/cli (retrieved 2026-12-07)
- Credential resolution in `grok`, per model: `model.api_key` > `model.env_key` > active session token > `XAI_API_KEY`.
- A pool worker cannot use a personal login; pools authenticate with a team service account key.
- Grok Build's `grok login` is unrelated to Claude Code, OpenAI Codex and OpenCode logins (see the anthropic-claude-code-*, openai-codex and opencode-usage skills).

## Related

- [Enterprise authentication](../references/terminal-ui/enterprise-authentication.md)
- [Service accounts](../references/account/service-accounts.md)
- [Origin CLI commands](../references/origin/cli-commands.md)
- [Agent SDK CLI reference](../references/agent-sdk/reference-cli.md)
