---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-org-shared.html
---

# Share a private resource type with your organization

## Signature / Usage

If you use AWS Organizations, you can register a private resource type once in your management account. Other accounts in your organization can then use it. Member accounts don't register or activate the type. They use the type name in a template, and CloudFormation resolves it to the shared type.

To control which accounts can use the type, you attach a *type policy*. A type policy is a resource-based policy. It lists the accounts or organizational units (OUs) that can use the type. It can also deny access to specific accounts or OUs.

Before you share a type, review the following requirements:
- **Management account** – You can create, view, and delete type policies only from your organization's management account. The type must be a private type registered in that account. Delegated administrator accounts aren't supported.
- **Resource types only** – You can share private resource types. You can't share Hooks or modules.
- **Regions** – Type policies are Regional. Register the type and attach a type policy in each AWS Region where members need the type.

For more information about how CloudFormation handles credentials, logging, and type name resolution for shared types, see [Security considerations for resource types shared with your organization](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-org-shared-security.html).

### Type policy syntax

A type policy is an IAM policy document with the `Version` value `2012-10-17`. It must follow these rules:
- **`Action`** – Must be `cloudformation:DescribeType`.
- **`Resource`** – Must be the type's unversioned ARN. For more information, see [Specify the resource in a type policy](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-org-shared-security.html#registry-org-shared-policy-arn).
- **`Principal`** – An account ID, an account root ARN such as `arn:aws:iam::{{444455556666}}:root`, or `"*"`. A statement can list up to 50 accounts. If you use `"*"`, you must include an organization condition.
- **`Condition`** – Optional for account principals. Required for the `"*"` principal. Use `aws:PrincipalOrgID` with `StringEquals`, or `aws:PrincipalOrgPaths` with `ForAnyValue:StringEquals` or `ForAnyValue:StringLike`. Values must be your organization or a path in it. Other condition keys and operators aren't supported.
- **`Effect`** – `Allow` or `Deny`. An explicit `Deny` overrides an `Allow`.
- **Size** – Up to 25 statements and 8,192 characters.

If a policy breaks these rules, `PutTypePolicy` rejects it with a `ValidationException`.

In the following examples, replace these values:
- Replace {{us-west-2}} with your Region.
- Replace {{111122223333}} with your management account ID.
- Replace {{MyOrg-Storage-Bucket}} with your type name. Replace each `::` with `-`.
- Replace {{o-exampleorgid}} and the OU paths with your organization ID and OU paths.

**Example: Share with the whole organization**  
The following type policy allows all accounts in the organization to use the type.

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Principal": "*",
            "Action": "cloudformation:DescribeType",
            "Resource": "arn:aws:cloudformation:{{us-west-2}}:{{111122223333}}:type/resource/{{MyOrg-Storage-Bucket}}",
            "Condition": {
                "StringEquals": {
                    "aws:PrincipalOrgID": "{{o-exampleorgid}}"
                }
            }
        }
    ]
}
```

**Example: Share with an OU and its child OUs**  
The following type policy allows accounts in an OU and in all of its child OUs to use the type. To match only accounts directly in the OU, use `ForAnyValue:StringEquals` and remove only the trailing `*`, keeping the trailing `/`.

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Principal": "*",
            "Action": "cloudformation:DescribeType",
            "Resource": "arn:aws:cloudformation:{{us-west-2}}:{{111122223333}}:type/resource/{{MyOrg-Storage-Bucket}}",
            "Condition": {
                "ForAnyValue:StringLike": {
                    "aws:PrincipalOrgPaths": "{{o-exampleorgid/r-exampleroot/ou-exampleroot-exampleou}}/*"
                }
            }
        }
    ]
}
```

