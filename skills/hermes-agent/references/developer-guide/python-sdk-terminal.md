# Python plugin SDK: Terminal environments

## Signature / Usage

### TerminalEnvironmentProvider

`from hermes_sdk.providers import TerminalEnvironmentProvider` or `from hermes_sdk.terminal import TerminalEnvironmentProvider`

```python
class TerminalEnvironmentProvider(ProviderBase):
    is_remote: bool = True
    is_container: bool = True
    session_isolated_when_nonpersistent: bool = False
    supports_streams: bool = False
    serves_hosted_scopes: bool = False
```

```python
TerminalEnvironmentProvider.name: str
```

```python
TerminalEnvironmentProvider.display_name: str
```

```python
TerminalEnvironmentProvider.get_setup_schema() -> dict[str, Any]
```

```python
TerminalEnvironmentProvider.description: str
```

```python
TerminalEnvironmentProvider.skip_container_guards: bool
```

```python
TerminalEnvironmentProvider.cache_path_base: str | None
```

```python
TerminalEnvironmentProvider.default_cwd: str | None
```

```python
TerminalEnvironmentProvider.strip_env_keys: frozenset[str]
```

```python
TerminalEnvironmentProvider.env_description: str
```

```python
TerminalEnvironmentProvider.is_available() -> bool
```

```python
TerminalEnvironmentProvider.check_requirements(config: dict[str, object]) -> bool
```

```python
TerminalEnvironmentProvider.probe() -> tuple[str, str]
```

```python
TerminalEnvironmentProvider.setup_instructions() -> list[str]
```

```python
TerminalEnvironmentProvider.post_setup() -> None
```

```python
TerminalEnvironmentProvider.post_setup_with_ui(ui: CliUI) -> None
```

```python
TerminalEnvironmentProvider.doctor_checks() -> list[tuple[bool, str, str]]
```

```python
TerminalEnvironmentProvider.create_environment(*, cwd: str, timeout: int, task_id: str = 'default', image: str | None = None, container_config: dict[str, object] | None = None, **kwargs: object) -> TerminalEnvironment
```

### DEFAULT_SANDBOX_IMAGE

`from hermes_sdk.terminal import DEFAULT_SANDBOX_IMAGE`

```python
DEFAULT_SANDBOX_IMAGE: str
```

### SCRATCH_DIR_MARKER_ENV

`from hermes_sdk.terminal import SCRATCH_DIR_MARKER_ENV`

```python
SCRATCH_DIR_MARKER_ENV: str
```

### SCRATCH_TMP_ENV_VARS

`from hermes_sdk.terminal import SCRATCH_TMP_ENV_VARS`

```python
SCRATCH_TMP_ENV_VARS: tuple[str, ...]
```

### EnvironmentConnectionError

`from hermes_sdk.terminal import EnvironmentConnectionError`

```python
EnvironmentConnectionError(reason: str, *, retry_hint: str = '')
```

### HostLaunch

`from hermes_sdk.terminal import HostLaunch`

```python
HostLaunch(cwd: str, kind: Literal['login', 'command', 'service'], secret_handoff: bool)
```

### HostSandbox

`from hermes_sdk.terminal import HostSandbox`

```python
class HostSandbox(ShellPolicy, abc.ABC):
    supports_background: bool = True
    background_refusal: str = 'This sandbox ends with each command, so it cannot run background processes.'
```

```python
HostSandbox.prepare(command: str, cwd: str) -> str
```

```python
HostSandbox.accept_cwd(cwd: str) -> bool
```

```python
HostSandbox.close() -> None
```

```python
HostSandbox.prefix(launch: HostLaunch) -> tuple[str, ...]
```

```python
HostSandbox.open(*, cwd: str, timeout: int, scratch: str, persistent: bool = True) -> TerminalEnvironment
```

### ProcessHandle

`from hermes_sdk.terminal import ProcessHandle`

```python
class ProcessHandle(Protocol): ...
```

```python
ProcessHandle.poll() -> int | None
```

```python
ProcessHandle.kill() -> None
```

```python
ProcessHandle.wait(timeout: float | None = None) -> int
```

```python
ProcessHandle.stdout: IO[str] | None
```

```python
ProcessHandle.returncode: int | None
```

### ScriptBackend

`from hermes_sdk.terminal import ScriptBackend`

```python
class ScriptBackend(ShellPolicy, abc.ABC): ...
```

```python
ScriptBackend.prepare(command: str, cwd: str) -> str
```

```python
ScriptBackend.accept_cwd(cwd: str) -> bool
```

```python
ScriptBackend.close() -> None
```

```python
ScriptBackend.start(request: ShellScript) -> ProcessHandle
```

```python
ScriptBackend.open(*, cwd: str, timeout: int, scratch: str, persistent: bool = True) -> TerminalEnvironment
```

