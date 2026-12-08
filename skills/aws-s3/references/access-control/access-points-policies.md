---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-policies.html
---

# Configuring IAM policies for using access points

## Signature / Usage

Amazon S3 access points support AWS Identity and Access Management (IAM) resource policies that allow you to control the use of the access point by resource, user, or other conditions. For an application or user to be able to access objects through an access point, both the access point and the underlying bucket or Amazon FSx file system must permit the request.

> [!IMPORTANT]
> Restrictions that you include in an access point policy apply only to requests made through that access point. Attaching an access point to a bucket does not change underlying resource's behavior. All existing operations against the bucket not made through your access point will continue to work as before.

When you're using IAM resource policies, make sure to resolve security warnings, errors, general warnings, and suggestions from AWS Identity and Access Management Access Analyzer before you save your policy. IAM Access Analyzer runs policy checks to validate your policy against IAM [policy grammar](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_grammar.html) and [best practices](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html). These checks generate findings and provide recommendations to help you author policies that are functional and conform to security best practices. 

To learn more about validating policies by using IAM Access Analyzer, see [IAM Access Analyzer policy validation](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-policy-validation.html) in the *IAM User Guide*. To view a list of the warnings, errors, and suggestions that are returned by IAM Access Analyzer, see [IAM Access Analyzer policy check reference](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-reference-policy-checks.html).

### Policy examples for access points

The following examples demonstrate how to create IAM policies to control requests made through an access point.

