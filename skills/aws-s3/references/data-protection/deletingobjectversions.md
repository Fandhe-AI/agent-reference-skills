---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/DeletingObjectVersions.html
---

# Deleting object versions from a versioning-enabled bucket

## Signature / Usage

You can delete object versions from Amazon S3 buckets whenever you want. You can also define lifecycle configuration rules for objects that have a well-defined lifecycle to request Amazon S3 to expire current object versions or permanently remove noncurrent object versions. When your bucket has versioning enabled or the versioning is suspended, the lifecycle configuration actions work as follows:
- The `Expiration` action applies to the current object version. In a versioning-enabled bucket, instead of deleting the current object version, Amazon S3 retains the current version as a noncurrent version by adding a *delete marker*, which then becomes the current version. In a versioning-suspended bucket, Amazon S3 creates a delete marker with null as the version ID. This delete marker replaces any object version with a null version ID in the version hierarchy, which effectively deletes the object.
- The `NoncurrentVersionExpiration` action applies to noncurrent object versions, and Amazon S3 permanently removes these object versions. You cannot recover permanently removed objects.

For more information about S3 Lifecycle, see [Managing the lifecycle of objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lifecycle-mgmt.html) and [Examples of S3 Lifecycle configurations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/lifecycle-configuration-examples.html).

To see how many current and noncurrent object versions that your buckets have, you can use Amazon S3 Storage Lens metrics. S3 Storage Lens is a cloud-storage analytics feature that you can use to gain organization-wide visibility into object-storage usage and activity. For more information, see [Using S3 Storage Lens to optimize your storage costs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-optimize-storage.html?icmpid=docs_s3_user_guide_DeletingObjectVersions.html). For a complete list of metrics, see [S3 Storage Lens metrics glossary](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_metrics_glossary.html?icmpid=docs_s3_user_guide_replication.html).

