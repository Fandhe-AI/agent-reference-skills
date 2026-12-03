---
source: https://docs.aws.amazon.com/cli/latest/reference/codeartifact/login.html
---

# login

## Signature / Usage

### Description

Sets up the idiomatic tool for your package format to use your CodeArtifact repository. Your login information is valid for up to 12 hours after which you must login again.

### Synopsis

```
  login
--tool <value>
--domain <value>
[--domain-owner <value>]
[--namespace <value>]
[--duration-seconds <value>]
--repository <value>
[--endpoint-type <value>]
[--dry-run]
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

**To configure authentication to your repository with the login command**

The following `login` example configures the npm package manager with a repository named test-repo in a domain named test-domain.

```bash
aws codeartifact login \
    --domain test-domain \
    --repository test-repo \
    --tool npm
```

Output:

```
Successfully configured npm to use AWS CodeArtifact repository https://test-domain-111122223333.d.codeartifact.us-west-2.amazonaws.com/npm/test-repo/
Login expires in 12 hours at 2020-11-12 01:53:16-05:00
```

For more information, see [Getting started with the AWS CLI](https://docs.aws.amazon.com/codeartifact/latest/ug/getting-started-cli.html) in the *AWS CodeArtifact User Guide*.

## Options / Props

### Options

| Option | Type | Required | Description |
| --- | --- | --- | --- |
| `--tool` | string | yes | The tool you want to connect with your repository |
| `--domain` | string | yes | Your CodeArtifact domain name |
| `--domain-owner` | string | no | The AWS account ID that owns your CodeArtifact domain |
| `--namespace` | string | no | Associates a namespace with your repository tool |
| `--duration-seconds` | integer | no | The time, in seconds, that the login information is valid |
| `--repository` | string | yes | Your CodeArtifact repository name |
| `--endpoint-type` | string | no | The type of endpoint you want the tool to interact with |
| `--dry-run` | boolean | no | Only print the commands that would be executed to connect your tool with your repository without making any changes to your configuration. Note that this prints the unredacted auth token as part of the output |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/codeartifact/login.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/codeartifact/login.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are listed in `## Options / Props` as a table; the source lists them as prose, so the text is kept verbatim in the Description column (extra lines joined with `<br>`) and the syntax blocks follow the table.

## Related

- [cli-service-customizations](./README.md)
