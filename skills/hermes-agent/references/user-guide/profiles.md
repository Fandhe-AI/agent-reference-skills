# Agents (profiles)

An agent (formerly called a profile; the CLI still manages agents with `hermes profile`) is a separate Hermes home directory with its own `config.yaml`, `.env`, `SOUL.md`, memories, sessions, skills, cron jobs, and state database. Creating a profile also creates a command alias of the same name (`coder chat`, `coder setup`).

## Signature / Usage

```bash
hermes profile create coder       # creates profile + "coder" command alias
coder chat                        # start chatting (keys and model come from the current profile)
```

Targeting a profile:

```bash
hermes -p coder chat
hermes --profile=coder doctor
hermes chat -p coder -q "hello"    # works in any position
hermes profile use coder           # sticky default
hermes profile use default         # switch back
```

## Options / Props

`hermes profile create <name>` flags:

| Flag | Description |
|------|-------------|
| (none) | Blank agent with bundled skills seeded; it gets the current agent's API keys (bot tokens and allowlists left out) and model, and shares the default agent's logins |
| `--description "<role>"` | Role text used by the kanban orchestrator for routing (`hermes profile describe` sets it later) |
| `--clone` | Copy `config.yaml`, `.env`, `SOUL.md`, skills, `memories/MEMORY.md` and `memories/USER.md`, external memory-provider config, and `plugins/`; sessions, `state.db`, and cron start empty |
| `--clone-from <source>` | Select the source profile; implies `--clone` |
| `--clone-all` | Copy everything except per-profile history (sessions, `state.db`, `backups/`, `state-snapshots/`, `checkpoints/`) and cron jobs |
| `--isolated-auth` | Copy the logins (`auth.json`) once instead of sharing them (an agent created from a named agent always gets a copy; single-use OAuth logins can't be copied, so for those providers the new agent reads the default agent's and `profile create` says which; the exception is a provider for which the copy's `auth.json` kept another credential, a stored API key or for Nous an agent key, which the new agent uses instead) |
| `--no-credentials` | Copy no keys, logins or model; run `<name> setup` afterwards |
| `--clone-channels` | Keep the source's messaging channels (bot tokens, allowlists, platform config); refused when a running multiplexed gateway already serves the source |
| `--sync-imports` | Carry `import-sync.json` (written by `hermes import-agent`, the `agent-importers` plugin) so `hermes -p <name> import-agent --sync` keeps pulling from the same external Claude Code / Codex / Cursor trees (`~/.claude` / `~/.codex` / `~/.cursor`) |

Management commands:

```bash
hermes profile list
hermes profile show coder
hermes profile rename coder dev-bot
hermes profile migrate-identity coder dev-bot
hermes profile purge-identity dev-bot
hermes profile export coder   # pack into ~/.hermes/profile-exports/coder-<timestamp>.tar.gz (shareable; keys stripped)
hermes profile import coder.tar.gz
hermes profile delete coder [--yes]
```

Pin a project directory (a profile is not a workspace or sandbox):

```yaml
terminal:
  backend: local
  cwd: /absolute/path/to/project
```

## Notes

- A directory under `~/.hermes/profiles/` counts as a profile only if it holds one of `config.yaml`, `.env`, `SOUL.md`, `profile.yaml`, `auth.json`, `state.db`. Never point two agent processes at the same Hermes home; use an external memory provider for shared memory.
- Terms (v1.0.0): agent (persistent home; formerly "profile"), running agent (the process using it), roster agent (an agent shown in the Desktop / Webapp Agents roster; a Bot Mode bot in earlier docs), messaging bot (platform account), subagent (child from `delegate_task`).
- When a gateway is running for the current agent, `profile create` asks it to make the agent, so the CLI, dashboard and Desktop create through the same process. With `HERMES_TUI_GATEWAY_URL` set the agent is made on that gateway's machine, and if it can't be reached the command fails and nothing is created locally. With no gateway running it is made in the terminal's own process.
- A cloned agent with no model selection of its own inherits the current agent's model without querying the provider's catalog; provider and model stay pinned to the source selection, URL and credential references use the new agent's environment, and the source's model-level key, key pointer and context-length settings are not copied. Explicit model selections are still validated.
- Desktop: **Cmd+K -> Export agent... / Import agent...** (chat: `/backup export`, `/backup import`).
- Messaging channels (bot tokens, allowlists, `platforms:` sections, `gateway.multiplex_profiles` / `profile_routes`, pairing state) are never cloned unless `--clone-channels`; credentials shared with non-channel capabilities (`HASS_*`, `TWILIO_*`, `EMAIL_*`) are stripped only when the source's gateway would run that adapter.
- OAuth logins for Anthropic, OpenAI Codex, xAI, and Nous Portal (Nous added in v1.0.2) use single-use refresh tokens and are not copied; the clone reads the root `~/.hermes/auth.json` unless the copy's saved logins (`auth.json`) kept another credential for that provider (a stored API key, or for Nous an agent key), which it uses instead. A key in the agent's `.env` does not shadow the root login. Give a profile its own login with `hermes -p <name> auth add <provider>`. Static API keys are copied.
- Profiles do not sandbox the agent. `cwd: "."` on the local backend means the launch directory, not the profile directory. `SOUL.md` changes apply to new sessions.
- By default one host gateway process multiplexes every profile (`gateway.multiplex_profiles` defaults to true); install and start it from the default agent (`hermes gateway install`, `hermes gateway start`; a systemd/launchd service, or a Scheduled Task on Windows). Named-profile `gateway install` / `start` is refused (exit 78) and points at the host gateway, except that `start` brings back an agent parked with `gateway stop`. Fold an older per-agent layout onto one gateway with `hermes gateway migrate --multiplex`. A separate `hermes-gateway-<name>` service is only for a fleet split across UNIX users or a `HERMES_HOME` outside `profiles/`, and needs `--force` (`hermes -p coder gateway install --force`).
- Where a per-profile gateway does run, the same bot token on two profiles is blocked (Telegram, Discord, Slack, WhatsApp, Signal), with per-profile service names such as `hermes-gateway-coder`. Inside the official Docker image, per-profile gateways are s6-supervised.
- The default profile is `~/.hermes` itself; its ID is always `default`. `hermes profile rename default <name>` sets only a display name (`display_name` in `~/.hermes/profile.yaml`). The default profile cannot be deleted; use `hermes uninstall`. If the sticky profile's directory is deleted by hand, ordinary commands refuse until `hermes profile use default`.
- `HERMES_HOME` is the profile boundary; `HOME` stays the real user home on host installs. `terminal.home_mode: profile` runs tool subprocesses with `HOME={HERMES_HOME}/home`; `HERMES_REAL_HOME` exposes the actual home.
- `hermes update` pulls code once and syncs bundled skills to all profiles; user-modified skills are never overwritten. Shell completion: `eval "$(hermes completion bash)"` or `zsh`.
- Sharing: export file (`/backup export`, `/backup import`) or git distribution (`hermes profile install` / `update`). PM state (`installs/`, `tools/`, `cache/`) is excluded from export/import/distribution. Approvals stay with the machine that gave them: an imported agent starts without shell-hook approvals (`shell-hooks-allowlist.json`, `hooks_auto_accept`), plugin capability grants or saved `command_allowlist` entries, even when moving your own agent. Review a user plugin with `hermes -p <name> plugins enable <plugin>` (interactive); noninteractive sessions skip unapproved hooks. When replacing an existing distribution config, Hermes stops if either config cannot be read or parsed.
- Memory providers get a hook when a profile that selects them is created or renamed. Honcho (1.2.0 and later) uses it to give a cloned profile its own AI peer in the same user workspace and keeps that peer on rename; for an imported profile, run `hermes honcho sync`.
- Inside the official Docker image, `hermes profile create <name>` registers an s6 service slot at `/run/hermes-service/gateway-<name>/` (v0.22.2 documented `/run/service/gateway-<name>/`).
- Source: https://hermesagent.com/docs/user-guide/profiles (v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24)

### Migration (v0.22 -> v0.23)

- Migration (v0.22 -> v0.23): the s6 per-profile service slot path in the Docker image moved from `/run/service/gateway-<name>/` to `/run/hermes-service/gateway-<name>/`.

## Related

- [profile-distributions.md](./profile-distributions.md)
- [multi-profile-gateways.md](./multi-profile-gateways.md)
- [bot-mode.md](./bot-mode.md)
- [import-from-other-agents.md](./import-from-other-agents.md)
