---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/put-job-tags.html
---

# Adding job tags to an existing Batch Operations job

## Signature / Usage

You can use the [PutJobTagging](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutJobTagging.html) API operation to add job tags to your existing Amazon S3 Batch Operations jobs. For more information, see the following examples.

[PutJobTagging](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutJobTagging.html) – Replaces the tag set associated with a job.

### Using the AWS CLI

The following is an example of using `s3control put-job-tagging` to add job tags to your S3 Batch Operations job by using the AWS CLI. To use the examples, replace the {{`user input placeholders`}} with your own information.

> [!NOTE]
> If you send this request with an empty tag set, Batch Operations deletes the existing tag set on the object. However, if you use this approach, you are charged for a Tier 1 Request (`PUT`). For more information, see [Amazon S3 pricing](https://aws.amazon.com/s3/pricing).  
> Instead, to delete existing tags for your Batch Operations job, we recommend using the `DeleteJobTagging` operation because it achieves the same result without incurring charges.

1. Identify the job `TAGS` that you want for the job. In this case, you apply two tags, `{{department}}` and `{{FiscalYear}}`, with the values `{{Marketing}}` and `{{2020}}` respectively.

   ```
   read -d '' TAGS <<EOF
   [
     {
       "Key": "{{department}}",
       "Value": "{{Marketing}}"
     },
     {
       "Key": "{{FiscalYear}}",
       "Value": "{{2020}}"
     }
   ]
   EOF
   ```

1. Run the following `put-job-tagging` command with the required parameters:

   ```bash
   aws \
       s3control put-job-tagging \
       --account-id {{123456789012}} \
       --tags "${TAGS//$'\n'/}" \
       --job-id {{Example-e25a-4ed2-8bee-7f8ed7fc2f1c}} \
       --region {{us-east-1}}
   ```

## Notes

- Caution: `PutJobTagging` replaces the whole tag set of the job, so running the example removes any existing job tags other than the two in `TAGS`, which can change what tag-based policies allow (see [Controlling access and labeling jobs using tags](./batch-ops-job-tags.md)). The PutJobTagging API reference (https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutJobTagging.html, retrieved 2026-12-06) says: "To modify the existing tag set, you can either replace the existing tag set entirely, or make changes within the existing tag set by retrieving the existing tag set using GetJobTagging, modify that tag set, and use this operation to replace the tag set with the one you modified."
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/put-job-tags.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/put-job-tags.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-job-tags.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-job-tags.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29): the sentence stating that `PutJobTagging` replaces the tag set is taken verbatim from this page of the same guide.

## Related

- [Performing object operations in bulk with Batch Operations](./batch-ops.md)
- [Controlling access and labeling jobs using tags](./batch-ops-job-tags.md)
- [Getting the tags of a S3 Batch Operations job](./get-job-tags.md)
- [working-with-objects](./README.md)
