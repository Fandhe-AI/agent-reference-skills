---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-objects-listobjectsExamples.html
---

# Listing objects from a directory bucket

## Signature / Usage

The following code examples show how to list objects in an Amazon S3 directory bucket by using the `ListObjectsV2` API operation.

### Using the AWS CLI

The following `list-objects-v2` example command shows how you can use the AWS CLI to list objects from Amazon S3. This command lists objects from the directory bucket `{{bucket-base-name}}--{{zone-id}}--x-s3`. To run this command, replace the `{{user input placeholders}}` with your own information.

```bash
aws s3api list-objects-v2 --bucket {{bucket-base-name}}--{{zone-id}}--x-s3
```

For more information, see [list-objects-v2](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/list-objects-v2.html) in the *AWS CLI Command Reference*.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-objects-listobjectsExamples.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-objects-listobjectsExamples.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)

## Related

- [working-with-directory-buckets](./README.md)
