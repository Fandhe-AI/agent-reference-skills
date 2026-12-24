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
vercel project protection enable my-app --password
vercel project protection disable my-app --password
vercel project protection enable my-app --customer-support-code-visibility
vercel project protection enable my-app --skew --skew-max-age 604800
vercel project protection enable my-app --sso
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
vercel project speed-insights my-project
vercel project speed-insights disable my-project --json
vercel project observability disable my-project --yes --scope my-team --json
vercel project pause my-project --json
vercel project token my-project --json
```

## Options / Props

### list

| Name | Description |
|------|-------------|
| `--next` | Show the next page of results; pass the cursor the previous page prints |
| `--limit` | Projects per page (default 20, maximum 100) |
| `--json` | Output the result as JSON |
| `--update-required` | Filter to projects affected by an upcoming Node.js runtime deprecation |
| `--paused` | Show only projects whose production traffic is paused |
| `-q, --query` | Filter projects by name (substring match) |
| `--all`, `-a` | vercel@66.5.0 (release notes; not on the docs page): read every page and return every project, as a table or with `--json`. Can't be used with `--limit` or `--next` |

### keep

Argument: `[project]` (linked project if omitted). Removes a temporary project's scheduled automatic deletion; applies without a confirmation prompt. Option: `--json` (also `--format=json`) prints `id`, `name`, `kept` (`true` if a scheduled deletion was removed, `false` if none was scheduled).

### protection

| Name | Description |
|------|-------------|
| `--sso` | Apply the action to SSO protection |
| `--password` | Apply the action to password protection (requires an eligible plan) |
| `--protection-password <PASSWORD>` | When enabling `--password`, set the password value (maximum 72 characters) |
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
| `--git-branch <BRANCH>` | vercel@66.0.0 (release notes; not on the docs page): set the Production Branch. The project must have a connected Git repository, and the value must be a valid Git branch name |
| `--source-files-outside-root-directory` | vercel@66.0.0 (release notes; not on the docs page): turn on "Include source files outside of the Root Directory in the Build Step"; turn off with `--no-source-files-outside-root-directory` |
| `--auto-detect <SETTING>` | Reset to automatic detection: `build-command`, `dev-command`, `install-command`, `output-directory`, `root-directory`, `ignore-command`; repeat or comma-separate; cannot combine with the explicit flag for the same setting |
| `--fluid-compute` | Turn on Fluid compute; turn off with `--no-fluid-compute` |
| `--function-cpu <TIER>` | Default function CPU and memory tier, e.g. `standard` or `performance`; Pro or Enterprise |
| `--build-machine <TYPE>` | Build machine type: `basic`, `standard`, `enhanced`, `turbo`, `elastic`; Pro or Enterprise |
| `--elastic-concurrency` | Turn on on-demand concurrent builds; turn off with `--no-elastic-concurrency`; turning on requires Pro or Enterprise |
| `--node-version <VERSION>` | Node.js version, e.g. `24.x` or `22.x` |
| `--sandbox-region <REGION>` | Default region for sandboxes created in the project; `""` clears |
| `--sandbox-failover-regions <REGIONS>` | Ordered comma-separated failover regions; must not include the main region; `""` clears; Pro and Enterprise only (not Pro trials) |
| `-y, --yes` | Apply without a confirmation prompt; `--function-cpu`, `--build-machine` and `--elastic-concurrency` (charge-affecting) always ask in an interactive terminal |
| `--json` | Output the result as JSON |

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

### pause / speed-insights / access-summary

| Name | Description |
|------|-------------|
| `--json` | Output the result as JSON |

### token

| Name | Description |
|------|-------------|
| `-y, --yes` | Skip confirmation |
| `--json` | Output the result as JSON |

## Notes

- Subcommands on the current official page: `list` (default), `create`, `inspect`, `keep`, `update`, `rename`, `delete`, `dangerously-delete-immutable-static-asset`, `checks`, `protection`, `members` (alias `member`), `access-groups`, `access-summary` (needs the access groups entitlement), `web-analytics`, `speed-insights`, `observability`, `pause`, `resume`, `token`. The aliases `ls`, `add`, `set`, `rm`, `summary`, `unpause` listed in earlier versions of this page are not mentioned on the current official page (not confirmed)
- Renamed since the previous fetch (2026-10-16): `--format json` is now `--json`; list `-f, --filter` is now `-q, --query`; list `-N, --next` is `--next`. `rm` is now documented as `delete`. Old names are not confirmed to still work
- `create` requires the name argument; names must be lowercase and can include letters, digits, `.`, `_`, `-` (no spaces)
- `keep`: in non-interactive mode, naming a project outside a linked directory requires `--scope`; missing projects and insufficient permissions exit nonzero
- `delete` deletes the project and all its deployments and cannot be undone; in a terminal it asks you to type the project name. `--confirm-name` plus `--scope` skips the prompt (use only in a deliberate script)
- `checks`: `vercel project checks [name]` lists; `checks add [name]` (e.g. `--file ./check.json`, or flags such as `--check-name`, `--requires`, `--blocks deployment-alias`); `checks remove <id> [name]`; `--blocks deployment-alias` filters the list
- `dangerously-delete-immutable-static-asset`: permanently deletes an immutable static asset for production and preview (URL serves 410 Gone for seven days, then 404; build hash salt rotates). Cannot be undone; interactive only, asks you to type the asset path, which must start with `_vercel/immutable/` or `_next/static/immutable/` with no leading slash
- `web-analytics` and `speed-insights` accept `enable` or `disable` (default action: enable). `web-analytics enable` runs without a prompt (charges on Pro and Enterprise); `web-analytics disable` asks for confirmation. `speed-insights` always asks for confirmation with no skip flag; `enable` upgrades to Speed Insights Plus, `disable` downgrades to the free tier and data collection continues
- `observability` requires an explicit `enable`/`disable`, Pro or Enterprise, and incurs charges; `enable` runs without a prompt, `disable` asks for confirmation
- `pause` stops serving production traffic (visitors see an error page) and always requires typing the project name; run interactively. `resume` of a single project asks no confirmation; with `--all` or several paused projects it asks once. Projects that are not paused are skipped. Find paused projects with `vercel project list --paused`
- `protection`: activating Password Protection can incur charges and must be confirmed interactively by typing the project name; scripts and agents must hand activation to a person. Updating a password and disabling need no activation confirmation. Omit the action to show current settings
- `members add|remove` require a Pro or Enterprise team and an existing confirmed team member (`<member>` is email, username, or user ID); both always ask for confirmation. Allowed roles depend on team role (Developers only `ADMIN`; Security `ADMIN` or `PROJECT_DEVELOPER`; Contributors any; Members and Owners already have all projects)
- Project arguments accept project name or ID (e.g. `my-app` or `prj_abc123`); defaults to linked project when omitted
- `inspect` shows details for a project by name and defaults to the linked project. `rename <name> <new-name>` renames an existing project
- `protection`: for project-priced Pro teams, disabling Password Protection stops future charges for that project: `vercel project protection disable [name] --password --scope my-team`
- `priority` (docs page): enabling Priority requires a Pro or Enterprise team outside a Pro trial. On Hobby, the CLI directs you to `vercel buy pro --scope my-team` first; after upgrading, rerun your original Priority command with the same project and team scope
- `members add|remove`: invite a person first with `vercel teams invite` if they are not yet a confirmed team member
- `access-groups [name]`: `[name]` is the project (name or ID), not an access group
- `speed-insights`: the JSON `enabled` field reports the project's Plus status; data collection can continue when it is `false`. To stop automatic collection from new visits, remove Speed Insights instrumentation and redeploy. `--json` only changes the output format; the confirmation comes first
- `web-analytics`: on Hobby, Web Analytics is free within the documented limits; on Pro and Enterprise, enabling incurs charges
- `token` gets a development OIDC token for a project, useful from a script or CI environment without going through the dashboard
- Release notes (vercel@67.0.0, Major): `vercel project protection` now reports `protectionBypass` as `{ enabled, count }` instead of a map keyed by bypass secrets, including in JSON output. To view or copy a secret, open the project's settings in the Dashboard (Deployment Protection). Scripts that read the old map shape from `--json` must be updated
- Release notes (vercel@68.1.0): added `vercel project buy password-protection <name>` and `vercel project cancel password-protection <name>`, which buy and cancel Password Protection for a project with no confirmation, for people, scripts, and agents. `buy` takes the password with `--protection-password`, and changes it for a project that already has Password Protection. Both take the project from their arguments, never from the linked folder, and without a terminal they need an explicit team (`--scope` or `VERCEL_ORG_ID`) unless you have only one. `vercel project protection enable --password` is deprecated: for a project without Password Protection it no longer buys anything and names the buy command instead. `vercel project protection disable --password` still works and prints a warning. Help now calls SSO Protection by its name, Vercel Authentication. This qualifies the `protection` note above that activation is confirmed by typing the project name
- Release notes (vercel@68.1.0): added `vercel project buy priority <name>` and `vercel project cancel priority <name>`, the new names for buying and stopping Priority for a project. Priority is in public beta, so `buy` still shows the price, what it adds, and the Public Beta Agreement, and asks a person in a terminal; without one nothing is bought. `cancel` asks in a terminal and can be approved elsewhere with `--confirm-name <project>`, so agents and scripts can stop Priority once a person approves. Both take the project from their arguments, never from the linked folder, and without a terminal `cancel` needs an explicit team (`--scope` or `VERCEL_ORG_ID`) unless you have only one. The `vercel project priority` group is deprecated: `enable` no longer buys anything and names the buy command instead, and `disable` still works in a terminal and prints a warning. Firewall and metrics errors that need Priority now suggest `vercel project buy priority`
- Release notes (vercel@68.0.0): added `vercel project buy speed-insights-plus <name>` and `vercel project cancel speed-insights-plus <name>`, which buy and cancel Speed Insights Plus for a project with no confirmation, for people, scripts, and agents. Both take the project from their arguments, never from the linked folder, and without a terminal they need an explicit team (`--scope` or `VERCEL_ORG_ID`) unless you have only one. A team set by the folder's `vercel.json` is not used for them: pass `--scope`. Each result prints the command that undoes it. The `vercel project speed-insights` group is deprecated: `enable` and the bare group no longer buy anything and name the buy command instead, and `disable` still works in a terminal and prints a warning. This qualifies the `speed-insights` note above
- Release notes (vercel@66.5.0): `vercel project list` accepts `--all` (`-a`) to read every page and return every project, as a table or with `--json`. It can't be used with `--limit` or `--next`. In human output, a list with more pages now gives the command for all pages below the `Next page` command, and both commands keep the global options of the run, such as `--scope`
- Release notes (vercel@66.0.0): `vercel project inspect` shows the Git repository that the project is connected to and its production branch, in a new Git section and in the `repository` field of the JSON output (`provider`, `name`, `productionBranch`). When the Git remotes of the current directory and the connected repository have different names, the command prints a warning (`git_repository_mismatch` in the `warnings` field of the JSON output): pushes create deployments only when they go to the connected repository
- Release notes (vercel@66.0.0): `vercel project update` gained `--git-branch`, `--ignore-command` (reset with `--auto-detect ignore-command`) and `--source-files-outside-root-directory` / `--no-source-files-outside-root-directory`. The Production Branch has its own API request, and the command sends it first. If the request for the other settings then fails, the error says that the Production Branch was already changed
- The release notes in the 65.17.0 to 68.9.0 range contain no entry that makes `vercel project ls` write to stdout, so that change is not recorded here
- Release notes (vercel@69.1.0): in a run that cannot prompt, `vercel project protection enable` / `disable` no longer link a project that only shares the folder name; without a linked or named project they stop with `not_linked` and change nothing.
- Release notes (vercel@69.4.0): `vercel project members add` shows pending and expired team invitations when it cannot assign a role.
- Release notes (vercel@69.5.0): `vercel project update --git-branch` on a project with no connected Git repository says that nothing was changed and that other settings were not sent.
- Release notes (vercel@69.10.0): `vercel project buy priority` applies the team's promotional offer for Priority, as the dashboard does. The preview shows the offer's terms instead of the charge, and the receipt and the `--json` result (`promo.applied`, `promo.freeUntil`) say it was applied. If the offer is gone when you confirm, nothing is charged and the command asks again at the regular price; with `--json` it stops with `price_changed`. If the offer can't be confirmed, nothing is charged and it stops with `service_unavailable`. If the CLI can't check for an offer, it buys at the regular price and links the project's Firewall page.
- Source: https://vercel.com/docs/cli/project (fetched 2026-12-10; `buy priority` and `cancel` sections re-checked 2026-12-24)
- Source: https://vercel.com/docs/cli/release-notes (fetched 2026-12-24)

## Related

- [link.md](./link.md)
- [env.md](./env.md)
- [deploy.md](./deploy.md)
