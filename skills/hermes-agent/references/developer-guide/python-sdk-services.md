# Python plugin SDK: Profile services and media

## Signature / Usage

### BackendInfo

`from hermes_sdk import BackendInfo` or `from hermes_sdk.services import BackendInfo`

```python
BackendInfo(
    name: str,
    label: str,
    summary: str = '',
    available: bool = True,
    reason: str = '',
    route_keys: tuple[str, ...] = (),
)
```

### Backends

`from hermes_sdk import Backends` or `from hermes_sdk.services import Backends`

```python
class Backends(Protocol): ...
```

### Choice

`from hermes_sdk import Choice` or `from hermes_sdk.services import Choice`

```python
Choice(value: str, label: str, description: str = '')
```

### Completion

`from hermes_sdk import Completion` or `from hermes_sdk.services import Completion`

```python
Completion(
    text: str,
    model: str,
    data: Json = None,
    provider: str = '',
    input_tokens: int = 0,
    output_tokens: int = 0,
    cost: UsageCost | None = None,
)
```

### CronJob

`from hermes_sdk import CronJob` or `from hermes_sdk.services import CronJob`

```python
CronJob(
    id: str,
    name: str,
    prompt: str,
    schedule: str,
    skills: tuple[str, ...],
    deliver: str,
    state: str,
    next_run_at: str | None,
    last_run_at: str | None,
    last_status: str | None,
    timezone: str | None = None,
    output_dir: str = '',
    paused_reason: str | None = None,
)
```

### CronService

`from hermes_sdk import CronService` or `from hermes_sdk.services import CronService`

```python
class CronService(Protocol): ...
```

### HostSetting

`from hermes_sdk import HostSetting` or `from hermes_sdk.services import HostSetting`

```python
HostSetting = str | int | float | bool | None
```

### HostSettings

`from hermes_sdk import HostSettings` or `from hermes_sdk.services import HostSettings`

```python
class HostSettings(Protocol): ...
```

### HttpError

`from hermes_sdk import HttpError` or `from hermes_sdk.services import HttpError`

```python
HttpError(message: str, reason: HttpFailure = 'failed')
```

### HttpFailure

`from hermes_sdk import HttpFailure` or `from hermes_sdk.services import HttpFailure`

```python
HttpFailure = Literal['sign_in_required', 'refused', 'failed']
```

### HttpResponse

`from hermes_sdk import HttpResponse` or `from hermes_sdk.services import HttpResponse`

```python
HttpResponse(status: int, headers: Mapping[str, str], body: bytes)
```

### HttpService

`from hermes_sdk import HttpService` or `from hermes_sdk.services import HttpService`

```python
class HttpService(Protocol): ...
```

### Image

`from hermes_sdk import Image` or `from hermes_sdk.services import Image`

```python
Image = tuple[str, bytes]
```

### LlmService

`from hermes_sdk import LlmService` or `from hermes_sdk.services import LlmService`

```python
class LlmService(Protocol): ...
```

### McpResult

`from hermes_sdk import McpResult` or `from hermes_sdk.services import McpResult`

```python
McpResult(
    ok: bool,
    result: Json = None,
    error: str | None = None,
    structured: Json = None,
    truncated: bool = False,
)
```

### McpService

`from hermes_sdk import McpService` or `from hermes_sdk.services import McpService`

```python
class McpService(Protocol): ...
```

### MediaService

`from hermes_sdk import MediaService` or `from hermes_sdk.services import MediaService`

```python
class MediaService(Protocol): ...
```

### ModelServices

`from hermes_sdk import ModelServices` or `from hermes_sdk.services import ModelServices`

```python
@dataclass(frozen=True, slots=True)
class ModelServices:
    secrets: SecretsReader = field(repr=False)
    version: str
```

### NavigationDecision

`from hermes_sdk import NavigationDecision` or `from hermes_sdk.services import NavigationDecision`

```python
class NavigationDecision(TypedDict):
    url: str | None
    error: str | None
    host: str | None
    rule: str | None
    source: str | None
```

### OAuthError

`from hermes_sdk import OAuthError` or `from hermes_sdk.services import OAuthError`

```python
class OAuthError(HttpError):
    reason: HttpFailure = reason
```

### OAuthResponse

`from hermes_sdk import OAuthResponse` or `from hermes_sdk.services import OAuthResponse`

```python
OAuthResponse = HttpResponse
```

### OAuthService

`from hermes_sdk import OAuthService` or `from hermes_sdk.services import OAuthService`

