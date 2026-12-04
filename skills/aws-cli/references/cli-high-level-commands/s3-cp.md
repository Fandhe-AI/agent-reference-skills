---
source: https://docs.aws.amazon.com/cli/latest/reference/s3/cp.html
---

# cp

## Signature / Usage

### Description

Copies a local file or S3 object to another location locally or in S3.

### Synopsis

```
  cp
<LocalPath> <S3Uri> or <S3Uri> <LocalPath> or <S3Uri> <S3Uri>
[--dryrun]
[--quiet]
[--include <value>]
[--exclude <value>]
[--acl <value>]
[--follow-symlinks | --no-follow-symlinks]
[--no-guess-mime-type]
[--sse <value>]
[--sse-c <value>]
[--sse-c-key <value>]
[--sse-kms-key-id <value>]
[--sse-c-copy-source <value>]
[--sse-c-copy-source-key <value>]
[--storage-class <value>]
[--tags <key> <value>]
[--grants <value> [<value>...]]
[--website-redirect <value>]
[--content-type <value>]
[--cache-control <value>]
[--content-disposition <value>]
[--content-encoding <value>]
[--content-language <value>]
[--expires <value>]
[--source-region <value>]
[--only-show-errors]
[--no-progress]
[--progress-frequency <value>]
[--progress-multiline]
[--page-size <value>]
[--ignore-glacier-warnings]
[--force-glacier-transfer]
[--request-payer <value>]
[--checksum-mode <value>]
[--checksum-algorithm <value>]
[--metadata <value>]
[--copy-props <value>]
[--metadata-directive <value>]
[--expected-size <value>]
[--recursive]
[--case-conflict <value>]
[--no-overwrite]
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

**Example 1: To copy a local file to S3**

The following `cp` example copies a single file to a specified
bucket and key.

```bash
aws s3 cp test.txt s3://amzn-s3-demo-bucket/test2.txt
```

Output:

```
upload: test.txt to s3://amzn-s3-demo-bucket/test2.txt
```

**Example 2: To copy a local file to S3 with an expiration date**

Adapted (not in the official docs): `--expires` sets the cache `Expires` metadata of the object (the time after which it is no longer cacheable); it does not delete the object or revoke access. Deleting objects on a schedule needs an S3 Lifecycle configuration.

The following `cp` example copies a single file to a specified
bucket and key whose cache `Expires` metadata is set to the specified ISO 8601 timestamp.

```bash
aws s3 cp test.txt s3://amzn-s3-demo-bucket/test2.txt \
    --expires 2014-10-01T20:30:00Z
```

Output:

```
upload: test.txt to s3://amzn-s3-demo-bucket/test2.txt
```

**Example 3: To copy a file from S3 to S3**

The following `cp` example copies a single S3 object to a specified bucket and key.

```bash
aws s3 cp s3://amzn-s3-demo-bucket/test.txt s3://amzn-s3-demo-bucket/test2.txt
```

Output:

```
copy: s3://amzn-s3-demo-bucket/test.txt to s3://amzn-s3-demo-bucket/test2.txt
```

**Example 4: To copy an S3 object to a local file**

The following `cp` example copies a single object to a specified file locally.

```bash
aws s3 cp s3://amzn-s3-demo-bucket/test.txt test2.txt
```

Output:

```
download: s3://amzn-s3-demo-bucket/test.txt to test2.txt
```

**Example 5: To copy an S3 object from one bucket to another**

The following `cp` example copies a single object to a specified bucket while retaining its original name.

```bash
aws s3 cp s3://amzn-s3-demo-bucket/test.txt s3://amzn-s3-demo-bucket2/
```

Output:

```
copy: s3://amzn-s3-demo-bucket/test.txt to s3://amzn-s3-demo-bucket2/test.txt
```

**Example 6: To recursively copy S3 objects to a local directory**

The following `cp` example recursively copies all objects under a specified prefix and bucket to a specified
directory when passed with the parameter `--recursive`.  In this example, the bucket `amzn-s3-demo-bucket` has the objects
`test1.txt` and `test2.txt`.

```bash
aws s3 cp s3://amzn-s3-demo-bucket . \
    --recursive
```

Output:

```
download: s3://amzn-s3-demo-bucket/test1.txt to test1.txt
download: s3://amzn-s3-demo-bucket/test2.txt to test2.txt
```

**Example 7: To recursively copy local files to S3**

The following `cp` example recursively copies all files under a specified directory to a specified bucket and prefix
when passed with the parameter `--recursive`, while excluding some files by using an `--exclude` parameter.  In
this example, the directory `myDir` has the files `test1.txt` and `test2.jpg`.

```bash
aws s3 cp myDir s3://amzn-s3-demo-bucket/ \
    --recursive \
    --exclude "*.jpg"
