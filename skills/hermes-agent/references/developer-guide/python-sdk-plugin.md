# Python plugin SDK: Core plugin API

## Signature / Usage

### API_VERSION

`from hermes_sdk import API_VERSION`

```python
API_VERSION: str = '0.1.0-beta'
```

### HookContext

`from hermes_sdk import HookContext`

```python
@dataclass(frozen=True, slots=True)
class HookContext:
    plugin_id: str
```

```python
HookContext.services: Services
```

```python
HookContext.session: SessionService
```

### Plugin

`from hermes_sdk import Plugin`

```python
Plugin()
```

```python
Plugin.include(group: Plugin) -> None
```

```python
Plugin.provider(instance: Provider | ProviderFactory, *, optional: bool = False) -> None
```

```python
Plugin.providers: tuple[Provider, ...]
```

```python
Plugin.provider_factories: tuple[ProviderFactory, ...]
```

```python
Plugin.optional_providers: tuple[Provider | ProviderFactory, ...]
```

```python
Plugin.model_provider(factory: ModelFactory) -> None
```

```python
Plugin.model_factories: tuple[ModelFactory, ...]
```

```python
Plugin.speech(factory: SpeechFactory) -> None
```

```python
Plugin.speech_factories: tuple[SpeechFactory, ...]
```

```python
Plugin.memory(factory: Callable[[], MemoryProvider]) -> None
```

```python
Plugin.memory_factory: Callable[[], MemoryProvider] | None
```

```python
Plugin.extensions: tuple[Extension, ...]
```

```python
Plugin.command(name: str, description: str = '', *, args_hint: str = '', argument_mode: Literal['options', 'text', 'mixed'] | None = None, busy_policy: Literal['dispatch'] | None = None) -> Callable[[SlashHandler], SlashHandler]
```

```python
Plugin.cli_command(name: str, description: str = '', *, arguments: tuple[CliArgument, ...] = (), aliases: Sequence[str] = ()) -> Callable[[CliHandler], CliHandler]
```

```python
Plugin.rpc(name: str) -> Callable[[RpcHandler], RpcHandler]
```

```python
Plugin.auxiliary_task(name: str, *, display_name: str, description: str, defaults: dict[str, object] | None = None, inherit_from: str | None = None) -> None
```

```python
Plugin.skill(name: str, path: str | Path, description: str = '') -> None
```

```python
Plugin.blueprint(key: str, *, title: str, description: str, schedule_template: str, prompt_template: str, category: str = 'general', slots: Sequence[BlueprintSlot] = (), deliver_default: str = 'origin', skills: Sequence[str] = (), tags: Sequence[str] = ()) -> None
```

```python
Plugin.blueprints: tuple[Blueprint, ...]
```

```python
Plugin.locale_dir(path: str | Path) -> None
```

```python
Plugin.idle_task(name: str, *, interval_hours: float, min_idle_hours: float = 2.0, first_run: Literal['defer', 'immediate'] = 'defer') -> Callable[[_Idle], _Idle]
```

```python
Plugin.platform(platform: Platform) -> None
```

```python
Plugin.platforms: tuple[Platform, ...]
```

```python
Plugin.button(prefix: str) -> Callable[[ButtonHandler], ButtonHandler]
```

```python
Plugin.http_route(method: HttpMethod, path: str) -> Callable[[RouteHandler], RouteHandler]
```

```python
Plugin.endpoints: tuple[Button | HttpRoute, ...]
```

```python
Plugin.surfaces: tuple[surface.Surface, ...]
```

```python
Plugin.approval_transport(name: str, present: surface.Presenter) -> None
```

```python
Plugin.system_prompt_section(id: str, content: surface.PromptContent, *, max_chars: int | None = None) -> None
```

```python
Plugin.redaction_patterns(patterns: list[str] | tuple[str, ...]) -> None
```

```python
Plugin.session_env(names: str | list[str] | tuple[str, ...], resolver: surface.Resolver) -> None
```

```python
Plugin.setup(fn: _Setup) -> _Setup
```

