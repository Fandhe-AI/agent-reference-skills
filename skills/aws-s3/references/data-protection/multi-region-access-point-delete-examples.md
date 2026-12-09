---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/multi-region-access-point-delete-examples.html
---

# Deleting a Multi-Region Access Point

## Signature / Usage

The following procedure explains how to delete a Multi-Region Access Point by using the Amazon S3 console. Be aware that deleting a Multi-Region Access Point doesn't delete the buckets associated with the Multi-Region Access Point. Instead, it only deletes the Multi-Region Access Point itself.

> [!NOTE]
> S3 Multi-Region Access Points using buckets in AWS opt-in Regions is currently only supported through AWS SDKs and the AWS CLI. Control plane operations, including deleting a Multi-Region Access Point, aren't affected by the opt-in status of the Regions that are part of it, so you don't need to enable or disable any opt-in Region before deleting. Only data plane operations through the Multi-Region Access Point require the opt-in Regions to be enabled.

### Using the S3 console

**To delete a Multi-Region Access Point**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Multi-Region Access Points**.

1. Select the option button next to the name of your Multi-Region Access Point.

1. Choose **Delete**.

1. In the **Delete Multi-Region Access Point** dialog box, enter the name of the AWS bucket that you want to delete.

   > [!NOTE]
   > Make sure to enter a valid bucket name. Otherwise, the **Delete** button will be disabled.

1. Choose **Delete** to confirm deletion of your Multi-Region Access Point.

### Using the AWS CLI

You can use the AWS CLI to delete a Multi-Region Access Point. This action does not delete the buckets associated with the Multi-Region Access Point, only the Multi-Region Access Point itself. To use this example command, replace the `{{user input placeholders}}` with your own information.

```bash
aws s3control delete-multi-region-access-point --account-id {{123456789012}} --details Name={{example-multi-region-access-point-name}}
```

## Notes

- Corrected from the official docs: the source says "To delete a Multi-Region Access Point using buckets in an opt-in Region, make sure to specify which AWS opt-in Regions your account can use first. Otherwise, if you try to delete a Multi-Region Access Point that uses buckets in disabled AWS opt-in Regions, you'll receive an error"; https://docs.aws.amazon.com/AmazonS3/latest/userguide/ConfiguringMrapOptInRegions.html (retrieved 2026-12-02) states that control plane operations "aren’t impacted by the opt-in Region status of any Region that is part of your Multi-Region Access Point", that "You also don’t need to disable any active opt-in Regions before deleting a Multi-Region Access Point", that "Control plane requests for Multi-Region Access Points will work, even if you haven't opted in to any Regions", and that data plane operations require the opt-in Regions to be enabled.

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/multi-region-access-point-delete-examples.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/multi-region-access-point-delete-examples.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Caution: `delete-multi-region-access-point` deletes the Multi-Region Access Point itself and cannot be undone; the source says that the associated buckets are not deleted. Check `--account-id` and `--details Name=` before running it.
- Source inconsistency: the console procedure says to enter the name of the "AWS bucket" in the **Delete Multi-Region Access Point** dialog box, while the procedure deletes a Multi-Region Access Point and the page says that deleting a Multi-Region Access Point doesn't delete the buckets associated with it.

## Related

- [data-protection](./README.md)
- [Creating Multi-Region Access Points](./creatingmultiregionaccesspoints.md)
- [Create an Amazon S3 Multi-Region Access Point](./multi-region-access-point-create-examples.md)
- [Viewing Amazon S3 Multi-Region Access Points configuration details](./multi-region-access-point-view-examples.md)
- [Multi-Region Access Point restrictions and limitations](./multiregionaccesspointrestrictions.md)
