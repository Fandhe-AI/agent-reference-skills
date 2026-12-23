---
source: https://docs.grok.com/build/agents-window/origin/cli/reference/commands
---

# Origin CLI commands

Every `origin` command with its options, except pull requests and stacks (separate pages). `origin --help` lists commands; `origin <group> --help` one group.

## Signature / Usage

Target a repository (`-R, --repo` in `org/name` format wins over `ORIGIN_REPO`, which wins over the git remote):

```bash
origin pr list -R acme/checkout
```

Help:

```bash
origin --help
origin repo --help
origin repo create --help
```

### Global options

| Option | Description |
| --- | --- |
| `--version` | Show the installed version |
| `-h, --help` | Show help for the current command |

The CLI reads the API endpoint and credentials from the environment, as `CURSOR_ORIGIN_ENDPOINT`, `CURSOR_AUTH_TOKEN`, and `CURSOR_API_KEY`.

### Command groups

| Command | Description | Usage |
| --- | --- | --- |
| `auth` | Sign in, sign out, and configure git authentication | `origin auth login` |
| `repo` | Create, view, edit, clone, mirror, and delete repositories, and manage their access | `origin repo create my-project` |
| `pr` | Create, review, and merge pull requests | `origin pr create` |
| `stack` | View, restack, and push stacks of pull requests and their local branches | `origin stack restack` |
| `label` | Manage the labels a repository defines | `origin label list` |
| `ruleset` | Manage Origin rulesets (merge-time and push-time). Alias: `rs` | `origin ruleset list` |
| `namespace` | Manage access to an Origin namespace. Alias: `ns` | `origin namespace access list acme` |
| `app` | Manage Origin apps, their signing keys, and webhook deliveries | `origin app list` |
| `ssh-key` | Manage SSH keys registered with your Origin account | `origin ssh-key list` |
| `api <endpoint>` | Make an authenticated request to the Origin REST API at `api.cursor.com/v1/origin` | `origin api /repos/{owner}/{repo}` |
| `agent` | Print a usage guide for AI agents, or install a skill that points agents to it | `origin agent prompt` |
| `completion` | Set up bash or zsh tab completion | `origin completion >> ~/.zshrc` |
| `update` | Update `origin` to the current release on your channel | `origin update` |
| `config` | Manage configuration, including the release channel | `origin config get-channel` |

## Options / Props

### Authentication

| Subcommand | Description | Usage |
| --- | --- | --- |
| `login` | Sign in through the browser and configure git | `origin auth login` |
| `setup-git` | Reconfigure the git credential helper for the Origin host | `origin auth setup-git` |
| `status` | Show the current authentication method and account | `origin auth status` |
| `token` | Print the token `origin` sends with requests | `origin auth token` |
| `logout` | End the stored logins' sessions and clear stored credentials | `origin auth logout` |

| Command | Option | Description |
| --- | --- | --- |
| `login` | `--hostname <host>` | Origin host to sign in to (default: the host `CURSOR_ORIGIN_ENDPOINT` names) |
| `login` | `--api-key <key>` | Sign in with an API key instead of the browser flow |
| `login` | `--dpop` | Bind the browser login's session to a key stored with the login (DPoP). On by default; `--no-dpop` or `ORIGIN_DPOP=0` turns it off |
| `login` | `--local` | Configure the credential helper in this repository's git config instead of globally |
| `setup-git` | `--host <host>` | Origin git host to configure (default: derived from `CURSOR_ORIGIN_ENDPOINT`) |
| `setup-git` | `--global` | Apply to the global git config (default: `true`) |
| `setup-git` | `--local` | Apply to this repository's git config instead of the global one |
| `status` | `--json <fields>` | Output JSON with the fields you list, for example `account,team,organization`; `dpopKeyProtection`, `dpopKeyProvider`, and `dpopKeyFallbackReason` describe the session's key |

The CLI uses the first credential it finds: `CURSOR_AUTH_TOKEN`, then `CURSOR_API_KEY`, then a login stored by `origin auth login`. In CI, set `CURSOR_AUTH_TOKEN` or `CURSOR_API_KEY` instead of signing in. With `CURSOR_API_KEY` set and no `--api-key`, `origin auth login` asks before using the key and defaults to the browser flow (a non-interactive shell logs in with the key and prints a notice). The CLI sends credentials only to Origin's own hosts and loopback and refuses any other `--hostname` or `CURSOR_ORIGIN_ENDPOINT`; each login is stored under its host.

