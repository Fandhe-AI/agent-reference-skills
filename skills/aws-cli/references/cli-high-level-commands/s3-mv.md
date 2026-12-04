---
source: https://docs.aws.amazon.com/cli/latest/reference/s3/mv.html
---

# mv

## Signature / Usage

### Description

Moves a local file or S3 object to another location locally or in S3.
The `mv` command copies the source object or file to the specified
destination and then deletes the source object or file.

> [!WARNING]
> If you are using any type of access point ARNs or access point aliases
> in your S3 URIs, you must take extra care to make sure that your source
> and destination S3 URIs resolve to different underlying buckets. If the
> source and destination buckets are the same, the source file or object
> can be moved onto itself, which can result in accidental deletion of
> your source file or object.
>
> To verify that the source and destination buckets are not the same,
> use the `--validate-same-s3-paths` parameter, or set the environment
> variable `AWS_CLI_S3_MV_VALIDATE_SAME_S3_PATHS` to `true`.

### Synopsis

```
  mv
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
[--recursive]
[--validate-same-s3-paths]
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

**Example 1: To move a local file to the specified bucket**

The following `mv` example moves a single file to a specified bucket and key.

```bash
aws s3 mv test.txt s3://amzn-s3-demo-bucket/test2.txt
```

Output:

```
move: test.txt to s3://amzn-s3-demo-bucket/test2.txt
```

**Example 2: To move an object to the specified bucket and key**

The following `mv` example moves a single S3 object to a specified bucket and key.

```bash
aws s3 mv s3://amzn-s3-demo-bucket/test.txt s3://amzn-s3-demo-bucket/test2.txt
```

Output:

```
move: s3://amzn-s3-demo-bucket/test.txt to s3://amzn-s3-demo-bucket/test2.txt
```

**Example 3: To move an S3 object to the local directory**

The following `mv` example moves a single object to a specified file locally.

```bash
aws s3 mv s3://amzn-s3-demo-bucket/test.txt test2.txt
```

Output:

```
move: s3://amzn-s3-demo-bucket/test.txt to test2.txt
```

**Example 4: To move an object with its original name to the specified bucket**

The following `mv` example moves a single object to a specified bucket while retaining its original name.

```bash
aws s3 mv s3://amzn-s3-demo-bucket/test.txt s3://amzn-s3-demo-bucket2/
```

Output:

```
move: s3://amzn-s3-demo-bucket/test.txt to s3://amzn-s3-demo-bucket2/test.txt
```

**Example 5: To move all objects and prefixes in a bucket to the local directory**

The following `mv` example recursively moves all objects under a specified prefix and bucket to a specified
directory when passed with the parameter `--recursive`.  In this example, the bucket `amzn-s3-demo-bucket` has the objects
`test1.txt` and `test2.txt`.

```bash
aws s3 mv s3://amzn-s3-demo-bucket . \
    --recursive
```

Output:

```
move: s3://amzn-s3-demo-bucket/test1.txt to test1.txt
move: s3://amzn-s3-demo-bucket/test2.txt to test2.txt
```

**Example 6: To move all files in a local directory to a bucket, except \`\`.jpg\`\` files**

The following `mv` example recursively moves all files under a specified directory to a specified bucket and prefix
when passed with the parameter `--recursive`, while excluding some files by using an `--exclude` parameter. In
this example, the directory `myDir` has the files `test1.txt` and `test2.jpg`.

```bash
aws s3 mv myDir s3://amzn-s3-demo-bucket/ \
    --recursive \
    --exclude "*.jpg"
```

Output:

```
move: myDir/test1.txt to s3://amzn-s3-demo-bucket/test1.txt
```

**Example 7: To move all objects in a bucket to another bucket, except objects under a specified prefix**

The following `mv` example recursively moves all objects under a specified bucket to another bucket when passed with
the parameter `--recursive`, while excluding some objects by using an `--exclude` parameter.  In this example,
the bucket `amzn-s3-demo-bucket` has the objects `test1.txt` and `another/test1.txt`.

Adapted (not in the official docs): `--exclude` pattern changed from `"amzn-s3-demo-bucket/another/*"` to `"another/*"`, because filters are matched relative to the source path and the bucket name never matches.

```bash
aws s3 mv s3://amzn-s3-demo-bucket/ s3://amzn-s3-demo-bucket2/ \
    --recursive \
    --exclude "another/*"
```

Output:

```
move: s3://amzn-s3-demo-bucket/test1.txt to s3://amzn-s3-demo-bucket2/test1.txt
```

**Example 8: To move an object to the specified bucket and set the ACL**

The following `mv` example moves a single object to a specified bucket and key while setting the ACL to
`public-read-write`.

```bash
aws s3 mv s3://amzn-s3-demo-bucket/test.txt s3://amzn-s3-demo-bucket/test2.txt \
    --acl public-read-write
