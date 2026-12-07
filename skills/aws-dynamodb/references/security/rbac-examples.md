---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/rbac-examples.html
---

# DynamoDB resource-based policy examples

## Signature / Usage

When you specify an ARN in the `Resource` field of a resource-based policy, the policy takes effect only if the specified ARN matches the ARN of the DynamoDB resource to which it is attached.

> [!NOTE]
> Remember to replace the {{italicized}} text with your resource-specific information.

### Resource-based policy for a table

The following resource-based policy attached to a DynamoDB table named {{MusicCollection}}, gives the IAM users {{John}} and {{Jane}} permission to perform [GetItem](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_GetItem.html) and [BatchGetItem](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_BatchGetItem.html) actions on the {{MusicCollection}} resource.

#### JSON

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Sid": "1111",
        "Effect": "Allow",
        "Principal": {
          "AWS": [
            "arn:aws:iam::{{111122223333}}:user/{{username}}",
            "arn:aws:iam::{{111122223333}}:user/{{Jane}}"
          ]
        },
        "Action": [
          "dynamodb:GetItem",
          "dynamodb:BatchGetItem"
        ],
        "Resource": [
          "arn:aws:dynamodb:{{us-east-1}}:{{123456789012}}:table/{{MusicCollection}}"
        ]
    }
  ]
}
```

### Resource-based policy for a stream

The following resource-based policy attached to a DynamoDB stream named `2024-02-12T18:57:26.492` gives the IAM users {{John}} and {{Jane}} permission to perform [GetRecords](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_streams_GetRecords.html), [GetShardIterator](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_streams_GetShardIterator.html), and [DescribeStream](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_streams_DescribeStream.html) API actions on the `2024-02-12T18:57:26.492` resource.

#### JSON

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Sid": "1111",
      "Effect": "Allow",
      "Principal": {
        "AWS": [
          "arn:aws:iam::{{111122223333}}:user/{{username}}",
          "arn:aws:iam::{{111122223333}}:user/{{Jane}}"
        ]
      },
      "Action": [
        "dynamodb:DescribeStream",
        "dynamodb:GetRecords",
        "dynamodb:GetShardIterator"
      ],
      "Resource": [
        "arn:aws:dynamodb:{{us-east-1}}:{{123456789012}}:table/{{MusicCollection}}/stream/{{2024-02-12T18:57:26.492}}"
      ]
    }
  ]
}
```

### Resource-based policy with IP address conditions

You can apply a condition to restrict source IP addresses, virtual private clouds (VPCs), and VPC endpoint (VPCE). You can specify permissions based on the source addresses of the originating request. For example, you might want to allow a user to access DynamoDB resources only if they are being accessed from a specific IP source, such as a corporate VPN endpoint. Specify these IP addresses in the `Condition` statement.

The following example allows the user {{John}} access to any DynamoDB resource when the source IPs are `54.240.143.0/24` and `2001:DB8:1234:5678::/64`.

#### JSON

```json
{
  "Id":"PolicyId2",
  "Version":"2012-10-17",
  "Statement":[
    {
      "Sid":"AllowIPmix",
      "Effect":"Allow",
      "Principal": {
        "AWS": "arn:aws:iam::{{111111111111}}:user/{{username}}"
      },
      "Action":"dynamodb:*",
      "Resource":"*",
      "Condition": {
        "IpAddress": {
          "aws:SourceIp": [
            "54.240.143.0/24",
            "2001:DB8:1234:5678::/64"
          ]
        }
      }
    }
  ]
}
```

You can also deny all access to DynamoDB resources except when the source is a specific VPC endpoint, for example {{vpce-1a2b3c4d}}.

> [!IMPORTANT]
> A resource-based policy that contains only a `Deny` statement with `"Principal": "*"` denies access to every principal, including your own ability to update or delete the policy later. If you attach a policy that would lock you out in this way, DynamoDB rejects it with the following error: *The new resource policy will not allow you to update the resource policy in the future.* Adding a separate `Allow` statement does not resolve this, because an explicit `Deny` always overrides an `Allow`. To deny access to everyone except a specific VPC endpoint while retaining the ability to manage the policy, exempt the administering principal from the `Deny` statement by adding an `ArnNotEquals` condition on `aws:PrincipalArn`, as shown in the following example.

> [!IMPORTANT]
> When you use DAX with DynamoDB tables that have IP-based resource policies in IPv6-only environments, you must configure additional access rules. If your resource policy restricts access to the IPv4 address space `0.0.0.0/0` on tables, you must allow access for the IAM role associated with your DAX cluster. Add an `ArnNotEquals` condition to your policy to ensure DAX maintains access to your DynamoDB tables. For more information see, [DAX and IPv6](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.create-cluster.DAX_and_IPV6.html).

