---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/intelligent-tiering.html
---

# Managing storage costs with Amazon S3 Intelligent-Tiering

## Signature / Usage

The S3 Intelligent-Tiering storage class is designed to optimize storage costs by automatically moving data to the most cost-effective access tier when access patterns change, without operational overhead or impact on performance. For a small monthly object monitoring and automation charge, S3 Intelligent-Tiering monitors access patterns and automatically moves objects that have not been accessed to lower-cost access tiers.

S3 Intelligent-Tiering delivers automatic storage cost savings in three low latency and high throughput access tiers. For data that can be accessed asynchronously, you can choose to activate automatic archiving capabilities within the S3 Intelligent-Tiering storage class. There are no retrieval charges in S3 Intelligent-Tiering. If an object in the Infrequent Access tier or Archive Instant Access tier is accessed later, it is automatically moved back to the Frequent Access tier. No additional tiering charges apply when objects are moved between access tiers within the S3 Intelligent-Tiering storage class.

S3 Intelligent-Tiering is the recommended storage class for data with unknown, changing, or unpredictable access patterns, independent of object size or retention period, such as data lakes, data analytics, and new applications.

To store new objects in S3 Intelligent-Tiering, specify the storage class when you upload them, or set S3 Intelligent-Tiering as the default storage class of the bucket. For more information, see [Setting the default storage class for a bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-default-storage-class.html). To move existing objects to S3 Intelligent-Tiering, use an S3 Lifecycle configuration. For more information, see [Transitioning objects using Amazon S3 Lifecycle](https://docs.aws.amazon.com/AmazonS3/latest/userguide/lifecycle-transition-general-considerations.html).

 The S3 Intelligent-Tiering storage class supports all Amazon S3 features, including the following:
- S3 Inventory, for verifying the access tier of objects
- S3 Replication, for replicating data to any AWS Region
- S3 Storage Lens, for viewing storage usage and activity metrics
- Server-side encryption, for protecting object data
- S3 Object Lock, for preventing accidental deletion of data
- AWS PrivateLink, for accessing Amazon S3 through a private endpoint in a virtual private cloud (VPC)

For information about using S3 Intelligent-Tiering, see the following sections:

**Topics**
- [How S3 Intelligent-Tiering works](https://docs.aws.amazon.com/AmazonS3/latest/userguide/intelligent-tiering-overview.html)
- [Using S3 Intelligent-Tiering](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-intelligent-tiering.html)
- [Managing S3 Intelligent-Tiering](https://docs.aws.amazon.com/AmazonS3/latest/userguide/intelligent-tiering-managing.html)

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-intelligent-tiering.html

Adapted (not in the official docs): removed the stray "(http://amazonaws.com/)" link text that the source rendering appended to the `Host` header value.

```http
PUT /my-image.jpg HTTP/1.1
Host: myBucket.s3.<Region>.amazonaws.com
Date: Wed, 1 Sep 2021 17:50:00 GMT
Authorization: authorization string
Content-Type: image/jpeg
Content-Length: 11434
Expect: 100-continue
x-amz-storage-class: INTELLIGENT_TIERING
```

## Notes
- Adapted from the official docs: the `Host` header value in the request example had the link text `(http://amazonaws.com/)` appended by the page rendering; it is removed so the example is a valid HTTP header.

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/intelligent-tiering.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/intelligent-tiering.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-intelligent-tiering.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because the page describes S3 Intelligent-Tiering, and the borrowed request uploads an object into the S3 Intelligent-Tiering storage class.

## Related

- [README](./README.md)