```python
Plugin.initializer: Setup | None
```

```python
Plugin.tools: tuple[Tool, ...]
```

```python
Plugin.subscriptions: tuple[Subscription, ...]
```

```python
Plugin.tool(fn: _F, *, available: Callable[[], bool] | Callable[[Services], bool] | None = None, toolset: str | None = None, summary: str = '', emoji: str = '', requires_env: tuple[str, ...] = (), default_platforms: Sequence[str] | None = None) -> _F
Plugin.tool(*, available: Callable[[], bool] | Callable[[Services], bool] | None = None, toolset: str | None = None, summary: str = '', emoji: str = '', requires_env: tuple[str, ...] = (), default_platforms: Sequence[str] | None = None) -> Callable[[_F], _F]
```

```python
Plugin.on(event: OutputHook, *, hold_stream: bool = False) -> Callable[[_Output], _Output]
Plugin.on(event: Hook[_Event, _Answer]) -> Callable[[Handler[_Event, _Answer]], Handler[_Event, _Answer]]
```

```python
Plugin.wrappers: tuple[Wrapper, ...]
```

```python
Plugin.middleware(target: Middleware[_F]) -> Callable[[_F], _F]
```

```python
Plugin.owns(callback: Callable[..., object]) -> bool
```

```python
Plugin.declarations() -> dict[str, list[str]]
```

### ToolCall

`from hermes_sdk import ToolCall`

```python
@dataclass(frozen=True, slots=True)
class ToolCall:
    session_id: str
    task_id: str | None = None
    conversation_id: str | None = field(default=None, kw_only=True)
    user_task: str | None = field(default=None, kw_only=True)
```

```python
ToolCall.services: Services
```

```python
ToolCall.session: SessionService
```

```python
ToolCall.interrupted: bool
```

### ToolError

`from hermes_sdk import ToolError`

```python
ToolError(message: str, details: Mapping[str, str | int | float | bool | None] = (lambda: MappingProxyType({}))())
```

### ToolParams

`from hermes_sdk import ToolParams`

```python
class ToolParams(BaseModel):
    model_config = ConfigDict(strict=True, extra='forbid', allow_inf_nan=False, validate_default=True)
```

### Types in plugin signatures

These local type names describe callbacks and declarations. They are not imports from `hermes_sdk`.

