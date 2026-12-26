# Python plugin SDK: Model provider profile

## Signature / Usage

### ProviderProfile

`from hermes_sdk.providers import ProviderProfile`

```python
ProviderProfile(
    name: str,
    api_mode: str = 'chat_completions',
    aliases: tuple = (),
    display_name: str = '',
    description: str = '',
    signup_url: str = '',
    hidden: bool = False,
    env_vars: tuple = (),
    base_url: str = '',
    models_url: str = '',
    auth_type: str = 'api_key',
    supports_health_check: bool = True,
    supports_model_listing: bool = True,
    auth_handler: Callable[[str, Any], Any] | None = None,
    refresh_credential: Callable[[Any], Any] | None = None,
    classify_api_error: Callable[..., Any] | None = None,
    supports_vision: bool = False,
    supports_vision_tool_messages: bool = True,
    supports_prompt_cache_key: bool = False,
    native_reasoning_details_type: str | None = None,
    process_command: str = '',
    process_args: tuple = (),
    process_command_env_vars: tuple = (),
    process_args_env_var: str = '',
    fallback_models: tuple = (),
    model_aliases: dict = dict(),
    hostname: str = '',
    default_headers: dict[str, str] = dict(),
    fixed_temperature: Any = None,
    default_max_tokens: int | None = None,
    unsupported_response_formats: tuple = (),
    default_aux_model: str = '',
    model_capabilities: dict[str, dict[str, Any]] = dict(),
    *,
    supports_streaming: bool | None = None,
    prompt_cache_max_ttl: str | None = None,
    prompt_cache_markers_from_catalog: bool = False,
    prompt_cache_spec: str | None = None,
    login_args: tuple = (),
    use_builtin_acp: bool = False,
    acp_options: AcpOptions | None = None,
    acp_keep_env: tuple[str, ...] = (),
    login_dir_env_var: str = '',
    serves_cli_logins: tuple = (),
    forwards_max_tokens: bool = False,
    account_card: dict[str, Any] = dict(),
    account_status: Callable[[], Any] | None = None,
    start_device_login: Callable[[], Any] | None = None,
    poll_device_login: Callable[[Any], Any] | None = None,
    save_device_login: Callable[[Any], None] | None = None,
    start_pkce_login: Callable[[], PKCEStartResult | PKCESession] | None = None,
    disconnect_account: Callable[..., Any] | None = None,
    proactive_refresh_margin_seconds: int | None = None,
    secret_env_vars: tuple[str, ...] = (),
    single_use_refresh_token: bool = False,
    model_setup_flow: Callable[[Any, str, Any], Any] | None = None,
    setup_reasoning_efforts: Callable[[str], Any] | None = None,
    request_timeout_seconds: float | None = None,
    stale_timeout_seconds: float | None = None,
    hostnames: tuple = (),
    metadata_hostnames: tuple = (),
    models_dev_id: str = '',
    ambient_credentials: bool = False,
    responses_replay_item_ids: bool = True,
    responses_prompt_cache_key: bool = True,
    responses_issuer_kind: str = '',
    responses_trusts_completed_status: bool = True,
    responses_native_compaction: bool = True,
    responses_profile_reasoning: bool = False,
    message_carrier_opaque: str = '',
    message_carrier_text: str = '',
    replays_tool_call_signatures: bool = False,
    picker_catalog: Callable[[bool], Any] | None = None,
    static_models: tuple = (),
    catalog_credential_files: tuple = (),
    relay_aware_catalog: bool = False,
    picker_after: str = '',
    picker_group: tuple = (),
    catalog_aliases: bool = False,
    aggregator: bool = False,
    provider_overlay: dict = dict(),
    overlay_aliases: tuple = (),
    registry_auth_type: str = '',
    base_url_env_var: str = '',
    registry_after: str = '',
    strict_client: bool = False,
)
```

```python
ProviderProfile.supports_callable_usage_key: bool = False
```

```python
ProviderProfile.fetch_account_usage(*, base_url: str | None = None, api_key: str | None = None) -> AccountUsageSnapshot | AccountUsage | None
```

```python
ProviderProfile.account_usage_policy() -> Mapping[str, Any] | None
```

```python
ProviderProfile.resolve_aux_model(*, vision: bool = False) -> str
```

```python
ProviderProfile.get_hostname() -> str
```

```python
ProviderProfile.prepare_messages(messages: list[dict[str, Any]]) -> list[dict[str, Any]]
```

```python
ProviderProfile.build_extra_body(*, session_id: str | None = None, **context: Any) -> dict[str, Any]
```

```python
ProviderProfile.default_reasoning_config(model: str | None = None) -> dict | None
```

```python
ProviderProfile.build_api_kwargs_extras(*, reasoning_config: dict | None = None, **context: Any) -> tuple[dict[str, Any], dict[str, Any]]
```

```python
ProviderProfile.build_client_kwargs_extras(**context: Any) -> dict[str, Any]
```

```python
ProviderProfile.default_vision_model() -> str | None
```

```python
ProviderProfile.get_model_context_length(model: str) -> int | None
```

```python
ProviderProfile.get_usage_cost(model: str, usage: Any) -> Any | None
```

```python
ProviderProfile.get_max_tokens(model: str | None) -> int | None
```

