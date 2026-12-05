---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingObjects.html
---

# Amazon S3 objects overview

## Signature / Usage

Amazon S3 is an object store that uses unique key-values to store as many objects as you want. You store these objects in one or more buckets, and each object can be up to 50 TB in size. An object consists of the following:

Key  
The name that you assign to an object. You use the object key to retrieve the object. For more information, see [Working with object metadata](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingMetadata.html).

Version ID  
 Within a bucket, a key and version ID uniquely identify an object. The version ID is a string that Amazon S3 generates when you add an object to a bucket. For more information, see [Retaining multiple versions of objects with S3 Versioning](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Versioning.html).

Value  
 The content that you are storing.  
An object value can be any sequence of bytes. Objects can range in size from zero to 50 TB. For more information, see [Uploading objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/upload-objects.html).  
While Amazon S3 documentation commonly references 50 TB object size limit, the actual maximum object size is 53.7 TB (48.8 TiB). This limit is determined by multipart upload constraints: 10,000 maximum parts x 5 GiB per part = 50,000 GiB (53.7 TB)

Metadata  
A set of name-value pairs with which you can store information regarding the object. You can assign metadata, referred to as user-defined metadata, to your objects in Amazon S3. Amazon S3 also assigns system-metadata to these objects, which it uses for managing objects. For more information, see [Working with object metadata](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingMetadata.html).

Subresources  
Amazon S3 uses the subresource mechanism to store object-specific additional information. Because subresources are subordinates to objects, they are always associated with some other entity such as an object or a bucket. For more information, see [Object subresources](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingObjects.html#ObjectAndSubResource).

Access control information  
You can control access to the objects you store in Amazon S3. Amazon S3 supports both the resource-based access control, such as an access control list (ACL) and bucket policies, and user-based access control. For more information about access control, see the following:  
- [Access control in Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-management.html)
- [Identity and Access Management for Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/security-iam.html)
- [Configuring ACLs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/managing-acls.html)
Your Amazon S3 resources (for example, buckets and objects) are private by default. You must explicitly grant permission for others to access these resources. For more information about sharing objects, see [Sharing objects with presigned URLs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/ShareObjectPreSignedURL.html).

Tags  
You can use tags to categorize your stored objects, for access control, or cost allocation. For more information, see [Tagging your objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-tagging.html).

### Object subresources

Amazon S3 defines a set of subresources associated with buckets and objects. Subresources are subordinates to objects. This means that subresources don't exist on their own. They are always associated with some other entity, such as an object or a bucket.

 The following table lists the subresources associated with Amazon S3 objects.

| Subresource | Description |
| --- | --- |
| acl | Contains a list of grants identifying the grantees and the permissions granted. When you create an object, the acl identifies the object owner as having full control over the object. You can retrieve an object ACL or replace it with an updated list of grants. Any update to an ACL requires you to replace the existing ACL. For more information about ACLs, see [Access control list (ACL) overview](https://docs.aws.amazon.com/AmazonS3/latest/userguide/acl-overview.html). |

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingMetadata.html

```http
PUT /Key HTTP/1.1
Host: {{amzn-s3-demo-bucket}}.s3.amazonaws.com
x-amz-meta-nonascii: ÄMÄZÕÑ S3

HEAD /Key HTTP/1.1
Host: {{amzn-s3-demo-bucket}}.s3.amazonaws.com
x-amz-meta-nonascii: =?UTF-8?B?w4PChE3Dg8KEWsODwpXDg8KRIFMz?=

PUT /Key HTTP/1.1
Host: {{amzn-s3-demo-bucket}}.s3.amazonaws.com
x-amz-meta-ascii: AMAZONS3

HEAD /Key HTTP/1.1
Host: {{amzn-s3-demo-bucket}}.s3.amazonaws.com
x-amz-meta-ascii: AMAZONS3
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingObjects.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingObjects.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingMetadata.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because the page introduces the object key and metadata that the borrowed request sets on an object.
- Distance: this page is about Amazon S3 objects; for Cloudflare R2 objects see cloudflare-storage, for Google Cloud Storage objects see gcp-storage, and for Supabase Storage see supabase.
- Caution: the Base64 text in the example `HEAD` response (`w4PChE3Dg8KEWsODwpXDg8KRIFMz`) decodes as UTF-8 to `U+00C3 U+0084 M U+00C3 U+0084 Z U+00C3 U+0095 U+00C3 U+0091 S3`, which is the UTF-8 bytes of `ÄMÄZÕÑ S3` read as ISO-8859-1 and encoded to UTF-8 again; the UTF-8 Base64 of `ÄMÄZÕÑ S3` itself is `w4RNw4Raw5XDkSBTMw==`. The source (https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingMetadata.html, retrieved 2026-12-02) does not state how S3 interprets raw non-US-ASCII bytes in a REST request header, so the example is kept verbatim; that page recommends US-ASCII metadata values when using REST.

## Related

- [working-with-objects](./README.md)
- [object-keys](./object-keys.md)
- [usingmetadata](./usingmetadata.md)
