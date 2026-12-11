# Memory Providers

External memory provider plugins that give the agent persistent cross-session knowledge beyond built-in MEMORY.md and USER.md. Only one external provider is active at a time; built-in memory stays active alongside it.

## Signature / Usage

```bash
hermes memory setup      # interactive picker + configuration
hermes memory status     # check what's active
hermes memory off        # disable external provider
```

```yaml
memory:
  provider: honcho  # or hindsight / supermemory / mem0 / openviking / holographic / byterover / retaindb / memori
                    # (plugin catalog: run `hermes plugins install <name>` first)
```

## Provider Comparison

| Provider | Storage | Cost | Tools | Setup | Unique Feature |
|----------|---------|------|-------|-------|----------------|
| Honcho (catalog) | Cloud / self-hosted | Paid / Free | 5 | `hermes plugins install honcho` | Dialectic user modeling, session-scoped context |
| OpenViking (catalog) | Self-hosted | Free (AGPL-3.0) | 6 | `hermes plugins install openviking` + server | Filesystem hierarchy, tiered loading (L0 ~100 tokens, L1 ~2k, L2 full) |
| Mem0 (catalog) | Cloud / self-hosted / OSS | Free / Paid | 4 | `hermes plugins install mem0` | Server-side LLM extraction; platform / selfhosted / oss modes |
| Hindsight (catalog) | Cloud / local | Free / Paid | 3 | `hermes plugins install hindsight` | Knowledge graph, `hindsight_reflect` synthesis |
| Holographic (catalog) | Local SQLite | Free | 2 | `hermes plugins install holographic` | HRR algebra, trust scoring |
| Supermemory (catalog) | Cloud / self-hosted | Free / Paid | 4 | `hermes plugins install supermemory` | Context fencing, multi-container |
| ByteRover (Hermes Labs, unsupported) | Local / cloud | Free / Paid | 3 | `hermes plugins install byterover` + `brv` CLI | Pre-compression extraction |
| RetainDB (Hermes Labs, unsupported) | Cloud | Paid | 10 | `hermes plugins install retaindb` | Delta compression, hybrid search |
| Memori | Cloud | Free / Paid | 5 | `hermes-memori` (external) | Tool-aware memory, structured recall |

## Tools by provider

| Provider | Tools |
|---|---|
| Honcho | `honcho_profile`, `honcho_search`, `honcho_context`, `honcho_reasoning`, `honcho_conclude` |
| OpenViking | `viking_search`, `viking_read`, `viking_browse`, `viking_remember`, `viking_forget`, `viking_add_resource` |
| Mem0 | `mem0_search`, `mem0_add`, `mem0_update`, `mem0_delete` |
| Hindsight | `hindsight_retain`, `hindsight_recall`, `hindsight_reflect` |
| Holographic | `fact_store` (add, search, probe, related, reason, contradict, update, remove, list), `fact_feedback` |
| RetainDB | `retaindb_profile`, `retaindb_search`, `retaindb_context`, `retaindb_remember`, `retaindb_forget`, `retaindb_upload_file`, `retaindb_list_files`, `retaindb_read_file`, `retaindb_ingest_file`, `retaindb_delete_file` |
| ByteRover | `brv_query`, `brv_curate`, `brv_status` |
| Supermemory | `supermemory_store`, `supermemory_search`, `supermemory_forget`, `supermemory_profile` |
| Memori | `memori_recall`, `memori_recall_summary`, `memori_quota`, `memori_signup`, `memori_feedback` |

## Options / Props

Honcho (`$HERMES_HOME/honcho.json` > `~/.hermes/honcho.json` > `~/.honcho/config.json`):

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `apiKey` | string | — | Cloud key |
| `baseUrl` | string | — | Self-hosted URL |
| `peerName` | string | — | Peer identity |
| `aiPeer` | string | host key | Peer identity |
| `workspace` | string | host key | Shared workspace |
| `contextCadence` | number | `1` | Min turns between base-layer `context()` calls |
| `dialecticCadence` | number | `2` | Min turns between `peer.chat()` LLM calls |
| `dialecticDepth` | number | `1` | `.chat()` passes per invocation, clamped 1-3 |
| `dialecticReasoningLevel` | string | `'low'` | `minimal` / `low` / `medium` / `high` / `max` |
| `recallMode` | string | `'hybrid'` | `hybrid` / `context` / `tools` |
| `writeFrequency` | string or integer | `'async'` | `async` / `turn` / `session` / integer N |
| `observationMode` | string | `'directional'` | `directional` / `unified` |
| `sessionStrategy` | string | `'per-directory'` | `per-directory` / `per-repo` / `per-session` / `global` |
| `pinUserPeer` | boolean | `false` | Gateway identity mapping only |
| `userPeerAliases` | map | `{}` | Gateway identity mapping only |
| `runtimePeerPrefix` | string | `""` | Gateway identity mapping only |

Mem0 (`$HERMES_HOME/mem0.json`). Secret `MEM0_API_KEY` goes in `~/.hermes/.env`.

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `mode` | string | — | `platform` / `oss` |
| `host` | string | — | Self-hosted server; do not combine with `mode: oss` |
| `user_id` | string | `hermes-user` | — |
| `agent_id` | string | `hermes` | — |
| `rerank` | boolean | `false` | Platform only |
| `sync_max_chars` | number | `450` | — |

Hindsight (`$HERMES_HOME/hindsight/config.json`):

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `mode` | string | — | `cloud` / `local_embedded` / `local_external` |
| `bank_id` | string | `hermes` | — |
| `recall_budget` | string | `mid` | — |
| `memory_mode` | string | `hybrid` | — |
| `auto_retain` | boolean | `true` | — |
| `auto_recall` | boolean | `true` | — |
| `retain_async` | boolean | `true` | — |
| `retain_context` | — | — | — |
| `retain_tags` | — | — | — |
| `retain_source` | — | — | — |
| `retain_user_prefix` | — | — | — |
| `retain_assistant_prefix` | — | — | — |
| `recall_tags` | — | — | — |

