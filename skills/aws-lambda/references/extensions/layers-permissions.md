---
source: https://docs.aws.amazon.com/lambda/latest/dg/layers-permissions.html
---

# Controlling access to Lambda layers

## Signature / Usage

This topic describes how Lambda controls who can manage a layer and who can use the layer versions.

Layer publishers and layer consumers each need permissions:
- **Publishing and sharing a layer** – As a layer publisher, you use identity-based policies to control who can create, update, tag, and delete your layers, and who can publish layer versions. To let other accounts use a layer version, you add statements to the resource-based policy of that layer version. For more information about publisher permissions and sharing, see [Permissions for layer publishers](https://docs.aws.amazon.com/lambda/latest/dg/layers-permissions.html#layers-permissions-publisher) and [Sharing a layer version with other accounts](https://docs.aws.amazon.com/lambda/latest/dg/layers-permissions.html#layers-permissions-sharing).
- **Using a layer version** – As an administrator in a consumer account, you use identity-based policies to let roles add layer versions to Event Functions. For more information about consumer permissions, see [Grant consumers permission to use layer versions](https://docs.aws.amazon.com/lambda/latest/dg/layers-permissions.html#layers-permissions-consumer).

Publishers and administrators can also use tags on layers to control access with attribute-based access control (ABAC). Security and organization administrators can use service control policies (SCPs) to limit how principals create layers and share layer versions. For more information about tag-based access control and SCPs for layers, see [Using tags to control access to layers](https://docs.aws.amazon.com/lambda/latest/dg/layers-permissions.html#layers-permissions-tags) and [Governing layers in your organization](https://docs.aws.amazon.com/lambda/latest/dg/layers-permissions.html#layers-permissions-restrict).

For a list of IAM actions, ARN formats, and condition keys for layers, see [Permissions reference for layers](https://docs.aws.amazon.com/lambda/latest/dg/layers-permissions.html#layers-permissions-reference).

### How access to layers works

Lambda checks two kinds of permissions for layers:
- **Permissions to manage a layer** – Actions that create, view, update, tag, and delete a layer, and actions that publish, share, and delete layer versions. Only the account that owns a layer can manage the layer. Another account can't view, update, or delete your layer, even if you share a layer version with that account.
- **Permission to use a layer version** – To add a layer version to an Event Function, the caller needs permission for the `lambda:GetLayerVersion` action on the layer version ARN. Lambda checks this action for each layer version when a principal calls `CreateFunction` or `UpdateFunctionConfiguration` with layers in the Event Function configuration.

How Lambda checks `lambda:GetLayerVersion` depends on whether the Event Function and the layer are in the same account:
- **Same account** – If the Event Function and the layer are in the same account, an identity-based policy that allows the action is enough.
- **Cross-account** – Both policies must allow the action. The consumer's identity-based policy must allow it, and the resource-based policy of the layer version must allow it for the consumer's account.

SCPs and permissions boundaries can also deny these actions, even if other policies allow them. For more information about how IAM evaluates cross-account requests, see [Cross-account policy evaluation logic](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic-cross-account.html) in the *IAM User Guide*.

Policies for layers attach in two places:
- **Identity-based policies** – Identity-based policies attach to IAM users and roles. A statement can name a layer ARN, layer version ARNs, or both, and a tag condition checks the tags on the layer for actions on the layer and on each of its layer versions. To control actions on all layer versions of a layer, use a layer version ARN pattern such as `layer:my-layer:*`.
- **Layer version policies** – A resource-based policy exists only on a layer version. You add statements to it with [AddLayerVersionPermission](https://docs.aws.amazon.com/lambda/latest/api/API_AddLayerVersionPermission.html) to share that layer version with other accounts. A layer doesn't have a resource-based policy, and layers and layer versions don't support the `PutResourcePolicy` operation.

The examples in this topic use the following values:
- Layer publisher account: `123456789012`
- Layer: `my-layer` in the `us-east-1` Region
- Consumer accounts: `111122223333` and `444455556666`
- Organization: `o-a1b2c3d4e5`

### Permissions for layer publishers

As a layer publisher, you need permissions to create and manage the layer, to publish and delete layer versions, to manage tags, and to share layer versions. Some actions act on the layer and some act on a layer version:
- The `lambda:CreateLayer`, `lambda:GetLayer`, `lambda:UpdateLayer`, `lambda:DeleteLayer`, `lambda:PublishLayerVersion`, `lambda:ListLayerVersions`, and tagging actions act on the layer ARN.
- The `lambda:GetLayerVersion`, `lambda:DeleteLayerVersion`, `lambda:AddLayerVersionPermission`, `lambda:RemoveLayerVersionPermission`, and `lambda:GetLayerVersionPolicy` actions act on the layer version ARN.

To add tags when you create a layer, a principal needs permission for both `lambda:CreateLayer` and `lambda:TagResource`. If a request to create a layer doesn't include tags, Lambda checks only `lambda:CreateLayer`.

The following identity-based policy lets a role in the publisher account manage layers whose names start with `my-`, manage the tags on those layers, and publish and share layer versions of those layers.

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "ManageLayers",
            "Effect": "Allow",
            "Action": [
                "lambda:CreateLayer",
                "lambda:GetLayer",
                "lambda:UpdateLayer",
                "lambda:DeleteLayer",
                "lambda:PublishLayerVersion",
                "lambda:ListLayerVersions",
                "lambda:TagResource",
                "lambda:UntagResource",
                "lambda:ListTags"
            ],
            "Resource": "arn:aws:lambda:us-east-1:123456789012:layer:my-*"
        },
        {
            "Sid": "ManageLayerVersions",
            "Effect": "Allow",
            "Action": [
                "lambda:GetLayerVersion",
                "lambda:DeleteLayerVersion",
                "lambda:AddLayerVersionPermission",
                "lambda:RemoveLayerVersionPermission",
                "lambda:GetLayerVersionPolicy"
            ],
            "Resource": "arn:aws:lambda:us-east-1:123456789012:layer:my-*:*"
        },
        {
            "Sid": "ListLayers",
            "Effect": "Allow",
            "Action": "lambda:ListLayers",
            "Resource": "*"
        }
    ]
}
```

To publish a layer version from an object in Amazon S3, Lambda reads the object with the principal's credentials. The principal needs permission for the `s3:GetObject` action on the object. If you specify an object version, the principal also needs permission for the `s3:GetObjectVersion` action. For instructions on publishing a layer version, see [Publishing a layer version](https://docs.aws.amazon.com/lambda/latest/dg/creating-deleting-layers.html#layers-create).

If you publish a layer version that references the object in your bucket instead of copying it, the bucket policy must also grant the Lambda service principal access to the object. For more information about this storage mode, see [Self-managed S3 code storage](https://docs.aws.amazon.com/lambda/latest/dg/configuration-self-managed-storage.html).

### Sharing a layer version with other accounts

To let other accounts use a layer version, add a statement to the resource-based policy of that layer version with the [AddLayerVersionPermission](https://docs.aws.amazon.com/lambda/latest/api/API_AddLayerVersionPermission.html) API operation. Each statement grants the `lambda:GetLayerVersion` action, which is the only action that a layer version policy can grant. You don't write the layer version policy as a JSON document. Each [AddLayerVersionPermission](https://docs.aws.amazon.com/lambda/latest/api/API_AddLayerVersionPermission.html) request adds one statement, and Lambda builds the policy from those statements, so the examples in this section use the `add-layer-version-permission` command. You can share a layer version in the following ways:
- With a specific AWS account
- With all accounts in an organization in AWS Organizations
- Publicly, with all AWS accounts

A layer version policy applies only to that layer version, so when you publish a new layer version, add statements to the policy of the new layer version. A layer doesn't have a resource-based policy, so you can't share a layer or let other accounts manage your layer or the layer tags. Tag-based policies are identity-based policies or SCPs, so they control principals in your own account or organization and don't share layer versions with other accounts. For more information, see [How access to layers works](https://docs.aws.amazon.com/lambda/latest/dg/layers-permissions.html#layers-permissions-how). For more examples of sharing layer versions, see [Granting Lambda layer access to other accounts](https://docs.aws.amazon.com/lambda/latest/dg/permissions-layer-cross-account.html).

#### Share a layer version with an account

The following command lets account `111122223333` use version 3 of `my-layer`.

```bash
aws lambda add-layer-version-permission \
  --layer-name {{my-layer}} \
  --version-number {{3}} \
  --statement-id {{share-with-111122223333}} \
  --action lambda:GetLayerVersion \
  --principal {{111122223333}}
```

You should see output similar to the following:

```json
{
    "Statement": "{\"Sid\":\"share-with-111122223333\",\"Effect\":\"Allow\",\"Principal\":{\"AWS\":\"arn:aws:iam::111122223333:root\"},\"Action\":\"lambda:GetLayerVersion\",\"Resource\":\"arn:aws:lambda:us-east-1:123456789012:layer:my-layer:3\"}",
    "RevisionId": "{{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}"
}
```

When you share with an account, an administrator in that account decides which users and roles can use the layer version.

#### Share a layer version with an organization

To share a layer version with all accounts in an organization, set the principal to `*` and specify the organization ID. The following command lets all accounts in organization `o-a1b2c3d4e5` use version 3 of `my-layer`.

```bash
aws lambda add-layer-version-permission \
  --layer-name {{my-layer}} \
  --version-number {{3}} \
  --statement-id {{share-with-org}} \
  --action lambda:GetLayerVersion \
  --principal '*' \
  --organization-id {{o-a1b2c3d4e5}}
```

Lambda adds an `aws:PrincipalOrgID` condition to the statement, so only accounts in the organization can use the layer version.

#### Share a layer version publicly

To share a layer version with all AWS accounts, set the principal to `*` and don't specify an organization ID.

```bash
aws lambda add-layer-version-permission \
  --layer-name {{my-layer}} \
  --version-number {{3}} \
  --statement-id {{share-publicly}} \
  --action lambda:GetLayerVersion \
  --principal '*'
```

> [!IMPORTANT]
> Before you share a layer version publicly, consider the following:  
>
> - Any AWS account can add the layer version to its Event Functions. You don't know in advance who your consumers are.
> - Principals that have `lambda:GetLayerVersion` permission can download the layer content. Make sure that the layer doesn't contain secrets, credentials, or other data that you don't want to share.
> - The layer code runs with the permissions of each consumer Event Function's execution role.

#### View and remove sharing permissions

To view the resource-based policy of a layer version, run the `get-layer-version-policy` command.

```bash
aws lambda get-layer-version-policy \
  --layer-name {{my-layer}} \
  --version-number {{3}}
```

To remove a statement, run the `remove-layer-version-permission` command with the statement ID.

```bash
aws lambda remove-layer-version-permission \
  --layer-name {{my-layer}} \
  --version-number {{3}} \
  --statement-id {{share-with-111122223333}}
```

After you remove a statement, the principals that it allowed can't create or update Event Functions to use that layer version. Event Functions that already use the layer version can continue to use it.

### Grant consumers permission to use layer versions

If you use a layer version from another account, the resource-based policy of the layer version isn't enough. An administrator in your account must also grant you access in an identity-based policy. For more information about how Lambda checks layer permissions, see [How access to layers works](https://docs.aws.amazon.com/lambda/latest/dg/layers-permissions.html#layers-permissions-how).

The following identity-based policy is for a role in consumer account `111122223333`. It lets the role create and update Event Functions that use any layer version of `my-layer` in publisher account `123456789012`. It also lets the role pass an execution role to Lambda.

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "ManageFunctions",
            "Effect": "Allow",
            "Action": [
                "lambda:CreateFunction",
                "lambda:UpdateFunctionConfiguration",
                "lambda:GetFunction"
            ],
            "Resource": "arn:aws:lambda:us-east-1:111122223333:function:*"
        },
        {
            "Sid": "UseSharedLayer",
            "Effect": "Allow",
            "Action": "lambda:GetLayerVersion",
            "Resource": "arn:aws:lambda:us-east-1:123456789012:layer:my-layer:*"
        },
        {
            "Sid": "PassExecutionRole",
            "Effect": "Allow",
            "Action": "iam:PassRole",
            "Resource": "arn:aws:iam::111122223333:role/my-function-execution-role",
            "Condition": {
                "StringEquals": {
                    "iam:PassedToService": "lambda.amazonaws.com"
                }
            }
        }
    ]
}
```

In this example, the role can use any layer version of `my-layer`. However, the publisher's resource-based policies still limit which layer versions the role can use. To limit the role to specific layer versions, list the layer version ARNs in the `Resource` element.

The `PassExecutionRole` statement lets the role pass the Event Function's execution role, and the `iam:PassedToService` condition limits the role to passing the execution role only to Lambda. For more information about execution roles, see [Defining Lambda Event Function permissions with an execution role](https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.html).

Consumers need permission only for the layer versions that they use, not for the layer. Consumers can't call [GetLayer](https://docs.aws.amazon.com/lambda/latest/api/API_GetLayer.html) or [ListTags](https://docs.aws.amazon.com/lambda/latest/api/API_ListTags.html) on a layer in another account.

### Using tags to control access to layers

You apply tags to a layer. When an IAM policy has a tag condition, Lambda checks the tags on the layer for actions on the layer and on each of its layer versions. This is called attribute-based access control (ABAC). For more information about adding tags to a layer, see [Layer tags](https://docs.aws.amazon.com/lambda/latest/dg/layers-resource.html#layers-resource-tags). For more information about ABAC in Lambda, see [Using attribute-based access control in Lambda](https://docs.aws.amazon.com/lambda/latest/dg/attribute-based-access-control.html).

You can't tag a layer version. For actions on a layer version, the `aws:ResourceTag` condition key checks the tags on the layer. This includes layer versions that you published before you created the layer.

Lambda supports the following tag condition keys for layers:
- `aws:ResourceTag/{{key}}` – For actions on a layer or a layer version.
- `aws:RequestTag/{{key}}` – For `lambda:CreateLayer` and `lambda:TagResource`.
- `aws:TagKeys` – For `lambda:CreateLayer`, `lambda:TagResource`, and `lambda:UntagResource`.

> [!IMPORTANT]
> For tag-based policies to work as you intend, create the layer first, with the tags that your policies require. Tag conditions match only the tags on a layer. Layer versions that don't have a layer have no tags to match, so a statement that allows an action only when the layer has a specific tag doesn't allow that action on those layer versions. A statement that denies an action when a tag is missing, such as a `Null` condition, denies that action on those layer versions. After you create a layer for existing layer versions, Lambda evaluates tag conditions for those layer versions against the tags on the new layer. For more information about creating a layer for existing layer versions, see [Create a layer for existing layer versions](https://docs.aws.amazon.com/lambda/latest/dg/layers-resource.html#layers-resource-existing).

#### Tag-based access for layer publishers

The following identity-based policy lets a principal manage a layer and its layer versions only when the layer has a `project` tag that matches the principal's `project` tag. Because `lambda:PublishLayerVersion` acts on the layer ARN, the first statement also controls who can publish layer versions.

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "ManageLayersWithMatchingProjectTag",
            "Effect": "Allow",
            "Action": [
                "lambda:GetLayer",
                "lambda:UpdateLayer",
                "lambda:DeleteLayer",
                "lambda:PublishLayerVersion",
                "lambda:ListLayerVersions"
            ],
            "Resource": "arn:aws:lambda:us-east-1:123456789012:layer:*",
            "Condition": {
                "StringEquals": {
                    "aws:ResourceTag/project": "${aws:PrincipalTag/project}"
                }
            }
        },
        {
            "Sid": "ManageVersionsWithMatchingProjectTag",
            "Effect": "Allow",
            "Action": [
                "lambda:GetLayerVersion",
                "lambda:DeleteLayerVersion",
                "lambda:AddLayerVersionPermission",
                "lambda:RemoveLayerVersionPermission",
                "lambda:GetLayerVersionPolicy"
            ],
            "Resource": "arn:aws:lambda:us-east-1:123456789012:layer:*:*",
            "Condition": {
                "StringEquals": {
                    "aws:ResourceTag/project": "${aws:PrincipalTag/project}"
                }
            }
        }
    ]
}
```

The following identity-based policy lets a principal create a layer only if the layer name starts with the principal's `project` tag value and the request includes a `project` tag that matches the principal's `project` tag. Because a request to create a layer with tags also requires `lambda:TagResource`, the policy allows both actions with the same conditions.

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "CreateLayerWithMatchingProjectTag",
            "Effect": "Allow",
            "Action": [
                "lambda:CreateLayer",
                "lambda:TagResource"
            ],
            "Resource": "arn:aws:lambda:us-east-1:123456789012:layer:${aws:PrincipalTag/project}-*",
            "Condition": {
                "StringEquals": {
                    "aws:RequestTag/project": "${aws:PrincipalTag/project}",
                    "aws:ResourceTag/project": "${aws:PrincipalTag/project}"
                },
                "ForAllValues:StringEquals": {
                    "aws:TagKeys": [
                        "project"
                    ]
                }
            }
        }
    ]
}
```

The policy uses the following conditions:
- `aws:RequestTag/project` – The request must set the `project` tag to the principal's value.
- `aws:ResourceTag/project` – Because the statement also allows `lambda:TagResource`, this condition stops the principal from retagging an existing layer that belongs to another project. When you create a layer, `aws:ResourceTag` uses the tags in the request, so this condition doesn't block the create request.
- `aws:TagKeys` – The request can include only the `project` tag. If you create layers with CloudFormation, the request can also include stack-level tags. Add those tag keys to the list. The condition key doesn't include tag keys that begin with `aws:`, such as the `aws:cloudformation:*` tags that CloudFormation adds, so you don't need to list them.

The `Resource` element limits the principal to layer names that start with the principal's `project` tag value, such as `project-a-my-layer` for a principal with the tag `project=project-a`. The name limit matters because a principal that can create a layer for existing layer versions that don't have a layer controls the layer and all of those layer versions. Don't replace the name limit with `layer:*` unless you trust the principal with every layer name in the account. The name limit separates projects only if no `project` tag value, followed by a hyphen, is the start of another project's layer names. For example, a principal with the tag `project=project` matches `project-a-my-layer`.

#### Tag-based access for layer consumers

In the account that owns a layer, you can use tags to control which layer versions principals can add to Event Functions. The following identity-based policy lets a principal use a layer version in account `123456789012` only if the layer has the tag `approved` with the value `true`. To make sure that the condition applies, verify that no other statements, including layer version policies that share a layer version with your organization or publicly, grant the principal `lambda:GetLayerVersion` on those layer versions. Attach the policy to the IAM users or roles that create and update Event Functions, as you would any identity-based policy. It isn't a resource-based policy, and you don't apply it to the layer.

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "UseApprovedLayers",
            "Effect": "Allow",
            "Action": "lambda:GetLayerVersion",
            "Resource": "arn:aws:lambda:us-east-1:123456789012:layer:*:*",
            "Condition": {
                "StringEquals": {
                    "aws:ResourceTag/approved": "true"
                }
            }
        }
    ]
}
```

This example applies to layers in your own account. To control which layer versions from other accounts principals can use, use the `lambda:Layer` condition key, as shown in [Allow only layers from specific accounts](https://docs.aws.amazon.com/lambda/latest/dg/layers-permissions.html#layers-permissions-restrict-use).

### Governing layers in your organization

A layer version that you share can contain code, files, and data from your organization. Event Functions that use the layer version can read the layer version contents, including Event Functions in other accounts. Event Functions that use a layer version from another account run that account's code with the permissions of their execution role.

If you're a security or organization administrator, you can use SCPs to control which layer versions principals in your organization can use, how principals share layer versions, and how principals create layers.

SCPs don't grant permissions. They only limit the permissions that other policies grant. SCPs don't affect principals in the organization's management account. For more information about SCPs, see [Service control policies (SCPs)](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html) in the *AWS Organizations User Guide*.

#### Allow only layers from specific accounts

To control which layer versions principals can add to Event Functions, use the `lambda:Layer` condition key with the `lambda:CreateFunction` and `lambda:UpdateFunctionConfiguration` actions. The condition key contains the ARNs of the layer versions in the request. The following SCP denies requests that include a layer version from any account other than `123456789012` or `999988887777`.

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "DenyLayersFromOtherAccounts",
            "Effect": "Deny",
            "Action": [
                "lambda:CreateFunction",
                "lambda:UpdateFunctionConfiguration"
            ],
            "Resource": "*",
            "Condition": {
                "ForAnyValue:StringNotLike": {
                    "lambda:Layer": [
                        "arn:aws:lambda:*:123456789012:layer:*:*",
                        "arn:aws:lambda:*:999988887777:layer:*:*"
                    ]
                }
            }
        }
    ]
}
```