### Repositories

| Subcommand | Description | Usage |
| --- | --- | --- |
| `create <repo>` | Create a repository | `origin repo create acme/checkout` |
| `create-mirrored <github-repo>` | Create a Grok Build mirror of a GitHub repository | `origin repo create-mirrored acme/checkout` |
| `list` | List the repositories your account can access | `origin repo list` |
| `view [repo]` | Display a repository | `origin repo view acme/checkout` |
| `edit [repo]` | Change repository settings | `origin repo edit --visibility private` |
| `rename [new-name]` | Rename a repository within its namespace | `origin repo rename checkout-api` |
| `from-github [github-repo]` | Show the Origin repository that mirrors a github.com repository | `origin repo from-github acme/checkout` |
| `verify-migration [repo]` | Compare a GitHub repository's settings with its Origin counterpart | `origin repo verify-migration acme/checkout` |
| `clone <repo> [directory]` | Clone over HTTPS using your saved login | `origin repo clone acme/checkout` |
| `delete <repo>` | Delete a repository | `origin repo delete acme/checkout` |
| `access` | Manage who can access a repository | `origin repo access list` |
| `doctor` | Point this checkout's `origin` remote at Origin and, for a repository GitHub owns, set up the `github` remote that plain `gh` reads | `origin repo doctor` |
| `mirror` | Manage a repository's GitHub mirror | `origin repo mirror status` |

