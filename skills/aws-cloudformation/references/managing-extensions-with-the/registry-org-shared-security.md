---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-org-shared-security.html
---

# Security considerations for resource types shared with your organization

## Signature / Usage

Security is a shared responsibility between AWS and you. When you share a private type, you're responsible for the following:
- The code in the type's handlers.
- The type policy that controls who can use the type.
- How member accounts use the type.

The following topics describe security for shared types.

### Credentials for shared resource type handlers

Shared type handlers don't run with the owner's credentials. CloudFormation doesn't use the execution role that the owner set for the type. A handler's credentials depend on the stack operation.
- The stack operation has a service role (`RoleARN`). In this case, CloudFormation gives the handler temporary credentials for that role. A session policy limits these credentials. CloudFormation builds that policy from the type's schema.
- The stack operation has no service role. In this case, CloudFormation gives the handler no AWS credentials. This includes the caller's own credentials.

If the type calls AWS APIs, use a service role. Grant the role only the permissions that the type needs. For more information, see [CloudFormation service role](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-iam-servicerole.html).

### Logging for shared resource types
- **Handler logs** – The owner can set a `LoggingConfig` for the type. If the owner has set one, handler logs from member accounts go to that log group in the owner account. If not, CloudFormation doesn't deliver them. Member accounts never receive handler logs for shared types. Don't write sensitive data to these logs from member accounts.
- **Type policy changes** – AWS CloudTrail records a log event when you create, retrieve, or delete a type policy. It records the event in the account that makes the call. The event names are `PutTypePolicy`, `GetTypePolicy`, and `DeleteTypePolicy`. Monitor these events to track changes to who can use your shared type.
- **`DescribeType` calls** – CloudTrail records each call in the member account that makes it. For a shared type, CloudTrail also delivers the event for a successful call to the owner account.

### Prevent member accounts from replacing a shared resource type

CloudFormation resolves a type name in the following order:

1. Private types registered in the member account.

1. Public types.

1. Types shared with the organization.

A member account can register a private type with the same name as a shared type. If it does, CloudFormation uses the member account's type. Stacks in that account stop using the shared type.

You can require member accounts to use the shared type. To do this, use a service control policy (SCP). The SCP denies `cloudformation:RegisterType` in all member accounts except those that need it. Also review the private types in member accounts. Look for names that match your shared types.

### Specify the resource in a type policy

A type policy grants access to exactly one type. The `Resource` element must be the type's unversioned ARN. CloudFormation builds this ARN from your account, the current AWS Region, and the type name. In the type name, CloudFormation replaces each `::` with `-`. In the following example, replace these values:
- Replace {{us-west-2}} with your Region.
- Replace {{111122223333}} with your account ID.
- Replace {{MyOrg-Storage-Bucket}} with your type name.

```text
arn:aws:cloudformation:{{us-west-2}}:{{111122223333}}:type/resource/{{MyOrg-Storage-Bucket}}
```

`PutTypePolicy` rejects any other value with a `ValidationException`. Rejected values include the following:
- An ARN with a version suffix.
- An ARN that ends in `/*`.
- An ARN for another account, Region, or type.

These restrictions apply to the `Resource` value inside the stored type policy, which `PutTypePolicy` validates when you call it. A type policy grants access to the whole type, not to single versions.

A separate case affects the caller's IAM identity policy. CloudFormation authorizes the `PutTypePolicy`, `GetTypePolicy`, and `DeleteTypePolicy` actions against the type's unversioned ARN. The caller is your organization's management account. In an identity policy, service control policy (SCP), or virtual private cloud (VPC) endpoint policy, a `Resource` value that ends in `/*`, such as `.../type/resource/MyOrg-Storage-Bucket/*`, doesn't match the unversioned ARN. CloudFormation denies the call. You might not expect this denial. To grant access, specify the exact unversioned ARN or a name-prefix wildcard, such as `.../type/resource/MyOrg-*`.

The following least-privilege identity policy allows the three type policy actions on one type. In the example, replace these values:
- Replace {{us-west-2}} with your Region.
- Replace {{111122223333}} with your account ID.
- Replace {{MyOrg-Storage-Bucket}} with your type name.

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "cloudformation:PutTypePolicy",
                "cloudformation:GetTypePolicy",
                "cloudformation:DeleteTypePolicy"
            ],
            "Resource": "arn:aws:cloudformation:{{us-west-2}}:{{111122223333}}:type/resource/{{MyOrg-Storage-Bucket}}"
        }
    ]
}
```

### Information that members can see

Members can look up a shared type with `DescribeType`. They pass the type category and name as the `Type` and `TypeName` values. To look up one version, they also pass a `VersionId` value.

For a shared type, the response differs from what the owner can see:
- The `Visibility` value is `ORG`.
- The response omits the owner's `ExecutionRoleArn` value.
- The response omits the owner's `LoggingConfig` value.

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-org-shared-security.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-org-shared-security.md; retrieved 2026-12-23; guide Document history latest entry 2026-11-29)
- Omitted: the Topics link list (page navigation).

## Related

- [managing-extensions-with-the](./README.md)
- [Share a private resource type with your organization](./registry-org-shared.md)
- [Use third-party private extensions that have been shared with you](./registry-private.md)
- [Logging CloudFormation API calls with AWS CloudTrail](../security/cfn-api-logging-cloudtrail.md)
- [Control CloudFormation access with AWS Identity and Access Management](../security/control-access-with-iam.md)
