# Python plugin SDK: Commands and RPC

## Signature / Usage

### CliArgument

`from hermes_sdk import CliArgument` or `from hermes_sdk.commands import CliArgument`

```python
CliArgument(
    name: str,
    help: str = '',
    flag: bool = False,
    kind: type[str] | type[int] | type[float] = str,
    choices: tuple[CliScalar, ...] = (),
    default: CliValue = None,
    optional: bool = False,
    repeat: bool = False,
    negatable: bool = False,
    aliases: tuple[str, ...] = (),
    hidden: bool = False,
)
```

```python
CliArgument.is_option: bool
```

```python
CliArgument.dest: str
```

### CliContext

`from hermes_sdk import CliContext` or `from hermes_sdk.commands import CliContext`

```python
@dataclass(frozen=True, slots=True)
class CliContext:
    plugin_id: str
    services: Services
    ui: CliUI | None = field(default=None, kw_only=True)
```

```python
CliContext.interactive: bool
```

```python
CliContext.echo(text: str, *, style: CliStyle | None = None) -> None
```

```python
CliContext.wait(seconds: float | None = None) -> bool
```

### CliResult

`from hermes_sdk import CliResult` or `from hermes_sdk.commands import CliResult`

```python
CliResult(text: str = '', status: int = 0)
```

### CliUI

`from hermes_sdk import CliUI` or `from hermes_sdk.commands import CliUI`

```python
@dataclass(frozen=True, slots=True)
class CliUI:
    interactive: bool = field(default=False, kw_only=True)
```

```python
CliUI.choose(title: str, choices: Sequence[Choice], *, selected: str = '', description: str = '', searchable: bool = False) -> str | None
```

```python
CliUI.checklist(title: str, choices: Sequence[Choice], *, selected: Sequence[str] = ()) -> tuple[str, ...] | None
```

```python
CliUI.ask(prompt: str, *, default: str = '', secret: bool = False) -> str | None
```

```python
CliUI.confirm(prompt: str, *, default: bool = False) -> bool
```

```python
CliUI.prompt_model(models: Sequence[str], *, current: str = '', title: str = 'Select model:', provider: str | None = None) -> str | None
```

```python
CliUI.read_input(*, raw: bool = False, max_bytes: int = 1048576) -> str
```

```python
CliUI.open_browser(url: str) -> bool
```

### CommandContext

`from hermes_sdk import CommandContext` or `from hermes_sdk.commands import CommandContext`

```python
@dataclass(frozen=True, slots=True)
class CommandContext:
    session_id: str
    session_key: str
    platform: str
    source: str
```

```python
CommandContext.services: Services
```

```python
CommandContext.session: SessionService
```

```python
CommandContext.ask_choice(title: str, choices: Sequence[Choice]) -> str | None
```

### CliStyle

`from hermes_sdk.commands import CliStyle`

```python
CliStyle = Literal['info', 'success', 'warning', 'error', 'header']
```

### CliValue

`from hermes_sdk.commands import CliValue`

```python
CliValue = CliScalar | tuple[CliScalar, ...] | None
```

### RpcContext

`from hermes_sdk.commands import RpcContext`

```python
RpcContext(session_id: str, services: Services)
```

## Options / Props

| Name | Members | Description |
| --- | --- | --- |
| `CliArgument` | `is_option`, `dest` | One declared positional, long option or one-letter option. |
| `CliContext` | `interactive`, `echo`, `wait` | A CLI invocation has a profile but no active chat. |
| `CliResult` | — | Text to print and the process status for the CLI action. |
| `CliUI` | `choose`, `checklist`, `ask`, `confirm`, `prompt_model`, `read_input`, `open_browser` | The user's terminal while the command runs. |
| `CommandContext` | `services`, `session`, `ask_choice` | The surface and session that submitted a slash command. |
| `CliStyle` | — | How `CliContext.echo` shows a line: Hermes' own indent or symbol, and its color where the terminal has one. |
| `CliValue` | — | A parsed CLI value: a scalar, a tuple for a repeated option, or `None` when omitted. |
| `RpcContext` | — | The session selected by the client and the plugin's profile services. |

## Notes

- Beta: requires Hermes Agent v1.1.0 or later, and the API can still change while it is in beta.
- This page is condensed from a generated reference: it keeps the declaration signatures (classes and members) and the first sentence of each description. Read the source page for full descriptions.
- Source: https://hermesagent.com/docs/developer-guide/plugins/sdk/commands (pinned to v1.1.1, retrieved 2026-12-26)

## Related

- [Write a Python plugin](./python-sdk-guide.md)
