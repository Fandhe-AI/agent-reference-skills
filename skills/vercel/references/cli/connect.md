# vercel connect

Manage Vercel Connect connectors: discover services, create connectors, attach/detach projects, request runtime tokens, revoke tokens, add phone contacts.

## Signature / Usage

```bash
vercel connect discover [query]
vercel connect categories
vercel connect create slack --name acme-slack
vercel connect create okta --connection-method custom-server --param domain=acme.okta.com --name okta --data @credentials.json
vercel connect list --all-projects
vercel connect token slack/my-bot --subject app
vercel connect attach scl_abc123 -e production -e preview
vercel connect detach scl_abc123 --project my-app --confirm-name my-app --json
vercel connect update scl_abc123 --icon ./logo.png
vercel connect delete scl_abc123 --disconnect-all --confirm-name scl_abc123
vercel connect update scl_abc123 --triggers --trigger-input @triggers.json --json
vercel connect update scl_abc123 --no-triggers
vercel connect create resend --connection-method api-key --name resend \
  --data @key.json --triggers --trigger-input @triggers.json
vercel connect revoke-tokens scl_abc123 --my-tokens --confirm-name scl_abc123
vercel connect contacts add linq/support --phone-number +12025550123
vercel connect open scl_abc123
vercel connect requests list --status pending
vercel connect requests inspect cdr_3f2a9c1e-8b4d-4e6f-a1b2-c3d4e5f60718
vercel connect requests create --name support-bot --data @manifest.json --no-project --reason "Support triage"
vercel connect requests approve cdr_3f2a9c1e-8b4d-4e6f-a1b2-c3d4e5f60718 --revision sha256:9b1e4f07
vercel connect requests reject cdr_3f2a9c1e-8b4d-4e6f-a1b2-c3d4e5f60718 --reason "Use the shared Linear connector"
vercel connect requests withdraw cdr_3f2a9c1e-8b4d-4e6f-a1b2-c3d4e5f60718
```

## Options / Props

| Name | Description |
|------|-------------|
| `discover [query] --category / --connection-method / --target / --supports-triggers / --limit (-n) / --next / --json` | Find services you can create a connector for; `--category` (from `vercel connect categories`), `--connection-method` (e.g. `oauth`, `api-key`, `mcp`) and `--target` (e.g. `api`, `mcp`) are repeatable; `--limit` default 50, max 500 |
| `categories --json` | List service categories with service counts |
| `create <service> --name / --connection-method / --target / --param / --data / --connector-type / --triggers / --trigger-input / --trigger-event / --trigger-project / --trigger-path / --git-branch / --trigger-environment / --yes (-y) / --icon / --background-color / --accent-color / --json` | Create a connector for a service (e.g. `slack`, `notion`, `okta`, or an OAuth / MCP server URL such as `mcp.linear.app`). `--param KEY=VALUE` setup values (repeatable); `--data` JSON credentials, `@<path>` for a file or `@-` for stdin; `--connector-type` only valid with `--data`; `--trigger-input <JSON>` is the verification and registration input for trigger setup (`@<path>` for a file, `@-` for stdin; `--data` and `--trigger-input` cannot both read stdin; limited to 1 MiB; reads must finish within 30 seconds); `--trigger-*`, `--git-branch` and `--trigger-environment` require `--triggers`; `--trigger-event` is repeatable and replaces the provider's default events; `--trigger-project` defaults to the linked project; `--git-branch` and `--trigger-environment` cannot be combined |
| `list --all-projects / --type / --service / --query (-q) / --limit (-n) / --next / --json` | List connectors, default scoped to the linked project; `--type` is `slack`, `github`, `oauth`, `custom` (repeatable); `--service` repeatable |
| `token <connector> --subject <user\|app> / --installation <ID> / --scopes / --no-default-scopes / --yes (-y) / --json` | Request a runtime token (plain output is the raw token); `--installation` only with `--subject app`; without `--scopes` the connector's default scopes are requested, `--no-default-scopes` sends the request with none |
| `attach <connector> --project (-p) / --environment (-e) / --triggers / --git-branch / --trigger-environment / --trigger-path / --yes (-y) / --json` | Attach a project to a connector for one or more environments (default `production`, `preview`, `development`); `--json` requires `--yes` |
| `detach <connector> --project (-p) / --confirm-name <NAME> / --json` | Detach a project from a connector; `--confirm-name` takes the project name |
| `update <connector> --icon / --background-color / --accent-color / --triggers / --trigger-input / --no-triggers / --json` | Update connector branding or enable and disable triggers. `--triggers` enables triggers using the same setup as creation (already enabled triggers stay unchanged; supplying `--trigger-input` in that state is an error, so disable and re-enable to re-run setup); `--trigger-input <JSON>` needs `--triggers` on a connector with triggers disabled, `@<path>` for a file or `@-` for stdin; `--no-triggers` disables triggers and clears the trigger setup data; `--triggers` and `--no-triggers` cannot be combined. Enabling triggers does not add a project destination (use `attach --triggers`) |
| `delete <connector> --disconnect-all / --confirm-name <NAME> / --effects-digest <DIGEST> / --json` | Delete a connector; `--confirm-name` takes the connector ID; agents need the digest when projects are attached |
| `revoke-tokens <connector> --my-tokens / --all-tokens / --confirm-name <NAME> / --effects-digest <DIGEST> / --json` | Revoke tokens a connector issued; `--confirm-name` takes the connector ID; agents need the digest for `--all-tokens` |
| `contacts add <connector> --phone-number <PHONE> / --json` | Add a phone contact (E.164, e.g. `+12025550123`, required) that a connector may message |
| `open <connector> --json` | Open a connector in the Vercel dashboard (`--json` prints the URL) |
| `requests <list\|inspect\|create\|approve\|reject\|withdraw>` | Connector requests: connectors a teammate submits for someone who can create them to approve. See below |

