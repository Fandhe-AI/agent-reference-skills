---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/download-objects.html
---

# Downloading objects

## Signature / Usage

This section explains how to download objects from an Amazon S3 bucket. With Amazon S3, you can store objects in one or more buckets, and each single object can be up to 50 TB in size. Any Amazon S3 object that is not archived is accessible in real time. Archived objects, however, must be restored before they can be downloaded. For information about downloading archived objects, see [Downloading archived objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/download-objects.html#download-archived-objects).

You can download a single object by using the Amazon S3 console, AWS Command Line Interface (AWS CLI), AWS SDKs, or Amazon S3 REST API. To download an object up to 5 TB from S3 without writing any code or running any commands, use the S3 console. For more information, see [Downloading an object](https://docs.aws.amazon.com/AmazonS3/latest/userguide/download-objects.html#download-an-object).

To download objects larger than 5 TB, use concurrent `GetObject` requests with either `Range` HTTP header to read specific byte ranges or `partNumber` to download specific part of an object. Single GET requests are limited to 5 TB, and you will receive a `405 - Method Not Allowed` error for GET requests beyond 5 TB.

For large object downloads, use the S3 Transfer Manager in the Java v1/v2, Python, or AWS CLI SDKs. For the best performance, use the latest AWS Common Runtime (CRT) with these SDKs, which has been optimized for better resource utilization. CRT automatically scales the size of individual GETs to optimize throughput. You can improve overall transfer throughput by allocating more memory using memory limit parameters such as `maxNativeMemoryLimitInBytes` for Java SDK. You can opt out of this behavior by setting an explicit part size using request parameters such as `multipart_chunksize` for AWS CLI and `minimumPartSizeInBytes` for Java SDK in your download request.

To download multiple objects, use AWS CloudShell, the AWS CLI, or the AWS SDKs. For more information, see [Downloading multiple objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/download-objects.html#download-multiple-objects).

You can download part of a completed object, or a part of a multipart upload that is in progress. To do so, you use additional parameters with the AWS CLI or REST API to specify the part that you want or specify only the bytes that you want to download. For more information, see [Downloading a part of an object](https://docs.aws.amazon.com/AmazonS3/latest/userguide/download-objects.html#download-object-and-mpu-parts).

If you need to download an object that you don't own, ask the object owner to generate a presigned URL that allows you to download the object. For more information, see [Downloading an object from another AWS account](https://docs.aws.amazon.com/AmazonS3/latest/userguide/download-objects.html#download-objects-from-another-account).

When you download objects outside of the AWS network, data-transfer fees apply. Data transfer within the AWS network is free within the same AWS Region, but you will be charged for any `GET` requests. For more information about data-transfer costs and data-retrieval charges, see [Amazon S3 pricing](https://aws.amazon.com/s3/pricing/).

### Downloading an object

You can download an object by using the Amazon S3 console, AWS CLI, AWS SDKs, or REST API.

#### Using the S3 console

This section explains how to use the Amazon S3 console to download an object from an S3 bucket.

> [!NOTE]
> You can download only one object at a time.
> If you use the Amazon S3 console to download an object whose key name ends with a period (`.`), the period is removed from the key name of the downloaded object. To retain the period at the end of the name of the downloaded object, you must use the AWS Command Line Interface (AWS CLI), AWS SDKs, or Amazon S3 REST API.

**To download an object from an S3 bucket**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **General purpose buckets** or **Directory buckets**.

1. In the buckets list, choose the name of the bucket that you want to download an object from.

1. You can download an object from an S3 bucket in any of the following ways:
   - Select the check box next to the object, and choose **Download**. If you want to download the object to a specific folder, on the **Actions** menu, choose **Download as**.
   - If you want to download a specific version of the object, turn on **Show versions** (located next to the search box). Select the check box next to the version of the object that you want, and choose **Download**. If you want to download the object to a specific folder, on the **Actions** menu, choose **Download as**.

#### Using the AWS CLI

The following `get-object` example command shows how you can use the AWS CLI to download an object from Amazon S3. This command gets the object `{{folder/my_image}}` from the bucket `{{amzn-s3-demo-bucket1}}`. You must include an `outfile`, which is a file name for the downloaded object, such as `{{my_downloaded_image.jpg}}`.

```bash
aws s3api get-object --bucket {{{{amzn-s3-demo-bucket1}}}} --key {{folder/my_image}} {{my_downloaded_image.jpg}}
```

For more information and examples, see [get-object](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/get-object.html) in the *AWS CLI Command Reference*.

#### Using the AWS SDKs

For examples of how to download an object with the AWS SDKs, see [Code examples](https://docs.aws.amazon.com/AmazonS3/latest/API/s3_example_s3_GetObject_section.html) in the *Amazon S3 API Reference*.

For general information about using different AWS SDKs, see [Developing with Amazon S3 using the AWS SDKs](https://docs.aws.amazon.com/AmazonS3/latest/API/sdk-general-information-section.html) in the *Amazon S3 API Reference*.

#### Using the REST API

You can use the REST API to retrieve objects from Amazon S3. For more information, see [GetObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObject.html) in the *Amazon Simple Storage Service API Reference*.

### Downloading multiple objects

You can download multiple objects by using AWS CloudShell, the AWS CLI, or the AWS SDKs. 

#### Using AWS CloudShell in the AWS Management Console

AWS CloudShell is a browser-based, pre-authenticated shell that you can launch directly from the AWS Management Console.

For more information about AWS CloudShell, see [What is CloudShell?](https://docs.aws.amazon.com/cloudshell/latest/userguide/welcome.html) in the *AWS CloudShell User Guide*.

> [!IMPORTANT]
> With AWS CloudShell, your home directory has storage up to 1GB per AWS Region. Therefore you cannot sync buckets with objects totaling over this amount. For more limitations, see [Service quotas and restrictions](https://docs.aws.amazon.com/cloudshell/latest/userguide/limits.html) in the *AWS CloudShell User Guide*.

**To download objects by using AWS CloudShell**

1. Sign in to the AWS Management Console and open the CloudShell console at [https://console.aws.amazon.com/cloudshell/](https://console.aws.amazon.com/cloudshell/).

1. Run the following command to sync objects in your bucket to CloudShell. The following command syncs objects from the bucket named `{{amzn-s3-demo-bucket1}}` and creates a folder named `{{temp}}` in CloudShell. CloudShell syncs your objects to this folder. To use this command, replace the `{{user input placeholders}}` with your own information.

   ```bash
   aws s3 sync s3://{{amzn-s3-demo-bucket1}} ./{{temp}}
   ```

> [!NOTE]
> The `sync` command is not compatible with directory buckets.  
> To perform pattern matching to either exclude or include particular objects, you can use the `--exclude "{{value}}"` and `--include "{{value}}"` parameters with the `sync` command.

1. Run the following command to zip your objects in the folder named `{{temp}}` to a file named `{{temp.zip}}`.

   ```
   zip {{temp.zip}} -r {{temp}}/
   ```

1. Choose **Actions**, and then choose **Download file**.

1. Enter the file name `temp.zip` and then choose **Download**.

1. (Optional) Delete the `{{temp.zip}}` file and the objects that are synced to the `{{temp}}` folder in CloudShell. With AWS CloudShell, you have persistent storage of up to 1 GB for each AWS Region. 

   You can use the following example command to delete your `.zip` file and your folder. To use this example command, replace the `{{user input placeholders}}` with your own information. 

   ```
   rm {{temp.zip}} && rm -rf {{temp}}/
   ```

#### Using the AWS CLI

The following example shows how you can use the AWS CLI to download all of the files or objects under the specified directory or prefix. This command copies all objects from the bucket `{{amzn-s3-demo-bucket1}}` to your current directory. To use this example command, use your bucket name in place of `{{amzn-s3-demo-bucket1}}`. 

```bash
aws s3 cp s3://{{amzn-s3-demo-bucket1}} . --recursive
```

The following command downloads all of the objects under the prefix `{{logs}}` in the bucket `{{amzn-s3-demo-bucket1}}` to your current directory. It also uses the `--exclude` and `--include` parameters to copy only objects with the suffix `{{.log}}`. To use this example command, replace the `{{user input placeholders}}` with your own information.

```bash
aws s3 cp s3://{{amzn-s3-demo-bucket1}}/{{logs}}/ . --recursive --exclude "{{*}}" --include "{{*.log}}"
```

For more information and examples, see [cp](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3/cp.html) in the *AWS CLI Command Reference*.

#### Using the AWS SDKs

For examples of how to download all objects in an Amazon S3 bucket with the AWS SDKs, see [Code examples](https://docs.aws.amazon.com/AmazonS3/latest/API/s3_example_s3_DownloadBucketToDirectory_section.html) in the *Amazon S3 API Reference*.

For general information about using different AWS SDKs, see [Developing with Amazon S3 using the AWS SDKs](https://docs.aws.amazon.com/AmazonS3/latest/API/sdk-general-information-section.html) in the *Amazon S3 API Reference*.

### Downloading a part of an object

You can download a part of a completed object, or a part of a multipart upload in progress. The operation that you use depends on your workload, whether the object you want to read is already completely uploaded or the upload is still in progress.

#### Downloading part of a completed object (GetObject)

You can download part of an object by using the AWS CLI or REST API. To do so, you use additional parameters to specify which part of an object that you want to download.

##### Using the AWS CLI

The following example command performs a `GET` request for a range of bytes in the object named `{{folder/my_data}}` in the bucket named `{{amzn-s3-demo-bucket1}}`. In the request, the byte range must be prefixed with `bytes=`. The partial object is downloaded to the output file named `{{my_data_range}}`. To use this example command, replace the `{{user input placeholders}}` with your own information.

```bash
aws s3api get-object --bucket {{amzn-s3-demo-bucket1}} --key {{folder/my_data}} --range bytes={{0-500}} {{my_data_range}}
```

For more information and examples, see [get-object](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/get-object.html) in the *AWS CLI Command Reference*.

For more information about the HTTP `Range` header, see [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#name-range) on the RFC Editor website.

> [!NOTE]
> Amazon S3 doesn't support retrieving multiple ranges of data in a single `GET` request.

##### Using the REST API

You can use the `partNumber` and `Range` parameters in the REST API to retrieve object parts from Amazon S3. For more information, see [GetObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObject.html) in the *Amazon Simple Storage Service API Reference*.

#### Downloading a part of an in progress multipart upload and after it completes (GetPart)

You can download an individual part of an in progress multipart upload by using the GetPart operation with the AWS CLI or REST API. The `GetPart` operation reads a part of a multipart upload, identified by an upload ID and a part number, both while the upload is in progress and after it completes. GetPart differs from the GetObject operation because `GetObject` with the `partNumber` parameter reads parts of completed objects only.

A GetPart request returns one part. To read a range of bytes within a part, include the `Range` parameter. A request for a full part returns `200 OK`, and a request for a valid byte range returns `206 Partial Content` with a `Content-Range` header. The response includes the `x-amz-multipart-upload-status` header, which reports whether the upload is in progress or complete.

To receive a notification when a part is uploaded to a multipart upload, use the `s3:MultipartUpload:PartUploaded` event with Amazon S3 Event Notifications or Amazon EventBridge. For more information, see [Amazon S3 Event Notifications](https://docs.aws.amazon.com/AmazonS3/latest/userguide/EventNotifications.html) and [Using EventBridge](https://docs.aws.amazon.com/AmazonS3/latest/userguide/EventBridge.html).

> [!NOTE]
> GetPart is only supported for Amazon S3 general purpose buckets. It is not supported for [Amazon S3 on Outposts](https://docs.aws.amazon.com/AmazonS3/latest/s3-outposts/S3onOutposts.html), [directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-overview.html), and [access points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points.html).  
> GetPart is only supported for multipart uploads that were initiated after November 29, 2026, 00:00 UTC. GetPart is also not supported for multipart uploads completed with non-consecutive part numbers. Use GetObject instead.

##### Using the AWS CLI

The following AWS CLI `get-part` example command reads a part of a multipart upload. This command reads part number `1` of the upload that `--upload-id` identifies, for the object `{{folder/my_data}}` in the bucket `{{amzn-s3-demo-bucket1}}`. You must include an `outfile`, which is a file name for the downloaded part, such as `{{my_downloaded_part}}`. To use this example command, replace the `{{user input placeholders}}` with your own information.

```bash
aws s3api get-part --bucket {{{{amzn-s3-demo-bucket1}}}} --key {{folder/my_data}} --upload-id {{UploadId}} --part-number {{1}} {{my_downloaded_part}}
```

To use the `get-part` command, upgrade to the latest AWS CLI and AWS SDKs.

##### Using the REST API

You can use the GetPart operation in the REST API to read a part of a multipart upload. The `part` query parameter distinguishes a GetPart request from a GetObject request. For more information, see [GetPart](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetPart.html) in the *Amazon Simple Storage Service API Reference*.

### Downloading an object from another AWS account

You can use a presigned URL to grant others time-limited access to your objects without updating your bucket policy.

The presigned URL can be entered in a browser or used by a program to download an object. The credentials used by the URL are those of the AWS user who generated the URL. After the URL is created, anyone with the presigned URL can download the corresponding object until the URL expires.

#### Using a presigned URL in the S3 console

You can use the Amazon S3 console to generate a presigned URL for sharing an object in a general purpose bucket by following these steps. When using the console, the maximum expiration time for a presigned URL is 12 hours from the time of creation.

**To generate a presigned URL by using the Amazon S3 console**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **General purpose buckets**.

1. In the buckets list, choose the name of the bucket that contains the object that you want a presigned URL for.

1. In the **Objects** list, select the object that you want to create a presigned URL for.

1. On the **Object actions** menu, choose **Share with a presigned URL**.

1. Specify how long you want the presigned URL to be valid.

1. Choose **Create presigned URL**.

1. When a confirmation message appears, the URL is automatically copied to your clipboard. You will see a button to copy the presigned URL if you need to copy it again.

1. To download the object, paste the URL into any browser, and the object will attempt to download.

For more information about presigned URLs and other methods for creating them, see [Download and upload objects with presigned URLs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html).

### Downloading archived objects

To reduce your storage costs for infrequently accessed objects, you can *archive* those objects. When you archive an object, it is moved into low-cost storage, which means that you can't access it in real time. To download an archived object, you must first restore it. 

You can restore archived objects in minutes or hours, depending on the storage class. You can restore an archived object by using the Amazon S3 console, S3 Batch Operations, the Amazon S3 REST API, the AWS SDKs, and the AWS Command Line Interface (AWS CLI).

For instructions, see [Restoring an archived object](https://docs.aws.amazon.com/AmazonS3/latest/userguide/restoring-objects.html). After you restore the archived object, you can download it. 

### Downloading objects based on metadata

You can add preconditions to download an object based on it's metadata using a conditional read request. You can return an object based on it's Entity tag (ETag) or last modified date. This can limit an S3 operation to objects updated since a specified date or only return a specific object version.

You can use conditional writes for [GetObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObject.html) or [HeadObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_HeadObject.html) requests.

For more information about conditional requests see, [Add preconditions to S3 operations with conditional requests](https://docs.aws.amazon.com/AmazonS3/latest/userguide/conditional-requests.html).

### Troubleshooting downloading objects

Insufficient permissions or incorrect bucket or AWS Identity and Access Management (IAM) user policies can cause errors when you're trying to download objects from Amazon S3. These problems can often cause Access Denied (403 Forbidden) errors, where Amazon S3 is unable to allow access to a resource.

For common causes of Access Denied (403 Forbidden) errors, see [Troubleshoot access denied (403 Forbidden) errors in Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/troubleshoot-403-errors.html).

If you're getting a 404 NoSuchKey error when trying to access an object, see [How can I troubleshoot the 404 NoSuchKey error from Amazon S3?](https://repost.aws/knowledge-center/404-error-nosuchkey-s3) in the AWS re:Post Knowledge Center.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/download-objects.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/download-objects.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Source inconsistency: the source says "each single object can be up to 50 TB in size"; https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingObjects.html (retrieved 2026-12-02) states "the actual maximum object size is 53.7 TB (48.8 TiB)".
- Caution: the optional cleanup command `rm {{temp.zip}} && rm -rf {{temp}}/` deletes local files and a folder in CloudShell; replace the placeholders with your own names and check them before running it.

## Related

- [Uploading objects](./upload-objects.md)
- [Copying, moving, and renaming objects](./copy-object.md)
- [How to retrieve or copy objects based on metadata](./conditional-reads.md)
- [Checking object integrity in Amazon S3](./checking-object-integrity.md)
- [README](./README.md)