```python
OutputHandler = Callable[[HookContext, ModelOutput], str | None]
_F = TypeVar('_F', bound=Callable[..., object])
ModelFactory = Callable[[ModelServices], 'ProviderProfile | ModelProvider']
ProviderFactory = Callable[[Services], 'Provider']
SpeechFactory = Callable[[Services], 'TTSProvider | TranscriptionProvider']
Setup = Callable[[SetupContext], Callable[[], None] | None]
_Setup = TypeVar('_Setup', bound=Setup)
_Output = TypeVar('_Output', bound=OutputHandler)
_Idle = TypeVar('_Idle', bound=IdleHandler)
_Event = TypeVar('_Event')
_Answer = TypeVar('_Answer')
Handler = Callable[[HookContext, _Event], _Answer]
RpcHandler = Callable[[RpcContext, Mapping[str, object]], object]
_SHORT_OPTION = re.compile('-[A-Za-z]')
_HOST_SHORT_OPTIONS = frozenset({'-h', '-p', '-c', '-r'})
_HOST_OPTIONS = _HOST_SHORT_OPTIONS | {'--help', '--profile', '--continue', '--resume'}
CliScalar = str | int | float | bool
CliValue = CliScalar | tuple[CliScalar, ...] | None
CliStyle = Literal['info', 'success', 'warning', 'error', 'header']
SlashHandler = Callable[[CommandContext, str], str | None | Awaitable[str | None]]
CliHandler = Callable[[CliContext, Mapping[str, CliValue]], str | CliResult | None]
IdleHandler = Callable[[Services, 'IdleTaskRun'], str | None]
Extension = SlashCommand | CliCommand | Skill | AuxiliaryTask | Rpc | LocaleDir | IdleTask
_GATEWAY_ADAPTER_EXPORTS = frozenset({'ApprovalCard', 'Attachment', 'Authorized', 'ButtonPress', 'ChatInfo', 'ClarifyCard', 'DeleteTransport', 'Dispatch', 'EditTransport', 'HomeChat', 'Inbound', 'IntakeAllowed', 'Media', 'Outbound', 'PlatformAdapter', 'PlatformSettings', 'ProcessingTransport', 'Receipt', 'ReportFailure', 'ReportStatus', 'ResumeTransport', 'RouteRequest', 'RouteResponse', 'TypingTransport', 'VoiceTransport'})
_PLUGIN_ADAPTER_EXPORTS = frozenset({'PluginAdapter', 'CardAdapter'})
_ENV_NAME = re.compile('[A-Z][A-Z0-9_]*')
_ENV_FIELDS = ('home_channel_env', 'allowed_users_env', 'allow_all_env', 'allow_bots_env', 'group_allowed_chats_env', 'dm_policy_env', 'group_policy_env')
_CALLBACK_FIELDS = ('available', 'create', 'configured', 'seed', 'credential', 'standalone_send', 'parse_target', 'target_ref_syntax', 'config_connected', 'binds_port', 'setup')
ButtonHandler = Callable[[Services, 'ButtonPress'], str | None | Awaitable[str | None]]
RouteHandler = Callable[[Services, 'RouteRequest'], 'RouteResponse | Awaitable[RouteResponse]']
HttpMethod = Literal['GET', 'POST', 'PUT', 'PATCH', 'DELETE']
_PREFIX = re.compile('[a-z][a-z0-9-]{3,15}')
_PATH = re.compile('(?:/[A-Za-z0-9._~-]+|/\\{[a-z_][a-z0-9_]*\\})+')
_TELEGRAM_DATA_BYTES = 64
Provider = BrowserProvider | BrowserPageBackend | ModelProvider | ImageGenProvider | TTSProvider | TerminalEnvironmentProvider | TranscriptionProvider | VideoGenProvider | ProviderProfile | ContextEngine | ContextReferenceProvider | DelegationProvider | WebSearchProvider | SecretSource | ComputerUseProvider
_remote_interrupt: Callable[[], bool] | None = None
```

## Options / Props

| Name | Members | Description |
| --- | --- | --- |
| `API_VERSION` | — | Version of the Python plugin API, independent of the Hermes release and plugin manifest version. |
| `HookContext` | `services`, `session` | Identity of the plugin receiving the event. |
| `Plugin` | `include`, `provider`, `providers`, `provider_factories`, `optional_providers`, `model_provider`, `model_factories`, `speech`, `speech_factories`, `memory`, `memory_factory`, `extensions`, `command`, `cli_command`, `rpc`, `auxiliary_task`, `skill`, `blueprint`, `blueprints`, `locale_dir`, `idle_task`, `platform`, `platforms`, `button`, `http_route`, `endpoints`, `surfaces`, `approval_transport`, `system_prompt_section`, `redaction_patterns`, `session_env`, `setup`, `initializer`, `tools`, `subscriptions`, `tool`, `on`, `wrappers`, `middleware`, `owns`, `declarations` | Export a module-level `plugin` to declare tools and event handlers. |
| `ToolCall` | `services`, `session`, `interrupted` | The calling chat and its optional task. |
| `ToolError` | — | Report an expected failure to the model. |
| `ToolParams` | — | Group the model's inputs in one strict object. |
| `Types in plugin signatures` | — | These local type names describe callbacks and declarations. |

## Notes

- Beta: requires Hermes Agent v1.1.0 or later, and the API can still change while it is in beta.
- This page is condensed from a generated reference: it keeps the declaration signatures (classes and members) and the first sentence of each description. Read the source page for full descriptions.
- Source: https://hermesagent.com/docs/developer-guide/plugins/sdk/plugin (pinned to v1.1.1, retrieved 2026-12-26)

## Related

- [Write a Python plugin](./python-sdk-guide.md)
