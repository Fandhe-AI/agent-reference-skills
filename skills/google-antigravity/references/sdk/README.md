# sdk

| Name | Description | Path |
| --- | --- | --- |
| Antigravity SDK overview | The `google-antigravity` Python SDK: an async API over a stateful runtime harness for embedding the agent loop | [overview.md](./overview.md) |
| Quickstart | Install the SDK, run single- and multi-turn agents, scope to a workspace, and understand default safety | [quickstart.md](./quickstart.md) |
| Authentication | Four authentication paths: Gemini Developer API, Gemini Enterprise (Express or Standard), and offline local inference | [authentication.md](./authentication.md) |
| Environment variables | The eight environment variables read directly by the SDK, plus ADC variables in Standard Mode | [environment-variables.md](./environment-variables.md) |
| Models and ModelTarget | Which models power the agent, how `model` and `models` merge with defaults, and modality routing | [models-and-targets.md](./models-and-targets.md) |
| GeminiModelOptions (thinking level, service tier, output tokens) | Thinking depth, inference service tier, and per-step output token limits for Gemini endpoints | [gemini-model-options.md](./gemini-model-options.md) |
| Retry and backoff configuration | Automatic retries of transient API failures and malformed model outputs via `RetryConfig` | [retry-config.md](./retry-config.md) |
| Fluent configuration presets (.lightweight() and .eval()) | `.lightweight()` and `.eval()` presets that return modified copies of a config | [config-presets.md](./config-presets.md) |
| LocalAgentConfig fields reference | All keyword-only, Pydantic-validated fields of `LocalAgentConfig` | [local-agent-config-fields.md](./local-agent-config-fields.md) |
| On-device models with LiteRTAgentConfig | Run `.litertlm` checkpoints on-device via LiteRT-LM, with no cloud API key | [local-models-litert.md](./local-models-litert.md) |
| NVIDIA TensorRT-RTX backend for LiteRTAgentConfig (preview) | Run `LiteRTAgentConfig` on NVIDIA RTX GPUs with `backend="npu"`, nightly packages, and MTP speculative decoding | [local-models-tensorrt-rtx.md](./local-models-tensorrt-rtx.md) |
| External OpenAI-compatible servers with LocalOpenAIAgentConfig | Connect to Ollama, LM Studio, or vLLM through an OpenAI-compatible Chat Completions API | [local-models-openai-compatible.md](./local-models-openai-compatible.md) |
| System instructions and personas | Customize `system_instructions` with a string, `TemplatedSystemInstructions`, or `CustomSystemInstructions` | [system-instructions.md](./system-instructions.md) |
| AgentBehavior and slash commands | Tune planning, autonomy, and prompt size with `AgentBehavior`, and trigger `/plan` via `types.SlashCommand` | [agent-behavior.md](./agent-behavior.md) |
| Human-in-the-loop questions and interactive REPL | Pause mid-turn to ask questions via `ask_question`, using AskQuestionHook or `run_interactive_loop()` | [human-in-the-loop.md](./human-in-the-loop.md) |
| ChatResponse streaming | Read the buffered reply, or stream text, thoughts, and tool calls in real time | [chat-response.md](./chat-response.md) |
| Multimodal prompts and tool media | Prompts combining text with images, documents, audio, video, and slash commands; tools can return media | [multimodal-inputs.md](./multimodal-inputs.md) |
| Image generation (BuiltinTools.GENERATE_IMAGE) | The agent synthesizes images and saves them to disk, under `app_data_dir` by default | [image-generation.md](./image-generation.md) |
| Cancelling in-flight turns | Abort an active turn from another coroutine with `response.cancel()` or `conversation.cancel()` | [cancellation.md](./cancellation.md) |
| Structured output (response_schema) | Get a validated JSON payload via `response_schema` instead of free-form prose | [structured-output.md](./structured-output.md) |
| Conversation API and Step history | Inspect step history, per-trajectory token usage, compaction events, and step streams via `agent.conversation` | [conversation.md](./conversation.md) |
| Persisting and resuming sessions | Preserve trajectories across restarts with `save_dir`, `conversation_id`, and `session_continuation_mode` | [session-persistence.md](./session-persistence.md) |
| Isolating application data (app_data_dir) | Where the runtime writes per-conversation `brain/` artifacts, scratch files, and generated media | [app-data-dir.md](./app-data-dir.md) |
| Context compaction (CompactionConfig) | Summarize older turns once active context exceeds `token_threshold` | [compaction.md](./compaction.md) |
| Execution budgets (BudgetConfig) and StopReason | Cap model calls, tool executions, and token spend across a conversation and its subagents | [budgets.md](./budgets.md) |
| Built-in tools and tool groups (BuiltinTools) | The `BuiltinTools` enum, its groups, and the defaults that `LocalAgentConfig` enables | [builtin-tools.md](./builtin-tools.md) |
| CapabilitiesConfig: shell execution, output truncation, ask_question | Configure `run_command` execution, output truncation, and interactive questions | [capabilities-config.md](./capabilities-config.md) |
| Custom Python tools | Register plain typed Python callables as tools; JSON Schema is extracted from name, docstring, and annotations | [custom-tools.md](./custom-tools.md) |
| ToolContext (session state for custom tools) | Share per-conversation state across tool calls via a `ToolContext` parameter | [tool-context.md](./tool-context.md) |
| Agent Skills (skills_paths and InlineSkill) | Load Agent Skills per the open specification; the SDK loads them on demand | [agent-skills.md](./agent-skills.md) |
| MCP servers (McpStdioServer and McpStreamableHttpServer) | Connect external MCP servers via `McpStdioServer` or `McpStreamableHttpServer` entries | [mcp-servers.md](./mcp-servers.md) |
| MCP safety policies and error handling | Enforce declarative policies on MCP tools and handle MCP failures with hooks | [mcp-policies-and-errors.md](./mcp-policies-and-errors.md) |
| Dynamic self-delegation subagents | Subagent delegation is on by default; the root agent can spawn a `self` subagent without a SubagentConfig | [dynamic-subagents.md](./dynamic-subagents.md) |
| Static specialist subagents (SubagentConfig) | Purpose-built subagents with their own instructions, capabilities, tools, model, and skill visibility | [static-subagents.md](./static-subagents.md) |
| Subagent skill isolation (skills_config) | Control which skills each subagent inherits via three `skills_config` modes | [subagent-skills.md](./subagent-skills.md) |
| Multi-level subagent hierarchies, policies, and multi-agent patterns | Multi-tier delegation trees with bounded recursion depth and policy inheritance | [subagent-hierarchies.md](./subagent-hierarchies.md) |
| Workflows: authoring (beta) | Orchestrate multi-agent fan-out, pipelines, and tool calls in Python with `beta.workflows` and `run_workflow` | [workflows-authoring.md](./workflows-authoring.md) |
| Workflow primitives (phase, agent, call_tool, parallel, pipeline) | Primitives used inside `@workflows.define` functions and standalone workflow scripts | [workflow-primitives.md](./workflow-primitives.md) |
| Workflow validation, run_workflow, and results | Workflow source validation against AST rules, and the `beta.WorkflowResult` returned by `run_workflow` | [workflow-validation-and-results.md](./workflow-validation-and-results.md) |
| Lifecycle hooks model and reference | Ten lifecycle hooks for turns, tool calls, errors, compactions, interactive prompts, and stop transitions | [hooks.md](./hooks.md) |
| Common hook patterns | Gate or rewrite tool calls, transform failures, answer questions, continue at idle, and audit sessions | [hook-patterns.md](./hook-patterns.md) |
| HookContext (sharing state across hooks) | The thread-safe hierarchical HookContext shared across hook invocations | [hook-context.md](./hook-context.md) |
| Background triggers | Long-lived async trigger functions that run as background tasks and push notifications to the agent | [triggers.md](./triggers.md) |
| Default security posture and policy imports | Conservative default security settings shipped with the agent configs, and policy imports | [policy-defaults.md](./policy-defaults.md) |
| Policy rule builders (allow, deny, ask_user) and predicates | Build `Policy` rules with allow, deny, and ask_user, plus `when` predicates | [policy-builders.md](./policy-builders.md) |
| Built-in policy presets | Preset functions such as confirm_run_command, allow_all, and workspace_only | [policy-presets.md](./policy-presets.md) |
| Automated safety assessment (policy.auto) | `policy.auto()` runs pre-tool safety assessment on run_command and read_url_content | [policy-auto.md](./policy-auto.md) |
| Policy evaluation precedence | The nine-step precedence model: workspace containment first, then rules grouped by specificity and outcome | [policy-precedence.md](./policy-precedence.md) |
| Interactive approval utilities and enforce() | Development-time terminal helpers for human-in-the-loop approval, and `enforce()` converting policies to hooks | [interactive-approval.md](./interactive-approval.md) |
| OS-level command sandboxing (RunCommandConfig) | OS-level sandboxing that confines what approved shell commands can access on the host | [command-sandboxing.md](./command-sandboxing.md) |
| Token usage tracking (UsageMetadata) | Token consumption per turn, session, and trajectory via `UsageMetadata` | [token-usage.md](./token-usage.md) |
| OpenTelemetry tracing | Instrument agent sessions with OpenTelemetry spans via the optional `otel` extra | [opentelemetry.md](./opentelemetry.md) |
| Logging and debug diagnostics (DebugConfig) | Logging under the `google.antigravity` logger hierarchy, and `DebugConfig` for diagnostics | [logging-debug.md](./logging-debug.md) |
| Evaluations and benchmarks (.eval()) | The `.eval()` preset for benchmarking tasks under a standardized, autonomous configuration | [evals.md](./evals.md) |
| Error handling and exception hierarchy | SDK exception hierarchy and the recommended catch order for production applications | [error-handling.md](./error-handling.md) |
| Troubleshooting | Common SDK startup and configuration failures and their fixes | [troubleshooting.md](./troubleshooting.md) |
| API reference: package, modules, and top-level exports | Module-by-module reference for public classes, functions, enums, exceptions, and environment variables (v0.1.24) | [reference-modules.md](./reference-modules.md) |
| API reference: Agent and agent configuration classes | The `Agent` context manager and the LocalAgentConfig family of configurations | [reference-agent-configs.md](./reference-agent-configs.md) |
| API reference: models, endpoints, and retries | Models, endpoints, and retries defined in `google.antigravity.models` | [reference-models.md](./reference-models.md) |
| API reference: ChatResponse, Conversation, and Step | ChatResponse cursors over a shared buffer, plus Conversation and Step | [reference-responses-conversation.md](./reference-responses-conversation.md) |
| API reference: boundary types (google.antigravity.types) | Capabilities, instructions, multimodal content, skills, MCP servers, subagents, sessions, budgets, hook payloads, and exceptions | [reference-types.md](./reference-types.md) |
| API reference: policies, hooks, and triggers | Symbols of the policy, hooks, and triggers modules | [reference-policy-hooks-triggers.md](./reference-policy-hooks-triggers.md) |
| API reference: tools, beta workflows, and utilities | Tool runner types, structured built-in tool outputs, the beta namespace, and utilities | [reference-tools-beta-utils.md](./reference-tools-beta-utils.md) |
| Examples: setup, SDK skill install, and getting-started scripts | Setup and the 28 focused getting-started scripts, plus SDK skill installation | [examples-getting-started.md](./examples-getting-started.md) |
| Examples: deep dives and shared resources | Ten multi-feature applications in `examples/deep_dives/` | [examples-deep-dives.md](./examples-deep-dives.md) |