**Example: Share with specific accounts**  
The following type policy allows two accounts to use the type.

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Principal": {
                "AWS": [
                    "{{444455556666}}",
                    "arn:aws:iam::{{777788889999}}:root"
                ]
            },
            "Action": "cloudformation:DescribeType",
            "Resource": "arn:aws:cloudformation:{{us-west-2}}:{{111122223333}}:type/resource/{{MyOrg-Storage-Bucket}}"
        }
    ]
}
```

**Example: Share with the organization except one OU**  
The following type policy allows all accounts in the organization to use the type, except accounts in one OU and its child OUs.

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Principal": "*",
            "Action": "cloudformation:DescribeType",
            "Resource": "arn:aws:cloudformation:{{us-west-2}}:{{111122223333}}:type/resource/{{MyOrg-Storage-Bucket}}",
            "Condition": {
                "StringEquals": {
                    "aws:PrincipalOrgID": "{{o-exampleorgid}}"
                }
            }
        },
        {
            "Effect": "Deny",
            "Principal": "*",
            "Action": "cloudformation:DescribeType",
            "Resource": "arn:aws:cloudformation:{{us-west-2}}:{{111122223333}}:type/resource/{{MyOrg-Storage-Bucket}}",
            "Condition": {
                "ForAnyValue:StringLike": {
                    "aws:PrincipalOrgPaths": "{{o-exampleorgid/r-exampleroot/ou-exampleroot-sandboxou}}/*"
                }
            }
        }
    ]
}
```

### Share a resource type (AWS CLI)

In the management account, you need permission for the `cloudformation:PutTypePolicy`, `cloudformation:GetTypePolicy`, and `cloudformation:DeleteTypePolicy` actions on the type. For an example identity policy, see [Specify the resource in a type policy](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-org-shared-security.html#registry-org-shared-policy-arn).

**To share a private resource type with your organization (AWS CLI)**

1. In the management account, register the type as a private type in the Region where you want to share it. For more information, see [Register a third-party private extension in your account](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-register-private-extension.html).

1. Save your type policy to a file, such as `type-policy.json`. For examples, see [Type policy syntax](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-org-shared.html#registry-org-shared-policy-syntax).

1. Use the [put-type-policy](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/put-type-policy.html) command to attach the policy to the type.

   ```
   aws cloudformation put-type-policy \
     --type RESOURCE \
     --type-name {{MyOrg::Storage::Bucket}} \
     --policy-document file://{{type-policy.json}} \
     --region {{us-west-2}}
   ```

   If the type already has a type policy, this command replaces it.

1. (Optional) Use the [get-type-policy](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/get-type-policy.html) command to view the policy.

   ```
   aws cloudformation get-type-policy \
     --type RESOURCE \
     --type-name {{MyOrg::Storage::Bucket}} \
     --region {{us-west-2}}
   ```

   The response includes the `PolicyDocument`, `OrganizationId`, `OwnerAccountId`, and `UpdatedAt` values. If the type has no type policy, the command returns a `TypePolicyNotFoundException`.

1. (Optional) From a member account, use the [describe-type](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/describe-type.html) command to confirm that the member can use the type.

   ```
   aws cloudformation describe-type \
     --type RESOURCE \
     --type-name {{MyOrg::Storage::Bucket}} \
     --region {{us-west-2}}
   ```

   For a shared type, the `Visibility` value is `ORG`. For more information, see [Information that members can see](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-org-shared-security.html#registry-org-shared-describe).

Members use the shared type in a template like any other resource type. If the type calls AWS APIs, members must specify a service role when they create or update the stack. For more information, see [Credentials for shared resource type handlers](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-org-shared-security.html#registry-org-shared-credentials).

Members can set their own configuration data for a shared type with [set-type-configuration](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/set-type-configuration.html). CloudFormation validates it against the type's schema. The configuration applies only to that member account.

### Stop sharing a resource type

To change which accounts can use the type, run `put-type-policy` with a new policy.

To stop sharing the type, use the [delete-type-policy](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/delete-type-policy.html) command from the management account. After you delete the type policy, member accounts can no longer use the type.

```
aws cloudformation delete-type-policy \
  --type RESOURCE \
  --type-name {{MyOrg::Storage::Bucket}} \
  --region {{us-west-2}}
```

You can't deregister a type while it has a type policy. Delete the type policy first.

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-org-shared.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-org-shared.md; retrieved 2026-12-23; guide Document history latest entry 2026-11-29)
- Omitted: the Topics link list (page navigation).
- Corrected from the official docs: the source says "To match only accounts directly in the OU, use `ForAnyValue:StringEquals` and remove the trailing `/*`."; https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.md (retrieved 2026-12-23) shows that the `ForAnyValue:StringEquals` condition for accounts attached directly to an OU uses a path value that ends with `/`, so only the trailing `*` is removed.

## Related

- [managing-extensions-with-the](./README.md)
- [Security considerations for resource types shared with your organization](./registry-org-shared-security.md)
- [Use third-party private extensions that have been shared with you](./registry-private.md)
- [Register a third-party private extension in your account](./registry-register-private-extension.md)
