---
source: https://docs.aws.amazon.com/cli/latest/reference/s3/rb.html
---

# rb

## Signature / Usage

### Description

Deletes an empty S3 bucket. A bucket must be completely empty of objects and versioned objects before it can be deleted. However, the `--force` parameter can be used to delete the non-versioned objects in the bucket before the bucket is deleted.

### Synopsis

```
  rb
<S3Uri>
[--force]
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

`path` (string)

`--force` (boolean)
Deletes all objects in the bucket including the bucket itself. Note that versioned objects will not be deleted in this process which would cause the bucket deletion to fail because the bucket would not be empty. To delete versioned objects use the `s3api delete-object` command with the `--version-id` parameter.

### Examples

**Example 1: To delete a bucket**

The following `rb` example removes a bucket.  In this example, the user’s bucket is `amzn-s3-demo-bucket`.  Note that the bucket must be empty in order to remove it.

```bash
aws s3 rb s3://amzn-s3-demo-bucket
```

Output:

```
remove_bucket: amzn-s3-demo-bucket
```

**Example 2: To force delete a bucket**

The following `rb` example uses the `--force` parameter to first remove all of the objects in the bucket and then
remove the bucket itself.  In this example, the user’s bucket is `amzn-s3-demo-bucket` and the objects in `amzn-s3-demo-bucket` are
`test1.txt` and `test2.txt`.

```bash
aws s3 rb s3://amzn-s3-demo-bucket \
    --force
```

Output:

```
delete: s3://amzn-s3-demo-bucket/test1.txt
delete: s3://amzn-s3-demo-bucket/test2.txt
remove_bucket: amzn-s3-demo-bucket
```

For more information, see [Using high-level (s3) commands in the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-services-s3-commands.html#using-s3-commands-delete-buckets) in the *AWS CLI User Guide*.

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/s3/rb.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/s3/rb.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are kept verbatim under `### Options` in Signature / Usage because the source lists them as prose, not as a table.
- Caution: this command deletes the bucket, and with `--force` it first deletes every non-versioned object in it; check the target before running it.
- `aws s3` is the AWS CLI's high-level command set for Amazon S3; the S3 API itself is covered by the aws-s3 skill. Cloudflare R2 (cloudflare-storage), Cloud Storage (gcp-storage), and Supabase Storage (supabase) are different services.

## Related

- [cli-high-level-commands](./README.md)
- [s3](./s3.md)
