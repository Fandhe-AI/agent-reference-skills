---
source: https://docs.aws.amazon.com/cli/latest/reference/dsql/generate-db-connect-auth-token.html
---

# generate-db-connect-auth-token

## Signature / Usage

### Description

Generates an authorization token used to connect to a DSQL database with IAM credentials.

### Synopsis

```
  generate-db-connect-auth-token
--hostname <value>
[--expires-in <value>]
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

**To generate an IAM authentication token**

The following `generate-db-connect-auth-token` example generates IAM authentication token to connect to a database.

```bash
aws dsql generate-db-connect-auth-token \
    --hostname abc0def1baz2quux3quuux4.dsql.us-west-2.on.aws \
    --region us-west-2 \
    --expires-in 3600
```

Output:

```
'abc0def1baz2quux3quuux4.dsql.us-west-2.on.aws/?Action=DbConnect&X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=access_key%2F20241107%2Fus-east-1%2Fdsql%2Faws4_request&X-Amz-Date=20241107T173933Z&X-Amz-Expires=3600&X-Amz-SignedHeaders=host&X-Amz-Signature=b53dae15763139d6a5af5e318b117ff6e66c5ee859b14d44697d159cbe996077'
```

For more information, see [Generating an authentication token in Amazon Aurora DSQL](https://docs.aws.amazon.com/aurora-dsql/latest/userguide/SECTION_authentication-token.html) in the *Amazon Aurora DSQL User Guide*.

## Options / Props

### Options

| Option | Type | Required | Description |
| --- | --- | --- | --- |
| `--hostname` | string | yes | Cluster endpoint e.g. [http://test.example.com](http://test.example.com) |
| `--expires-in` | integer | no | Token expiry duration in seconds e.g. 3600. Default is 900 seconds. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/dsql/generate-db-connect-auth-token.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/dsql/generate-db-connect-auth-token.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are listed in `## Options / Props` as a table; the source lists them as prose, so the text is kept verbatim in the Description column (extra lines joined with `<br>`) and the syntax blocks follow the table.

## Related

- [cli-service-customizations](./README.md)
- [dsql-generate-db-connect-admin-auth-token](./dsql-generate-db-connect-admin-auth-token.md)
