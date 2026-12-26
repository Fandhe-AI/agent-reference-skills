# Python plugin SDK: Provider interfaces

## Signature / Usage

Use `Plugin.provider(instance)` for provider instances and `Plugin.memory(factory)` for memory. See `ProviderProfile` for model providers.

### ContextEngine

`from hermes_sdk.context import ContextEngine` or `from hermes_sdk.providers import ContextEngine`

```python
class ContextEngine(ABC):
    last_prompt_tokens: int = 0
    last_completion_tokens: int = 0
    last_total_tokens: int = 0
    threshold_tokens: int = 0
    context_length: int = 0
    compression_count: int = 0
    threshold_percent: float = 0.75
    protect_first_n: int = 3
    protect_last_n: int = 6
    emit_automatic_compaction_status: bool = True
```

### MemoryProvider

`from hermes_sdk.memory import MemoryProvider` or `from hermes_sdk.providers import MemoryProvider`

```python
class MemoryProvider(ABC):
    pre_compress_checkpoint_api_version = 1
```

### ModelProvider

`from hermes_sdk.models import ModelProvider` or `from hermes_sdk.providers import ModelProvider`

```python
ModelProvider(
    name: str,
    transport: ApiEndpoint | ExternalProcess,
    aliases: tuple[str, ...] = (),
    display_name: str = '',
    models: tuple[str, ...] = (),
    supports_streaming: bool | None = None,
    usage_cost: Callable[[str, CallUsage], UsageCost | None] | None = None,
    account_usage: Callable[[ClientOptions], AccountUsage | None] | None = None,
    request_options: Callable[[RequestContext], Mapping[str, object]] | None = None,
    request_timeout_seconds: float | None = None,
    stale_timeout_seconds: float | None = None,
)
```

### DEFAULT_ASPECT_RATIO

`from hermes_sdk.providers import DEFAULT_ASPECT_RATIO`

```python
DEFAULT_ASPECT_RATIO = 'landscape'
```

### ActionResult

`from hermes_sdk.providers import ActionResult`

```python
ActionResult(
    ok: bool,
    action: str,
    message: str = '',
    capture: Optional[CaptureResult] = None,
    meta: dict[str, Any] = dict(),
    verified: Optional[bool] = None,
    effect: Optional[str] = None,
    escalation: Optional[dict[str, Any]] = None,
    path: Optional[str] = None,
    degraded: Optional[bool] = None,
    delivery_mode: Optional[str] = None,
    code: Optional[str] = None,
)
```

### BrowserBackend

`from hermes_sdk.providers import BrowserBackend`

```python
class BrowserBackend(Protocol): ...
```

### BrowserPageBackend

`from hermes_sdk.providers import BrowserPageBackend`

```python
class BrowserPageBackend(ProviderBase): ...
```

### BrowserProvider

`from hermes_sdk.providers import BrowserProvider`

```python
class BrowserProvider(ProviderBase): ...
```

### CaptureResult

`from hermes_sdk.providers import CaptureResult`

```python
CaptureResult(
    mode: str,
    width: int,
    height: int,
    png_b64: Optional[str] = None,
    elements: list[UIElement] = list(),
    app: str = '',
    window_title: str = '',
    png_bytes_len: int = 0,
    image_mime_type: Optional[str] = None,
    note: str = '',
    ax_max_elements: int = 0,
)
```

### ComputerUseBackend

`from hermes_sdk.providers import ComputerUseBackend`

```python
class ComputerUseBackend(ABC):
    input_fence: Optional[Callable[[], None]] = None
```

### ComputerUseProvider

`from hermes_sdk.providers import ComputerUseProvider`

```python
class ComputerUseProvider(ProviderBase): ...
```

### ContextCompletionItem

`from hermes_sdk.providers import ContextCompletionItem`

```python
ContextCompletionItem(text: str, display: str = '', meta: str = '')
```

### ContextReferenceProvider

`from hermes_sdk.providers import ContextReferenceProvider`

```python
class ContextReferenceProvider(ABC):
    prefix: str = ''
    description: str = ''
```

### DelegationProvider

`from hermes_sdk.providers import DelegationProvider`

```python
class DelegationProvider(ProviderBase): ...
```

### DelegationRouteError

`from hermes_sdk.providers import DelegationRouteError`

```python
class DelegationRouteError(ValueError): ...
```

### ErrorKind

`from hermes_sdk.providers import ErrorKind`

```python
class ErrorKind(str, Enum):
    NOT_CONFIGURED = 'not_configured'
    BINARY_MISSING = 'binary_missing'
    AUTH_FAILED = 'auth_failed'
    AUTH_EXPIRED = 'auth_expired'
    REF_INVALID = 'ref_invalid'
    NETWORK = 'network'
    EMPTY_VALUE = 'empty_value'
    TIMEOUT = 'timeout'
    RATE_LIMITED = 'rate_limited'
    INTERNAL = 'internal'
```

