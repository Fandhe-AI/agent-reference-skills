---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/DeletingObjectsfromVersioningSuspendedBuckets.html
---

# Deleting objects from versioning-suspended buckets

## Signature / Usage

### Working with objects in a versioning-suspended bucket

In Amazon S3, you can suspend versioning to stop accruing new versions of the same object in a bucket. You might do this because you only want a single version of an object in a bucket. Or, you might not want to accrue charges for multiple versions. 

When you suspend versioning, existing objects in your bucket do not change. What changes is how Amazon S3 handles objects in future requests. The topics in this section explain various object operations in a versioning-suspended bucket, including adding, retrieving, and deleting objects.

For more information about S3 Versioning, see [Retaining multiple versions of objects with S3 Versioning](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Versioning.html). For more information about retrieving object versions, see [Retrieving object versions from a versioning-enabled bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/RetrievingObjectVersions.html).

### Adding objects to versioning-suspended buckets

You can add objects to versioning-suspended buckets in Amazon S3 to create the object with a null version ID or overwrite any object version with a matching version ID.

After you suspend versioning on a bucket, Amazon S3 automatically adds a `null` version ID to every subsequent object stored thereafter (using `PUT`, `POST`, or `CopyObject`) in that bucket.

The following figure shows how Amazon S3 adds the version ID of `null` to an object when it is added to a version-suspended bucket.

If a null version is already in the bucket and you add another object with the same key, the added object overwrites the original null version. 

If there are versioned objects in the bucket, the version you `PUT` becomes the current version of the object. The following figure shows how adding an object to a bucket that contains versioned objects does not overwrite the object already in the bucket. 

In this case, version 111111 was already in the bucket. Amazon S3 attaches a version ID of null to the object being added and stores it in the bucket. Version 111111 is not overwritten.

If a null version already exists in a bucket, the null version is overwritten, as shown in the following figure.

Although the key and version ID (`null`) of the null version are the same before and after the `PUT`, the contents of the null version originally stored in the bucket are replaced by the contents of the object `PUT` into the bucket.

### Retrieving objects from versioning-suspended buckets

A `GET Object` request returns the current version of an object whether you've enabled versioning on a bucket or not. The following figure shows how a simple `GET` returns the current version of an object.

### Deleting objects from versioning-suspended buckets

You can delete objects from versioning-suspended buckets to remove an object with a null version ID.

If versioning is suspended for a bucket, a `DELETE` request:
- Can only remove an object whose version ID is `null`.
- Doesn't remove anything if there isn't a null version of the object in the bucket.
- Inserts a delete marker into the bucket.

If bucket versioning is suspended, the operation removes the object that has a null `versionId`. If a version ID exists, Amazon S3 inserts a delete marker that becomes the current version of the object. The following figure shows how a simple `DELETE` removes a null version and Amazon S3 inserts a delete marker in its place instead with a `null` version ID.

To permanently delete an object that has a `versionId`, you must include the object’s `versionId` in the request. Since a delete marker doesn't contain any content, you'll lose the content for the `null` version when a delete marker replaces it.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/DeletingObjectVersions.html

```
aws s3api delete-object --bucket {{amzn-s3-demo-bucket1}} --key test.txt --version-id {{versionID}}
```

The following figure shows a bucket that doesn't have a null version. In this case, the `DELETE` removes nothing. Instead, Amazon S3 just inserts a delete marker.

Even in a versioning-suspended bucket, the bucket owner can permanently delete a specified version by including the version ID in the `DELETE` request, unless permissions for the `DELETE` request have been explicitly denied. For example, to deny deletion of any objects that have a `null` version ID, you must explicitly deny the `s3:DeleteObject` and `s3:DeleteObjectVersion` permissions.

The following figure shows that deleting a specified object version permanently removes that version of the object. Only a principal that is allowed `s3:DeleteObjectVersion` can delete a specified object version.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/DeletingObjectsfromVersioningSuspendedBuckets.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/DeletingObjectsfromVersioningSuspendedBuckets.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/VersionSuspendedBehavior.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/VersionSuspendedBehavior.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29): merged as "Working with objects in a versioning-suspended bucket" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/AddingObjectstoVersionSuspendedBuckets.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/AddingObjectstoVersionSuspendedBuckets.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29): merged as "Adding objects to versioning-suspended buckets" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/RetrievingObjectsfromVersioningSuspendedBuckets.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/RetrievingObjectsfromVersioningSuspendedBuckets.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29): merged as "Retrieving objects from versioning-suspended buckets" (decision 2026-12-02).
- Omitted: the **Topics** list of the page "Working with objects in a versioning-suspended bucket", which only links to the three pages merged here.
- Omitted: the diagram images, because this skill does not keep images.
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/DeletingObjectVersions.html (retrieved 2026-12-02): the source pages have no code, so the `delete-object` command with `--version-id` is borrowed from the page "Deleting object versions from a versioning-enabled bucket" of this skill, because the text says that you must include the object's `versionId` in the request to permanently delete it. The pages "Adding objects to versioning-suspended buckets" and "Retrieving objects from versioning-suspended buckets" have no related code in this skill, so they are merged here instead of getting pages of their own.
- Corrected from the official docs: the source says "Only the bucket owner can delete"; https://docs.aws.amazon.com/service-authorization/latest/reference/list_amazons3.html (retrieved 2026-12-01) shows that `s3:DeleteObjectVersion` "Grants permission to remove a specific version of an object", and https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3/service/2006-03-01/s3-2006-03-01.json (api-models-aws commit `5f67801`, retrieved 2026-11-30) shows that to block users or accounts from deleting objects "you must deny them the `s3:DeleteObject`, `s3:DeleteObjectVersion`, and `s3:PutLifeCycleConfiguration` actions".
- Corrected from the official docs: the source says "s3:DeleteObjectVersions"; https://docs.aws.amazon.com/service-authorization/latest/reference/list_amazons3.html (retrieved 2026-12-01) shows s3:DeleteObjectVersion.
- Caution: the borrowed command permanently deletes the object version named by `--version-id`. Because a delete marker has no content, a simple `DELETE` that replaces the `null` version with a delete marker also loses the content of that `null` version.
- The source marks user input placeholders with `{{...}}` (and `{{{{...}}}}` where the value sits inside another placeholder); they are kept verbatim.
- Distance: this page is about object versions in a versioning-suspended Amazon S3 bucket; for Cloudflare R2 see cloudflare-storage, for Google Cloud Storage see gcp-storage, and for Supabase Storage see supabase.

## Related

- [data-protection](./README.md)
- [Retaining multiple versions of objects with S3 Versioning](./versioning.md)
- [How S3 Versioning works](./versioning-workflows.md)
- [Deleting object versions from a versioning-enabled bucket](./deletingobjectversions.md)
- [Working with delete markers](./deletemarker.md)
