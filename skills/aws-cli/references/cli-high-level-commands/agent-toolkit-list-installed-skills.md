---
source: https://docs.aws.amazon.com/cli/latest/reference/agent-toolkit/list-installed-skills.html
---


# list-installed-skills

## Signature / Usage

### Description

List AWS skills that were previously installed by the `aws agent-toolkit` commands. Shows the skill name, agent, and file path for each installation. By default it lists skills from all detected agents, use `--agent` to filter results to a specific tool.

### Synopsis

```
  list-installed-skills
[--agent <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

### Examples

**Example 1: To list installed skills**

The following `list-installed-skills` example lists all AWS skills installed on detected agents.

```bash
aws agent-toolkit list-installed-skills
```

Output:

```json
{
    "skills": [
        {
            "agent": "Kiro",
            "name": "aws-serverless",
            "path": "/Users/username/.kiro/skills/aws-serverless/SKILL.md"
        },
        {
            "agent": "Cursor",
            "name": "aws-serverless",
            "path": "/Users/username/.cursor/skills/aws-serverless/SKILL.md"
        }
    ]
}
```

For more information, see [Getting started](https://docs.aws.amazon.com/agent-toolkit/latest/userguide/quick-start.html) in the *AWS Agent Toolkit User Guide*.

**Example 2: To list installed skills for a specific agent**

The following `list-installed-skills` example lists skills installed only in Kiro.

```bash
aws agent-toolkit list-installed-skills \
    --agent kiro
```

Output:

```json
{
    "skills": [
        {
            "agent": "Kiro",
            "name": "aws-serverless",
            "path": "/Users/username/.kiro/skills/aws-serverless/SKILL.md"
        }
    ]
}
```

For more information, see [Getting started](https://docs.aws.amazon.com/agent-toolkit/latest/userguide/quick-start.html) in the *AWS Agent Toolkit User Guide*.

## Options / Props

| Option | Type | Required | Description |
| --- | --- | --- | --- |
| `--agent` | string | no | The agentic tool to target. If not set, the operation applies to all detected tools. Valid values: claude-code, cline, codex, cursor, devin, gemini-cli, kiro, openclaw, opencode, pi, windsurf, universal. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/agent-toolkit/list-installed-skills.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/agent-toolkit/list-installed-skills.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are listed in the Options / Props table; the source lists them as prose, not as a table.
- The `--agent` option names claude-code, codex and opencode among other tools; the Agent Skills (`SKILL.md`) they load are covered by `anthropic-claude-code-extend`, `openai-codex` and `opencode-usage`.

## Related

- [cli-high-level-commands](./README.md)
- [agent-toolkit-add-skill](./agent-toolkit-add-skill.md)
- [agent-toolkit-check-skill-updates](./agent-toolkit-check-skill-updates.md)
- [agent-toolkit-get-skill-file](./agent-toolkit-get-skill-file.md)
- [agent-toolkit-get-skill-metadata](./agent-toolkit-get-skill-metadata.md)
- [agent-toolkit-list-available-skills](./agent-toolkit-list-available-skills.md)
- [agent-toolkit-remove-skill](./agent-toolkit-remove-skill.md)
- [agent-toolkit-search-skills](./agent-toolkit-search-skills.md)
- [agent-toolkit-update-skill](./agent-toolkit-update-skill.md)
