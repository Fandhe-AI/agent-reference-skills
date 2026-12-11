---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cognito-sync.html
---

# Amazon Cognito Sync IAM actions, resources and condition keys (`cognito-sync`)

## Signature / Usage

Use `cognito-sync:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `cognito-sync` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `cognito-sync:BulkPublish` | Grants permission to initiate a bulk publish of all existing datasets for an Identity Pool to the configured stream | Write | identitypool\* | not listed |
| `cognito-sync:DeleteDataset` | Grants permission to delete a specific dataset | Write | dataset\* | not listed |
| `cognito-sync:DescribeDataset` | Grants permission to get metadata about a dataset by identity and dataset name | Read | dataset\* | not listed |
| `cognito-sync:DescribeIdentityPoolUsage` | Grants permission to get usage details (for example, data storage) about a particular identity pool | Read | identitypool\* | not listed |
| `cognito-sync:DescribeIdentityUsage` | Grants permission to get usage information for an identity, including number of datasets and data usage | Read | identity\* | not listed |
| `cognito-sync:GetBulkPublishDetails` | Grants permission to get the status of the last BulkPublish operation for an identity pool | Read | identitypool\* | not listed |
| `cognito-sync:GetCognitoEvents` | Grants permission to get the events and the corresponding Lambda functions associated with an identity pool | Read | identitypool\* | not listed |
| `cognito-sync:GetIdentityPoolConfiguration` | Grants permission to get the configuration settings of an identity pool | Read | identitypool\* | not listed |
| `cognito-sync:ListDatasets` | Grants permission to list datasets for an identity | List | dataset\* | not listed |
| `cognito-sync:ListIdentityPoolUsage` | Grants permission to get a list of identity pools registered with Cognito | Read | identitypool\* | not listed |
| `cognito-sync:ListRecords` | Grants permission to get paginated records, optionally changed after a particular sync count for a dataset and identity | Read | dataset\* | not listed |
| `cognito-sync:RegisterDevice` | Grants permission to register a device to receive push sync notifications | Write | identity\* | not listed |
| `cognito-sync:SetCognitoEvents` | Grants permission to set the AWS Lambda function for a given event type for an identity pool | Write | identitypool\* | not listed |
| `cognito-sync:SetIdentityPoolConfiguration` | Grants permission to set the necessary configuration for push sync | Write | identitypool\* | not listed |
| `cognito-sync:SubscribeToDataset` | Grants permission to subscribe to receive notifications when a dataset is modified by another device | Write | dataset\* | not listed |
| `cognito-sync:UnsubscribeFromDataset` | Grants permission to unsubscribe from receiving notifications when a dataset is modified by another device | Write | dataset\* | not listed |
| `cognito-sync:UpdateRecords` | Grants permission to post updates to records and add and delete records for a dataset and user | Write | dataset\* | not listed |
| `cognito-sync:QueryRecords` | Grants permission to query records | Read | not listed | not listed |
| `cognito-sync:SetDatasetConfiguration` | Grants permission to configure datasets | Write | dataset\* | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `dataset` | `arn:${Partition}:cognito-sync:${Region}:${Account}:identitypool/${IdentityPoolId}/identity/${IdentityId}/dataset/${DatasetName}` | not listed |
| `identity` | `arn:${Partition}:cognito-sync:${Region}:${Account}:identitypool/${IdentityPoolId}/identity/${IdentityId}` | not listed |
| `identitypool` | `arn:${Partition}:cognito-sync:${Region}:${Account}:identitypool/${IdentityPoolId}` | not listed |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `BulkPublish` | not listed | `cognito-sync:BulkPublish` |
| `DeleteDataset` | not listed | `cognito-sync:DeleteDataset` |
| `DescribeDataset` | not listed | `cognito-sync:DescribeDataset` |
| `DescribeIdentityPoolUsage` | not listed | `cognito-sync:DescribeIdentityPoolUsage` |
| `DescribeIdentityUsage` | not listed | `cognito-sync:DescribeIdentityUsage` |
| `GetBulkPublishDetails` | not listed | `cognito-sync:GetBulkPublishDetails` |
| `GetCognitoEvents` | not listed | `cognito-sync:GetCognitoEvents` |
| `GetIdentityPoolConfiguration` | not listed | `cognito-sync:GetIdentityPoolConfiguration` |
| `ListDatasets` | not listed | `cognito-sync:ListDatasets` |
| `ListIdentityPoolUsage` | not listed | `cognito-sync:ListIdentityPoolUsage` |
| `ListRecords` | not listed | `cognito-sync:ListRecords` |
| `RegisterDevice` | not listed | `cognito-sync:RegisterDevice` |
| `SetCognitoEvents` | not listed | `cognito-sync:SetCognitoEvents` |
| `SetIdentityPoolConfiguration` | not listed | `cognito-sync:SetIdentityPoolConfiguration`, `iam:PassRole` |
| `SubscribeToDataset` | not listed | `cognito-sync:SubscribeToDataset` |
| `UnsubscribeFromDataset` | not listed | `cognito-sync:UnsubscribeFromDataset` |
| `UpdateRecords` | not listed | `cognito-sync:UpdateRecords` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cognito-sync.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: none of the searched AWS documentation pages (1 page(s) of the service's own guide and 655 pages of the IAM User Guide, Markdown twins retrieved 2026-12-01) contains a JSON policy example whose `Action` or `NotAction` names `cognito-sync:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
