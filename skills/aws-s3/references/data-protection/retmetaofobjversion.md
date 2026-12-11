---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/RetMetaOfObjVersion.html
---

# Retrieving the metadata of an object version

## Signature / Usage

If you only want to retrieve the metadata of an object (and not its content), you use the `HEAD` operation. By default, you get the metadata of the most recent version. To retrieve the metadata of a specific object version, you specify its version ID.

**To retrieve the metadata of an object version**

1. Set `versionId` to the ID of the version of the object whose metadata you want to retrieve.

1. Send a `HEAD Object versionId` request.

**Example — Retrieving the metadata of a versioned object**  
The following request retrieves the metadata of version `3HL4kqCxf3vjVBH40Nrjfkd` of `my-image.jpg`.  

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```http
HEAD /my-image.jpg?versionId=3HL4kqCxf3vjVBH40Nrjfkd HTTP/1.1
Host: bucket.s3.amazonaws.com
Date: Wed, 28 Oct 2009 22:32:00 GMT
Authorization: AWS AKIAIOSFODNN7EXAMPLE:0RQf4/cRonhpaBX5sCYVf1bNRuU=
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/RetMetaOfObjVersion.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/RetMetaOfObjVersion.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Adapted (not in the official docs): the Markdown twin of the source puts display line numbers (`1.`, `2.`, ...) at the start of every line of 1 code block; they are removed so the code can be copied as it is (the rendered page shows the same code without them). The code is otherwise unchanged unless another Adapted line says so.
- Omitted: the sample response and the sentence that introduces it ("The following shows a sample response."), because the `x-amz-version-id` in the response (`3HL4kqtJlcpXroDTDmjVBH40Nrjfkd`) is not the version ID in the request it follows (`3HL4kqCxf3vjVBH40Nrjfkd`); making them match would need a value that the source does not show.
- The `Authorization` header value is a sample value shown by the source (`AKIAIOSFODNN7EXAMPLE` is the documentation placeholder access key).
- Distance: this page is about retrieving object version metadata in Amazon S3; for Cloudflare R2 see cloudflare-storage, for Google Cloud Storage see gcp-storage, and for Supabase Storage see supabase.

## Related

- [data-protection](./README.md)
- [Retaining multiple versions of objects with S3 Versioning](./versioning.md)
- [Retrieving object versions from a versioning-enabled bucket](./retrievingobjectversions.md)
