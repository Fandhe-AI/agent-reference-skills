---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/RetrievingObjectVersions.html
---

# Retrieving object versions from a versioning-enabled bucket

## Signature / Usage

Versioning in Amazon S3 is a way of keeping multiple variants of an object in the same bucket. A simple `GET` request retrieves the current version of an object. The following figure shows how `GET` returns the current version of the object, `photo.gif`.

To retrieve a specific version, you have to specify its version ID. The following figure shows that a `GET versionId` request retrieves the specified version of the object (not necessarily the current one).

You can retrieve object versions in Amazon S3 using the console, AWS SDKs, or REST API.

> [!NOTE]
> To access object versions older than 300 versions, you must use the AWS CLI or the object's URL.

### Using the S3 console

You can restore a previous version of an object using the Amazon S3 console by deleting the current version. Deleting the current version makes the previous version the new current version.

**To restore a previous version by deleting the current version**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the **Buckets** list, choose the name of the bucket that contains the object.

1. In the **Objects** list, choose the name of the object.

1. Choose **Versions**.

   Amazon S3 shows all the versions for the object.

1. Select the check box next to the **Version ID** of the current (latest) version that you want to delete.

1. Choose **Delete**.

1. In the **Delete objects** dialog box, enter **permanently delete**, and then choose **Delete objects**.

   After you delete the current version, the previous version becomes the current version.

**To download a previous version**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the **Buckets** list, choose the name of the bucket that contains the object.

1. In the **Objects** list, choose the name of the object.

1. Choose **Versions**.

   Amazon S3 shows all the versions for the object.

1. Select the check box next to the **Version ID** for the versions that you want to retrieve.

1. Choose **Actions**, choose **Download**, and save the object.

You also can view, download, and delete object versions in the object overview panel. For more information, see [Viewing object properties in the Amazon S3 console](https://docs.aws.amazon.com/AmazonS3/latest/userguide/view-object-properties.html).

> [!NOTE]
> To copy a previous version in place (making it the new current version), use the AWS CLI or AWS SDKs — this approach isn't available in the Amazon S3 console. For an example, see the AWS CLI tab.

> [!IMPORTANT]
> You can undelete an object only if it was deleted as the latest (current) version. You can't undelete a previous version of an object that was deleted. For more information, see [Retaining multiple versions of objects with S3 Versioning](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Versioning.html).

### Using the AWS SDKs

The examples for uploading objects in nonversioned and versioning-enabled buckets are the same. However, for versioning-enabled buckets, Amazon S3 assigns a version number. Otherwise, the version number is null.

For examples of downloading objects using AWS SDKs for Java, .NET, and PHP, see [Downloading objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/download-objects.html).

For examples of listing the version of objects using AWS SDKs for .NET and Rust, see [List the version of objects in an Amazon S3 bucket](https://docs.aws.amazon.com/code-library/latest/ug/s3_example_s3_ListObjectVersions_section.html).

### Using the REST API

**To retrieve a specific object version**

1. Set `versionId` to the ID of the version of the object that you want to retrieve.

1. Send a `GET Object versionId` request.

**Example — Retrieving a versioned object**  
The following request retrieves version `L4kqtJlcpXroDTDmpUMLUo` of `my-image.jpg`.  

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```http
GET /my-image.jpg?versionId=L4kqtJlcpXroDTDmpUMLUo HTTP/1.1
Host: bucket.s3.amazonaws.com
Date: Wed, 28 Oct 2009 22:32:00 GMT
Authorization: AWS AKIAIOSFODNN7EXAMPLE:0RQf4/cRonhpaBX5sCYVf1bNRuU=
```

You can retrieve just the metadata of an object (not the content). For information, see [Retrieving the metadata of an object version](https://docs.aws.amazon.com/AmazonS3/latest/userguide/RetMetaOfObjVersion.html).

For information about restoring a previous object version, see [Restoring previous versions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/RestoringPreviousVersions.html).

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/RetrievingObjectVersions.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/RetrievingObjectVersions.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Adapted (not in the official docs): the Markdown twin of the source puts display line numbers (`1.`, `2.`, ...) at the start of every line of 1 code block; they are removed so the code can be copied as it is (the rendered page shows the same code without them). The code is otherwise unchanged unless another Adapted line says so.
- Omitted: the diagram images, because this skill does not keep images.
- The `Note` in the console section says "For an example, see the AWS CLI tab"; the page has no tabs, and the AWS CLI example that copies a previous version in place is on [Restoring previous versions](./restoringpreviousversions.md).
- Distance: this page is about retrieving object versions in Amazon S3; for Cloudflare R2 see cloudflare-storage, for Google Cloud Storage see gcp-storage, and for Supabase Storage see supabase.

## Related

- [data-protection](./README.md)
- [Retaining multiple versions of objects with S3 Versioning](./versioning.md)
- [How S3 Versioning works](./versioning-workflows.md)
- [Restoring previous versions](./restoringpreviousversions.md)
- [Retrieving the metadata of an object version](./retmetaofobjversion.md)
