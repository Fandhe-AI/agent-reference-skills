---
source: https://antigravity.google/docs/sdk/subagents
---

# Subagent skill isolation (skills_config)

By default (`skills_config=None`) every subagent inherits all skills configured on the parent. Set `skills_config` on `types.SubagentConfig` to one of three mode configs.

## Signature / Usage

```python
from google.antigravity import LocalAgentConfig, types

# 1. Inherit only a named subset of parent skills, plus an extra directory
security_auditor = types.SubagentConfig(
    name="security_auditor",
    description="Audits code using security review skills.",
    skills_config=types.SubagentInheritSkillsConfig(
        skill_names=["owasp-check"],
        extra_skills_paths=["./skills/security-extras"],
    ),
)

# 2. Replace parent skills with a dedicated subagent skill directory
style_reviewer = types.SubagentConfig(
    name="style_reviewer",
    description="Checks formatting and docstring rules with dedicated skills.",
    skills_config=types.SubagentOverrideSkillsConfig(
        skills_paths=["./skills/python-style"],
    ),
)

# 3. Disable all skills for a focused summarizer
summarizer = types.SubagentConfig(
    name="summarizer",
    description="Condenses audit reports without loading any skills.",
    skills_config=types.SubagentNoneSkillsConfig(),
)

config = LocalAgentConfig(
    skills_paths=["./skills/shared"],
    subagents=[security_auditor, style_reviewer, summarizer],
)
```

## Options / Props

| Class | Fields | Description |
| --- | --- | --- |
| `types.SubagentInheritSkillsConfig` | `skill_names=[]`, `extra_skills_paths=[]` | Inherits parent skills, optionally restricted to an allowlist of `skill_names` (empty list inherits all parent skills) and extended with extra `SKILL.md` directories. |
| `types.SubagentOverrideSkillsConfig` | `skills_paths=[]`, `inline_skills=[]` | Replaces parent skills completely. At least one of `skills_paths` or `inline_skills` must be non-empty, or validation raises `ValueError`. |
| `types.SubagentNoneSkillsConfig` | none | Disables all skills and skill lookup for the subagent. |
| `types.SubagentSkillsConfig` | `inherit_config=None`, `none_config=None`, `override_config=None` | Wrapper accepting at most one field. |

## Notes

- `skills_config` accepts either the mode config directly or wrapped in `types.SubagentSkillsConfig(...)`.
- On local agent configs (`LocalAgentConfig`, `LiteRTAgentConfig`, `LocalOpenAIAgentConfig`), `SubagentOverrideSkillsConfig` supports only filesystem `skills_paths` (note the plural); passing `inline_skills` raises `ValueError` at session start. To attach in-memory `InlineSkill` objects locally and expose them only to selected subagents, configure `inline_skills=[InlineSkill(...)]` on the root config, restrict subagents with `SubagentInheritSkillsConfig(skill_names=[...])`, and use `SubagentNoneSkillsConfig()` on subagents that should not see them.
- These skills are Antigravity SDK Agent Skills, distinct from Claude Code skills (anthropic-claude-code-extend) and Codex skills (openai-codex).
- Source: https://antigravity.google/docs/sdk/subagents (retrieved 2026-12-07)

## Related

- [agent-skills.md](./agent-skills.md)
- [static-subagents.md](./static-subagents.md)
