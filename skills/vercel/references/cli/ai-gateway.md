# vercel ai-gateway

Manage AI Gateway resources from the Vercel CLI: API keys, budgets, routing rules, virtual models, models, leaderboards, and coding agent setup.

## Signature / Usage

```bash
vercel ai-gateway api-keys create --name my-key --amount 500 --refresh-period monthly
vercel ai-gateway budgets set project my-project --amount 200
vercel ai-gateway budgets set user --default --amount 50 --refresh-period monthly
vercel ai-gateway rules add --type rewrite --source anthropic/claude-opus-5 --destination anthropic/claude-haiku-4.5
vercel ai-gateway rules list
vercel ai-gateway rules update rule_123 --no-enable
vercel ai-gateway api-keys list --state any --sort createdAt:desc --limit 50 --json
vercel ai-gateway virtual-models create my-model --model openai/gpt-5.1
vercel ai-gateway virtual-models update my-model --model anthropic/claude-sonnet-4.5
vercel ai-gateway models list --virtual
vercel ai-gateway models endpoints anthropic/claude-opus-5
vercel ai-gateway leaderboard models --modality text
vercel ai-gateway leaderboard models --format csv --output models.csv
vercel ai-gateway setup --yes
vercel ai-gateway api-keys create --name token-pass --token-pass
vercel ai-gateway budgets set user teammate@example.com --amount 100 --message "Eval run for the launch"
vercel ai-gateway budgets remove user teammate@example.com --message "Left the team"
vercel ai-gateway private-inference providers create acme-vllm --base-url https://vllm.example.com/v1
cat key.txt | vercel ai-gateway private-inference providers create acme-vllm --base-url https://vllm.example.com --connection-type anthropic --api-key - --json
vercel ai-gateway private-inference providers discover acme-vllm --query llama
vercel ai-gateway private-inference providers delete my-vllm --with-models --confirm-name my-vllm
vercel ai-gateway private-inference models create --provider acme-vllm --api-model acme/llama-70b
vercel ai-gateway private-inference models update my-llama --no-enable
vercel ai-gateway private-inference models delete my-model --confirm-name my-model
vercel ai-gateway requests list --since 24h --user me --model openai/gpt-5.6-sol --status 4xx --status 5xx --json
vercel ai-gateway requests inspect gen_01KA0Z5V7M3QK8T2N9X4B6C1DE
vercel ai-gateway sessions list --since 7d --user me --agent "Claude Code"
vercel ai-gateway sessions inspect <session-id>
vercel ai-gateway setup --agent cursor --agent kilo
vercel ai-gateway setup --apply prompt --yes
```

## Options / Props

`api-keys create`:

| Name | Description |
|------|-------------|
| `--name <NAME>` | Human-readable key name |
| `--amount <USD>` | Quota budget in dollars (min 1) |
| `--refresh-period <PERIOD>` | `daily`, `weekly`, `monthly`, or `none` (default `none`) |
| `--alert-thresholds <LIST>` | Comma-separated spend percentages, subset of `50`, `75`, `100` (e.g. `75,100`) |
| `--expiration <PERIOD>` | `7d`, `30d`, `60d`, `90d`, `1y`, or `none` (default `none`) |
| `--include-byok` | Include BYOK usage in the key's quota (default off) |
| `--token-pass` | Scope the key to Token Pass: it spends only your team's Token Pass credit, on Token Pass models only; cannot be changed after creation |
| `--zdr-exempt` | Exempt the key from the team's zero-data-retention only model restriction; team owners only; not with `--token-pass` |
| `--bypass-all-settings` | Exempt the key from team restrictions on providers, models, data retention, HIPAA, and prompt training; team owners only; not with `--token-pass` |
| `--access-policy <POLICY>` | Bind the key to an AI Gateway access policy (ID `pol_...`, exact name, or `id:<POLICY_ID>`) |

`api-keys list`:

