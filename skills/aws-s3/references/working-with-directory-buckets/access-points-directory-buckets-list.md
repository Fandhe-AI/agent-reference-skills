---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets-list.html
---

# List your access points for directory buckets

## Signature / Usage

This section explains how to list access points for a directory bucket using the AWS Management Console, AWS Command Line Interface (AWS CLI), REST API, or AWS SDKs.

### Using the S3 console

**To list access points in your AWS account**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the navigation bar on the top of the page, choose the name of the currently displayed AWS Region. Next, choose the Region that you want to list access points for.

1. In the navigation pane on the left side of the console, choose **Access points for directory buckets**.

1. (Optional) Search for access points by name. Only access points in your selected AWS Region will appear here.

1. Choose the name of the access point you want to manage.

### Using the AWS CLI

The following `list-access-points-for-directory-buckets` example command shows how you can use the AWS CLI to list the access points owned by an AWS account and associated with a directory bucket.

The following command lists access points for AWS account {{111122223333}} that are attached to bucket {{{{amzn-s3-demo-bucket}}--{{zone-id}}--x-s3}}.

```bash,sh,zsh
aws s3control list-access-points-for-directory-buckets --account-id {{111122223333}} --directory-bucket {{{{amzn-s3-demo-bucket}}--{{zone-id}}--x-s3}}
```

For more information and examples, see [list-access-points-for-directory-buckets](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3control/list-access-points-for-directory-buckets.html) in the AWS CLI Command Reference.

### Using the REST API

The following example shows how you can use the REST API to list your access points.

Adapted (not in the official docs): the request path `directoryaccesspoint` is written `accesspointfordirectory`, and the request line, which the source breaks before `&maxResults`, is joined into one line.

```http
GET /v20180820/accesspointfordirectory?directoryBucket={{{{amzn-s3-demo-bucket}}--{{zone-id}}--x-s3}}&maxResults={{maxResults}} HTTP/1.1
Host: s3express-control.{{region}}.amazonaws.com 
x-amz-account-id: {{111122223333}}
```

**Example of `ListAccessPointsForDirectoryBuckets` response**

```http
HTTP/1.1 200
<?xml version="1.0" encoding="UTF-8"?>
<ListDirectoryAccessPointsResult>
    <AccessPointList>
        <AccessPoint>
            <AccessPointArn>arn:aws:s3express:region:111122223333:accesspoint/example-access-point--zoneID--xa-s3</AccessPointArn>
            <Alias>example-access-point--zoneID--xa-s3</Alias>
            <Bucket>{{amzn-s3-demo-bucket}}--{{zone-id}}--x-s3</Bucket>
            <BucketAccountId>111122223333</BucketAccountId>
            <Name>example-access-point--zoneID--xa-s3</Name>
            <NetworkOrigin>VPC</NetworkOrigin>
            <VpcConfiguration>
                <VpcId>VPC-1</VpcId>
            </VpcConfiguration>
        </AccessPoint>    
    </AccessPointList>  
</ListDirectoryAccessPointsResult>
```

### Using the AWS SDKs

You can use the AWS SDKs to list your access points. For more information, see [list of supported SDKs](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_ListAccessPointsForDirectoryBuckets.html#API_control_ListAccessPointsForDirectoryBuckets_SeeAlso) in the Amazon Simple Storage Service API Reference.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets-list.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets-list.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Corrected from the official docs: the source's REST example requests `GET /v20180820/directoryaccesspoint`; the S3 Control API model (https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3-control/service/2018-08-20/s3-control-2018-08-20.json, commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30; `references/api/s3-control/operations-1.md`) binds `ListAccessPointsForDirectoryBuckets` to `GET /v20180820/accesspointfordirectory`, so the example uses that path.
- Adapted (not in the official docs): the source breaks the REST request line before `&maxResults`, so `HTTP/1.1` is not on the request line; the example joins it into one line.

## Related

- [working-with-directory-buckets](./README.md)
- [Managing access to shared datasets in directory buckets with access points](./access-points-directory-buckets.md)
- [Creating access points for directory buckets](./creating-access-points-directory-buckets.md)
- [View details for your access points for directory buckets](./access-points-directory-buckets-details.md)
- [Viewing, editing or deleting access point policies](./access-points-directory-buckets-policy.md)
- [Manage the scope of your access points for directory buckets](./access-points-directory-buckets-manage-scope.md)
- [Delete your access point for directory buckets](./access-points-directory-buckets-delete.md)
