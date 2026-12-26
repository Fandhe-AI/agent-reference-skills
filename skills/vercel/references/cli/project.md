# vercel project

Manage Vercel Projects: list, create, inspect, update, rename, delete, pause/resume production traffic, and configure checks, protection, members, access groups, analytics, Speed Insights, Observability Plus, and OIDC tokens. Alias: `vercel projects`.

## Signature / Usage

```bash
vercel project list
vercel project list --next 1584722256178
vercel project list --update-required --json
vercel project list --query my-app
vercel project list --paused
vercel project create my-app
vercel project inspect [name]
vercel project inspect my-project
vercel project keep [project]
vercel project keep my-project --scope my-team --json
vercel project update [name] --framework nextjs --build-command "pnpm build"
vercel project update my-project --fluid-compute --node-version 24.x
vercel project update my-project --framework vite
vercel project update my-project --build-command "pnpm build" --output-directory dist
vercel project update my-project --ignore-command "git diff HEAD^ HEAD --quiet -- ."
vercel project update my-project --auto-detect build-command --auto-detect output-directory
vercel project update my-project --sandbox-region sfo1 --sandbox-failover-regions cle1,iad1
vercel project update my-project --framework other --json
vercel project pause [project]
vercel project resume [project...]
vercel project resume --all --yes --scope my-team
vercel project observability enable|disable [name]
vercel project checks [name]
vercel project checks --blocks deployment-alias
vercel project checks add my-app --file ./check.json
vercel project checks add --check-name "CI" --requires deployment-url --blocks deployment-alias
vercel project checks remove chk_abc123 my-app
vercel project access-groups [name]
vercel project access-summary [name]
vercel project dangerously-delete-immutable-static-asset _next/static/immutable/chunks/example.js
vercel project rename my-project my-renamed-project
vercel project delete my-app --confirm-name my-app --scope my-team
vercel project protection
vercel project protection my-app --json
vercel project protection status my-app --json
vercel project protection enable my-app --customer-support-code-visibility
vercel project protection enable my-app --skew --skew-max-age 604800
vercel project protection enable my-app --vercel-authentication
# paid: starts immediately with no confirmation; get approval first
vercel project buy password-protection my-app --protection-password your_password_here
vercel project cancel password-protection my-app --scope my-team
vercel project buy speed-insights-plus my-project
vercel project cancel speed-insights-plus my-project
vercel project protection enable my-app --git-fork-protection
vercel project protection enable my-app --protection-bypass
vercel project protection disable my-app --protection-bypass --protection-bypass-secret <secret>
vercel project buy priority my-project --scope my-team
vercel project cancel priority my-project --confirm-name my-project --scope my-team
vercel project members my-project --json
vercel project members add my-project user@example.com --role PROJECT_VIEWER
vercel project members remove my-project user@example.com
vercel project access-groups my-project --json
vercel project access-summary my-app --json
vercel project web-analytics my-project
vercel project web-analytics disable my-project --yes --scope my-team --json
vercel project observability disable my-project --yes --scope my-team --json
vercel project pause my-project --json
vercel project token my-project --json
```

## Options / Props

### list

| Name | Description |
|------|-------------|
| `--next` | Show the next page of results; pass the cursor the previous page prints |
| `-n, --limit` | Projects per page (default 20, maximum 100) |
| `--json` | Output the result as JSON |
| `--update-required` | Filter to projects affected by an upcoming Node.js runtime deprecation |
| `--paused` | Show only projects whose production traffic is paused |
| `-q, --query` | Search project names and domains (at most 300 projects) |
| `-a, --all` | Return all projects; omit `--limit` and `--next` |

### keep

Argument: `[project]` (linked project if omitted). Removes a temporary project's scheduled automatic deletion; applies without a confirmation prompt. Option: `--json` (also `--format=json`) prints `id`, `name`, `kept` (`true` if a scheduled deletion was removed, `false` if none was scheduled).

### protection