Holographic (`plugins.hermes-memory-store` in `config.yaml`):

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `db_path` | string | `$HERMES_HOME/memory_store.db` | — |
| `auto_extract` | boolean | `false` | — |
| `default_trust` | number | `0.5` | — |

Supermemory (`$HERMES_HOME/supermemory.json`). Env: `SUPERMEMORY_API_KEY`, `SUPERMEMORY_BASE_URL`, `SUPERMEMORY_CONTAINER_TAG`.

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `base_url` | string | `https://api.supermemory.ai` | — |
| `container_tag` | string | `hermes` | Supports `{identity}` |
| `auto_recall` | — | — | — |
| `auto_capture` | — | — | — |
| `max_recall_results` | number | `10` | — |
| `profile_frequency` | number | `50` | — |
| `capture_mode` | string | `all` | — |
| `search_mode` | string | — | `hybrid` / `memories` / `documents` |
| `api_timeout` | number | `5.0` | — |

## Notes

- When active, Hermes injects provider context into the system prompt, prefetches memories before each turn, syncs turns after each response, extracts on session end, mirrors built-in memory writes, and adds provider tools. Everything handed to a provider passes through the secret scrub first (even with `security.redact_secrets: false`); shapeless credentials are not detected.
- Honcho, OpenViking, Mem0, Hindsight, Holographic and Supermemory moved out of the Hermes tree to the plugin catalog. `hermes update` (and the first agent start) installs the catalog plugin for each profile naming the provider; with `security.allow_lazy_installs: false` the exact `hermes plugins install <name>` command is printed instead. `memory.provider`, config files and stored memories are untouched.
- ByteRover and RetainDB (Hermes Labs): they used to ship inside Hermes and now install from the plugin catalog as Hermes Labs plugins (https://github.com/NousResearch/hermes-labs-plugins), built by Nous Research, **not supported** and likely not maintained going forward. An agent that already had `memory.provider: byterover` or `retaindb` gets the plugin installed automatically (one-time notice; when a cron job migrates first, the notice waits for the next CLI, TUI, Desktop or chat session); an agent whose `plugins.disabled` lists the provider is left alone. Needs Hermes 0.22.0 or newer. Only providers that shipped with Hermes are auto-installed for a `memory.provider` name; any other catalog plugin is never installed for you.
- ByteRover setup: `npm install -g byterover-cli` (the `brv` CLI, installed separately), `hermes plugins install byterover`, `hermes config set memory.provider byterover`; `BRV_API_KEY` for cloud sync; knowledge tree at `$HERMES_HOME/byterover/`. RetainDB setup: `hermes plugins install retaindb`, `hermes config set memory.provider retaindb`, `RETAINDB_API_KEY` in `~/.hermes/.env` (`RETAINDB_BASE_URL` for a self-hosted instance); project names are derived per agent.
- Credential-named URL query parameters (`?api_key=...`, `?accessToken=...`) and URL userinfo are masked too in what a provider stores; the arguments of the provider's own tools keep their URLs intact.
- Supermemory `hermes update`: without a terminal (Desktop app, script, service) an agent with `security.allow_lazy_installs: false` gets the `hermes -p <profile> plugins install supermemory` command instead.
- A memory provider is activated by `memory.provider`, not `plugins.enabled`; `hermes plugins enable hindsight` does not activate it. Hindsight reads `$HERMES_HOME/hindsight/config.json`, not a `memory.hindsight` section of `config.yaml`.
- OpenViking: when the local endpoint has nothing listening the plugin starts `openviking-server`, which inherits the full Hermes environment minus `PYTHONPATH`; start it yourself to avoid that. Env: `OPENVIKING_ENDPOINT`, `OPENVIKING_API_KEY`, `OPENVIKING_ACCOUNT`, `OPENVIKING_USER`; peer scoping via `memory.openviking.agent`.
- Mem0 setup flags: `hermes memory setup mem0 --mode <platform|selfhosted|oss> [--host ...] [--api-key ...] [--oss-llm ...] [--oss-vector ...] [--dry-run]`. The mem0ai SDK sends anonymous telemetry unless `MEM0_TELEMETRY=false`.
- Provider data is isolated per profile (local paths under `$HERMES_HOME/`, per-profile config files, profile-scoped project names for RetainDB, per-profile `.env` for OpenViking).
- Memori's `hermes-memori` is an external integration, not a `hermes pm install` package; do not let an external installer pip-install into Hermes's environment.
- Honcho per-profile host blocks: `hermes profile create coder --clone` (carries `memory.provider: honcho`) lets the Honcho plugin create a `hermes_coder` host block in `honcho.json` (`aiPeer: "coder"`, shared `workspace`, inherited `peerName` / `recallMode` / `writeFrequency` / `observation`); `hermes profile rename` re-keys that block, keeping its peers. Both need a Honcho plugin version with the profile hooks. `hermes honcho sync` backfills host blocks and AI peers for profiles without one (idempotent).
- Source: https://hermes-agent.nousresearch.com/docs/user-guide/features/memory-providers (pinned to v1.0.0, retrieved 2026-12-09)

### Migration (v0.22 -> v0.23)

- `hermes update` no longer backfills Honcho host blocks for existing profiles: run `hermes honcho sync` once for profiles created before Honcho was set up.
- The cloned-profile host block key is now `hermes_coder` (v0.22.2 docs said `hermes.coder`).

## Related

- [Memory](./memory.md)
- [Plugins](./plugins.md)
- [Plugin Catalog](./plugin-catalog.md)