This SCP denies a request if any layer version in the request comes from an account that isn't in the list. Requests that don't include the `Layers` parameter aren't affected. The `Layers` parameter replaces the whole list of layer versions for the Event Function. As a result, the SCP denies a request that includes the `Layers` parameter if any layer version in the list comes from another account, including a layer version that the Event Function already uses.

Layer versions that AWS or partners publish are in accounts that AWS or the partners own. To allow those layer versions, add those accounts to the list. The example ARNs use the `aws` partition. If your organization is in another partition, use that partition in the ARNs.

To exempt a role, add the `aws:PrincipalArn` condition key with the `ArnNotLike` operator, as shown in the following section. For more information about using `lambda:Layer` in identity-based policies, see [Granting users access to a Lambda layer](https://docs.aws.amazon.com/lambda/latest/dg/permissions-user-layer.html).

#### Prevent principals from sharing layer versions

To stop principals from sharing layer versions publicly or with other accounts, deny the `lambda:AddLayerVersionPermission` action. The following SCP denies this action for all principals except the `PlatformLayerAdmin` role.

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "DenyLayerSharingExceptPlatformRole",
            "Effect": "Deny",
            "Action": "lambda:AddLayerVersionPermission",
            "Resource": "*",
            "Condition": {
                "ArnNotLike": {
                    "aws:PrincipalArn": "arn:aws:iam::*:role/PlatformLayerAdmin"
                }
            }
        }
    ]
}
```

A principal in any account that can create a role named `PlatformLayerAdmin` can bypass this SCP. Tightly control who can create and assume an exempt role. For example, specify the account ID in the role ARN instead of `*`. For more information about this condition key, see [aws:PrincipalArn](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-principalarn) in the *IAM User Guide*.

[AddLayerVersionPermission](https://docs.aws.amazon.com/lambda/latest/api/API_AddLayerVersionPermission.html) is the only operation that adds a statement to a layer version policy. The `AWS::Lambda::LayerVersionPermission` resource type in CloudFormation uses the same action, and layers and layer versions don't support the `PutResourcePolicy` operation, so this SCP covers every way to share a layer version. The SCP doesn't remove statements that already exist. To stop existing sharing, remove those statements with [RemoveLayerVersionPermission](https://docs.aws.amazon.com/lambda/latest/api/API_RemoveLayerVersionPermission.html). Denying `lambda:GetLayerVersion` doesn't stop sharing with accounts outside your organization, because an SCP limits only principals in your organization.

#### Require a layer with a tag before publishing layer versions

The following SCP requires a `team` tag on layers, so principals must create a layer, with the tag, before they publish layer versions under that layer name. This SCP has three statements that do the following:
- Deny requests to create a layer unless the request includes a `team` tag.
- Deny requests to publish a layer version unless the layer has a `team` tag. Layer versions that don't have a layer have no tags, so this statement also denies requests to publish a layer version under any layer name that doesn't have a layer.
- Deny requests to remove the `team` tag.

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "DenyCreateLayerWithoutTeamTag",
            "Effect": "Deny",
            "Action": "lambda:CreateLayer",
            "Resource": "*",
            "Condition": {
                "Null": {
                    "aws:RequestTag/team": "true"
                }
            }
        },
        {
            "Sid": "DenyPublishToLayersWithoutTeamTag",
            "Effect": "Deny",
            "Action": "lambda:PublishLayerVersion",
            "Resource": "*",
            "Condition": {
                "Null": {
                    "aws:ResourceTag/team": "true"
                }
            }
        },
        {
            "Sid": "DenyRemovingTeamTag",
            "Effect": "Deny",
            "Action": "lambda:UntagResource",
            "Resource": "arn:aws:lambda:*:*:layer:*",
            "Condition": {
                "ForAnyValue:StringEquals": {
                    "aws:TagKeys": [
                        "team"
                    ]
                }
            }
        }
    ]
}
```

