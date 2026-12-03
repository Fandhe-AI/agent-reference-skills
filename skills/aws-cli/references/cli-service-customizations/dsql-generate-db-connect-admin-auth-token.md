---
source: https://docs.aws.amazon.com/cli/latest/reference/dsql/generate-db-connect-admin-auth-token.html
---

# generate-db-connect-admin-auth-token

## Signature / Usage

### Description

Generates an Admin authorization token used to connect to a DSQL database with IAM credentials.

### Synopsis

```
  generate-db-connect-admin-auth-token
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

## Options / Props

### Options

| Option | Type | Required | Description |
| --- | --- | --- | --- |
| `--hostname` | string | yes | Cluster endpoint e.g. [http://test.example.com](http://test.example.com) |
| `--expires-in` | integer | no | Token expiry duration in seconds e.g. 3600. Default is 900 seconds. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/dsql/generate-db-connect-admin-auth-token.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/dsql/generate-db-connect-admin-auth-token.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section is omitted because they are the same on every command page.
- The command's own options are listed in `## Options / Props` as a table; the source lists them as prose, so the text is kept verbatim in the Description column (extra lines joined with `<br>`) and the syntax blocks follow the table.

## Related

- [cli-service-customizations](./README.md)
- [dsql-generate-db-connect-auth-token](./dsql-generate-db-connect-auth-token.md)
