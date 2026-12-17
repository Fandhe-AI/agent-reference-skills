---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3express.html
---

# Amazon S3 Express IAM actions, resources and condition keys (`s3express`)

## Signature / Usage

Use `s3express:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `s3express` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-security-iam-example-bucket-policies.html (lines 64-79 of its Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-security-iam-example-bucket-policies.md, retrieved 2026-12-01, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 4 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "CrossAccount",
            "Effect": "Allow",
            "Principal": {
                "AWS": "arn:aws:iam::111122223333:root"
            },
            "Action": [
                "s3express:CreateSession"
            ],
            "Resource": "arn:aws:s3express:us-west-2:444455556666:bucket/amzn-s3-demo-bucket--usw2-az1--x-s3"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `s3express:CreateAccessPoint` | Grants permission to create a new access point | Write | accesspoint\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `s3express:AccessPointNetworkOrigin`, `s3express:AccessPointTag/${TagKey}`, `s3express:authType`, `s3express:DataAccessPointAccount`, `s3express:DataAccessPointArn`, `s3express:LocationName`, `s3express:ResourceAccount`, `s3express:signatureversion`, `s3express:TlsVersion`, `s3express:x-amz-content-sha256` |
| `s3express:CreateBucket` | Grants permission to create a new bucket | Write | bucket\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `s3express:authType`, `s3express:BucketTag/${TagKey}`, `s3express:LocationName`, `s3express:ResourceAccount`, `s3express:signatureversion`, `s3express:TlsVersion`, `s3express:x-amz-content-sha256` |
| `s3express:CreateSession` | Grants permission to Create Session token which is used for object APIs such as PutObject, GetObject, etc | Write | accesspoint, bucket\* | `aws:ResourceTag/${TagKey}`, `s3express:AccessPointTag/${TagKey}`, `s3express:AllAccessRestrictedToLocalZoneGroup`, `s3express:authType`, `s3express:Permissions`, `s3express:ResourceAccount`, `s3express:SessionMode`, `s3express:signatureAge`, `s3express:signatureversion`, `s3express:TlsVersion`, `s3express:x-amz-content-sha256`, `s3express:x-amz-server-side-encryption`, `s3express:x-amz-server-side-encryption-aws-kms-key-id`, `s3express:BucketTag/${TagKey}` |
| `s3express:DeleteAccessPoint` | Grants permission to delete the access point named in the URI | Write | accesspoint\* | `aws:ResourceTag/${TagKey}`, `s3express:AccessPointNetworkOrigin`, `s3express:AccessPointTag/${TagKey}`, `s3express:authType`, `s3express:DataAccessPointAccount`, `s3express:DataAccessPointArn`, `s3express:ResourceAccount`, `s3express:signatureversion`, `s3express:TlsVersion`, `s3express:x-amz-content-sha256` |
| `s3express:DeleteAccessPointPolicy` | Grants permission to delete the policy on a specified access point | Permissions management, Write | accesspoint\* | `aws:ResourceTag/${TagKey}`, `s3express:AccessPointNetworkOrigin`, `s3express:AccessPointTag/${TagKey}`, `s3express:authType`, `s3express:DataAccessPointAccount`, `s3express:DataAccessPointArn`, `s3express:ResourceAccount`, `s3express:signatureversion`, `s3express:TlsVersion`, `s3express:x-amz-content-sha256` |
| `s3express:DeleteAccessPointScope` | Grants permission to delete the scope configuration on a specified access point | Permissions management, Write | accesspoint\* | `aws:ResourceTag/${TagKey}`, `s3express:AccessPointNetworkOrigin`, `s3express:AccessPointTag/${TagKey}`, `s3express:authType`, `s3express:DataAccessPointAccount`, `s3express:DataAccessPointArn`, `s3express:ResourceAccount`, `s3express:signatureversion`, `s3express:TlsVersion`, `s3express:x-amz-content-sha256` |
| `s3express:DeleteBucket` | Grants permission to delete the bucket named in the URI | Write | bucket\* | `aws:ResourceTag/${TagKey}`, `s3express:authType`, `s3express:BucketTag/${TagKey}`, `s3express:ResourceAccount`, `s3express:signatureversion`, `s3express:TlsVersion`, `s3express:x-amz-content-sha256` |
| `s3express:DeleteBucketPolicy` | Grants permission to delete the policy on a specified bucket | Permissions management, Write | bucket\* | `aws:ResourceTag/${TagKey}`, `s3express:authType`, `s3express:BucketTag/${TagKey}`, `s3express:ResourceAccount`, `s3express:signatureversion`, `s3express:TlsVersion`, `s3express:x-amz-content-sha256` |
| `s3express:GetAccessPoint` | Grants permission to return configuration information about the specified access point | Read | accesspoint\* | `aws:ResourceTag/${TagKey}`, `s3express:AccessPointNetworkOrigin`, `s3express:AccessPointTag/${TagKey}`, `s3express:authType`, `s3express:DataAccessPointAccount`, `s3express:DataAccessPointArn`, `s3express:ResourceAccount`, `s3express:signatureversion`, `s3express:TlsVersion`, `s3express:x-amz-content-sha256` |
| `s3express:GetAccessPointPolicy` | Grants permission to return the access point policy associated with the specified access point | Read | accesspoint\* | `aws:ResourceTag/${TagKey}`, `s3express:AccessPointNetworkOrigin`, `s3express:AccessPointTag/${TagKey}`, `s3express:authType`, `s3express:DataAccessPointAccount`, `s3express:DataAccessPointArn`, `s3express:ResourceAccount`, `s3express:signatureversion`, `s3express:TlsVersion`, `s3express:x-amz-content-sha256` |
| `s3express:GetAccessPointScope` | Grants permission to return the scope configuration associated with the specified access point | Read | accesspoint\* | `aws:ResourceTag/${TagKey}`, `s3express:AccessPointNetworkOrigin`, `s3express:AccessPointTag/${TagKey}`, `s3express:authType`, `s3express:DataAccessPointAccount`, `s3express:DataAccessPointArn`, `s3express:ResourceAccount`, `s3express:signatureversion`, `s3express:TlsVersion`, `s3express:x-amz-content-sha256` |
| `s3express:GetBucketPolicy` | Grants permission to return the policy of the specified bucket | Read | bucket\* | `aws:ResourceTag/${TagKey}`, `s3express:authType`, `s3express:BucketTag/${TagKey}`, `s3express:ResourceAccount`, `s3express:signatureversion`, `s3express:TlsVersion`, `s3express:x-amz-content-sha256` |
| `s3express:GetEncryptionConfiguration` | Grants permission to return the default encryption configuration for a directory bucket | Read | bucket\* | `aws:ResourceTag/${TagKey}`, `s3express:authType`, `s3express:BucketTag/${TagKey}`, `s3express:ResourceAccount`, `s3express:signatureversion`, `s3express:TlsVersion`, `s3express:x-amz-content-sha256` |
| `s3express:GetInventoryConfiguration` | Grants permission to return an inventory configuration identified by the inventory configuration ID for a S3 directory bucket | Read | bucket\* | `aws:ResourceTag/${TagKey}`, `s3express:authType`, `s3express:BucketTag/${TagKey}`, `s3express:ResourceAccount`, `s3express:signatureversion`, `s3express:TlsVersion`, `s3express:x-amz-content-sha256` |
| `s3express:GetLifecycleConfiguration` | Grants permission to return the lifecycle configuration information set on a directory bucket | Read | bucket\* | `aws:ResourceTag/${TagKey}`, `s3express:authType`, `s3express:BucketTag/${TagKey}`, `s3express:ResourceAccount`, `s3express:signatureversion`, `s3express:TlsVersion`, `s3express:x-amz-content-sha256` |
| `s3express:GetMetricsConfiguration` | Grants permission to get a metrics configuration of a directory bucket | Read | bucket\* | `aws:ResourceTag/${TagKey}`, `s3express:authType`, `s3express:BucketTag/${TagKey}`, `s3express:ResourceAccount`, `s3express:signatureversion`, `s3express:TlsVersion`, `s3express:x-amz-content-sha256` |
| `s3express:ListAccessPointsForDirectoryBuckets` | Grants permission to list access points | List | not listed | `s3express:authType`, `s3express:ResourceAccount`, `s3express:signatureversion`, `s3express:TlsVersion`, `s3express:x-amz-content-sha256` |
| `s3express:ListAllMyDirectoryBuckets` | Grants permission to list all directory buckets owned by the authenticated sender of the request | List | not listed | `s3express:authType`, `s3express:ResourceAccount`, `s3express:signatureversion`, `s3express:TlsVersion`, `s3express:x-amz-content-sha256` |
| `s3express:ListTagsForResource` | Grants permission to lists all of the tags for a specified resource | List | accesspoint, bucket | `aws:ResourceTag/${TagKey}`, `s3express:AccessPointTag/${TagKey}`, `s3express:authType`, `s3express:ResourceAccount`, `s3express:signatureversion`, `s3express:TlsVersion`, `s3express:x-amz-content-sha256`, `s3express:BucketTag/${TagKey}` |
| `s3express:PutAccessPointPolicy` | Grants permission to associate an access policy with a specified access point | Permissions management, Write | accesspoint\* | `aws:ResourceTag/${TagKey}`, `s3express:AccessPointNetworkOrigin`, `s3express:AccessPointTag/${TagKey}`, `s3express:authType`, `s3express:DataAccessPointAccount`, `s3express:DataAccessPointArn`, `s3express:ResourceAccount`, `s3express:signatureversion`, `s3express:TlsVersion`, `s3express:x-amz-content-sha256` |
| `s3express:PutAccessPointScope` | Grants permission to associate an access point with a specified access point scope configuration | Permissions management, Write | accesspoint\* | `aws:ResourceTag/${TagKey}`, `s3express:AccessPointNetworkOrigin`, `s3express:AccessPointTag/${TagKey}`, `s3express:authType`, `s3express:DataAccessPointAccount`, `s3express:DataAccessPointArn`, `s3express:ResourceAccount`, `s3express:signatureversion`, `s3express:TlsVersion`, `s3express:x-amz-content-sha256` |
| `s3express:PutBucketPolicy` | Grants permission to add or replace a bucket policy on a bucket | Permissions management, Write | bucket\* | `aws:ResourceTag/${TagKey}`, `s3express:authType`, `s3express:BucketTag/${TagKey}`, `s3express:ResourceAccount`, `s3express:signatureversion`, `s3express:TlsVersion`, `s3express:x-amz-content-sha256` |
| `s3express:PutEncryptionConfiguration` | Grants permission to set the encryption configuration for a directory bucket | Write | bucket\* | `aws:ResourceTag/${TagKey}`, `s3express:authType`, `s3express:BucketTag/${TagKey}`, `s3express:ResourceAccount`, `s3express:signatureversion`, `s3express:TlsVersion`, `s3express:x-amz-content-sha256` |
| `s3express:PutInventoryConfiguration` | Grants permission to add an inventory configuration to the bucket, identified by the inventory ID | Write | bucket\* | `aws:ResourceTag/${TagKey}`, `s3express:authType`, `s3express:BucketTag/${TagKey}`, `s3express:InventoryAccessibleOptionalFields`, `s3express:ResourceAccount`, `s3express:signatureversion`, `s3express:TlsVersion`, `s3express:x-amz-content-sha256` |
| `s3express:PutLifecycleConfiguration` | Grants permission to create a new lifecycle configuration for the directory bucket or replace an existing lifecycle configuration | Write | bucket\* | `aws:ResourceTag/${TagKey}`, `s3express:authType`, `s3express:BucketTag/${TagKey}`, `s3express:ResourceAccount`, `s3express:signatureversion`, `s3express:TlsVersion`, `s3express:x-amz-content-sha256` |
| `s3express:PutMetricsConfiguration` | Grants permission to set or update a metrics configuration for the CloudWatch request metrics of a directory bucket | Write | bucket\* | `aws:ResourceTag/${TagKey}`, `s3express:authType`, `s3express:BucketTag/${TagKey}`, `s3express:ResourceAccount`, `s3express:signatureversion`, `s3express:TlsVersion`, `s3express:x-amz-content-sha256` |
| `s3express:TagResource` | Grants permission to create a new user-defined tag or update an existing tag | Tagging, Write | accesspoint, bucket | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `s3express:AccessPointTag/${TagKey}`, `s3express:authType`, `s3express:ResourceAccount`, `s3express:signatureversion`, `s3express:TlsVersion`, `s3express:x-amz-content-sha256`, `s3express:BucketTag/${TagKey}` |
| `s3express:UntagResource` | Grants permission to remove the specified user-defined tags from an S3 resource | Tagging, Write | accesspoint, bucket | `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `s3express:AccessPointTag/${TagKey}`, `s3express:authType`, `s3express:ResourceAccount`, `s3express:signatureversion`, `s3express:TlsVersion`, `s3express:x-amz-content-sha256`, `s3express:BucketTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `accesspoint` | `arn:${Partition}:s3express:${Region}:${Account}:accesspoint/${AccessPointName}` | `aws:ResourceTag/${TagKey}`, `s3express:AccessPointTag/${TagKey}` |
| `bucket` | `arn:${Partition}:s3express:${Region}:${Account}:bucket/${BucketName}` | `aws:ResourceTag/${TagKey}`, `s3express:BucketTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |
| `s3express:AccessPointNetworkOrigin` | Filters access by the network origin (Internet or VPC) | String |
| `s3express:AccessPointTag/${TagKey}` | Filters access by tag key-value pairs attached to the access point | String |
| `s3express:AllAccessRestrictedToLocalZoneGroup` | Filters access by AWS Local Zone network border group(s) provided in this condition key | String |
| `s3express:BucketTag/${TagKey}` | Filters access by tag key-value pairs attached to the bucket | String |
| `s3express:DataAccessPointAccount` | Filters access by the AWS Account ID that owns the access point | String |
| `s3express:DataAccessPointArn` | Filters access by an access point Amazon Resource Name (ARN) | ARN |
| `s3express:InventoryAccessibleOptionalFields` | Filters access by restricting which optional metadata fields a user can add when configuring S3 Inventory reports | ArrayOfString |
| `s3express:LocationName` | Filters access by a specific Availability Zone or Local Zone ID | String |
| `s3express:Permissions` | Filters access by the permission requested by Access Point Scope configuration, such as GetObject, PutObject | ArrayOfString |
| `s3express:ResourceAccount` | Filters access by the resource owner AWS account ID | String |
| `s3express:SessionMode` | Filters access by the permission requested by CreateSession API, such as ReadOnly and ReadWrite | String |
| `s3express:TlsVersion` | Filters access by the TLS version used by the client | Numeric |
| `s3express:authType` | Filters access by authentication method | String |
| `s3express:signatureAge` | Filters access by the age in milliseconds of the request signature | Numeric |
| `s3express:signatureversion` | Filters access by the AWS Signature Version used on the request | String |
| `s3express:x-amz-content-sha256` | Filters access by unsigned content in your bucket | String |
| `s3express:x-amz-server-side-encryption` | Filters access by server-side encryption | String |
| `s3express:x-amz-server-side-encryption-aws-kms-key-id` | Filters access by AWS KMS customer managed key for server-side encryption | ARN |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3express.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-security-iam-example-bucket-policies.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-security-iam-example-bucket-policies.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 64-79 the Markdown twin wraps 4 placeholder values of the policy example in double curly braces (for example `{{111122223333}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- API operations without an entry: the "API operations defined by" section of the reference has 0 entries for this prefix (the rows of "API operations and the actions they authorize"). For 5 further operations of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.

## Related

- [README](README.md)
