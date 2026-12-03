---
source: https://docs.aws.amazon.com/cli/latest/reference/dlm/create-default-role.html
---

# create-default-role

## Signature / Usage

### Description

Creates the default IAM role  which will be used by Lifecycle service.
If the role does not exist, create-default-role will automatically create it and set its policy. If the role has been already created, create-default-role will not update its policy.

### Synopsis

```
  create-default-role
[--iam-endpoint <value>]
[--resource-type <value>]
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

**To create the required IAM role for Amazon DLM**

The following `create-default-role` example creates the AWSDataLifecycleManagerDefaultRole default role for managing snapshots.

```bash
aws dlm create-default-role \
    --resource-type snapshot
```

This command produces no output.

For more information, see [Default service roles for Amazon Data Lifecycle Manager](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/service-role.html#default-service-roles) in the *Amazon Elastic Compute Cloud User Guide*.

## Options / Props

### Options

| Option | Type | Required | Description |
| --- | --- | --- | --- |
| `--iam-endpoint` | string | no | The IAM endpoint to call for creating the roles. This is optional and should only be specified when a custom endpoint should be called for IAM operations. |
| `--resource-type` | string | no | The resource type for which the role needs to be created. The available options are ‘snapshot’ and ‘image’. This parameter defaults to ‘snapshot’. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/dlm/create-default-role.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/dlm/create-default-role.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are listed in `## Options / Props` as a table; the source lists them as prose, so the text is kept verbatim in the Description column (extra lines joined with `<br>`) and the syntax blocks follow the table.

## Related

- [cli-service-customizations](./README.md)
