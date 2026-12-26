# Public Plugin API

The Hermes modules and names a plugin may import; `hermes plugins validate` warns, without failing, on any other import of a Hermes module.

## Signature / Usage

Adapted (not in the official docs): the page is a generated table with no code; this import is taken from the Delegation Provider Plugins page and uses a module the table allows as a whole module (`agent.delegation_provider`).

```python
from agent.delegation_provider import DelegationProvider, DelegationRouteError
```

## Options / Props

A module row allows the module and every name in it that does not start with an underscore; a row with a name allows that one name only. Whole-module entries (grouped):

| Group | Modules |
|---|---|
| Provider seams | `agent.browser_provider`, `agent.context_engine`, `agent.delegation_backends`, `agent.delegation_provider`, `agent.image_gen_provider`, `agent.memory_manager`, `agent.memory_provider`, `agent.terminal_env_provider`, `agent.video_gen_provider`, `agent.web_search_provider`, `agent.transcription_provider`, `agent.tts_provider`, `providers`, `providers.base` |
| Agent runtime | `agent.account_usage`, `agent.acp_client`, `agent.credential_pool`, `agent.secret_scope`, `agent.secret_sources.base`, `agent.subagent_lifecycle`, `agent.transports`, `agent.transports.chat_completions`, `agent.context_references`, `agent.plugin_llm` |
| Gateway | `gateway.config`, `gateway.platform_registry`, `gateway.platforms._shared`, `gateway.platforms.base`, `gateway.platforms.event`, `gateway.platforms.helpers`, `gateway.status` |
| CLI / config | `cli`, `hermes_cli.model_setup`, `hermes_cli.auth_oauth_pkce_plugin`, `hermes_cli.config`, `hermes_cli.plugin_events`, `hermes_cli.plugin_provider_requests`, `hermes_cli.dashboard_auth`, `hermes_cli.platform_actions`, `hermes_cli.cli_output` |
| Misc | `hermes_constants`, `hermes_platform`, `hermes_secret_port`, `plugins.plugin_storage`, `persistence`, `persistence.conversation.messages`, `persistence.conversation.search`, `persistence.conversation.sessions`, `persistence.housekeeping.maintenance`, `persistence.housekeeping.state_meta`, `persistence_assembly`, `plugins.memory.config_schema`, `cron.plugin_api`, `agent.gemini_model_family`, `agent.gemini_urls`, `agent.output_budget_timeout`, `plugins.plugin_utils`, `pm`, `tools.browser_supervisor`, `tools.browser_supervisor_capture`, `tools.computer_use.backend`, `tools.registry`, `cron.execution_identity` |

Single-name entries (module: names):