```python
ProviderProfile.supported_reasoning_efforts(model: str | None) -> tuple[str, ...] | None
```

```python
ProviderProfile.api_mode_for_model(model: str, *, api_key: str | None = None) -> str | None
```

```python
ProviderProfile.client_headers(*, base_url: str, api_key: str = '', has_images: bool = False) -> dict[str, str] | None
```

```python
ProviderProfile.request_headers(*, base_url: str, model: str = '', user_initiated: bool = False) -> dict[str, str]
```

```python
ProviderProfile.max_tokens_param(*, base_url: str, model: str = '') -> str | None
```

```python
ProviderProfile.listed() -> bool
```

```python
ProviderProfile.create_client(**client_kwargs: Any) -> Any | None
```

```python
ProviderProfile.setup_status(**kwargs: Any) -> dict[str, Any] | None
```

```python
ProviderProfile.discover_models(**kwargs: Any) -> list[dict[str, Any]] | None
```

```python
ProviderProfile.fetch_models(*, api_key: str | None = None, base_url: str | None = None, timeout: float = 8.0) -> list[str] | None
```

```python
ProviderProfile.live_context_length(model: str, *, api_key: str = '', base_url: str = '') -> int | None
```

```python
ProviderProfile.normalize_model_id(model: str, *, api_key: str = '') -> str | None
```

```python
ProviderProfile.resolve_api_key_secret() -> tuple[str, str] | None
```

```python
ProviderProfile.runtime_base_url(*, api_key: str, default: str, env_url: str) -> str | None
```

```python
ProviderProfile.prepare_pool_entry(entry: Any, api_key: str) -> str
```

```python
ProviderProfile.seed_pool_credentials(*, suppressed_sources: frozenset[str], explicitly_configured: bool) -> list[dict] | None
```

```python
ProviderProfile.remove_credential_source(source: str) -> tuple[tuple[str, ...], tuple[str, ...]] | None
```

```python
ProviderProfile.refresh_runtime_credentials(*, reason: str) -> tuple[str, str | None] | None
```

```python
ProviderProfile.is_stale_credential_error(*, status_code: int | None, message: str) -> bool
```

```python
ProviderProfile.credential_refresh_notice(*, reason: str) -> str
```

```python
ProviderProfile.request_rejection_hint(*, status_code: int | None, base_url: str) -> tuple[str, ...]
```

```python
ProviderProfile.external_auth_evidence() -> tuple[bool, str | None] | None
```

```python
ProviderProfile.missing_credentials_hint() -> str | None
```

```python
ProviderProfile.missing_command_hint() -> str | None
```

```python
ProviderProfile.login_env() -> dict[str, str]
```

```python
ProviderProfile.reasoning_payload(model: str | None, reasoning_config: dict | None, *, base_url: str) -> dict | None
```

```python
ProviderProfile.replay_message_carriers(values: dict[str, Any], *, model: str | None, base_url: str) -> dict[str, Any]
```

```python
ProviderProfile.replays_function_thought_signature(*, model: str | None, base_url: str) -> bool
```

```python
ProviderProfile.probe_models(*, base_url: str, api_key: str | None = None, timeout: float = 5.0) -> tuple[list[str] | None, str, str] | None
```

```python
ProviderProfile.invalidate_catalog_cache() -> None
```

```python
ProviderProfile.implicit_max_output_tokens(*, model: str | None = None, base_url: str = '') -> int | None
```

```python
ProviderProfile.validate_setup_api_key(api_key: str, *, base_url: str = '') -> bool
```

## Options / Props

| Name | Members | Description |
| --- | --- | --- |
| `ProviderProfile` | `supports_callable_usage_key`, `fetch_account_usage`, `account_usage_policy`, `resolve_aux_model`, `get_hostname`, `prepare_messages`, `build_extra_body`, `default_reasoning_config`, `build_api_kwargs_extras`, `build_client_kwargs_extras`, `default_vision_model`, `get_model_context_length`, `get_usage_cost`, `get_max_tokens`, `supported_reasoning_efforts`, `api_mode_for_model`, `client_headers`, `request_headers`, `max_tokens_param`, `listed`, `create_client`, `setup_status`, `discover_models`, `fetch_models`, `live_context_length`, `normalize_model_id`, `resolve_api_key_secret`, `runtime_base_url`, `prepare_pool_entry`, `seed_pool_credentials`, `remove_credential_source`, `refresh_runtime_credentials`, `is_stale_credential_error`, `credential_refresh_notice`, `request_rejection_hint`, `external_auth_evidence`, `missing_credentials_hint`, `missing_command_hint`, `login_env`, `reasoning_payload`, `replay_message_carriers`, `replays_function_thought_signature`, `probe_models`, `invalidate_catalog_cache`, `implicit_max_output_tokens`, `validate_setup_api_key` | Base provider profile — subclass or instantiate with overrides. |

## Notes

- Beta: requires Hermes Agent v1.1.0 or later, and the API can still change while it is in beta.
- This page is condensed from a generated reference: it keeps the declaration signatures (classes and members) and the first sentence of each description. Read the source page for full descriptions.
- Source: https://hermesagent.com/docs/developer-guide/plugins/sdk/provider-profile (pinned to v1.1.1, retrieved 2026-12-26)

## Related

- [Write a Python plugin](./python-sdk-guide.md)
