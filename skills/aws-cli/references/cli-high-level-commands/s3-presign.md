---
source: https://docs.aws.amazon.com/cli/latest/reference/s3/presign.html
---

# presign

## Signature / Usage

### Description

Generate a pre-signed URL for an Amazon S3 object. This allows anyone who receives the pre-signed URL to retrieve the S3 object with an HTTP GET request. All presigned URL’s now use sigv4 so the region needs to be configured explicitly. If `--upload-id` and `--part-number` are specified, the pre-signed URL retrieves a single part of a multipart upload instead of the whole object.

### Synopsis

```
  presign
<S3Uri>
[--expires-in <value>]
[--upload-id <value>]
[--part-number <value>]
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

**Example 1: To create a pre-signed URL with the default one hour lifetime that links to an object in an S3 bucket**

The following `presign` example generates a pre-signed URL for a specified bucket and key that is valid for one hour.

```bash
aws s3 presign s3://amzn-s3-demo-bucket/test2.txt
```

Adapted (not in the official docs): the output URL path is corrected from `/key` to `/test2.txt` to match the object key in the command.

Output:

```
https://amzn-s3-demo-bucket.s3.us-west-2.amazonaws.com/test2.txt?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=AKIAEXAMPLE123456789%2F20210621%2Fus-west-2%2Fs3%2Faws4_request&X-Amz-Date=20210621T041609Z&X-Amz-Expires=3600&X-Amz-SignedHeaders=host&X-Amz-Signature=EXAMPLE1234494d5fba3fed607f98018e1dfc62e2529ae96d844123456
```

**Example 2: To create a pre-signed URL with a custom lifetime that links to an object in an S3 bucket**

The following `presign` example generates a pre-signed URL for a specified bucket and key that is valid for one week.

```bash
aws s3 presign s3://amzn-s3-demo-bucket/test2.txt \
    --expires-in 604800
```

Adapted (not in the official docs): the output URL path is corrected from `/key` to `/test2.txt` to match the object key in the command.

Output:

```
https://amzn-s3-demo-bucket.s3.us-west-2.amazonaws.com/test2.txt?X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=AKIAEXAMPLE123456789%2F20210621%2Fus-west-2%2Fs3%2Faws4_request&X-Amz-Date=20210621T041609Z&X-Amz-Expires=604800&X-Amz-SignedHeaders=host&X-Amz-Signature=EXAMPLE1234494d5fba3fed607f98018e1dfc62e2529ae96d844123456
```

For more information, see [Share an Object with Others](https://docs.aws.amazon.com/AmazonS3/latest/dev/ShareObjectPreSignedURL.html) in the *Amazon S3 Developer Guide*.

## Options / Props

### Options

| Option | Type | Description |
| --- | --- | --- |
| `path` | string |  |
| `--expires-in` | integer | Number of seconds until the pre-signed URL expires. Default is 3600 seconds. Maximum is 604800 seconds. |
| `--upload-id` | string | Upload ID of the multipart upload containing the part to retrieve. Must be specified with `--part-number`. When specified, the pre-signed URL is generated for the `GetPart` operation instead of `GetObject`. |
| `--part-number` | integer | Part number of the part to retrieve. This is a positive integer between 1 and 10,000. Must be specified with `--upload-id`. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/s3/presign.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/s3/presign.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- `aws s3` is the AWS CLI's high-level command set for Amazon S3; the S3 API itself is covered by the aws-s3 skill. Cloudflare R2 (cloudflare-storage), Cloud Storage (gcp-storage), and Supabase Storage (supabase) are different services.
- Corrected from the official docs: the example outputs show the URL path `/key`, but the commands presign `test2.txt`; both output URLs use `/test2.txt` here.

## Related

- [cli-high-level-commands](./README.md)
- [s3](./s3.md)