### connect requests

Connect readers see the whole team's queue; others see only their own requests. Approving does not create the connector; create it from the request in the dashboard. `reject` also revokes an approval before the connector is created. Use `--scope <team-slug>` to select the team.

| Option | Subcommands | Description |
|--------|-------------|-------------|
| `--status <STATUS>` | `list` | `pending`, `approved`, `rejected`, `withdrawn`, `provisioning`, `provisioned`, or `provisioning-unknown` |
| `--mine` | `list` | Only your own requests |
| `--project <NAME_OR_ID>` | `list`, `create` | Filter by project, or request for it (`create` defaults to the linked project) |
| `--next <CURSOR>` | `list` | Next page |
| `--name <NAME>` | `create` | Required. Connector name |
| `--data <JSON>` | `create` | Required. Connect manifest; `@<path>` or `@-` for stdin keeps secrets out of shell history. Put secrets only in the connector type's encrypted fields in the `create.body` of a `create-request/v1` manifest (stored write-only) |
| `--reason <TEXT>` | `create`, `approve`, `reject` | Note for reviewers or requester (`approve` / `reject`: up to 100 characters) |
| `--no-project` | `create` | Team-level connector; can't be combined with `--project` |
| `-e, --environment <ENV>` | `create` | Environment(s), repeatable; needs a project; default production, preview, development |
| `--git-branch <BRANCH>` | `create` | Limit a preview request to one branch (implies `--environment preview`); reviewers can't create a connector from such a request |
| `--revision <REVISION>` | `approve`, `reject`, `withdraw` | Act only on this revision (`sha256:…`, at least 6 characters, from `inspect`); fails if the request changed |
| `--json` | all | JSON output |

## Notes

