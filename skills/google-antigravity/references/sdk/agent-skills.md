---
source: https://antigravity.google/docs/sdk/tools
---

# Agent Skills (skills_paths and InlineSkill)

Agent Skills package reusable instructions and domain workflows following the Agent Skills specification (https://agentskills.io/specification). The SDK loads skills on demand when a task matches a skill's description.

## Signature / Usage

```text
skills/
└── code-review/
    ├── SKILL.md
    └── references/
        └── style-checklist.md
```

```markdown
---
name: code-review
description: Audit Python pull requests for type safety, error handling, and test coverage.
---

# Code review workflow

1. Inspect modified `.py` files and check public signatures for type annotations.
2. Flag unhandled edge cases and consult `references/style-checklist.md`.
3. Report findings grouped by severity with file and line references.
```

```python
from google.antigravity import Agent, LocalAgentConfig

config = LocalAgentConfig(
    skills_paths=[
        "./skills",                 # Discovers every skill folder inside ./skills
        "/opt/shared/release-note", # Loads a single skill directory directly
    ],
)

async with Agent(config) as agent:
    response = await agent.chat("Run a code review on the changes in src/.")
    print(await response.text())
```

### In-memory skills

```python
from google.antigravity import Agent, InlineSkill, LocalAgentConfig

sql_skill = InlineSkill(
    name="sql-migration-review",
    description="Review SQL schema migrations for lock safety and rollback steps.",
    content=(
        "# SQL migration review\n"
        "- Require concurrent index creation on existing tables.\n"
        "- Verify every migration specifies a reversible down step."
    ),
    allowed_tools=["view_file"],
    metadata={"owner": "data-platform"},
)

config = LocalAgentConfig(inline_skills=[sql_skill])
```

## Options / Props

### `InlineSkill` fields

| Field | Type | Default | Description |
| --- | --- | --- | --- |
| `name` | `str` | Required | Unique skill identifier (for example, `"sql-style"`). |
| `description` | `str` | Required | Guidance describing when the model should load and apply this skill. |
| `content` | `str` | Required | Markdown or plain-text instructions delivered when the skill is activated. |
| `allowed_tools` | `list[str]` | `[]` | Optional list of tool names permitted for this skill. |
| `dependent_tools` | `list[str]` | `[]` | Optional list of tool names loaded dynamically when the skill is looked up. |
| `dependent_skills` | `list[str]` | `[]` | Optional list of other skill names that this skill depends on. |
| `metadata` | `dict[str, str]` | `{}` | Optional string key-value metadata (for example, `{"visibility": "hidden"}`). |

## Notes

- Each filesystem skill is a directory with a `SKILL.md` (YAML frontmatter `name` and `description`, Markdown body) and optional helper scripts or reference docs. Each `skills_paths` entry can be an individual skill directory or a parent directory containing multiple skill subdirectories.
- `skills_paths` and `inline_skills` are mutually exclusive on `LocalAgentConfig`, `LiteRTAgentConfig`, and `LocalOpenAIAgentConfig`; setting both non-empty raises `ValueError`.
- To filter inherited skills, add extra directories, or disable skills per child agent, use `SubagentConfig.skills_config` (see [subagent-skills.md](https://antigravity.google/docs/sdk/subagents)).
- These are Antigravity SDK Agent Skills (SKILL.md) loaded by `skills_paths`; they follow the shared Agent Skills format but are distinct from Claude Code skills (anthropic-claude-code-extend) and Codex skills (openai-codex). The SDK's `skills_paths` is a runtime config key, not an installation location.
- Sample: `agent_skills.py` in the SDK repository.
- Source: https://antigravity.google/docs/sdk/tools (retrieved 2026-12-07)

## Related

- [subagent-skills.md](https://antigravity.google/docs/sdk/subagents)
- [custom-tools.md](https://antigravity.google/docs/sdk/tools)
