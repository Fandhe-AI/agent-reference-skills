---
source: https://antigravity.google/docs/sdk/personas
---

# System instructions and personas

Customize the agent's `system_instructions` with a plain string, `TemplatedSystemInstructions`, or `CustomSystemInstructions`. The same options work on `LocalAgentConfig`, `LiteRTAgentConfig`, `LocalOpenAIAgentConfig`, and static `types.SubagentConfig`.

## Signature / Usage

```python
from google.antigravity import Agent, LocalAgentConfig

config = LocalAgentConfig(
    system_instructions=(
        "Focus on Python 3.10+ type safety. Prefer concise explanations and "
        "cite exact file paths and line numbers for every finding."
    ),
)
```

### Templated

```python
instructions = TemplatedSystemInstructions(
    identity=(
        "You are a senior code quality reviewer. Review changes for "
        "readability, maintainability, and adherence to project style rules."
    ),
    sections=[
        SystemInstructionSection(
            title="review_criteria",
            content=(
                "- Prioritize correctness and clarity over micro-optimizations.\n"
                "- Require descriptive function and variable names."
            ),
        ),
        SystemInstructionSection(
            title="tool_guidance",
            content=(
                "Always call `check_style_guide` before commenting on naming "
                "or formatting conventions."
            ),
        ),
    ],
)
```

### Custom (full replacement)

```python
config = LocalAgentConfig(
    system_instructions=CustomSystemInstructions(
        text=prompt_text,
        title="auditor_system_prompt",
    ),
)
```

### Subagent instructions

```python
reviewer = types.SubagentConfig(
    name="security_reviewer",
    description="Audits diffs for injection, auth, and secret-handling issues.",
    system_instructions=TemplatedSystemInstructions(
        identity="You are an application security specialist.",
        sections=[
            SystemInstructionSection(
                title="scope",
                content="Report high-confidence security findings only.",
            ),
        ],
    ),
)
```

## Options / Props

| Format | Default scaffolding | Identity override | Named sections | When to use |
| --- | --- | --- | --- | --- |
| `str` | Preserved | Keeps default | Auto-wrapped in one `user_system_instructions` section | Quick single-block rules or domain context. |
| `TemplatedSystemInstructions` | Preserved | Optional `identity` | Zero or more `SystemInstructionSection` items | Recommended for production agents that need a custom persona and structured guidelines. |
| `CustomSystemInstructions` | Replaced completely | Manual in `text` | Manual in `text` (optional outer `title` tag) | Advanced cases that require full control over every token in the system prompt. |

## Notes

- `SystemInstructions = CustomSystemInstructions | TemplatedSystemInstructions`; all classes are exported from `google.antigravity` and `google.antigravity.types`.
- A plain `str` is normalized into `TemplatedSystemInstructions(sections=[SystemInstructionSection(content=...)])` with default section title `"user_system_instructions"`; the agent keeps default runtime instructions, workspace context, skill discovery guidelines, and tool usage conventions.
- Signatures: `TemplatedSystemInstructions(identity: str | None = None, sections: list[SystemInstructionSection] = [])`, `SystemInstructionSection(content: str, title: str = "user_system_instructions")`, `CustomSystemInstructions(text: str, title: str | None = None)`.
- `CustomSystemInstructions.title`: when a non-empty string, the runtime renders `text` inside `<title>...</title>` tags (spaces replaced with underscores, such as `"My Agent"` becoming `<My_Agent>`) instead of the default `<System>` wrapper.
- Caution: `CustomSystemInstructions` removes all built-in harness scaffolding and dynamic environment context (workspace paths, application data paths, skill discovery instructions, subagent coordination rules, default safety and tool protocols). Inject any needed context into `text` yourself.
- Subagents: `None` inherits the root agent's `system_instructions`; plain `str` and `TemplatedSystemInstructions` append to (or override the identity of) the subagent's defaults; `CustomSystemInstructions` replaces the subagent's default `<identity>` section while keeping other built-in subagent runtime sections (unlike root-level, which replaces the entire prompt).
- Runnable sample: `persona_config.py` in the SDK repository. These are SDK system-prompt settings, distinct from Claude Code CLAUDE.md or Codex AGENTS.md files.
- Source: https://antigravity.google/docs/sdk/personas (retrieved 2026-12-07)

## Related

- [agent-behavior.md](./agent-behavior.md)
- [static-subagents.md](./static-subagents.md)
- [local-agent-config-fields.md](./local-agent-config-fields.md)
