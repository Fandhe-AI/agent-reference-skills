---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_kinesisanalytics.html
---

# Amazon Kinesis Analytics / Amazon Kinesis Analytics V2 IAM actions, resources and condition keys (`kinesisanalytics`)

## Signature / Usage

Use `kinesisanalytics:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `kinesisanalytics` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/kinesisanalytics/latest/dev/using-identity-based-policies.html (lines 236-247 of its Markdown twin https://docs.aws.amazon.com/kinesisanalytics/latest/dev/using-identity-based-policies.md, retrieved 2026-12-24, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 3 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "kinesisanalytics:StartApplication"
            ],
            "Resource": "arn:aws:kinesisanalytics:us-east-1:123456789012:application/application-name"
        }
    ]
}
```

## Options / Props

### Actions

#### Amazon Kinesis Analytics (`list_kinesisanalytics`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_kinesisanalytics.html

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `kinesisanalytics:AddApplicationInput` | Grants permission to add input to the application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:AddApplicationOutput` | Grants permission to add output to the application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:AddApplicationReferenceDataSource` | Grants permission to add reference data source to the application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:CreateApplication` | Grants permission to create an application | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `kinesisanalytics:DeleteApplication` | Grants permission to delete the application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:DeleteApplicationOutput` | Grants permission to delete the specified output of the application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:DeleteApplicationReferenceDataSource` | Grants permission to delete the specified reference data source of the application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:DescribeApplication` | Grants permission to describe the specified application | Read | application\* | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:DiscoverInputSchema` | Grants permission to discover the input schema for the application | Read | not listed | not listed |
| `kinesisanalytics:ListApplications` | Grants permission to list applications for the account | List | not listed | not listed |
| `kinesisanalytics:ListTagsForResource` | Grants permission to fetch the tags associated with the application | Read | application\* | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:StartApplication` | Grants permission to start the application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:StopApplication` | Grants permission to stop the application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:TagResource` | Grants permission to add tags to the application | Tagging, Write | application\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `kinesisanalytics:UntagResource` | Grants permission to remove the specified tags from the application | Tagging, Write | application\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `kinesisanalytics:UpdateApplication` | Grants permission to update the application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:GetApplicationState` | Grants permission to Kinesis Data Analytics console to display stream results for Kinesis Data Analytics SQL runtime applications | Read | application\* | `aws:ResourceTag/${TagKey}` |

#### Amazon Kinesis Analytics V2 (`list_kinesisanalyticsv2`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_kinesisanalyticsv2.html

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `kinesisanalytics:AddApplicationCloudWatchLoggingOption` | Grants permission to add cloudwatch logging option to the application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:AddApplicationInput` | Grants permission to add input to the application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:AddApplicationInputProcessingConfiguration` | Grants permission to add input processing configuration to the application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:AddApplicationOutput` | Grants permission to add output to the application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:AddApplicationReferenceDataSource` | Grants permission to add reference data source to the application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:AddApplicationVpcConfiguration` | Grants permission to add VPC configuration to the application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:CreateApplication` | Grants permission to create an application | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `kinesisanalytics:CreateApplicationPresignedUrl` | Grants permission to create and return a URL that you can use to connect to an application's extension | Read | application\* | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:CreateApplicationSnapshot` | Grants permission to create a snapshot for an application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:CreateSnapshot` | Grants permission to create a snapshot from a running application | Write | application\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `kinesisanalytics:DeleteApplication` | Grants permission to delete the application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:DeleteApplicationCloudWatchLoggingOption` | Grants permission to delete the specified cloudwatch logging option of the application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:DeleteApplicationInputProcessingConfiguration` | Grants permission to delete the specified input processing configuration of the application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:DeleteApplicationOutput` | Grants permission to delete the specified output of the application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:DeleteApplicationReferenceDataSource` | Grants permission to delete the specified reference data source of the application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:DeleteApplicationSnapshot` | Grants permission to delete a snapshot for an application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:DeleteApplicationVpcConfiguration` | Grants permission to delete the specified VPC configuration of the application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:DeleteSnapshot` | Grants permission to delete a snapshot | Write | snapshot\* | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:DescribeApplication` | Grants permission to describe the specified application | Read | application\* | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:DescribeApplicationOperation` | Grants permission to describe an application operation of an application | Read | application\* | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:DescribeApplicationSnapshot` | Grants permission to describe an application snapshot | Read | application\* | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:DescribeApplicationVersion` | Grants permission to describe the application version of an application | Read | application\* | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:DescribeSnapshot` | Grants permission to describe a snapshot | Read | snapshot\* | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:DescribeSnapshotOperation` | Grants permission to describe a snapshot operation for a snapshot like import, export, create and delete | Read | snapshot\* | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:DiscoverInputSchema` | Grants permission to discover the input schema for the application | Read | not listed | not listed |
| `kinesisanalytics:ExportSnapshot` | Grants permission to export an MSF snapshot to a customer-managed S3 location | Write | snapshot\* | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:ImportSnapshot` | Grants permission to import a Flink savepoint from a customer-managed S3 location as an MSF snapshot | Write | snapshot\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `kinesisanalytics:ListApplicationOperations` | Grants permission to list application operations of an application | Read | application\* | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:ListApplicationSnapshots` | Grants permission to list the snapshots for an application | Read | application\* | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:ListApplicationVersions` | Grants permission to list application versions of an application | Read | application\* | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:ListApplications` | Grants permission to list applications for the account | List | not listed | not listed |
| `kinesisanalytics:ListSnapshotOperations` | Grants permission to list snapshot operations for a snapshot like import, export, create and delete | List | snapshot\* | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:ListSnapshots` | Grants permission to list snapshots in an account | List | application | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:ListTagsForResource` | Grants permission to fetch the tags associated with the resource like application, snapshot | Read | application, snapshot | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:RollbackApplication` | Grants permission to perform rollback operation on an application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:StartApplication` | Grants permission to start the application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:StopApplication` | Grants permission to stop the application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:TagResource` | Grants permission to add tags to the resource like an application, snapshot | Tagging, Write | application, snapshot | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `kinesisanalytics:UntagResource` | Grants permission to remove the specified tags from the resource like application, snapshot | Tagging, Write | application, snapshot | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `kinesisanalytics:UpdateApplication` | Grants permission to update the application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:UpdateApplicationMaintenanceConfiguration` | Grants permission to update the maintenance configuration of an application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:CreateSystemSnapshot` | Grants permission to enable system snapshot creation for a running application from StartApplication, UpdateApplication, StopApplication, AddApplicationVPCConfiguration, DeleteApplicationVPCConfiguration, AddApplicationCloudWatchLoggingOption and DeleteApplicationCloudWatchLoggingOption | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `kinesisanalytics:RestoreFromSnapshot` | Grants permission to restore an application from a snapshot | Read | snapshot\* | `aws:ResourceTag/${TagKey}` |

### Resource types

#### Amazon Kinesis Analytics (`list_kinesisanalytics`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_kinesisanalytics.html

| Resource type | ARN | Condition keys |
|---|---|---|
| `application` | `arn:${Partition}:kinesisanalytics:${Region}:${Account}:application/${ApplicationName}` | `aws:ResourceTag/${TagKey}` |

#### Amazon Kinesis Analytics V2 (`list_kinesisanalyticsv2`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_kinesisanalyticsv2.html

| Resource type | ARN | Condition keys |
|---|---|---|
| `application` | `arn:${Partition}:kinesisanalytics:${Region}:${Account}:application/${ApplicationName}` | `aws:ResourceTag/${TagKey}` |
| `snapshot` | `arn:${Partition}:kinesisanalytics:${Region}:${Account}:snapshot/${SnapshotName}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

