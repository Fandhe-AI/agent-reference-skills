---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-using-multipart-upload.html
---

# Using multipart uploads with directory buckets

## Signature / Usage

You can use the multipart upload process to upload a single object as a set of parts. Each part is a contiguous portion of the object's data. You can upload these object parts independently and in any order. If transmission of any part fails, you can retransmit that part without affecting other parts. After all parts of your object are uploaded, Amazon S3 assembles these parts and creates the object. In general, when your object size reaches 100 MB, you should consider using multipart uploads instead of uploading the object in a single operation.

Using multipart upload provides the following advantages:
- **Improved throughput** – You can upload parts in parallel to improve throughput.
- **Quick recovery from any network issues** – Smaller part sizes minimize the impact of restarting a failed upload because of a network error.
- **Pause and resume object uploads** – You can upload object parts over time. After you initiate a multipart upload, there is no expiration date. You must explicitly complete or abort the multipart upload.
- **Begin an upload before you know the final object size** – You can upload an object as you are creating it.

We recommend that you use multipart uploads in the following ways:
- If you're uploading large objects over a stable high-bandwidth network, use multipart uploads to maximize the use of your available bandwidth by uploading object parts in parallel for multi-threaded performance.
- If you're uploading over a spotty network, use multipart uploads to increase resiliency to network errors by avoiding upload restarts. When using multipart uploads, you need to retry uploading only the parts that are interrupted during the upload. You don't need to restart uploading your object from the beginning.

When you're using multipart uploads to upload objects to the Amazon S3 Express One Zone storage class in directory buckets, the multipart upload process is similar to the process of using multipart upload to upload objects to general purpose buckets. However, there are some notable differences.

For more information about using multipart uploads to upload objects to S3 Express One Zone, see the following topics.

**Topics**

