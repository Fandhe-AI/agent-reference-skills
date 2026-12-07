---
source: https://antigravity.google/docs/sdk/quickstart
---

# Quickstart

Install `google-antigravity` and run single-turn and multi-turn agents, scope an agent to a workspace, and understand default safety.

## Signature / Usage

```bash
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install google-antigravity
```

```bash
uv add google-antigravity
```

```bash
poetry add google-antigravity
```

```bash
export GEMINI_API_KEY="your_api_key_here"
```

```python
import asyncio
from google.antigravity import Agent, LocalAgentConfig


async def main() -> None:
    config = LocalAgentConfig(
        system_instructions="You are a concise codebase assistant.",
    )
    async with Agent(config) as agent:
        response = await agent.chat("Summarize README.md in three bullets.")
        print(await response.text())


if __name__ == "__main__":
    asyncio.run(main())
```

### Multi-turn conversation

Every `agent.chat()` call inside the same `async with Agent(config)` block shares a stateful `Conversation`.

```python
import asyncio
from google.antigravity import Agent, LocalAgentConfig


async def main() -> None:
    async with Agent(LocalAgentConfig()) as agent:
        first = await agent.chat("Read hello_agent.py and explain how it works.")
        print("Turn 1:", await first.text())

        second = await agent.chat("Suggest one error-handling improvement for it.")
        print("Turn 2:", await second.text())

        print(f"Completed {agent.conversation.turn_count} turns.")


if __name__ == "__main__":
    asyncio.run(main())
```

### Workspaces, environment, and default safety

```python
import asyncio
from google.antigravity import Agent, LocalAgentConfig, policy


async def main() -> None:
    config = LocalAgentConfig(
        workspaces=["~/projects/my-service"],
        env={"APP_ENV": "development"},
        # Explicit equivalent of the LocalAgentConfig default:
        policies=policy.confirm_run_command(),
    )
    async with Agent(config) as agent:
        response = await agent.chat(
            "Inspect pyproject.toml and summarize the runtime dependencies."
        )
        print(await response.text())


if __name__ == "__main__":
    asyncio.run(main())
```

## Options / Props

### Optional packages

| Package | Install command | When you need it |
| --- | --- | --- |
| `google-antigravity[otel]` | `pip install "google-antigravity[otel]"` | Export OpenTelemetry spans (`opentelemetry-api` and `opentelemetry-sdk`) with `google.antigravity.utils.otel.get_otel_hooks()`. |
| `litert-lm` | `pip install litert-lm` | Run `.litertlm` checkpoints on-device with `LiteRTAgentConfig` (use `litert-lm >= 0.19.1` for on-device vision). |
| `watchfiles` | `pip install watchfiles` | Watch filesystem paths with `triggers.on_file_change()`. |

## Notes

- Prerequisites: Python 3.10 or later (3.10 through 3.13 classifiers on PyPI), and one model backend: a Gemini API key from Google AI Studio, Gemini Enterprise Agent Platform (formerly Vertex AI) via API key or ADC, or a local model checkpoint with LiteRT or a local OpenAI-compatible server.
- Platform wheels on PyPI include the pre-compiled Go runtime binary (`google/antigravity/bin/localharness`, or `localharness.exe` on Windows). Cloning the GitHub repository alone is not sufficient to run agents. Wheels exist for macOS `arm64` and `x86_64` (macOS 11.0+), Linux `x86_64` and `aarch64` (`manylinux_2_17` glibc and `musllinux_1_1` musl), and Windows `x86_64` (`win_amd64`) and `arm64` (`win_arm64`).
- On Windows PowerShell, run `$env:GEMINI_API_KEY = "your_api_key_here"`.
- The default model is `gemini-4-hydrogen`. `Agent` acts as an async context manager that starts `localharness` and shuts the session down on exit.
- By default, `LocalAgentConfig` sets `workspaces` to `[os.getcwd()]`, enables the standard built-in tools, restricts workspace path operations to the configured workspace directories (along with `app_data_dir`, configured `skills_paths`, and the OS temporary directory), and applies `policy.confirm_run_command()`. Without a confirmation handler, it allows workspace file operations and other built-in tools while denying shell execution (`run_command`). `env` overrides are merged onto `os.environ` for `localharness` and `run_command`.
- Approving shell commands safely: pass a callback such as `policy.confirm_run_command(handler=...)` for human-in-the-loop shell execution, or pair `policy.allow_all()` with `policy.workspace_only(workspaces)` and OS command sandboxing in automated environments. Passing `policy.allow_all()` on its own approves file access outside `workspaces`.
- The SDK does not install a standalone CLI binary; it includes `run_interactive_loop()` in `google.antigravity.utils.interactive` for local development (see [human-in-the-loop.md](./human-in-the-loop.md)). Streaming tokens and thoughts is covered in [chat-response.md](./chat-response.md).
- Source: https://antigravity.google/docs/sdk/quickstart (retrieved 2026-12-07)

## Related

- [authentication.md](./authentication.md)
- [models-and-targets.md](./models-and-targets.md)
- [chat-response.md](./chat-response.md)
- [policy-presets.md](./policy-presets.md)