> [!IMPORTANT]
> Before you apply the second statement, create a layer with a `team` tag for each layer name that has layer versions but no layer. Otherwise, principals can't publish new layer versions under those layer names.  
> After you apply the second statement, create each new layer with a `team` tag before you publish the first layer version. Use the `CreateLayer` operation or the `AWS::Lambda::Layer` resource type. Requests to publish a layer version under a layer name that doesn't have a layer are denied.

### Permissions reference for layers

This section lists the IAM actions, resource ARN formats, and condition keys for layers.

#### IAM actions for layers

The following table lists the IAM actions for layers, the resource type that each action acts on, the tag condition keys that each action supports, and who typically uses each action.

| Action | Resource type | Tag condition keys | Used by |
| --- | --- | --- | --- |
| lambda:ListLayers | \* | None | Layer publishers |
| lambda:CreateLayer | Layer | aws:RequestTag, aws:TagKeys, aws:ResourceTag | Layer publishers |
| lambda:GetLayer, lambda:UpdateLayer, lambda:DeleteLayer | Layer | aws:ResourceTag | Layer publishers |
| lambda:PublishLayerVersion, lambda:ListLayerVersions | Layer | aws:ResourceTag | Layer publishers |
| lambda:TagResource | Layer | aws:RequestTag, aws:TagKeys, aws:ResourceTag | Layer publishers |
| lambda:UntagResource | Layer | aws:TagKeys, aws:ResourceTag | Layer publishers |
| lambda:ListTags | Layer | aws:ResourceTag | Layer publishers |
| lambda:DeleteLayerVersion, lambda:AddLayerVersionPermission, lambda:RemoveLayerVersionPermission, lambda:GetLayerVersionPolicy | Layer version | aws:ResourceTag (checks the tags on the layer) | Layer publishers |
| lambda:GetLayerVersion | Layer version | aws:ResourceTag (checks the tags on the layer) | Layer publishers, and layer consumers to add a layer version to an Event Function |

