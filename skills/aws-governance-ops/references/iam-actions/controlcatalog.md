---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_controlcatalog.html
---

# AWS Control Catalog IAM actions, resources and condition keys (`controlcatalog`)

## Signature / Usage

Use `controlcatalog:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `controlcatalog` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/controlcatalog/latest/userguide/security_iam_id-based-policy-examples.html (lines 79-93 of its Markdown twin https://docs.aws.amazon.com/controlcatalog/latest/userguide/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
"Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "ManageControlCatalogAccess",
            "Effect": "Allow",
            "Action": [
                "controlcatalog:ListDomains",
                "controlcatalog:ListObjectives",
                "controlcatalog:ListCommonControls"
            ],
            "Resource": "*"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `controlcatalog:GetControl` | Grants permission to return details about a specific control | Read | control\* | not listed |
| `controlcatalog:ListCommonControls` | Grants permission to return a paginated list of common controls from the AWS Control Catalog | List | not listed | not listed |
| `controlcatalog:ListControlMappings` | Grants permission to return a paginated list of control mappings from the AWS Control Catalog | List | not listed | not listed |
| `controlcatalog:ListControls` | Grants permission to return a paginated list of all available controls in the AWS Control Catalog library | List | control\* | not listed |
| `controlcatalog:ListDomains` | Grants permission to return a paginated list of domains from the AWS Control Catalog | List | not listed | not listed |
| `controlcatalog:ListObjectives` | Grants permission to return a paginated list of objectives from the AWS Control Catalog | List | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `common-control` | `arn:${Partition}:controlcatalog:::common-control/${CommonControlId}` | not listed |
| `control` | `arn:${Partition}:controlcatalog:::control/${ControlId}` | not listed |
| `domain` | `arn:${Partition}:controlcatalog:::domain/${DomainId}` | not listed |
| `objective` | `arn:${Partition}:controlcatalog:::objective/${ObjectiveId}` | not listed |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `GetControl` | not listed | `controlcatalog:GetControl`, `controltower:DescribeGuardrail` |
| `ListCommonControls` | not listed | `controlcatalog:ListCommonControls` |
| `ListControlMappings` | not listed | `controlcatalog:ListControlMappings` |
| `ListControls` | not listed | `controlcatalog:ListControls`, `controltower:ListGuardrails` |
| `ListDomains` | not listed | `controlcatalog:ListDomains` |
| `ListObjectives` | not listed | `controlcatalog:ListObjectives` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_controlcatalog.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/controlcatalog/latest/userguide/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/controlcatalog/latest/userguide/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
