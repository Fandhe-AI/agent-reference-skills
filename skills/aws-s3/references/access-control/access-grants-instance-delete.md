---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-instance-delete.html
---

# Delete an S3 Access Grants instance

## Signature / Usage

You can delete an Amazon S3 Access Grants instance from an AWS Region in your account. However, before you can delete an S3 Access Grants instance, you must first do the following:
- Delete all resources within the S3 Access Grants instance, including all grants and locations. For more information, see [Delete a grant](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-grant-delete.html) and [Delete a location](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-grant-location.html).
- If you've associated an AWS IAM Identity Center instance with your S3 Access Grants instance, you must disassociate the IAM Identity Center instance. For more information, see [Associate or disassociate your IAM Identity Center instance](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-instance-idc.html).

> [!IMPORTANT]
> If you delete an S3 Access Grants instance, the deletion is permanent and can't be undone. All grantees that were given access through the grants in this S3 Access Grants instance will lose access to your S3 data.

You can delete an S3 Access Grants instance by using the Amazon S3 console, the AWS Command Line Interface (AWS CLI), the Amazon S3 REST API, and the AWS SDKs.

### Using the S3 console

**To delete an S3 Access Grants instance**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Access Grants**.

1. On the **S3 Access Grants** page, choose the Region that contains the S3 Access Grants instance that you want to work with.

1. Choose **View details** for the instance.

1. On the instance details page, choose **Delete instance**.

1. In the dialog box that appears, choose **Delete**. This action can't be undone.

### Using the AWS CLI

To install the AWS CLI, see [Installing the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) in the *AWS Command Line Interface User Guide*.

To use the following example command, replace the `{{user input placeholders}}` with your own information.

> [!NOTE]
> Before you can delete an S3 Access Grants instance, you must first delete all grants and locations created within the S3 Access Grants instance. If you have associated an IAM Identity Center center instance with your S3 Access Grants instance, you must disassociate it first.

**Example – Delete an S3 Access Grants instance**

Adapted (not in the official docs): the last option has no trailing `\`.

```
aws s3control delete-access-grants-instance \
--account-id {{111122223333}} \
--profile {{access-grants-profile}} \
--region {{us-east-2}} \
--endpoint-url https://s3-control.{{us-east-2}}.amazonaws.com

 // No response body
```

### Using the REST API

For information about the Amazon S3 REST API support for deleting an S3 Access Grants instance, see [DeleteAccessGrantsInstance](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteAccessGrantsInstance.html) in the *Amazon Simple Storage Service API Reference*.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-instance-delete.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-instance-delete.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Adapted (not in the official docs): the `\` at the end of the last line of the `delete-access-grants-instance` example is removed so that the shell does not wait for another line.
- Dropped languages: Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- The `delete-access-grants-instance` example permanently deletes the S3 Access Grants instance; keep the `--account-id` target when adapting it.

## Related

- [access-control](./README.md)
- [Managing access with S3 Access Grants](./access-grants.md)
- [Get the details of an S3 Access Grants instance](./access-grants-instance-view.md)
- [List your S3 Access Grants instances](./access-grants-instance-list.md)
- [Associate or disassociate your IAM Identity Center instance](./access-grants-instance-idc.md)
- [Register a location](./access-grants-location-register.md)
- [View the details of a registered location](./access-grants-location-view.md)
- [Update a registered location](./access-grants-location-edit.md)
