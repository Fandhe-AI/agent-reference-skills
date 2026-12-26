# Python plugin SDK: Testing a plugin offline

## Signature / Usage

### FakeEvents

`from hermes_sdk.testing import FakeEvents`

```python
FakeEvents()
```

```python
FakeEvents.emitted: list[tuple[str, dict[str, Json]]] = []
```

```python
FakeEvents.emit(event: str, payload: Mapping[str, object] | None = None) -> bool
```

### FakeLlm

`from hermes_sdk.testing import FakeLlm`

```python
FakeLlm(responder: Callable[..., str] | None = None, *, structured: Callable[..., Completion] | None = None, default_reply: str = '')
```

```python
FakeLlm.calls: list[dict[str, object]] = []
```

```python
FakeLlm.complete(messages: Sequence[Mapping[str, object]], *, images: Sequence[Image] = (), max_tokens: int | None = None, task: str | None = None, purpose: str | None = None, temperature: float | None = None, timeout: float | None = None) -> str
```

```python
FakeLlm.acomplete(messages: Sequence[Mapping[str, object]], *, images: Sequence[Image] = (), max_tokens: int | None = None, task: str | None = None, purpose: str | None = None, temperature: float | None = None, timeout: float | None = None) -> str
```

```python
FakeLlm.structured(instructions: str, inputs: Sequence[str | Image], *, schema: Mapping[str, object] | None = None, system: str | None = None, max_tokens: int | None = None, task: str | None = None, purpose: str | None = None, temperature: float | None = None, timeout: float | None = None) -> Completion
```

```python
FakeLlm.astructured(instructions: str, inputs: Sequence[str | Image], *, schema: Mapping[str, object] | None = None, system: str | None = None, max_tokens: int | None = None, task: str | None = None, purpose: str | None = None, temperature: float | None = None, timeout: float | None = None) -> Completion
```

### FakeOAuth

`from hermes_sdk.testing import FakeOAuth`

```python
FakeOAuth(statuses: Mapping[str, OAuthStatus] | None = None, *, responder: Callable[..., OAuthResponse] | None = None)
```

```python
FakeOAuth.requests: list[dict[str, object]] = []
```

```python
FakeOAuth.status(client: str) -> OAuthStatus
```

```python
FakeOAuth.request(client: str, method: str, url: str, *, json: object = None, content: bytes | None = None, headers: Mapping[str, str] | None = None, timeout: float = 30.0) -> OAuthResponse
```

```python
FakeOAuth.sign_in(client: str, *, open_browser: bool = True, timeout: float | None = None, redirect_uri: str | None = None, scopes: Sequence[str] | None = None) -> OAuthStatus
```

```python
FakeOAuth.sign_out(client: str) -> bool
```

### FakePolicy

`from hermes_sdk.testing import FakePolicy`

```python
FakePolicy(*, version: str = '0.0.0-test', managed: set[str] | frozenset[str] = frozenset(), denied_reads: set[str] | frozenset[str] = frozenset(), denied_writes: set[str] | frozenset[str] = frozenset(), blocked_hosts: set[str] | frozenset[str] = frozenset(), connected_platforms: Sequence[str] = ())
```

```python
FakePolicy.version() -> str
```

```python
FakePolicy.is_managed(key: str) -> bool
```

```python
FakePolicy.check_read(path: str | Path) -> str | None
```

```python
FakePolicy.check_write(path: str | Path) -> str | None
```

```python
FakePolicy.check_navigation(url: str) -> NavigationDecision
```

```python
FakePolicy.check_fetch(url: str) -> str | None
```

```python
FakePolicy.cache_path(path: str) -> str
```

```python
FakePolicy.protected_paths(home: str | Path | None = None) -> tuple[str, ...]
```

```python
FakePolicy.connected_platforms() -> tuple[str, ...]
```

### FakeRedaction

`from hermes_sdk.testing import FakeRedaction`

```python
FakeRedaction(*, secrets: Sequence[str] = (), registered: Sequence[str] = ())
```

```python
FakeRedaction.redact(text: str) -> str
```

```python
FakeRedaction.redact_registered(text: str) -> str
```

```python
FakeRedaction.redact_value(value: object) -> Json
```

```python
FakeRedaction.proxy_error(exc: BaseException | str, *urls: str, proxy: str | None = None) -> str
```

### FakeSecrets

`from hermes_sdk.testing import FakeSecrets`

```python
FakeSecrets(values: Mapping[str, str] | None = None, *, location: str = '<test-secrets>', declared: AbstractSet[str] | None = None)
```

```python
FakeSecrets.get(name: str) -> str | None
```

```python
FakeSecrets.set(name: str, value: str) -> None
```

```python
FakeSecrets.delete(name: str) -> None
```

```python
FakeSecrets.location() -> str
```

### FakeServices

`from hermes_sdk.testing import FakeServices`

```python
FakeServices(*, settings: Mapping[str, object] | FakeSettings | None = None, secrets: Mapping[str, str] | FakeSecrets | None = None, state: Mapping[str, object] | FakeState | None = None, session_id: str = '', cwd: str | Path | None = None, surface: str = 'test', llm: FakeLlm | None = None, redaction: FakeRedaction | None = None, policy: FakePolicy | None = None, oauth: FakeOAuth | None = None, providers: set[tuple[str, str]] | frozenset[tuple[str, str]] = frozenset(), profile_home: str | Path | None = None, profile: str = 'default', process_role: ProcessRole = 'cli', session: FakeSession | None = None, http: HttpService | None = None, sessions: SessionReader | None = None, models: ModelFacts | None = None, backends: Backends | None = None, tools: ToolsService | None = None, cron: CronService | None = None, mcp: McpService | None = None, host_settings: HostSettings | None = None, media: MediaService | None = None, inventory: Callable[[], PluginInventory] = _offline, skills: tuple[SkillInfo, ...] = (), curated_memory: Mapping[CuratedMemory, str] | None = None)
```

