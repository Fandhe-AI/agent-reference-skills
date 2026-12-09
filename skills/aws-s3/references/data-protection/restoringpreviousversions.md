---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/RestoringPreviousVersions.html
---

# Restoring previous versions

## Signature / Usage

You can use versioning to retrieve previous versions of an object. There are two approaches to doing so:
- Copy a previous version of the object into the same bucket.

  The copied object becomes the current version of that object and all object versions are preserved.
- Permanently delete the current version of the object.

  When you delete the current object version, you, in effect, turn the previous version into the current version of that object.

Because all object versions are preserved, you can make any earlier version the current version by copying a specific version of the object into the same bucket. In the following figure, the source object (ID = 111111) is copied into the same bucket. Amazon S3 supplies a new ID (88778877) and it becomes the current version of the object. So, the bucket has both the original object version (111111) and its copy (88778877). For more information about getting a previous version and then uploading it to make it the current version, see [Retrieving object versions from a versioning-enabled bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/RetrievingObjectVersions.html) and [Uploading objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/upload-objects.html).

A subsequent `GET` retrieves version 88778877.

The following figure shows how deleting the current version (121212) of an object leaves the previous version (111111) as the current object. For more information about deleting an object, see [Deleting a single object](https://docs.aws.amazon.com/AmazonS3/latest/userguide/delete-objects.html).

A subsequent `GET` retrieves version 111111.

> [!NOTE]
> To restore object versions in batches, you can [use the `CopyObject` operation](https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-copy-object.html). The `CopyObject` operation copies each object that is specified in the manifest. However, be aware that objects aren't necessarily copied in the same order as they appear in the manifest. For versioned buckets, if preserving current/non-current version order is important, you should copy all non-current versions first. Then, after the first job is complete, copy the current versions in a subsequent job.

### To restore previous object versions

For more guidance on restoring deleted objects, see [How can I retrieve an Amazon S3 object that was deleted in a versioning-enabled bucket?](https://repost.aws/knowledge-center/s3-undelete-configuration) in the AWS re:Post Knowledge Center.

#### Using the S3 console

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

#### Using the AWS CLI

To restore a previous version by copying it in place, use the `copy-object` command. For the `--copy-source` parameter, specify the version ID of the previous version that you want to restore:

```bash
aws s3api copy-object \
    --bucket {{amzn-s3-demo-bucket}} \
    --key {{my-object.jpg}} \
    --copy-source {{amzn-s3-demo-bucket}}/{{my-object.jpg}}?versionId={{previous-version-id}}
```

This creates a new current version of the object with the content from the specified previous version. Amazon S3 preserves all existing versions.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/RestoringPreviousVersions.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/RestoringPreviousVersions.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Omitted: the diagram images, because this skill does not keep images.
- Omitted: the "Using the AWS SDKs" section (the Python tab with `rollback_object` and the paragraph that introduces it), because `bucket.object_versions.filter(Prefix=object_key)` selects every key that begins with `object_key` (the ListObjectVersions `Prefix` selects "only those keys that begin with the specified prefix", see `../api/s3/operations-3.md`), so the loop would also permanently delete versions of other keys that share the prefix; fixing it would need code that the source does not show.
- Caution: the console steps that delete the current version remove it permanently; the AWS CLI `copy-object` example keeps every existing version and creates a new current version.
- The source marks user input placeholders with `{{...}}` (and `{{{{...}}}}` where the value sits inside another placeholder); they are kept verbatim.
- Distance: this page is about restoring object versions in Amazon S3; for Cloudflare R2 see cloudflare-storage, for Google Cloud Storage see gcp-storage, and for Supabase Storage see supabase.

## Related

- [data-protection](./README.md)
- [Retaining multiple versions of objects with S3 Versioning](./versioning.md)
- [How S3 Versioning works](./versioning-workflows.md)
- [Retrieving object versions from a versioning-enabled bucket](./retrievingobjectversions.md)
- [Deleting object versions from a versioning-enabled bucket](./deletingobjectversions.md)
