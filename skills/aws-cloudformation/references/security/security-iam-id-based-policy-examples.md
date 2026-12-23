---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/security_iam_id-based-policy-examples.html
---

# Example IAM identity-based policies for CloudFormation

## Signature / Usage

By default, users and roles don't have permission to create or modify CloudFormation resources. They also can't perform tasks by using the AWS Management Console, AWS Command Line Interface (AWS CLI), or AWS API. To grant users permission to perform actions on the resources that they need, an IAM administrator can create IAM policies. The administrator can then add the IAM policies to roles, and users can assume the roles. For more information, see [Defining IAM identity-based policies for CloudFormation](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/control-access-with-iam.html#iam-id-based-policies).

The following examples show policy statements that you could use to allow or deny permissions to use one or more CloudFormation actions. 

### Require a specific template URL

The following policy grants permissions to use only the `{{https://s3.amazonaws.com/amzn-s3-demo-bucket/test.template}}` template URL to create or update a stack.

#### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "cloudformation:CreateStack",
                "cloudformation:UpdateStack"
            ],
            "Resource": "*",
            "Condition": {
                "StringEquals": {
                    "cloudformation:TemplateUrl": [
                        "{{https://s3.amazonaws.com/amzn-s3-demo-bucket/test.template}}"
                    ]
                }
            }
        }
    ]
}
```

### Deny all CloudFormation import operations

The following policy grants permissions to complete all CloudFormation operations except import operations.

#### JSON

```json
{ 
  "Version":"2012-10-17",
  "Statement": [ 
    { 
      "Sid": "AllowAllStackOperations",
      "Effect": "Allow", 
      "Action": "cloudformation:*", 
      "Resource": "*" 
    }, 
    { 
      "Sid": "DenyImport", 
      "Effect": "Deny", 
      "Action": "cloudformation:*", 
      "Resource": "*",
      "Condition": { 
        "ForAnyValue:StringLike": {
          "cloudformation:ImportResourceTypes": [ 
            "*" 
          ] 
        } 
      } 
    } 
  ] 
}
```

### Allow import operations for specific resource types

The following policy grants permissions to all stack operations, in addition to import operations only on specified resources (in this example, `AWS::S3::Bucket`).

#### JSON

```json
{ 
  "Version":"2012-10-17",
  "Statement": [ 
    { 
      "Sid": "AllowImport",
      "Effect": "Allow", 
      "Action": "cloudformation:*", 
      "Resource": "*",
      "Condition": { 
        "ForAllValues:StringEqualsIgnoreCase": {
          "cloudformation:ImportResourceTypes": [ 
            "AWS::S3::Bucket" 
          ] 
        } 
      } 
    } 
  ] 
}
```

### Deny IAM resources in stack templates

The following policy grants permissions to create stacks but denies requests if the stack's template include any resource from the IAM service. The policy also requires users to specify the `ResourceTypes` parameter, which is available only for AWS CLI and API requests. This policy uses explicit deny statements so that if any other policy grants additional permissions, this policy always remain in effect (an explicit deny statement always overrides an explicit allow statement).

#### JSON

```json
{
  "Version":"2012-10-17",
  "Statement":[
    {
      "Effect" : "Allow",
      "Action" : [ "cloudformation:CreateStack" ],
      "Resource" : "*"
    },
    {
      "Effect" : "Deny",
      "Action" : [ "cloudformation:CreateStack" ],
      "Resource" : "*",
      "Condition" : {
        "ForAnyValue:StringLikeIfExists" : {
          "cloudformation:ResourceTypes" : [ "AWS::IAM::*" ]
        }
      }
    },
    {
      "Effect": "Deny",
      "Action" : [ "cloudformation:CreateStack" ],
      "Resource": "*",
      "Condition": {
        "Null": {
          "cloudformation:ResourceTypes": "true"
        }
      }
    }
  ]
}
```

### Allow stack creation with specific resource types

The following policy is similar to the previous example. The policy grants permissions to create a stack unless the stack's template includes any resource from the IAM service. It also requires users to specify the `ResourceTypes` parameter, which is available only for AWS CLI and API requests. This policy is simpler, but it doesn't use explicit deny statements. Other policies, granting additional permissions, could override this policy.

#### JSON

```json
{
  "Version":"2012-10-17",
  "Statement":[
    {
      "Effect" : "Allow",
      "Action" : [ "cloudformation:CreateStack" ],
      "Resource" : "*",
      "Condition" : {
        "ForAllValues:StringNotLikeIfExists" : {
          "cloudformation:ResourceTypes" : [ "AWS::IAM::*" ]
        },
        "Null":{
          "cloudformation:ResourceTypes": "false"
        }
      }
    }
  ]
}
```

### Control access based on resource-mutating API actions

The following policy grants permissions to filter access by the name of a resource-mutating API action. This is used to control which APIs IAM users can use to add or remove tags on a stack or stack set. The operation that is used to add or remove tags should be added as value for the condition key. The following policy grants `TagResource` and `UntagResource` permissions to mutating operation `CreateStack`.

#### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [{
        "Sid": "CreateActionConditionPolicyForTagUntagResources",
        "Effect": "Allow",
        "Action": [
            "cloudformation:TagResource",
            "cloudformation:UntagResource"
        ],
        "Resource": "*",
        "Condition": {
            "StringEquals": {
                "cloudformation:CreateAction": [
                    "CreateStack"
                ]
            }
        }
    }]
}
```