```

Output:

```
upload: myDir/test1.txt to s3://amzn-s3-demo-bucket/test1.txt
```

**Example 8: To recursively copy S3 objects to another bucket**

The following `cp` example recursively copies all objects under a specified bucket to another bucket when passed with
the parameter `--recursive`, while excluding some objects by using an `--exclude` parameter.  In this example,
the bucket `amzn-s3-demo-bucket` has the objects `test1.txt` and `another/test1.txt`.

```bash
aws s3 cp s3://amzn-s3-demo-bucket/ s3://amzn-s3-demo-bucket2/ \
    --recursive \
    --exclude "another/*"
```

Output:

```
copy: s3://amzn-s3-demo-bucket/test1.txt to s3://amzn-s3-demo-bucket2/test1.txt
```

You can combine `--exclude` and `--include` options to copy only objects that match a pattern, excluding all others.

```bash
aws s3 cp s3://amzn-s3-demo-bucket/logs/ s3://amzn-s3-demo-bucket2/logs/ \
    --recursive \
    --exclude "*" \
    --include "*.log"
```

Output:

```
copy: s3://amzn-s3-demo-bucket/logs/test/test.log to s3://amzn-s3-demo-bucket2/logs/test/test.log
copy: s3://amzn-s3-demo-bucket/logs/test3.log to s3://amzn-s3-demo-bucket2/logs/test3.log
```

**Example 9: To set the Access Control List (ACL) while copying an S3 object**

The following `cp` example copies a single object to a specified bucket and key while setting the ACL to
`public-read-write`.

```bash
aws s3 cp s3://amzn-s3-demo-bucket/test.txt s3://amzn-s3-demo-bucket/test2.txt \
    --acl public-read-write
```

Output:

```
copy: s3://amzn-s3-demo-bucket/test.txt to s3://amzn-s3-demo-bucket/test2.txt
```

Note that if you’re using the `--acl` option, ensure that any associated IAM
policies include the `"s3:PutObjectAcl"` action.

```bash
aws iam get-user-policy \
    --user-name myuser \
    --policy-name mypolicy
```

Output:

```json
{
    "UserName": "myuser",
    "PolicyName": "mypolicy",
    "PolicyDocument": {
        "Version": "2012-10-17",
        "Statement": [
            {
                "Action": [
                    "s3:PutObject",
                    "s3:PutObjectAcl"
                ],
                "Resource": [
                    "arn:aws:s3:::amzn-s3-demo-bucket/*"
                ],
                "Effect": "Allow",
                "Sid": "Stmt1234567891234"
            }
        ]
    }
}
```

**Example 10: To grant permissions for an S3 object**

The following `cp` example uses the `--grants` option to grant read access to all users identified
by URI and full control to a specific user identified by their Canonical ID.

```bash
aws s3 cp file.txt s3://amzn-s3-demo-bucket/ \
    --grants read=uri=http://acs.amazonaws.com/groups/global/AllUsers full=id=79a59df900b949e55d96a1e698fbacedfd6e09d98eacf8f8d5218e7cd47ef2be
```

Output:

```
upload: file.txt to s3://amzn-s3-demo-bucket/file.txt
```

**Example 11: To upload a local file stream to S3**

The following `cp` example uploads a local file stream from standard input to a specified bucket and key.

```bash
aws s3 cp - s3://amzn-s3-demo-bucket/stream.txt
```

This command produces no output.

> [!WARNING]
> PowerShell may alter the encoding of or add a CRLF to piped input.

**Example 12: To upload a local file stream that is larger than 50GB to S3**

The following `cp` example uploads a 51GB local file stream from standard input to a specified bucket and key.  The `--expected-size` option must be provided, or the upload may fail when it reaches the default part limit of 10,000.

```bash
aws s3 cp - s3://amzn-s3-demo-bucket/stream.txt \
    --expected-size 54760833024