| Module | Names |
|---|---|
| `hermes_cli.auth_model_picker` | `prompt_model_selection` |
| `hermes_cli.auth` | `resolve_external_process_provider_credentials`, `default_httpx_verify`, `get_provider_auth_state`, `nous_portal_base_url`, `resolve_nous_access_token` |
| `hermes_cli.plugins` / `plugins_ledger` / `plugins_state` | `PluginContext` / `PluginRegistration` / `PluginState` |
| `agent.runtime_cwd`, `agent.usage_pricing`, `hermes_cli.auth_constants` | `resolve_agent_cwd`, `CostResult`, `AuthError` |
| `tools.environments`, `tools.environments.base` | `BaseEnvironment` |
| `utils` | `atomic_json_write`, `read_json_or_empty` |
| `gateway.platforms.access_policy_mixin` | `OwnAccessPolicyMixin` |
| `tools.approval` | `resolve_gateway_approval`, `resolve_gateway_approval_card` |
| `gateway.approval_actor` | `approval_refusal`, `refusal_text`, `approval_is_list_only`, `slash_confirm_refusal`, `clarify_refusal`, `picker_refusal`, `update_prompt_refusal` |
| `tools.clarify_gateway` | `get_pending`, `resolve_gateway_clarify`, `mark_awaiting_text`, `SKIPPED` |
| `tools.url_safety` | `is_safe_url`, `create_ssrf_safe_async_client`, `create_ssrf_safe_client` |
| `gateway.platforms._http_client_limits` | `platform_httpx_limits` |
| `hermes_cli.gateway_setup_wizard` | `print_setup_header`, `confirm_reconfigure`, `offer_home_channel`, `save_env_values`, `prompt_csv` |
| `hermes_cli.setup` | `prompt`, `prompt_choice`, `prompt_yes_no` |
| `tools.skills_tool` | `find_all_skills`, `sort_skills`, `skill_search_dirs`, `locate_skill`, `skill_lookup_path_error` |
| `tools.skills_sync` / `tools.skill_usage` | `dir_hash` / `read_skill_name` |
| `gateway.session_context` | `get_session_env` |
| `agent.redact` | `redact_sensitive_text` |
| `hermes_cli.plugin_rpc` | `PluginClientRequestError` |
| `hermes_cli.plugin_session` | `session_client`, `turn_client`, `turn_origin`, `session_viewers`, `active_clients`, `webhook_delivery_platforms`, `session_source`, `in_delegated_child`, `fork_origin` |
| `agent.browser_page_backend` | `BrowserPageBackend` |
| `agent.credential_pool_plugin` | `external_process_pool_key` |
| `hermes_cli.auth_zai_kimi` | `detect_cached_zai_base_url` |
| `agent.vault_backends.base` | `LoginBackend` |
| `agent.vault_store` | `VaultItemMeta` |
| `hermes_state` | `AsyncSessionDB`, `DEFAULT_DB_PATH`, `DeletedWalGenerationError`, `SessionCompressionInProgressError`, `SessionDB`, `SessionExportTooLargeError`, `SessionResumeTooLargeError`, `StateDbCorruptError`, `StateDbReplacedError`, `WriterMutexTimeout`, `apply_database_pragmas`, `apply_wal_with_fallback`, `classify_persistence_error`, `divert_session_transcript_jsonl`, `format_session_db_unavailable`, `get_hermes_home`, `get_last_init_error`, `holder_pid_checkable`, `is_malformed_db_error`, `is_sqlite_lock_error`, `maintain_after_commit`, `make_user_dir`, `mkdir_under_hermes_home`, `note_read_pool_exhausted`, `preflight_db_writability`, `read_only_db_uri`, `resolved_max_export_messages`, `resolved_max_resume_messages`, `storage_corrupt_reason`, `storage_state`, `write_site`, `writer_mutex_until` |
| `hermes_state_registry` | `acquire`, `release`, `release_or_close` |
| `hermes_time` | `deadline_clock` |
| `sqlite_support` | `apply_wal_with_fallback`, `apply_database_pragmas`, `preflight_db_writability`, `read_only_db_uri` |
| `storage_errors` | `classify_persistence_error`, `is_sqlite_lock_error`, `is_malformed_db_error` |
| `session_rescue` | `divert_session_transcript_jsonl` |
| `storage_user_copy` | `format_session_db_unavailable`, `get_last_init_error` |
| `storage_limits` | `resolved_max_export_messages`, `resolved_max_resume_messages` |
| `process_identity` | `holder_pid_checkable` |
| `hermes_dir_acl` | `make_user_dir` |
| `approval.slash_confirm` | `resolve` |
| `gateway.response_filters` | `is_autonomous_silence_response`, `is_intentional_silence_response`, `strip_trailing_silence_marker` |
| `gateway.platforms.session_model` | `SessionModelPickerProvider`, `SessionModelSettings` |
| `agent.file_safety` | `get_read_block_error`, `raise_if_read_blocked`, `is_write_denied`, `get_write_denied_error` |
| `hermes_yaml` | `safe_load`, `safe_dump` |
| `hermes_cli.urllib_security` | `open_credentialed_url` |
| `agent.retry_utils` | `parse_retry_after_seconds` |
| `agent.aux_accounting` | `main_endpoint_pricing_key` |
| `hermes_cli.version_info` | `hermes_user_agent` |
| `hermes_cli.auth_xai` | `resolve_xai_http_credentials`, `has_xai_credentials` |
| `hermes_cli.chat_launch` | `hermes_command`, `print_exit_summary` |
| `hermes_cli.gateway_chat` | `shell_client_env` |
| `hermes_cli.session_worktree` | `create`, `restore`, `finish` |
| `hermes_cli.profiles_run_elsewhere` | `mark_profile_run_elsewhere`, `clear_profile_run_elsewhere`, `run_elsewhere` |
| `hermes_cli.gateway_platform_live` | `reconcile_running_gateway_platforms` |
| `agent.bounded_response` | `read_streaming_error_body` |
| `agent.process_bootstrap` | `build_keepalive_http_client` |
| `agent.reasoning_effort` | `bare_gemini_model_id`, `clamp_effort`, `gemini_thinking_config`, `gemini_top_thinking_level` |
| `agent.ssl_verify` | `resolve_httpx_verify` |
| `hermes_cli.config_providers` | `get_custom_provider_tls_settings` |
| `tools.schema_sanitizer` | `normalize_type_array` |
| `hermes_cli.config_effective` | `load_root_config`, `RootConfigUnavailable` |
| `agent.estop` | `check_paused` |

## Notes

- The page is generated by `scripts/gen_plugin_api_docs.py` from `hermes_cli/data/plugin_api.json`; the validator reads the same list (catalog rule 9: public surfaces only). This page condenses the official table (which also records where each row is documented); see the official page for the per-row "Listed from" column.
- `hermes_state` is no longer a whole-module entry: it is deprecated (removed in v1.3.0) and only the names listed in the table above remain allowed; use the `persistence` storage interface modules (whole-module entries above) instead. `hermes_state_registry` (`acquire`, `release`, `release_or_close`) and `hermes_time` (`deadline_clock`) are single-name entries.
- Standard library, third-party packages, the plugin's own modules and imports under `if TYPE_CHECKING:` are never flagged.
- Adapted from the official docs: the Signature / Usage import is borrowed from the Delegation Provider Plugins page (the public API page has no code block).
- v1.0.8 adds `hermes_secret_port` (whole module) and `agent.estop.check_paused` (hold new work while Hermes is paused) to the public surface.
- v1.1.1: new Python plugins import Hermes code only from `hermes_sdk` and its public submodules (whole modules: `hermes_sdk`, `.commands`, `.context`, `.gemini`, `.hooks`, `.memory`, `.middleware`, `.models`, `.platform`, `.providers`, `.services`, `.surface`, `.terminal`, `.testing`); the other rows stay for existing `register(ctx)` plugins and cases outside the SDK. See the [Python SDK guide](./python-sdk-guide.md).
- v1.1.1 adds `hermes_cli.skill_catalog` (`SkillCatalogProvider`) and `tools.skill_usage` (`skill_file_lock`) for [plugin-served skill catalogs](./skill-catalog-provider.md).
- Source: https://hermesagent.com/docs/developer-guide/plugins/public-api (pinned to v1.0.3, retrieved 2026-12-13; updated to v1.0.8, 2026-12-23; v1.0.8 -> v1.1.1 differences applied 2026-12-26)

## Related

- [Build a Hermes Plugin](./plugins.md)
- [Plugin catalog submission](./plugins-catalog-submission.md)
