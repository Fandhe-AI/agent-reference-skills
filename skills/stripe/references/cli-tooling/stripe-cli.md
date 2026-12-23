# Stripe CLI

Command-line tool for building, testing, and managing Stripe integrations in a sandbox environment. Supports API calls, webhook testing, event triggering, and log streaming.

## Signature / Usage

```bash
# Install (macOS)
brew install stripe

# Install (npm, cross-platform; Node.js >= 18)
npm install -g @stripe/cli
# docs page form: npm i -g @stripe/cli@latest

# Authenticate
stripe login

# Forward webhook events to a local endpoint
stripe listen --all-snapshot --forward-to localhost:4242/webhooks

# Trigger a test event
stripe trigger payment_intent.succeeded

# Stream API request logs
stripe logs tail
```

## Options / Props

### `stripe listen`

| Flag | Description |
|------|-------------|
| `--forward-to <url>` | Forward events to a local endpoint; requires `--events`, `--all-snapshot` or `--all-thin` |
| `--forward-connect-to <url>` | Forward connected account events (defaults to the `--forward-to` URL); same requirement |
| `--events <list>` | Comma-separated snapshot and/or thin event types; the `*` wildcard isn't supported |
| `--all-snapshot` | Listen for all snapshot events |
| `--all-thin` | Listen for all thin events |
| `--events-from <value>` | `@self`, `@accounts` or `all` (default) |
| `--skip-verify` | Disable HTTPS certificate verification (for local self-signed certs) |
| `--load-from-webhooks-api` | Listen for events based on the webhook endpoints configured in the Dashboard and API |
| `--thin-events <list>` | Deprecated; use `--events` or `--all-thin` |
| `--forward-thin-to <url>` | Deprecated; use `--forward-to` with `--all-thin` or `--events` |

### `stripe login`

| Flag | Description |
|------|-------------|
| `--interactive` | Enter an API key manually when a browser can't be opened |
| `--non-interactive` | Print the browser URL, verification code and next command as JSON, then exit |
| `--complete <poll-url>` | Poll the URL from the `next_step` output until access is approved |
| `--new-session` | Revoke the current authentication and log in to a new session |

`--api-key <key>` is a global flag that overrides the local configuration for one-off commands.

### `stripe trigger`

| Argument | Description |
|----------|-------------|
| `<event>` | Event name to trigger (e.g., `payment_intent.succeeded`, `checkout.session.completed`) |

### Global API version flags

| Flag | Description |
|------|-------------|
| `--stripe-version <version>` | Use a specific API version |
| `--latest` | Use the latest API version |

### Other commands

| Command | Description |
|---------|-------------|
| `stripe agent setup` | Detect AI coding harnesses (Claude Code, Codex, Cursor, Grok, Kiro, OpenClaw) and install the Stripe plugin, skills and MCP server. Flags: `--client`, `--force`, `--json`, `--status`, `-y` |
| `stripe docs <path>` | Read a docs.stripe.com page (for example `/payments`). Flags: `--no-pager`, `--non-interactive` |
| `stripe docs api <resource\|METHOD path\|event>` | Look up API reference by resource, HTTP method and path, or event type |
| `stripe docs search <query>` | Search docs.stripe.com by keyword or phrase |
| `stripe sandbox create` / `stripe sandbox claim` | Without a login, provision a temporary sandbox with test keys (`--email` or `--from-git`) and claim it within 7 days. See Notes for the logged-in behavior |

## Notes

- Script installs auto-update within the same major version; disable with `STRIPE_NO_AUTO_UPDATE=1` or `auto_update = false` in `~/.config/stripe/config.toml`. (Source: https://docs.stripe.com/stripe-cli/install)
- Running `stripe listen` outputs a **webhook signing secret** to use for local signature verification.
- Forwarding with `--forward-to` or `--forward-connect-to` requires `--events`, `--all-snapshot` or `--all-thin`; otherwise the command exits with an error. `--events '*'` is rejected, and one URL can't receive both snapshot and thin events. The official webhooks guide requires Stripe CLI v1.51.0 or later for `--all-snapshot`. (Source: https://docs.stripe.com/cli/listen, https://docs.stripe.com/webhooks, https://github.com/stripe/stripe-cli/blob/v1.57.0/pkg/cmd/listen.go, retrieved 2026-12-24)
- `stripe login` stores credentials in the operating system's secure credential store (when available) and refreshes the session automatically. For CLI versions newer than v1.50.0, an Administrator or IAM Admin must first enable CLI access (Dashboard: Settings > Team and security > MCP and CLI access). If already authenticated, `stripe login` keeps the current session. (Source: https://docs.stripe.com/cli/login, retrieved 2026-12-24)
- `stripe sandbox create <name>` while logged in with a live account creates a sandbox under that account, copying its settings and data unless `--create-blank --country <code>` is passed; with an API key login it opens the sandbox management page. In the v1.57.0 source the command is named `sandboxes` with `sandbox` as an alias; the docs use `sandbox`. (Source: https://docs.stripe.com/cli/sandbox, https://github.com/stripe/stripe-cli/blob/v1.57.0/pkg/cmd/sandbox.go, retrieved 2026-12-24)
- Shell in Stripe Workbench is built on the same commands as Stripe CLI but cannot forward events to a local endpoint.
- Windows antivirus scanners may flag the binary as a false positive; this is a known issue.
- Use `stripe <command> --help` to view options for any specific command.

## Related

- [testing.md](./testing.md)
