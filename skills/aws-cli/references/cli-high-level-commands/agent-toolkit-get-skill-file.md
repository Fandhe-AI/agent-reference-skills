---
source: https://docs.aws.amazon.com/cli/latest/reference/agent-toolkit/get-skill-file.html
---


# get-skill-file

## Signature / Usage

### Description

Retrieve the contents of a single file from a skill. Use `aws agent-toolkit get-skill-metadata` to discover available file names for each skill. By default the latest version is retrieved, use `--skill-version` for a specific skill version.

### Synopsis

```
  get-skill-file
--skill-name <value>
--file-path <value>
[--skill-version <value>]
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

**Example 1: To fetch a file from a skill**

The following `get-skill-file` example retrieves the SKILL.md file from the aws-serverless skill.

```bash
aws agent-toolkit get-skill-file \
    --skill-name aws-serverless \
    --file-path SKILL.md
```

Output:

```
# AWS Serverless

Build, deploy, and manage serverless applications on AWS using Lambda,
API Gateway, Step Functions, EventBridge, and SAM/CDK.

## When to use this skill
...
```

For more information, see [Getting started](https://docs.aws.amazon.com/agent-toolkit/latest/userguide/quick-start.html) in the *AWS Agent Toolkit User Guide*.

**Example 2: To fetch a specific version of a skill file**

The following `get-skill-file` example retrieves a reference file from a specific version of the aws-serverless skill.

```bash
aws agent-toolkit get-skill-file \
    --skill-name aws-serverless \
    --file-path references/architecture.md \
    --skill-version v1
```

Output:

```
# Architecture Reference

## Lambda Function Patterns
...
```

For more information, see [Getting started](https://docs.aws.amazon.com/agent-toolkit/latest/userguide/quick-start.html) in the *AWS Agent Toolkit User Guide*.

## Options / Props

| Option | Type | Required | Description |
| --- | --- | --- | --- |
| `--skill-name` | string | yes | The name of the skill. |
| `--file-path` | string | yes | The file to fetch (such as SKILL.md, references/architecture.md). |
| `--skill-version` | string | no | Skill version to retrieve (such as `v1`). Defaults to latest. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/agent-toolkit/get-skill-file.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/agent-toolkit/get-skill-file.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are listed in the Options / Props table; the source lists them as prose, not as a table.
- AWS skills installed for AI coding agents are covered here as AWS CLI commands; the Agent Skills (`SKILL.md`) they load are covered by `anthropic-claude-code-extend`, `openai-codex` and `opencode-usage`.

## Related

- [cli-high-level-commands](./README.md)
- [agent-toolkit-add-skill](./agent-toolkit-add-skill.md)
- [agent-toolkit-check-skill-updates](./agent-toolkit-check-skill-updates.md)
- [agent-toolkit-get-skill-metadata](./agent-toolkit-get-skill-metadata.md)
- [agent-toolkit-list-available-skills](./agent-toolkit-list-available-skills.md)
- [agent-toolkit-list-installed-skills](./agent-toolkit-list-installed-skills.md)
- [agent-toolkit-remove-skill](./agent-toolkit-remove-skill.md)
- [agent-toolkit-search-skills](./agent-toolkit-search-skills.md)
- [agent-toolkit-update-skill](./agent-toolkit-update-skill.md)
