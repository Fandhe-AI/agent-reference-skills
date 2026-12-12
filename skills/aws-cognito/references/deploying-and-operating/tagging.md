---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/tagging.html
---

# Tagging Amazon Cognito resources

## Signature / Usage

A *tag* is a metadata label that you or AWS assigns to an AWS resource. Each tag consists of a *key* and a *value*. For tags that you assign, you define the key and value. For example, you might define the key as `stage` and the value for one resource as `test`.

Tags help you do the following:
- Identify and organize your AWS resources. Many AWS services support tagging, so that you can assign the same tag to resources from different services. This helps you indicate which resources are related. For example, you could assign the same tag to an Amazon Cognito user pool that you assign to an Amazon DynamoDB table.
- Track your AWS costs. You can activate these tags on the AWS Billing and Cost Management dashboard. AWS uses cost allocation tags to categorize your costs and deliver a monthly cost allocation report to you. For more information, see [Use cost allocation tags](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/cost-alloc-tags.html) in the *AWS Billing User Guide*.
- Control access to your resources based on the tags that are assigned to them. You can control access by specifying tag keys and values in the conditions for an AWS Identity and Access Management (IAM) policy. For example, you could allow a user to update a user pool only if the user pool has an `owner` tag with a value of that user's name. For more information, see [Controlling access using tags](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_tags.html) in the *IAM User Guide*.

You can use the AWS Command Line Interface or the Amazon Cognito API to add, edit, or delete tags for both user and identity pools. You can also manage tags for user pools by using the Amazon Cognito console.