| Name | Description |
|------|-------------|
| `--vercel-authentication` | Enable or disable Vercel Authentication |
| `--deployment-type <TYPE>` | Deployment scope: `standard`, `all`, `preview`, `legacy-standard` (default: existing setting or `legacy-standard`) |
| `-y, --yes` | Accepted by `enable` / `disable`; both run without a prompt |
| `--password` | Deprecated. `enable` updates an existing password (no longer buys); `disable` cancels Password Protection. Use `buy` / `cancel password-protection` |
| `--protection-password <PASSWORD>` | Deprecated with `protection enable --password` (up to 72 characters); pass it to `buy password-protection` instead |
| `--customer-support-code-visibility` | Apply the action to customer support code visibility protection |
| `--skew` | Apply the action to skew protection |
| `--skew-max-age <SECONDS>` | When enabling `--skew`, max age in seconds (default 2592000, 30 days) |
| `--protection-bypass` | Apply the action to automation protection bypass secrets |
| `--protection-bypass-secret <SECRET>` | Optional bypass secret value; required when disabling bypass |
| `--git-fork-protection` | Apply the action to Git fork protection |
| `--json` | Output the result as JSON |

### update

At least one setting option is required; omitted settings are unchanged. Defaults to the linked project.

| Name | Description |
|------|-------------|
| `--framework <SLUG>` | Framework preset slug (e.g. `nextjs`); `other` clears the preset |
| `--build-command <COMMAND>` | Set the build command |
| `--dev-command <COMMAND>` | Set the development command |
| `--install-command <COMMAND>` | Set the install command |
| `--output-directory <DIR>` | Set the output directory |
| `--root-directory <DIR>` | Set the project root directory |
| `--ignore-command <COMMAND>` | Set the Ignored Build Step command. Vercel skips the build when the command exits with code `0` |
| `--git-branch <BRANCH>` | Set the production branch (the project needs a connected Git repository) |
| `--source-files-outside-root-directory` | Include source files outside the root directory during builds; `--no-source-files-outside-root-directory` excludes them |
| `--git-commit-status` / `--no-git-commit-status` | Commit status updates |
| `--git-pr-comments` / `--no-git-pr-comments` | Pull request comments |
| `--github-deployment-events` / `--no-github-deployment-events` | GitHub deployment events |
| `--require-verified-commits` / `--no-require-verified-commits` | Require verified commits |
| `--inherit-verified-commits` | Use the team's verified commit setting |
| `--repository-dispatch-events` / `--no-repository-dispatch-events` | Repository dispatch events |
| `--auto-detect <SETTING>` | Reset to automatic detection: `build-command`, `dev-command`, `install-command`, `output-directory`, `root-directory`, `ignore-command`; repeat or comma-separate; cannot combine with the explicit flag for the same setting |
| `--fluid-compute` | Turn on Fluid compute; turn off with `--no-fluid-compute` |
| `--function-cpu <TIER>` | Default function CPU and memory tier: `standard_legacy`, `standard`, `performance`, `performance_xl`; Pro or Enterprise |
| `--build-machine <TYPE>` | Build machine type: `basic`, `standard`, `enhanced`, `turbo`, `elastic`; Pro or Enterprise |
| `--elastic-concurrency` | Turn on on-demand concurrent builds; turn off with `--no-elastic-concurrency`; turning on requires Pro or Enterprise |
| `--node-version <VERSION>` | Node.js version, e.g. `24.x` or `22.x` |
| `--sandbox-region <REGION>` | Default region for sandboxes created in the project; `""` clears |
| `--sandbox-failover-regions <REGIONS>` | Ordered comma-separated failover regions; must not include the main region; `""` clears; Pro and Enterprise only (not Pro trials) |
| `-y, --yes` | Deprecated, no effect: `update` applies changes without a prompt (review settings that can affect charges first) |
| `--json` | Output the result as JSON |

### checks add

