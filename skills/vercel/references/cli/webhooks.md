# vercel webhooks

Manage webhooks for your Vercel account: list, inspect, create, and remove. Beta command.

## Signature / Usage

```bash
vercel webhooks list
vercel webhooks inspect <id>
vercel webhooks create <url> --event deployment.created --event deployment.ready
vercel webhooks create <url> --event deployment.created --project prj_abc123
vercel webhooks delete hook_example --confirm-name hook_example
vercel webhooks list --json
vercel webhooks inspect <id> --json
vercel webhooks create https://example.com/webhook --event deployment.created --event deployment.ready
vercel webhooks create https://example.com/webhook --event deployment.created --project prj_abc123 --project prj_def456
vercel webhooks delete <id>
```

## Options / Props

| Name | Shorthand | Description |
|------|-----------|-------------|
| `--json` | | JSON output for `list` and `inspect` subcommands |
| `--event` | `-e` | Event type to subscribe to (repeatable); required for `create` |
| `--project` | `-p` | Limit webhook to a project ID (repeatable); default: all projects |
| `--yes` | | Skip confirmation for `delete` (deprecated in favor of `--confirm-name <ID>`; see Notes) |

## Notes

- Subcommands: `list`, `inspect`, `create`, `delete`. `get` remains a supported alias of `inspect` but prints a deprecation warning. Earlier docs used `rm` and `--format`; not confirmed on the current page.
- On `create`, the webhook secret is shown only once; save it immediately to verify `x-vercel-signature` headers
- Project must be specified by **project ID** (e.g. `prj_abc123`), not project name; find it in the dashboard (Settings, General) or with `vercel project inspect <name>`. `--project` can be repeated.
- See the official Webhooks API reference for supported event types
- By default `delete` prompts for confirmation; the docs page (re-checked 2026-12-24) shows `--confirm-name`. See the release-notes entry below. Webhook signatures can be verified with the `x-vercel-signature` header; supported events are in the Webhooks API reference (https://vercel.com/docs/webhooks/webhooks-api#supported-event-types).
- Release notes (vercel@68.0.0): `vercel webhooks delete` now takes an approval that names the webhook, `--confirm-name <ID>`, in place of `--yes`. Before it asks, it shows the webhook, its team, and the host that stops receiving events, and no longer prints the webhook's full URL. Agents can no longer delete a webhook with `--yes`. Without `--confirm-name` they get `confirmation_required` (exit 2), with the preview in `data.effects` and the command to run once the user approves. People and scripts keep today's exit codes, JSON, and piped answers, and `--yes` still works for them with a deprecation warning until the next major. The command now checks that the webhook exists before it asks for approval.
- Source: https://vercel.com/docs/cli/webhooks (fetched 2026-12-10; `delete` section re-checked 2026-12-24)
- Source: https://vercel.com/docs/cli/release-notes (fetched 2026-12-10)

## Related

- [project.md](./project.md)
