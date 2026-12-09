---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/MrapOperations.html
---

# Using Multi-Region Access Points with supported API operations

## Signature / Usage

Amazon S3 provides a set of operations to manage Multi-Region Access Points. Amazon S3 processes some of these operations synchronously and some asynchronously. When you invoke an asynchronous operation, Amazon S3 first synchronously authorizes the requested operation. If authorization is successful, Amazon S3 returns a token that you can use to track the progress and results of the requested operation.

> [!NOTE]
> Requests that are made through the Amazon S3 console are always synchronous. The console waits until the request is completed before allowing you to submit another request.

You can view the current status and results of asynchronous operations by using the console, or you can use `DescribeMultiRegionAccessPointOperation` in the AWS CLI, AWS SDKs, or REST API. Amazon S3 provides a tracking token in the response to an asynchronous operation. You include that tracking token as an argument to `DescribeMultiRegionAccessPointOperation`. When you include the tracking token, Amazon S3 then returns the current status and results of the specified operation, including any errors or relevant resource information. Amazon S3 performs `DescribeMultiRegionAccessPointOperation` operations synchronously.

All control plane requests to create or maintain Multi-Region Access Points must be routed to the `US West (Oregon)` Region. For Multi-Region Access Point data plane requests, Regions don't need to be specified. For the Multi-Region Access Point failover control plane, the request must be routed to one of the five supported Regions. For more information about Multi-Region Access Point supported Regions, see [Multi-Region Access Point restrictions and limitations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiRegionAccessPointRestrictions.html).

In addition, you must grant the `s3:ListAllMyBuckets` permission to the user, role, or other AWS Identity and Access Management (IAM) entity that makes a request to manage a Multi-Region Access Point.

The following examples demonstrate how to use Multi-Region Access Points with compatible operations in Amazon S3.

### Multi-Region Access Point compatibility with AWS services and AWS SDKs

