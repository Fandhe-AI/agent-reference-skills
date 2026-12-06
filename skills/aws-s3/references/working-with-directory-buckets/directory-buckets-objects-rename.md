---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-objects-rename.html
---

# Renaming objects in directory buckets

## Signature / Usage

Using the `RenameObject` operation, you can atomically rename an existing object in a directory bucket that uses the S3 Express One Zone storage class, without any data movement. You can rename an object by specifying the existing object’s name as the source and the new name of the object as the destination within the same directory bucket. The `RenameObject` API operation will not succeed on objects that end with the slash (`/`) delimiter character. For more information, see [Naming Amazon S3 objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-keys.html).

The `RenameObject` operation is typically completed in milliseconds regardless of the size of the object. This capability accelerates applications like log file management, media processing, and data analytics. Additionally, `RenameObject` preserves all object metadata properties, including the storage class, encryption type, creation date, last modified date, and checksum properties.

> [!NOTE]
> `RenameObject` is only supported for objects stored in the S3 Express One Zone storage class.

To grant access to the `RenameObject` operation, we recommend that you use the `CreateSession` operation for session-based authorization. Specifically, you grant the `s3express:CreateSession` permission to the directory bucket in a bucket policy or an identity-based policy. Then, you make the `CreateSession` API call on the directory bucket to obtain a session token. With the session token in your request header, you can make API requests to this operation. After the session token expires, you make another `CreateSession` API call to generate a new session token for use. The AWS CLI and AWS SDKs will create and manage your session including refreshing the session token automatically to avoid service interruptions when a session expires. For more information about authorization, see [`CreateSession`](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateSession.html) in the *Amazon S3 API Reference*. To learn more about Zonal endpoint API operations, see [Authorizing Zonal endpoint API operations with `CreateSession`](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-create-session.html).

If you don't want to overwrite an existing object, you can add the `If-None-Match` conditional header with the value `‘*’` in the `RenameObject` request. Amazon S3 returns a `412 Precondition Failed` error if the object name already exists. For more information, see [`RenameObject`](https://docs.aws.amazon.com/AmazonS3/latest/API/API_RenameObject.html) in the *Amazon S3 API Reference*.

`RenameObject` is a Zonal endpoint API operation (object-level or data plane operation) that is logged to AWS CloudTrail. You can use CloudTrail to gather information on the `RenameObject` operation performed on your objects in directory buckets. For more information, see [Logging with AWS CloudTrail for directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-one-zone-logging.html) and [CloudTrail log file examples for directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-log-files.html).

