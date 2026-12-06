---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-managing-jobs.html
---

# Managing S3 Batch Operations jobs

## Signature / Usage

Amazon S3 provides a robust set of tools to help you manage your S3 Batch Operations jobs after you create them. This section describes the operations that you can use to manage and track your jobs by using the Amazon S3 console, AWS Command Line Interface (AWS CLI), AWS SDKs, or Amazon S3 REST API.

### Using the Amazon S3 console to manage your S3 Batch Operations jobs

Using the console, you can manage your S3 Batch Operations jobs. For example, you can:
- View active and queued jobs
- Check the status of a job
- Change a job's priority
- Confirm and run a job
- Clone a job
- Cancel a job

**To manage Batch Operations using the console**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Batch Operations**.

1. Choose the job that you want to manage.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-list-jobs.html

```
aws s3control list-jobs \
    --region {{us-west-2}} \
    --account-id {{account-id}} \
    --job-statuses '["Active","Complete"]' \
    --max-results {{20}}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-managing-jobs.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-managing-jobs.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-list-jobs.html (retrieved 2026-12-02): the source page has no code, so the list-jobs AWS CLI example is borrowed from a related page of this skill.

## Related

- [Performing object operations in bulk with Batch Operations](./batch-ops.md)
- [Listing jobs](./batch-ops-list-jobs.md)
- [Viewing job details](./batch-ops-job-details.md)
- [Assigning job priority](./batch-ops-job-priority.md)
- [working-with-objects](./README.md)