### FetchResult

`from hermes_sdk.providers import FetchResult`

```python
FetchResult(
    secrets: dict[str, str] = dict(),
    applied: list[str] = list(),
    skipped: list[str] = list(),
    warnings: list[str] = list(),
    error: Optional[str] = None,
    error_kind: Optional[ErrorKind] = None,
    binary_path: Optional[Path] = None,
)
```

### ImageGenProvider

`from hermes_sdk.providers import ImageGenProvider`

```python
class ImageGenProvider(CatalogProviderBase): ...
```

### InputTarget

`from hermes_sdk.providers import InputTarget`

```python
class InputTarget(TypedDict):
    app: str | None
    pid: int | None
    window_id: int | None
```

### PageValue

`from hermes_sdk.providers import PageValue`

```python
PageValue: TypeAlias = None | bool | int | float | str | list['PageValue'] | dict[str, 'PageValue']
```

### RouteContext

`from hermes_sdk.providers import RouteContext`

```python
RouteContext(source: str, owner_chat: Optional[bool] = None, cron: bool = False)
```

### SecretSource

`from hermes_sdk.providers import SecretSource`

```python
class SecretSource(ABC):
    api_version: int = SECRET_SOURCE_API_VERSION
    name: str = ''
    label: str = ''
    shape: str = 'mapped'
    scheme: Optional[str] = None
    token_env_key: Optional[str] = None
    default_token_env: str = ''
    override_existing_default: bool = False
    remediation_hints: dict[ErrorKind, str] = {}
```

### TTSProvider

`from hermes_sdk.providers import TTSProvider`

```python
class TTSProvider(CatalogProviderBase):
    streams_pcm: bool = False
    stream_sample_rate: Optional[int] = None
```

### TranscriptionProvider

`from hermes_sdk.providers import TranscriptionProvider`

```python
class TranscriptionProvider(CatalogProviderBase): ...
```

### TranscriptionStreamSession

`from hermes_sdk.providers import TranscriptionStreamSession`

```python
class TranscriptionStreamSession(abc.ABC): ...
```

### UIElement

`from hermes_sdk.providers import UIElement`

```python
UIElement(
    index: int,
    role: str,
    label: str = '',
    bounds: tuple[int, int, int, int] = (0, 0, 0, 0),
    app: str = '',
    pid: int = 0,
    window_id: int = 0,
    attributes: dict[str, Any] = dict(),
    element_token: Optional[str] = None,
)
```

### VideoGenProvider

`from hermes_sdk.providers import VideoGenProvider`

```python
class VideoGenProvider(CatalogProviderBase): ...
```

### WebSearchProvider

`from hermes_sdk.providers import WebSearchProvider`

```python
class WebSearchProvider(ProviderBase): ...
```

### error_response

`from hermes_sdk.providers import error_response`

```python
error_response(*, error: str, error_type: str = 'provider_error', provider: str = '', model: str = '', prompt: str = '', aspect_ratio: str = DEFAULT_ASPECT_RATIO) -> dict[str, Any]
```

### image_result

`from hermes_sdk.providers import image_result`

```python
image_result(*, image: str, model: str, prompt: str, aspect_ratio: str, provider: str, modality: str = 'text', extra: Optional[dict[str, Any]] = None) -> dict[str, Any]
```

### interrupted

`from hermes_sdk.providers import interrupted`

```python
interrupted() -> bool
```

### is_page_value

`from hermes_sdk.providers import is_page_value`

```python
is_page_value(value: object) -> TypeGuard[PageValue]
```

### normalize_reference_images

`from hermes_sdk.providers import normalize_reference_images`

```python
normalize_reference_images(value: Any) -> Optional[list[str]]
```

### resolve_aspect_ratio

`from hermes_sdk.providers import resolve_aspect_ratio`

```python
resolve_aspect_ratio(value: Optional[str]) -> str
```

### resolve_output_format

`from hermes_sdk.providers import resolve_output_format`

```python
resolve_output_format(value: Optional[str]) -> str
```

### save_b64_image

`from hermes_sdk.providers import save_b64_image`

```python
save_b64_image(b64_data: str, *, prefix: str = 'image', extension: str = 'png') -> Path
```

### save_url_image

`from hermes_sdk.providers import save_url_image`

```python
save_url_image(url: str, *, prefix: str = 'image', timeout: float = 60.0, max_bytes: int = 25 * 1024 * 1024) -> Path
```

### save_url_video

