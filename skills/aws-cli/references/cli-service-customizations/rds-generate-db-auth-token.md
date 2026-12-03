---
source: https://docs.aws.amazon.com/cli/latest/reference/rds/generate-db-auth-token.html
---

# generate-db-auth-token

## Signature / Usage

### Description

Generates an auth token used to connect to a db with IAM credentials.

### Synopsis

```
  generate-db-auth-token
--hostname <value>
--port <value>
--username <value>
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

### Options

`--hostname` (string) [required]
The hostname of the database to connect to.

`--port` (integer) [required]
The port number the database is listening on.

`--username` (string) [required]
The username to log in as.

### Examples

**To generate an IAM authentication token**

The following `generate-db-auth-token` example generates IAM authentication token to connect to a database.

```bash
aws rds generate-db-auth-token \
    --hostname mydb.123456789012.us-west-2.rds.amazonaws.com \
    --port 3306 \
    --region us-west-2 \
    --username db_user
```

Output:

```
mydb.123456789012.us-west-2.rds.amazonaws.com:3306/?Action=connect&DBUser=db_user&X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=AKIAIEXAMPLE%2Fus-east-1%2Frds-db%2Faws4_request&X-Amz-Date=20210123T011543Z&X-Amz-Expires=900&X-Amz-SignedHeaders=host&X-Amz-Signature=88987EXAMPLE1EXAMPLE2EXAMPLE3EXAMPLE4EXAMPLE5EXAMPLE6
```

For more information, see [Connecting to your DB instance using IAM authentication](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.IAMDBAuth.Connecting.html) in the *Amazon RDS User Guide* and [Connecting to your DB cluster using IAM authentication](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/UsingWithRDS.IAMDBAuth.Connecting.html) in the *Amazon Aurora User Guide*.

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/rds/generate-db-auth-token.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/rds/generate-db-auth-token.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are kept verbatim under `### Options` in Signature / Usage because the source lists them as prose, not as a table.

## Related

- [cli-service-customizations](./README.md)
- [rds-add-option-to-option-group](./rds-add-option-to-option-group.md)
