---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-location-view.html
---

# View the details of a registered location

## Signature / Usage

You can get the details of a location that's registered in your S3 Access Grants instance by using the Amazon S3 console, the AWS Command Line Interface (AWS CLI), the Amazon S3 REST API, and the AWS SDKs.

### Using the S3 console

**To view the locations registered in your S3 Access Grants instance**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Access Grants**.

1. On the **S3 Access Grants** page, choose the Region that contains the S3 Access Grants instance that you want to work with.

1. Choose **View details** for the instance.

1. On the details page for the instance, choose the **Locations** tab.

1. Find the registered location that you want to view. To filter the list of registered locations, use the search box.

### Using the AWS CLI

To install the AWS CLI, see [Installing the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) in the *AWS Command Line Interface User Guide*.

To use the following example command, replace the `{{user input placeholders}}` with your own information.

**Example – Get the details of a registered location**

```
aws s3control get-access-grants-location \
--account-id {{111122223333}} \
--access-grants-location-id {{default}}
```
Response:

```
{
    "CreatedAt": "{{2023-05-31T18:23:48.107000+00:00}}",
    "AccessGrantsLocationId": "{{default}}",
    "AccessGrantsLocationArn": "arn:aws:s3:{{us-east-2}}:{{111122223333}}:access-grants/default/location/{{default}}",
    "IAMRoleArn": "arn:aws:iam::{{111122223333}}:role/{{accessGrantsTestRole}}"
}
```

**Example – List all of the locations that are registered in an S3 Access Grants instance**
To restrict the results to an S3 prefix or bucket, you can optionally use the `--location-scope s3://{{bucket-and-or-prefix}}` parameter.

```
aws s3control list-access-grants-locations \
--account-id {{111122223333}} \
--region {{us-east-2}}
```
### Using the REST API

For information about the Amazon S3 REST API support for getting the details of a registered location or listing all of the locations that are registered with an S3 Access Grants instance, see the following sections in the *Amazon Simple Storage Service API Reference*:
- [GetAccessGrantsLocation](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetAccessGrantsLocation.html)
- [ListAccessGrantsLocations](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_ListAccessGrantsLocations.html)

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-location-view.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-location-view.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Omitted: the response of the `list-access-grants-locations` example, because it is not valid JSON (no comma after `"LocationScope": "s3://"`, unbalanced braces) and its second entry has the `AccessGrantsLocationId` `...eb456` but an `AccessGrantsLocationArn` ending in `...eb888`; the correct values are not shown in the source (the rendered page, retrieved 2026-12-08, shows the same).
- Dropped languages: Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).

## Related

- [access-control](./README.md)
- [Managing access with S3 Access Grants](./access-grants.md)
- [Associate or disassociate your IAM Identity Center instance](./access-grants-instance-idc.md)
- [Delete an S3 Access Grants instance](./access-grants-instance-delete.md)
- [Register a location](./access-grants-location-register.md)
- [Update a registered location](./access-grants-location-edit.md)
- [Delete a registered location](./access-grants-location-delete.md)
- [Create grants](./access-grants-grant-create.md)
