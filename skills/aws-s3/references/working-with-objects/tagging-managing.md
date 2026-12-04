---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging-managing.html
---

# Managing object tags

## Signature / Usage

This section explains how you can manage object tags using the AWS SDKs for Java and .NET or the Amazon S3 console.

Object tagging gives you a way to categorize storage in general purpose buckets. Each tag is a key-value pair that adheres to the following rules:
- You can associate up to 10 tags with an object. Tags that are associated with an object must have unique tag keys.
- A tag key can be up to 128 Unicode characters in length, and tag values can be up to 256 Unicode characters in length. Amazon S3 object tags are internally represented in UTF-16. Note that in UTF-16, characters consume either 1 or 2 character positions.
- The key and values are case sensitive.

For more information about object tags, see [Tagging your objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-tagging.html). For more information about tag restrictions, see [User-Defined Tag Restrictions](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/allocation-tag-restrictions.html) in the *AWS Billing and Cost Management User Guide*.

### Using the S3 console

**To add tags to an object**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **General purpose buckets**.

1. In the bucket list, choose the name of the bucket that contains the object.

1. Select the check box to the left of the names of the objects you want to change.

1. In the **Actions** menu, choose **Edit tags**.

1. Review the objects listed, and choose **Add tags**.

1. Each object tag is a key-value pair. Enter a **Key** and a **Value**. To add another tag, choose **Add Tag**.

   You can enter up to 10 tags for an object.

1. Choose **Save changes**.

   Amazon S3 adds the tags to the specified objects.

For more information, see also [Viewing object properties in the Amazon S3 console](https://docs.aws.amazon.com/AmazonS3/latest/userguide/view-object-properties.html) and [Uploading objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/upload-objects.html) in this guide.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-tagging.html

```
Project=x
Classification=confidential
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging-managing.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging-managing.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: Java, .NET (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-tagging.html (retrieved 2026-12-02): the source page has no code after the dropped languages, so a snippet from a related page of this skill is borrowed because the page manages object tags and the borrowed example shows a multi-tag key-value set.

## Related

- [working-with-objects](./README.md)
- [tagging-and-policies](./tagging-and-policies.md)
- [add-object-metadata](./add-object-metadata.md)
- [object-tagging](./object-tagging.md)
