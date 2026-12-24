---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_opensearch.html
---

# Amazon OpenSearch IAM actions, resources and condition keys (`opensearch`)

## Signature / Usage

Use `opensearch:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `opensearch` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/opensearch-service/latest/developerguide/application-auth-iam.html (lines 19-28 of its Markdown twin https://docs.aws.amazon.com/opensearch-service/latest/developerguide/application-auth-iam.md, retrieved 2026-12-24, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 3 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "opensearch:ApplicationAccessAll",
            "Resource": "arn:aws:opensearch:region:account-id:application/application-id"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `opensearch:CancelAutoOptimizeJob` | Grants permission to cancel submitted Auto Optimize Job | Write | not listed | not listed |
| `opensearch:CancelDirectQuery` | Grants permission to cancel the query that is submitted on the OpenSearch DataSource resource | Write | datasource\* | not listed |
| `opensearch:DeleteAutoOptimizeJob` | Grants permission to delete Auto Optimize Job | Write | not listed | not listed |
| `opensearch:GetAutoOptimizeJob` | Grants permission to get the Auto Optimize Job details | Read | not listed | not listed |
| `opensearch:GetDirectQuery` | Grants permission to get the query status that are performed on the OpenSearch DataSource resource | Read | datasource\* | not listed |
| `opensearch:GetDirectQueryResult` | Grants permission to get the results of a query that is performed on the OpenSearch DataSource resource | Read | datasource\* | not listed |
| `opensearch:ListAutoOptimizeJobs` | Grants permission to retrieve a list of Auto Optimize Jobs | List | not listed | not listed |
| `opensearch:StartDirectQuery` | Grants permission to start a direct query on the provided OpenSearch DataSource arns | Write | datasource\* | not listed |
| `opensearch:SubmitAutoOptimizeJob` | Grants permission to create new Auto Optimize Job | Write | not listed | not listed |
| `opensearch:ApplicationAccessAll` | Grants permission to access OpenSearch Application | Permissions management, Write | application\* | not listed |
| `opensearch:ViewLoginPage` | Grants permission to view the login page of an OpenSearch Application | Permissions management, Write | application\* | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `application` | `arn:${Partition}:opensearch:${Region}:${Account}:application/${AppId}` | not listed |
| `datasource` | `arn:${Partition}:opensearch:${Region}:${Account}:datasource/${DataSourceName}` | not listed |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AcceptInboundConnection` | not listed | `es:AcceptInboundConnection`, `es:AcceptInboundCrossClusterSearchConnection` |
| `AddDataSource` | not listed | `es:AddDataSource`, `iam:PassRole` |
| `AddDirectQueryDataSource` | not listed | `es:AddDirectQueryDataSource`, `es:AddTags`, `iam:PassRole` |
| `AddReplicationPeer` | not listed | `es:AddReplicationPeer` |
| `AddTags` | not listed | `es:AddTags` |
| `AssociatePackage` | not listed | `es:AssociatePackage` |
| `AssociatePackages` | not listed | `es:AssociatePackages` |
| `AttachDataSource` | not listed | `es:AttachDataSource` |
| `AuthorizeVpcEndpointAccess` | not listed | `es:AuthorizeVpcEndpointAccess` |
| `CancelDomainConfigChange` | not listed | `es:CancelDomainConfigChange` |
| `CancelIngestionJob` | not listed | `es:CancelIngestionJob` |
| `CancelServiceSoftwareUpdate` | not listed | `es:CancelElasticsearchServiceSoftwareUpdate`, `es:CancelServiceSoftwareUpdate` |
| `CompareDomainConfiguration` | not listed | `es:CompareDomainConfiguration` |
| `CreateApplication` | not listed | `es:AddTags`, `es:CreateApplication`, `iam:PassRole` |
| `CreateDomain` | not listed | `es:AddTags`, `es:CreateDomain`, `es:CreateElasticsearchDomain`, `iam:PassRole` |
| `CreateIndex` | not listed | `es:CreateIndex` |
| `CreateIngestionJob` | not listed | `es:AddTags`, `es:CreateIngestionJob` |
| `CreateIngestionStream` | not listed | `es:AddTags`, `es:CreateIngestionStream`, `iam:PassRole` |
| `CreateOutboundConnection` | not listed | `es:CreateOutboundConnection`, `es:CreateOutboundCrossClusterSearchConnection` |
| `CreatePackage` | not listed | `es:CreatePackage` |
| `CreateVpcEndpoint` | not listed | `es:CreateVpcEndpoint` |
| `DeleteApplication` | not listed | `es:DeleteApplication` |
| `DeleteDataSource` | not listed | `es:DeleteDataSource` |
| `DeleteDirectQueryDataSource` | not listed | `es:DeleteDirectQueryDataSource` |
| `DeleteDomain` | not listed | `es:DeleteDomain`, `es:DeleteElasticsearchDomain` |
| `DeleteInboundConnection` | not listed | `es:DeleteInboundConnection` |
| `DeleteIndex` | not listed | `es:DeleteIndex` |
| `DeleteIngestionStream` | not listed | `es:DeleteIngestionStream` |
| `DeleteOutboundConnection` | not listed | `es:DeleteOutboundConnection`, `es:DeleteOutboundCrossClusterSearchConnection` |
| `DeletePackage` | not listed | `es:DeletePackage` |
| `DeleteVpcEndpoint` | not listed | `es:DeleteVpcEndpoint` |
| `DeregisterCapability` | not listed | `es:DeregisterCapability` |
| `DescribeDataSourceAttachment` | not listed | `es:DescribeDataSourceAttachment` |
| `DescribeDomain` | not listed | `es:DescribeDomain`, `es:DescribeElasticsearchDomain` |
| `DescribeDomainAutoTunes` | not listed | `es:DescribeDomainAutoTunes` |
| `DescribeDomainChangeProgress` | not listed | `es:DescribeDomainChangeProgress` |
| `DescribeDomainConfig` | not listed | `es:DescribeDomainConfig`, `es:DescribeElasticsearchDomainConfig` |
| `DescribeDomainHealth` | not listed | `es:DescribeDomainHealth` |
| `DescribeDomainNodes` | not listed | `es:DescribeDomainNodes` |
| `DescribeDomainReplication` | not listed | `es:DescribeDomainReplication` |
| `DescribeDomains` | not listed | `es:DescribeDomains`, `es:DescribeElasticsearchDomains` |
| `DescribeDryRunProgress` | not listed | `es:DescribeDryRunProgress` |
| `DescribeInboundConnections` | not listed | `es:DescribeInboundConnections`, `es:DescribeInboundCrossClusterSearchConnections` |
| `DescribeInsightDetails` | not listed | `es:DescribeInsightDetails` |
| `DescribeInstanceTypeLimits` | not listed | `es:DescribeElasticsearchInstanceTypeLimits`, `es:DescribeInstanceTypeLimits` |
| `DescribeOutboundConnections` | not listed | `es:DescribeOutboundConnections`, `es:DescribeOutboundCrossClusterSearchConnections` |
| `DescribePackages` | not listed | `es:DescribePackages` |
| `DescribeReservedInstanceOfferings` | not listed | `es:DescribeReservedElasticsearchInstanceOfferings`, `es:DescribeReservedInstanceOfferings` |
| `DescribeReservedInstances` | not listed | `es:DescribeReservedElasticsearchInstances`, `es:DescribeReservedInstances` |
| `DescribeVpcEndpoints` | not listed | `es:DescribeVpcEndpoints` |
| `DetachDataSource` | not listed | `es:DetachDataSource` |
| `DissociatePackage` | not listed | `es:DissociatePackage` |
| `DissociatePackages` | not listed | `es:DissociatePackages` |
| `FailoverReplication` | not listed | `es:FailoverReplication` |
| `GetApplication` | not listed | `es:GetApplication` |
| `GetCapability` | not listed | `es:GetCapability` |
| `GetCompatibleVersions` | not listed | `es:GetCompatibleElasticsearchVersions`, `es:GetCompatibleVersions` |
| `GetDataSource` | not listed | `es:GetDataSource` |
| `GetDefaultApplicationSetting` | not listed | `es:GetDefaultApplicationSetting` |
| `GetDirectQueryDataSource` | not listed | `es:GetDirectQueryDataSource` |
| `GetDomainMaintenanceStatus` | not listed | `es:GetDomainMaintenanceStatus` |
| `GetIndex` | not listed | `es:GetIndex` |
| `GetIngestionJob` | not listed | `es:GetIngestionJob` |
| `GetIngestionStream` | not listed | `es:GetIngestionStream` |
| `GetMigration` | not listed | `es:GetMigration` |
| `GetPackageVersionHistory` | not listed | `es:GetPackageVersionHistory` |
| `GetUpgradeHistory` | not listed | `es:GetUpgradeHistory` |
| `GetUpgradeStatus` | not listed | `es:GetUpgradeStatus` |
| `InsightFeedback` | not listed | `es:InsightFeedback` |
| `ListApplications` | not listed | `es:ListApplications` |
| `ListDataSourceAttachments` | not listed | `es:ListDataSourceAttachments` |
| `ListDataSources` | not listed | `es:ListDataSources` |
| `ListDirectQueryDataSources` | not listed | `es:ListDirectQueryDataSources` |
| `ListDomainMaintenances` | not listed | `es:ListDomainMaintenances` |
| `ListDomainNames` | not listed | `es:ListDomainNames` |
| `ListDomainsForPackage` | not listed | `es:ListDomainsForPackage` |
| `ListIngestionJobs` | not listed | `es:ListIngestionJobs` |
| `ListIngestionStreams` | not listed | `es:ListIngestionStreams` |
| `ListInsights` | not listed | `es:ListInsights` |
| `ListInstanceTypeDetails` | not listed | `es:ListElasticsearchInstanceTypeDetails`, `es:ListInstanceTypeDetails` |
| `ListMigrations` | not listed | `es:ListMigrations` |
| `ListPackagesForDomain` | not listed | `es:ListPackagesForDomain` |
| `ListScheduledActions` | not listed | `es:ListScheduledActions` |
| `ListTags` | not listed | `es:ListTags` |
| `ListVersions` | not listed | `es:ListElasticsearchVersions`, `es:ListVersions` |
| `ListVpcEndpointAccess` | not listed | `es:ListVpcEndpointAccess` |
| `ListVpcEndpoints` | not listed | `es:ListVpcEndpoints` |
| `ListVpcEndpointsForDomain` | not listed | `es:ListVpcEndpointsForDomain` |
| `PurchaseReservedInstanceOffering` | not listed | `es:PurchaseReservedElasticsearchInstanceOffering`, `es:PurchaseReservedInstanceOffering` |
| `PutDefaultApplicationSetting` | not listed | `es:PutDefaultApplicationSetting` |
| `RegisterCapability` | not listed | `es:RegisterCapability` |
| `RejectInboundConnection` | not listed | `es:RejectInboundConnection`, `es:RejectInboundCrossClusterSearchConnection` |
| `RemoveReplicationPeer` | not listed | `es:RemoveReplicationPeer` |
| `RemoveTags` | not listed | `es:RemoveTags` |
| `RevokeVpcEndpointAccess` | not listed | `es:RevokeVpcEndpointAccess` |
| `RollbackServiceSoftwareUpdate` | not listed | `es:RollbackElasticsearchServiceSoftwareUpdate`, `es:RollbackServiceSoftwareUpdate` |
| `StartDomainMaintenance` | not listed | `es:StartDomainMaintenance` |
| `StartMigration` | not listed | `es:StartMigration` |
| `StartServiceSoftwareUpdate` | not listed | `es:StartElasticsearchServiceSoftwareUpdate`, `es:StartServiceSoftwareUpdate` |
| `SwitchoverReplication` | not listed | `es:SwitchoverReplication` |
| `UpdateApplication` | not listed | `es:UpdateApplication` |
| `UpdateClone` | not listed | `es:UpdateClone` |
| `UpdateDataSource` | not listed | `es:UpdateDataSource`, `iam:PassRole` |
| `UpdateDirectQueryDataSource` | not listed | `es:UpdateDirectQueryDataSource`, `iam:PassRole` |
| `UpdateDomainConfig` | not listed | `es:UpdateDomainConfig`, `es:UpdateElasticsearchDomainConfig`, `iam:PassRole` |
| `UpdateIndex` | not listed | `es:UpdateIndex` |
| `UpdatePackage` | not listed | `es:UpdatePackage` |
| `UpdatePackageScope` | not listed | `es:UpdatePackageScope` |
| `UpdateScheduledAction` | not listed | `es:UpdateScheduledAction` |
| `UpdateVpcEndpoint` | not listed | `es:UpdateVpcEndpoint` |
| `UpgradeDomain` | not listed | `es:UpgradeDomain`, `es:UpgradeElasticsearchDomain` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_opensearch.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/opensearch-service/latest/developerguide/application-auth-iam.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/opensearch-service/latest/developerguide/application-auth-iam.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 19-28 the Markdown twin wraps 3 placeholder values of the policy example in double curly braces (for example `{{region}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
