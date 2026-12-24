---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_kafkaconnect.html
---

# Amazon Managed Streaming for Kafka Connect IAM actions, resources and condition keys (`kafkaconnect`)

## Signature / Usage

Use `kafkaconnect:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `kafkaconnect` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/msk/latest/developerguide/mkc-security-iam-awsmanpol.html (lines 26-66 of its Markdown twin https://docs.aws.amazon.com/msk/latest/developerguide/mkc-security-iam-awsmanpol.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "kafkaconnect:ListConnectors",
                "kafkaconnect:ListCustomPlugins",
                "kafkaconnect:ListWorkerConfigurations"
            ],
            "Resource": "*"
        },
        {
            "Effect": "Allow",
            "Action": [
                "kafkaconnect:DescribeConnector"
            ],
            "Resource": [
                "arn:aws:kafkaconnect:*:*:connector/*"
            ]
        },
        {
            "Effect": "Allow",
            "Action": [
                "kafkaconnect:DescribeCustomPlugin"
            ],
            "Resource": [
                "arn:aws:kafkaconnect:*:*:custom-plugin/*"
            ]
        },
        {
            "Effect": "Allow",
            "Action": [
                "kafkaconnect:DescribeWorkerConfiguration"
            ],
            "Resource": [
                "arn:aws:kafkaconnect:*:*:worker-configuration/*"
            ]
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `kafkaconnect:CreateConnector` | Grants permission to create an MSK Connect connector | Write | not listed | not listed |
| `kafkaconnect:CreateCustomPlugin` | Grants permission to create an MSK Connect custom plugin | Write | not listed | not listed |
| `kafkaconnect:CreateWorkerConfiguration` | Grants permission to create an MSK Connect worker configuration | Write | not listed | not listed |
| `kafkaconnect:DeleteConnector` | Grants permission to delete an MSK Connect connector | Write | connector\* | `aws:ResourceTag/${TagKey}` |
| `kafkaconnect:DeleteCustomPlugin` | Grants permission to delete an MSK Connect custom plugin | Write | custom plugin\* | `aws:ResourceTag/${TagKey}` |
| `kafkaconnect:DeleteWorkerConfiguration` | Grants permission to delete an MSK Connect worker configuration | Write | worker configuration\* | `aws:ResourceTag/${TagKey}` |
| `kafkaconnect:DescribeConnector` | Grants permission to describe an MSK Connect connector | Read | connector\* | `aws:ResourceTag/${TagKey}` |
| `kafkaconnect:DescribeConnectorOperation` | Grants permission to describe a MSK Connect connector operation | Read | connector operation\* | `aws:ResourceTag/${TagKey}` |
| `kafkaconnect:DescribeCustomPlugin` | Grants permission to describe an MSK Connect custom plugin | Read | custom plugin\* | `aws:ResourceTag/${TagKey}` |
| `kafkaconnect:DescribeWorkerConfiguration` | Grants permission to describe an MSK Connect worker configuration | Read | worker configuration\* | `aws:ResourceTag/${TagKey}` |
| `kafkaconnect:ListConnectorOperations` | Grants permission to list all operations of a given MSK Connect connector | Read | connector\* | `aws:ResourceTag/${TagKey}` |
| `kafkaconnect:ListConnectors` | Grants permission to list all MSK Connect connectors in this account | Read | not listed | not listed |
| `kafkaconnect:ListCustomPlugins` | Grants permission to list all MSK Connect custom plugins in this account | Read | not listed | not listed |
| `kafkaconnect:ListTagsForResource` | Grants permission to list tags of an MSK Connect resource | Read | connector, custom plugin, worker configuration | `aws:ResourceTag/${TagKey}` |
| `kafkaconnect:ListWorkerConfigurations` | Grants permission to list all MSK Connect worker configurations in this account | Read | not listed | not listed |
| `kafkaconnect:PauseConnector` | Grants permission to pause an MSK Connect connector | Write | connector\* | `aws:ResourceTag/${TagKey}` |
| `kafkaconnect:RestartConnector` | Grants permission to restart an MSK Connect connector | Write | connector\* | `aws:ResourceTag/${TagKey}` |
| `kafkaconnect:ResumeConnector` | Grants permission to resume an MSK Connect connector | Write | connector\* | `aws:ResourceTag/${TagKey}` |
| `kafkaconnect:TagResource` | Grants permission to tag an MSK Connect resource | Tagging, Write | connector, custom plugin, worker configuration | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `kafkaconnect:UntagResource` | Grants permission to remove tags from an MSK Connect resource | Tagging, Write | connector, custom plugin, worker configuration | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `kafkaconnect:UpdateConnector` | Grants permission to update an MSK Connect connector | Write | connector\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `connector` | `arn:${Partition}:kafkaconnect:${Region}:${Account}:connector/${ConnectorName}/${UUID}` | `aws:ResourceTag/${TagKey}` |
| `connector operation` | `arn:${Partition}:kafkaconnect:${Region}:${Account}:connector-operation/${ConnectorName}/${ConnectorUUID}/${UUID}` | `aws:ResourceTag/${TagKey}` |
| `custom plugin` | `arn:${Partition}:kafkaconnect:${Region}:${Account}:custom-plugin/${CustomPluginName}/${UUID}` | `aws:ResourceTag/${TagKey}` |
| `worker configuration` | `arn:${Partition}:kafkaconnect:${Region}:${Account}:worker-configuration/${WorkerConfigurationName}/${UUID}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the presence of tag keys in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateConnector` | not listed | `kafkaconnect:CreateConnector`, `kafkaconnect:TagResource`, `iam:PassRole` |
| `CreateCustomPlugin` | not listed | `kafkaconnect:CreateCustomPlugin`, `kafkaconnect:TagResource` |
| `CreateWorkerConfiguration` | not listed | `kafkaconnect:CreateWorkerConfiguration`, `kafkaconnect:TagResource` |
| `DeleteConnector` | not listed | `kafkaconnect:DeleteConnector` |
| `DeleteCustomPlugin` | not listed | `kafkaconnect:DeleteCustomPlugin` |
| `DeleteWorkerConfiguration` | not listed | `kafkaconnect:DeleteWorkerConfiguration` |
| `DescribeConnector` | not listed | `kafkaconnect:DescribeConnector` |
| `DescribeConnectorOperation` | not listed | `kafkaconnect:DescribeConnector`, `kafkaconnect:DescribeConnectorOperation` |
| `DescribeCustomPlugin` | not listed | `kafkaconnect:DescribeCustomPlugin` |
| `DescribeWorkerConfiguration` | not listed | `kafkaconnect:DescribeWorkerConfiguration` |
| `ListConnectorOperations` | not listed | `kafkaconnect:ListConnectorOperations` |
| `ListConnectors` | not listed | `kafkaconnect:ListConnectors` |
| `ListCustomPlugins` | not listed | `kafkaconnect:ListCustomPlugins` |
| `ListTagsForResource` | not listed | `kafkaconnect:ListTagsForResource` |
| `ListWorkerConfigurations` | not listed | `kafkaconnect:ListWorkerConfigurations` |
| `PauseConnector` | not listed | `kafkaconnect:PauseConnector` |
| `RestartConnector` | not listed | `kafkaconnect:RestartConnector` |
| `ResumeConnector` | not listed | `kafkaconnect:ResumeConnector` |
| `TagResource` | not listed | `kafkaconnect:TagResource` |
| `UntagResource` | not listed | `kafkaconnect:UntagResource` |
| `UpdateConnector` | not listed | `kafkaconnect:UpdateConnector` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_kafkaconnect.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/msk/latest/developerguide/mkc-security-iam-awsmanpol.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/msk/latest/developerguide/mkc-security-iam-awsmanpol.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
