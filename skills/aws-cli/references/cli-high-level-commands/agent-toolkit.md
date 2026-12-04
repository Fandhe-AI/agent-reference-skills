---
source: https://docs.aws.amazon.com/cli/latest/reference/agent-toolkit/index.html
---

# agent-toolkit

## Signature / Usage

### Description

The Agent Toolkit for AWS gives AI coding agents the tools, knowledge, and guardrails they need to build, deploy, and manage applications on AWS. It works with the coding agents that developers already use — including Claude Code, Cursor, and Codex — without requiring you to switch tools or learn a new workflow. In the AWS CLI, the Agent Toolkit for AWS provides commands to set up AI coding agents with the AWS MCP and to manage installed AWS skills from the command line. It works with any AI coding agent that the Agent Toolkit detects on your system — including Kiro, Cursor, and Claude Code — and is the recommended setup path when you want to install AWS skills and configure the AWS MCP Server in a single step.

### Options

*None*

### Examples

Snippet taken from https://docs.aws.amazon.com/cli/latest/reference/agent-toolkit/list-available-skills.html

```bash
aws agent-toolkit list-available-skills
```

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/agent-toolkit/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/agent-toolkit/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The command's own options are kept verbatim under `### Options` in Signature / Usage because the source lists them as prose, not as a table.
- The Available Commands list is omitted; the subcommand pages are linked under Related.
- Snippet taken from https://docs.aws.amazon.com/cli/latest/reference/agent-toolkit/list-available-skills.html (retrieved 2026-12-02): a read-only command of the same `aws agent-toolkit` group.
- AWS skills installed for AI coding agents are covered here as AWS CLI commands; the Agent Skills (`SKILL.md`) they load are covered by `anthropic-claude-code-extend`, `openai-codex` and `opencode-usage`.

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
- [agent-toolkit-update-skill](./agent-toolkit-update-skill.md)
