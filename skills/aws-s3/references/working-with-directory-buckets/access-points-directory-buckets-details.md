---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets-details.html
---

# View details for your access points for directory buckets

## Signature / Usage

This section explains how to view details for your access point for directory buckets using the AWS Management Console, AWS CLI, AWS SDKs, or REST API.

### Using the S3 console

View details of an access point for directory buckets to see the following information about the access point and the associated directory bucket:
- Properties:
  - Directory bucket name
  - Directory bucket owner account ID
  - AWS Region
  - Directory bucket location type
  - Directory bucket location name
  - Creation date of access point
  - Network origin
  - VPC ID
  - S3 URI
  - Access point ARN
  - Access point alias
- Permissions:
  - IAM external access analyzer findings
  - Access point scope
  - Access point policy

**To view details for your access point in your AWS account**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the navigation bar on the top of the page, choose the name of the currently displayed AWS Region. Next, choose the Region that you want to list access points for.

1. In the navigation pane on the left side of the console, choose **Access points for directory buckets**.

1. (Optional) Search for access points by name. Only access points in your selected AWS Region will appear here.

1. Choose the name of the access point you want to manage.

1. Choose the **Properties** tab or the **Permissions** tab.

### Using the AWS CLI

The following `get-access-point` example command shows how you can use the AWS CLI to view details for your access point.

The following command lists details for the access point {{{{my-access-point}}--{{zoneID}}--xa-s3}} for AWS account {{111122223333}}.

```bash,sh,zsh
aws s3control get-access-point --name {{{{my-access-point}}}}--{{zoneID}}--xa-s3 --account-id {{111122223333}}
```

**Example of output of `get-access-point` command**

Adapted (not in the official docs): the real-looking account ID of the source is written as the placeholder account ID `111122223333`.

```json
{
    "Name": "example-access-point--zoneID--xa-s3",
    "Bucket": "{{amzn-s3-demo-bucket}}--{{zone-id}}--x-s3",
    "NetworkOrigin": "Internet",
    "PublicAccessBlockConfiguration": {
        "BlockPublicAcls": true,
        "IgnorePublicAcls": true,
        "BlockPublicPolicy": true,
        "RestrictPublicBuckets": true
    },
    "CreationDate": "2025-04-23T18:26:22.146000+00:00",
    "Alias": "example-access-point--zoneID--xa-s3",
    "AccessPointArn": "arn:aws:s3express:region:111122223333:accesspoint/example-access-point--zoneID--xa-s3",
    "BucketAccountId": "111122223333"
}
```

For more information and examples, see [get-access-point](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3control/get-access-point.html) in the *AWS CLI Command Reference*.

### Using the REST API

You can use the REST API to view details for your access point. For more information, see [GetAccessPoint](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetAccessPoint.html) in the *Amazon Simple Storage Service API Reference*.

### Using the AWS SDKs

You can use the AWS SDKs to view details of your access points. For more information, see [list of supported SDKs](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetAccessPoint.html#API_control_GetAccessPoint_SeeAlso) in the Amazon Simple Storage Service API Reference.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets-details.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets-details.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Adapted (not in the official docs): the source's `get-access-point` example output (`BucketAccountId`) uses an account ID that looks like a real account ID; the example uses the placeholder account ID `111122223333` that the other examples use.

## Related

- [working-with-directory-buckets](./README.md)
- [Managing access to shared datasets in directory buckets with access points](./access-points-directory-buckets.md)
- [Creating access points for directory buckets](./creating-access-points-directory-buckets.md)
- [List your access points for directory buckets](./access-points-directory-buckets-list.md)
- [Viewing, editing or deleting access point policies](./access-points-directory-buckets-policy.md)
- [Manage the scope of your access points for directory buckets](./access-points-directory-buckets-manage-scope.md)
- [Delete your access point for directory buckets](./access-points-directory-buckets-delete.md)