| Name | Description |
|------|-------------|
| `--query <TEXT>`, `-q` | Only keys whose name or key suffix contains the text (case-insensitive) |
| `--creator <USER>` | Only keys created by one member: email, username, user ID, or `me` |
| `--state <STATE>` | `active` (default), `expired`, `deleted`, or `any`; expired keys are hidden unless `expired` / `any` |
| `--access-policy <POLICY>` | Only keys bound to this AI Gateway access policy |
| `--sort <FIELD>` | `createdAt`, `lastActiveAt`, `name`, or `expiresAt`, optionally `:asc` / `:desc` (default `lastActiveAt:desc`) |
| `-n, --limit <NUMBER>` | Keys per page (default 20, max 100) |
| `--next <CURSOR>` | Next page, using `pagination.next` from the previous result |
| `--json` | Full key payload as JSON |

Other `api-keys`: `inspect <id>` (`--json`; shows a `zdr exempt` row for exempt keys), `revoke <id>` (`--confirm-name <id>` to approve without a prompt, `--json`).

`budgets` (metered spend limits scoped to `team`, `project`, `api-key`, or `user`):

| Name | Description |
|------|-------------|
| `set <scope> [identifier] --amount / --increase / --refresh-period / --message / --default / --json` | Create or update a budget; `--amount` in dollars (min 1), or `--increase <USD>` to add to a team, project, or user budget (not with `--amount`); `--refresh-period` default `monthly`; `--message <TEXT>` is the optional reason for the change (up to 500 characters), recorded in the team's activity log and shown as `Reason`; identifier is project name or ID, key name or ID (a shared name errors, use the ID), or member email / username / user ID (none for `team` or a default) |
| `list --scope-type <team\|project\|user\|api-key> / --defaults / -n, --limit / --next / --json` | List budgets or the team's default budgets; `--next` takes the previous page's cursor |
| `inspect <scope> [identifier] --default / --json` | Show a budget |
| `remove <scope> [identifier] --confirm-name <NAME> / --message / --default / --json` | Remove a budget (`--message` is the optional reason, up to 500 characters, recorded in the team's activity log); a project, key, or member covered by a default falls back to it |

`rules`:

| Name | Description |
|------|-------------|
| `add --type <rewrite\|deny> --source --destination --reason --description --json` | Add a routing rule; `--type` and `--source` required; `rewrite` requires `--destination`, `deny` does not |
| `list --include-disabled / -n, --limit / --next` | List rules (`--include-disabled` also shows disabled rules) |
| `update <id>` | Change destination, reason, or description; `--no-enable` turns a rule off, `--enable` turns it back on |
| `remove <id> --confirm-name <id>` | Remove a rule by its ID; `--confirm-name` approves without a prompt |

`virtual-models` (called as `vmc/<slug>`; every subcommand accepts `--json`):

| Name | Description |
|------|-------------|
| `create [slug] --kind <alias\|relay> / --model / --display-name / --description / --provider-order / --provider-only / --config <JSON>` | Create (prompts when run with no arguments); `--kind` default `alias` (a relay needs `baseUrl` in `--config` and an allowlisted team); flags take precedence over `--config`; `--model` required unless `modelSlug` is in `--config` |
| `list --include-archived / -n, --limit / --next` | List; archived hidden by default |
| `inspect <slug>` / `update <slug>` / `delete <slug>` / `restore <slug>` | `update` takes the create flags except `--kind` (at least one required); `delete` has no confirmation prompt and the configuration is kept so `restore` works |

`models`: `list` (`--query <TEXT>` / `-q` matches ID or name case-insensitively, `--virtual`, `--no-virtual`, `--json`), `endpoints <model-id>` (`--json`; includes throughput and tags; an unknown ID fails with not-found and suggests the full ID when the name matches a model).

`leaderboard` (alias `leaderboards`) subcommands `models`, `labs`, `apps`, `providers`:

| Name | Description |
|------|-------------|
| `--modality <all\|text\|image\|video>` | Default `all`; `models` and `labs` |
| `--metric <requests\|tokens\|spend\|imageCount\|videoCount>` | Default `requests`; `models` and `labs` |
| `--date <YYYY-MM-DD>` | Day for the table view (default most recent); `models` and `labs` |
| `--format <table\|json\|csv>` | Default `table` in a terminal, `json` otherwise |
| `--output <PATH>`, `-o` | Write the payload to a file instead of stdout (defaults to JSON; use `--format csv` for CSV) |

`private-inference` (run bare to list each private provider with its private models nested under it; every subcommand accepts `--json`; a team can have up to 25 private providers and 100 private models; requests call a private model as `private/<slug>`):

| Name | Description |
|------|-------------|
| `providers list` (alias `ls`; bare `providers` runs it) | List providers sorted by slug |
| `providers inspect <slug>` | Show one provider and its models; only the last four characters of the API key are shown |
| `providers discover <slug> [--query <TEXT> / -q]` | List the models the endpoint serves (up to 1,000), marking those already added; changes nothing; needs permission to update private providers (not the Developer role) |
| `providers create <slug> --base-url / --connection-type / --api-key - / --name / --icon-url / --zdr / --no-enable` | Connect an endpoint; `--base-url` must be HTTPS on port 443; `--connection-type` is `openai` (default), `openai-responses`, `open-responses`, or `anthropic`; `--api-key` takes only `-` (read from stdin) |
| `providers update <slug>` | Same options as `create` plus `--no-zdr` and `--enable`; omitted settings stay as they are; a key passed as the option's value is refused |
| `providers delete <slug> [--with-models] [--confirm-name <SLUG>]` (aliases `rm`, `del`) | Shows what it deletes and asks first; without a terminal approve with `--confirm-name <slug>`; `--with-models` deletes the models that use the provider first; `--yes` is deprecated and cannot approve for coding agents |
| `models list [--provider <PROVIDER>]` (alias `ls`; bare `models` runs it) | List private models sorted by slug; fails when `--provider` names no provider |
| `models inspect <slug-or-private/slug>` | Show model ID, provider, limits, and status |
| `models create --provider / --api-model (repeatable) / --type / --name / --description / --context-window / --max-tokens / --label (repeatable, up to 20) / --capability (repeatable, e.g. tool-use, reasoning, vision) / --no-enable` | Create private models from the models a provider serves; `--type` is `language` (default), `embedding`, or `image`; name, description, and token options apply to one model; models are created one at a time and a failure lists what was created, failed, and not attempted (exit `1`) |
| `models update <slug>` | Only the passed options change (`--provider`, `--api-model`, `--name`, `--type`, `--description`, `--context-window`, `--max-tokens`, `--label`, `--no-label`, `--capability` which replaces the list, `--no-capability`, `--enable`, `--no-enable`); the `private/<slug>` ID is kept |
| `models delete <slug-or-id> [--confirm-name <SLUG>]` (aliases `rm`, `del`) | Same approval rules as `providers delete`; `--yes` is deprecated |

`requests` (bare `requests` runs `list`; one row per generation, as on the Logs page):

| Name | Description |
|------|-------------|
| `list` (alias `ls`) | List requests, newest first. Without `--since`, covers the hour before `--until` (default now); the range starts at most 32 days ago; times are shown in UTC |
| `--since <TIME>` / `-s`, `--until <TIME>` / `-u` | ISO 8601 time with zone (e.g. `2026-11-15T18:00:00Z`) or relative duration (`24h`, `7d`) |
| `--project <NAME_OR_ID>`, `--session <SESSION>` | Single-value filters (`--session` takes one ID, commas included) |
| `--environment`, `--model`, `--provider`, `--key <KEY_ID>`, `--status` (e.g. `429`, `5xx`), `--agent`, `--auth-method` (`api_key`, `oidc`, `app_token`, `personal_access_token`, `client_secret`), `--user` (`me`, email, username, or user ID) | Repeatable (or comma-separated) exact-match filters; values of one option match any, different options must all match |
| `--order <asc\|desc>` | Sort by time (default `desc`) |
| `--limit <NUMBER>` | Total rows to return (default 100, max 1000); fetched in pages of up to 100 |
| `--next <CURSOR>` | Continue the previous list; the cursor keeps filters, order, and range, so only `--limit` and `--json` may accompany it |
| `--json` | `{ "requests": [...], "pagination": { "next": "<cursor>" } }` |
| `inspect <generation-id>` | One request: model, provider, HTTP status, tokens, cost, timing, and the project, API key, session, coding agent, and user it came from; `--json` writes `{ "request": {...} }` |

`sessions` (a session is the requests sharing a client session ID; bare `sessions` runs `list`):

| Name | Description |
|------|-------------|
| `list` (alias `ls`) | List sessions by last request, newest first. `--since` / `--until` pick whole UTC days (default 24 hours before `--until`, at most 7 days ago); totals cover only those days |
| `--project`, `--key` (repeatable), `--agent` (repeatable), `--auth-method` (repeatable), `--user` (repeatable) | Filters match only the session's last request |
| `--limit <NUMBER>`, `--next <CURSOR>`, `--json` | Default limit 100, max 1000; JSON is `{ "sessions": [...], "pagination": { "next": "<cursor>" \| null } }` |
| `inspect <session>` | Request and failure counts, first and last request, cost, tokens, cache hit rate, models, providers, and last-request details; looks at the last 7 days (or `--since` / `--until` within them); ends with the `requests list --session <session> --since <first-request-time> --order asc` command; a session ID starting with `-` goes after `--`; `--json` is `{ "session": {...}, "next": [...] }` |

`setup`:

| Name | Description |
|------|-------------|
| `--agent <NAME>` | Agent to configure; repeatable; in runs without prompts also grants consent for that agent's warnings |
| `--all` | Configure every supported coding agent, detected or not |
| `--key <KEY>` | Use an existing API key instead of creating one; skips key creation and the name, team, budget, and expiry prompts |
| `--token-pass` | Create a Token Pass key (spends only your team's Token Pass credit); limits setup to fx, OpenCode, and Pi (see `vercel token-pass`) |
| `--include-byok` | Include BYOK usage in a new key's quota |
| `--name` / `--amount` / `--refresh-period` / `--expiration` | Settings for a newly created key (`--amount` is the spend limit in dollars, min 1) |
| `--scope <SLUG>` (`-S`) | Team that owns a newly created key (global option) |
| `--reconfigure` | Run again when already configured (key rotation, switch team) |
| `--agent-config <AGENT=PATH>` | Override an agent's config path; repeatable |
| `--shell-rc <PATH>` | Shell startup file that receives the managed export block |
| `--base-url <URL>` | Override the gateway base URL written into agent configs |
| `--apply <edit\|prompt>` | `edit` (default) writes files; `prompt` emits an agent prompt (requires macOS Keychain) |
| `--dry-run` | Show changes without writing files or creating a key |
| `--no-backup` | Do not write `.bak` backups |
| `--no-session-migration` | Do not copy Claude Desktop / Codex Desktop sessions |
| `--no-keychain` | Write the key into config files and shell startup file instead of macOS Keychain |
| `--yes` / `-y` | Run without prompts |

## Notes

- Most subcommands accept `--json`; `leaderboard` takes `--format json` instead, and `setup` uses `--non-interactive`. The previous page revision listed `--format json` / `-F json` for most subcommands (not confirmed in the current official page)
- Renames in the current official page versus the previous revision: `--limit` / `--budget` for dollar amounts became `--amount` (for `api-keys create`, `budgets set`, `setup`; `--limit` is now the page size of `api-keys list`); `api-keys remove` is `revoke`; `rules edit` / `rules remove` became `rules update` / `rules remove`; `virtual-models edit` / `remove` are `update` / `delete`; `models ls` is `models list`; `leaderboard --out` is `--output`; `--default` budgets are documented without a CLI version gate. Old spellings are not confirmed in the current docs
- `setup` never pins a model; it writes the gateway base URL and API key into each agent's config. On macOS the key goes to the login Keychain by default (service "Vercel AI Gateway"; Pi, Cline, ForgeCode, Kimi CLI, OpenHands, and ZCode always keep the key in their own config files). Re-running reuses the existing key; open a new terminal and restart agents afterwards
- With `--yes`, agents default to those detected (error if none; pass `--agent` or `--all`), a new unlimited non-expiring key is created unless `--key` is given, and `.bak` backups are written. `--non-interactive` (also automatic inside a coding agent without a TTY) prints one JSON object that contains the full API key, so treat it as a secret
- API keys are shown once in plaintext; store securely. `--zdr-exempt` keys can reach models without zero data retention; pair with `--expiration`
- An earlier page revision (2026-10) described routing rules as beta; the current page does not say so
- `budgets set --increase <USD>` adds to a team, project, or user budget (starting from the default budget for the scope when there is none)
- Private Inference deletes: the official page uses `--confirm-name`; `--yes` is deprecated there
- `setup` follows the CLI exit-code contract: `0` success/no-op/help, `1` operational failure, `2` usage error (an invalid option value in human-readable output exits `1`)
- Source: https://vercel.com/docs/cli/ai-gateway (fetched 2026-12-26)

### Setup details (from the official page)

- Supported `--agent` values: `aider`, `claude-code`, `cline`, `codex`, `continue`, `copilot`, `crush`, `cursor`, `deepagents`, `deepseek`, `droid`, `forge`, `fx`, `goose`, `gptme`, `grok`, `hermes`, `junie`, `kilo`, `kimi`, `omp`, `openclaw`, `opencode`, `openhands`, `pi`, `qwen`, `vibe`, `zcode`, `zed`. Detection pre-selects installed agents; `--all` covers every agent in the list
- Interactive prompt order: agents, consent for agents with a pre-flight warning, session migration, API key source, team, key name (suggested `[<user>'s <device>] Coding Agents`), spend limit, expiration, macOS Keychain storage. Declining at the final confirmation writes nothing and never creates a key
- URLs written: Claude Code `https://ai-gateway.vercel.sh/claude-code`; Codex `https://ai-gateway.vercel.sh/codex/v1`; Cursor `https://ai-gateway.vercel.sh/cursor/v1`; Aider, Continue CLI, Copilot CLI, Deep Agents CLI, Factory Droid, gptme, Grok Build, Hermes, Kimi CLI, Kilo Code, OpenClaw, OpenHands, Qwen Code, Mistral Vibe, ZCode, Zed use `https://ai-gateway.vercel.sh/coding-agent/v1`; ForgeCode, Goose, Junie CLI use `https://ai-gateway.vercel.sh/coding-agent/v1/chat/completions` (ForgeCode also `.../coding-agent/v1/models` for discovery); Cline, Crush, OpenCode, Pi, DeepSeek Harness, fx, and omp get no URL (only the credential, or a shell export of `AI_GATEWAY_API_KEY`). `--base-url` overrides the URL; ForgeCode, Goose, and Junie CLI append `/chat/completions`, and the option has no effect on agents with a first-party provider. For an Anthropic-protocol client that appends `/v1/messages` itself, use `https://ai-gateway.vercel.sh/coding-agent`
- Model lists come from the AI Gateway leaderboard (top 10 text models by spend). The command pins no model for Claude Code, Codex, OpenCode, Pi, Kilo Code, Cursor, fx, and omp; other agents start on the top-ranked model, falling back to `anthropic/claude-fable-5` when the leaderboard lookup fails (agents with a preferred model family lead with that family; Grok Build always starts on a Grok model)
- Files are edited in place with a `.bak` copy first (`--no-backup` disables); an unparseable file is skipped, never overwritten. Shell exports live in a marked, removable block in the shell startup file (`~/.zshrc` honoring `$ZDOTDIR`, `~/.bash_profile` on macOS or `~/.bashrc` elsewhere, `config.fish`, else `~/.profile`); on Windows there is no startup file to manage
- Desktop session migration: Claude Desktop session records (copied into the gateway `Claude-3p` identity, `model` rewritten) and Codex Desktop rollout files under `sessions` / `archived_sessions` are copied (atomic, mode `0600`, never clobbering, originals untouched); a failed copy leaves configuration untouched and exits `1`. Compressed `.jsonl.zst` Codex sessions cannot be rewritten
- Consent: each warned agent gets its own prompt (default no). With `--yes` or non-interactive mode, naming an agent with `--agent` (or `--all`) counts as consent; an agent selected only by detection is skipped with reason `requires_consent`, and if that skips every agent the command exits `1` with a ready-to-run replay command. `--dry-run` never asks for consent
- Key storage: on macOS the key goes to the login Keychain (generic password, service "Vercel AI Gateway") and agents read it through shell exports calling `security find-generic-password`; one Keychain item, so connecting another team replaces the key. `--no-keychain`, a non-macOS host, or a failed Keychain write puts the key in config files / the shell startup file. Human-readable output masks the key as `vck_` plus bullets plus the last four characters
- `--apply prompt` copies a prompt describing the exact edits (no secret, needs the Keychain) instead of writing. Re-running reuses the key it finds; with nothing to change it exits `0` with reason `already_configured`; `--reconfigure` forces a rerun; `setup --key <new-key>` on a Keychain setup refreshes the Keychain entry in place
- Defaults with `--yes`: detected agents (agents with warnings are skipped unless named; error if none detected), new key unless `--key` or a recoverable stored key, server-assigned key name, `--scope` or the currently selected team (otherwise `missing_scope`; not needed with `--key`), unlimited spend, no refresh, no expiration, Keychain when available, session migration on, apply mode `edit`, backups on
- Non-interactive JSON payload fields: `status`, `reason`, `message`, `configured` (`changes` for a dry run), `migrated`, `skipped`, `notes`, `warnings` (`{agent, code, message}`), and `next` on consent failure. `reason` values: `coding_agents_configured`, `already_configured`, `sessions_migrated`, `agent_prompt`, `dry_run`, `requires_consent`, `session_migration_failed`, `unparseable_config`, `keychain_error`, `missing_scope`. If at least one agent config can be written the run exits `0` and lists the rest under `skipped`; when nothing can be written it exits `1` and creates no key
- Restart Claude Code and the OpenClaw gateway process after setup; open a new terminal so shell exports load. The command does not configure the Claude Desktop app (switch it manually); Codex Desktop reads the same `~/.codex/config.toml` as the CLI

### Release notes (CLI 65.17.0 to 68.9.0)

- Release notes (vercel@68.3.0): `ai-gateway api-keys revoke`, `ai-gateway rules remove`, `ai-gateway budgets remove`, and the hidden `ai-gateway budgets defaults remove` take an approval, `--confirm-name <NAME>`, in place of `--yes`. `api-keys revoke` names the key ID and `rules remove` the rule ID; a budget has no name, so `budgets remove` names what it is on (the team, project, user, or API key, or the scope with `--default`). Agents can no longer use `--yes`; without `--confirm-name` they get `confirmation_required` (exit 2) with the preview in `data.effects` and the command to run once the user approves. People and scripts keep today's exit codes, and `--yes` is deprecated (works with a warning until the next major; with `--json` the warning goes in the result's `warnings`). `api-keys revoke` now checks that the key exists, and removing a budget default checks that the default exists, before asking. The official docs page now shows `--confirm-name`
- Release notes (vercel@67.0.0): `ai-gateway budgets set` accepts `--increase <USD>` to raise a team, project, or user budget by an amount instead of setting a total; it adds to the current budget (or to the default budget when the scope has none), keeps the current refresh period unless `--refresh-period` is given, and cannot be combined with `--amount`
- Release notes (vercel@65.17.0): `ai-gateway budgets set` and `budgets remove` accept `--message <TEXT>`; declining the confirmation in `budgets remove` (and `budgets defaults remove`) now exits with code `130` instead of `0`
- Release notes (vercel@66.1.0): added `ai-gateway requests list` / `requests inspect` and `ai-gateway sessions list` / `sessions inspect` (documented above). The release notes name `--json` shapes and a session lookback of 7 days

### Access policy flag (CLI 69.10.0)

- `--access-policy` on `api-keys create` / `list` is listed in the CLI 69.10.0 help. The `vercel ai-gateway access-policies` command itself is described in the release notes as hidden and has no documentation page, so it is not covered here
- Source: https://vercel.com/docs/cli/release-notes and the `help.json` shipped in the `vercel` 69.10.0 npm package (fetched 2026-12-26; `--access-policy`)

## Related

- [mcp.md](./mcp.md)
- [setup.md](./setup.md)