`from hermes_sdk.providers import save_url_video`

```python
save_url_video(url: str, *, prefix: str = 'video', timeout: float = 180.0, max_bytes: int = 200 * 1024 * 1024, headers: Optional[dict[str, str]] = None, require_video_content_type: bool = False, trusted_origin: bool = False) -> Path
```

### video_error

`from hermes_sdk.providers import video_error`

```python
video_error(*, error: str, error_type: str = 'provider_error', provider: str = '', model: str = '', prompt: str = '', aspect_ratio: str = '') -> dict[str, Any]
```

### video_result

`from hermes_sdk.providers import video_result`

```python
video_result(*, video: str, model: str, prompt: str, modality: str = 'text', aspect_ratio: str = '', duration: int = 0, provider: str, extra: Optional[dict[str, Any]] = None) -> dict[str, Any]
```

## Options / Props

| Name | Members | Description |
| --- | --- | --- |
| `ContextEngine` | `name`, `update_from_response`, `should_compress`, `should_compress_info`, `compress`, `prune_tool_results_only`, `select_context`, `on_turn_complete`, `should_compress_preflight`, `should_defer_preflight_to_real_usage`, `get_automatic_compaction_status_message`, `has_content_to_compress`, `bind_host`, `on_turn_snapshot`, `on_compaction_started`, `on_compaction_ended`, `on_session_start`, `on_session_end`, `on_session_reset`, `get_tool_schemas`, `handle_tool_call`, `get_status`, `clone_for_agent`, `update_model` | Base class all context engines must implement. |
| `MemoryProvider` | `name`, `is_available`, `initialize`, `bind_store`, `unavailable_reason`, `system_prompt_block`, `prefetch`, `queue_prefetch`, `recall_status`, `sync_turn`, `get_tool_schemas`, `handle_tool_call`, `shutdown`, `on_turn_start`, `identity_signature`, `on_session_end`, `on_session_switch`, `on_pre_compress`, `on_delegation`, `get_config_schema`, `save_config`, `on_memory_write`, `backup_paths`, `on_profile_created`, `on_profile_renamed`, `read_config_fields`, `write_config_fields` | Abstract base class for memory providers. |
| `ModelProvider` | `register`, `profile`, `logins` | A model provider. |
| `DEFAULT_ASPECT_RATIO` | — | The aspect ratio used when a request names none or an unknown one. |
| `ActionResult` | — | Result of any action (click / type / scroll / drag / key / wait). |
| `BrowserBackend` | `name`, `has_page`, `evaluate` | A live page transport. |
| `BrowserPageBackend` | `name`, `display_name`, `get_setup_schema`, `has_page`, `evaluate` | A plugin browser whose live page `browser_vault` can evaluate JavaScript on. |
| `BrowserProvider` | `name`, `display_name`, `get_setup_schema`, `is_available`, `create_session`, `close_session`, `emergency_cleanup` | Abstract base class for a cloud browser backend. |
| `CaptureResult` | — | Result of a screen capture call. mode="vision" → png_b64 only; mode="ax" → elements only; mode="som" (default) → both: the PNG already carries numbered overlays drawn by the backend and `elements` holds the matching index → element mapping. |
| `ComputerUseBackend` | `input_target`, `start`, `stop`, `is_available`, `capture`, `click`, `drag`, `scroll`, `type_text`, `key`, `list_apps`, `list_windows`, `focus_app`, `set_value`, `wait` | Lifecycle: `start()` before first use, `stop()` at shutdown. |
| `ComputerUseProvider` | `name`, `display_name`, `get_setup_schema`, `create_backend`, `is_available`, `doctor` | Factory for one computer_use driver, registered via `ctx.register_computer_use_provider` from a provider plugin whose directory name is the `computer_use.backend` value (built-in: `plugins/computer_use/cua`). |
| `ContextCompletionItem` | — | A single autocomplete result from a context reference provider (a dataclass, so it crosses the plugin-host wire as data). |
| `ContextReferenceProvider` | `autocomplete`, `expand` | Base class for plugin @-prefix providers, registered via `PluginContext.register_context_reference()`. |
| `DelegationProvider` | `name`, `display_name`, `get_setup_schema`, `settings`, `summary`, `route_keys`, `is_available`, `task_parameters`, `description`, `route_task` | Abstract base class for a pluggable delegation strategy. |
| `DelegationRouteError` | — | Raised by `DelegationProvider.route_task` to refuse a task; the message becomes the `delegate_task` tool error the model reads, so phrase it as an instruction. |
| `ErrorKind` | — | Failure taxonomy for `FetchResult.error`; lets the orchestrator apply kind-dependent policy once (stale-cache fallback on NETWORK/TIMEOUT/RATE_LIMITED, never AUTH_FAILED). |
| `FetchResult` | `ok`, `fail` | Outcome of one source's fetch. |
| `ImageGenProvider` | `name`, `display_name`, `get_setup_schema`, `is_available`, `list_models`, `default_model`, `capabilities`, `generate` | Abstract base class for an image generation backend. |
| `InputTarget` | — | The application and window that receive input. |
| `PageValue` | — | A plain JSON value returned from page JavaScript. |
| `RouteContext` | — | The delegating turn as Hermes sees it where the turn runs, also for a provider in the plugin host. |
| `SecretSource` | `fetch`, `is_enabled`, `override_existing`, `token_env`, `protected_env_vars`, `fetch_timeout_seconds`, `config_schema`, `remediation` | One external secret backend. |
| `TTSProvider` | `name`, `display_name`, `get_setup_schema`, `is_available`, `list_models`, `default_model`, `list_voices`, `default_voice`, `synthesize`, `stream`, `warm`, `release`, `voice_compatible` | Abstract base class for a text-to-speech backend. |
| `TranscriptionProvider` | `name`, `display_name`, `get_setup_schema`, `is_available`, `list_models`, `default_model`, `transcribe`, `streaming_capable`, `open_stream_session` | Abstract base class for a speech-to-text backend. |
| `TranscriptionStreamSession` | `push_audio`, `finalize`, `partial_transcript` | Live audio -> transcript for one utterance. |
| `UIElement` | — | One interactable element on the current screen. |
| `VideoGenProvider` | `name`, `display_name`, `get_setup_schema`, `is_available`, `list_models`, `default_model`, `capabilities`, `generate` | Abstract base class for a video generation backend: implement `name` and `generate`. |
| `WebSearchProvider` | `name`, `display_name`, `get_setup_schema`, `is_available`, `supports_search`, `is_keyless_available`, `supports_extract`, `search`, `extract` | Abstract base class for a web search/extract backend: implement `is_available` and at least one of `search` / `extract`; the `supports_*` flags route each capability. |
| `error_response` | — | Build a uniform error response dict. |
| `image_result` | — | Uniform success dict; `extra` keys are added without overriding standard ones. |
| `interrupted` | — | Whether the user asked the call running on this thread to stop. |
| `is_page_value` | — | True when `value` is plain JSON data: built-in scalars, lists, and dicts keyed by strings. |
| `normalize_reference_images` | — | Coerce a str or list into a clean list of non-blank strings; `None` when nothing usable remains so providers treat "no refs" as one sentinel. |
| `resolve_aspect_ratio` | — | Clamp to `VALID_ASPECT_RATIOS`; invalid values coerce to landscape so the tool surface forgives agent mistakes instead of rejecting them. |
| `resolve_output_format` | — | Clamp an output_format to `VALID_OUTPUT_FORMATS`; invalid values coerce to `DEFAULT_OUTPUT_FORMAT` so the tool surface forgives agent mistakes instead of rejecting them. |
| `save_b64_image` | — | Decode base64 image data into `$HERMES_HOME/cache/generated/images/`; return the path. |
| `save_url_image` | — | Download an (often ephemeral) image URL into `$HERMES_HOME/cache/generated/images/`. |
| `save_url_video` | — | Download an (often ephemeral) video URL into `$HERMES_HOME/cache/generated/videos/`; raises on network / HTTP / oversize / empty errors so callers can fall back to the URL. |
| `video_error` | — | Build a uniform error response dict. |
| `video_result` | — | Uniform success dict; `extra` keys are added without overriding standard ones. |

## Notes

- This page lists the provider base classes and helpers (`hermes_sdk.providers`). For one domain's declarations see the context engine, memory, model, model provider profile and terminal pages under Related.
- Beta: requires Hermes Agent v1.1.0 or later, and the API can still change while it is in beta.
- This page is condensed from a generated reference: it keeps the declaration signatures of the top-level declarations (member signatures are omitted) and the first sentence of each description (a few rows keep more). Read the source page for full descriptions.
- Source: https://hermesagent.com/docs/developer-guide/plugins/sdk/providers (pinned to v1.1.1, retrieved 2026-12-26)

## Related

- [Write a Python plugin](./python-sdk-guide.md)
- [Python plugin SDK: Context engines](./python-sdk-context.md)
- [Python plugin SDK: Memory providers](./python-sdk-memory.md)
- [Python plugin SDK: Model providers and CLI logins](./python-sdk-models.md)
- [Python plugin SDK: Model provider profile](./python-sdk-provider-profile.md)
- [Python plugin SDK: Terminal environments](./python-sdk-terminal.md)