The `lambda:GetLayerVersion` action also controls access to the [GetLayerVersionByArn](https://docs.aws.amazon.com/lambda/latest/api/API_GetLayerVersionByArn.html) API operation. The `lambda:PutResourcePolicy`, `lambda:GetResourcePolicy`, and `lambda:DeleteResourcePolicy` actions don't apply to layers or layer versions.

#### Resource ARN formats for layers

The following table shows the ARN format for each resource type. You can use the `*` wildcard to match all layers or all layer versions of a layer. In IAM policies, a `*` wildcard also matches colons, so a layer pattern such as `layer:*` also matches layer version ARNs. To keep a statement to one resource type, list only the actions for that resource type in the statement.

| Resource type | ARN format | Wildcard example |
| --- | --- | --- |
| Layer | arn:aws:lambda:{{region}}:{{account-id}}:layer:{{layer-name}} | arn:aws:lambda:us-east-1:123456789012:layer:\* |
| Layer version | arn:aws:lambda:{{region}}:{{account-id}}:layer:{{layer-name}}:{{version-number}} | arn:aws:lambda:us-east-1:123456789012:layer:my-layer:\* |

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/layers-permissions.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/layers-permissions.md; retrieved 2026-12-23; guide Document history latest entry 2026-12-17)
- Mechanical change (MD051): the in-page fragment links (`#layers-permissions-publisher`, `#layers-permissions-sharing`, `#layers-permissions-consumer`, `#layers-permissions-tags`, `#layers-permissions-restrict`, `#layers-permissions-reference`, `#layers-permissions-how`, `#layers-permissions-restrict-use`) were made absolute URLs of this page (https://docs.aws.amazon.com/lambda/latest/dg/layers-permissions.html#<fragment>); the wording is unchanged.
- The `{{...}}` values in the commands, code and text are placeholders as written in the source page (the replaceable values of the Markdown twin), not literal values; replace them before running the commands or building the code.
- Safety: the `--principal '*'` examples are intentionally broad: without `--organization-id` they share the layer version with all AWS accounts; consider the points in the public sharing note above before running it.
- Safety: `"Resource": "*"` appears intentionally for `lambda:ListLayers` (its resource type is `*`) and in SCP `Deny` statements; the `role/PlatformLayerAdmin` ARN with `*` as the account can be bypassed from any account that can create a role with that name, as the text states.

## Related

- [extensions](./README.md)
- [layers-resource](./layers-resource.md)
- [creating-deleting-layers](./creating-deleting-layers.md)
- [layers-cfn](./layers-cfn.md)