```python
class OAuthService(Protocol): ...
```

### OAuthStatus

`from hermes_sdk import OAuthStatus` or `from hermes_sdk.services import OAuthStatus`

```python
OAuthStatus(
    client: str,
    state: OAuthState,
    expires_at: float | None = None,
    scopes: tuple[str, ...] = (),
    refreshable: bool = False,
    revoked_reason: str | None = None,
)
```

### PolicyService

`from hermes_sdk import PolicyService` or `from hermes_sdk.services import PolicyService`

```python
class PolicyService(Protocol): ...
```

### PostedMessage

`from hermes_sdk import PostedMessage` or `from hermes_sdk.services import PostedMessage`

```python
@dataclass(frozen=True, slots=True)
class PostedMessage:
    ok: bool
    message_id: str | None
    error: str | None
```

### ProcessRole

`from hermes_sdk import ProcessRole` or `from hermes_sdk.services import ProcessRole`

```python
ProcessRole = Literal['gateway', 'tui', 'cli', 'worker', 'serve']
```

### Profiles

`from hermes_sdk import Profiles` or `from hermes_sdk.services import Profiles`

```python
Profiles(names: tuple[str, ...], active: str)
```

### RedactionService

`from hermes_sdk import RedactionService` or `from hermes_sdk.services import RedactionService`

```python
class RedactionService(Protocol): ...
```

### SecretsReader

`from hermes_sdk import SecretsReader` or `from hermes_sdk.services import SecretsReader`

```python
class SecretsReader(Protocol): ...
```

### SecretsService

`from hermes_sdk import SecretsService` or `from hermes_sdk.services import SecretsService`

```python
class SecretsService(SecretsReader, Protocol): ...
```

### Services

`from hermes_sdk import Services` or `from hermes_sdk.services import Services`

```python
@dataclass(frozen=True, slots=True)
class Services:
    settings: SettingsService
    secrets: SecretsService
    llm: LlmService
    redaction: RedactionService
    policy: PolicyService
    oauth: OAuthService
    sessions: SessionReader
    backends: Backends
    http: HttpService
    models: ModelFacts
    tools: ToolsService
    cron: CronService
    mcp: McpService
    host_settings: HostSettings
    events: EventService = field(default_factory=_unavailable_events)
    state: StateService = field(default_factory=_unavailable_state, kw_only=True)
```

### SessionHit

`from hermes_sdk import SessionHit` or `from hermes_sdk.services import SessionHit`

```python
SessionHit(
    session_id: str,
    role: str,
    snippet: str,
    timestamp: float | None,
)
```

### SessionInfo

`from hermes_sdk import SessionInfo` or `from hermes_sdk.services import SessionInfo`

```python
SessionInfo(
    session_id: str,
    source: str,
    title: str | None,
    model: str | None,
    started_at: float,
    last_active: float | None,
    message_count: int,
    tool_call_count: int = 0,
    transcript_revision: int = 0,
    parent_session_id: str | None = None,
    ended_at: float | None = None,
    preview: str | None = None,
)
```

### SessionMessage

`from hermes_sdk import SessionMessage` or `from hermes_sdk.services import SessionMessage`

```python
SessionMessage(
    role: str,
    text: str,
    timestamp: float,
    tool_name: str | None = None,
    message_id: str | None = None,
)
```

### SessionOrigin

`from hermes_sdk import SessionOrigin` or `from hermes_sdk.services import SessionOrigin`

```python
SessionOrigin(
    platform: str,
    chat_id: str,
    chat_type: str = '',
    thread_id: str = '',
    user_id: str = '',
    user_name: str = '',
)
```

### SessionReader

`from hermes_sdk import SessionReader` or `from hermes_sdk.services import SessionReader`

```python
class SessionReader(Protocol): ...
```

### SessionService

`from hermes_sdk import SessionService` or `from hermes_sdk.services import SessionService`

```python
@dataclass(frozen=True, slots=True)
class SessionService:
    session_id: str
```

### SessionUsage

`from hermes_sdk import SessionUsage` or `from hermes_sdk.services import SessionUsage`

```python
SessionUsage(
    session_id: str,
    model: str | None,
    api_calls: int,
    input_tokens: int,
    output_tokens: int,
    cache_read_tokens: int,
    cache_write_tokens: int,
    reasoning_tokens: int,
    cost_usd: float | None,
)
```

### SettingsService

`from hermes_sdk import SettingsService` or `from hermes_sdk.services import SettingsService`

