# vercel tokens

Manage personal Vercel authentication tokens: list, create, and revoke access tokens for the Vercel API and CLI.

## Signature / Usage

```bash
vercel tokens [subcommand]
```

```bash
vercel tokens list --json
vercel tokens create "CI deploy"
vercel tokens create "Preview deploy bot" --project prj_abc123
vercel tokens
vercel tokens create "GitHub Actions deploy"
vercel tokens revoke tok_abc123
```

## Options / Props

| Name | Description |
|------|-------------|
| `list` (default) `--json / --limit <NUMBER> / --next <CURSOR>` | List personal tokens. `--limit` default 20, range 1-100; `--next` shows the next page (with `--json` the cursor is in `pagination.next`) |
| `create <name> --json --project <PROJECT_ID>` | Create a token; plaintext value is printed once (with `--json` read `bearerToken`). `--project` scopes it to one project ID (forwarded to the API as-is; names are not resolved) |
| `revoke <id> --json --confirm-name <token-id>` | Revoke a token by ID. In a terminal asks to confirm; pass `--confirm-name` with the token ID to approve in a script. **Without `--confirm-name`, agents are stopped, but non-agent scripts without a terminal, or with `--json`, still revoke immediately** with a deprecation warning, until the next major version. `--json` is not an approval for agents |

## Notes

- Tokens are scoped to the user account, optionally to a single project. Treat them as secrets: store in a secret manager or env var, never commit.
- Creating tokens requires a classic personal access token; OAuth sessions from `vercel login` and project-scoped tokens (some `vcp_...` values) are rejected. Set `VERCEL_TOKEN` (or pass `--token`) to a classic token.
- Full-account token (no `--project`): authenticate with a token with the Full Account scope (a team-scoped token is rejected). Project-scoped token (`--project`): authenticate with a token for the team that owns the project, or a Full Account token with the team selected (`--scope`, `VERCEL_ORG_ID`, or a linked project).
- To deploy without a token or account, run `vercel deploy --temporary` (Deploying without logging in, https://vercel.com/docs/deployments/deploy-without-logging-in).
- Release notes (vercel@67.0.0): `vercel tokens create` now creates the token for the team that the run selects, instead of a Full Account token. The team comes from `--scope` (or `scope` in `vercel.json`), from `VERCEL_ORG_ID`, from the linked project directory, or from the team saved with a stored login, in that order. A `VERCEL_ORG_ID` that is not a team ID or your account ID is an error. A run with no team creates a Full Account token as before. A run by an AI agent that cannot prompt selects its team as other commands do; without `--project`, it stops and asks for `--scope` when it cannot tell which team to use. The receipt prints the scope of the new token, and its expiry when the API sets one. `--project` works with a Full Account token when a team is selected; with no team selected, `--project` sends the request without one, because the API can take the team from the token. When the API finds no team, the command says to pass `--scope` and exits with code 2. An empty `--project` or `--scope` value is now an error, and so is `--` on the command line, because the options after it were not applied (before, they created a token with a wider scope). The command no longer repeats the create request after a network or server error.
- Earlier docs used `ls` / `add` / `rm` and `--format json`; the current official page documents `list` / `create` / `revoke` and `--json` (old aliases not confirmed).
- Release notes (vercel@69.1.0): `vercel tokens revoke` takes `--confirm-name <ID>` in place of `--yes`; `--json` no longer skips the question. Agents without `--confirm-name` get `confirmation_required` (exit `2`); scripts without a terminal, or with `--json`, still revoke without an approval until the next major, with a deprecation warning. This supersedes the earlier "with `--json` it revokes without asking" behavior.
- Source: https://vercel.com/docs/cli/tokens (fetched 2026-12-10; `revoke` and the authentication requirements re-checked 2026-12-24)
- Source: https://vercel.com/docs/cli/release-notes (fetched 2026-12-24)

## Related

- [global-options.md](./global-options.md)
- [login.md](./login.md)
