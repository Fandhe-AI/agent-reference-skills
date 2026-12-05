---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/list-mpu.html
---

# Listing multipart uploads

## Signature / Usage

You can use the AWS CLI, REST API, or AWS SDKs, to retrieve a list of in-progress multipart uploads in Amazon S3. You can use the multipart upload to programmatically upload a single object to Amazon S3. Multipart uploads move objects into Amazon S3 by moving a portion of an object's data at a time. For more general information about multipart uploads, see [Uploading and copying objects using multipart upload in Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpuoverview.html). 

For an end-to-end procedure on uploading an object with multipart upload with an additional checksum, see [Tutorial: Upload an object through multipart upload and verify its data integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/tutorial-s3-mpu-additional-checksums.html).

The following section show how to list in-progress multipart uploads with the AWS Command Line Interface, the Amazon S3 REST API, and AWS SDKs.

### Listing multipart uploads using the AWS CLI

The following sections in the AWS Command Line Interface describe the operations for listing multipart uploads. 
- [list-parts](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/list-parts.html)‐list the uploaded parts for a specific multipart upload.
- [list-multipart-uploads](https://docs.aws.amazon.com/cli/latest/reference/s3api/list-multipart-uploads.html)‐list in-progress multipart uploads.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/tutorial-s3-mpu-additional-checksums.html

```bash
aws s3api list-parts --bucket {{amzn-s3-demo-bucket1}} --key '{{census_data_file}}' --upload-id {{<your-upload-id>}} --query '{Parts: Parts[*].{PartNumber: PartNumber, ETag: ETag, ChecksumSHA256: ChecksumSHA256}}' --output json > parts.json
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/list-mpu.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/list-mpu.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: .NET, Java, PHP (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/tutorial-s3-mpu-additional-checksums.html (retrieved 2026-12-02): the donor page shows the `list-parts` command that this page links in its AWS CLI section.

## Related

- [Using multipart upload](./mpuoverview.md)
- [Uploading an object using multipart upload](./mpu-upload-object.md)
- [Upload an object through multipart upload and verify its data integrity](./tutorial-s3-mpu-additional-checksums.md)
- [README](./README.md)