```

This command produces no output.

**Example 13: To download an S3 object as a local file stream**

The following `cp` example downloads an S3 object locally as a stream to standard output. Downloading as a stream is not currently compatible with the `--recursive` parameter.

```bash
aws s3 cp s3://amzn-s3-demo-bucket/stream.txt -
```

> [!WARNING]
> PowerShell may alter the encoding of or add a CRLF to piped or redirected output.

**Example 14: To upload to an S3 access point**

The following `cp` example uploads a single file (`mydoc.txt`) to the access point (`myaccesspoint`) at the key (`mykey`).

```bash
aws s3 cp mydoc.txt s3://arn:aws:s3:us-west-2:123456789012:accesspoint/myaccesspoint/mykey
```

Output:

```
upload: mydoc.txt to s3://arn:aws:s3:us-west-2:123456789012:accesspoint/myaccesspoint/mykey
```

**Example 15: To download from an S3 access point**

The following `cp` example downloads a single object (`mykey`) from the access point (`myaccesspoint`) to the local file (`mydoc.txt`).

```bash
aws s3 cp s3://arn:aws:s3:us-west-2:123456789012:accesspoint/myaccesspoint/mykey mydoc.txt
```

Output:

```
download: s3://arn:aws:s3:us-west-2:123456789012:accesspoint/myaccesspoint/mykey to mydoc.txt
```

**Example 16: To upload a file with tags**

The following `cp` example uploads a single file (`mydoc.txt`) to a specified bucket and key while setting two tags on the object. Specify `--tags` once per tag, separating the key and value with a space. Tags are supported only when transferring from a local path to S3.

```bash
aws s3 cp mydoc.txt s3://amzn-s3-demo-bucket/mydoc.txt \
    --tags key1 value1 \
    --tags key2 value2