> [!NOTE]
> Permissions granted in an access point policy are effective only if the underlying bucket also allows the same access. You can accomplish this in two ways:
> **(Recommended)** Delegate access control from the bucket to the access point, as described in [Delegating access control to access points](#delegating-access-control-to-access-points).
> Add the same permissions contained in the access point policy to the underlying bucket's policy. The Example 1 access point policy example demonstrates how to modify the underlying bucket policy to allow the necessary access.

**Example 1 – Access point policy grant**  
The following access point policy grants IAM user `{{Jane}}` in account `{{123456789012}}` permissions to `GET` and `PUT` objects with the prefix `{{Jane/}}` through the access point {{`my-access-point`}} in account {{`123456789012`}}.    

```json
{
    "Version":"2012-10-17",
    "Statement": [
    {
        "Effect": "Allow",
        "Principal": {
            "AWS": "arn:aws:iam::{{123456789012}}:user/{{Jane}}"
        },
        "Action": ["s3:GetObject", "s3:PutObject"],
        "Resource": "arn:aws:s3:{{us-west-2}}:{{123456789012}}:accesspoint/{{my-access-point}}/object/{{Jane/}}*"
    }]
}
```

> [!NOTE]
> For the access point policy to effectively grant access to {{`Jane`}}, the underlying bucket must also allow the same access to {{`Jane`}}. You can delegate access control from the bucket to the access point as described in [Delegating access control to access points](#delegating-access-control-to-access-points). Or, you can add the following policy to the underlying bucket to grant the necessary permissions to Jane. Note that the `Resource` entry differs between the access point and bucket policies.

```json
{
    "Version":"2012-10-17",
    "Statement": [
    {
        "Effect": "Allow",
        "Principal": {
            "AWS": "arn:aws:iam::{{123456789012}}:user/{{Jane}}"
        },
        "Action": ["s3:GetObject", "s3:PutObject"],
        "Resource": "arn:aws:s3:::{{amzn-s3-demo-bucket1}}/{{Jane/}}*"
    }]    
}
```

**Example 2 – Access point policy with tag condition**  
The following access point policy grants IAM user {{`Mateo`}} in account {{`123456789012`}} permissions to `GET` objects through the access point {{`my-access-point`}} in the account {{`123456789012`}} that have the tag key {{`data`}} set with a value of {{`finance`}}.    

```json
{
    "Version":"2012-10-17",
    "Statement": [
    {
        "Effect": "Allow",
        "Principal": {
            "AWS": "arn:aws:iam::{{123456789012}}:user/{{Mateo}}"
        },
        "Action": "s3:GetObject",
        "Resource": "arn:aws:s3:{{us-west-2}}:{{123456789012}}:accesspoint/{{my-access-point}}/object/*",
        "Condition": {
            "StringEquals": {
                "s3:ExistingObjectTag/{{data}}": "{{finance}}"
            }
        }
    }]
}
```

**Example 3 – Access point policy that allows bucket listing**  
The following access point policy allows IAM user `Arnav` in the account {{`123456789012`}} permission to view the objects contained in the bucket underlying the access point {{`my-access-point`}} in the account {{`123456789012`}}.    

```json
{
    "Version":"2012-10-17",
    "Statement": [
    {
        "Effect": "Allow",
        "Principal": {
            "AWS": "arn:aws:iam::{{123456789012}}:user/{{Arnav}}"
        },
        "Action": "s3:ListBucket",
        "Resource": "arn:aws:s3:{{us-west-2}}:{{123456789012}}:accesspoint/{{my-access-point}}"
    }]
}
```

**Example 4 – Service control policy**  
The following service control policy requires all new access points to be created with a virtual private cloud (VPC) network origin. With this policy in place, users in your organization can't create new access points that are accessible from the internet.    

```json
{
    "Version":"2012-10-17",
    "Statement": [
    {
        "Effect": "Deny",
        "Action": "s3:CreateAccessPoint",
        "Resource": "*",
        "Condition": {
            "StringNotEquals": {
                "s3:AccessPointNetworkOrigin": "VPC"
            }
        }
    }]
}
```

**Example 5 – Bucket policy to limit S3 operations to VPC network origins**  
Before using a statement like the one shown in this example, make sure that you don't need to use features that aren't supported by access points, such as Cross-Region Replication.  

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Deny",
            "Principal": "*",
            "Action": [
                "s3:AbortMultipartUpload",
                "s3:BypassGovernanceRetention",
                "s3:DeleteObject",
                "s3:DeleteObjectTagging",
                "s3:DeleteObjectVersion",
                "s3:DeleteObjectVersionTagging",
                "s3:GetObject",
                "s3:GetObjectAcl",
                "s3:GetObjectLegalHold",
                "s3:GetObjectRetention",
                "s3:GetObjectTagging",
                "s3:GetObjectVersion",
                "s3:GetObjectVersionAcl",
                "s3:GetObjectVersionTagging",
                "s3:ListMultipartUploadParts",
                "s3:PutObject",
                "s3:PutObjectAcl",
                "s3:PutObjectLegalHold",
                "s3:PutObjectRetention",
                "s3:PutObjectTagging",
                "s3:PutObjectVersionAcl",
                "s3:PutObjectVersionTagging",
                "s3:RestoreObject"
            ],
            "Resource": "arn:aws:s3:::amzn-s3-demo-bucket/*",
            "Condition": {
                "StringNotEquals": {
                    "s3:AccessPointNetworkOrigin": "VPC"
                }
            }
        }
    ]
}
```

### Condition keys

S3 access points have condition keys that you can use in IAM policies to control access to your resources. The following condition keys represent only part of an IAM policy. For full policy examples, see [Policy examples for access points](#policy-examples-for-access-points), [Delegating access control to access points](#delegating-access-control-to-access-points), and [Granting permissions for cross-account access points](#granting-permissions-for-cross-account-access-points).

**`s3:DataAccessPointArn`**  
This example shows a string that you can use to match on an access point ARN. The following example matches all access points for AWS account {{`123456789012`}} in Region {{`us-west-2`}}:  

```
"Condition" : {
    "StringLike": {
        "s3:DataAccessPointArn": "arn:aws:s3:{{us-west-2}}:{{123456789012}}:accesspoint/*"
    }
}
```

**`s3:DataAccessPointAccount`**  
This example shows a string operator that you can use to match on the account ID of the owner of an access point. The following example matches all access points that are owned by the AWS account {{`123456789012`}}.  

```
"Condition" : {
    "StringEquals": {
        "s3:DataAccessPointAccount": "{{123456789012}}"
    }
}
```

**`s3:AccessPointNetworkOrigin`**  
This example shows a string operator that you can use to match on the network origin, either `Internet` or `VPC`. The following example matches only access points with a VPC origin.  

```
"Condition" : {
    "StringEquals": {
        "s3:AccessPointNetworkOrigin": "VPC"
    }
}
```

For more information about using condition keys with Amazon S3, see [Actions, resources, and condition keys for Amazon S3](https://docs.aws.amazon.com/service-authorization/latest/reference/list_amazons3.html) in the *Service Authorization Reference*.

For more information about the permissions to S3 API operations by S3 resource types, see [Required permissions for Amazon S3 API operations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-with-s3-policy-actions.html).

### Delegating access control to access points

**Example 6 – Bucket policy that delegates access control to access points**    

```json
{
    "Version":"2012-10-17",
    "Statement" : [
    {
        "Effect": "Allow",
        "Principal" : { "AWS": "*" },
        "Action" : "*",
        "Resource" : [ "arn:aws:s3:::{{amzn-s3-demo-bucket}}", "arn:aws:s3:::{{amzn-s3-demo-bucket}}/*"],
        "Condition": {
            "StringEquals" : { "s3:DataAccessPointAccount" : "{{111122223333}}" }
        }
    }]
}
```

### Granting permissions for cross-account access points

To create an access point to a bucket that's owned by another account, you must first create the access point by specifying the bucket name and account owner ID. Then, the bucket owner must update the bucket policy to authorize requests from the access point. Creating an access point is similar to creating a DNS CNAME in that the access point doesn't provide access to the bucket contents. All bucket access is controlled by the bucket policy. The following example bucket policy allows `GET` and `LIST` requests on the bucket from an access point that's owned by a trusted AWS account.

Replace {{Bucket ARN}} with the ARN of the bucket.

**Example 7 – Bucket policy delegating permissions to another AWS account**    

```json
{
    "Version":"2012-10-17",
    "Statement" : [
    {
        "Effect": "Allow",
        "Principal" : { "AWS": "*" },
        "Action" : ["s3:GetObject","s3:ListBucket"],
        "Resource" : ["{{arn:aws:s3:::amzn-s3-demo-bucket}}", "{{arn:aws:s3:::amzn-s3-demo-bucket/*}}"],
        "Condition": {
            "StringEquals" : { "s3:DataAccessPointAccount" : "{{Access point owner's account ID}}" }
        }
    }]
}
```
Cross-account access points are only available for access points attached to S3 buckets. You cannot attach an access point to a volume on an Amazon FSx file system owned by another AWS account.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-policies.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-policies.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Omitted: the sentence under "Example 5 – Bucket policy to limit S3 operations to VPC network origins" that says the bucket policy "limits access to all S3 object operations for the bucket" to access points with a VPC network origin. The policy's `Deny` statement does not list every S3 object action; for example, `s3:GetObjectAnnotation`, `s3:PutObjectAnnotation` and `s3:UpdateObjectEncryption` are object actions in https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3.html (this skill's `references/iam-actions/` pages) that the list does not include, so the sentence is not guaranteed by the policy.
- Omitted: the introductory paragraph of "Delegating access control to access points" (it says that, with the example bucket policy, all access to the bucket is controlled by the policies attached to its access points). The example policy only adds an `Allow`, and https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html (retrieved 2026-12-08) states that for a request within the same account "If an action is allowed by an identity-based policy, a resource-based policy, or both, then AWS allows the action", so the paragraph's claim could not be kept as written.
- Caution: some examples use `"Resource": "*"`, `"Principal": "*"` or `"Principal": {"AWS": "*"}` (with `"Action": "*"` in one example). They are intentionally broad examples that are narrowed by `Deny` statements or by conditions such as `s3:DataAccessPointAccount`; for real use, restrict the principals, actions and resources.
- Adapted (not in the official docs): the source says "(#access-points-delegating-control)"; changed to "(#delegating-access-control-to-access-points)" so that the in-page link matches the heading anchor generated from the heading text in this Markdown page.
<!-- markdownlint-disable-next-line MD051 -->
- Adapted (not in the official docs): the source says "[Policy examples for access points](#access-points-policy-examples), [Delegating access control to access points](#access-points-delegating-control), and [Granting permissions for cross-account access points](#access-points-cross-account)"; the anchors are changed to `#policy-examples-for-access-points`, `#delegating-access-control-to-access-points` and `#granting-permissions-for-cross-account-access-points` so that the in-page links of the condition keys introduction match the heading anchors generated from the heading text in this Markdown page.

## Related

- [README](./README.md)
- [Managing access to shared datasets with access points](./access-points.md)
- [Access point compatibility](./access-points-service-api-support.md)
- [Monitoring and logging access points](./access-points-monitoring-logging.md)
