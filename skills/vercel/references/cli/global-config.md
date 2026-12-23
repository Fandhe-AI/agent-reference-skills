# vercel global-config

Manage Global Config stores from the CLI: list, create, inspect, update, delete, and manage items, read tokens, and backups. Renamed from Edge Config (the `vercel edge-config` alias is not confirmed in the current official page).

## Signature / Usage

```bash
vercel global-config create flags --items '{"betaUiEnabled":false,"region":"sfo1"}'
vercel global-config inspect flags
vercel global-config list --json
vercel global-config update flags --slug feature-flags
vercel global-config update flags --patch '{"items":[{"operation":"upsert","key":"betaUiEnabled","value":true}]}'
vercel global-config items flags --key betaUiEnabled
vercel global-config tokens flags --add "Production read"
vercel global-config tokens flags --remove tok_abc123 --confirm-name tok_abc123
vercel global-config backups flags --backup-version backup_version_abc123 --json
vercel global-config backups flags --restore backup_version_abc123 --confirm-name flags --effects-digest "$EFFECTS_DIGEST"
vercel global-config delete flags --confirm-name flags --scope my-team
```

## Options / Props

| Name | Description |
|------|-------------|
| `list` (default) | List Global Config stores for the current team; bare `vercel global-config` runs `list` |
| `create <slug> --items` | Create a store, optionally seeded with a JSON object of items (`add` is a deprecated alias that prints a warning) |
| `inspect <id-or-slug>` | Show store metadata; accepts the store ID (`ecfg_...`) or slug (`get` is a deprecated alias) |
| `update <id-or-slug> --slug / --patch` | Rename a store and/or batch-patch items (`--patch` takes `{"items":[...]}` or a bare array; each item needs `operation` of `create`/`update`/`upsert`/`delete`, `key`, and usually `value`) |
| `delete <id-or-slug> --confirm-name` | Delete a store |
| `items <id-or-slug> --key` | List items, or fetch one item by key |
| `tokens <id-or-slug> --add <LABEL> / --remove <ID_OR_TOKEN>` | List, create (label 1-52 chars), or revoke read tokens (`--remove` is repeatable and requires `--confirm-name` in non-interactive mode) |
| `backups <id-or-slug> --backup-version / --restore / --limit / --next` | List backups, fetch one version, or restore from one (`--limit` 0 to 50; `--next` is a pagination cursor; `--restore` cannot be combined with `--backup-version`) |
| `--json` | Output as JSON; accepted by every subcommand |
| `--confirm-name <NAME>` | Approve `delete` (store slug, or ID), `tokens --remove` (each token ID), or `backups --restore` (store) without a prompt |
| `--effects-digest <DIGEST>` | Digest from the approval preview; agents must pass it for `delete`, token revocation by value, and restore |
| `-y, --yes` | Deprecated; use `--confirm-name`. Agents cannot approve with it |

## Notes

- The Global Config SDK reads a `GLOBAL_CONFIG` env var (falls back to `EDGE_CONFIG`) containing a connection string: `https://global-config.vercel.com/<globalConfigId>?token=<token>`
- Restoring a backup replaces the live items immediately and deletes items absent from the backup
- `--json` is the documented JSON output flag on every subcommand; the `-F, --format json` form previously listed here is not confirmed in the current official docs
- `create` / `inspect` / `delete` are the current names; `add` / `get` print a deprecation warning (the twin does not list `remove` / `rm` / `ls`, which are not confirmed in current official docs)
- `tokens --add` prints the plaintext token (and its ID) once; capture it immediately
- Use `vercel global-config inspect <id-or-slug>` to look up the Global Config ID for the connection string
- Release notes (vercel@68.7.0): `delete` and `tokens --remove` now take an approval, `--confirm-name`, in place of `--yes`. `delete` names the store by its slug, or by its ID when the slug isn't one plain word. `tokens --remove` names each token ID it revokes, so approving one token can't revoke another; a token given by value can't be named, so then it names the store and an agent also passes `--effects-digest`, made from a hash of each value. Before it asks, each command shows what it removes. `global-config delete` is now severe: in a terminal you type the store's slug instead of answering y/N, and approving it without a terminal also needs an explicit team (`--scope`). `tokens --remove` asks y/N as before. Agents can no longer delete a store or revoke tokens with `--yes`; without the approval they get `confirmation_required` (exit 2), with the preview in `data.effects` and the command to run once the user approves. An agent also passes `--effects-digest` for `delete`; a store recreated under the same slug fails with `effects_changed` and nothing is removed. People and scripts keep today's exit codes and piped answers, and `--yes` still works for them with a deprecation warning until the next major (with `--format json`, the deprecation goes in the result's `warnings`). Both commands now look up the store (and `tokens --remove` its tokens) before asking, so a missing store gets its not-found error instead of `confirmation_required`; an `ecfg_...` ID is now looked up too. A `--remove` value that is neither one of the store's token IDs nor matches one of its tokens' shown characters fails with `not_found` (exit 1) and revokes nothing. A token passed to `--confirm-name` is refused (exit 2) without being repeated. The receipt reads `Revoked 2 tokens.` The official page (re-checked 2026-12-24) now shows `--confirm-name`
- Release notes (vercel@68.1.0): `vercel global-config prepare` writes snapshots of the Global Configs connected through environment variables to `.vercel/output/snapshots/global-config` (or `--output`), reading each one with its own connection token. When `VERCEL_EMBED_GLOBAL_CONFIGS_IN_ZIP=1`, `vercel build` writes both these and the flags snapshots to `.vercel/output/snapshots/{global-config,vercel-flags}`, so the files can be embedded into the deployment's functions (`vercel flags prepare --output <PATH>` writes the flags datafiles)
- Release notes (vercel@69.1.0): `vercel global-config backups --restore` takes `--confirm-name <SLUG>` in place of `--yes`; the digest covers the current items and the backup, so a change after the preview fails with `effects_changed` and restores nothing.
- Source: https://vercel.com/docs/cli/global-config (fetched 2026-12-10; approval sections re-checked 2026-12-24)
- Source: https://vercel.com/docs/cli/release-notes (fetched 2026-12-24)

## Related

- [env.md](./env.md)
