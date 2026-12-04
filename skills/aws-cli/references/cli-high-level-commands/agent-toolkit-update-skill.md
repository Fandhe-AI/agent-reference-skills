---
source: https://docs.aws.amazon.com/cli/latest/reference/agent-toolkit/update-skill.html
---


# update-skill

## Signature / Usage

### Description

Update installed AWS skills to the latest version. Compares the locally installed version against the available skills and downloads the newer version if available. Pass `--skill-name` to update a single skill or `--all` to update every installed skill that is out of date. By default skills are updated for all detected agents, use `--agent` to update for only a specific tool.

### Synopsis

```
  update-skill
[--skill-name <value>]
[--all]
[--agent <value>]
[--hook]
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

**Example 1: To update an installed skill**

The following `update-skill` example updates the aws-serverless skill to the latest version across all agents where it is installed.

```bash
aws agent-toolkit update-skill \
    --skill-name aws-serverless
```

Output:

```
Updated aws-serverless (v1) to Kiro.
```

For more information, see [Getting started](https://docs.aws.amazon.com/agent-toolkit/latest/userguide/quick-start.html) in the *AWS Agent Toolkit User Guide*.

**Example 2: To update a skill for a specific agent**

The following `update-skill` example updates the aws-serverless skill only for Kiro.

```bash
aws agent-toolkit update-skill \
    --skill-name aws-serverless \
    --agent kiro
```

Output:

```
Updated aws-serverless (v2) to Kiro.
```

For more information, see [Getting started](https://docs.aws.amazon.com/agent-toolkit/latest/userguide/quick-start.html) in the *AWS Agent Toolkit User Guide*.

**Example 3: To update a skill that is already up to date**

The following `update-skill` example shows the output when the installed skill is already at the latest version.

```bash
aws agent-toolkit update-skill \
    --skill-name aws-serverless
```

Output:

```
aws-serverless is already up to date (v2).
```

For more information, see [Getting started](https://docs.aws.amazon.com/agent-toolkit/latest/userguide/quick-start.html) in the *AWS Agent Toolkit User Guide*.

**Example 4: To update every installed skill**

The following `update-skill` example updates all installed skills that are out of date. Skills that are already at the latest version are left alone.

```bash
aws agent-toolkit update-skill \
    --all
```

Output:

```
Updated aws-cloudformation (v2) to Kiro.
Updated aws-serverless (v2) to Kiro.
```

For more information, see [Getting started](https://docs.aws.amazon.com/agent-toolkit/latest/userguide/quick-start.html) in the *AWS Agent Toolkit User Guide*.

**Example 5: To update every installed skill for a specific agent**

The following `update-skill` example updates all out-of-date skills, but only for Kiro.

```bash
aws agent-toolkit update-skill \
    --all \
    --agent kiro
```

Output:

```
Updated aws-serverless (v2) to Kiro.
```

For more information, see [Getting started](https://docs.aws.amazon.com/agent-toolkit/latest/userguide/quick-start.html) in the *AWS Agent Toolkit User Guide*.

**Example 6: To update every installed skill when all skills are already up to date**

The following `update-skill` example shows the output when every installed skill is already at the latest version.

```bash
aws agent-toolkit update-skill \
    --all
```

Output:

```
All installed AWS skills are already up to date.
```

For more information, see [Getting started](https://docs.aws.amazon.com/agent-toolkit/latest/userguide/quick-start.html) in the *AWS Agent Toolkit User Guide*.

## Options / Props

| Option | Type | Required | Description |
| --- | --- | --- | --- |
| `--skill-name` | string | no | The name of the skill. |
| `--all` | boolean | no | Update every installed AWS skill that is out of date. Cannot be combined with `--skill-name`. |
| `--agent` | string | no | The agentic tool to target. If not set, the operation applies to all detected tools. Valid values: claude-code, cline, codex, cursor, devin, gemini-cli, kiro, openclaw, opencode, pi, windsurf, universal. |
| `--hook` | boolean | no | Run as an agent’s session start hook: update all skills and install new core skills, at most once a day, only when automatic skill updates are turned on. The output is formatted for the agent given with `--agent`. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/agent-toolkit/update-skill.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/agent-toolkit/update-skill.md; AWS CLI v2 command reference; retrieved 2026-12-02)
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
- [agent-toolkit-list-installed-skills](./agent-toolkit-list-installed-skills.md)
- [agent-toolkit-remove-skill](./agent-toolkit-remove-skill.md)
- [agent-toolkit-search-skills](./agent-toolkit-search-skills.md)
