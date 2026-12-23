---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ec2-instance-connect.html
---

# Amazon EC2 Instance Connect IAM actions, resources and condition keys (`ec2-instance-connect`)

## Signature / Usage

Use `ec2-instance-connect:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `ec2-instance-connect` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-connect-tutorial.html (lines 42-55 of its Markdown twin https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-connect-tutorial.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [{
            "Effect": "Allow",
            "Action": "ec2-instance-connect:SendSSHPublicKey",
            "Resource": "*"
        },
        {
            "Effect": "Allow",
            "Action": "ec2:DescribeInstances",
            "Resource": "*"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `ec2-instance-connect:OpenTunnel` | Grants permission to establish SSH connection to an EC2 instance using EC2 Instance Connect Endpoint | Write | instance-connect-endpoint\* | `aws:ResourceTag/${TagKey}`, `ec2:ResourceTag/${TagKey}`, `ec2-instance-connect:privateIpAddress`, `ec2-instance-connect:remotePort` |
| `ec2-instance-connect:SendSSHPublicKey` | Grants permission to push an SSH public key to the specified EC2 instance to be used for standard SSH | Write | instance\* | `aws:ResourceTag/${TagKey}`, `ec2:osuser`, `ec2:ResourceTag/${TagKey}` |
| `ec2-instance-connect:SendSerialConsoleSSHPublicKey` | Grants permission to push an SSH public key to the specified EC2 instance to be used for serial console SSH | Write | instance\* | `aws:ResourceTag/${TagKey}`, `ec2:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `instance` | `arn:${Partition}:ec2:${Region}:${Account}:instance/${InstanceId}` | `aws:ResourceTag/${TagKey}`, `ec2:ResourceTag/${TagKey}` |
| `instance-connect-endpoint` | `arn:${Partition}:ec2:${Region}:${Account}:instance-connect-endpoint/${InstanceConnectEndpointId}` | `aws:ResourceTag/${TagKey}`, `ec2:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:ResourceTag/${TagKey}` | Filters access by tags associated with the resource | String |
| `ec2-instance-connect:maxTunnelDuration` | Filters access by maximum session duration associated with the instance | Numeric |
| `ec2-instance-connect:privateIpAddress` | Filters access by private IP Address associated with the instance | IPAddress |
| `ec2-instance-connect:remotePort` | Filters access by port number associated with the instance | Numeric |
| `ec2:ResourceTag/${TagKey}` | Filters access by tags associated with the resource | String |
| `ec2:osuser` | Filters access by specifying the default user name for the AMI that you used to launch your instance | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `SendSSHPublicKey` | not listed | `ec2-instance-connect:SendSSHPublicKey` |
| `SendSerialConsoleSSHPublicKey` | not listed | `ec2-instance-connect:SendSerialConsoleSSHPublicKey` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ec2-instance-connect.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-connect-tutorial.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-connect-tutorial.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