> [!NOTE]
> Normal Amazon S3 rates apply for every version of an object that is stored and transferred, including noncurrent object versions. For more information, see [Amazon S3 pricing](https://aws.amazon.com/s3/pricing/).

### Delete request use cases

A `DELETE` request has the following use cases:
- When versioning is enabled, a simple `DELETE` cannot permanently delete an object. (A simple `DELETE` request is a request that doesn't specify a version ID.) Instead, Amazon S3 inserts a delete marker in the bucket, and that marker becomes the current version of the object with a new ID. 

  When you try to `GET` an object whose current version is a delete marker, Amazon S3 behaves as though the object has been deleted (even though it has not been erased) and returns a 404 error. For more information, see [Working with delete markers](https://docs.aws.amazon.com/AmazonS3/latest/userguide/DeleteMarker.html).

  The following figure shows that a simple `DELETE` does not actually remove the specified object. Instead, Amazon S3 inserts a delete marker.  
- To delete versioned objects permanently, you must use `DELETE Object versionId`.

  The following figure shows that deleting a specified object version permanently removes that object.  

### To delete object versions

You can delete object versions in Amazon S3 using the console, AWS SDKs, the REST API, or the AWS Command Line Interface.

#### Using the S3 console

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the **Buckets** list, choose the name of the bucket that contains the object.

1. In the **Objects** list, choose the name of the object.

1. Choose **Versions**.

   Amazon S3 shows all the versions for the object.

1. Select the check box next to the **Version ID** for the versions that you want to permanently delete.

1. Choose **Delete**.

1. In **Permanently delete objects?**, enter **permanently delete**.

   > [!WARNING]
   > When you permanently delete an object version, the action cannot be undone.

1. Choose **Delete objects**.

   Amazon S3 deletes the object version.

#### Using the AWS SDKs

For examples of deleting objects using the AWS SDKs for Java, .NET, and PHP, see [Deleting Amazon S3 objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/DeletingObjects.html). The examples for deleting objects in nonversioned and versioning-enabled buckets are the same. However, for versioning-enabled buckets, Amazon S3 assigns a version number. Otherwise, the version number is null. 

For information about using other AWS SDKs, see the [AWS Developer Center](https://aws.amazon.com/code/). 

#### Using the REST API

**To delete a specific version of an object**
- In a `DELETE`, specify a version ID.

**Example — Deleting a specific version**  
The following example deletes version `UIORUnfnd89493jJFJ` of `photo.gif`.  

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```http
DELETE /photo.gif?versionId=UIORUnfnd89493jJFJ HTTP/1.1 
Host: bucket.s3.amazonaws.com
Date: Wed, 12 Oct 2009 17:50:00 GMT
Authorization: AWS AKIAIOSFODNN7EXAMPLE:xQE0diMbLRepdf3YB+FIEXAMPLE=
Content-Type: text/plain
Content-Length: 0
```

#### Using the AWS CLI

The following command deletes an object named test.txt from a bucket named `{{amzn-s3-demo-bucket1}}`. To remove a specific version of an object, you must have permission for `s3:DeleteObjectVersion` and you must use the version Id subresource.

```
aws s3api delete-object --bucket {{amzn-s3-demo-bucket1}} --key test.txt --version-id {{versionID}}
```

For more information about `delete-object` see [delete-object](https://docs.aws.amazon.com/cli/latest/reference/s3api/delete-object.html) in the *AWS CLI Command Reference*.

For more information about deleting object versions, see the following topics:
- [Working with delete markers](https://docs.aws.amazon.com/AmazonS3/latest/userguide/DeleteMarker.html)
- [Removing delete markers to make an older version current](https://docs.aws.amazon.com/AmazonS3/latest/userguide/ManagingDelMarkers.html#RemDelMarker)
- [Deleting an object from an MFA delete-enabled bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingMFADelete.html)

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/DeletingObjectVersions.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/DeletingObjectVersions.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Adapted (not in the official docs): the Markdown twin of the source puts display line numbers (`1.`, `2.`, ...) at the start of every line of 1 code block; they are removed so the code can be copied as it is (the rendered page shows the same code without them). The code is otherwise unchanged unless another Adapted line says so.
- Omitted: the diagram images, because this skill does not keep images.
- Corrected from the official docs: the source says "Instead of deleting the current object version, Amazon S3 retains the current version as a noncurrent version by adding a *delete marker*, which then becomes the current version."; https://docs.aws.amazon.com/AmazonS3/latest/userguide/lifecycle-expire-general-considerations.html (retrieved 2026-12-02) shows, for a "Versioning-suspended bucket", that "Amazon S3 creates a delete marker with null as the version ID. This delete marker replaces any object version with a null version ID in the version hierarchy, which effectively deletes the object."
- Corrected from the official docs: the source says "must be the bucket owner"; https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3/service/2006-03-01/s3-2006-03-01.json (api-models-aws commit `5f67801`, retrieved 2026-11-30) shows, in the `DeleteObject` documentation, "To delete a specific version of an object from a versioning-enabled bucket, you must have the `s3:DeleteObjectVersion` permission."
- Omitted: the Python tab (the paragraph that introduces `permanently_delete_object` and its code), because `bucket.object_versions.filter(Prefix=object_key).delete()` selects every key that begins with `object_key` (the ListObjectVersions `Prefix` selects "only those keys that begin with the specified prefix", see `../api/s3/operations-3.md`), so it would also permanently delete all versions of other keys that share the prefix; fixing it would need code that the source does not show.
- The source marks user input placeholders with `{{...}}` (and `{{{{...}}}}` where the value sits inside another placeholder); they are kept verbatim.
- Distance: this page is about deleting object versions in Amazon S3; for Cloudflare R2 see cloudflare-storage, for Google Cloud Storage see gcp-storage, and for Supabase Storage see supabase.

## Related

- [data-protection](./README.md)
- [Retaining multiple versions of objects with S3 Versioning](./versioning.md)
- [How S3 Versioning works](./versioning-workflows.md)
- [Working with delete markers](./deletemarker.md)
- [Managing delete markers](./managingdelmarkers.md)
- [Deleting an object from an MFA delete-enabled bucket](./usingmfadelete.md)