- Vercel Connect is generally available on all plans (changelog published 2026-08-25); the docs no longer mark the command as beta
- CLI setup works for 100+ services: `vercel connect create <service> --name ...`; run `vercel connect create <service> --help` to see products, connection methods, required credentials and runnable examples for a service
- For known services `create` reads the published connection methods and prompts for product, connection method, setup values and credentials (secrets are masked); it opens a browser only when the provider requires sign-in or app install. `--yes` skips the single-method confirmation. Inline `--data` values leak into shell history and process listings; use a file or stdin for secrets
- Connectors are identified by ID (`scl_abc123`) or UID (`slack/my-bot`)
- Detaching a project (`vercel connect detach`) removes the token-access link and also removes the project from the connector's trigger destinations (the previous version of this page said it did not)
- A connector can have up to three trigger destinations; `--git-branch` and `--trigger-environment` are mutually exclusive and only valid with `--triggers`; without either, the destination targets Production. If `--trigger-path` is omitted, Vercel derives the receiver path from the connector and project framework
- `--environment` on `attach` replaces the built-in environment defaults; existing trigger destinations' Custom Environments are preserved on the project link
- `delete` fails if projects are still attached unless `--disconnect-all` is passed
- `token` requests a user token by default; if authorization or installation is required in an interactive session the CLI opens the browser, and `--yes` allows this in non-interactive contexts
- `revoke-tokens` prompts in a terminal whether to revoke only your tokens or all; if the provider does not support revocation, a revoked token may keep working at the provider until it expires
- `contacts add` can finish successfully while verification is still pending; use `--scope <team-slug>` in non-interactive mode unless the directory is linked to a project in that team
- Renamed or not confirmed in the current official page: `remove` / `rm` (now `delete`), the `ls` alias, `--installation-id` (now `--installation`), `--trigger-branch` (now `--git-branch`), `--search` (now `--query` / `-q`), and `--format json` / `-F` (now `--json`) are not mentioned on the current page
- Trigger input is a JSON object with `verification` (values Vercel needs to verify incoming webhooks) and `registration` (values to register the webhook with the service; include it, even as `{}`, to request automatic registration where supported). Omitting `registration` when it is optional selects manual setup. Run `vercel connect create <service> --help` (or `--help --json`) for fields and an example. Manual webhook setup needs an interactive terminal (no `--json` / `--format=json`, files instead of piped stdin), and `--yes` neither chooses automatic registration nor confirms manual setup
- Release notes (vercel@68.7.0): `vercel connect delete`, `vercel connect detach`, and `vercel connect revoke-tokens` take an approval in place of `--yes`: `--confirm-name <ID>` with the connector ID for `delete` and `revoke-tokens`, and `--confirm-name <NAME>` with the project for `detach`. Before they ask, they show what goes (the connector and how many projects it disconnects, the project and its environments, or whose tokens are revoked). Agents can no longer run them with `--yes`; without `--confirm-name` they get `confirmation_required` (exit 2) with the preview in `data.effects` and the command to run once the user approves, which names the connector by its ID even when it was chosen by UID. `connect delete --disconnect-all` (with projects connected) and `connect revoke-tokens --all-tokens` also take `--effects-digest <DIGEST>` from the preview, and agents must pass it: if the projects or the connector changed since, nothing is changed and the run fails with `effects_changed` (exit 1). The `--disconnect-all` preview and digest cover every connected project across all pages, and a project list that can't be read in full stops before anyone is asked. People and scripts keep the exit codes they had without a terminal (1, or 2 with `--json`) and when they answer no (0), and `--yes` still works for them with a deprecation warning until the next major. With `--json`, the receipt adds a `warnings` entry when `--yes` is passed; `--json` without an approval no longer fails up front with `--json requires --yes` (the command looks up the connector first, so a missing one gets its not-found error, then stops without prompting); the error without a terminal names the `--confirm-name` command to run. The official page (re-checked 2026-12-24) now shows `--confirm-name` and marks `--yes` deprecated
- Release notes (vercel@68.7.0): the CLI requests user authorization when a connector requires consent to register triggers during creation or update
- `vercel connect requests` was added in vercel@68.3.0 (release notes)
- Release notes (vercel@69.2.0): `connect delete`, `detach`, and `revoke-tokens` with `--json` and without `--yes` fail with exit `2` before making any request, as before 68.7.0 (this corrects the 68.7.0 statement above that `--json` no longer fails up front). The release note names only `--yes`; the current official page approves `--json` runs with `--confirm-name` (for example `vercel connect detach scl_abc123 --project my-app --confirm-name my-app --json`), so read the up-front failure as the case with no approval.
- Source: https://vercel.com/docs/cli/connect (fetched 2026-12-26)
- Source: https://vercel.com/docs/cli/release-notes (fetched 2026-12-24)

## Related

- [mcp.md](./mcp.md)
- [integration.md](./integration.md)