```python
FakeServices.events = FakeEvents()
```

```python
FakeServices.disposed: bool
```

```python
FakeServices.data_dir: Path
```

```python
FakeServices.legacy_data_dir: Path
```

```python
FakeServices.profile_home: Path
```

```python
FakeServices.media_dir(kind: MediaKind) -> Path
```

```python
FakeServices.has_provider(family: str, name: str) -> bool
```

```python
FakeServices.to_services() -> Services
```

```python
FakeServices.dispose() -> None
```

### FakeSession

`from hermes_sdk.testing import FakeSession`

```python
FakeSession(session_id: str = '', *, cwd: str | Path = '', surface: str = 'test', key: str = '', origin: SessionOrigin | None = None, source: str = '', platform: str = '', fork_origin: str = '', turn_origin: str | None = None, turn_client: ClientInfo | None = None, viewers: Sequence[ClientPresence] = (), webhook_delivery_platforms: Sequence[str] | None = None, delegated_child: bool = False, kanban_task_id: str | None = None)
```

```python
FakeSession.posts: dict[str, str] = {}
```

```python
FakeSession.injected: list[str] = []
```

```python
FakeSession.to_session_service() -> SessionService
```

### FakeSettings

`from hermes_sdk.testing import FakeSettings`

```python
FakeSettings(initial: Mapping[str, object] | None = None, *, provider_settings: Mapping[tuple[str, str, str], object] | None = None, platforms: Mapping[str, PlatformSettings] | None = None)
```

```python
FakeSettings.platform(name: str) -> PlatformSettings
```

```python
FakeSettings.get(key: str, default: object = None) -> object
```

```python
FakeSettings.set(key: str, value: object) -> None
```

```python
FakeSettings.provider(family: str, name: str, key: str, default: object = None) -> object
```

### FakeState

`from hermes_sdk.testing import FakeState`

```python
FakeState(initial: Mapping[str, object] | None = None)
```

```python
FakeState.get(key: str, default: object = None) -> object
```

```python
FakeState.set(key: str, value: object) -> None
```

```python
FakeState.delete(key: str) -> None
```

### TestHost

`from hermes_sdk.testing import TestHost`

```python
TestHost(plugin: Plugin, *, services: FakeServices | None = None, plugin_id: str = 'test-plugin', ui: CliUI | None = None, interrupt_after: int = 0)
```

```python
TestHost.echoed: list[str] = []
```

```python
TestHost.disposed: bool
```

```python
TestHost.is_tool_available(name: str) -> bool
```

```python
TestHost.call_tool(name: str, arguments: Mapping[str, object] | None = None, *, task_id: str | None = None, conversation_id: str | None = None, user_task: str | None = None) -> object
```

```python
TestHost.fire_hook(selector: Hook[object, object] | str, event: object) -> list[object]
```

```python
TestHost.run_command(name: str, args: Sequence[str] | Mapping[str, CliValue] | str = ()) -> object
```

```python
TestHost.dispose() -> None
```

```python
TestHost.aclose() -> None
```

## Options / Props

| Name | Members | Description |
| --- | --- | --- |
| `FakeEvents` | `emitted`, `emit` | In-memory `EventService` recording every broadcast. |
| `FakeLlm` | `calls`, `complete`, `acomplete`, `structured`, `astructured` | In-memory `LlmService` recording calls and returning stubbed replies. |
| `FakeOAuth` | `requests`, `status`, `request`, `sign_in`, `sign_out` | In-memory `OAuthService` storing statuses without issuing real tokens. |
| `FakePolicy` | `version`, `is_managed`, `check_read`, `check_write`, `check_navigation`, `check_fetch`, `cache_path`, `protected_paths`, `connected_platforms` | In-memory `PolicyService` with configurable denials and blocked hosts. |
| `FakeRedaction` | `redact`, `redact_registered`, `redact_value`, `proxy_error` | In-memory `RedactionService` masking configured literal values. |
| `FakeSecrets` | `get`, `set`, `delete`, `location` | In-memory `SecretsService` with optional declared-name enforcement. |
| `FakeServices` | `events`, `disposed`, `data_dir`, `legacy_data_dir`, `profile_home`, `media_dir`, `has_provider`, `to_services`, `dispose` | Local profile and session with disposable storage. |
| `FakeSession` | `posts`, `injected`, `to_session_service` | A local conversation with a transcript of posts, edits and injected turns. |
| `FakeSettings` | `platform`, `get`, `set`, `provider` | In-memory `SettingsService` supporting dotted keys and provider settings. |
| `FakeState` | `get`, `set`, `delete` | In-memory `StateService` storing JSON values. |
| `TestHost` | `echoed`, `disposed`, `is_tool_available`, `call_tool`, `fire_hook`, `run_command`, `dispose`, `aclose` | Run one plugin offline with a disposable profile. |

## Notes

- Beta: requires Hermes Agent v1.1.0 or later, and the API can still change while it is in beta.
- This page is condensed from a generated reference: it keeps the declaration signatures (classes and members) and the first sentence of each description. Read the source page for full descriptions.
- Source: https://hermesagent.com/docs/developer-guide/plugins/sdk/testing (pinned to v1.1.1, retrieved 2026-12-26)

## Related

- [Write a Python plugin](./python-sdk-guide.md)
