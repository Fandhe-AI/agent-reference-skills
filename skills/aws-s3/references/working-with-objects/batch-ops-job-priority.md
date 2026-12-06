---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-job-priority.html
---

# Assigning job priority

## Signature / Usage

You can assign each Amazon S3 Batch Operations job a numeric priority, which can be any positive integer. S3 Batch Operations prioritizes jobs according to the assigned priority. Jobs with a higher priority (or a higher numeric value for the priority parameter) are evaluated first. Priority is determined in descending order. For example, a job queue with a priority value of 10 is given scheduling preference over a job queue with a priority value of 1. 

You can change a job's priority while the job is running. If you submit a new job with a higher priority while a job is running, the lower-priority job can pause to allow the higher-priority job to run.

Changing a job's priority doesn't affect the job's processing speed.

> [!NOTE]
> S3 Batch Operations honors job priorities on a best-effort basis. Although jobs with higher priorities generally take precedence over jobs with lower priorities, Amazon S3 doesn't guarantee strict ordering of jobs.

### Using the S3 console

**How to update job priority in the Amazon S3 console**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Batch Operations**.

1. Select the specific job that you would like to manage.

1. Choose **Action**. In the dropdown list, choose **Update priority**.

### Using the AWS CLI

The following example updates the job priority by using the AWS CLI. A higher number indicates a higher execution priority. To use the following example command, replace the {{`user input placeholders`}} with your own information.

```
aws s3control update-job-priority \
    --region {{us-west-2}} \
    --account-id {{account-id}} \
    --priority {{98}} \
    --job-id {{00e123a4-c0d8-41f4-a0eb-b46f9ba5b07c}}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-job-priority.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-job-priority.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)

## Related

- [Performing object operations in bulk with Batch Operations](./batch-ops.md)
- [Managing S3 Batch Operations jobs](./batch-ops-managing-jobs.md)
- [Tracking job status and completion reports](./batch-ops-job-status.md)
- [working-with-objects](./README.md)
