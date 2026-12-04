---
source: https://docs.aws.amazon.com/cli/latest/reference/agent-toolkit/remove-skill.html
---


# remove-skill

## Signature / Usage

### Description

Remove a previously installed AWS skill from detected agents. By default the skill is removed from all detected agents, use `--agent` to remove from a specific tool only.

### Synopsis

```
  remove-skill
--skill-name <value>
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

**Example 1: To remove an installed skill**

The following `remove-skill` example removes the aws-serverless skill from all detected agents.

```bash
aws agent-toolkit remove-skill \
    --skill-name aws-serverless
```

Output:

```
Removed aws-serverless from Kiro.
```

For more information, see [Getting started](https://docs.aws.amazon.com/agent-toolkit/latest/userguide/quick-start.html) in the *AWS Agent Toolkit User Guide*.

**Example 2: To remove a skill from a specific agent**

The following `remove-skill` example removes the aws-cdk skill only from Kiro.

```bash
aws agent-toolkit remove-skill \
    --skill-name aws-cdk \
    --agent kiro
```

Output:

```
Removed aws-cdk from Kiro.
```

For more information, see [Getting started](https://docs.aws.amazon.com/agent-toolkit/latest/userguide/quick-start.html) in the *AWS Agent Toolkit User Guide*.

## Options / Props

| Option | Type | Required | Description |
| --- | --- | --- | --- |
| `--skill-name` | string | yes | The name of the skill. |
| `--agent` | string | no | The agentic tool to target. If not set, the operation applies to all detected tools. Valid values: claude-code, cline, codex, cursor, devin, gemini-cli, kiro, openclaw, opencode, pi, windsurf, universal. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/agent-toolkit/remove-skill.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/agent-toolkit/remove-skill.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are listed in the Options / Props table; the source lists them as prose, not as a table.
- The `--agent` option names claude-code, codex and opencode among other tools; the Agent Skills (`SKILL.md`) they load are covered by `anthropic-claude-code-extend`, `openai-codex` and `opencode-usage`.
- This command removes the installed skill from the detected agents (or the agent named by `--agent`), as described in the source; check the target before running it.

## Related

- [cli-high-level-commands](./README.md)
- [agent-toolkit-add-skill](./agent-toolkit-add-skill.md)
- [agent-toolkit-check-skill-updates](./agent-toolkit-check-skill-updates.md)
- [agent-toolkit-get-skill-file](./agent-toolkit-get-skill-file.md)
- [agent-toolkit-get-skill-metadata](./agent-toolkit-get-skill-metadata.md)
- [agent-toolkit-list-available-skills](./agent-toolkit-list-available-skills.md)
- [agent-toolkit-list-installed-skills](./agent-toolkit-list-installed-skills.md)
- [agent-toolkit-search-skills](./agent-toolkit-search-skills.md)
- [agent-toolkit-update-skill](./agent-toolkit-update-skill.md)
