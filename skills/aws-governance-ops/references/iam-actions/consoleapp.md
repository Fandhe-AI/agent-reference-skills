---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_consoleapp.html
---

# AWS Management Console Mobile App IAM actions, resources and condition keys (`consoleapp`)

## Signature / Usage

Use `consoleapp:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `consoleapp` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/consolemobileapp/latest/userguide/permissions-policies.html (lines 20-33 of its Markdown twin https://docs.aws.amazon.com/consolemobileapp/latest/userguide/permissions-policies.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "consoleapp:ListDeviceIdentities"
            ],
            "Resource": [
                "*"
            ]
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `consoleapp:GetDeviceIdentity` | Grants permission to retrieve the device identity for a Console Mobile App device | Read | DeviceIdentity\* | not listed |
| `consoleapp:ListDeviceIdentities` | Grants permission to retrieve a list of device identities | List | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `DeviceIdentity` | `arn:${Partition}:consoleapp::${Account}:device/${DeviceId}/identity/${IdentityId}` | not listed |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_consoleapp.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/consolemobileapp/latest/userguide/permissions-policies.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/consolemobileapp/latest/userguide/permissions-policies.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
