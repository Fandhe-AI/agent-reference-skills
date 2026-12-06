---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/get-job-tags.html
---

# Getting the tags of a S3 Batch Operations job

## Signature / Usage

To retrieve the tags of an Amazon S3 Batch Operations job, you can use the `GetJobTagging` API operation. For more information, see the following examples.

### Using the AWS CLI

The following example gets the tags of a Batch Operations job using the AWS CLI. To use this example, replace the {{`user input placeholders`}} with your own information.

```
aws \
    s3control get-job-tagging \
    --account-id {{123456789012}} \
    --job-id {{Example-e25a-4ed2-8bee-7f8ed7fc2f1c}} \
    --region {{us-east-1}}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/get-job-tags.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/get-job-tags.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)

## Related

- [Performing object operations in bulk with Batch Operations](./batch-ops.md)
- [Controlling access and labeling jobs using tags](./batch-ops-job-tags.md)
- [Adding job tags to an existing Batch Operations job](./put-job-tags.md)
- [working-with-objects](./README.md)