S3 Express One Zone is the only storage class that supports `RenameObject`, which is priced the same as `PUT`, `COPY`, `POST`, and `LIST` requests (per 1,000 requests) in S3 Express One Zone. For more information, see [Amazon S3 pricing](https://aws.amazon.com/s3/pricing/).

### Renaming an object

To rename an object in your directory bucket, you can use the Amazon S3 console, AWS CLI, AWS SDKs, the REST API or Mountpoint for Amazon S3 (version 1.19.0 or higher).

#### Using the S3 console

**To rename an object in a directory bucket**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the navigation pane, choose **Buckets**, and then choose the **Directory buckets** tab. Navigate to the Amazon S3 directory bucket that contains the object that you want to rename.

1. Select the check box for the object that you want to rename.

1. On the **Actions** menu, choose **Rename object**.

1. In the **New object name** box, enter the new name for the object.

> [!NOTE]
> If you specify the same object name as an existing object, the operation will fail and Amazon S3 returns a `412 Precondition Failed` error. The object key name length can't exceed 1,024 bytes. Prefixes included in the object name count toward the total length.

1. Choose **Rename object**. Amazon S3 renames your object.

#### Using the AWS CLI

The `rename-object` examples show how you can use the AWS CLI to rename an object. To run these commands, replace the {{user input placeholders}} with your own information

The following example shows how to rename an object with a conditional check on the source object's ETag.

Adapted (not in the official docs): the trailing spaces after the first `\` are removed so that the line continuation works, and `--rename-source` includes the bucket name (`bucket/key`), as in the next example.

```bash
aws s3api rename-object \
    --bucket {{amzn-s3-demo-bucket--usw2-az1--x-s3}} \
    --key {{new-file.txt}} \
    --rename-source {{amzn-s3-demo-bucket--usw2-az1--x-s3}}/{{original-file.txt}} \
    --source-if-match "\"{{a1b7c3d2e5f6}}\""
```

This command does the following:
- Renames an object from {{original-file.txt}} to {{new-file.txt}} in the {{amzn-s3-demo-bucket--usw2-az1--x-s3}} directory bucket.
- Only performs the rename if the source object's ETag matches "{{a1b7c3d4e5f6}}".

If the ETag doesn't match, the operation will fail with a `412 Precondition Failed` error.

The following example shows how to rename an object with a conditional check on the new specified object name.

Adapted (not in the official docs): `--destination-if-none-match` takes `"*"` instead of an ETag value, as the `RenameObject` API reference requires.

```bash
aws s3api rename-object \
    --bucket {{amzn-s3-demo-bucket--usw2-az1--x-s3}} \
    --key {{new-file.txt}} \
    --rename-source {{amzn-s3-demo-bucket--usw2-az1--x-s3}}/{{original-file.txt}} \
    --destination-if-none-match "*"
```

This command does the following:
- Renames an object from {{original-file.txt}} to {{new-file.txt}} in the {{amzn-s3-demo-bucket--usw2-az1--x-s3}} directory bucket.
- Only performs the rename operation if no object with the new name exists in the directory bucket.

If an object already exists with the new specified name, the operation will fail with a `412 Precondition Failed` error.

#### Using the AWS SDKs

##### SDK for Python (Boto3)

You can use the AWS SDK for Python (Boto3) to rename your objects. To use these examples, replace the {{user input placeholders}} with your own information.

The following example demonstrates how to rename an object using the AWS SDK for Python (Boto3).

Adapted (not in the official docs): `RenameSource` includes the bucket name (`bucket/key`), as in the next example.

```Python
def basic_rename(bucket, source_key, destination_key):
    try:
        s3.rename_object(
            Bucket={{amzn-s3-demo-bucket--usw2-az1--x-s3}},
            Key={{destination_key}},
            RenameSource=f"{{{amzn-s3-demo-bucket--usw2-az1--x-s3}}}/{{{source_key}}}"
        )
        print(f"Successfully renamed {{{source_key}}} to {{{destination_key}}}")
    except ClientError as e:
        print(f"Error renaming object: {e}")
```

This code does the following:
- Renames an object from {{source\_key}} to {{destination\_key}} in the {{amzn-s3-demo-bucket--usw2-az1--x-s3}} directory bucket.
- Prints a success message if the renaming of your object is successful or prints an error message if it fails.

The following example demonstrate how to rename an object with the `SourceIfMatch` and `DestinationIfNoneMatch` conditions using the AWS SDK for Python (Boto3).

Adapted (not in the official docs): `DestinationIfNoneMatch` takes `"*"` instead of an ETag value, as the `RenameObject` API reference requires.

```Python
def rename_with_conditions(bucket, source_key, destination_key, source_etag, dest_etag):
    try:
        s3.rename_object(
            Bucket={{amzn-s3-demo-bucket--usw2-az1--x-s3}},
            Key={{destination_key}},
            RenameSource=f"{{{amzn-s3-demo-bucket--usw2-az1--x-s3}}}/{{{source_key}}}",
            SourceIfMatch={{source_ETag}},
            DestinationIfNoneMatch="*"
        )
        print(f"Successfully renamed {{{source_key}}} to {{{destination_key}}} with conditions")
    except ClientError as e:
        print(f"Error renaming object: {e}")
```

This code does the following:
- Performs a conditional rename operation and applies two conditions, `SourceIfMatch` and `DestinationIfNoneMatch`. The combination of these conditions ensures that the object hasn't been modified and that an object doesn't already exist with the new specified name.
- Renames an object from {{source\_key}} to {{destination\_key}} in the {{amzn-s3-demo-bucket--usw2-az1--x-s3}} directory bucket.
- Prints a success message if the renaming of your object is successful, or prints an error message if it fails or if conditions aren't met.

##### SDK for Rust

You can use the SDK for Rust to rename your objects. To use these examples, replace the {{user input placeholders}} with your own information.

The following example demonstrates how to rename an object in the {{amzn-s3-demo-bucket--usw2-az1--x-s3}} directory bucket using the SDK for Rust.

Adapted (not in the official docs): the leading space in the `.bucket(...)` value is removed, and `.rename_source(...)` includes the bucket name (`bucket/key`).

```Rust
async fn basic_rename_example(client: &Client) -> Result<(), Box<dyn Error>> {
    let response = client
        .rename_object()
        .bucket("{{amzn-s3-demo-bucket--usw2-az1--x-s3}}")
        .key("{{new-name.txt}}")  // New name/path for the object
        .rename_source("{{amzn-s3-demo-bucket--usw2-az1--x-s3}}/{{old-name.txt}}")  // Original object name/path
        .send()
        .await?;
    Ok(())
}
```

This code does the following:
- Creates a request to rename an object from "{{old-name.txt}}" to "{{new-name.txt}}" in the {{amzn-s3-demo-bucket--usw2-az1--x-s3}} directory bucket.
- Returns a `Result` type to handle potential errors.

#### Using the REST API

You can send REST requests to rename an object. For more information, see [`RenameObject`](https://docs.aws.amazon.com/AmazonS3/latest/API/API_RenameObject.html) in the *Amazon S3 API Reference*.

#### Using Mountpoint for Amazon S3

Starting with the 1.19.0 version or higher, Mountpoint for Amazon S3 supports renaming objects in S3 Express One Zone. For more information on Mountpoint, see [Working with Mountpoint](https://docs.aws.amazon.com/AmazonS3/latest/userguide/mountpoint.html).

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-objects-rename.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-objects-rename.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Adapted (not in the official docs): in the first CLI example, the first Python example and the Rust example, the rename source includes the bucket name (`bucket/key`). The `RenameObject` API reference (https://docs.aws.amazon.com/AmazonS3/latest/API/API_RenameObject.html; API model commit `5f67801`, as recorded in `references/api/s3/operations-4.md`) gives the pattern `^\/?.+\/.+$` for `RenameSource`, and the second CLI example and the second Python example on this page pass `bucket/key`. The first CLI example also had trailing spaces after `\`, and the Rust `.bucket(...)` value had a leading space; both are removed.
- Adapted (not in the official docs): the second CLI example and the second Python example pass `*` to `--destination-if-none-match` / `DestinationIfNoneMatch` instead of an ETag; the `RenameObject` API reference (https://docs.aws.amazon.com/AmazonS3/latest/API/API_RenameObject.html) states that `DestinationIfNoneMatch` "Expects the `*` character (asterisk)" and that S3 returns `412 Precondition Failed` if an object with the new name exists. The `dest_etag` parameter of `rename_with_conditions` is kept as in the source and is not used.
- Corrected from the official docs: the source says "the object exists and the object's ETag doesn't match "{{e5f3g7h8i9j0}}"."; the `RenameObject` API reference (https://docs.aws.amazon.com/AmazonS3/latest/API/API_RenameObject.html) states that `DestinationIfNoneMatch` renames the object "only if the destination does not already exist in the specified directory bucket".
- Corrected from the official docs: the source says "new specified name and the matching ETag"; with `If-None-Match:*` the rename fails with `412 Precondition Failed` whenever an object with the new name exists (https://docs.aws.amazon.com/AmazonS3/latest/API/API_RenameObject.html).
- Corrected from the official docs: the source says "{{old-name.tx}}"; the Rust example on the same page (https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-objects-rename.html, retrieved 2026-12-02) uses `{{old-name.txt}}`.
- The `{{...}}` values in the Python examples are placeholders, as the text above the examples says: replace each one with a Python value (for example, a quoted bucket name string or a variable such as `source_key`).

## Related

- [Naming Amazon S3 objects](../working-with-objects/object-keys.md)
- [Authenticating and authorizing requests](./s3-express-authenticating-authorizing.md)
- [working-with-directory-buckets](./README.md)
