---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/iam-directory-bucket-LZ.html
---

# Authenticating and authorizing for directory buckets in Local Zones

## Signature / Usage

Directory buckets in Local Zones support both AWS Identity and Access Management (IAM) authorization and session-based authorization. For more information about authentication and authorization for directory buckets, see [Authenticating and authorizing requests](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-authenticating-authorizing.html).

### Resources

Amazon Resource Names (ARNs) for directory buckets contain the `s3express` namespace, the AWS parent Region, the AWS account ID, and the directory bucket name which includes the Zone ID. To access and perform actions on your directory bucket, you must use the following ARN format:

```
arn:aws:s3express:{{region-code}}:{{account-id}}:bucket/{{bucket-base-name}}--{{ZoneID}}--x-s3
```

For directory buckets in a Local Zone, the Zone ID is the ID of the Local Zone. For more information about directory buckets in Local Zones, see [Concepts for directory buckets in Local Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-lzs-for-directory-buckets.html). For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference-arns.html) in the *IAM User Guide*. For more information about resources, see [IAM JSON Policy Elements: Resource](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_resource.html) in the *IAM User Guide*.

### Condition keys for directory buckets in Local Zones

In Local Zones, you can use all of these [condition keys](https://docs.aws.amazon.com/service-authorization/latest/reference/list_amazons3express.html#amazons3express-policy-keys) in your IAM policies. Additionally, to create a data perimeter around your Local Zone network border groups, you can use the condition key `s3express:AllAccessRestrictedToLocalZoneGroup` to deny all requests from outside the groups.

The following condition key can be used to further refine the conditions under which an IAM policy statement applies. For a complete list of API operations, policy actions, and condition keys that are supported by directory buckets, see [Policy actions for directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-security-iam.html#s3-express-security-iam-actions).

> [!NOTE]
> The following condition key only applies to Local Zones and isn't supported in Availability Zones and AWS Regions.

| API operations | Policy actions | Description | Condition key | Description | Type |
| --- | --- | --- | --- | --- | --- |
|  [Zonal endpoint API operations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-APIs.html)  |  s3express:CreateSession  | Grants permission to create a session token, which is used for granting access to Zonal endpoint API operations, such as `PutObject` and `GetObject`. |  s3express:AllAccessRestrictedToLocalZoneGroup  | Filters all access to the bucket unless the request originates from the AWS Local Zone network border groups provided in this condition key. <br />**Values:** Local Zone network border group value  |  String  |

### Example policies

To restrict object access to requests from within a data residency boundary that you define (specifically, a Local Zone Group which is a set of Local Zones parented to the same AWS Region), you can set any of the following policies:
- The service control policy (SCP). For information about SCPs, see [Service control policies (SCPs)](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html) in the *AWS Organizations User Guide*.
- The IAM identity-based policy for the IAM role.
- The VPC endpoint policy. For more information about the VPC endpoint policies, see [Control access to VPC endpoints using endpoint policies](https://docs.aws.amazon.com/vpc/latest/privatelink/vpc-endpoints-access.html) in the *AWS PrivateLink Guide*.
- The S3 bucket policy.

> [!NOTE]
> The condition key `s3express:AllAccessRestrictedToLocalZoneGroup` doesn't support access from an on-premises environment. To support the access from an on-premises environment, you must add the source IP to the policies. For more information, see [aws:SourceIp](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-sourceip) in the IAM User Guide.

**Example – SCP policy**

Adapted (not in the official docs): `"Action": ["s3express:*"]` is written as `"Action": ["s3express:CreateSession"]`, because `s3express:AllAccessRestrictedToLocalZoneGroup` applies only to `s3express:CreateSession` (see the condition key table above); with `s3express:*`, actions without this key, such as `CreateBucket` and `DeleteBucket`, would also be denied.

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "Access-to-specific-LocalZones-only",
            "Effect": "Deny",
            "Action": [
                "s3express:CreateSession"
            ],
            "Resource": "*",
            "Condition": {
                "StringNotEqualsIfExists": {
                    "s3express:AllAccessRestrictedToLocalZoneGroup": [
                        "{{local-zone-network-border-group-value}}"
                    ]
                }
            }
        }
    ]
}
```

**Example – IAM identity-based policy (attached to IAM role)**

```json
{
    "Version":"2012-10-17",
    "Statement": {
        "Effect": "Deny",
        "Action": "s3express:CreateSession",
        "Resource": "*",
        "Condition": {
            "StringNotEqualsIfExists": {
                "s3express:AllAccessRestrictedToLocalZoneGroup": [
                    "{{local-zone-network-border-group-value}}"
                ]              
            }
        }
    }
}
```

**Example – VPC endpoint policy**

Adapted (not in the official docs): an `Allow` statement for `s3express:*` is added before the `Deny` statement, because a custom VPC endpoint policy that contains only a `Deny` statement allows nothing (implicit deny).

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "Allow-s3express-access",
            "Principal": "*",
            "Action": "s3express:*",
            "Effect": "Allow",
            "Resource": "*"
        },
        {       
            "Sid": "Access-to-specific-LocalZones-only",
            "Principal": "*",
            "Action": "s3express:CreateSession",
            "Effect": "Deny",
            "Resource": "*",
            "Condition": {
                 "StringNotEqualsIfExists": {
                     "s3express:AllAccessRestrictedToLocalZoneGroup": [
                         "{{local-zone-network-border-group-value}}"
                     ]
                 }   
            }
        }
    ]
}
```

**Example – bucket policy**

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {       
            "Sid": "Access-to-specific-LocalZones-only",
            "Principal": "*",
            "Action": "s3express:CreateSession",
            "Effect": "Deny",
            "Resource": "*",
            "Condition": {
                 "StringNotEqualsIfExists": {
                     "s3express:AllAccessRestrictedToLocalZoneGroup": [
                         "{{local-zone-network-border-group-value}}"
                     ]
                 }   
            }
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/iam-directory-bucket-LZ.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/iam-directory-bucket-LZ.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- All four example policies are `Deny` statements. In them `"Principal": "*"`, `"Resource": "*"` and `s3express:*` set the scope of the denial on purpose, and the `StringNotEqualsIfExists` condition on `s3express:AllAccessRestrictedToLocalZoneGroup` limits it to requests that do not come from the listed Local Zone network border group. Replace the placeholder value with your own network border group.
- Adapted (not in the official docs): the SCP example denies `s3express:CreateSession` instead of `s3express:*`.
- Adapted (not in the official docs): the VPC endpoint policy example has an added `Allow` statement (`Principal` `*`, `Action` `s3express:*`, `Resource` `*`) ahead of the source's `Deny` statement, because a custom endpoint policy with only a `Deny` statement denies everything by default. The `Allow` statement is intentionally broad; narrow the principals, actions and resources for real use.
- Corrected from the official docs: the source lists `CreateSession`, `HeadBucket` and `CopyObject` among operations authorized by the session token; `HeadBucket` and `CopyObject` are authenticated with IAM credentials rather than the `CreateSession` temporary credentials (`s3express:CreateSession` permission is still required to call them), so they are removed from the list here.

## Related

- [Private connectivity from your VPC](./connectivity-lz-directory-buckets.md)
- [Creating a directory bucket in a Local Zone](./create-directory-bucket-lz.md)
- [Managing directory bucket policies](./directory-bucket-bucket-policy.md)
- [working-with-directory-buckets](./README.md)