- [The multipart upload process](#s3-express-mpu-process)
- [Checksums with multipart upload operations](#s3-express-mpuchecksums)
- [Concurrent multipart upload operations](#s3-express-distributedmpupload)
- [Multipart uploads and pricing](#s3-express-mpuploadpricing)
- [Multipart upload API operations and permissions](#s3-express-mpuAndPermissions)
- [Examples](#directory-buckets-multipart-upload-examples)

### The multipart upload process

A multipart upload is a three-step process:
- You initiate the upload.
- You upload the object parts.
- After you have uploaded all of the parts, you complete the multipart upload.

Upon receiving the complete multipart upload request, Amazon S3 constructs the object from the uploaded parts, and you can then access the object as you would any other object in your bucket.

**Multipart upload initiation**

When you send a request to initiate a multipart upload, Amazon S3 returns a response with an upload ID, which is a unique identifier for your multipart upload. You must include this upload ID whenever you upload parts, list the parts, complete an upload, or abort an upload.

**Parts upload**

When uploading a part, in addition to the upload ID, you must specify a part number. When you're using a multipart upload with S3 Express One Zone, the multipart part numbers must be consecutive part numbers. If you try to complete a multipart upload request with nonconsecutive part numbers, an `HTTP 400 Bad Request` (Invalid Part Order) error is generated.

A part number uniquely identifies a part and its position in the object that you are uploading. If you upload a new part by using the same part number as a previously uploaded part, the previously uploaded part is overwritten.

Whenever you upload a part, Amazon S3 returns an entity tag (ETag) header in its response. For each part upload, you must record the part number and the ETag value. Each part will have its own ETag at the time of upload, and each part will be assigned a different part number. You must include these values in the subsequent request to complete the multipart upload.

Amazon S3 automatically encrypts all new objects that are uploaded to an S3 bucket. When doing a multipart upload, if you don't specify encryption information in your request, the encryption setting of the uploaded parts is set to the default encryption configuration of the destination bucket. The default encryption configuration of an Amazon S3 bucket is always enabled and is at a minimum set to server-side encryption with Amazon S3 managed keys (SSE-S3). For directory buckets, SSE-S3 and server-side encryption with AWS KMS keys (SSE-KMS) are supported. For more information, see [Data protection and encryption](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-data-protection.html).

**Multipart upload completion**

When you complete a multipart upload, Amazon S3 creates the object by concatenating the parts in ascending order based on the part number. After a successful *complete* request, the parts no longer exist.

Your *complete multipart upload* request must include the upload ID and a list of both part numbers and their corresponding ETag values. The Amazon S3 response includes an ETag that uniquely identifies the combined object data. This ETag is not an MD5 hash of the object data.

**Multipart upload listings**

You can list the parts of a specific multipart upload or all in-progress multipart uploads. The list parts operation returns the parts information that you have uploaded for a specific multipart upload. For each list parts request, Amazon S3 returns the parts information for the specified multipart upload, up to a maximum of 1,000 parts. If there are more than 1,000 parts in the multipart upload, you must use pagination to retrieve all the parts.

The returned list of parts doesn't include parts that haven't finished uploading. Using the *list multipart uploads* operation, you can obtain a list of multipart uploads that are in progress.

An in-progress multipart upload is an upload that you have initiated, but have not yet completed or aborted. Each request returns at most 1,000 multipart uploads. If there are more than 1,000 multipart uploads in progress, you must send additional requests to retrieve the remaining multipart uploads. Use the returned listing only for verification. Do not use the result of this listing when sending a *complete multipart upload* request. Instead, maintain your own list of the part numbers that you specified when uploading parts and the corresponding ETag values that Amazon S3 returns.

For more information about multipart upload listings, see [ListParts](https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListParts.html) in the *Amazon Simple Storage Service API Reference*.

### Checksums with multipart upload operations

When you upload an object to, you can specify a checksum algorithm to check object integrity. MD5 is not supported for directory buckets. You can specify one of the following Secure Hash Algorithms (SHA) or Cyclic Redundancy Check (CRC) data-integrity check algorithms:
- CRC32
- CRC32C
- SHA-1
- SHA-256

You can use the Amazon S3 REST API or the AWS SDKs to retrieve the checksum value for individual parts by using `GetObject` or `HeadObject`. If you want to retrieve the checksum values for individual parts of multipart uploads still in process, you can use `ListParts`.

> [!IMPORTANT]
> When using the preceding checksum algorithms, the multipart part numbers must use consecutive part numbers. If you try to complete a multipart upload request with nonconsecutive part numbers, Amazon S3 generates an `HTTP 400 Bad Request` (Invalid Part Order) error.

For more information about how checksums work with multipart upload objects, see [Checking object integrity in Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html).

### Concurrent multipart upload operations

In a distributed development environment, your application can initiate several updates on the same object at the same time. For example, your application might initiate several multipart uploads by using the same object key. For each of these uploads, your application can then upload parts and send a complete upload request to Amazon S3 to create the object. For S3 Express One Zone, the object creation time is the completion date of the multipart upload.

> [!IMPORTANT]
> Versioning isn’t supported for objects that are stored in directory buckets.

### Multipart uploads and pricing

After you initiate a multipart upload, Amazon S3 retains all the parts until you either complete or abort the upload. Throughout its lifetime, you are billed for all storage, bandwidth, and requests for this multipart upload and its associated parts. If you abort the multipart upload, Amazon S3 deletes the upload artifacts and any parts that you have uploaded, and you are no longer billed for them. There are no early delete charges for deleting incomplete multipart uploads, regardless of the storage class specified. For more information about pricing, see [Amazon S3 pricing](https://aws.amazon.com/s3/pricing/).

> [!IMPORTANT]
> If the complete multipart upload request isn't sent successfully, the object parts aren't assembled and an object isn't created. You are billed for all storage associated with uploaded parts. It's important that you either complete the multipart upload to have the object created or abort the multipart upload to remove any uploaded parts.
>
> Before you can delete a directory bucket, you must complete or abort all in-progress multipart uploads. Directory buckets support S3 Lifecycle configurations. If needed, you can list your active multipart uploads, then abort the uploads, and then delete your bucket.

### Multipart upload API operations and permissions

To allow access to object management API operations on a directory bucket, you grant the `s3express:CreateSession` permission in a bucket policy or an AWS Identity and Access Management (IAM) identity-based policy.

You must have the necessary permissions to use the multipart upload operations. You can use bucket policies or IAM identity-based policies to grant IAM principals permissions to perform these operations. The following table lists the required permissions for various multipart upload operations.

You can identify the initiator of a multipart upload through the `Initiator` element. If the initiator is an AWS account, this element provides the same information as the `Owner` element. If the initiator is an IAM user, this element provides the user ARN and display name.

| Action | Required permissions |
| --- | --- |
| Create a multipart upload | To create the multipart upload, you must be allowed to perform the `s3express:CreateSession` action on the directory bucket.  |
| Initiate a multipart upload | To initiate the multipart upload, you must be allowed to perform the `s3express:CreateSession` action on the directory bucket.  |
| Upload a part | To upload a part, you must be allowed to perform the `s3express:CreateSession` action on the directory bucket. <br />For the initiator to upload a part, the bucket owner must allow the initiator to perform the `s3express:CreateSession` action on the directory bucket. |
| Upload a part (copy) | To upload a part, you must be allowed to perform the `s3express:CreateSession` action on the directory bucket. <br />For the initiator to upload a part for an object, the owner of the bucket must allow the initiator to perform the `s3express:CreateSession` action on the object. |
| Complete a multipart upload | To complete a multipart upload, you must be allowed to perform the `s3express:CreateSession` action on the directory bucket. <br />For the initiator to complete a multipart upload, the bucket owner must allow the initiator to perform the `s3express:CreateSession` action on the object. |
| Abort a multipart upload | To abort a multipart upload, you must be allowed to perform the `s3express:CreateSession` action. <br />For the initiator to abort a multipart upload, the initiator must be granted explicit allow access to perform the `s3express:CreateSession` action.  |
| List parts | To list the parts in a multipart upload, you must be allowed to perform the `s3express:CreateSession` action on the directory bucket. |
| List in-progress multipart uploads | To list the in-progress multipart uploads to a bucket, you must be allowed to perform the `s3express:CreateSession` action on that bucket. |

#### API operation support for multipart uploads

The following sections in the Amazon Simple Storage Service API Reference describe the Amazon S3 REST API operations for multipart uploads.
- [CreateMultipartUpload](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateMultipartUpload.html)
- [UploadPart](https://docs.aws.amazon.com/AmazonS3/latest/API/API_UploadPart.html)
- [UploadPartCopy](https://docs.aws.amazon.com/AmazonS3/latest/API/API_UploadPartCopy.html)
- [CompleteMultipartUpload](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CompleteMultipartUpload.html)
- [AbortMultipartUpload](https://docs.aws.amazon.com/AmazonS3/latest/API/API_AbortMultipartUpload.html)
- [ListParts](https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListParts.html)
- [ListMultipartUploads](https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListMultipartUploads.html)

### Examples

To use a multipart upload to upload an object to S3 Express One Zone in a directory bucket, see the following examples.

**Topics**

- [Creating a multipart upload](#directory-buckets-multipart-upload-examples-create)
- [Uploading the parts of a multipart upload](#directory-buckets-multipart-upload-examples-upload-part)
- [Completing a multipart upload](#directory-buckets-multipart-upload-examples-complete)
- [Aborting a multipart upload](#directory-buckets-multipart-upload-examples-abort)
- [Creating a multipart upload copy operation](#directory-buckets-multipart-upload-examples-upload-part-copy)
- [Listing in-progress multipart uploads](#directory-buckets-multipart-upload-examples-list)
- [Listing the parts of a multipart upload](#directory-buckets-multipart-upload-examples-list-parts)

#### Creating a multipart upload

> [!NOTE]
> For directory buckets, when you perform a `CreateMultipartUpload` operation and an `UploadPartCopy` operation, the bucket's default encryption must use the desired encryption configuration, and the request headers you provide in the `CreateMultipartUpload` request must match the default encryption configuration of the destination bucket.

The following examples show how to create a multipart upload.

##### Using the AWS SDKs

###### SDK for Python (Boto3)

**Example**

Adapted (not in the official docs): the docstring and the `try:` line are indented with four spaces like the rest of the function body; in the source they have three spaces, which is an `IndentationError`.

```Python
def create_multipart_upload(s3_client, bucket_name, key_name):
    '''
    Create a multipart upload to a directory bucket

    :param s3_client: boto3 S3 client
    :param bucket_name: The destination bucket for the multipart upload
    :param key_name: The key name for the object to be uploaded
    :return: The UploadId for the multipart upload if created successfully, else None
    '''

    try:
        mpu = s3_client.create_multipart_upload(Bucket = bucket_name, Key = key_name)
        return mpu['UploadId'] 
    except ClientError as e:
        logging.error(e)
        return None
```

##### Using the AWS CLI

This example shows how to create a multipart upload to a directory bucket by using the AWS CLI. This command starts a multipart upload to the directory bucket {{bucket-base-name}}--{{zone-id}}--x-s3 for the object {{KEY\_NAME}}. To use the command replace the {{user input placeholders}} with your own information.

```bash
aws s3api create-multipart-upload --bucket {{bucket-base-name}}--{{zone-id}}--x-s3 --key {{KEY_NAME}}
```

For more information, see [create-multipart-upload](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/create-multipart-upload.html) in the AWS Command Line Interface.

#### Uploading the parts of a multipart upload

The following examples show how to upload parts of a multipart upload.

##### Using the AWS CLI

This example shows how to break a single object into parts and then upload those parts to a directory bucket by using the AWS CLI. To use the command replace the {{user input placeholders}} with your own information.

```bash
aws s3api upload-part --bucket {{bucket-base-name}}--{{zone-id}}--x-s3 --key {{KEY_NAME}} --part-number {{1}} --body {{LOCAL_FILE_NAME}} --upload-id "{{AS_mgt9RaQE9GEaifATue15dAAAAAAAAAAEMAAAAAAAAADQwNzI4MDU0MjUyMBYAAAAAAAAAAA0AAAAAAAAAAAH2AfYAAAAAAAAEBSD0WBKMAQAAAABneY9yBVsK89iFkvWdQhRCcXohE8RbYtc9QvBOG8tNpA}}"
```

For more information, see [upload-part](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/upload-part.html) in the AWS Command Line Interface.

#### Completing a multipart upload

The following examples show how to complete a multipart upload.

##### Using the AWS CLI

This example shows how to complete a multipart upload for a directory bucket by using the AWS CLI. To use the command replace the {{user input placeholders}} with your own information.

```bash
aws s3api complete-multipart-upload --bucket {{bucket-base-name}}--{{zone-id}}--x-s3 --key {{KEY_NAME}} --upload-id "{{AS_mgt9RaQE9GEaifATue15dAAAAAAAAAAEMAAAAAAAAADQwNzI4MDU0MjUyMBYAAAAAAAAAAA0AAAAAAAAAAAH2AfYAAAAAAAAEBSD0WBKMAQAAAABneY9yBVsK89iFkvWdQhRCcXohE8RbYtc9QvBOG8tNpA}}" --multipart-upload {{file://parts.json}}
```

This example takes a JSON structure that describes the parts of the multipart upload that should be reassembled into the complete file. In this example, the `file://` prefix is used to load the JSON structure from a file in the local folder named `parts`.

parts.json:

Adapted (not in the official docs): the file name line `parts.json` inside the source fence is removed, because it is not part of the JSON file content.

```json
{
  "Parts": [
    {
      "ETag": "6b78c4a64dd641a58dac8d9258b88147",
      "PartNumber": 1
    }
  ]
}
```

For more information, see [complete-multipart-upload](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/complete-multipart-upload.html) in the AWS Command Line Interface.

#### Aborting a multipart upload

The following examples show how to abort a multipart upload.

##### Using the AWS SDKs

###### SDK for Python (Boto3)

The following example shows how to abort a multipart upload by using the SDK for Python (Boto3).

**Example**

Adapted (not in the official docs): the fence language is `python` instead of `JavaV2`, because the code is Python (SDK for Python (Boto3)), and the `upload_id = ...` line is indented with four spaces instead of eight, which is an `IndentationError`.

```python
import logging
import boto3
from botocore.exceptions import ClientError


def abort_multipart_upload(s3_client, bucket_name, key_name, upload_id):
    '''
    Aborts a partial multipart upload in a directory bucket.
    
    :param s3_client: boto3 S3 client
    :param bucket_name: Bucket where the multipart upload was initiated - for example, '{{doc-example-bucket}}--{{usw2-az1}}--x-s3'
    :param key_name: Name of the object for which the multipart upload needs to be aborted
    :param upload_id: Multipart upload ID for the multipart upload to be aborted
    :return: True if the multipart upload was successfully aborted, False if not
    '''
    try:
        s3_client.abort_multipart_upload(
            Bucket = bucket_name,
            Key = key_name,
            UploadId = upload_id
        )
    except ClientError as e:
        logging.error(e)
        return False
    return True


if __name__ == '__main__':
    region = '{{us-west-2}}'
    bucket_name = '{{BUCKET_NAME}}'
    key_name = '{{KEY_NAME}}'
    upload_id = '{{UPLOAD_ID}}'
    s3_client = boto3.client('s3', region_name = region)
    if abort_multipart_upload(s3_client, bucket_name, key_name, upload_id):
        print (f'Multipart upload for object {key_name} in {bucket_name} bucket has been aborted')
    else:
        print (f'Unable to abort multipart upload for object {key_name} in {bucket_name} bucket')
```

##### Using the AWS CLI

The following example shows how to abort a multipart upload by using the AWS CLI. To use the command replace the {{user input placeholders}} with your own information.

```bash
aws s3api abort-multipart-upload --bucket {{bucket-base-name}}--{{zone-id}}--x-s3 --key {{KEY_NAME}} --upload-id "{{AS_mgt9RaQE9GEaifATue15dAAAAAAAAAAEMAAAAAAAAADQwNzI4MDU0MjUyMBYAAAAAAAAAAA0AAAAAAAAAAAH2AfYAAAAAAAAEAX5hFw-MAQAAAAB0OxUFeA7LTbWWFS8WYwhrxDxTIDN-pdEEq_agIHqsbg}}"
```

For more information, see [abort-multipart-upload](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/abort-multipart-upload.html) in the AWS Command Line Interface.

#### Creating a multipart upload copy operation

> [!NOTE]
> To encrypt new object part copies in a directory bucket with SSE-KMS, you must specify SSE-KMS as the directory bucket's default encryption configuration with a KMS key (specifically, a [customer managed key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#customer-cmk)). The [AWS managed key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#aws-managed-cmk) (`aws/s3`) isn't supported. Your SSE-KMS configuration can only support 1 [customer managed key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#customer-cmk) per directory bucket for the lifetime of the bucket. After you specify a customer managed key for SSE-KMS, you can't override the customer managed key for the bucket's SSE-KMS configuration. You can't specify server-side encryption settings for new object part copies with SSE-KMS in the [UploadPartCopy ](https://docs.aws.amazon.com/AmazonS3/latest/API/API_UploadPartCopy.html) request headers. Also, the request headers you provide in the `CreateMultipartUpload` request must match the default encryption configuration of the destination bucket.
>
> S3 Bucket Keys aren't supported, when you copy SSE-KMS encrypted objects from general purpose buckets to directory buckets, from directory buckets to general purpose buckets, or between directory buckets, through [UploadPartCopy](https://docs.aws.amazon.com/AmazonS3/latest/API/API_UploadPartCopy.html). In this case, Amazon S3 makes a call to AWS KMS every time a copy request is made for a KMS-encrypted object.

The following examples show how to copy objects from one bucket to another using a multipart upload.

##### Using the AWS CLI

The following example shows how to use a multipart upload to programmatically copy an object from one bucket to a directory bucket using the AWS CLI. To use the command replace the {{user input placeholders}} with your own information.

```bash
aws s3api upload-part-copy --bucket {{bucket-base-name}}--{{zone-id}}--x-s3 --key {{TARGET_KEY_NAME}} --copy-source {{SOURCE_BUCKET_NAME/SOURCE_KEY_NAME}} --part-number {{1}} --upload-id "{{AS_mgt9RaQE9GEaifATue15dAAAAAAAAAAEMAAAAAAAAADQwNzI4MDU0MjUyMBYAAAAAAAAAAA0AAAAAAAAAAAH2AfYAAAAAAAAEBnJ4cxKMAQAAAABiNXpOFVZJ1tZcKWib9YKE1C565_hCkDJ_4AfCap2svg}}"
```

For more information, see [upload-part-copy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/upload-part-copy.html                         ) in the AWS Command Line Interface.

#### Listing in-progress multipart uploads

To list in-progress multipart uploads to a directory bucket, you can use the AWS SDKs, or the AWS CLI.

##### Using the AWS CLI

The following examples show how to list in-progress (incomplete) multipart uploads by using the AWS CLI. To use the command replace the {{user input placeholders}} with your own information.

```bash
aws s3api list-multipart-uploads --bucket {{bucket-base-name}}--{{zone-id}}--x-s3
```

For more information, see [list-multipart-uploads](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/list-multipart-uploads.html                         ) in the AWS Command Line Interface.

#### Listing the parts of a multipart upload

The following examples show how to list the parts of a multipart upload to a directory bucket.

##### Using the AWS SDKs

###### SDK for Python (Boto3)

The following examples show how to list the parts of a multipart upload to a directory bucket by using SDK for Python (Boto3).

Adapted (not in the official docs): the `list_parts` call passes the request parameter `PartNumberMarker` instead of `NextPartMarker`, which is not a `ListParts` request parameter.

```Python
import logging
import boto3
from botocore.exceptions import ClientError

def list_parts(s3_client, bucket_name, key_name, upload_id):
    '''
    Lists the parts that have been uploaded for a specific multipart upload to a directory bucket.
    
    :param s3_client: boto3 S3 client
    :param bucket_name: Bucket that multipart uploads parts have been uploaded to
    :param key_name: Name of the object that has parts uploaded
    :param upload_id: Multipart upload ID that the parts are associated with
    :return: List of parts associated with the specified multipart upload, None if there are no parts
    '''
    parts_list = []
    next_part_marker = ''
    continuation_flag = True
    try:
        while continuation_flag:
            if next_part_marker == '':
                response = s3_client.list_parts(
                    Bucket = bucket_name,
                    Key = key_name,
                    UploadId = upload_id
                )
            else:
                response = s3_client.list_parts(
                    Bucket = bucket_name,
                    Key = key_name,
                    UploadId = upload_id,
                    PartNumberMarker = next_part_marker
                )
            if 'Parts' in response:
                for part in response['Parts']:
                    parts_list.append(part)
                if response['IsTruncated']:
                    next_part_marker = response['NextPartNumberMarker']
                else:
                    continuation_flag = False
            else:
                continuation_flag = False
        return parts_list
    except ClientError as e:
        logging.error(e)
        return None

if __name__ == '__main__':
    region = '{{us-west-2}}'
    bucket_name = '{{BUCKET_NAME}}'
    key_name = '{{KEY_NAME}}'
    upload_id = '{{UPLOAD_ID}}'
    s3_client = boto3.client('s3', region_name = region)
    parts_list = list_parts(s3_client, bucket_name, key_name, upload_id)
    if parts_list is not None:
        print (f'{key_name} has {len(parts_list)} parts uploaded to {bucket_name}')
    else:
        print (f'There are no multipart uploads with that upload ID for {bucket_name} bucket')
```

##### Using the AWS CLI

The following examples show how to list the parts of a multipart upload to a directory bucket by using the AWS CLI. To use the command replace the {{user input placeholders}} with your own information.

```bash
aws s3api list-parts --bucket {{{{bucket-base-name}}--{{zone-id}}--x-s3}} --key {{KEY_NAME}} --upload-id "{{AS_mgt9RaQE9GEaifATue15dAAAAAAAAAAEMAAAAAAAAADQwNzI4MDU0MjUyMBYAAAAAAAAAAA0AAAAAAAAAAAH2AfYAAAAAAAAEBSD0WBKMAQAAAABneY9yBVsK89iFkvWdQhRCcXohE8RbYtc9QvBOG8tNpA}}"
```

For more information, see [list-parts](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/list-parts.html) in the AWS Command Line Interface.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-using-multipart-upload.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-using-multipart-upload.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Adapted (not in the official docs): the code fence of the Python (Boto3) abort example is tagged `python` instead of the source's `JavaV2`, because the code is Python; in its `__main__` block, the `upload_id = '{{UPLOAD_ID}}'` line is indented with four spaces like the lines around it (the source has eight spaces, an `IndentationError`). The code is otherwise unchanged.
- Corrected from the official docs: the source says "`s3:ListBucketMultipartUploads`"; the Authenticating and authorizing requests page (https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-authenticating-authorizing.html, retrieved 2026-12-02) lists `ListMultipartUploads` with the `s3express:CreateSession` permission, and the `ListMultipartUploads` API reference (https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListMultipartUploads.html; API model commit `5f67801`, as recorded in `references/api/s3/operations-3.md`) says to grant `s3express:CreateSession` on the directory bucket.
- Corrected from the official docs: the source says "Directory buckets don't support S3 Lifecycle configurations."; the Working with S3 Lifecycle for directory buckets page (https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-objects-lifecycle.html, retrieved 2026-12-02) states that you can create an S3 Lifecycle configuration for a directory bucket, including rules that delete incomplete multipart uploads.
- Adapted (not in the official docs): the `list_parts` example passes `PartNumberMarker`; the `ListParts` API reference (https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListParts.html; `references/api/s3/operations-3.md`) has the request parameter `PartNumberMarker` (output `NextPartNumberMarker`) and no `NextPartMarker` request parameter. The `create_multipart_upload` example is re-indented (the source mixes three and four spaces), and the file name line is removed from the `parts.json` fence; the code is otherwise unchanged.
- Corrected from the official docs: the source says "The ETag values for all object part uploads will remain the same, but"; the Uploading and copying objects using multipart upload page (https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpuoverview.html, retrieved 2026-12-02; `references/working-with-objects/mpuoverview.md`) states "Each part will have its own ETag at the time of upload."
- Omitted: the SDK for Python (Boto3) examples (with their headings, introductory sentences and code) for uploading the parts, completing a multipart upload, the multipart copy operation, and listing in-progress multipart uploads. As written they leave the multipart upload in place when a step fails (`multipart_upload` catches only `ClientError`, and the `__main__` blocks do not abort the upload), the copy example raises a `TypeError` when `head_object` fails and computes a last `CopySourceRange` past the end of the object, and the listing example reads only the first page of at most 1,000 uploads; fixing them would need code that is not in the source. The AWS CLI examples of these sections are kept.
- In-page links of the form `#anchor` are kept as in the source; they point to section anchors of the original HTML page, which this skill does not reproduce, so they may not resolve here.
<!-- markdownlint-disable-file MD039 MD051 -->

## Related

- [Data protection and encryption](./s3-express-data-protection.md)
- [Checking object integrity in Amazon S3](../working-with-objects/checking-object-integrity.md)
- [working-with-directory-buckets](./README.md)
