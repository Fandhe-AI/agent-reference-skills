---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-objects-generate-presigned-url-Examples.html
---

# Generating presigned URLs to share objects directory bucket

## Signature / Usage

The following code examples show how to generate presigned URLs to share objects from an Amazon S3 directory bucket.

### Using the AWS CLI

The following example command shows how you can use the AWS CLI to generate a presigned URL for an object from Amazon S3. This command generates a presigned URL for an object `{{KEY_NAME}}` from the directory bucket `{{bucket-base-name}}--{{zone-id}}--x-s3`. To run this command, replace the `{{user input placeholders}}` with your own information.

```bash
aws s3 presign s3://{{bucket-base-name}}--{{zone-id}}--x-s3/{{KEY_NAME}} --expires-in 7200
```

For more information, see [presign](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3/presign.html) in the *AWS CLI Command Reference*.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-objects-generate-presigned-url-Examples.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-objects-generate-presigned-url-Examples.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)

## Related

- [working-with-directory-buckets](./README.md)
