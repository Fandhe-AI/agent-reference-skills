---
source: https://docs.aws.amazon.com/cli/latest/reference/cloudtrail/verify-query-results.html
---

# verify-query-results

## Signature / Usage

### Description

> Validates CloudTrail Lake query’s export files.

> This command uses the query export and sign file delivered to you to
> perform the validation.

> The AWS CLI allows you to detect the following types of changes:

> - Modification or deletion of CloudTrail Lake query’s export files.

> To validate export files with the AWS CLI, the following preconditions must
> be met:

> - You must have online connectivity to AWS.
> - You must put the sign file and export file in the specified path prefix
> - You must not rename the delivered export file and sign file
> - For validate export files from S3: (1) You must have read access to the
>   S3 bucket that contains the sign and export file. (2) The digest and log
>   files must not have been moved from the original S3 location where
>   CloudTrail delivered them.

> #### NOTE
> For verify export file from S3, this command requires that the user or
> role executing the command has permission to call GetObject, and
> GetBucketLocation for the bucket that store the export file.

### Synopsis

```
  verify-query-results
[--local-export-path <value>]
[--s3-bucket <value>]
[--s3-prefix <value>]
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

`--local-export-path` (string)
Specifies the local directory of export and sign file, e.g. /local/path/to/export/file/

`--s3-bucket` (string)
Specifies the S3 bucket name that store the query result and sign file This parameter can not coexist with local-export-path.

`--s3-prefix` (string)
Specifies the S3 path of the S3 folder that containexport and sign file, e.g. bucket_name/s3/path/ . This parameter can not coexist with local-export-path. If the files located in s3 bucket root directory, then no need to provide this parameter.

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudtrail/verify-query-results.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/cloudtrail/verify-query-results.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section is omitted because they are the same on every command page.
- The command's own options are kept verbatim under `### Options` in Signature / Usage because the source lists them as prose, not as a table.

## Related

- [cli-service-customizations](./README.md)
- [cloudtrail-validate-logs](./cloudtrail-validate-logs.md)