| Command | Option | Description |
| --- | --- | --- |
| `create` | `--default-branch <branch>` | Default branch for the new repository (server default: `main`) |
| `create` | `--visibility <visibility>` | Visibility of the new repository: `internal` or `private` (default: `internal`) |
| `create-mirrored` | `--namespace <namespace>` | Namespace to create the mirror under (default: your account's namespace) |
| `create-mirrored` | `--github-enterprise-id <uuid>` | GitHub Enterprise Server app UUID. Omit it when mirroring from github.com |
| `create-mirrored` | `--name <name>` | Name for the new repository (default: the GitHub repository's name; letters, digits, hyphens, underscores; not already taken in the namespace) |
| `list` | `--namespace <namespace>` | List one namespace instead of every namespace you can access |
| `list` | `--json <fields>` | Output JSON with the fields you list, for example `org,name,mirrorStatus` |
| `view` | `--json <fields>` | Output JSON with the fields you list, for example `org,name,defaultBranch` |
| `edit` | `--default-branch <branch>` | Set the default branch |
| `edit` | `--visibility <visibility>` | Set the visibility: `internal` or `private` |
| `edit` | `--allow-merge-commit` | Allow merge commits. `--no-allow-merge-commit` disallows them |
| `edit` | `--allow-squash-merge` | Allow squash merges. `--no-allow-squash-merge` disallows them |
| `edit` | `--delete-branch-on-merge` | Delete the head branch when a pull request merges. `--no-delete-branch-on-merge` keeps it |
| `edit` | `--json <fields>` | Output JSON with the fields you list |
| `from-github` | `--json <fields>` | Output JSON with the fields you list, for example `found,org,name,sourceOfTruth` |
| `verify-migration` | `--github-repo <owner/repo>` | GitHub counterpart (default: resolved from the Origin repository's mirror info) |
| `verify-migration` | `--namespace <namespace>` | Verify every repository in a namespace |
| `verify-migration` | `--github-input <file>` | Read captured GitHub settings from a JSON file instead of calling `gh api`. Use `-` for stdin |
| `verify-migration` | `--json <fields>` | Output JSON with the fields you list |
| `rename` | `-y, --yes` | Skip the confirmation prompt |
| `rename` | `--json <fields>` | `org`, `name`, `previousName`, `updatedRemote` |
| `verify-migration` | `--team-map <id>=<group>` | Origin group a GitHub team bypass actor stands for (`<github-team-id>=<group-slug>` or `<organization-slug>/<group-slug>`). Repeatable |
| `verify-migration` | `--app-map <id>=<app>` | Origin app a GitHub Integration bypass actor stands for (`<actor_id>=<app_…>`). Repeatable |
| `clone` | `--bare` | Bare repository without a working tree |
| `clone` | `--depth <number>` | Shallow clone (runs `git clone` without the fast download) |
| `clone` | `--delivery <source>` | `cdn` or `s3` (default: `cdn`) |
| `clone` | `--verify` | Check the download's checksums (sizes are always checked) |
| `clone` | `--parallel <number>` | Parallel download connections, 1-256 (default: `32`) |
| `clone` | `--top-up` | Fetch latest changes after the download (default: `true`); `--no-top-up` skips |
| `clone` | `--fallback <mode>` | When the fast clone is unavailable or fails: `auto` (default) runs `git clone`, `never` errors |
| `delete` | `-y, --yes` | Skip the confirmation prompt. Required in a non-interactive shell |
| `doctor` | `--local` | Configure the Origin git credential helper in this repository instead of globally |

### Repository access

| Subcommand | Description | Usage |
| --- | --- | --- |
| `list` | List every access grant on the repository | `origin repo access list` |
| `set` | Grant or change a role | `origin repo access set --user dana@acme.com --role Write` |
| `remove` | Remove a direct grant | `origin repo access remove --user dana@acme.com` |
| `policies` | List the roles you can grant, which are the valid `--role` values | `origin repo access policies` |

`set` and `remove` take exactly one subject:

| Option | Description |
| --- | --- |
| `--team <group>` | The owning team's `admins` or `members` group. On `remove`, clears the per-repository override |
| `--user <user>` | A team member, by numeric Grok Build user ID or the email of an existing grantee |
| `--group <group>` | An organization group, by ID or the display name of an existing grantee |
| `--external <user>` | An external collaborator, by numeric Grok Build user ID or the email of an existing collaborator |

| Command | Option | Description |
| --- | --- | --- |
| `set` | `--role <role>` | Role to grant, by display name (`Read`, `Write`, `Admin`) or policy name (`ORIGIN_REPO_READ`). `none` removes the grant. Required |
| `list` | `--search <text>` | Filter grants and collaborators by name or email |
| all | `--json <fields>` | Output JSON with the fields you list |

### Mirrors

| Subcommand | Description | Usage |
| --- | --- | --- |
| `status` | Show the mirror status and any transition job | `origin repo mirror status` |
| `sync` | Fetch a ref from GitHub into an inbound mirror now | `origin repo mirror sync --ref main --wait` |
| `detach` | Permanently disconnect the repository from GitHub, so it becomes Origin-only | `origin repo mirror detach` |

| Command | Option | Description |
| --- | --- | --- |
| `status` | `--job <id>` | Show a specific transition job instead of the active one |
| `status` | `--watch` | Poll until the transition job succeeds, fails and rolls back, or is superseded |
| `sync` | `--ref <ref>` | Branch name or full ref to sync (default: the default branch) |
| `sync` | `--wait` | Block until the ref syncs or the server's wait budget runs out |
| `sync` | `--sha <sha>` | Full commit SHA to wait for. Returns once it's reachable from the ref |
| `detach` | `-y, --yes` | Skip the confirmation prompt |
| all | `--json <fields>` | Output JSON with the fields you list |

### Push local

`origin push local` sets up the `origin-local` remote and pushes local `origin/*` branches (not shown in `origin --help`).

| Option | Description |
| --- | --- |
| `--remote <name>` | Git remote to create or update (default: `origin-local`). Cannot be `origin` or `github` |
| `--dry-run` | Show what would be pushed without pushing |

### Labels

| Subcommand | Description | Usage |
| --- | --- | --- |
| `list` | List the repository's labels | `origin label list` |
| `create <name>` | Create a label | `origin label create bug -c d73a4a` |
| `edit <label>` | Change a label's name, color, or description | `origin label edit bug -n defect` |
| `delete <name>` | Delete a label | `origin label delete defect` |
| `import <input>` | Import labels from a JSON file, or `-` for stdin | `gh label list --json name,color,description \| origin label import -` |

| Command | Option | Description |
| --- | --- | --- |
| `list` | `-S, --search <text>` | Search label names |
| `list` | `-L, --limit <number>` | Maximum number of labels to fetch (default: `30`) |
| `create` | `-c, --color <hex>` | Six-character hex color, with or without a leading `#` (default: random) |
| `create` | `-d, --description <text>` | Label description |
| `create` | `-f, --force` | Update the color and description when the label already exists |
| `edit` | `-n, --name <name>` | New name |
| `edit` | `-c, --color <hex>` | New color |
| `edit` | `-d, --description <text>` | New description |
| `delete` | `-y, --yes` | Skip the confirmation prompt |
| `import` | `-f, --force` | Update labels that already exist instead of skipping them |
| `import` | `--dry-run` | Print what would be imported without writing anything |
| all | `--json <fields>` | Output JSON with the fields you list |

### Rulesets

| Subcommand | Description | Usage |
| --- | --- | --- |
| `list` | List the repository's rulesets | `origin ruleset list` |
| `view <ruleset-id>` | View a ruleset by ID, as printed by `origin ruleset list`. Alias: `get` | `origin ruleset view <id>` |
| `create` | Create a ruleset from flags or a JSON spec | `origin ruleset create --input ruleset.json` |
| `update <ruleset-id>` | Update a ruleset from flags or a JSON spec | `origin ruleset update <id> --enforcement active` |
| `delete <ruleset-id>` | Delete a ruleset | `origin ruleset delete <id>` |
| `import` | Create rulesets from GitHub ruleset or branch-protection JSON | `origin ruleset import --from-github rules.json` |

`create` and `update` take these options. Each repeatable option replaces the whole list:

| Option | Description |
| --- | --- |
| `--name <name>` | Ruleset display name |
| `--description <text>` | Ruleset description |
| `--enforcement <mode>` | `active`, `evaluate`, or `disabled` |
| `--kind <kind>` | `merge_branch`, `push_branch`, `push_tag`, or `push_repository` |
| `--included-ref <pattern>` | Ref pattern the ruleset applies to, such as `~DEFAULT_BRANCH` or `refs/heads/release/*`. Repeatable. A `push_repository` ruleset applies to every push and takes no ref patterns |
| `--excluded-ref <pattern>` | Ref pattern to exclude. Repeatable |
| `--rule <rule>` | A rule as `<rule_type>[=<json parameters>]`, such as `'pull_request={"requiredApprovingReviewCount":1}'`. Repeatable |
| `--bypass-actor <json>` | A bypass actor as a JSON object with `bypassMode`, `actorKind`, and optional `actorPayload`. Repeatable |
| `--input <file>` | JSON spec file, or `-` for stdin. Accepts `origin ruleset view --json` output. Flags override fields from the spec |

| Command | Option | Description |
| --- | --- | --- |
| `import` | `--from-github <file>` | GitHub JSON: one ruleset, an array of rulesets, or classic branch protection. Use `--from-github=-` for stdin. Required |
| `import` | `--branch <pattern>` | Branch or pattern a classic branch-protection payload applies to. Required for that input |
| `import` | `--enforcement <mode>` | Override enforcement on every imported ruleset, for example `evaluate` to trial them first |
| `import` | `--team-map <id>=<group>` | Origin group for a GitHub team bypass actor. Repeatable |
| `import` | `--app-map <id>=<app>` | Origin app for a GitHub Integration bypass actor (must be installed on the namespace, else nothing is written). Repeatable |
| `import` | `--dry-run` | Print the rulesets that would be created without writing them |
| `delete` | `-y, --yes` | Skip the confirmation prompt |
| all | `--json <fields>` | Output JSON with the fields you list |

### Namespaces

`origin ns` is an alias for `origin namespace`.

| Subcommand | Description | Usage |
| --- | --- | --- |
| `list <namespace>` | List the team groups and individual grants | `origin namespace access list acme` |
| `set <namespace>` | Grant a role to a team group, a user, or an organization group | `origin namespace access set acme --user dana@acme.com --role Admin` |
| `remove <namespace>` | Remove a grant. Alias: `rm` | `origin namespace access remove acme --user dana@acme.com` |
| `policies <namespace>` | List the roles you can grant, which are the valid `--role` values | `origin namespace access policies acme` |

`set` and `remove` take exactly one of `--team <admins|members>`, `--user <user>`, or `--group <id>`.

| Command | Option | Description |
| --- | --- | --- |
| `set` | `--role <role>` | Role to grant, by policy name (`ORIGIN_NAMESPACE_ADMIN`) or display name (`Admin`). Required |
| `set`, `remove` | `--retain-self-admin` | When the change would remove the last Codebase Admin, keep you as admin through a personal grant instead of failing |
| `remove` | `-y, --yes` | Skip the confirmation prompt |
| `list` | `--search <text>` | Filter individual grants by name or email |
| all | `--json <fields>` | Output JSON with the fields you list |

### Apps

| Subcommand | Description | Usage |
| --- | --- | --- |
| `list` | List the apps a namespace publishes | `origin app list` |
| `view <app-id>` | View an app's configuration, stats, and signing keys | `origin app view <app-id>` |
| `create` | Create an app in a namespace you administer | `origin app create --name ci-bot --generate-key ci-bot.pem` |
| `edit <app-id>` | Edit an app. Options you omit leave fields unchanged | `origin app edit <app-id> --event pull_request.merged` |
| `key add <app-id> <key-file>` | Add an Ed25519 public key (PEM SPKI). Use `-` for stdin | `origin app key add <app-id> key.pub` |
| `key revoke <app-id> <kid>` | Revoke a signing key by key ID, as printed by `origin app view` | `origin app key revoke <app-id> <kid>` |
| `webhook deliveries` | List webhook deliveries and their outcomes | `origin app webhook deliveries --no-delivered` |
| `webhook redeliver <delivery-ids...>` | Queue deliveries to send again | `origin app webhook redeliver <delivery-id>` |
| `webhook ping` | Send a signed test `ping` event and report the response | `origin app webhook ping` |

| Command | Option | Description |
| --- | --- | --- |
| `list` | `--namespace <namespace>` | Namespace whose apps to list (default: inferred from your account) |
| `list` | `-L, --limit <number>` | Maximum number of apps to list (default: `100`) |
| `create` | `--name <name>` | App display name. Required |
| `create` | `--namespace <namespace>` | Owning namespace (default: inferred from your account) |
| `create` | `--public-key <file>` | Ed25519 public key (PEM SPKI) for the app signing key. Use `-` for stdin |
| `create` | `--generate-key <path>` | Generate an Ed25519 key pair, write the private key (PKCS#8 PEM) to this path, and register the public key |
| `create`, `edit` | `--webhook-url <url>` | HTTPS URL that receives webhook events. On `edit`, `""` clears the webhook configuration |
| `create`, `edit` | `--event <event>` | Webhook event subscription, such as `pull_request.created`. Repeatable. On `edit`, replaces the list |
| `create`, `edit` | `--redirect-uri <uri>` | Allowed OAuth install callback (absolute HTTPS URI). Repeatable. On `edit`, replaces the list |
| `create`, `edit` | `--default-scope <scope>` | Default scope the app declares, such as `repository:contents:read`. Repeatable. On `edit`, replaces the list |
| `create`, `edit` | `--description <text>` | Short app description. On `edit`, `""` clears it |
| `create`, `edit` | `--website-url <url>` | Publisher website (absolute HTTPS URL). On `edit`, `""` clears it |
| `edit` | `--name <name>` | New display name |
| `edit` | `--clear-events` | Remove every event subscription |
| `edit` | `--clear-redirect-uris` | Remove every install callback |
| `edit` | `--clear-default-scopes` | Remove every default scope |
| `webhook *` | `--app <app-id>` | App to authenticate as. Requires `--signing-key` |
| `webhook *` | `--signing-key <file>` | The app's private signing key (Ed25519 PKCS#8 PEM) |
| `deliveries` | `--delivered` | Only deliveries the receiver acknowledged. `--no-delivered` lists every delivery that never got a 2xx response |
| `deliveries` | `--event-type <event>` | Only this event type, such as `pull_request.created` |
| `deliveries` | `--installation <id>` | Only this installation |
| `deliveries` | `-L, --limit <number>` | Maximum number of deliveries to list (default: `30`) |
| all except `key` | `--json <fields>` | Output JSON with the fields you list |

### SSH keys

| Subcommand | Description | Usage |
| --- | --- | --- |
| `add [key-file]` | Add an SSH public key to your account. `-t, --title` is required and names the key. Omit the file or pass `-` to read stdin | `origin ssh-key add ~/.ssh/id_ed25519.pub -t work-laptop` |
| `list` | List the SSH public keys on your account (`--json <fields>` for JSON) | `origin ssh-key list` |
| `delete <id>` | Delete a key by ID, as printed by `origin ssh-key list`. `-y, --yes` skips the prompt | `origin ssh-key delete <id>` |

### API requests

`origin api` supports request flags similar to `gh api`: `-X, --method`, `-H, --header`, `-F, --field`, `-f, --raw-field`, and `--input`. `--verbose` prints the request and response headers to stderr, and `--silent` drops the response body. `{owner}`, `{repo}`, and `{branch}` placeholders expand from `-R, --repo`, `ORIGIN_REPO`, or the `origin` git remote.

### Agents

`origin agent prompt` prints a Markdown guide for AI agents. `origin agent prompt <topic>` prints one topic: `auth`, `prs`, `review`, `ci`, `stacking`, `json`, or `reference`. `origin agent prompt reference pr` lists every command in one group. `origin agent setup` options:

| Option | Description |
| --- | --- |
| `--harness <agent>` | Agent to install the skill for: `cursor`, `claude-code`, or `codex` |
| `--global` | Install in your home directory, for every project (default: `true`) |
| `--project` | Install in the current project instead (`cursor` and `claude-code`) |
| `--print` | Print the skill instead of writing it, to install it for another agent |

### Updates and shell completion

```bash
origin update
```

`--force` reinstalls even when you're already on the current version; `--allow-downgrade` installs the channel's release even when it is older than yours. The CLI updates from the `stable` channel by default. Switch with `origin config set-channel <latest|stable>` and check with `origin config get-channel`.

```bash
origin completion >> ~/.zshrc
```

### Environment variables

| Variable | Description |
| --- | --- |
| `CURSOR_AUTH_TOKEN` | Grok Build auth token, used directly as a bearer token. Takes precedence over every other credential |
| `CURSOR_API_KEY` | API key, exchanged for a session and never stored. Used when `CURSOR_AUTH_TOKEN` is unset. `origin auth login` asks before using it in an interactive shell |
| `CURSOR_ORIGIN_ENDPOINT` | API server endpoint (default: `https://api.origin.cursor.com`) |
| `ORIGIN_REPO` | Default repository in `org/name` format when you omit `-R, --repo` |
| `NO_COLOR` | Turn off colored output |

## Notes

- `origin repo rename` renames the repository the `origin` remote points at (or `-R`); the old name keeps working for git, the API, and web links, and the CLI updates a matching `origin` remote. `origin repo clone` uses the fast download of `origin repo clone-fast` by default and falls back to `git clone`.
- `origin push local` sets up `origin-local` at `https://origin.cursor.com/{owner}/{repo}.git/local` for GitHub-mirrored repositories and pushes local `origin/*` branches there; other branches still go to GitHub with `git push origin`.
- The Origin CLI (`origin`) is separate from `grok`, the Grok Build TUI.
- `origin repo view --json mirrorStatus` tells you which forge owns a repository. `no-mirror` and `outbound` mean Origin owns it. Any other value means GitHub does.
- In an Origin checkout of a repository GitHub owns, plain `gh` can't find the GitHub repository until you run `origin repo doctor` once in that checkout.
- `origin repo clone-fast` (CloneKit) is documented in `clonekit-ci.md`.
- Origin is currently released in early beta.
- Source: https://docs.grok.com/build/agents-window/origin/cli/reference/commands (retrieved 2026-12-24)

## Related

- [Install the CLI](./cli-install.md)
- [Pull request commands](./cli-pull-requests.md)
- [Stack commands](./cli-stacks.md)
- [CloneKit in CI](./clonekit-ci.md)
