# Secrets

Hermes can pull API keys from external secret managers at process startup instead of storing them in `~/.hermes/.env`. Only the secret manager's bootstrap token lives in `.env`.

## Signature / Usage

```yaml
secrets:
  sources: [bitwarden]     # optional explicit ordering
  bitwarden:
    enabled: true
    project_id: "..."
  preserve_existing: [FEISHU_APP_SECRET, TELEGRAM_BOT_TOKEN]
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| secrets.sources | list | Optional explicit ordering of enabled sources |
| secrets.preserve_existing | list of env var names | Existing `.env` / shell value always wins, even against a source with `override_existing: true` |
| secrets.profile_alias | bool (default true) | Under a named agent (profile), vault secret `FOO_<PROFILE>` (`*_API_KEY`, `*_TOKEN`, `*_SECRET`, `*_KEY`, `*_PASSWORD` suffixes only) also hydrates `FOO` |

Supported sources: Bitwarden Secrets Manager (`bws`), 1Password (`op://` via `op` CLI), Command helper (any CLI printing `KEY=VALUE`).

## Notes

- Precedence per env var: (1) `.env` / shell wins unless the source sets `override_existing: true` (Bitwarden defaults to true); (2) mapped sources (`env:` map) beat bulk sources; (3) first source wins, later claims are skipped with a startup warning.
- `override_existing` never overwrites a var another source already claimed, and no source can overwrite another's bootstrap token (e.g. `BWS_ACCESS_TOKEN`).
- Injected credentials are labelled with their origin (e.g. `(from Bitwarden)`) in setup flows and `hermes model`.
- A var the vault supplies under its canonical name always beats an agent alias. `preserve_existing` and aliasing live in the orchestrator, so they apply to bundled and plugin sources.
- Child processes (terminal commands, `execute_code`, `no_agent` cron scripts) run with a sanitized env; only `terminal.env_passthrough` (or a skill's `required_environment_variables`) is declared for forwarding; variables supplied by an external secret source are also passed to children, except Hermes-managed credentials (provider keys, tool keys, bot / gateway / relay tokens; see the security page, "Credential passthrough"). Forwarded values use the owning agent's value (even when the agent is served by a multi-agent gateway or the Desktop/dashboard backend). An agent's declared value never reaches another agent's children. Provider credentials cannot be declared.
- Shared Bitwarden machine account: when several agents share one machine account and their gateways start together, Bitwarden may rate-limit with `429 Too Many Requests`. Hermes retries after the server-suggested delay (up to two retries), then falls back to the last successful fetch if cached (plaintext disk cache when `cache_ttl_seconds` > 0, or the encrypted cache when `encrypted_cache.enabled: true` and younger than a positive `encrypted_cache.max_stale_seconds`). Otherwise the agent starts without those secrets; stagger gateway restarts or give each agent its own machine account.
- Custom backends: subclass `agent.secret_sources.base.SecretSource` (`fetch(cfg, home_path) -> FetchResult`) and register with `ctx.register_secret_source(MySource())` in the plugin's `register(ctx)`. Bundled set is closed (Bitwarden, 1Password); others belong in plugin repos.
- Source: https://hermesagent.com/docs/user-guide/secrets (pinned to v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23)

### v1.0.8 additions

- Terminal commands, `execute_code` sandboxes and `no_agent` cron scripts run with a sanitized environment. The local terminal filters variables by name, not by source; a declared variable is forwarded with the owning agent's value.

## Related

- [Bitwarden Secrets Manager](./secrets-bitwarden.md)
- [1Password](./secrets-onepassword.md)
- [Command Helper Secret Source](./secrets-command.md)
- [Security](./security.md)
