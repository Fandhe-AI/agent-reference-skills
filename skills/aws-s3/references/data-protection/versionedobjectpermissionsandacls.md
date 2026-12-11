---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/VersionedObjectPermissionsandACLs.html
---

# Configuring versioned object permissions

## Signature / Usage

Permissions for objects in Amazon S3 are set at the version level. Each version has its own object owner. The AWS account that creates the object version is the owner. So, you can set different permissions for different versions of the same object. To do so, you must specify the version ID of the object whose permissions you want to set in a `PUT Object versionId acl` request. For a detailed description and instructions on using ACLs, see [Identity and Access Management for Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/security-iam.html).

Text taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/about-object-ownership.html

> [!NOTE]
> By default, Object Ownership is set to the Bucket owner enforced setting and all ACLs are disabled. When ACLs are disabled, the bucket owner owns all the objects in the bucket and manages access to data exclusively using access management policies.

Likewise, to get the permissions of a specific object version, you must specify its version ID in a `GET Object versionId acl` request. You need to include the version ID because, by default, `GET Object acl` returns the permissions of the current version of the object. 

**Example — Retrieving the permissions for a specified object version**  
In the following example, Amazon S3 returns the permissions for the key, `my-image.jpg`, version ID, `DVBH40Nr8X8gUMLUo`.  

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```http
GET /my-image.jpg?versionId=DVBH40Nr8X8gUMLUo&acl HTTP/1.1
Host: bucket.s3.amazonaws.com
Date: Wed, 28 Oct 2009 22:32:00 GMT
Authorization: AWS AKIAIOSFODNN7EXAMPLE:0RQf4/cRonhpaBX5sCYVf1bNRuU
```

For more information, see [GetObjectAcl](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTObjectGETacl.html) in the *Amazon Simple Storage Service API Reference*.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/VersionedObjectPermissionsandACLs.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/VersionedObjectPermissionsandACLs.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Adapted (not in the official docs): the Markdown twin of the source puts display line numbers (`1.`, `2.`, ...) at the start of every line of 1 code block; they are removed so the code can be copied as it is (the rendered page shows the same code without them). The code is otherwise unchanged unless another Adapted line says so.
- Text taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/about-object-ownership.html (retrieved 2026-12-02): the note before the example quotes, verbatim, the second and third sentences of that page's first paragraph, which state the default Object Ownership setting (Bucket owner enforced).
- Omitted: the "Example — Setting permissions for an object version" paragraph and its `PUT Object versionId acl` request, because the grantee canonical user ID in the paragraph (`b4bf1b36...`) is not the grantee ID in the request body (`a9a7b886...`); making them match would need a value that the source does not show. The `GET Object versionId acl` example remains.
- The `Authorization` header value is a sample value shown by the source (`AKIAIOSFODNN7EXAMPLE` is the documentation placeholder access key).
- Distance: this page is about object version permissions (ACLs) in Amazon S3; for Cloudflare R2 see cloudflare-storage, for Google Cloud Storage see gcp-storage, and for Supabase Storage see supabase.

## Related

- [data-protection](./README.md)
- [Retaining multiple versions of objects with S3 Versioning](./versioning.md)
- [Retrieving object versions from a versioning-enabled bucket](./retrievingobjectversions.md)
