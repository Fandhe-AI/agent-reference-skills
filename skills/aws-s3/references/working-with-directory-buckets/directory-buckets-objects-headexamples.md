---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-objects-HeadExamples.html
---

# Determining whether you can access a directory bucket

## Signature / Usage

The following AWS SDK examples show how to use the `HeadBucket` API operation to determine if an Amazon S3 directory bucket exists and if you have permission to access it.

### Using the AWS CLI

The following `head-bucket` example command shows how you can use the AWS CLI to determine if a directory bucket exists and if you have permission to access it. To run this command, replace the user input placeholders with your own information.

```bash
aws s3api head-bucket --bucket {{bucket-base-name}}--{{zone-id}}--x-s3 
```

For more information, see [head-bucket](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/head-bucket.html) in the *AWS CLI Command Reference*.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-objects-HeadExamples.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-objects-HeadExamples.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).

## Related

- [Listing directory buckets](./directory-buckets-objects-listexamples.md)
- [Creating directory buckets in an Availability Zone](./directory-bucket-create.md)
- [working-with-directory-buckets](./README.md)
