# vercel oidc-policies

Manage your team's OIDC policies. A policy lets a workload, such as a GitHub Actions job, exchange the OIDC token its provider issues for a short-lived access token for a Vercel built-in app: Vercel CLI, Turborepo CLI, or Vercel Container Registry. Alias: `vercel oidc-policy`.

## Signature / Usage

```bash
vercel oidc-policies
vercel oidc-policies list --app vercel-cli
vercel oidc-policies list --app vercel-container-registry --json
vercel oidc-policies inspect pol_example
vercel oidc-policies inspect pol_example --json
vercel oidc-policies create --name deploy-web \
  --issuer https://token.actions.githubusercontent.com \
  --claim aud=https://github.com/acme --claim repository=acme/web \
  --command deploy --command "env pull (production)" \
  --project web
vercel oidc-policies create --app vercel-container-registry --name push-images \
  --issuer https://token.actions.githubusercontent.com \
  --claim aud=https://github.com/acme --claim repository=acme/images \
  --access read-write --project images
vercel oidc-policies update pol_example \
  --claim aud=https://github.com/acme --claim repository=acme/web \
  --claim ref=refs/heads/main
vercel oidc-policies delete pol_example
vercel oidc-policies delete pol_example --confirm-name pol_example
```

```bash
POLICY_ID=$(vercel oidc-policies create --app turborepo-cli \
  --issuer https://token.actions.githubusercontent.com \
  --claim aud=https://github.com/acme --claim repository=acme/monorepo)
```

```bash
vercel oidc-policies create --app turborepo-cli \
  --issuer https://token.actions.githubusercontent.com \
  --claim aud=https://github.com/acme \
  --claim repository=acme/web \
  --claim ref=refs/heads/main --claim ref=refs/heads/release
```

## Options / Props

| Subcommand | Description |
|------------|-------------|
| `list` | List OIDC policies. Alias: `ls`. Default when no subcommand is given |
| `inspect` | Show a policy, including the permissions it grants |
| `create` | Create a policy |
| `update` | Change a policy |
| `delete` | Delete a policy. Aliases: `rm`, `del` |

Use a policy ID (`pol_...`) from `list` wherever a command takes `<oidc-policy>`. Every subcommand accepts `--json`.

### Apps (`--app`)

| `--app` | What the policy allows | Projects |
|---------|------------------------|----------|
| `vercel-cli` (default) | The Vercel CLI commands passed with `--command`; the policy grants the permissions those commands need | `--project`, or all projects |
| `vercel-container-registry` | `--access read` to pull images (default), or `--access read-write` to pull and push | `--project`, or all projects |
| `turborepo-cli` | Reading from and writing to Vercel Remote Cache | None; applies to the whole team and takes no `--project` |

Passing an option that belongs to another app (such as `--access` for a Vercel CLI policy) fails before any request is sent.

### list

| Option | Description |
|--------|-------------|
| `--app` | Only list policies for one app: `vercel-cli`, `turborepo-cli`, or `vercel-container-registry` |
| `--json` | Write a JSON object with `oidcPolicies` to stdout |

### create

| Option | Required | Description |
|--------|----------|-------------|
| `--app` | No | `vercel-cli`, `turborepo-cli`, or `vercel-container-registry`. Defaults to `vercel-cli` |
| `--issuer` | Yes | Issuer URL of the OIDC tokens to trust. An `https://` URL without query string or fragment |
| `--claim` | Yes | A claim the token must present, as `NAME=VALUE`. Repeatable. Must include `aud` |
| `--name` | No | A name for the policy |
| `--command` | For `vercel-cli` | A Vercel CLI command the policy allows, such as `deploy` or `"env pull (production)"`. Repeatable |
| `--access` | No | `vercel-container-registry` only. `read` or `read-write`. Defaults to `read` |
| `--project`, `-p` | No | Comma-separated project names or IDs. Defaults to all projects, current and future. Not for `turborepo-cli` |
| `--json` | No | Return the created policy and an `outcome` of `created` |

### update

| Option | Description |
|--------|-------------|
| `--name` | Rename the policy |
| `--claim` | Replace all of the claims. Repeatable. Must include `aud` |
| `--command` | `vercel-cli` only. Replace all of the commands. Repeatable |
| `--access` | `vercel-container-registry` only. `read` or `read-write` |
| `--project`, `-p` | Replace the projects with a comma-separated list. Not for `turborepo-cli` |
| `--all-projects` | Apply the policy to all projects, current and future. Cannot be combined with `--project`. Not for `turborepo-cli` |
| `--json` | Return the updated policy and an `outcome` of `updated` |

### delete

| Option | Description |
|--------|-------------|
| `--confirm-name` | Approve the deletion by passing the policy ID |
| `--json` | Return the deleted policy and an `outcome` of `deleted` |
| `--yes`, `-y` | Deprecated. Use `--confirm-name` instead. AI agents cannot approve a deletion with `--yes` |

## Notes

- Release notes (vercel@66.6.0): `vercel oidc-policies` was added as a hidden command to list, inspect, create, update, and delete a team's OIDC policies for Vercel CLI, Turborepo CLI, and Vercel Container Registry. It works with app tokens, including ones that cannot read their team.
- Sign in with `vercel login` or authenticate with a token. Managing OIDC policies requires a team member's credentials, so an access token from an OIDC exchange cannot run this command. Commands use your current team; pass the global `--scope` option to select another.
- Claims: each policy trusts tokens from one issuer. Values match exactly; repeat `--claim` with the same name to allow more than one value. Every policy must match `aud` plus at least one claim identifying the workload, such as `repository` for GitHub Actions. For GitHub Actions the issuer is `https://token.actions.githubusercontent.com` and the default audience is the repository owner's URL, such as `https://github.com/acme`; if the workflow requests a custom audience, use that value for `aud`.
- Command names match those in the dashboard's Vercel CLI policy form; the API rejects unrecognized names.
- After a successful `create` the CLI prints the new policy ID to stdout. Its confirmation leaves out the claims (which can name private repositories), so it is safe in CI logs.
- `inspect` shows app, issuer, claims, projects, and Permissions. For a Vercel CLI policy these are derived by the API from the commands and can allow more than the commands selected. Text output shows the first five permissions; use `--json` for all.
- `update` replaces only the parts you pass. You cannot change a policy's app or issuer; create a new policy instead.
- The CLI omits this command from `vercel --help`; run `vercel oidc-policies --help` for its options
- When stdout isn't a terminal, `list` writes tab-separated rows with a header row
- The command doesn't set a policy's token lifetime (set it in the dashboard policy form); updating a policy keeps the lifetime
- After deleting a policy, workloads that matched it can no longer exchange their OIDC tokens. In a terminal the CLI asks to confirm; in a script pass the policy ID again with `--confirm-name`.
- Source: https://vercel.com/docs/cli/oidc-policies (fetched 2026-12-26)
- Source: https://vercel.com/docs/cli/release-notes (fetched 2026-12-10)

## Related

- [login.md](./login.md)
- [global-options.md](./global-options.md)
