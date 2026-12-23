---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_coda-access.html
---

# AWS IAM CODA Access IAM actions, resources and condition keys (`coda-access`)

## Signature / Usage

Use `coda-access:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `coda-access` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/coda/latest/userguide/security_iam_resource-based-policy-examples.html (lines 10-28 of its Markdown twin https://docs.aws.amazon.com/coda/latest/userguide/security_iam_resource-based-policy-examples.md, retrieved 2026-12-23, verbatim: a policy example from the service's own documentation):

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "AllowBillingTeamToGetGrantContext",
            "Effect": "Allow",
            "Principal": {
                "AWS": "111122223333"
            },
            "Action": "coda-access:IssueGrantContext",
            "Resource": "*",
            "Condition": {
                "StringEquals": {
                    "aws:PrincipalTag/team": "billing"
                }
            }
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `coda-access:IssueGrantContext` | Grants permission to issue a grant context for the role of a capability grant through an access group | Write | capability-grant\* | `aws:ResourceTag/${TagKey}`, `coda:CapabilityArn`, `coda:DelegationArn`, `coda:GrantType`, `coda:LinkedAccountId` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `capability-grant` | `arn:${Partition}:coda::${Account}:capability-grant/${CapabilityGrantId}` | `aws:ResourceTag/${TagKey}`, `coda:CapabilityArn`, `coda:DelegationArn`, `coda:GrantType`, `coda:LinkedAccountId` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `coda:CapabilityArn` | Filters access by the ARN of the capability that the capability grant names | ARN |
| `coda:DelegationArn` | Filters access by the ARN of the delegation that the capability grant belongs to | ARN |
| `coda:GrantType` | Filters access by the type of the capability grant | String |
| `coda:LinkedAccountId` | Filters access by the ID of the customer account that the capability grant is deployed into | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `IssueGrantContext` | not listed | `coda-access:IssueGrantContext` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_coda-access.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/coda/latest/userguide/security_iam_resource-based-policy-examples.html (retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/coda/latest/userguide/security_iam_resource-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
