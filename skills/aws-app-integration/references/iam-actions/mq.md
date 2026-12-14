---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_mq.html
---

# Amazon MQ IAM actions, resources and condition keys (`mq`)

## Signature / Usage

Use `mq:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `mq` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/amazon-mq/latest/developer-guide/security-api-authentication-authorization.html (lines 36-67 of its Markdown twin https://docs.aws.amazon.com/amazon-mq/latest/developer-guide/security-api-authentication-authorization.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [{
        "Action": [
            "mq:*",
            "[ec2:CreateNetworkInterface](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateNetworkInterface.html)",
            "[ec2:DeleteNetworkInterface](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DeleteNetworkInterface.html)",
            "[ec2:DetachNetworkInterface](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DetachNetworkInterface.html)",
            "[ec2:DescribeInternetGateways](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeInternetGateways.html)",
            "[ec2:DescribeNetworkInterfaces](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeNetworkInterfaces.html)",
            "[ec2:DescribeRouteTables](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeRouteTables.html)",
            "[ec2:DescribeSecurityGroups](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeSecurityGroups.html)",
            "[ec2:DescribeSubnets](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeSubnets.html)",
            "[ec2:DescribeVpcs](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeVpcs.html)"
        ],
        "Effect": "Allow",
        "Resource": "*"
    },{
        "Action": [
            "[ec2:CreateNetworkInterfacePermission](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateNetworkInterfacePermission.html)",
            "[ec2:DeleteNetworkInterfacePermission](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DeleteNetworkInterfacePermission.html)",
            "[ec2:DescribeNetworkInterfacePermissions](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeNetworkInterfacePermissions.html)"
        ],
        "Effect": "Allow",
        "Resource": "*",
        "Condition": {
            "StringEquals": {
                "[ec2:AuthorizedService](https://docs.aws.amazon.com/IAM/latest/UserGuide/list_amazonec2.html#amazonec2-ec2_AuthorizedService)": "mq.amazonaws.com"
            }
        }
    }]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `mq:CreateBroker` | Grants permission to create a broker | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `mq:CreateConfiguration` | Grants permission to create a new configuration for the specified configuration name. Amazon MQ uses the default configuration (the engine type and engine version) | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `mq:CreateTags` | Grants permission to create tags | Tagging, Write | brokers, configurations | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `mq:CreateUser` | Grants permission to create an ActiveMQ user | Write | brokers\* | `aws:ResourceTag/${TagKey}` |
| `mq:DeleteBroker` | Grants permission to delete a broker | Write | brokers\* | `aws:ResourceTag/${TagKey}` |
| `mq:DeleteConfiguration` | Grants permission to delete a configuration | Write | configurations\* | `aws:ResourceTag/${TagKey}` |
| `mq:DeleteTags` | Grants permission to delete tags | Tagging, Write | brokers, configurations | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `mq:DeleteUser` | Grants permission to delete an ActiveMQ user | Write | brokers\* | `aws:ResourceTag/${TagKey}` |
| `mq:DescribeBroker` | Grants permission to return information about the specified broker | Read | brokers\* | `aws:ResourceTag/${TagKey}` |
| `mq:DescribeBrokerEngineTypes` | Grants permission to return information about broker engines | Read | not listed | not listed |
| `mq:DescribeBrokerInstanceOptions` | Grants permission to return information about the broker instance options | Read | not listed | not listed |
| `mq:DescribeConfiguration` | Grants permission to return information about the specified configuration | Read | configurations\* | `aws:ResourceTag/${TagKey}` |
| `mq:DescribeConfigurationRevision` | Grants permission to return the specified configuration revision for the specified configuration | Read | configurations\* | `aws:ResourceTag/${TagKey}` |
| `mq:DescribeSharedResources` | Grants permission to return the resources shared to a broker | Read | brokers\* | `aws:ResourceTag/${TagKey}` |
| `mq:DescribeUser` | Grants permission to return information about an ActiveMQ user | Read | brokers\* | `aws:ResourceTag/${TagKey}` |
| `mq:ListBrokers` | Grants permission to return a list of all brokers | List | not listed | not listed |
| `mq:ListConfigurationRevisions` | Grants permission to return a list of all existing revisions for the specified configuration | List | configurations\* | `aws:ResourceTag/${TagKey}` |
| `mq:ListConfigurations` | Grants permission to return a list of all configurations | List | not listed | not listed |
| `mq:ListTags` | Grants permission to return a list of tags | List | brokers, configurations | `aws:ResourceTag/${TagKey}` |
| `mq:ListUsers` | Grants permission to return a list of all ActiveMQ users | List | brokers\* | `aws:ResourceTag/${TagKey}` |
| `mq:Promote` | Grants permission to promote a broker | Write | brokers\* | `aws:ResourceTag/${TagKey}` |
| `mq:RebootBroker` | Grants permission to reboot a broker | Write | brokers\* | `aws:ResourceTag/${TagKey}` |
| `mq:UpdateBroker` | Grants permission to add a pending configuration change to a broker | Write | brokers\* | `aws:ResourceTag/${TagKey}` |
| `mq:UpdateConfiguration` | Grants permission to update the specified configuration | Write | configurations\* | `aws:ResourceTag/${TagKey}` |
| `mq:UpdateUser` | Grants permission to update the information for an ActiveMQ user | Write | brokers\* | `aws:ResourceTag/${TagKey}` |
| `mq:CreateReplicaBroker` | Grants permission to create a replica broker | Write | brokers\* | `aws:ResourceTag/${TagKey}` |
| `mq:UpdateBrokerAccessConfiguration` | Grants permission to update RabbitMQ broker authentication and authorization configuration | Write | brokers\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `brokers` | `arn:${Partition}:mq:${Region}:${Account}:broker:${BrokerName}:${BrokerId}` | `aws:ResourceTag/${TagKey}` |
| `configurations` | `arn:${Partition}:mq:${Region}:${Account}:configuration:${ConfigurationId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateBroker` | not listed | `mq:CreateBroker`, `mq:CreateTags`, `iam:PassRole` |
| `CreateConfiguration` | not listed | `mq:CreateConfiguration`, `mq:CreateTags` |
| `CreateTags` | not listed | `mq:CreateTags` |
| `CreateUser` | not listed | `mq:CreateUser` |
| `DeleteBroker` | not listed | `mq:DeleteBroker` |
| `DeleteConfiguration` | not listed | `mq:DeleteConfiguration` |
| `DeleteTags` | not listed | `mq:DeleteTags` |
| `DeleteUser` | not listed | `mq:DeleteUser` |
| `DescribeBroker` | not listed | `mq:DescribeBroker` |
| `DescribeBrokerEngineTypes` | not listed | `mq:DescribeBrokerEngineTypes` |
| `DescribeBrokerInstanceOptions` | not listed | `mq:DescribeBrokerInstanceOptions` |
| `DescribeConfiguration` | not listed | `mq:DescribeConfiguration` |
| `DescribeConfigurationRevision` | not listed | `mq:DescribeConfigurationRevision` |
| `DescribeSharedResources` | not listed | `mq:DescribeSharedResources` |
| `DescribeUser` | not listed | `mq:DescribeUser` |
| `ListBrokers` | not listed | `mq:ListBrokers` |
| `ListConfigurationRevisions` | not listed | `mq:ListConfigurationRevisions` |
| `ListConfigurations` | not listed | `mq:ListConfigurations` |
| `ListTags` | not listed | `mq:ListTags` |
| `ListUsers` | not listed | `mq:ListUsers` |
| `Promote` | not listed | `mq:Promote` |
| `RebootBroker` | not listed | `mq:RebootBroker` |
| `UpdateBroker` | not listed | `mq:UpdateBroker`, `mq:UpdateBrokerAccessConfiguration`, `iam:PassRole` |
| `UpdateConfiguration` | not listed | `mq:UpdateConfiguration` |
| `UpdateUser` | not listed | `mq:UpdateUser` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_mq.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/amazon-mq/latest/developer-guide/security-api-authentication-authorization.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/amazon-mq/latest/developer-guide/security-api-authentication-authorization.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