To use a Multi-Region Access Point with applications that require an Amazon S3 bucket name, use the Amazon Resource Name (ARN) of the Multi-Region Access Point when making requests by using an AWS SDK. To check which AWS SDKs are compatible with Multi-Region Access Points, see [Compatibility with AWS SDKs](https://docs.aws.amazon.com/sdkref/latest/guide/feature-s3-mrap.html#s3-mrap-sdk-compat).

### Multi-Region Access Point compatibility with S3 operations

You can use use the following Amazon S3 data plane API operations to perform actions on objects in buckets that are associated with your Multi-Region Access Point. The following S3 operations can accept Multi-Region Access Point ARNs:
- [AbortMultipartUpload](https://docs.aws.amazon.com/AmazonS3/latest/API/API_AbortMultipartUpload.html)
- [CompleteMultipartUpload](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CompleteMultipartUpload.html)
- [CreateMultipartUpload](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateMultipartUpload.html)
- [DeleteObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteObject.html)
- [DeleteObjectTagging](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteObjectTagging.html)
- [GetObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObject.html)
- [GetObjectAcl](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObjectAcl.html)
- [GetObjectLegalHold](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObjectLegalHold.html)
- [GetObjectRetention](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObjectRetention.html)
- [GetObjectTagging](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObjectTagging.html)
- [HeadObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_HeadObject.html)
- [ListMultipartUploads](https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListMultipartUploads.html)
- [ListObjectsV2](https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListObjectsV2.html)
- [ListParts](https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListParts.html)
- [PutObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObject.html)
- [PutObjectAcl](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObjectAcl.html)
- [PutObjectLegalHold](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObjectLegalHold.html)
- [PutObjectRetention](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObjectRetention.html)
- [PutObjectTagging](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObjectTagging.html)
- [RestoreObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_RestoreObject.html)
- [UploadPart](https://docs.aws.amazon.com/AmazonS3/latest/API/API_UploadPart.html)

> [!NOTE]
> Multi-Region Access Points supports copy operations using Multi-Region Access Points only as a destination when using the Multi-Region Access Point ARN.

You can use the following Amazon S3 control plane operations to create and manage your Multi-Region Access Points:
- [CreateMultiRegionAccessPoint](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_CreateMultiRegionAccessPoint.html)
- [DescribeMultiRegionAccessPointOperation](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DescribeMultiRegionAccessPointOperation.html)
- [GetMultiRegionAccessPoint](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetMultiRegionAccessPoint.html)
- [GetMultiRegionAccessPointPolicy](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetMultiRegionAccessPointPolicy.html)
- [GetMultiRegionAccessPointPolicyStatus](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetMultiRegionAccessPointPolicyStatus.html)
- [GetMultiRegionAccessPointRoutes](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetMultiRegionAccessPointRoutes.html)
- [ListMultiRegionAccessPoints](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_ListMultiRegionAccessPoints.html)
- [PutMultiRegionAccessPointPolicy](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutMultiRegionAccessPointPolicy.html)
- [SubmitMultiRegionAccessPointRoutes](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_SubmitMultiRegionAccessPointRoutes.html)

### View your Multi-Region Access Point routing configuration

#### AWS CLI

The following example command retrieves your Multi-Region Access Point route configuration so that you can see the current routing statuses for your buckets. To use this example command, replace the `{{user input placeholders}}` with your own information.

Adapted (not in the official docs): a trailing `\` is added to each line of the multi-line command (line continuation).

```bash
aws s3control get-multi-region-access-point-routes \
--region {{eu-west-1}} \
--account-id {{111122223333}} \
--mrap arn:aws:s3::{{111122223333}}:accesspoint/{{abcdef0123456}}.mrap
```

#### SDK for Python (Boto3)

The following AWS SDK for Python (Boto3) code retrieves your Multi-Region Access Point route configuration so that you can see the current routing statuses for your buckets. To use this example syntax, replace the `{{user input placeholders}}` with your own information.

Adapted (not in the official docs): the string arguments `AccountId` and `Mrap` are quoted, because unquoted values are not valid Python.

```python
s3.get_multi_region_access_point_routes(
        AccountId='{{111122223333}}',
        Mrap='arn:aws:s3::{{111122223333}}:accesspoint/{{abcdef0123456}}.mrap')['Routes']
```

### Update your underlying Amazon S3 bucket policy

To grant proper access, you must also update the underlying Amazon S3 bucket policy. The following examples delegate access control to the Multi-Region Access Point policy. After you delegate access control to the Multi-Region Access Point policy, the delegating `Allow` in the bucket policy permits requests made through the Multi-Region Access Point; other bucket policy conditions and any explicit `Deny` statements are still evaluated.

Here's an example bucket policy that delegates access control to the Multi-Region Access Point policy. To use this example bucket policy, replace the `{{user input placeholders}}` with your own information. To apply this policy through the AWS CLI `put-bucket-policy` command, as shown in the next example, save the policy in a file, for example, `policy.json`.

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Principal": {
        "AWS": "arn:aws:iam::{{444455556666}}:root"
      },
      "Action": [
        "s3:GetObject",
        "s3:PutObject",
        "s3:DeleteObject",
        "s3:ListBucket"
      ],
      "Resource": [
        "arn:aws:s3:::{{amzn-s3-demo-bucket}}",
        "arn:aws:s3:::{{amzn-s3-demo-bucket}}/*"
      ],
      "Condition": {
        "StringEquals": {
          "s3:DataAccessPointAccount": "{{444455556666}}"
        }
      }
    }
  ]
}
```

The following `put-bucket-policy` example command associates the updated S3 bucket policy with your S3 bucket:

Adapted (not in the official docs): a trailing `\` is added to each line of the multi-line command (line continuation).

```bash
aws s3api put-bucket-policy \
  --bucket {{amzn-s3-demo-bucket}} \
  --policy file:{{///tmp/policy.json}}
```

### Update a Multi-Region Access Point route configuration

The following example command updates the Multi-Region Access Point route configuration. Multi-Region Access Point route commands can be run against the following five Regions:
- `ap-southeast-2`
- `ap-northeast-1`
- `us-east-1`
- `us-west-2`
- `eu-west-1`

In a Multi-Region Access Point routing configuration, you can set buckets to an active or passive routing status. Active buckets receive traffic, whereas passive buckets do not. You can set a bucket's routing status by setting the `TrafficDialPercentage` value for the bucket to `100` for active or `0` for passive.

#### AWS CLI

The following example command updates your Multi-Region Access Point routing configuration. In this example, `{{amzn-s3-demo-bucket1}}` is set to active status and `{{amzn-s3-demo-bucket2}}` is set to passive. To use this example command, replace the `{{user input placeholders}}` with your own information.

Adapted (not in the official docs): a trailing `\` is added to each line of the multi-line command (line continuation).

```bash
aws s3control submit-multi-region-access-point-routes \
--region {{ap-southeast-2}} \
--account-id {{111122223333}} \
--mrap arn:aws:s3::{{111122223333}}:accesspoint/{{abcdef0123456}}.mrap \
--route-updates Bucket={{amzn-s3-demo-bucket1}},TrafficDialPercentage={{100}} \
                Bucket={{amzn-s3-demo-bucket2}},TrafficDialPercentage={{0}}
```

#### SDK for Python (Boto3)

The following SDK for Python (Boto3) code updates your Multi-Region Access Point route configuration. To use this example syntax, replace the `{{user input placeholders}}` with your own information.

Adapted (not in the official docs): the string arguments `AccountId`, `Mrap`, `Bucket` and `Region` are quoted, because unquoted values are not valid Python.

```python
s3.submit_multi_region_access_point_routes(
        AccountId='{{111122223333}}',
        Mrap='arn:aws:s3::{{111122223333}}:accesspoint/{{abcdef0123456}}.mrap',
        RouteUpdates= [{
            'Bucket': '{{{{amzn-s3-demo-bucket}}}}',
            'Region': '{{ap-southeast-2}}',
            'TrafficDialPercentage': {{100}}
        }])
```

### Add an object to a bucket in your Multi-Region Access Point

To add an object to the bucket that's associated with the Multi-Region Access Point, you can use the [PutObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObject.html) operation. To keep all buckets in the Multi-Region Access Point in sync, enable [Cross-Region Replication](https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiRegionAccessPointBucketReplication.html).

> [!NOTE]
> To use this operation, you must have the `s3:PutObject` permission for the Multi-Region Access Point. For more information about Multi-Region Access Point permission requirements, see [Permissions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiRegionAccessPointPermissions.html).

#### AWS CLI

The following example data plane request uploads {{`example.txt`}} to the specified Multi-Region Access Point. To use this example, replace the {{`user input placeholders`}} with your own information.

```bash
aws s3api put-object --bucket arn:aws:s3::{{123456789012}}:accesspoint/{{abcdef0123456}}.mrap --key {{example.txt}} --body {{example.txt}}
```

#### SDK for Python (Boto3)

```python
import boto3

client = boto3.client('s3')
client.put_object(
    Bucket='arn:aws:s3::{{123456789012}}:accesspoint/{{abcdef0123456}}.mrap',
    Key='{{example.txt}}',
    Body='{{Hello S3!}}'
)
```

### Retrieve objects from your Multi-Region Access Point

To retrieve objects from the Multi-Region Access Point, you can use the [GetObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObject.html) operation.

> [!NOTE]
> To use this API operation, you must have the `s3:GetObject` permission for the Multi-Region Access Point. For more information about Multi-Region Access Point permissions requirements, see [Permissions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiRegionAccessPointPermissions.html).

#### AWS CLI

The following example data plane request retrieves {{`example.txt`}} from the specified Multi-Region Access Point and downloads it as {{`downloaded_example.txt`}}. To use this example, replace the {{`user input placeholders`}} with your own information.

```bash
aws s3api get-object --bucket arn:aws:s3::{{123456789012}}:accesspoint/{{abcdef0123456}}.mrap --key {{example.txt}} {{downloaded_example.txt}}
```

#### SDK for Python (Boto3)

```python
import boto3

client = boto3.client('s3')
client.get_object(
    Bucket='arn:aws:s3::{{123456789012}}:accesspoint/{{abcdef0123456}}.mrap',
    Key='{{example.txt}}'
)
```

### List objects that are stored in a bucket underlying your Multi-Region Access Point

To return a list of objects that are stored in a bucket underlying your Multi-Region Access Point, use the [ListObjectsV2](https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListObjectsV2.html) operation. In the following example command, all objects for the specified Multi-Region Access Point are listed by using the ARN for the Multi-Region Access Point. In this case, the Multi-Region Access Point ARN is:

`arn:aws:s3::{{123456789012}}:accesspoint/{{abcdef0123456}}.mrap`

> [!NOTE]
> To use this API operation, you must have the `s3:ListBucket` permission for the Multi-Region Access Point and the underlying bucket. For more information about Multi-Region Access Point permissions requirements, see [Permissions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiRegionAccessPointPermissions.html).

#### AWS CLI

The following example data plane request lists the objects in the bucket that underlies the Multi-Region Access Point that's specified by the ARN. To use this example, replace the {{`user input placeholders`}} with your own information.

```bash
aws s3api list-objects-v2 --bucket arn:aws:s3::{{123456789012}}:accesspoint/{{abcdef0123456}}.mrap
```

#### SDK for Python (Boto3)

```python
import boto3

client = boto3.client('s3')
client.list_objects_v2(
    Bucket='arn:aws:s3::{{123456789012}}:accesspoint/{{abcdef0123456}}.mrap'
)
```

### Use a presigned URL with Multi-Region Access Points

You can use a presigned URL to generate a URL that allows others to access your Amazon S3 buckets through an Amazon S3 Multi-Region Access Point. When you create a presigned URL, you associate it with a specific object action, such as an S3 upload (`PutObject`) or an S3 download (`GetObject`). You can share the presigned URL, and anyone with access to it can perform the action embedded in the URL as if they were the original signing user.

Presigned URLs have an expiration date. When the expiration time is reached, the URL will no longer work.

Before you use S3 Multi-Region Access Points with presigned URLs, check the [AWS SDK compatibility](https://docs.aws.amazon.com/sdkref/latest/guide/feature-s3-mrap.html#s3-mrap-sdk-compat) with the SigV4A algorithm. Verify that your SDK version supports SigV4A as the signing implementation that is used to sign the global AWS Region requests. For more information about using presigned URLs with Amazon S3, see [Sharing objects by using presigned URLs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/ShareObjectPreSignedURL.html).

The following examples show how you can use Multi-Region Access Points with presigned URLs. To use these examples, replace the {{`user input placeholders`}} with your own information.

#### AWS CLI

Adapted (not in the official docs): the `s3://` prefix is added to the argument of `aws s3 presign`, which takes an S3 URI.

```bash
aws s3 presign s3://arn:aws:s3::{{123456789012}}:accesspoint/{{MultiRegionAccessPoint_alias}}/{{example-file.txt}}
```

#### SDK for Python (Boto3)

Adapted (not in the official docs): the client is created with `boto3.client('s3')`, which takes credentials from the default credential chain, instead of literal `aws_access_key_id` and `aws_secret_access_key` arguments.

```python
import logging
import boto3
from botocore.exceptions import ClientError

s3_client = boto3.client('s3')
s3_client.generate_presigned_url(HttpMethod='{{PUT}}',ClientMethod="{{put_object}}", Params={'Bucket':'arn:aws:s3::{{123456789012}}:accesspoint/{{abcdef0123456.mrap}}','Key':'{{example-file}}'})
```

> [!NOTE]
> To use SigV4A with temporary security credentials—for example, when using IAM roles—make sure that you request the temporary credentials from a Regional endpoint in AWS Security Token Service (AWS STS), instead of a global endpoint. If you use the global endpoint for AWS STS (`sts.amazonaws.com`), AWS STS will generate temporary credentials from a global endpoint, which isn't supported by Sig4A unless you first set the Region compatibility of session tokens for the global endpoint to be valid in all AWS Regions. Otherwise you'll get an error. To resolve this issue, use any of the listed [Regional endpoints for AWS STS](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_enable-regions.html#id_credentials_region-endpoints).

### Use a bucket that's configured with Requester Pays with Multi-Region Access Points

If an S3 bucket that is associated with your Multi-Region Access Points is [configured to use Requester Pays](https://docs.aws.amazon.com/AmazonS3/latest/userguide/RequesterPaysExamples.html), the requester will pay for the bucket request, the download, and any Multi-Region Access Points related costs. For more information, see [Amazon S3 pricing](https://aws.amazon.com/s3/pricing/).

Here's an example of a data plane request to a Multi-Region Access Point that is connected to a Requester Pays bucket.

#### AWS CLI

To download objects from a Multi-Region Access Point that is connected to a Requester Pays bucket, you must specify `--request-payer requester` as part of your [get-object](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/get-object.html) request. You must also specify the name of the file in the bucket and the location where the downloaded file should be stored.

```bash
aws s3api get-object --bucket {{MultiRegionAccessPoint_ARN}} --request-payer requester --key {{example-file-in-bucket}}.txt {{example-location-of-downloaded-file}}.txt
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/MrapOperations.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/MrapOperations.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Omitted: the source's **Topics** list, which links to the headings of this page by in-page anchors; the headings are kept as they are.
- Dropped languages: SDK for Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Omitted: the SDK for JavaScript tabs of the sections "View your Multi-Region Access Point routing configuration", "Update a Multi-Region Access Point route configuration", "Add an object to a bucket in your Multi-Region Access Point", "Retrieve objects from your Multi-Region Access Point" and "List objects that are stored in a bucket underlying your Multi-Region Access Point"; JavaScript is a language that this skill keeps, but the check for dropped-language tab titles also matches `SDK for JavaScript`, so these tabs are left out; the AWS CLI and SDK for Python (Boto3) tabs are kept.
- Corrected from the official docs: the source says credentials from the global STS endpoint are not supported by SigV4A; the Regional endpoint is recommended, but the global endpoint works when session tokens are set to be valid in all AWS Regions (see the Multi-Region Access Point restrictions page of this guide). Also, the source says that after delegation the bucket policy "is no longer used for access control" for requests through the Multi-Region Access Point; the delegating `Allow` grants access, but other bucket policy conditions and explicit `Deny` statements are still evaluated, so the sentence is reworded. The `TrafficDialPercentage` of the Boto3 route update example is `100` (active) instead of `10`, because only `100` (active) and `0` (passive) are valid values.
- In the two Boto3 route examples `s3` is a client created with `boto3.client('s3control')` (the `get_multi_region_access_point_routes` and `submit_multi_region_access_point_routes` methods belong to the S3 Control client, not the `s3` client).
- Caution: `put-bucket-policy` replaces the whole bucket policy of the bucket, so merge the example into the existing policy first; `submit-multi-region-access-point-routes` changes where live traffic is sent (`TrafficDialPercentage` `0` makes a bucket passive).
- Adapted from the official docs: a trailing `\` is added to each line of the multi-line AWS CLI commands (line continuation); the string arguments of the two SDK for Python (Boto3) examples for `get_multi_region_access_point_routes` and `submit_multi_region_access_point_routes` are quoted, because unquoted values are not valid Python.
- Adapted from the official docs: the presigned URL example creates the client with `boto3.client('s3')` and takes credentials from the default credential chain; the source passes `aws_access_key_id` and `aws_secret_access_key` as literal arguments, which would put long-lived keys in code.
- Adapted from the official docs: the `aws s3 presign` example adds the `s3://` prefix to the Multi-Region Access Point ARN, because the command takes an S3 URI; the source omits the prefix.

## Related

- [data-protection](./README.md)
- [Making requests through a Multi-Region Access Point](./multiregionaccesspointrequests.md)
- [Permissions](./multiregionaccesspointpermissions.md)
- [Using Amazon S3 Multi-Region Access Point failover controls](./usingfailover.md)
- [Multi-Region Access Point restrictions and limitations](./multiregionaccesspointrestrictions.md)
- [Monitoring and logging requests made through a Multi-Region Access Point to underlying resources](./multiregionaccesspointmonitoring.md)
