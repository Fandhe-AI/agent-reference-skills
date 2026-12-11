---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/ManagingDelMarkers.html
---

# Managing delete markers

## Signature / Usage

### Configuring lifecycle to clean up expired delete markers automatically

An expired object delete marker is one where all object versions are deleted and only a single delete marker remains. If the lifecycle configuration is set to delete current versions, or the `ExpiredObjectDeleteMarker` action is explicitly set, Amazon S3 removes the expired object’s delete marker. For an example, see [Removing expired object delete markers in a versioning-enabled bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/lifecycle-configuration-examples.html#lifecycle-config-conceptual-ex7). 

### Removing delete markers to make an older version current

When you delete an object in a versioning-enabled bucket, all versions remain in the bucket, and Amazon S3 creates a delete marker for the object. To undelete the object, you must delete this delete marker. For more information about versioning and delete markers, see [Retaining multiple versions of objects with S3 Versioning](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Versioning.html).

To delete a delete marker permanently, you must include its version ID in a `DeleteObject versionId` request. The following figure shows how a `DeleteObject versionId` request permanently removes a delete marker.

The effect of removing the delete marker is that a simple `GET` request will now retrieve the current version ID (121212) of the object. 

> [!NOTE]
> If you use a `DeleteObject` request where the current version is a delete marker (without specifying the version ID of the delete marker), Amazon S3 does not delete the delete marker, but instead `PUTs` another delete marker.

To delete a delete marker with a `null` version ID, you must pass the `null` as the version ID in the `DeleteObject` request. The following figure shows how a simple `DeleteObject` request made without a version ID where the current version is a delete marker, removes nothing, but instead adds an additional delete marker with a unique version ID (7498372).

### Using the S3 console

Use the following steps to recover deleted objects that are not folders from your S3 bucket, including objects that are within those folders. 

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the **Buckets** list, choose the name of the bucket that you want.

1. To see a list of the **versions** of the objects in the bucket, choose the **List versions** switch. You'll be able to see the delete markers for deleted objects. 

1. To undelete an object, you must delete the delete marker. Select the check box next to the **delete marker** of the object to recover, and then choose **Delete**.

1. Confirm the deletion on the **Delete objects** page.

   1. For **Permanently delete objects?** enter **permanently delete**.

   1. Choose **Delete objects**.

> [!NOTE]
> You can't use the Amazon S3 console to undelete folders. You must use the AWS CLI or SDK. For examples, see [How can I retrieve an Amazon S3 object that was deleted in a versioning-enabled bucket?](https://aws.amazon.com/premiumsupport/knowledge-center/s3-undelete-configuration/) in the AWS Knowledge Center.

### Using the REST API

**To permanently remove a delete marker**

1. Set `versionId` to the ID of the version to the delete marker you want to remove.

1. Send a `DELETE Object versionId` request.

**Example — Removing a delete marker**  
The following example removes the delete marker for `photo.gif` version 4857693.  

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```http
DELETE /photo.gif?versionId=4857693 HTTP/1.1
Host: bucket.s3.amazonaws.com
Date: Wed, 28 Oct 2009 22:32:00 GMT
Authorization: AWS AKIAIOSFODNN7EXAMPLE:0RQf4/cRonhpaBX5sCYVf1bNRuU=
```

When you delete a delete marker, Amazon S3 includes the following in the response.

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```
204 NoContent 
x-amz-version-id: {{versionID}} 
x-amz-delete-marker: true
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/ManagingDelMarkers.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/ManagingDelMarkers.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Adapted (not in the official docs): the Markdown twin of the source puts display line numbers (`1.`, `2.`, ...) at the start of every line of 2 code blocks; they are removed so the code can be copied as it is (the rendered page shows the same code without them). The code is otherwise unchanged unless another Adapted line says so.
- Omitted: the diagram images, because this skill does not keep images.
- The source marks user input placeholders with `{{...}}` (and `{{{{...}}}}` where the value sits inside another placeholder); they are kept verbatim.
- Omitted: the "Using the AWS SDKs" section (the Python tab with `revive_object` and the paragraph that introduces it), because `list_object_versions(..., Prefix=object_key, MaxKeys=1)` returns the latest entry among every key that begins with `object_key` (the ListObjectVersions `Prefix` selects "only those keys that begin with the specified prefix", see `../api/s3/operations-3.md`), so the example can delete the delete marker of a different key; fixing it would need code that the source does not show.
- Distance: this page is about delete markers in Amazon S3 versioning; for Cloudflare R2 see cloudflare-storage, for Google Cloud Storage see gcp-storage, and for Supabase Storage see supabase.
- Corrected from the official docs: the source says "To delete a delete marker with a `NULL` version ID, you must pass the `NULL` as the version ID in the `DeleteObject` request."; https://docs.aws.amazon.com/AmazonS3/latest/userguide/versioning-workflows.html (retrieved 2026-12-02) shows "If S3 Versioning is not enabled, Amazon S3 sets the value of the version ID to `null`", so the version ID value is the lowercase `null`.

## Related

- [data-protection](./README.md)
- [Retaining multiple versions of objects with S3 Versioning](./versioning.md)
- [How S3 Versioning works](./versioning-workflows.md)
- [Working with delete markers](./deletemarker.md)
- [Deleting object versions from a versioning-enabled bucket](./deletingobjectversions.md)