#### JSON

```json
{
  "Id":"PolicyId",
  "Version":"2012-10-17",
  "Statement": [
    {
      "Sid": "AccessToSpecificVPCEOnly",
      "Principal": "*",
      "Action": "dynamodb:*",
      "Effect": "Deny",
      "Resource": "*",
      "Condition": {
        "StringNotEquals":{
          "aws:sourceVpce":"{{vpce-1a2b3c4d}}"
        },
        "ArnNotEquals":{
          "aws:PrincipalArn":"{{arn:aws:iam::123456789012:role/AdminRole}}"
        }
      }
    }
  ]
}
```

### Resource-based policy using an IAM role

You can also specify an IAM service role in the resource-based policy. IAM entities that assume this role are bounded by the permissible actions specified for the role and to the specific set of resources within the resource-based policy.

The following example allows an IAM entity to perform all DynamoDB actions on the {{MusicCollection}} and {{MusicCollection}} DynamoDB resources.

#### JSON

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Sid": "1111",
      "Effect": "Allow",
      "Principal": { "AWS": "arn:aws:iam::{{111122223333}}:role/{{role-name}}" },
      "Action": "dynamodb:*",
      "Resource": [
        "arn:aws:dynamodb:{{us-east-1}}:{{123456789012}}:table/{{MusicCollection}}",
        "arn:aws:dynamodb:{{us-east-1}}:{{123456789012}}:table/{{MusicCollection}}/*"
      ]
    }
  ]
}
```

### Authorization with IAM identity-based policies and DynamoDB resource-based policies

**Identity-based policies** are attached to an identity, such as IAM users, groups of users, and roles. These are IAM policy documents that control what actions an identity can perform, on which resources, and under what conditions. Identity-based policies can be [managed](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-vs-inline.html) or [inline](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-vs-inline.html#inline-policies) policies.

**Resource-based policies** are IAM policy documents that you attach to a resource, such as a DynamoDB table. These policies grant the specified principal permission to perform specific actions on that resource and defines under what conditions this applies. For example, the resource-based policy for a DynamoDB table also includes the index associated with the table. Resource-based policies are inline policies. There are no managed resource-based policies.

For more information about these policies, see [Identity-based policies and resource-based policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_identity-vs-resource.html) in the *IAM User Guide*.

If the IAM principal is from the same account as the resource owner, a resource-based policy is sufficient to specify access permissions to the resource. You can still choose to have an IAM identity-based policy along with a resource-based policy. For cross-account access, you must explicitly allow access in both the identity and resource policies as specified in [Cross-account access with resource-based policies in DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/rbac-cross-account-access.html). When you use both types of policies, a policy is evaluated as described in [Determining whether a request is allowed or denied within an account](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html#policy-eval-denyallow).

> [!IMPORTANT]
> If an identity-based policy grants unconditional access to a DynamoDB table (for example, `dynamodb:GetItem` with no conditions), a resource-based policy that allows access with conditions on `dynamodb:Attributes` won't restrict that access. The identity-based policy's unconditional allow takes precedence, and the resource-based policy's conditions are not applied as restrictions. To restrict access to specific attributes, use an explicit `Deny` statement instead of relying solely on conditional `Allow` statements in the resource-based policy.

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/rbac-examples.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/rbac-examples.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Omitted: the source's "Resource-based policy for access to perform all actions on specified resources" section. Its text says the policy covers the table and all of its indexes, including future ones, but the policy names a single index (`/index/{{index-name}}`), and the source does not say which of the two is intended.
- Omitted: the source's "Resource-based policy for cross-account access" section (resource-based policy, identity-based policy and `get-item` command). The resource-based policy and the command use a `us-west-2` table ARN while the identity-based policy uses `us-east-1`, so the policies do not grant access to the same table as written, and the source does not say which Region is intended.
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/rbac-auth-iam-id-based-policies-DDB.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/rbac-auth-iam-id-based-policies-DDB.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Authorization with IAM identity-based policies and DynamoDB resource-based policies" (decision 2026-12-02).
- Caution: the policies in this page are examples of access control, not recommendations. Statements that use `"Principal": "*"`, `"Action": "dynamodb:*"` or `"Resource": "*"` are intentionally broad (or public) in the source; narrow the principals, actions and resources before you use them.
- The account IDs `111111111111` and `123456789012` are the source's own placeholders.

## Related

- [DynamoDB API operations supported by resource-based policies](./rbac-iam-actions.md)
- [DynamoDB resource-based policy considerations](./rbac-considerations.md)
- [security](./README.md)
