---
source: https://docs.aws.amazon.com/cli/latest/reference/agent-toolkit/get-skill-metadata.html
---


# get-skill-metadata

## Signature / Usage

### Description

Retrieves metadata for a skill, including its version, description, categories, and file list. Use –skill-version to get the metadata for a specific version of the skill.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/agenttoolkit-2026-04-22/GetSkill)

### Synopsis

```
  get-skill-metadata
[--skill-version <value>]
--skill-name <value>
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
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

**Example 1: To get metadata for a skill**

The following `get-skill-metadata` example retrieves metadata for the aws-serverless skill, including its version and file list.

```bash
aws agent-toolkit get-skill-metadata \
    --skill-name aws-serverless
```

Output:

```json
{
    "name": "aws-serverless",
    "skillVersion": "v1",
    "description": "Build, deploy, and manage serverless applications on AWS using Lambda, API Gateway, Step Functions, and SAM/CDK.",
    "categories": [
        "aws-core"
    ],
    "files": [
        {
            "path": "SKILL.md"
        },
        {
            "path": "references/architecture.md"
        },
        {
            "path": "references/best-practices.md"
        }
    ]
}
```

For more information, see [Getting started](https://docs.aws.amazon.com/agent-toolkit/latest/userguide/quick-start.html) in the *AWS Agent Toolkit User Guide*.

**Example 2: To get metadata for a specific skill version**

The following `get-skill-metadata` example retrieves metadata for version v1 of the aws-serverless skill.

```bash
aws agent-toolkit get-skill-metadata \
    --skill-name aws-serverless \
    --skill-version v1
```

Output:

```json
{
    "name": "aws-serverless",
    "skillVersion": "v1",
    "description": "Build, deploy, and manage serverless applications on AWS using Lambda, API Gateway, Step Functions, and SAM/CDK.",
    "categories": [
        "aws-core"
    ],
    "files": [
        {
            "path": "SKILL.md"
        },
        {
            "path": "references/architecture.md"
        }
    ]
}
```

For more information, see [Getting started](https://docs.aws.amazon.com/agent-toolkit/latest/userguide/quick-start.html) in the *AWS Agent Toolkit User Guide*.

### Output

name -> (string)

skillVersion -> (string)

description -> (string)

categories -> (list)

> (string)

files -> (list)

> (structure)

> > path -> (string)

## Options / Props

| Option | Type | Required | Description |
| --- | --- | --- | --- |
| `--skill-version` | string | no | See below. |
| `--skill-name` | string | yes | See below. |
| `--cli-input-json` \| `--cli-input-yaml` | string | no | See below. |
| `--generate-cli-skeleton` | string | no | Prints a JSON skeleton to standard output without sending an API request. If provided with no value or the value `input`, prints a sample input JSON that can be used as an argument for `--cli-input-json`. Similarly, if provided `yaml-input` it will print a sample input YAML that can be used with `--cli-input-yaml`. If provided with the value `output`, it validates the command inputs and returns a sample output JSON for that command. The generated JSON skeleton is not stable between versions of the AWS CLI and there are no backwards compatibility guarantees in the JSON skeleton generated. |

### `--skill-version`

> Constraints:

> - pattern: `v[0-9]+`

### `--skill-name`

> Constraints:

> - min: `1`
> - max: `64`
> - pattern: `[a-zA-Z0-9\-]+`

### `--cli-input-json` / `--cli-input-yaml`

Reads arguments from the JSON string provided. The JSON string follows the format provided by `--generate-cli-skeleton`. If other arguments are provided on the command line, those values will override the JSON-provided values. It is not possible to pass arbitrary binary values using a JSON-provided value as the string will be taken literally. This may not be specified along with `--cli-input-yaml`.

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/agent-toolkit/get-skill-metadata.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/agent-toolkit/get-skill-metadata.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are listed in the Options / Props table; the source lists them as prose, not as a table.
- AWS skills installed for AI coding agents are covered here as AWS CLI commands; the Agent Skills (`SKILL.md`) they load are covered by `anthropic-claude-code-extend`, `openai-codex` and `opencode-usage`.

## Related

- [cli-high-level-commands](./README.md)
- [agent-toolkit-add-skill](./agent-toolkit-add-skill.md)
- [agent-toolkit-check-skill-updates](./agent-toolkit-check-skill-updates.md)
- [agent-toolkit-get-skill-file](./agent-toolkit-get-skill-file.md)
- [agent-toolkit-list-available-skills](./agent-toolkit-list-available-skills.md)
- [agent-toolkit-list-installed-skills](./agent-toolkit-list-installed-skills.md)
- [agent-toolkit-remove-skill](./agent-toolkit-remove-skill.md)
- [agent-toolkit-search-skills](./agent-toolkit-search-skills.md)
- [agent-toolkit-update-skill](./agent-toolkit-update-skill.md)
