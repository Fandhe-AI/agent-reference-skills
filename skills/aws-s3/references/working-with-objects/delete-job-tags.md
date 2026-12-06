---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/delete-job-tags.html
---

# Deleting the tags from an S3 Batch Operations job

## Signature / Usage

You can use these examples to delete the tags from an Amazon S3 Batch Operations job.

### Using the AWS CLI

The following example deletes the tags from a Batch Operations job using the AWS CLI.

```
aws \
    s3control delete-job-tagging \
    --account-id {{123456789012}} \
    --job-id {{Example-e25a-4ed2-8bee-7f8ed7fc2f1c}} \
    --region {{us-east-1}}
```

### Delete the job tags of a Batch Operations job

To delete the tags of an S3 Batch Operations job using the AWS SDK for Java, you can use the S3Control client with the job ID to remove all tags associated with the batch operations job.

For examples of how to delete job tags with the AWS SDK for Java, see [Delete tags from a batch job](https://docs.aws.amazon.com/AmazonS3/latest/API/s3-control_example_s3-control_DeleteJobTagging_section.html) in the *Amazon S3 API Reference*.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/delete-job-tags.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/delete-job-tags.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)

## Related

- [Performing object operations in bulk with Batch Operations](./batch-ops.md)
- [Controlling access and labeling jobs using tags](./batch-ops-job-tags.md)
- [Getting the tags of a S3 Batch Operations job](./get-job-tags.md)
- [working-with-objects](./README.md)