```

Output:

```
upload: mydoc.txt to s3://amzn-s3-demo-bucket/mydoc.txt
```

For more information, see [Using high-level (s3) commands in the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-services-s3-commands.html#using-s3-commands-managing-objects-copy) in the *AWS CLI User Guide*.

## Options / Props

### Options

| Option | Type | Description |
| --- | --- | --- |
| `paths` | string |  |
| `--dryrun` | boolean | Displays the operations that would be performed using the specified command without actually running them. |
| `--quiet` | boolean | Does not display the operations performed from the specified command. |
| `--include` | string | Don’t exclude files or objects in the command that match the specified pattern. See [Use of Exclude and Include Filters](http://docs.aws.amazon.com/cli/latest/reference/s3/index.html#use-of-exclude-and-include-filters) for details. |
| `--exclude` | string | Exclude all files or objects from the command that matches the specified pattern. |
| `--acl` | string | Sets the ACL for the object when the command is performed. If you use this parameter you must have the “s3:PutObjectAcl” permission included in the list of actions for your IAM policy. Only accepts values of `private`, `public-read`, `public-read-write`, `authenticated-read`, `aws-exec-read`, `bucket-owner-read`, `bucket-owner-full-control` and `log-delivery-write`. See [Canned ACL](http://docs.aws.amazon.com/AmazonS3/latest/dev/acl-overview.html#canned-acl) for details |
| `--follow-symlinks` \| `--no-follow-symlinks` | boolean | Symbolic links are followed when uploading to S3 from the local filesystem. Note that S3 does not support symbolic links, so the contents of the link target are uploaded under the name of the link. When downloading from S3, `--no-follow-symlinks` skips any object whose destination is a symbolic link, or is located under one, starting at the destination you specified. Symbolic links in the path leading up to that destination are still followed. When neither `--follow-symlinks` nor `--no-follow-symlinks` is specified, the default is to follow symlinks. |
| `--no-guess-mime-type` | boolean | Do not try to guess the mime type for uploaded files. By default the mime type of a file is guessed when it is uploaded. |
| `--sse` | string | Specifies server-side encryption of the object in S3. Valid values are `AES256` and `aws:kms`. If the parameter is specified but no value is provided, `AES256` is used. |
| `--sse-c` | string | Specifies server-side encryption using customer provided keys of the the object in S3. `AES256` is the only valid value. If the parameter is specified but no value is provided, `AES256` is used. If you provide this value, `--sse-c-key` must be specified as well. |
| `--sse-c-key` | blob | The customer-provided encryption key to use to server-side encrypt the object in S3. If you provide this value, `--sse-c` must be specified as well. The key provided should **not** be base64 encoded. |
| `--sse-kms-key-id` | string | The customer-managed AWS Key Management Service (KMS) key ID that should be used to server-side encrypt the object in S3. You should only provide this parameter if you are using a customer managed customer master key (CMK) and not the AWS managed KMS CMK. |
| `--sse-c-copy-source` | string | This parameter should only be specified when copying an S3 object that was encrypted server-side with a customer-provided key. It specifies the algorithm to use when decrypting the source object. `AES256` is the only valid value. If the parameter is specified but no value is provided, `AES256` is used. If you provide this value, `--sse-c-copy-source-key` must be specified as well. |
| `--sse-c-copy-source-key` | blob | This parameter should only be specified when copying an S3 object that was encrypted server-side with a customer-provided key. Specifies the customer-provided encryption key for Amazon S3 to use to decrypt the source object. The encryption key provided must be one that was used when the source object was created. If you provide this value, `--sse-c-copy-source` be specified as well. The key provided should **not** be base64 encoded. |
| `--storage-class` | string | The type of storage to use for the object. Valid choices are: STANDARD \| REDUCED_REDUNDANCY \| STANDARD_IA \| ONEZONE_IA \| INTELLIGENT_TIERING \| GLACIER \| DEEP_ARCHIVE \| GLACIER_IR. Defaults to ‘STANDARD’ |
| `--tags` | string | Tags to set on objects, in the format of `--tags key value`. You can specify this flag multiple times, once for each tag. This parameter is only supported when transferring from a local path to S3. For a `sync`, tags are only set on objects that are transferred. |
| `--grants` | string | (Details below.) |
| `--website-redirect` | string | If the bucket is configured as a website, redirects requests for this object to another object in the same bucket or to an external URL. Amazon S3 stores the value of this header in the object metadata. |
| `--content-type` | string | Specify an explicit content type for this operation. This value overrides any guessed mime types. |
| `--cache-control` | string | Specifies caching behavior along the request/reply chain. |
| `--content-disposition` | string | Specifies presentational information for the object. |
| `--content-encoding` | string | Specifies what content encodings have been applied to the object and thus what decoding mechanisms must be applied to obtain the media-type referenced by the Content-Type header field. |
| `--content-language` | string | The language the content is in. |
| `--expires` | string | The date and time at which the object is no longer cacheable. |
| `--source-region` | string | When transferring objects from an s3 bucket to an s3 bucket, this specifies the region of the source bucket. Note the region specified by `--region` or through configuration of the CLI refers to the region of the destination bucket. If `--source-region` is not specified the region of the source will be the same as the region of the destination bucket. |
| `--only-show-errors` | boolean | Only errors and warnings are displayed. All other output is suppressed. |
| `--no-progress` | boolean | File transfer progress is not displayed. This flag is only applied when the quiet and only-show-errors flags are not provided. |
| `--progress-frequency` | integer | Number of seconds to wait before updating file transfer progress. This flag is only applied when the quiet and only-show-errors flags are not provided. |
| `--progress-multiline` | boolean | Show progress on multiple lines. |
| `--page-size` | integer | The number of results to return in each response to a list operation. The default value is 1000 (the maximum allowed). Using a lower value may help if an operation times out. |
| `--ignore-glacier-warnings` | boolean | Turns off glacier warnings. Warnings about an operation that cannot be performed because it involves copying, downloading, or moving a glacier object will no longer be printed to standard error and will no longer cause the return code of the command to be `2`. |
| `--force-glacier-transfer` | boolean | Forces a transfer request on all Glacier objects in a sync or recursive copy. |
| `--request-payer` | string | Confirms that the requester knows that they will be charged for the request. Bucket owners need not specify this parameter in their requests. Documentation on downloading objects from requester pays buckets can be found at [http://docs.aws.amazon.com/AmazonS3/latest/dev/ObjectsinRequesterPaysBuckets.html](http://docs.aws.amazon.com/AmazonS3/latest/dev/ObjectsinRequesterPaysBuckets.html) |
| `--checksum-mode` | string | To retrieve the checksum, this mode must be enabled. If the object has a checksum, it will be verified. |
| `--checksum-algorithm` | string | Indicates the algorithm used to create the checksum for the object. |
| `--metadata` | map | A map of metadata to store with the objects in S3. This will be applied to every object which is part of this request. In a sync, this means that files which haven’t changed won’t receive the new metadata. key -> (string) (Details below.) |
| `--copy-props` | string | Determines which properties are copied from the source S3 object. This parameter only applies for S3 to S3 copies. Valid values are: (Details below.) |
| `--metadata-directive` | string | Sets the `x-amz-metadata-directive` header for CopyObject operations. It is recommended to use the `--copy-props` parameter instead to control copying of metadata properties. If `--metadata-directive` is set, the `--copy-props` parameter will be disabled and will have no affect on the transfer. |
| `--expected-size` | string | This argument specifies the expected size of a stream in terms of bytes. Note that this argument is needed only when a stream is being uploaded to s3 and the size is larger than 50GB. Failure to include this argument under these conditions may result in a failed upload due to too many parts in upload. |
| `--recursive` | boolean | Command is performed on all files or objects under the specified directory or prefix. |
| `--case-conflict` | string | Configures behavior when attempting to download multiple objects whose keys differ only by case, which can cause undefined behavior on case-insensitive filesystems. This parameter only applies for commands that perform multiple S3 to local downloads. See [Handling case conflicts](https://docs.aws.amazon.com/cli/latest/topic/s3-case-insensitivity.html) for details. Valid values are: (Details below.) |
| `--no-overwrite` | boolean | This flag prevents overwriting of files at the destination. With this flag, only files not present at the destination will be transferred. |

### Option details

#### `--grants`

> Grant specific permissions to individual users or groups. You can supply a list of grants of the form

> ```
> --grants Permission=Grantee_Type=Grantee_ID [Permission=Grantee_Type=Grantee_ID ...]
> ```

> To specify the same permission type for multiple grantees, specify the permission as such as

> ```
> --grants Permission=Grantee_Type=Grantee_ID,Grantee_Type=Grantee_ID,...
> ```

> Each value contains the following elements:

> - `Permission` - Specifies the granted permissions, and can be set to read, readacl, writeacl, or full.
> - `Grantee_Type` - Specifies how the grantee is to be identified, and can be set to uri or id.
> - `Grantee_ID` - Specifies the grantee based on Grantee_Type. The `Grantee_ID` value can be one of:
>   - **uri** - The group’s URI. For more information, see [Who Is a Grantee?](http://docs.aws.amazon.com/AmazonS3/latest/dev/ACLOverview.html#SpecifyingGrantee)
>   - **id** - The account’s canonical ID

> For more information on Amazon S3 access control, see [Access Control](http://docs.aws.amazon.com/AmazonS3/latest/dev/UsingAuthAccess.html)

#### `--metadata`

> value -> (string)

Shorthand Syntax:

```
KeyName1=string,KeyName2=string
```

JSON Syntax:

```json
{"string": "string"
  ...}