### ShellBackend

`from hermes_sdk.terminal import ShellBackend`

```python
class ShellBackend(ShellPolicy, abc.ABC):
    passwordless_sudo_probe: bool = False
```

```python
ShellBackend.prepare(command: str, cwd: str) -> str
```

```python
ShellBackend.accept_cwd(cwd: str) -> bool
```

```python
ShellBackend.close() -> None
```

```python
ShellBackend.exec_prefix(*, user: str | None = None, interactive: bool = True) -> tuple[str, ...] | None
```

```python
ShellBackend.open(*, cwd: str, timeout: int, scratch: str, persistent: bool = True) -> TerminalEnvironment
```

### ShellPolicy

`from hermes_sdk.terminal import ShellPolicy`

```python
class ShellPolicy: ...
```

```python
ShellPolicy.prepare(command: str, cwd: str) -> str
```

```python
ShellPolicy.accept_cwd(cwd: str) -> bool
```

```python
ShellPolicy.close() -> None
```

### ShellScript

`from hermes_sdk.terminal import ShellScript`

```python
ShellScript(
    script: str,
    login: bool,
    timeout: int,
    stdin: str | None,
)
```

### TerminalEnvironment

`from hermes_sdk.terminal import TerminalEnvironment`

```python
class TerminalEnvironment(Protocol): ...
```

```python
TerminalEnvironment.cwd: str
```

```python
TerminalEnvironment.execute(command: str, cwd: str = '', *, timeout: int | None = None, stdin_data: str | None = None, rewrite_compound_background: bool = True, bounded_capture: bool = False, yield_handler: Callable[[ProcessHandle, str, str], dict[str, object]] | None = None, allow_cwd_fallback: bool = False) -> dict[str, object]
```

```python
TerminalEnvironment.get_temp_dir() -> str
```

```python
TerminalEnvironment.cleanup() -> None
```

### sanitize_task_id_for_path

`from hermes_sdk.terminal import sanitize_task_id_for_path`

```python
sanitize_task_id_for_path(task_id: str) -> str
```

### transform_output

`from hermes_sdk.terminal import transform_output`

```python
transform_output = _hooks.transform_output
```

## Options / Props

| Name | Members | Description |
| --- | --- | --- |
| `TerminalEnvironmentProvider` | `name`, `display_name`, `get_setup_schema`, `description`, `skip_container_guards`, `cache_path_base`, `default_cwd`, `strip_env_keys`, `env_description`, `is_available`, `check_requirements`, `probe`, `setup_instructions`, `post_setup`, `post_setup_with_ui`, `doctor_checks`, `create_environment` | Abstract base class for a pluggable terminal execution backend. |
| `DEFAULT_SANDBOX_IMAGE` | — | The image container backends use unless the user pins one. |
| `SCRATCH_DIR_MARKER_ENV` | — | The variable naming the scratch directory Hermes gives commands. |
| `SCRATCH_TMP_ENV_VARS` | — | The temporary-directory variables Hermes points at that scratch directory. |
| `EnvironmentConnectionError` | — | The backend cannot be reached. |
| `HostLaunch` | — | Launch metadata only. |
| `HostSandbox` | `prepare`, `accept_cwd`, `close`, `prefix`, `open` | Wrap host processes without taking ownership of the shell or its secret channel. |
| `ProcessHandle` | `poll`, `kill`, `wait`, `stdout`, `returncode` | A running script with cancellable, streaming output. |
| `ScriptBackend` | `prepare`, `accept_cwd`, `close`, `start`, `open` | Run Bash in a separate filesystem. |
| `ShellBackend` | `prepare`, `accept_cwd`, `close`, `exec_prefix`, `open` | Run Bash in a sandbox reached through a local command, such as a container's `exec`. |
| `ShellPolicy` | `prepare`, `accept_cwd`, `close` | Sandbox rules applied inside one environment, including the initial shell. |
| `ShellScript` | — | A complete Bash script with its working directory and shell state already encoded. |
| `TerminalEnvironment` | `cwd`, `execute`, `get_temp_dir`, `cleanup` | One terminal session. |
| `sanitize_task_id_for_path` | — | The directory name core's backends use for a task's sandbox. |
| `transform_output` | — | The `terminal.transform_output` hook target. |

## Notes

- Beta: requires Hermes Agent v1.1.0 or later, and the API can still change while it is in beta.
- This page is condensed from a generated reference: it keeps the declaration signatures (classes and members) and the first sentence of each description. Read the source page for full descriptions.
- Source: https://hermesagent.com/docs/developer-guide/plugins/sdk/terminal (pinned to v1.1.1, retrieved 2026-12-26)

## Related

- [Write a Python plugin](./python-sdk-guide.md)