| Name | Description |
|------|-------------|
| `--file <path>` | Read the complete check definition from a JSON file |
| `--check-name <name>` | Name the new check when using individual options |
| `--requires <stage>` | `build-ready`, `deployment-url`, or `none`; required with `--check-name` |
| `--blocks <stage>` | Filter the list or set the blocking stage on creation: `build-start`, `deployment-start`, `deployment-alias`, `deployment-promotion`, or `none` |
| `--source <json>` | Integration, webhook, or Git provider source |
| `--timeout <seconds>` | Check timeout (default 300) |
| `--targets <targets>` | Comma-separated deployment targets, e.g. `production,preview` |
| `--json` | Return the result as JSON |

### dangerously-delete-immutable-static-asset

| Name | Description |
|------|-------------|
| `-p, --project <name-or-id>` | Project that owns the asset |

### priority

| Name | Description |
|------|-------------|
| `buy priority <name>` | Buy Priority (paid add-on in Public Beta; Pro or Enterprise team outside a Pro trial). The project name or ID is required; the linked directory is never used. A person must confirm the price and the Public Beta Agreement in an interactive terminal; without one the command exits non-zero and reports the interactive command to run |
| `cancel priority <name>` | Stop Priority. The charge ends with the current billing period, Firewall rules with bot or response conditions stop running, and Page Integrity turns off. Asks in a terminal, or approve with `--confirm-name` |
| `--confirm-name <NAME>` | `cancel priority`: approve without an interactive prompt by naming the project (without its team), once a person approves |
| `--json` | Output the result as JSON |
| `priority enable` / `priority disable` `[name]` | Deprecated (`priority-project` is an alias). `enable` no longer buys Priority; use `buy priority` and `cancel priority` |

### delete

| Name | Description |
|------|-------------|
| `--confirm-name <NAME>` | Project name to confirm deletion without the prompt (pass `--scope` with the team too) |

### members / access-groups

| Name | Description |
|------|-------------|
| `-q, --query` | Filter by name, username, or email (members `list`) / by name (access-groups) |
| `--limit` | Max results (1-100) |
| `--next` | Next page cursor (`members list`, `access-groups`) |
| `--role` | (members `add`, required) `ADMIN`, `PROJECT_DEVELOPER`, `PROJECT_VIEWER`, or `PROJECT_GUEST` (case-insensitive) |
| `--json` | Output the result as JSON |

### resume

| Name | Description |
|------|-------------|
| `--all` | Resume every paused project in the team; cannot combine with project names |
| `-y, --yes` | Skip the confirmation when resuming several projects; with `--all`, also pass `--scope` |
| `--json` | Output the result as JSON |

### web-analytics / observability

| Name | Description |
|------|-------------|
| `-y, --yes` | Skip the confirmation prompt for `disable` (for a team project also pass `--scope`) |
| `--json` | Output the result as JSON (does not skip the confirmation) |

### pause / access-summary

| Name | Description |
|------|-------------|
| `--json` | Output the result as JSON |

### token

| Name | Description |
|------|-------------|
| `-y, --yes` | Skip confirmation |
| `--json` | Output the result as JSON |

## Notes