```

#### `--copy-props`

> - `none` - Do not copy any of the properties from the source S3 object.
> - `metadata-directive` - Copies the following properties from the source S3 object: `content-type`, `content-language`, `content-encoding`, `content-disposition`, `cache-control`, `--expires`, and `metadata`
> - `default` - The default value. Copies tags and properties covered under the `metadata-directive` value from the source S3 object.
> - `all` - Copies annotations in addition to the tags and properties covered under the `default` value from the source S3 object.

> In order to copy the appropriate properties for multipart copies, some of the options may require additional API calls if a multipart copy is involved. Specifically:

> - `metadata-directive` may require additional `HeadObject` API calls.
> - `default` may require additional `HeadObject`, `GetObjectTagging`, and `PutObjectTagging` API calls.
> - `all` may require the additional API calls covered under the `default` value, as well as `ListObjectAnnotations`, `GetObjectAnnotation`, and `PutObjectAnnotation` API calls. Note this list of API calls may grow in the future in order to ensure multipart copies preserve the exact properties a `CopyObject` API call would preserve.

> If you want to guarantee no additional API calls are made other than than the ones needed to perform the actual copy, set this option to `none`.

#### `--case-conflict`

> - `error` - Raise an error and abort downloads.
> - `warn` - Emit a warning and download the object.
> - `skip` - Skip downloading the object.
> - `ignore` - The default value. Ignore the conflict and download the object.

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/s3/cp.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/s3/cp.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The `--acl` and `--grants` options apply only to buckets with ACLs enabled. With Object Ownership set to Bucket owner enforced (the default for new buckets), ACLs are disabled and these calls fail with `AccessControlListNotSupported`; set permissions with a bucket policy instead (see the aws-s3 skill).
- The `--acl public-read-write` and `--grants read=uri=http://acs.amazonaws.com/groups/global/AllUsers` examples make objects accessible to anyone; they are intentional examples of public access, so avoid them for data that is not meant to be public.
- Adapted from the official docs: Example 2 says the object "expires" at the timestamp; `--expires` only sets the cache `Expires` metadata (see the option table: "no longer cacheable"), and automatic deletion requires an S3 Lifecycle configuration.
- `aws s3` is the AWS CLI's high-level command set for Amazon S3; the S3 API itself is covered by the aws-s3 skill. Cloudflare R2 (cloudflare-storage), Cloud Storage (gcp-storage), and Supabase Storage (supabase) are different services.

## Related

- [cli-high-level-commands](./README.md)
- [s3](./s3.md)
