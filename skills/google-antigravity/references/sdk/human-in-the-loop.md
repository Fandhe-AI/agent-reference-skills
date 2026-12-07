---
source: https://antigravity.google/docs/sdk/personas
---

# Human-in-the-loop questions and interactive REPL

Let an interactive agent pause mid-turn to ask structured or freeform questions with the `ask_question` tool, using `AskQuestionHook`, a custom `@hooks.on_interaction` handler, or `run_interactive_loop()`.

## Signature / Usage

```python
config = LocalAgentConfig(
    system_instructions=(
        "When a request is underspecified, call `ask_question` to clarify "
        "requirements before making changes."
    ),
    hooks=[interactive.AskQuestionHook()],
    capabilities=CapabilitiesConfig(
        agent_behavior=AgentBehavior.INTERACTIVE,
        enabled_tools=[*BuiltinTools.default(), BuiltinTools.ASK_QUESTION],
    ),
)
```

### Interactive REPL

```python
from google.antigravity import (
    AgentBehavior,
    BuiltinTools,
    CapabilitiesConfig,
    LocalAgentConfig,
)
from google.antigravity.utils.interactive import run_interactive_loop

config = LocalAgentConfig(
    system_instructions="Collaborate with the user and clarify ambiguous goals.",
    capabilities=CapabilitiesConfig(
        agent_behavior=AgentBehavior.INTERACTIVE,
        enabled_tools=[*BuiltinTools.default(), BuiltinTools.ASK_QUESTION],
    ),
)

await run_interactive_loop(config)
```

### Handle questions programmatically

```python
@hooks.on_interaction
async def answer_questions(
    spec: types.AskQuestionInteractionSpec,
) -> types.QuestionHookResult:
    responses: list[types.QuestionResponse] = []
    for entry in spec.questions:
        # Route entry.question and entry.options to your UI or workflow
        if entry.options:
            responses.append(
                types.QuestionResponse(
                    selected_option_ids=[entry.options[0].id],
                )
            )
        else:
            responses.append(
                types.QuestionResponse(freeform_response="Use pytest.")
            )
    return types.QuestionHookResult(responses=responses)
```

## Notes

- Three pieces are required: opt in to `BuiltinTools.ASK_QUESTION` (not in `BuiltinTools.default()`; use `enabled_tools=[*BuiltinTools.default(), BuiltinTools.ASK_QUESTION]`), use `AgentBehavior.INTERACTIVE`, and register an interaction hook (`interactive.AskQuestionHook()` for the terminal, a custom `@hooks.on_interaction` handler for web or app UIs, or `interactive.run_interactive_loop()`). `INTERACTIVE` or `run_interactive_loop()` alone does not enable `ask_question`; enabling `ASK_QUESTION` without `INTERACTIVE` logs a warning.
- `run_interactive_loop(config, agent_class=Agent)` starts a multi-turn terminal REPL (type `exit` or `quit`, or press Ctrl + C, to end) that attaches `AskQuestionHook`, sets `AgentBehavior.INTERACTIVE`, upgrades unconditional `run_command` deny rules (including the default `policy.confirm_run_command()`) and handler-less `policy.auto()` rules to prompt for `y/n` in the terminal. The SDK does not install a standalone CLI binary.
- `AskQuestionHook` is imported from `google.antigravity.utils.interactive`.
- Runnable sample: `human_in_the_loop.py` in the SDK repository.
- Source: https://antigravity.google/docs/sdk/personas and https://antigravity.google/docs/sdk/quickstart (retrieved 2026-12-07)

## Related

- [hook-patterns.md](./hook-patterns.md)
- [agent-behavior.md](./agent-behavior.md)
- [interactive-approval.md](./interactive-approval.md)
