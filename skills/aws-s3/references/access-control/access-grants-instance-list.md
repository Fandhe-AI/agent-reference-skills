---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-instance-list.html
---

# List your S3 Access Grants instances

## Signature / Usage

You can list your S3 Access Grants instances, including the instances that have been shared with you through AWS Resource Access Manager (AWS RAM).

You can list your S3 Access Grants instances by using the Amazon S3 console, the AWS Command Line Interface (AWS CLI), the Amazon S3 REST API, and the AWS SDKs.

### Using the S3 console

**To list your S3 Access Grants instances**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Access Grants**.

1. On the **S3 Access Grants** page, choose the Region that contains the S3 Access Grants instance that you want to work with.

1. The **S3 Access Grants** page lists your S3 Access Grants instances and any cross-account instances that have been shared with your account. To view the details of an instance, choose **View details**.

### Using the AWS CLI

To install the AWS CLI, see [Installing the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) in the *AWS Command Line Interface User Guide*.

To use the following example command, replace the `{{user input placeholders}}` with your own information.

**Example – List all S3 Access Grants instances for an account**
This action lists the S3 Access Grants instances for an account. You can only have one S3 Access Grants instance per AWS Region. This action also lists other cross-account S3 Access Grants instances that your account has access to.

```
aws s3control list-access-grants-instances \
 --account-id {{111122223333}} \
 --region {{us-east-2}}
```
### Using the REST API

For information about the Amazon S3 REST API support for managing an S3 Access Grants instance, see the following sections in the *Amazon Simple Storage Service API Reference*:
- [ListAccessGrantsInstances](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_ListAccessGrantsInstances.html)

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-instance-list.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-instance-list.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Omitted: the response of the `list-access-grants-instances` example, because it shows the instance fields at the top level; the S3 Control API model (https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3-control/service/2018-08-20/s3-control-2018-08-20.json, commit `5f67801665323ce243c208079783ed895324e99a` of 2026-11-30; this skill's `references/api/s3-control/`) defines `ListAccessGrantsInstancesResult` with the list `AccessGrantsInstancesList` (and `NextToken`), so the example does not match the response of the operation.
- Dropped languages: Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).

## Related

- [access-control](./README.md)
- [Managing access with S3 Access Grants](./access-grants.md)
- [Getting started with S3 Access Grants](./access-grants-get-started.md)
- [Create an S3 Access Grants instance](./access-grants-instance-create.md)
- [Get the details of an S3 Access Grants instance](./access-grants-instance-view.md)
- [Associate or disassociate your IAM Identity Center instance](./access-grants-instance-idc.md)
- [Delete an S3 Access Grants instance](./access-grants-instance-delete.md)
- [Register a location](./access-grants-location-register.md)
