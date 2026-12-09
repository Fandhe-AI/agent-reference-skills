---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/multi-region-access-point-view-examples.html
---

# Viewing Amazon S3 Multi-Region Access Points configuration details

## Signature / Usage

The following example demonstrates how to view Multi-Region Access Point configuration details by using the Amazon S3 console.

### Using the S3 console

**To view a Multi-Region Access Point**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Multi-Region Access Points**.

1. Choose the name of the Multi-Region Access Point for which you want to view the configuration details.
   - The **Properties** tab lists all of the buckets that are associated with your Multi-Region Access Point, the creation date, the Amazon Resource Name (ARN), and the alias. The AWS account ID column also lists any buckets owned by external accounts that are associated with your Multi-Region Access Point.
   - The **Permissions** tab lists the Block Public Access settings that are applied to the buckets associated with this Multi-Region Access Point. You can also view the Multi-Region Access Point policy for your Multi-Region Access Point, if you’ve created one. The **Info** alert on the **Permissions** page also lists all the buckets (in your account and other accounts) for this Multi-Region Access Point that have the **Public Access is blocked** setting enabled.
   - The **Replication and failover** tab provides a map view of the buckets that are associated with your Multi-Region Access Point and the Regions that the buckets reside int. If there are buckets from another account that you don’t have permission to pull data from, the Region will be marked in red on the **Replication summary** map, indicating that it is an **AWS Region with errors getting replication status**.

     > [!NOTE]
     > To retrieve replication status information from a bucket in an external account, the bucket owner must grant you the `s3:GetBucketReplication` permission in their bucket policy.

     This tab also provides the replication metrics, replication rules, and failover statuses for the Regions that are used with your Multi-Region Access Point.

### Using the AWS CLI

You can use the AWS CLI to view the configuration details for a Multi-Region Access Point.

The following AWS CLI example gets your current Multi-Region Access Point configuration. To use this example command, replace the `{{user input placeholders}}` with your own information.

Adapted (not in the official docs): the `--name` value is the Multi-Region Access Point name placeholder instead of the bucket name placeholder.

```bash
aws s3control get-multi-region-access-point --account-id {{111122223333}} --name {{multi-region-access-point-name}}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/multi-region-access-point-view-examples.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/multi-region-access-point-view-examples.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Corrected from the official docs: the `--name` of `get-multi-region-access-point` is the name of the Multi-Region Access Point (Amazon S3 API Reference, https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetMultiRegionAccessPoint.html, retrieved 2026-12-09); the source's bucket name placeholder is replaced with `{{multi-region-access-point-name}}`.
- Corrected from the official docs: the source heading of the console procedure reads "To create a Multi-Region Access Point"; the procedure views configuration details, so it reads "To view a Multi-Region Access Point".

## Related

- [data-protection](./README.md)
- [Creating Multi-Region Access Points](./creatingmultiregionaccesspoints.md)
- [Create an Amazon S3 Multi-Region Access Point](./multi-region-access-point-create-examples.md)
- [Deleting a Multi-Region Access Point](./multi-region-access-point-delete-examples.md)
- [Using Multi-Region Access Points with supported API operations](./mrapoperations.md)
