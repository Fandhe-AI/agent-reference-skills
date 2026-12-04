---
source: https://docs.aws.amazon.com/cli/latest/reference/agent-toolkit/list-available-skills.html
---


# list-available-skills

## Signature / Usage

### Description

Lists skills available in the remote catalog. Use –category-filter to filter by a single category.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/agenttoolkit-2026-04-22/ListSkills)

`list-available-skills` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `skills`

### Synopsis

```
  list-available-skills
[--category-filter <value>]
[--starting-token <value>]
[--page-size <value>]
[--max-items <value>]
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

**Example 1: To list all available skills**

The following `list-available-skills` example lists all skills available in the remote catalog.

```bash
aws agent-toolkit list-available-skills
```

Output:

```json
{
    "skills": [
        {
            "name": "aws-serverless",
            "description": "Build, deploy, and manage serverless applications on AWS.",
            "skillVersion": "v1",
            "categories": [
                "aws-core"
            ]
        },
        {
            "name": "aws-cdk",
            "description": "Author, deploy, and troubleshoot AWS infrastructure using CDK.",
            "skillVersion": "v1",
            "categories": [
                "aws-core"
            ]
        },
        {
            "name": "aws-cleanrooms",
            "description": "Troubleshoot AWS Clean Rooms collaboration issues.",
            "skillVersion": "v1",
            "categories": []
        }
    ]
}
```

For more information, see [Getting started](https://docs.aws.amazon.com/agent-toolkit/latest/userguide/quick-start.html) in the *AWS Agent Toolkit User Guide*.

**Example 2: To list available skills filtered by category**

The following `list-available-skills` example lists only skills in the aws-core category.

```bash
aws agent-toolkit list-available-skills \
    --category-filter aws-core
```

Output:

```json
{
    "skills": [
        {
            "name": "aws-serverless",
            "description": "Build, deploy, and manage serverless applications on AWS.",
            "skillVersion": "v1",
            "categories": [
                "aws-core"
            ]
        },
        {
            "name": "aws-cdk",
            "description": "Author, deploy, and troubleshoot AWS infrastructure using CDK.",
            "skillVersion": "v1",
            "categories": [
                "aws-core"
            ]
        }
    ]
}
```

For more information, see [Getting started](https://docs.aws.amazon.com/agent-toolkit/latest/userguide/quick-start.html) in the *AWS Agent Toolkit User Guide*.

### Output

nextToken -> (string)

skills -> (list)

> Constraints:

> - min: `0`

> (structure)

> > name -> (string) [required]

> > > Constraints:

> > > - min: `1`
> > > - max: `64`

> > description -> (string) [required]

> > > Constraints:

> > > - min: `1`
> > > - max: `1024`

> > skillVersion -> (string) [required]

> > categories -> (list) [required]

> > > (string)

## Options / Props

| Option | Type | Required | Description |
| --- | --- | --- | --- |
| `--category-filter` | string | no | See below. |
| `--starting-token` | string | no | See below. |
| `--page-size` | integer | no | See below. |
| `--max-items` | integer | no | See below. |
| `--cli-input-json` \| `--cli-input-yaml` | string | no | See below. |
| `--generate-cli-skeleton` | string | no | Prints a JSON skeleton to standard output without sending an API request. If provided with no value or the value `input`, prints a sample input JSON that can be used as an argument for `--cli-input-json`. Similarly, if provided `yaml-input` it will print a sample input YAML that can be used with `--cli-input-yaml`. If provided with the value `output`, it validates the command inputs and returns a sample output JSON for that command. The generated JSON skeleton is not stable between versions of the AWS CLI and there are no backwards compatibility guarantees in the JSON skeleton generated. |

### `--category-filter`

> Constraints:

> - min: `1`
> - max: `100`
> - pattern: `[a-zA-Z0-9-_]+`

### `--starting-token`

> A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.

> For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* .

### `--page-size`

> The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.

> For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* .

> Constraints:

> - min: `1`
> - max: `100`

### `--max-items`

> The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.

> For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* .

### `--cli-input-json` / `--cli-input-yaml`

Reads arguments from the JSON string provided. The JSON string follows the format provided by `--generate-cli-skeleton`. If other arguments are provided on the command line, those values will override the JSON-provided values. It is not possible to pass arbitrary binary values using a JSON-provided value as the string will be taken literally. This may not be specified along with `--cli-input-yaml`.

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/agent-toolkit/list-available-skills.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/agent-toolkit/list-available-skills.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are listed in the Options / Props table; the source lists them as prose, not as a table.
- AWS skills installed for AI coding agents are covered here as AWS CLI commands; the Agent Skills (`SKILL.md`) they load are covered by `anthropic-claude-code-extend`, `openai-codex` and `opencode-usage`.

## Related

- [cli-high-level-commands](./README.md)
- [agent-toolkit-add-skill](./agent-toolkit-add-skill.md)
- [agent-toolkit-check-skill-updates](./agent-toolkit-check-skill-updates.md)
- [agent-toolkit-get-skill-file](./agent-toolkit-get-skill-file.md)
- [agent-toolkit-get-skill-metadata](./agent-toolkit-get-skill-metadata.md)
- [agent-toolkit-list-installed-skills](./agent-toolkit-list-installed-skills.md)
- [agent-toolkit-remove-skill](./agent-toolkit-remove-skill.md)
- [agent-toolkit-search-skills](./agent-toolkit-search-skills.md)
- [agent-toolkit-update-skill](./agent-toolkit-update-skill.md)
