---
source: https://docs.aws.amazon.com/cli/latest/reference/configure/agent-toolkit.html
---


# agent-toolkit

## Signature / Usage

### Description

Set up AI coding agents with AWS skills and the AWS MCP Server.

Supported agents are determined by the presence of configuration directories, such as `~/.kiro`. Skills are installed globally in those configuration directories, not per project.

### Synopsis

```bash
aws configure agent-toolkit
```

### Examples

**To set up AI coding agents with AWS skills and the AWS MCP Server**

The following `agent-toolkit` example runs the interactive setup wizard. It detects installed AI coding agents, installs default AWS skills, and configures the AWS MCP Server connection.

```bash
aws configure agent-toolkit
```

Output:

```
Detecting installed AI coding agents...
  [x] Kiro
  [ ] Claude Code (not found)
  [ ] Cursor (not found)

Select agents to configure
> [x] Kiro

Fetching default AWS skills...
  Found: aws-serverless, aws-cdk, aws-iam

Install 3 default AWS skills? [Y/n]: Y

Installing 3 default AWS skills...
  [1/3] aws-serverless
  [2/3] aws-cdk
  [3/3] aws-iam

Skills installed to:
  Kiro: /Users/username/.kiro/skills

Configure AWS MCP server connection? [Y/n]: Y

AWS MCP server configured for:
  [x] Kiro: updated /Users/username/.kiro/settings/mcp.json

You can discover additional skills with 'aws agent-toolkit search-skills --search-query <query>'
```

For more information, see [Getting started with the AWS Agent Toolkit](https://docs.aws.amazon.com/agent-toolkit/latest/userguide/quick-start.html) in the *AWS Agent Toolkit User Guide*.

## Options / Props

| Option | Type | Required | Description |
| --- | --- | --- | --- |
| `--yes` | boolean | no | Skip all interactive prompts and accept defaults: select all detected agents, install default skills, configure the AWS MCP server, and enable automatic skill updates. |
| `--no-auto-update` | boolean | no | Turn off automatic skill updates without prompting. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/configure/agent-toolkit.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/configure/agent-toolkit.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are listed in the Options / Props table; the source lists them as prose, not as a table.
- This command configures the AWS MCP Server for AI coding agents; the protocol is covered by `mcp-spec`, and the Agent Skills (`SKILL.md`) the agents load by `anthropic-claude-code-extend`, `openai-codex` and `opencode-usage`.

## Related

- [cli-high-level-commands](./README.md)
- [configure-add-model](./configure-add-model.md)
- [configure-export-credentials](./configure-export-credentials.md)
- [configure-get](./configure-get.md)
- [configure-import](./configure-import.md)
- [configure-list](./configure-list.md)
- [configure-list-profiles](./configure-list-profiles.md)
- [configure-mfa-login](./configure-mfa-login.md)
- [configure-set](./configure-set.md)
- [configure-sso](./configure-sso.md)
- [configure-sso-session](./configure-sso-session.md)
