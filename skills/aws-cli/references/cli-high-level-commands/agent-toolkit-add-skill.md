---
source: https://docs.aws.amazon.com/cli/latest/reference/agent-toolkit/add-skill.html
---


# add-skill

## Signature / Usage

### Description

Download and install an AWS skill to detected AI coding agents. By default the latest version is installed globally to all detected agents. Use `--agent` to target a specific tool, or `--skill-version` to pin a specific version.

### Synopsis

```
  add-skill
--skill-name <value>
[--skill-version <value>]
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

**Example 1: To install a skill**

The following `add-skill` example downloads and installs the aws-serverless skill to all detected AI coding agents.

```bash
aws agent-toolkit add-skill \
    --skill-name aws-serverless
```

Output:

```
Installed aws-serverless (v1) to Kiro.
```

For more information, see [Getting started](https://docs.aws.amazon.com/agent-toolkit/latest/userguide/quick-start.html) in the *AWS Agent Toolkit User Guide*.

**Example 2: To install a skill to a specific agent**

The following `add-skill` example installs the aws-cdk skill only to Kiro.

```bash
aws agent-toolkit add-skill \
    --skill-name aws-cdk \
    --agent kiro
```

Output:

```
Installed aws-cdk (v1) to Kiro.
```

For more information, see [Getting started](https://docs.aws.amazon.com/agent-toolkit/latest/userguide/quick-start.html) in the *AWS Agent Toolkit User Guide*.

**Example 3: To install a specific version of a skill**

The following `add-skill` example installs version v1 of the aws-serverless skill.

```bash
aws agent-toolkit add-skill \
    --skill-name aws-serverless \
    --skill-version v1
```

Output:

```
Installed aws-serverless (v1) to Kiro.
```

For more information, see [Getting started](https://docs.aws.amazon.com/agent-toolkit/latest/userguide/quick-start.html) in the *AWS Agent Toolkit User Guide*.

## Options / Props

| Option | Type | Required | Description |
| --- | --- | --- | --- |
| `--skill-name` | string | yes | The name of the skill. |
| `--skill-version` | string | no | Skill version to retrieve (such as `v1`). Defaults to latest. |
| `--agent` | string | no | The agentic tool to target. If not set, the operation applies to all detected tools. Valid values: claude-code, cline, codex, cursor, devin, gemini-cli, kiro, openclaw, opencode, pi, windsurf, universal. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/agent-toolkit/add-skill.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/agent-toolkit/add-skill.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are listed in the Options / Props table; the source lists them as prose, not as a table.
- The `--agent` option names claude-code, codex and opencode among other tools; the Agent Skills (`SKILL.md`) they load are covered by `anthropic-claude-code-extend`, `openai-codex` and `opencode-usage`.

## Related

- [cli-high-level-commands](./README.md)
- [agent-toolkit-check-skill-updates](./agent-toolkit-check-skill-updates.md)
- [agent-toolkit-get-skill-file](./agent-toolkit-get-skill-file.md)
- [agent-toolkit-get-skill-metadata](./agent-toolkit-get-skill-metadata.md)
- [agent-toolkit-list-available-skills](./agent-toolkit-list-available-skills.md)
- [agent-toolkit-list-installed-skills](./agent-toolkit-list-installed-skills.md)
- [agent-toolkit-remove-skill](./agent-toolkit-remove-skill.md)
- [agent-toolkit-search-skills](./agent-toolkit-search-skills.md)
- [agent-toolkit-update-skill](./agent-toolkit-update-skill.md)
