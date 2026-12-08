---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-tagging.html
---

# Using tags with S3 Access Points for general purpose buckets

## Signature / Usage

An AWS tag is a key-value pair that holds metadata about resources, in this case Amazon S3 Access Points. You can tag access points when you create them or manage tags on existing access points. For general information about tags, see [Tagging for cost allocation or attribute-based access control (ABAC)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html).

> [!NOTE]
> There is no additional charge for using tags on access points beyond the standard S3 API request rates. For more information, see [Amazon S3 pricing](https://aws.amazon.com/s3/pricing/).

### Common ways to use tags with access points

Attribute-based access control (ABAC) allows you to scale access permissions and grant access to access points based on their tags. For more information about ABAC in Amazon S3, see [Using tags for ABAC](https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html#).

#### ABAC for S3 Access Points

Amazon S3 Access Points support attribute-based access control (ABAC) using tags. Use tag-based condition keys in your AWS organizations, IAM, and Access Points policies. For enterprises, ABAC in Amazon S3 supports authorization across multiple AWS accounts.

In your IAM policies, you can control access to access points based on the access points's tags by using the following [global condition keys](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-tagkeys):
- `aws:ResourceTag/key-name`

> [!IMPORTANT]
> The `aws:ResourceTag` condition key can only be used for S3 actions performed via an access point ARN for general purpose buckets and covers the underlying access point tags only.

- Use this key to compare the tag key-value pair that you specify in the policy with the key-value pair attached to the resource. For example, you could require that access to a resource is allowed only if the resource has the attached tag key `Dept` with the value `Marketing`. For more information, see [Controlling access to AWS resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_tags.html#access_tags_control-resources).
- `aws:RequestTag/key-name`
- Use this key to compare the tag key-value pair that was passed in the request with the tag pair that you specify in the policy. For example, you could check whether the request includes the tag key `Dept` and that it has the value `Accounting`. For more information, see [Controlling access during AWS requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_tags.html#access_tags_control-requests). You can use this condition key to restrict which tag key-value pairs can be passed during the `TagResource` and `CreateAccessPoint` API operations.
- `aws:TagKeys`
- Use this key to compare the tag keys in a request with the keys that you specify in the policy. We recommend that when you use policies to control access using tags, use the `aws:TagKeys` condition key to define what tag keys are allowed. For example policies and more information, see [Controlling access based on tag keys](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_tags.html#access_tags_control-tag-keys). You can create an access point with tags. To allow tagging during the `CreateAccessPoint` API operation, you must create a policy that includes both the `s3:TagResource` and `s3:CreateAccessPoint` actions. You can then use the `aws:TagKeys` condition key to enforce using specific tags in the `CreateAccessPoint` request.
- `s3:AccessPointTag/tag-key`
- Use this condition key to grant permissions to specific data via access points using tags. When using `aws:ResourceTag/tag-key` in an IAM policy, both the access point as well as the bucket to which the access point points to are required to have the same tag as they are both considered during authorization. If you want to control access to your data specifically via the access-point tag only, you can use `s3:AccessPointTag/tag-key` condition key.

#### Example ABAC policies for access points

See the following example ABAC policies for Amazon S3 Access Points.

##### 1.1 - IAM policy to create or modify buckets with specific tags

In this IAM policy, users or roles with this policy can only create access points if they tag the access points with the tag key `project` and tag value `Trinity` in the access points creation request. They can also add or modify tags on existing access points as long as the `TagResource` request includes the tag key-value pair `project:Trinity`.

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "CreateAccessPointWithTags",
      "Effect": "Allow",
      "Action": [
        "s3:CreateAccessPoint",
        "s3:TagResource"
      ],
      "Resource": "*",
      "Condition": {
        "StringEquals": {
          "aws:RequestTag/project": [
            "{{Trinity}}"
          ]
        }
      }
    }
  ]
}
```

##### 1.2 - IAM policy to modify tags on existing resources maintaining tagging governence

In this IAM policy, IAM principals (users or roles) can modify tags on an access point only if the value of the access point's `project` tag matches the value of the principal's `project` tag. Only the four tags `project`, `environment`, `owner`, and `cost-center` specified in the `aws:TagKeys` condition keys are permitted for these access points. This helps enforce tag governance, prevents unauthorized tag modifications, and keeps the tagging schema consistent across your access points.

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "EnforceTaggingRulesOnModification",
      "Effect": "Allow",
      "Action": [
        "s3:TagResource"
      ],
      "Resource": "arn:aws:s3:{{region}}:{{111122223333}}:accesspoint/{{{{my-access-point}}}}",
      "Condition": {
        "StringEquals": {
          "aws:ResourceTag/project": "${aws:PrincipalTag/project}"
        },
        "ForAllValues:StringEquals": {
          "aws:TagKeys": [
            "{{project}}",
            "{{environment}}",
            "{{owner}}",
            "{{cost-center}}"
          ]
        }
      }
    }
  ]
}
```

##### 1.3 - Using the s3:AccessPointTag condition key

In this IAM policy, the condition statement allows access to the bucket's data if the access point has the tag key `Environment` and tag value `Production`.

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "AllowAccessToSpecificAccessPoint",
      "Effect": "Allow",
      "Action": "*",
      "Resource": [
        "arn:aws:s3:{{region}}:{{111122223333}}:accesspoint/{{{{my-access-point}}}}",
        "arn:aws:s3:{{region}}:{{111122223333}}:accesspoint/{{{{my-access-point}}}}/object/*"
      ],
      "Condition": {
        "StringEquals": {
          "s3:AccessPointTag/Environment": "Production"
        }
      }
    }
  ]
}
```

##### 1.4 - Using a bucket delegate policy

In Amazon S3, you can delegate access to or control of your S3 bucket policy to another AWS account or to a specific AWS Identity and Access Management (IAM) user or role in the other account. The delegate bucket policy grants this other account, user, or role permission to your bucket and its objects. For more information, see [Permission delegation](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-policy-language-overview.html#permission-delegation).

If you use a delegate bucket policy, you can use an IAM policy like the following. The condition statement allows access to the bucket\\'s data if the access point has the tag key `Environment` and tag value `Production`.

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "AllowAccessToSpecificAccessPoint",
      "Effect": "Allow",
      "Action": "*",
      "Resource": [
        "arn:aws:s3:{{region}}:{{111122223333}}:accesspoint/{{{{my-access-point}}}}",
        "arn:aws:s3:{{region}}:{{111122223333}}:accesspoint/{{{{my-access-point}}}}/object/*"
      ],
      "Condition": {
        "StringEquals": {
          "s3:AccessPointTag/Environment": "Production"
        }
      }
    }
  ]
}
```