- Subcommands on the current official page: `list` (default), `create`, `inspect`, `keep`, `update`, `rename`, `delete`, `dangerously-delete-immutable-static-asset`, `checks`, `protection`, `members` (alias `member`), `access-groups`, `access-summary` (needs the access groups entitlement), `buy`, `cancel`, `web-analytics`, `observability`, `pause`, `resume`, `token`. The aliases `ls`, `add`, `set`, `rm`, `summary`, `unpause` listed in earlier versions of this page are not mentioned on the current official page (not confirmed)
- `vercel project speed-insights enable` / `disable` and `protection --sso` appeared in earlier revisions; `speed-insights` is deprecated in favor of `buy` / `cancel speed-insights-plus`, and `--sso` is not mentioned on the current page
- Renamed since the previous fetch (2026-10-16): `--format json` is now `--json`; list `-f, --filter` is now `-q, --query`; list `-N, --next` is `--next`. `rm` is now documented as `delete`. Old names are not confirmed to still work
- `create` requires the name argument; names must be lowercase and can include letters, digits, `.`, `_`, `-` (no spaces)
- `keep`: in non-interactive mode, naming a project outside a linked directory requires `--scope`; missing projects and insufficient permissions exit nonzero
- `delete` deletes the project and all its deployments and cannot be undone; in a terminal it asks you to type the project name. `--confirm-name` plus `--scope` skips the prompt (use only in a deliberate script)
- `checks`: `vercel project checks [name]` lists; `checks add [name]` (e.g. `--file ./check.json`, or flags such as `--check-name`, `--requires`, `--blocks deployment-alias`); `checks remove <id> [name]`; `--blocks deployment-alias` filters the list
- `dangerously-delete-immutable-static-asset`: permanently deletes an immutable static asset for production and preview (URL serves 410 Gone for seven days, then 404; build hash salt rotates). Cannot be undone; interactive only, asks you to type the asset path, which must start with `_vercel/immutable/` or `_next/static/immutable/` with no leading slash
- `web-analytics` accepts `enable` or `disable` (default: enable). `enable` runs without a prompt (charges on Pro and Enterprise); `disable` asks for confirmation
- `buy speed-insights-plus` (Pro or Enterprise) and `buy password-protection` start the purchase immediately with no confirmation (review the pricing first; an agent should run them only after a person approves the charge). A password passed as `--protection-password` can remain in shell history and process listings; `cancel` of either also asks nothing. Speed Insights data collection continues on the free tier after cancel. `buy` / `cancel` need the project name or ID and never use the linked directory
- `observability` requires an explicit `enable`/`disable`, Pro or Enterprise, and incurs charges; `enable` runs without a prompt, `disable` asks for confirmation
- `pause` stops serving production traffic (visitors see an error page) and always requires typing the project name; run interactively. `resume` of a single project asks no confirmation; with `--all` or several paused projects it asks once. Projects that are not paused are skipped. Find paused projects with `vercel project list --paused`
- `protection`: omit the action (or `status`) to show current settings
- `members add|remove` require a Pro or Enterprise team and an existing confirmed team member (`<member>` is email, username, or user ID); both always ask for confirmation. Allowed roles depend on team role (Developers only `ADMIN`; Security `ADMIN` or `PROJECT_DEVELOPER`; Contributors any; Members and Owners already have all projects)
- Project arguments accept project name or ID (e.g. `my-app` or `prj_abc123`); defaults to linked project when omitted
- `inspect` shows details for a project by name and defaults to the linked project. `rename <name> <new-name>` renames an existing project
- For project-priced Pro teams, `cancel password-protection` ends the charge for that project with the current billing period
- `priority` (docs page): buying Priority requires a Pro or Enterprise team outside a Pro trial. On Hobby, upgrade with `vercel buy pro --scope my-team` first, then rerun `vercel project buy priority` with the same project and team scope
- `members add|remove`: invite a person first with `vercel teams invite` if they are not yet a confirmed team member
- `access-groups [name]`: `[name]` is the project (name or ID), not an access group
- To stop Speed Insights data collection, remove the instrumentation and redeploy
- `web-analytics`: on Hobby, Web Analytics is free within the documented limits; on Pro and Enterprise, enabling incurs charges
- `token` gets a development OIDC token for a project, useful from a script or CI environment without going through the dashboard
- Release notes (vercel@67.0.0, Major): `vercel project protection` now reports `protectionBypass` as `{ enabled, count }` instead of a map keyed by bypass secrets, including in JSON output. To view or copy a secret, open the project's settings in the Dashboard (Deployment Protection). Scripts that read the old map shape from `--json` must be updated
- Release notes (vercel@68.1.0): added `vercel project buy password-protection <name>` and `vercel project cancel password-protection <name>`, which buy and cancel Password Protection for a project with no confirmation, for people, scripts, and agents. `buy` takes the password with `--protection-password`, and changes it for a project that already has Password Protection. Both take the project from their arguments, never from the linked folder, and without a terminal they need an explicit team (`--scope` or `VERCEL_ORG_ID`) unless you have only one. `vercel project protection enable --password` is deprecated: for a project without Password Protection it no longer buys anything and names the buy command instead. `vercel project protection disable --password` still works and prints a warning. Help now calls SSO Protection by its name, Vercel Authentication.
- Release notes (vercel@68.1.0): added `vercel project buy priority <name>` and `vercel project cancel priority <name>`, the new names for buying and stopping Priority for a project. Priority is in public beta, so `buy` still shows the price, what it adds, and the Public Beta Agreement, and asks a person in a terminal; without one nothing is bought. `cancel` asks in a terminal and can be approved elsewhere with `--confirm-name <project>`, so agents and scripts can stop Priority once a person approves. Both take the project from their arguments, never from the linked folder, and without a terminal `cancel` needs an explicit team (`--scope` or `VERCEL_ORG_ID`) unless you have only one. The `vercel project priority` group is deprecated: `enable` no longer buys anything and names the buy command instead, and `disable` still works in a terminal and prints a warning. Firewall and metrics errors that need Priority now suggest `vercel project buy priority`
- Release notes (vercel@68.0.0): added `vercel project buy speed-insights-plus <name>` and `vercel project cancel speed-insights-plus <name>`, which buy and cancel Speed Insights Plus for a project with no confirmation, for people, scripts, and agents. Both take the project from their arguments, never from the linked folder, and without a terminal they need an explicit team (`--scope` or `VERCEL_ORG_ID`) unless you have only one. A team set by the folder's `vercel.json` is not used for them: pass `--scope`. Each result prints the command that undoes it. The `vercel project speed-insights` group is deprecated: `enable` and the bare group no longer buy anything and name the buy command instead, and `disable` still works in a terminal and prints a warning.
- Release notes (vercel@66.5.0): `vercel project list` accepts `--all` (`-a`) to read every page and return every project, as a table or with `--json`. It can't be used with `--limit` or `--next`. In human output, a list with more pages now gives the command for all pages below the `Next page` command, and both commands keep the global options of the run, such as `--scope`
- Release notes (vercel@66.0.0): `vercel project inspect` shows the Git repository that the project is connected to and its production branch, in a new Git section and in the `repository` field of the JSON output (`provider`, `name`, `productionBranch`). When the Git remotes of the current directory and the connected repository have different names, the command prints a warning (`git_repository_mismatch` in the `warnings` field of the JSON output): pushes create deployments only when they go to the connected repository
- Release notes (vercel@66.0.0): `vercel project update` gained `--git-branch`, `--ignore-command` (reset with `--auto-detect ignore-command`) and `--source-files-outside-root-directory` / `--no-source-files-outside-root-directory`. The Production Branch has its own API request, and the command sends it first. If the request for the other settings then fails, the error says that the Production Branch was already changed
- The release notes in the 65.17.0 to 68.9.0 range contain no entry that makes `vercel project ls` write to stdout, so that change is not recorded here
- Release notes (vercel@69.1.0): in a run that cannot prompt, `vercel project protection enable` / `disable` no longer link a project that only shares the folder name; without a linked or named project they stop with `not_linked` and change nothing.
- Release notes (vercel@69.4.0): `vercel project members add` shows pending and expired team invitations when it cannot assign a role.
- Release notes (vercel@69.5.0): `vercel project update --git-branch` on a project with no connected Git repository says that nothing was changed and that other settings were not sent.
- Release notes (vercel@69.10.0): `vercel project buy priority` applies the team's promotional offer for Priority, as the dashboard does. The preview shows the offer's terms instead of the charge, and the receipt and the `--json` result (`promo.applied`, `promo.freeUntil`) say it was applied. If the offer is gone when you confirm, nothing is charged and the command asks again at the regular price; with `--json` it stops with `price_changed`. If the offer can't be confirmed, nothing is charged and it stops with `service_unavailable`. If the CLI can't check for an offer, it buys at the regular price and links the project's Firewall page.
- Source: https://vercel.com/docs/cli/project (fetched 2026-12-26)
- Source: https://vercel.com/docs/cli/release-notes (fetched 2026-12-24)

## Related

- [link.md](./link.md)
- [env.md](./env.md)
- [deploy.md](./deploy.md)
