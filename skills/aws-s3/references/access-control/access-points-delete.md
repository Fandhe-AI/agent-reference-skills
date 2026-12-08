---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-delete.html
---

# Delete your access point for a general purpose bucket

## Signature / Usage

This section explains how to delete your access point for a general purpose bucket using the AWS Management Console, AWS Command Line Interface, or REST API.

### Using the S3 console

**To delete for your access points in your AWS account**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the navigation bar on the top of the page, choose the name of the currently displayed AWS Region. Next, choose the Region that you want to list access points for. 

1. In the navigation pane on the left side of the console, choose **Access Points**.

1. (Optional) Search for access points by name. Only access points in your selected AWS Region will appear here.

1. Choose the name of the access point you want to manage or use.

1. From the **Access Point** page, select **Delete** to delete the access point you've selected.

1. To confirm deletion, type the name of the access point and choose **Delete**.

### Using the AWS CLI

The following `delete-access-point` example command shows how you can use the AWS CLI to delete your access point.

The following command deletes the access point {{my-access-point}} for AWS account {{111122223333}}.

```bash
aws s3control delete-access-point --name {{my-access-point}} --account-id {{111122223333}}      
```

For more information and examples, see [delete-access-point](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3control/delete-access-point.html) in the *AWS CLI Command Reference*.

### Using the REST API

You can use the REST API to view details for your access point. For more information, see [DeleteAccessPoint](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteAccessPoint.html) in the *Amazon Simple Storage Service API Reference*.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-delete.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-delete.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Source inconsistency: the source says "You can use the REST API to view details for your access point"; the linked https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteAccessPoint.html (retrieved 2026-12-08) states that the operation "Deletes the specified access point", which is what this page describes.
- The `delete-access-point` command deletes the access point; when adapting the example, keep the `--name` and `--account-id` targets.

## Related

- [README](./README.md)
- [Managing access to shared datasets with access points](./access-points.md)
- [View details for your access point for general purpose buckets](./access-points-details.md)
- [List objects through an access point for a general purpose bucket](./list-object-ap.md)