```python
class SettingsService(Protocol): ...
```

### SetupContext

`from hermes_sdk import SetupContext` or `from hermes_sdk.services import SetupContext`

```python
@dataclass(frozen=True, slots=True)
class SetupContext:
    plugin_id: str
    services: Services
```

### SkillInfo

`from hermes_sdk import SkillInfo` or `from hermes_sdk.services import SkillInfo`

```python
SkillInfo(
    name: str,
    description: str,
    category: str | None,
    enabled: bool,
    path: Path,
)
```

### StateService

`from hermes_sdk import StateService` or `from hermes_sdk.services import StateService`

```python
class StateService(Protocol): ...
```

### ToolsService

`from hermes_sdk import ToolsService` or `from hermes_sdk.services import ToolsService`

```python
class ToolsService(Protocol): ...
```

### CURATED_MEMORY_DELIMITER

`from hermes_sdk.services import CURATED_MEMORY_DELIMITER`

```python
CURATED_MEMORY_DELIMITER = '\n§\n'
```

### BlueprintSlot

`from hermes_sdk.services import BlueprintSlot`

```python
BlueprintSlot(
    name: str,
    type: str,
    label: str,
    default: Any = None,
    options: tuple = (),
    optional: bool = False,
    help: str = '',
    strict: bool = True,
)
```

### ClientInfo

`from hermes_sdk.services import ClientInfo`

```python
ClientInfo(name: str | None = None, version: str | None = None, kind: str | None = None)
```

### ClientPresence

`from hermes_sdk.services import ClientPresence`

```python
ClientPresence(
    name: str | None = None,
    kind: str | None = None,
    idle_seconds: float | None = None,
    basis: str | None = None,
    can_alert: bool | None = None,
    connection_id: str = '',
)
```

### CronAmbiguousError

`from hermes_sdk.services import CronAmbiguousError`

```python
class CronAmbiguousError(RuntimeError): ...
```

### CronExecution

`from hermes_sdk.services import CronExecution`

```python
CronExecution(
    job_id: str,
    job_name: str,
    execution_id: str,
    source: str,
    scheduled_instant: Optional[str],
    started_at: Optional[str],
    profile: str,
)
```

### CuratedMemory

`from hermes_sdk.services import CuratedMemory`

```python
CuratedMemory = Literal['user', 'memory']
```

### DashboardBackend

`from hermes_sdk.services import DashboardBackend`

```python
class DashboardBackend(Protocol): ...
```

### DashboardServices

`from hermes_sdk.services import DashboardServices`

```python
@dataclass(frozen=True, slots=True)
class DashboardServices:
    plugin_id: str
```

### EventService

`from hermes_sdk.services import EventService`

```python
class EventService(Protocol): ...
```

### IdleTaskRun

`from hermes_sdk.services import IdleTaskRun`

```python
IdleTaskRun(
    name: str,
    idle_for_seconds: float,
    last_run_at: Optional[str],
    run_count: int,
)
```

### MediaKind

`from hermes_sdk.services import MediaKind`

```python
MediaKind = Literal['audio', 'images', 'videos']
```

### NativeImage

`from hermes_sdk.services import NativeImage`

```python
NativeImage(text: str, data_url: str, summary: str)
```

### OAuthFailure

`from hermes_sdk.services import OAuthFailure`

```python
OAuthFailure = HttpFailure
```

### OAuthState

`from hermes_sdk.services import OAuthState`

```python
OAuthState = Literal['signed_in', 'signed_out', 'sign_in_needed', 'revoked']
```

### PluginInventory

`from hermes_sdk.services import PluginInventory`

```python
PluginInventory(plugins: tuple[RegisteredPlugin, ...], tools: tuple[RegisteredTool, ...], platforms: tuple[RegisteredPlatform, ...] = ())
```

### RegisteredPlatform

`from hermes_sdk.services import RegisteredPlatform`

```python
RegisteredPlatform(name: str, plugin_name: str = '')
```

### RegisteredPlugin

`from hermes_sdk.services import RegisteredPlugin`

```python
RegisteredPlugin(
    key: str,
    name: str,
    version: str,
    kind: str,
    enabled: bool,
)
```

### RegisteredTool

`from hermes_sdk.services import RegisteredTool`

```python
RegisteredTool(name: str, toolset: str, description: str)
```

### SessionStoreError

`from hermes_sdk.services import SessionStoreError`

```python
class SessionStoreError(RuntimeError): ...
```

### SpeechAudio

