---
source: https://docs.aws.amazon.com/cli/latest/reference/s3/mb.html
---

# mb

## Signature / Usage

### Description

Creates an S3 bucket. For information about bucket naming restrictions, see [Bucket naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucketnamingrules.html) in the Amazon S3 User Guide.

### Synopsis

```
  mb
<S3Uri>
[--tags <key> <value>]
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

`--tags` (string)
This flag specifies tags to be added to the bucket in the format of `--tags key value`. You can specify this flag multiple times, once for each tag.

### Examples

**Example 1: To create a bucket**

The following `mb` example creates a bucket.  In this example, the user makes the bucket `amzn-s3-demo-bucket`.  The bucket is
created in the region specified in the user’s configuration file.

```bash
aws s3 mb s3://amzn-s3-demo-bucket
```

Output:

```
make_bucket: s3://amzn-s3-demo-bucket
```

**Example 2: To create a bucket in the specified region**

The following `mb` example creates a bucket in a region specified by the `--region` parameter.  In this example, the
user makes the bucket `amzn-s3-demo-bucket` in the region `us-west-2`.

```bash
aws s3 mb s3://amzn-s3-demo-bucket \
    --region us-west-2
```

Output:

```
make_bucket: s3://amzn-s3-demo-bucket
```

**Example 3: To create a bucket with specified tags**

The following `mb` example creates a bucket with specified tags using the `--tags` parameter. In this example, the
user makes the bucket `amzn-s3-demo-bucket` with two tags with keys `Key1` and `Key2`, respectively.

```bash
aws s3 mb s3://amzn-s3-demo-bucket \
    --tags Key1 Value1 \
    --tags Key2 Value2
```

Output:

```
make_bucket: s3://amzn-s3-demo-bucket
```

For more information, see [Using high-level (s3) commands in the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-services-s3-commands.html#using-s3-commands-managing-buckets-creating) in the *AWS CLI User Guide*.

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/s3/mb.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/s3/mb.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are kept verbatim under `### Options` in Signature / Usage because the source lists them as prose, not as a table.
- `aws s3` is the AWS CLI's high-level command set for Amazon S3; the S3 API itself is covered by the aws-s3 skill. Cloudflare R2 (cloudflare-storage), Cloud Storage (gcp-storage), and Supabase Storage (supabase) are different services.

## Related

- [cli-high-level-commands](./README.md)
- [s3](./s3.md)
