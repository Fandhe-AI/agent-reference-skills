---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/fas-requests-and-permission-evaluation.html
---

# Forward access sessions (FAS) requests and permission evaluation

## Signature / Usage

When creating, updating, and deleting CloudFormation stacks, users can optionally specify an IAM role ARN. If no role is provided, CloudFormation uses its default service mechanism to interact with other AWS services. In this scenario, the caller must have the necessary permissions for the resources being managed. Alternatively, when a user supplies their own IAM role, CloudFormation will assume that role to perform service interactions on their behalf.

Regardless of whether the user provides an IAM role, CloudFormation generates a new scoped-down FAS token for each resource operation. Consequently, [FAS-related condition keys](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_forward_access_sessions.html#access_fas_policy_conditions), including `aws:ViaAWSService`, are populated in both scenarios.

The use of FAS affects how IAM policies are evaluated during CloudFormation operations. When creating a stack with a template that includes resources affected by FAS-related condition keys, permission denials may occur.

**Example IAM policy**  
Consider the following IAM policy. `Statement2` will consistently prevent the creation of an `AWS::KMS::Key` resource in CloudFormation. The restriction will be enforced consistently, whether or not an IAM role is provided during the stack operation. This is because the `aws:ViaAWSService` condition key is always set to `true` due to the use of FAS. 

### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "Statement1",
            "Effect": "Allow",
            "Action": [
                "kms:CreateKey"
            ],
            "Resource": [
                "*"
            ]
        },
        {
            "Sid": "Statement2",
            "Effect": "Deny",
            "Action": [
                "kms:CreateKey"
            ],
            "Resource": [
                "*"
            ],
            "Condition": {
                "Bool": {
                    "aws:ViaAWSService": "true"
                }
            }
        }
    ]
}
```

**Example stack template**  
For example, when a user creates a stack with the following example template, `aws:ViaAWSService` is set to `true`, and role permissions will be overridden by the FAS policy. Stack creation will be affected by `Statement2` of the IAM policy, which denies the `CreateKey` action. This results in a permission denied error. 

```yaml
Resources:
  myPrimaryKey:
    Type: AWS::KMS::Key
    Properties:
      Description: An example multi-Region primary key
      KeyPolicy:
        Version: '2012-10-17'
        Id: key-default-1
        Statement:
          - Sid: Enable IAM User Permissions
            Effect: Allow
            Principal:
              AWS: !Join
                - ''
                - - 'arn:aws:iam::'
                  - !Ref AWS::AccountId
                  - ':root'
            Action: kms:*
            Resource: '*'
```

For more information about FAS, see [Forward access sessions](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_forward_access_sessions.html) in the *IAM User Guide*.

> [!NOTE]
> Most resources adhere to this behavior. However, if you experience unexpected success or failure when creating, updating, or deleting a resource, and your IAM policy includes FAS-related condition keys, it's likely that the resource in question belongs to a small subset of resources that don't follow this standard pattern.

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/fas-requests-and-permission-evaluation.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/fas-requests-and-permission-evaluation.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Safety: the policy examples on this page that `Allow` actions on `"Resource": "*"` are intentionally broad; narrow the actions and resources before real use.

## Related

- [security](./README.md)
- [Protect CloudFormation stacks from being deleted](./using-cfn-protect-stacks.md)
- [Prevent updates to stack resources](./protect-stack-resources.md)
- [Data protection in CloudFormation](./security-data-protection.md)
- [Control CloudFormation access with AWS Identity and Access Management](./control-access-with-iam.md)
- [Example IAM identity-based policies for CloudFormation](./security-iam-id-based-policy-examples.md)
- [AWS managed policies for AWS CloudFormation](./security-iam-awsmanpol.md)
- [Cross-service confused deputy prevention](./cross-service-confused-deputy-prevention.md)
- [Logging CloudFormation API calls with AWS CloudTrail](./cfn-api-logging-cloudtrail.md)
- [Security best practices for CloudFormation](./security-best-practices.md)
- [Access CloudFormation using an interface endpoint (AWS PrivateLink)](./vpc-interface-endpoints.md)