`from hermes_sdk.services import SpeechAudio`

```python
SpeechAudio(paths: tuple[str, ...], provider: str, voice_compatible: bool)
```

### SpeechSettings

`from hermes_sdk.services import SpeechSettings`

```python
SpeechSettings(
    transcription_enabled: bool,
    transcription_provider: str,
    language: str | None,
    synthesis_provider: str,
    voice: str | None,
    wake_phrase: str,
    wake_surfaces: tuple[str, ...],
)
```

### Transcript

`from hermes_sdk.services import Transcript`

```python
Transcript(text: str, provider: str)
```

### TranscriptView

`from hermes_sdk.services import TranscriptView`

```python
TranscriptView = Literal['display', 'active']
```

### configure_sqlite

`from hermes_sdk.services import configure_sqlite`

```python
configure_sqlite(conn: sqlite3.Connection, *, label: str = 'plugin.db') -> str
```

### is_default_soul

`from hermes_sdk.services import is_default_soul`

```python
is_default_soul(text: str) -> bool
```

## Options / Props

| Name | Members | Description |
| --- | --- | --- |
| `BackendInfo` | — | One selectable backend of a family: Hermes' own or an enabled plugin's. |
| `Backends` | `list`, `selected`, `select`, `section`, `config`, `update_config` | The backend families' selection, and the settings of the plugin's own backends. |
| `Choice` | — | One answer a picker offers: `value` is what the call returns. |
| `Completion` | — | One structured answer. |
| `CronJob` | — | A scheduled job this plugin created, as the serving profile stores it now. |
| `CronService` | `list`, `get`, `create`, `ensure_named`, `preview_next_run`, `delivery_platforms`, `agent_scheduling_allowed`, `update`, `pause`, `resume`, `remove` | Scheduled jobs of the serving profile that this plugin created. |
| `HostSetting` | — | A value read from `HostSettings`. |
| `HostSettings` | `get` | Hermes' own choices in the serving profile, read-only, from a list Hermes keeps. |
| `HttpError` | — | A request Hermes did not send or could not complete. |
| `HttpFailure` | — | `refused`: Hermes policy forbids the URL, host or credential. |
| `HttpResponse` | `text`, `json` | The server's answer. |
| `HttpService` | `request` | Requests Hermes sends for this plugin under the active profile's network policy. |
| `Image` | — | A picture for the model: `(mime type, bytes)`, such as `("image/png", data)`. |
| `LlmService` | `complete`, `acomplete`, `structured`, `astructured` | Complete a chat with the active profile's host-managed model. |
| `McpResult` | — | One MCP tool answer. |
| `McpService` | `call` | Tools of the MCP servers the user granted this plugin in its `mcp_allowlist` setting. |
| `MediaService` | `settings`, `transcribe`, `transcribe_local`, `synthesize`, `stream_pcm`, `cache`, `save_inbound`, `max_inbound_bytes`, `accepts_images`, `native_image` | Speech and generated media through the profile's selected routes and native policy. |
| `ModelServices` | `data_dir`, `login_dir`, `cli_prefix`, `owner_setting`, `process_env` | Read storage, declared secrets and host facts inside provider methods, not discovery. |
| `NavigationDecision` | — | A normalized navigation target or a refusal. |
| `OAuthError` | — | A sign-in operation Hermes could not complete. |
| `OAuthResponse` | — | The answer to an `OAuthService.request` call. |
| `OAuthService` | `status`, `request`, `sign_in`, `sign_out` | Sign-ins for the OAuth clients this plugin declares under `oauth:` in `plugin.yaml`. |
| `OAuthStatus` | `signed_in` | The stored sign-in for one declared client, without any token. |
| `PolicyService` | `version`, `is_managed`, `check_read`, `check_write`, `check_fetch`, `check_navigation`, `cache_path`, `protected_paths`, `connected_platforms` | Ask the owning host about policy without reading its configuration. |
| `PostedMessage` | `edit` | A message this plugin posted in the session's chat. |
| `ProcessRole` | — | What the Hermes parent process is running as. |
| `Profiles` | — | Profile names on this machine and the profile serving this activation. |
| `RedactionService` | `redact`, `redact_registered`, `redact_value`, `proxy_error` | Mask sensitive values before displaying or exporting text. |
| `SecretsReader` | `get`, `location` | Only names in requires_env or optional_env are available. |
| `SecretsService` | `get`, `location`, `set`, `delete` | Declared secrets of the active profile, readable and writable. |
| `Services` | `media`, `profile`, `profiles`, `process_role`, `cli_prefix`, `skills`, `inventory`, `has_provider`, `data_dir`, `legacy_data_dir`, `curated_memory`, `profile_home`, `media_dir` | Plugin-owned storage and host operations, independent of any one conversation. |
| `SessionHit` | — | One message matching a search, with a short excerpt around the match. |
| `SessionInfo` | — | One stored conversation as a listing shows it. |
| `SessionMessage` | — | One transcript row: its role and text, with the tool that produced a tool row. |
| `SessionOrigin` | — | The messaging chat a session runs in, with the platform's own IDs. |
| `SessionReader` | `get`, `lineage`, `list`, `transcript`, `last_messages`, `usage`, `search`, `delete` | The serving profile's stored conversations. |
| `SessionService` | `key`, `origin`, `chat_type`, `post`, `ask`, `inject`, `cwd`, `surface`, `cron`, `source`, `platform`, `fork_origin`, `turn_origin`, `turn_client`, `viewers`, `webhook_delivery_platforms`, `in_delegated_child`, `kanban_task_id` | The session a call serves: its identity, workspace and chat. |
| `SessionUsage` | — | Token counts and spend recorded for one session. |
| `SettingsService` | `get`, `set`, `provider`, `platform` | Read and write keys relative to this plugin's settings. |
| `SetupContext` | `spawn`, `on_cleanup` | Profile services available before this plugin receives calls. |
| `SkillInfo` | — | One skill in the serving profile's skill folders. |
| `StateService` | `get`, `set`, `delete` | Read, write and delete durable JSON key/value state owned by this plugin. |
| `ToolsService` | `call` | Call another tool with the current invocation's grants and approvals. |
| `CURATED_MEMORY_DELIMITER` | — | What separates the entries in the text `Services.curated_memory` returns. |
| `BlueprintSlot` | — | A single fillable field on a blueprint. |
| `ClientInfo` | — | A Hermes client as it announced itself. |
| `ClientPresence` | — | One client connection showing the calling session. |
| `CronAmbiguousError` | — | This plugin has more than one job with the requested name. |
| `CronExecution` | — | One run of a cron job. |
| `CuratedMemory` | — | `user`: the profile's `USER.md`. |
| `DashboardBackend` | `build_router` | — |
| `DashboardServices` | `services`, `reconcile_platforms`, `recent_sessions` | — |
| `EventService` | `emit` | Send this plugin's own events to connected Hermes clients. |
| `IdleTaskRun` | — | What the task function receives: plain data, so it crosses the isolated plugin host too (the plugin reaches its own `ctx` through the closure that registered the task). |
| `MediaKind` | — | Kinds of generated media with a profile directory. |
| `NativeImage` | — | An inline image for the model, with a text summary as fallback. |
| `OAuthFailure` | — | `refused`: an undeclared client or host, or a sign-in nobody can answer. |
| `OAuthState` | — | `sign_in_needed`: the plugin changed its `oauth:` entry since the user signed in. |
| `PluginInventory` | — | A point-in-time listing, not permission to invoke a tool. |
| `RegisteredPlatform` | — | One gateway platform and the plugin that registered it, empty for Hermes' own. |
| `RegisteredPlugin` | — | One discovered plugin and whether it is enabled. |
| `RegisteredTool` | — | One registered tool and its toolset. |
| `SessionStoreError` | — | The profile's session store could not be read or updated. |
| `SpeechAudio` | — | Synthesized audio files. |
| `SpeechSettings` | — | The profile's effective speech choices, without credentials. |
| `Transcript` | — | Transcribed text and the provider that produced it. |
| `TranscriptView` | — | `display`: the conversation's stored rows, those a compaction archived included. |
| `configure_sqlite` | — | Put a plugin's own database in the journal mode Hermes uses, and return that mode. |
| `is_default_soul` | — | Whether *text* is a `SOUL.md` Hermes wrote itself, current or older, that nobody edited. |

## Notes

- A `—` in the Description column means the source page gives no description for that declaration.
- Beta: requires Hermes Agent v1.1.0 or later, and the API can still change while it is in beta.
- This page is condensed from a generated reference: it keeps the declaration signatures of the top-level declarations (member signatures are omitted) and the first sentence of each description. Read the source page for full descriptions.
- Source: https://hermesagent.com/docs/developer-guide/plugins/sdk/services (pinned to v1.1.1, retrieved 2026-12-26)

## Related

- [Write a Python plugin](./python-sdk-guide.md)
