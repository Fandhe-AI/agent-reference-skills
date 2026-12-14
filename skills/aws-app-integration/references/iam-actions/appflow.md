---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_appflow.html
---

# Amazon AppFlow IAM actions, resources and condition keys (`appflow`)

## Signature / Usage

Use `appflow:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `appflow` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/appflow/latest/userguide/security_iam_id-based-policy-examples.html (lines 200-210 of its Markdown twin https://docs.aws.amazon.com/appflow/latest/userguide/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "AllowConnectionProfile",
            "Effect": "Allow",
            "Action": "appflow:UseConnectorProfile",
            "Resource": "arn:aws:appflow:us-east-1:123456789012:connectorprofile/test-profile"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `appflow:CancelFlowExecutions` | Grants permission to cancel in-progress executions of an Amazon AppFlow flow | Write | flow\* | `aws:ResourceTag/${TagKey}` |
| `appflow:CreateConnectorProfile` | Grants permission to create a login profile to be used with Amazon AppFlow flows | Write | not listed | not listed |
| `appflow:CreateFlow` | Grants permission to create an Amazon AppFlow flow | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `appflow:DeleteConnectorProfile` | Grants permission to delete a login profile configured in Amazon AppFlow | Write | connectorprofile\* | not listed |
| `appflow:DeleteFlow` | Grants permission to delete an Amazon AppFlow flow | Write | flow\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `appflow:DescribeConnector` | Grants permission to describe a connector registered in Amazon AppFlow | Read | connector\* | `aws:ResourceTag/${TagKey}` |
| `appflow:DescribeConnectorEntity` | Grants permission to describe all fields for an object in a login profile configured in Amazon AppFlow | Read | connectorprofile\* | not listed |
| `appflow:DescribeConnectorProfiles` | Grants permission to describe all login profiles configured in Amazon AppFlow | Read | not listed | not listed |
| `appflow:DescribeConnectors` | Grants permission to describe all connectors supported by Amazon AppFlow | Read | not listed | not listed |
| `appflow:DescribeFlow` | Grants permission to describe a specific flow configured in Amazon AppFlow | Read | flow\* | `aws:ResourceTag/${TagKey}` |
| `appflow:DescribeFlowExecutionRecords` | Grants permission to describe all flow executions for a flow configured in Amazon AppFlow | Read | flow\* | `aws:ResourceTag/${TagKey}` |
| `appflow:ListConnectorEntities` | Grants permission to list all objects for a login profile configured in Amazon AppFlow | List | connectorprofile\* | not listed |
| `appflow:ListConnectors` | Grants permission to list all connectors supported in Amazon AppFlow | List | connector\* | `aws:ResourceTag/${TagKey}` |
| `appflow:ListFlows` | Grants permission to list all flows configured in Amazon AppFlow | List | flow\* | `aws:ResourceTag/${TagKey}` |
| `appflow:ListTagsForResource` | Grants permission to list tags for a flow | Read | flow\* | `aws:ResourceTag/${TagKey}` |
| `appflow:RegisterConnector` | Grants permission to register an Amazon AppFlow connector | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `appflow:ResetConnectorMetadataCache` | Grants permission to resets metadata of connector entities that Amazon AppFlow stored in its cache | Write | connectorprofile\* | not listed |
| `appflow:StartFlow` | Grants permission to activate (for scheduled and event-triggered flows) or run (for on-demand flows) a flow configured in Amazon AppFlow | Write | flow\* | `aws:ResourceTag/${TagKey}` |
| `appflow:StopFlow` | Grants permission to deactivate a scheduled or event-triggered flow configured in Amazon AppFlow | Write | flow\* | `aws:ResourceTag/${TagKey}` |
| `appflow:TagResource` | Grants permission to tag a flow or a connector | Tagging, Write | connector, flow | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `appflow:UnRegisterConnector` | Grants permission to un-register a connector in Amazon AppFlow | Write | connector\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `appflow:UntagResource` | Grants permission to untag a flow or a connector | Tagging, Write | connector, flow | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `appflow:UpdateConnectorProfile` | Grants permission to update a login profile configured in Amazon AppFlow | Write | connectorprofile\* | not listed |
| `appflow:UpdateConnectorRegistration` | Grants permission to update a registered connector configured in Amazon AppFlow | Write | connector\* | `aws:ResourceTag/${TagKey}` |
| `appflow:UpdateFlow` | Grants permission to update a flow configured in Amazon AppFlow | Write | flow\* | `aws:ResourceTag/${TagKey}` |
| `appflow:DescribeConnectorFields` | Grants permission to describe all fields for an object in a login profile configured in Amazon AppFlow (Console Only) | Read | connectorprofile\* | not listed |
| `appflow:DescribeFlowExecution` | Grants permission to describe all flow executions for a flow configured in Amazon AppFlow (Console Only) | Read | flow\* | `aws:ResourceTag/${TagKey}` |
| `appflow:DescribeFlows` | Grants permission to describe all flows configured in Amazon AppFlow (Console Only) | Read | not listed | not listed |
| `appflow:ListConnectorFields` | Grants permission to list all objects for a login profile configured in Amazon AppFlow (Console Only) | Read | connectorprofile\* | not listed |
| `appflow:RunFlow` | Grants permission to run a flow configured in Amazon AppFlow (Console Only) | Write | flow\* | `aws:ResourceTag/${TagKey}` |
| `appflow:UseConnectorProfile` | Grants permission to use a connector profile while creating a flow in Amazon AppFlow | Write | connectorprofile\* | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `connector` | `arn:${Partition}:appflow:${Region}:${Account}:connector/${ConnectorLabel}` | `aws:ResourceTag/${TagKey}` |
| `connectorprofile` | `arn:${Partition}:appflow:${Region}:${Account}:connectorprofile/${ProfileName}` | not listed |
| `flow` | `arn:${Partition}:appflow:${Region}:${Account}:flow/${FlowName}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by allowed set of values for each of the tags | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag-value associated with the resource | String |
| `aws:TagKeys` | Filters access by presence of mandatory tags in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CancelFlowExecutions` | not listed | `appflow:CancelFlowExecutions` |
| `CreateConnectorProfile` | not listed | `appflow:CreateConnectorProfile`, `appflow:DescribeConnector`, `iam:PassRole` |
| `CreateFlow` | not listed | `appflow:CreateFlow`, `appflow:TagResource`, `appflow:UseConnectorProfile`, `iam:PassRole` |
| `DeleteConnectorProfile` | not listed | `appflow:DeleteConnectorProfile` |
| `DeleteFlow` | not listed | `appflow:DeleteFlow` |
| `DescribeConnector` | not listed | `appflow:DescribeConnector` |
| `DescribeConnectorEntity` | not listed | `appflow:DescribeConnectorEntity` |
| `DescribeConnectorProfiles` | not listed | `appflow:DescribeConnectorProfiles` |
| `DescribeConnectors` | not listed | `appflow:DescribeConnectors` |
| `DescribeFlow` | not listed | `appflow:DescribeFlow` |
| `DescribeFlowExecutionRecords` | not listed | `appflow:DescribeFlowExecutionRecords` |
| `ListConnectorEntities` | not listed | `appflow:ListConnectorEntities` |
| `ListConnectors` | not listed | `appflow:ListConnectors` |
| `ListFlows` | not listed | `appflow:ListFlows` |
| `ListTagsForResource` | not listed | `appflow:ListTagsForResource` |
| `RegisterConnector` | not listed | `appflow:RegisterConnector` |
| `ResetConnectorMetadataCache` | not listed | `appflow:ResetConnectorMetadataCache` |
| `StartFlow` | not listed | `appflow:StartFlow` |
| `StopFlow` | not listed | `appflow:StopFlow` |
| `TagResource` | not listed | `appflow:TagResource` |
| `UnregisterConnector` | not listed | `appflow:UnRegisterConnector` |
| `UntagResource` | not listed | `appflow:UntagResource` |
| `UpdateConnectorProfile` | not listed | `appflow:UpdateConnectorProfile`, `iam:PassRole` |
| `UpdateConnectorRegistration` | not listed | `appflow:UpdateConnectorRegistration` |
| `UpdateFlow` | not listed | `appflow:UpdateFlow`, `appflow:UseConnectorProfile`, `iam:PassRole` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_appflow.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/appflow/latest/userguide/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/appflow/latest/userguide/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