### Working with tags for access points for general purpose buckets

You can add or manage tags for access points using the Amazon S3 Console, the AWS Command Line Interface (CLI), the AWS SDKs, or using the S3 APIs: [TagResource](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_TagResource.html), [UntagResource](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_UntagResource.html), and [ListTagsForResource](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_ListTagsForResource.html).

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-tagging.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-tagging.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Source inconsistency: the source writes the access point ARN as `arn:aws::s3:{{region}}:...` (no partition); the Service Authorization Reference (https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3.html, as recorded in `references/iam-actions/s3-2.md`, retrieved 2026-12-01) states that the `accesspoint` resource type ARN is "arn:${Partition}:s3:${Region}:${Account}:accesspoint/${AccessPointName}". The examples on this page use that form.
- Adapted: the two `s3:AccessPointTag` examples in the source list only the access point ARN as the `Resource`; data actions such as `s3:GetObject` and `s3:PutObject` are evaluated against `accesspoint/<name>/object/<key>` (Service Authorization Reference, `references/iam-actions/s3-2.md`), so the `/object/*` ARN is added to make the examples allow the data access they describe.
- Caution: the examples use `"Action": "*"` (two policies) and `"Resource": "*"` (one policy). They are intentionally broad examples limited by conditions on tags; for real use, narrow the actions and resources.

## Related

- [access-control](./README.md)
- [Creating access points with tags](./access-points-create-tag.md)
- [Adding a tag to an access point](./access-points-tag-add.md)
- [Viewing access point tags](./access-points-tag-view.md)
- [Deleting a tag from an access point](./access-points-tag-delete.md)