```

Output:

```
move: s3://amzn-s3-demo-bucket/test.txt to s3://amzn-s3-demo-bucket/test2.txt
```

**Example 9: To move a local file to the specified bucket and grant permissions**

The following `mv` example uses the `--grants` option to grant read access to all users and full
control to a specific user identified by their email address.

Adapted (not in the official docs): the source grants `full=emailaddress=user@example.com`, which Amazon S3 no longer supports (email address grantees ended 2025-10-01); the grantee is a canonical user ID (the sentence above is kept verbatim and still says email address).

```bash
aws s3 mv file.txt s3://amzn-s3-demo-bucket/ \
    --grants read=uri=http://acs.amazonaws.com/groups/global/AllUsers full=id=79a59df900b949e55d96a1e698fbacedfd6e09d98eacf8f8d5218e7cd47ef2be
```

Output:

```
move: file.txt to s3://amzn-s3-demo-bucket/file.txt
```

**Example 10: To move a file to an S3 access point**

The following `mv` example moves a single file named `mydoc.txt` to the access point named `myaccesspoint` at the key named `mykey`.

```bash
aws s3 mv mydoc.txt s3://arn:aws:s3:us-west-2:123456789012:accesspoint/myaccesspoint/mykey
```

Output:

```
move: mydoc.txt to s3://arn:aws:s3:us-west-2:123456789012:accesspoint/myaccesspoint/mykey
```

**Example 11: To move a file with tags**

The following `mv` example moves a single file (`file.txt`) to a specified bucket and key while setting two tags on the object. Specify `--tags` once per tag, separating the key and value with a space. Tags are supported only when transferring from a local path to S3.

```bash
aws s3 mv file.txt s3://amzn-s3-demo-bucket/file.txt \
    --tags key1 value1 \
    --tags key2 value2
```

Output:

```
move: file.txt to s3://amzn-s3-demo-bucket/file.txt
```

For more information, see [Using high-level (s3) commands in the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-services-s3-commands.html#using-s3-commands-managing-objects-move) in the *AWS CLI User Guide*.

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
| `--recursive` | boolean | Command is performed on all files or objects under the specified directory or prefix. |
| `--validate-same-s3-paths` | boolean | Resolves the source and destination S3 URIs to their underlying buckets and verifies that the file or object is not being moved onto itself. If you are using any type of access point ARNs or access point aliases in your S3 URIs, we strongly recommended using this parameter to help prevent accidental deletions of the source file or object. This parameter resolves the underlying buckets of S3 access point ARNs and aliases, S3 on Outposts access point ARNs, and Multi-Region Access Point ARNs. S3 on Outposts access point aliases are not supported. Instead of using this parameter, you can set the environment variable `AWS_CLI_S3_MV_VALIDATE_SAME_S3_PATHS` to `true`. NOTE: Path validation requires making additional API calls. Future updates to this path-validation mechanism might change which API calls are made. |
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

- Source: https://docs.aws.amazon.com/cli/latest/reference/s3/mv.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/s3/mv.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- Caution: this command deletes the source file or object after copying it; check the target before running it. Run it with `--dryrun` first to see what would happen.
- The `--acl` and `--grants` options apply only to buckets with ACLs enabled. With Object Ownership set to Bucket owner enforced (the default for new buckets), ACLs are disabled and these calls fail with `AccessControlListNotSupported`; set permissions with a bucket policy instead (see the aws-s3 skill).
- The `--acl public-read-write` and `--grants read=uri=http://acs.amazonaws.com/groups/global/AllUsers` examples make objects accessible to anyone; they are intentional examples of public access, so avoid them for data that is not meant to be public.
- Corrected from the official docs: the source's example grants `full=emailaddress=user@example.com` and describes the grantee as identified by their email address; Amazon S3 ended support for email address grantees on 2025-10-01 (see skills/aws-s3/references/api/s3/operations-3.md), so the example command uses `full=id=<canonical user ID>` (the sentence before it is kept verbatim and still says email address) (the placeholder ID is the one used in the `aws s3 cp` example). The `--grants` option description in the source does not mention `emailaddress`.
- Corrected from the official docs: the Example 5 output line `move: myDir/test1.txt to s3://amzn-s3-demo-bucket2/test1.txt` named a bucket other than the command's destination `s3://amzn-s3-demo-bucket/`; it now matches the command.
- Adapted from the official docs: Example 7 uses `--exclude "another/*"` instead of `--exclude "amzn-s3-demo-bucket/another/*"`; filters are matched against paths relative to the source, so the original pattern does not match `another/test1.txt` and that object would also be moved and deleted from the source (same pattern as the `aws s3 cp` and `aws s3 rm` examples).
- `aws s3` is the AWS CLI's high-level command set for Amazon S3; the S3 API itself is covered by the aws-s3 skill. Cloudflare R2 (cloudflare-storage), Cloud Storage (gcp-storage), and Supabase Storage (supabase) are different services.

## Related

- [cli-high-level-commands](./README.md)
- [s3](./s3.md)