#### Amazon Kinesis Analytics (`list_kinesisanalytics`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_kinesisanalytics.html

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by set of values for each of the tags | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag-value assoicated with the resource | String |
| `aws:TagKeys` | Filters access by the presence of mandatory tag keys in the request | ArrayOfString |

#### Amazon Kinesis Analytics V2 (`list_kinesisanalyticsv2`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_kinesisanalyticsv2.html

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by set of values for each of the tags | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag-value associated with the resource | String |
| `aws:TagKeys` | Filters access by the presence of mandatory tag keys in the request | ArrayOfString |

### API operations and the actions they authorize

#### Amazon Kinesis Analytics (`list_kinesisanalytics`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_kinesisanalytics.html

| Operation | SDK client | IAM actions |
|---|---|---|
| `AddApplicationCloudWatchLoggingOption` | not listed | `kinesisanalytics:AddApplicationCloudWatchLoggingOption`, `iam:PassRole` |
| `AddApplicationInput` | not listed | `kinesisanalytics:AddApplicationInput`, `iam:PassRole` |
| `AddApplicationOutput` | not listed | `kinesisanalytics:AddApplicationOutput`, `iam:PassRole` |
| `CreateApplication` | not listed | `kinesisanalytics:CreateApplication`, `kinesisanalytics:TagResource`, `iam:PassRole` |
| `DeleteApplication` | not listed | `kinesisanalytics:DeleteApplication` |
| `DeleteApplicationCloudWatchLoggingOption` | not listed | `kinesisanalytics:DeleteApplicationCloudWatchLoggingOption` |
| `DeleteApplicationInputProcessingConfiguration` | not listed | `kinesisanalytics:DeleteApplicationInputProcessingConfiguration` |
| `DeleteApplicationOutput` | not listed | `kinesisanalytics:DeleteApplicationOutput` |
| `DeleteApplicationReferenceDataSource` | not listed | `kinesisanalytics:DeleteApplicationReferenceDataSource` |
| `DescribeApplication` | not listed | `kinesisanalytics:DescribeApplication` |
| `DiscoverInputSchema` | not listed | `kinesisanalytics:DiscoverInputSchema`, `iam:PassRole` |
| `ListApplications` | not listed | `kinesisanalytics:ListApplications` |
| `ListTagsForResource` | not listed | `kinesisanalytics:ListTagsForResource` |
| `StartApplication` | not listed | `kinesisanalytics:StartApplication` |
| `StopApplication` | not listed | `kinesisanalytics:StopApplication` |
| `TagResource` | not listed | `kinesisanalytics:TagResource` |
| `UntagResource` | not listed | `kinesisanalytics:UntagResource` |
| `UpdateApplication` | not listed | `kinesisanalytics:UpdateApplication`, `iam:PassRole` |

