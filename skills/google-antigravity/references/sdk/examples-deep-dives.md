---
source: https://antigravity.google/docs/sdk/examples
---

# Examples: deep dives and shared resources

Ten multi-feature applications in `examples/deep_dives/` combine hooks, policies, custom tools, MCP servers, multimodal pipelines, and concurrent agents into complete workflows.

## Signature / Usage

Snippet taken from https://antigravity.google/docs/sdk/examples (setup section).

```bash
# Clone the repository and run an example
git clone https://github.com/google-antigravity/antigravity-sdk-python.git
cd antigravity-sdk-python
python3 examples/getting_started/hello_world.py
```

## Options / Props

Script sources live at `https://github.com/google-antigravity/antigravity-sdk-python/blob/main/examples/deep_dives/<script>`.

| Script | Demonstrates | Primary guides | Requirements |
| --- | --- | --- | --- |
| `interactive_cli.py` | End-to-end interactive terminal agent with custom tools, a local stdio MCP server, `policy.ask_user`, `AskQuestionHook`, streaming output, and token usage reporting. | Policies and sandboxing, MCP | `GEMINI_API_KEY`, interactive terminal (uses `examples/resources/mcp_server.py`) |
| `auto_policy_cli.py` | Interactive and scripted CLI powered by `policy.auto(handler=..., model=...)` that displays safety assessment reasoning before confirming flagged calls. | Policies and sandboxing | `GEMINI_API_KEY` (supports `--prompt` and `--auto_confirm` flags) |
| `agent_middleware.py` | Composing `PreToolCallDecideHook`, `PostToolCallHook`, and `OnToolErrorHook` as transparent middleware for rate limiting, audit logging, and error recovery. | Lifecycle hooks and triggers | `GEMINI_API_KEY` |
| `host_tool_hooks.py` | Decorator-based registration for session, turn, built-in/custom/subagent tool, compaction, and interaction hooks with detailed step and event payload logging. | Lifecycle hooks and triggers | `GEMINI_API_KEY` |
| `observability_otel.py` | Configuring an OpenTelemetry `TracerProvider` and `ConsoleSpanExporter` with `otel.get_otel_hooks()` across custom tool calls and delegated subagents. | Observability, evals, and errors | `GEMINI_API_KEY`, `pip install "google-antigravity[otel]"` |
| `round_based_chat.py` | Synchronized multi-agent discussion room running parallel turns with `asyncio.gather`, periodic `every()` triggers, and a custom `pass_turn()` opt-out tool. | Subagents, Tools and skills | `GEMINI_API_KEY` |
| `async_chat.py` | Asynchronous peer-to-peer multi-agent chat using independent agent loops, `asyncio.Condition` wakeups, and custom tools without fixed rounds. | Subagents, Sessions and context | `GEMINI_API_KEY` |
| `multimodal_pipeline.py` | Two-agent generator and discriminator pipeline that produces an image using `generate_image` and passes raw `Image` bytes to a second agent for blind visual inspection. | Streaming and multimodal | `GEMINI_API_KEY` |
| `doc_maintenance_agent.py` | Autonomous documentation maintenance agent that reads source files and restricts writes to `.md` files in a target directory with conditional `when` policies. | Policies and sandboxing, Tools and skills | `GEMINI_API_KEY` |
| `docstring_maintenance_agent.py` | Autonomous Python docstring auditor that disables `create_file` and `run_command` through `CapabilitiesConfig` and restricts `edit_file` to `.py` files. | Policies and sandboxing, Tools and skills | `GEMINI_API_KEY` |

## Notes

- Shared sample assets live in `examples/resources/`: `mcp_server.py` (a local sample MCP server used by `mcp_tools.py`, `subagents.py`, and `interactive_cli.py`) and sample inputs (`example_image.png` and `sample_audio.wav` used by `multimodal.py`, plus `sample_doc.txt` used by `multimodal.py` and `subagents.py`). Keep this folder alongside the example scripts when running them locally.
- Source: https://antigravity.google/docs/sdk/examples (retrieved 2026-12-07)

## Related

- [examples-getting-started.md](./examples-getting-started.md)
- [hooks.md](./hooks.md)
- [policy-builders.md](./policy-builders.md)
