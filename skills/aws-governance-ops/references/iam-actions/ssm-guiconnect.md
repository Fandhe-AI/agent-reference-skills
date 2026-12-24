---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ssm-guiconnect.html
---

# AWS Systems Manager GUI Connect IAM actions, resources and condition keys (`ssm-guiconnect`)

## Signature / Usage

Use `ssm-guiconnect:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `ssm-guiconnect` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/systems-manager/latest/userguide/fleet-manager-remote-desktop-connections.html (lines 281-383 of its Markdown twin https://docs.aws.amazon.com/systems-manager/latest/userguide/fleet-manager-remote-desktop-connections.md, retrieved 2026-12-24, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 1 placeholder value in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "SSO",
            "Effect": "Allow",
            "Action": [
                "sso:ListDirectoryAssociations*",
                "identitystore:DescribeUser"
            ],
            "Resource": "*"
        },
        {
            "Sid": "EC2",
            "Effect": "Allow",
            "Action": [
                "ec2:DescribeInstances",
                "ec2:GetPasswordData"
            ],
            "Resource": "*"
        },
        {
            "Sid": "SSM",
            "Effect": "Allow",
            "Action": [
                "ssm:DescribeInstanceProperties",
                "ssm:GetCommandInvocation",
                "ssm:GetInventorySchema"
            ],
            "Resource": "*"
        },
        {
            "Sid": "TerminateSession",
            "Effect": "Allow",
            "Action": [
                "ssm:TerminateSession"
            ],
            "Resource": "*",
            "Condition": {
                "StringLike": {
                    "ssm:resourceTag/aws:ssmmessages:session-id": [
                        "${aws:userid}"
                    ]
                }
            }
        },
        {
            "Sid": "SSMStartSession",
            "Effect": "Allow",
            "Action": [
                "ssm:StartSession"
            ],
            "Resource": [
                "arn:aws:ec2:*:*:instance/*",
                "arn:aws:ssm:*:*:managed-instance/*",
                "arn:aws:ssm:*:*:document/AWS-StartPortForwardingSession"
            ],
            "Condition": {
                "ForAnyValue:StringEquals": {
                    "aws:CalledVia": "ssm-guiconnect.amazonaws.com"
                }
            }
        },
        {
            "Sid": "SSMSendCommand",
            "Effect": "Allow",
            "Action": [
                "ssm:SendCommand"
            ],
            "Resource": [
                "arn:aws:ec2:*:*:instance/*",
                "arn:aws:ssm:*:*:managed-instance/*",
                "arn:aws:ssm:*:*:document/AWSSSO-CreateSSOUser"
            ]
        },
        {
            "Sid": "SSMMessages",
            "Effect": "Allow",
            "Action": [
                "ssmmessages:OpenDataChannel"
            ],
            "Resource": [
                "arn:aws:ssm:*:111122223333:session/*"
            ],
            "Condition": {
                "ForAnyValue:StringEquals": {
                    "aws:CalledVia": "ssm-guiconnect.amazonaws.com"
                }
            }
        },
        {
            "Sid": "GuiConnect",
            "Effect": "Allow",
            "Action": [
                "ssm-guiconnect:CancelConnection",
                "ssm-guiconnect:GetConnection",
                "ssm-guiconnect:StartConnection",
                "ssm-guiconnect:ListConnections"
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
| `ssm-guiconnect:DeleteConnectionRecordingPreferences` | Grants permission to remove GUI Connect connection recording preferences | Write | not listed | not listed |
| `ssm-guiconnect:GetConnectionRecordingPreferences` | Grants permission to get GUI Connect connection recording preferences | Read | not listed | not listed |
| `ssm-guiconnect:UpdateConnectionRecordingPreferences` | Grants permission to update GUI Connect connection recording preferences | Write | not listed | not listed |
| `ssm-guiconnect:CancelConnection` | Grants permission to terminate a GUI Connect connection | Write | not listed | not listed |
| `ssm-guiconnect:GetConnection` | Grants permission to get the metadata for a GUI Connect connection | Read | not listed | not listed |
| `ssm-guiconnect:ListConnections` | Grants permission to list the metadata for GUI Connect connections | List | not listed | not listed |
| `ssm-guiconnect:StartConnection` | Grants permission to start a GUI Connect connection | Write | not listed | not listed |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `DeleteConnectionRecordingPreferences` | not listed | `ssm-guiconnect:DeleteConnectionRecordingPreferences` |
| `GetConnectionRecordingPreferences` | not listed | `ssm-guiconnect:GetConnectionRecordingPreferences` |
| `UpdateConnectionRecordingPreferences` | not listed | `ssm-guiconnect:UpdateConnectionRecordingPreferences` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ssm-guiconnect.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/systems-manager/latest/userguide/fleet-manager-remote-desktop-connections.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/systems-manager/latest/userguide/fleet-manager-remote-desktop-connections.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 281-383 the Markdown twin wraps 1 placeholder value of the policy example in double curly braces (for example `{{111122223333}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