### Deny use of the `DisableValidation` parameter

By default, any principal that is allowed to call `cloudformation:CreateStack`, `cloudformation:UpdateStack`, or `cloudformation:CreateChangeSet` can pass the `DisableValidation` parameter. The following policy denies these actions when `cloudformation:DisableValidation` is `true`. You can attach this policy to pipeline roles and AI agent roles.

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "DenyProactiveControlOverride",
      "Effect": "Deny",
      "Action": [
        "cloudformation:CreateStack",
        "cloudformation:UpdateStack",
        "cloudformation:CreateChangeSet"
      ],
      "Resource": "*",
      "Condition": {
        "Bool": {
          "cloudformation:DisableValidation": "true"
        }
      }
    }
  ]
}
```

### Restrict stack set operations based on Region and resource types

The following policy grants service-managed stack set permissions. A user with this policy can only perform operations on stack sets with templates containing Amazon S3 resource types (`AWS::S3::*`) or the `AWS::SES::ConfigurationSet` resource type. If signed in to the organization management account with ID `111122223333`, the user can also only perform operations on stack sets that target the OU with ID `ou-1fsfsrsdsfrewr`, and can only perform operations on the stack set with ID `stack-set-id` that targets the AWS account with ID `444455556666`.

Stack set operations fail if the stack set template contains resource types other than those specified in the policy, or if the deployment targets are OU or account IDs other than those specified in the policy for the corresponding management accounts and stack sets.

The `Condition` is attached to the whole `Allow` statement, but `ForAllValues` evaluates to true when the `cloudformation:TargetRegion` key is absent from the request. The Region restriction therefore applies only to operations that carry a target Region (for example, creating stack instances in specific Regions). Operations without `TargetRegion` (for example, `DeleteStackSet`, which matches `stackset/*` and `cloudformation:*`) are allowed regardless of Region. To require the key, add a separate statement that denies the operation when `Null` is `true` for `cloudformation:TargetRegion`.

#### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "cloudformation:*"
            ],
            "Resource": [
                "arn:aws:cloudformation:*:*:stackset/*",
                "arn:aws:cloudformation:*:*:type/resource/{{AWS-S3}}-*",
                "arn:aws:cloudformation:us-west-2:{{111122223333}}:type/resource/{{AWS-SES-ConfigurationSet}}",
                "arn:aws:cloudformation:*:{{111122223333}}:stackset-target/*/{{ou-1fsfsrsdsfrewr}}",
                "arn:aws:cloudformation:*:{{111122223333}}:stackset-target/{{stack-set-id}}/{{444455556666}}"
            ],
            "Condition": {
                "ForAllValues:StringEqualsIgnoreCase": {
                    "cloudformation:TargetRegion": [
                        "{{us-east-1}}",
                        "{{us-west-2}}",
                        "{{eu-west-1}}"
                    ]
                }
            }
        }
    ]
}
```

### Allow all IaC generator operations

The following policy allows access to CloudFormation actions related to IaC generator resource scanning and template management. The first statement grants permissions to describe, list, and start resource scans. It also allows access to additional required permissions (`cloudformation:GetResource`, `cloudformation:ListResources`, and `cloudformation:ListTypes`) that enable the IaC generator to retrieve information about resources and available resource types. The second statement grants full permissions to create, delete, describe, list, and update generated templates.

You must also grant read permissions for the target AWS services to anyone who will scan resources with IaC generator. For more information, see [IAM permissions required for scanning resources](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/generate-IaC.html#iac-generator-permissions).

#### JSON

```json
{
    "Version":"2012-10-17",
    "Statement":[
        {
            "Sid":"ResourceScanningOperations",
            "Effect":"Allow",
            "Action":[
                "cloudformation:DescribeResourceScan",
                "cloudformation:GetResource",
                "cloudformation:ListResources",
                "cloudformation:ListResourceScanRelatedResources",
                "cloudformation:ListResourceScanResources",
                "cloudformation:ListResourceScans",
                "cloudformation:ListTypes",
                "cloudformation:StartResourceScan"
            ],
            "Resource":"*"
        },
        {
            "Sid":"TemplateGeneration",
            "Effect":"Allow",
            "Action":[
                "cloudformation:CreateGeneratedTemplate",
                "cloudformation:DeleteGeneratedTemplate",
                "cloudformation:DescribeGeneratedTemplate",
                "cloudformation:GetResource",
                "cloudformation:GetGeneratedTemplate",
                "cloudformation:ListGeneratedTemplates",
                "cloudformation:UpdateGeneratedTemplate"
            ],
            "Resource":"*"
        }
    ]
}
```

### Allow alias management for a specific stack

The following policy grants permissions to set and remove the alias of one stack. The `Resource` element specifies the stack ARN, because CloudFormation resolves an alias to the ARN of its stack before it evaluates permissions. Don't specify an alias name in the `Resource` element.

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "AliasManagement",
            "Effect": "Allow",
            "Action": [
                "cloudformation:SetAlias",
                "cloudformation:RemoveAlias"
            ],
            "Resource": "arn:aws:cloudformation:us-east-1:123456789012:stack/{{my-app-stack}}/*"
        }
    ]
}
```

