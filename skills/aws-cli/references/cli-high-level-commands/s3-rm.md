---
source: https://docs.aws.amazon.com/cli/latest/reference/s3/rm.html
---

# rm

## Signature / Usage

### Description

Deletes an S3 object.

### Synopsis

```
  rm
<S3Uri>
[--dryrun]
[--quiet]
[--recursive]
[--request-payer <value>]
[--include <value>]
[--exclude <value>]
[--only-show-errors]
[--page-size <value>]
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

`paths` (string)

`--dryrun` (boolean)
Displays the operations that would be performed using the specified command without actually running them.

`--quiet` (boolean)
Does not display the operations performed from the specified command.

`--recursive` (boolean)
Command is performed on all files or objects under the specified directory or prefix.

`--request-payer` (string)
Confirms that the requester knows that they will be charged for the request. Bucket owners need not specify this parameter in their requests. Documentation on downloading objects from requester pays buckets can be found at [http://docs.aws.amazon.com/AmazonS3/latest/dev/ObjectsinRequesterPaysBuckets.html](http://docs.aws.amazon.com/AmazonS3/latest/dev/ObjectsinRequesterPaysBuckets.html)

`--include` (string)
Don’t exclude files or objects in the command that match the specified pattern. See [Use of Exclude and Include Filters](http://docs.aws.amazon.com/cli/latest/reference/s3/index.html#use-of-exclude-and-include-filters) for details.

`--exclude` (string)
Exclude all files or objects from the command that matches the specified pattern.

`--only-show-errors` (boolean)
Only errors and warnings are displayed. All other output is suppressed.

`--page-size` (integer)
The number of results to return in each response to a list operation. The default value is 1000 (the maximum allowed). Using a lower value may help if an operation times out.

### Examples

**Example 1: To delete an S3 object**

The following `rm` example deletes a single S3 object.

```bash
aws s3 rm s3://amzn-s3-demo-bucket/test2.txt
```

Output:

```
delete: s3://amzn-s3-demo-bucket/test2.txt
```

**Example 2: To delete all contents in a bucket**

The following `rm` example recursively deletes all objects under a specified bucket and prefix when passed with the
parameter `--recursive`.  In this example, the bucket `amzn-s3-demo-bucket` contains the objects `test1.txt` and
`test2.txt`.

```bash
aws s3 rm s3://amzn-s3-demo-bucket \
    --recursive
```

Output:

```
delete: s3://amzn-s3-demo-bucket/test1.txt
delete: s3://amzn-s3-demo-bucket/test2.txt
```

**Example 3: To delete all contents in a bucket, except \`\`.jpg\`\` files**

The following `rm` example recursively deletes all objects under a specified bucket and prefix when passed with the
parameter `--recursive` while excluding some objects by using an `--exclude` parameter.  In this example, the bucket
`amzn-s3-demo-bucket` has the objects `test1.txt` and `test2.jpg`.

```bash
aws s3 rm s3://amzn-s3-demo-bucket/ \
    --recursive \
    --exclude "*.jpg"
```

Output:

```
delete: s3://amzn-s3-demo-bucket/test1.txt
```

**Example 4: To delete all contents in a bucket, except objects under the specified prefix**

The following `rm` example recursively deletes all objects under a specified bucket and prefix when passed with the
parameter `--recursive` while excluding all objects under a particular prefix by using an `--exclude` parameter.  In
this example, the bucket `amzn-s3-demo-bucket` has the objects `test1.txt` and `another/test.txt`.

```bash
aws s3 rm s3://amzn-s3-demo-bucket/ \
    --recursive \
    --exclude "another/*"
```

Output:

```
delete: s3://amzn-s3-demo-bucket/test1.txt
```

**Example 5: To delete an object from an S3 access point**

The following `rm` example deletes a single object (`mykey`) from the access point (`myaccesspoint`).

```bash
aws s3 rm s3://arn:aws:s3:us-west-2:123456789012:accesspoint/myaccesspoint/mykey
```

Output:

```
delete: s3://arn:aws:s3:us-west-2:123456789012:accesspoint/myaccesspoint/mykey
```

For more information, see [Using high-level (s3) commands in the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-services-s3-commands.html#using-s3-commands-delete-objects) in the *AWS CLI User Guide*.

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/s3/rm.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/s3/rm.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are kept verbatim under `### Options` in Signature / Usage because the source lists them as prose, not as a table.
- Caution: this command deletes S3 objects, and with `--recursive` it deletes everything under the given prefix; check the target before running it. Run it with `--dryrun` first to see what would happen.
- `aws s3` is the AWS CLI's high-level command set for Amazon S3; the S3 API itself is covered by the aws-s3 skill. Cloudflare R2 (cloudflare-storage), Cloud Storage (gcp-storage), and Supabase Storage (supabase) are different services.

## Related

- [cli-high-level-commands](./README.md)
- [s3](./s3.md)
