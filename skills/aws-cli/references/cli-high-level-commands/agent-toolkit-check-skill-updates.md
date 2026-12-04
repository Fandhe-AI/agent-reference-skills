---
source: https://docs.aws.amazon.com/cli/latest/reference/agent-toolkit/check-skill-updates.html
---


# check-skill-updates

## Signature / Usage

### Description

Check installed AWS skills for available updates. Lists the version currently on disk alongside the latest version available. Only skills with an update available are listed, pass `--all` to list every installed skill. Nothing is downloaded or modified, run `aws agent-toolkit update-skill` to apply an update. By default it checks skills for all detected agents, use `--agent` to check only a specific tool.

### Synopsis

```
  check-skill-updates
[--all]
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

**Example 1: To check installed skills for updates**

The following `check-skill-updates` example lists the installed AWS skills that have a newer version available.

```bash
aws agent-toolkit check-skill-updates
```

Output:

```json
{
    "skills": [
        {
            "agent": "Kiro",
            "name": "aws-serverless",
            "path": "/Users/username/.kiro/skills/aws-serverless/SKILL.md",
            "installedVersion": "v1",
            "latestVersion": "v2",
            "updateAvailable": true
        }
    ]
}
```

For more information, see [Getting started](https://docs.aws.amazon.com/agent-toolkit/latest/userguide/quick-start.html) in the *AWS Agent Toolkit User Guide*.

**Example 2: To check for updates when every installed skill is up to date**

The following `check-skill-updates` example shows the output when no updates are available.

```bash
aws agent-toolkit check-skill-updates
```

Output:

```json
{
    "skills": []
}
```

For more information, see [Getting started](https://docs.aws.amazon.com/agent-toolkit/latest/userguide/quick-start.html) in the *AWS Agent Toolkit User Guide*.

**Example 3: To list every installed skill**

The following `check-skill-updates` example uses `--all` to include skills that are already up to date.

```bash
aws agent-toolkit check-skill-updates \
    --all
```

Output:

```json
{
    "skills": [
        {
            "agent": "Kiro",
            "name": "aws-cloudformation",
            "path": "/Users/username/.kiro/skills/aws-cloudformation/SKILL.md",
            "installedVersion": "v2",
            "latestVersion": "v2",
            "updateAvailable": false
        },
        {
            "agent": "Kiro",
            "name": "aws-serverless",
            "path": "/Users/username/.kiro/skills/aws-serverless/SKILL.md",
            "installedVersion": "v1",
            "latestVersion": "v2",
            "updateAvailable": true
        }
    ]
}
```

For more information, see [Getting started](https://docs.aws.amazon.com/agent-toolkit/latest/userguide/quick-start.html) in the *AWS Agent Toolkit User Guide*.

**Example 4: To check skills for a specific agent**

The following `check-skill-updates` example checks only the skills installed for Kiro.

```bash
aws agent-toolkit check-skill-updates \
    --agent kiro
```

Output:

```json
{
    "skills": [
        {
            "agent": "Kiro",
            "name": "aws-serverless",
            "path": "/Users/username/.kiro/skills/aws-serverless/SKILL.md",
            "installedVersion": "v1",
            "latestVersion": "v2",
            "updateAvailable": true
        }
    ]
}
```

For more information, see [Getting started](https://docs.aws.amazon.com/agent-toolkit/latest/userguide/quick-start.html) in the *AWS Agent Toolkit User Guide*.

## Options / Props

| Option | Type | Required | Description |
| --- | --- | --- | --- |
| `--all` | boolean | no | Include skills that are already up to date. By default only skills with an update available are listed. |
| `--agent` | string | no | The agentic tool to target. If not set, the operation applies to all detected tools. Valid values: claude-code, cline, codex, cursor, devin, gemini-cli, kiro, openclaw, opencode, pi, windsurf, universal. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/agent-toolkit/check-skill-updates.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/agent-toolkit/check-skill-updates.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are listed in the Options / Props table; the source lists them as prose, not as a table.
- The `--agent` option names claude-code, codex and opencode among other tools; the Agent Skills (`SKILL.md`) they load are covered by `anthropic-claude-code-extend`, `openai-codex` and `opencode-usage`.

## Related

- [cli-high-level-commands](./README.md)
- [agent-toolkit-add-skill](./agent-toolkit-add-skill.md)
- [agent-toolkit-get-skill-file](./agent-toolkit-get-skill-file.md)
- [agent-toolkit-get-skill-metadata](./agent-toolkit-get-skill-metadata.md)
- [agent-toolkit-list-available-skills](./agent-toolkit-list-available-skills.md)
- [agent-toolkit-list-installed-skills](./agent-toolkit-list-installed-skills.md)
- [agent-toolkit-remove-skill](./agent-toolkit-remove-skill.md)
- [agent-toolkit-search-skills](./agent-toolkit-search-skills.md)
- [agent-toolkit-update-skill](./agent-toolkit-update-skill.md)