The wildcard at the end of the ARN matches the unique ID that CloudFormation appends to the stack name. It doesn't widen the policy to other stacks.

This policy grants alias management only. It doesn't grant permission to describe, update, or delete the stack. To let a principal use the alias with other operations, grant those actions on the same stack ARN. For more information, see [Stack alias and IAM](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stack-aliases.html#stack-aliases-iam).

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/security_iam_id-based-policy-examples.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/security_iam_id-based-policy-examples.md; retrieved 2026-12-23; guide Document history latest entry 2026-11-29)
- Omitted: the Topics link list (page navigation).
- Corrected from the official docs: the stack set example's prose cited account IDs `123456789012` / `987654321012` and Region `eu-west-2`, which differ from the policy (`111122223333` / `444455556666`, `eu-west-1`); the prose was aligned to the policy, and the `Condition` description now states how `ForAllValues` behaves.
- Corrected from the official docs: the `ForAllValues` Region condition does not restrict operations that lack `cloudformation:TargetRegion` (the condition is true when the key is missing), so the Allow is not limited to the three Regions for those operations; pair it with a `Null` condition Deny if the key must be present.
- Safety: the policy examples on this page that `Allow` actions on `"Resource": "*"` are intentionally broad; narrow the actions and resources before real use.

## Related

- [security](./README.md)
- [Protect CloudFormation stacks from being deleted](./using-cfn-protect-stacks.md)
- [Prevent updates to stack resources](./protect-stack-resources.md)
- [Data protection in CloudFormation](./security-data-protection.md)
- [Control CloudFormation access with AWS Identity and Access Management](./control-access-with-iam.md)
- [AWS managed policies for AWS CloudFormation](./security-iam-awsmanpol.md)
- [Cross-service confused deputy prevention](./cross-service-confused-deputy-prevention.md)
- [Forward access sessions (FAS) requests and permission evaluation](./fas-requests-and-permission-evaluation.md)
- [Logging CloudFormation API calls with AWS CloudTrail](./cfn-api-logging-cloudtrail.md)
- [Security best practices for CloudFormation](./security-best-practices.md)
- [Access CloudFormation using an interface endpoint (AWS PrivateLink)](./vpc-interface-endpoints.md)