#### Amazon Kinesis Analytics V2 (`list_kinesisanalyticsv2`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_kinesisanalyticsv2.html

| Operation | SDK client | IAM actions |
|---|---|---|
| `AddApplicationCloudWatchLoggingOption` | not listed | `kinesisanalytics:AddApplicationCloudWatchLoggingOption`, `iam:PassRole` |
| `AddApplicationInput` | not listed | `kinesisanalytics:AddApplicationInput`, `iam:PassRole` |
| `AddApplicationOutput` | not listed | `kinesisanalytics:AddApplicationOutput`, `iam:PassRole` |
| `AddApplicationVpcConfiguration` | not listed | `kinesisanalytics:AddApplicationVpcConfiguration` |
| `CreateApplication` | not listed | `kinesisanalytics:CreateApplication`, `kinesisanalytics:TagResource`, `iam:PassRole` |
| `CreateApplicationPresignedUrl` | not listed | `kinesisanalytics:CreateApplicationPresignedUrl` |
| `CreateApplicationSnapshot` | not listed | `kinesisanalytics:CreateApplicationSnapshot` |
| `CreateSnapshot` | not listed | `kinesisanalytics:CreateSnapshot`, `kinesisanalytics:TagResource` |
| `DeleteApplication` | not listed | `kinesisanalytics:DeleteApplication` |
| `DeleteApplicationCloudWatchLoggingOption` | not listed | `kinesisanalytics:DeleteApplicationCloudWatchLoggingOption` |
| `DeleteApplicationInputProcessingConfiguration` | not listed | `kinesisanalytics:DeleteApplicationInputProcessingConfiguration` |
| `DeleteApplicationOutput` | not listed | `kinesisanalytics:DeleteApplicationOutput` |
| `DeleteApplicationReferenceDataSource` | not listed | `kinesisanalytics:DeleteApplicationReferenceDataSource` |
| `DeleteApplicationSnapshot` | not listed | `kinesisanalytics:DeleteApplicationSnapshot` |
| `DeleteApplicationVpcConfiguration` | not listed | `kinesisanalytics:DeleteApplicationVpcConfiguration` |
| `DeleteSnapshot` | not listed | `kinesisanalytics:DeleteSnapshot` |
| `DescribeApplication` | not listed | `kinesisanalytics:DescribeApplication` |
| `DescribeApplicationOperation` | not listed | `kinesisanalytics:DescribeApplicationOperation` |
| `DescribeApplicationSnapshot` | not listed | `kinesisanalytics:DescribeApplicationSnapshot` |
| `DescribeApplicationVersion` | not listed | `kinesisanalytics:DescribeApplicationVersion` |
| `DescribeSnapshot` | not listed | `kinesisanalytics:DescribeSnapshot` |
| `DescribeSnapshotOperation` | not listed | `kinesisanalytics:DescribeSnapshotOperation` |
| `DiscoverInputSchema` | not listed | `kinesisanalytics:DiscoverInputSchema`, `iam:PassRole` |
| `ExportSnapshot` | not listed | `kinesisanalytics:ExportSnapshot`, `iam:PassRole` |
| `ImportSnapshot` | not listed | `kinesisanalytics:ImportSnapshot`, `kinesisanalytics:TagResource`, `iam:PassRole` |
| `ListApplicationOperations` | not listed | `kinesisanalytics:ListApplicationOperations` |
| `ListApplicationSnapshots` | not listed | `kinesisanalytics:ListApplicationSnapshots` |
| `ListApplicationVersions` | not listed | `kinesisanalytics:ListApplicationVersions` |
| `ListApplications` | not listed | `kinesisanalytics:ListApplications` |
| `ListSnapshotOperations` | not listed | `kinesisanalytics:ListSnapshotOperations` |
| `ListSnapshots` | not listed | `kinesisanalytics:ListSnapshots` |
| `ListTagsForResource` | not listed | `kinesisanalytics:ListTagsForResource` |
| `RollbackApplication` | not listed | `kinesisanalytics:RollbackApplication` |
| `StartApplication` | not listed | `kinesisanalytics:StartApplication` |
| `StopApplication` | not listed | `kinesisanalytics:StopApplication` |
| `TagResource` | not listed | `kinesisanalytics:TagResource` |
| `UntagResource` | not listed | `kinesisanalytics:UntagResource` |
| `UpdateApplication` | not listed | `kinesisanalytics:UpdateApplication`, `iam:PassRole` |
| `UpdateApplicationMaintenanceConfiguration` | not listed | `kinesisanalytics:UpdateApplicationMaintenanceConfiguration` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_kinesisanalytics.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_kinesisanalyticsv2.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/kinesisanalytics/latest/dev/using-identity-based-policies.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/kinesisanalytics/latest/dev/using-identity-based-policies.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 236-247 the Markdown twin wraps 3 placeholder values of the policy example in double curly braces (for example `{{us-east-1}}`); only the braces were removed, leaving the values unchanged.
- The documentation lists this prefix in 2 sections (separate pages of the Service Authorization Reference). This page does not merge them: each table has one sub-table per section, headed by the section title and followed by the URL of its page, so an action, resource type or condition key that appears in several sections has one row per section with that section's own description, access level, resource types and condition keys.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- API operations without an entry: the "API operations defined by" section of the reference has 57 entries for this prefix (the rows of "API operations and the actions they authorize"). For 2 further operations of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.

## Related

- [README](README.md)