For tips on using tags, see the [AWS tagging strategies](https://aws.amazon.com/answers/account-management/aws-tagging-strategies/) post on the *AWS Answers* blog. 

The following sections provide more information about tags for Amazon Cognito.

### Supported resources in Amazon Cognito

The following resources in Amazon Cognito support tagging: 
- User pools
- Identity pools

### Tag restrictions

The following restrictions apply to tags on Amazon Cognito resources:
- Maximum number of tags that you can assign to a resource – 50 
- Maximum key length – 128 Unicode characters 
- Maximum value length – 256 Unicode characters 
- Valid characters for keys and values – a-z, A-Z, 0-9, space, and the following characters: \_ . : / = \+ - @
- Keys and values are case sensitive
- Don't use `aws:` as a prefix for keys; it's reserved for AWS use

### Managing tags using the Amazon Cognito console

You can use the Amazon Cognito console to manage the tags that are assigned to your user pools.

**To add tags to a user pool**

1. Navigate to the [Amazon Cognito console](https://console.aws.amazon.com/cognito/home). If prompted, enter your AWS credentials.

1. Choose **User Pools**.

1. Choose an existing user pool from the list, or [create a user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pool-as-user-directory.html).

1. Choose the **Settings** menu and locate the **Tags** tab.

1. Choose **Add tags** to add your first tag. If you have previously assigned tags to this user pool, in **Manage tags**, chose **Add another**.

1. Specify values for **Tag Key** and **Tag Value**.

1. For each additional tag that you want to add, choose **Add another**.

1. When you are finished adding tags, choose **Save changes**.

To tag an identity pool, navigate to the **Identity pools** menu and select or create an identity pool. In the **Identity pool properties** tab, locate **Tags**. Choose **Add tag**.

### AWS CLI examples

The AWS CLI provides commands that help you manage the tags that you assign to your Amazon Cognito user pools and identity pools. 

#### Assigning tags

Use the following commands to assign tags to your existing user pools and identity pools.

**Example `tag-resource` Command for user pools**  
Assign tags to a user pool by using [`tag-resource`](https://docs.aws.amazon.com/cli/latest/reference/cognito-idp/tag-resource.html) within the `cognito-idp` set of commands:  

```
$ aws cognito-idp tag-resource \
> --resource-arn {{user-pool-arn}} \
> --tags {{Stage=Test}}
```
This command includes the following parameters:  
- `resource-arn` – The Amazon Resource Name (ARN) of the user pool that you are applying tags to. To look up the ARN, choose the user pool in the Amazon Cognito console, and view the **Pool ARN** value on the **General settings** tab.
- `tags` – The key-value pairs of the tags, in the format `{{key}}={{value}}`.
To assign multiple tags at once, specify them in a comma-separated list:  

```
$ aws cognito-idp tag-resource \
> --resource-arn {{user-pool-arn}} \
> --tags {{Stage=Test,CostCenter=80432,Owner=SysEng}}
```

**Example `tag-resource` Command for identity pools**  
Assign tags to an identity pool by using [`tag-resource`](https://docs.aws.amazon.com/cli/latest/reference/cognito-identity/tag-resource.html) within the `cognito-identity` set of commands:  

```
$ aws cognito-identity tag-resource \
> --resource-arn {{identity-pool-arn}} \
> --tags {{Stage=Test}}
```
This command includes the following parameters:  
- `resource-arn` – The Amazon Resource Name (ARN) of the identity pool that you are applying tags to. To look up the ARN, choose the identity pool in the Amazon Cognito console, and choose **Edit identity pool**. Then, at **Identity pool ID**, choose **Show ARN**.
- `tags` – The key-value pairs of the tags, in the format `{{key}}={{value}}`.
To assign multiple tags at once, specify them in a comma-separated list:  

```
$ aws cognito-identity tag-resource \
> --resource-arn {{identity-pool-arn}} \
> --tags {{Stage=Test,CostCenter=80432,Owner=SysEng}}
```

#### Viewing tags

Use the following commands to view the tags that you have assigned to your user pools and identity pools.

**Example `list-tags-for-resource` Command for user pools**  
View the tags that are assigned to a user pool by using [`list-tags-for-resource`](https://docs.aws.amazon.com/cli/latest/reference/cognito-idp/list-tags-for-resource.html) within the `cognito-idp` set of commands:  

```
$ aws cognito-idp list-tags-for-resource --resource-arn {{user-pool-arn}}
```

**Example `list-tags-for-resource` Command for identity pools**  
View the tags that are assigned to an identity pool by using [`list-tags-for-resource`](https://docs.aws.amazon.com/cli/latest/reference/cognito-identity/list-tags-for-resource.html) within the `cognito-identity` set of commands:  

```
$ aws cognito-identity list-tags-for-resource --resource-arn {{identity-pool-arn}}
```

#### Removing tags

Use the following commands to remove tags from your user pools and identity pools.

**Example `untag-resource` Command for user pools**  
Remove tags from a user pool by using [`untag-resource`](https://docs.aws.amazon.com/cli/latest/reference/cognito-idp/untag-resource.html) within the `cognito-idp` set of commands:  

```
$ aws cognito-idp untag-resource \
> --resource-arn {{user-pool-arn}} \
> --tag-keys {{Stage CostCenter Owner}}
```
For the `--tag-keys` parameter, specify one or more tag keys. Don't include the tag values. Separate keys with spaces.

**Example `untag-resource` Command for identity pools**  
Remove tags from an identity pool by using [`untag-resource`](https://docs.aws.amazon.com/cli/latest/reference/cognito-identity/untag-resource.html) within the `cognito-identity` set of commands:  

```
$ aws cognito-identity untag-resource \
> --resource-arn {{identity-pool-arn}} \
> --tag-keys {{Stage CostCenter Owner}}
```
For the `--tag-keys` parameter, specify one or more tag keys. Don't include the tag values.

> [!IMPORTANT]
> After you delete a user or identity pool, tags related to the deleted pool can still appear in the console or API calls for up to 30 days after deletion.

#### Applying tags when you create resources

Use the following commands to assign tags at the moment you create a user pool or identity pool.

**Example `create-user-pool` Command with tags**  
When you create a user pool by using the [`create-user-pool`](https://docs.aws.amazon.com/cli/latest/reference/cognito-idp/create-user-pool.html) command, you can specify tags with the `--user-pool-tags` parameter:  

```
$ aws cognito-idp create-user-pool \
> --pool-name {{user-pool-name}} \
> --user-pool-tags {{Stage=Test,CostCenter=80432,Owner=SysEng}}
```
Key-value pairs for tags must be in the format `{{key}}={{value}}`. If you are adding multiple tags, specify them in a comma-separated list.

**Example `create-identity-pool` Command with tags**  
When you create an identity pool by using the [`create-identity-pool`](https://docs.aws.amazon.com/cli/latest/reference/cognito-identity/create-identity-pool.html) command, you can specify tags with the `--identity-pool-tags` parameter:  

```
$ aws cognito-identity create-identity-pool \
> --identity-pool-name {{identity-pool-name}} \
> --allow-unauthenticated-identities \
> --identity-pool-tags {{Stage=Test,CostCenter=80432,Owner=SysEng}}
```
Key-value pairs for tags must be in the format `{{key}}={{value}}`. If you are adding multiple tags, specify them in a comma-separated list.

### Managing tags using the Amazon Cognito API

You can use the following actions in the Amazon Cognito API to manage the tags for your user pools and identity pools.

#### API actions for user pool tags

Use the following API actions to assign, view, and remove tags for user pools.
- [TagResource](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_TagResource.html)
- [ListTagsForResource](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_ListTagsForResource.html)
- [UntagResource](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_UntagResource.html)
- [CreateUserPool](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_CreateUserPool.html)

#### API actions for identity pool tags

Use the following API actions to assign, view, and remove tags for identity pools.
- [TagResource](https://docs.aws.amazon.com/cognitoidentity/latest/APIReference/API_TagResource.html)
- [ListTagsForResource](https://docs.aws.amazon.com/cognitoidentity/latest/APIReference/API_ListTagsForResource.html)
- [UntagResource](https://docs.aws.amazon.com/cognitoidentity/latest/APIReference/API_UntagResource.html)
- [CreateIdentityPool](https://docs.aws.amazon.com/cognitoidentity/latest/APIReference/API_CreateIdentityPool.html)

### CloudFormation tagging permissions

When you create or update Amazon Cognito user pool or identity pool resources with AWS CloudFormation, CloudFormation can propagate stack-level tags and system-level tags to your resources. To permit this tag propagation, the IAM principal that deploys the stack must have tagging permissions in addition to the resource-creation permissions.

For example, to create a user pool with `cognito-idp:CreateUserPool`, the caller must also have the following permissions:
- `cognito-idp:TagResource`
- `cognito-idp:UntagResource`
- `cognito-idp:ListTagsForResource`

Similarly, to create an identity pool with `cognito-identity:CreateIdentityPool`, the caller must also have the following permissions:
- `cognito-identity:TagResource`
- `cognito-identity:UntagResource`
- `cognito-identity:ListTagsForResource`

Without these permissions, stack creation or update can fail when CloudFormation attempts to apply tags to the resource. If you see an access-denied error related to tagging during a stack operation, verify that your IAM policy includes these permissions.

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/tagging.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/tagging.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10)
- Mechanical change: heading levels are shifted under the template sections; list markers `+` are written as `-`; the wording is unchanged.
- Distinction: this page describes Amazon Cognito user pools as an AWS service. For a TypeScript authentication library see the `better-auth` skill, for Supabase Auth the `supabase` skill, and for Google Cloud Identity Platform the `gcp-security` skill. IAM policies that use tag conditions are covered by the `aws-iam` skill.

## Related

- [README](./README.md)
- [Quotas in Amazon Cognito](./quotas.md)
- [Multi-Region replication for user pools](./user-pool-multi-region.md)
- [Point-in-time recovery for user pools](./user-pool-point-in-time-recovery.md)
- [Managing Amazon Cognito costs](./tracking-cost-managing.md)
- [Troubleshoot Amazon Cognito](./troubleshooting.md)
