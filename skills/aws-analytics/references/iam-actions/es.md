---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_es.html
---

# Amazon OpenSearch Service IAM actions, resources and condition keys (`es`)

## Signature / Usage

Use `es:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `es` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/opensearch-service/latest/developerguide/ac.html (lines 149-161 of its Markdown twin https://docs.aws.amazon.com/opensearch-service/latest/developerguide/ac.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Action": [
        "es:Describe*",
        "es:List*"
      ],
      "Effect": "Allow",
      "Resource": "*"
    }
  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `es:AcceptInboundConnection` | Grants permission to the destination domain owner to accept an inbound cross-cluster search connection request | Write | not listed | not listed |
| `es:AcceptInboundCrossClusterSearchConnection` | Grants permission to the destination domain owner to accept an inbound cross-cluster search connection request. This permission is deprecated. Use AcceptInboundConnection instead | Write | not listed | not listed |
| `es:AddDataSource` | Grants permission to add the data source for the OpenSearch Service domain | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:AddDirectQueryDataSource` | Grants permission to add the data source for the provided OpenSearch arns | Write | datasource\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `es:AddReplicationPeer` | Grants permission to pair two OpenSearch Service domains for replication. Requires the permission on both domains | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:AddTags` | Grants permission to attach resource tags to an OpenSearch Service domain, data source, application, ingestion job, or ingestion stream | Tagging, Write | application, datasource, domain, ingestion-job, ingestion-stream | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `es:AssociatePackage` | Grants permission to associate a package with an OpenSearch Service domain | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:AssociatePackages` | Grants permission to associate multiple packages with an OpenSearch Service domain | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:AttachDataSource` | Grants permission to attach a data source to an OpenSearch Application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `es:AuthorizeVpcEndpointAccess` | Grants permission to provide access to an Amazon OpenSearch Service domain through the use of an interface VPC endpoint | Write | not listed | not listed |
| `es:CancelDomainConfigChange` | Grants permission to cancel a change on an OpenSearch Service domain | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:CancelElasticsearchServiceSoftwareUpdate` | Grants permission to cancel a service software update of a domain. This permission is deprecated. Use CancelServiceSoftwareUpdate instead | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:CancelIngestionJob` | Grants permission to cancel an ingestion job on an OpenSearch Service domain | Write | ingestion-job\* | `aws:ResourceTag/${TagKey}` |
| `es:CancelServiceSoftwareUpdate` | Grants permission to cancel a service software update of a domain | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:CompareDomainConfiguration` | Grants permission to compare the configuration of two OpenSearch Service domains. Requires the permission on both domains | Read | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:CreateApplication` | Grants permission to create an OpenSearch Application | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `es:CreateDomain` | Grants permission to create an Amazon OpenSearch Service domain | Write | domain | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `es:SecurityGroupIds`, `es:SubnetIds` |
| `es:CreateElasticsearchDomain` | Grants permission to create an OpenSearch Service domain. This permission is deprecated. Use CreateDomain instead | Write | domain | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `es:SecurityGroupIds`, `es:SubnetIds` |
| `es:CreateElasticsearchServiceRole` | Grants permission to create the service-linked role required for OpenSearch Service domains that use VPC access. This permission is deprecated. OpenSearch Service creates the service-linked role for you | Write | not listed | not listed |
| `es:CreateIndex` | Grants permission to create index for the OpenSearch Service domain | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:CreateIngestionJob` | Grants permission to create an ingestion job on an OpenSearch Service domain | Write | domain\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `es:CreateIngestionStream` | Grants permission to create an ingestion stream on an OpenSearch Service domain | Write | domain\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `es:CreateOutboundConnection` | Grants permission to create a new cross-cluster search connection from a source domain to a destination domain | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:CreateOutboundCrossClusterSearchConnection` | Grants permission to create a new cross-cluster search connection from a source domain to a destination domain. This permission is deprecated. Use CreateOutboundConnection instead | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:CreatePackage` | Grants permission to add a package for use with OpenSearch Service domains | Write | not listed | not listed |
| `es:CreateServiceRole` | Grants permission to create the service-linked role required for Amazon OpenSearch Service domains that use VPC access | Write | not listed | not listed |
| `es:CreateVpcEndpoint` | Grants permission to create an Amazon OpenSearch Service-managed VPC endpoint | Write | not listed | not listed |
| `es:DeleteApplication` | Grants permission to delete an OpenSearch Application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `es:DeleteDataSource` | Grants permission to delete the data source for the OpenSearch Service domain | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:DeleteDirectQueryDataSource` | Grants permission to delete the data source for the provided OpenSearch arns | Write | datasource\* | `aws:ResourceTag/${TagKey}` |
| `es:DeleteDomain` | Grants permission to delete an Amazon OpenSearch Service domain and all of its data | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:DeleteElasticsearchDomain` | Grants permission to delete an OpenSearch Service domain and all of its data. This permission is deprecated. Use DeleteDomain instead | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:DeleteElasticsearchServiceRole` | Grants permission to delete the service-linked role required for OpenSearch Service domains that use VPC access. This permission is deprecated. Use the IAM API to delete service-linked roles | Write | not listed | not listed |
| `es:DeleteInboundConnection` | Grants permission to the destination domain owner to delete an existing inbound cross-cluster search connection | Write | not listed | not listed |
| `es:DeleteInboundCrossClusterSearchConnection` | Grants permission to the destination domain owner to delete an existing inbound cross-cluster search connection. This permission is deprecated. Use DeleteInboundConnection instead | Write | not listed | not listed |
| `es:DeleteIndex` | Grants permission to delete Index for the OpenSearch Service domain | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:DeleteIngestionStream` | Grants permission to delete an ingestion stream on an OpenSearch Service domain | Write | ingestion-stream\* | `aws:ResourceTag/${TagKey}` |
| `es:DeleteOutboundConnection` | Grants permission to the source domain owner to delete an existing outbound cross-cluster search connection | Write | not listed | not listed |
| `es:DeleteOutboundCrossClusterSearchConnection` | Grants permission to the source domain owner to delete an existing outbound cross-cluster search connection. This permission is deprecated. Use DeleteOutboundConnection instead | Write | not listed | not listed |
| `es:DeletePackage` | Grants permission to delete a package from OpenSearch Service. The package cannot be associated with any domains | Write | not listed | not listed |
| `es:DeleteVpcEndpoint` | Grants permission to delete an Amazon OpenSearch Service-managed interface VPC endpoint | Write | not listed | not listed |
| `es:DeregisterCapability` | Grants permission to deregister a capability from an OpenSearch Application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `es:DescribeDataSourceAttachment` | Grants permission to describe the status of a data source attachment for an OpenSearch Application | Read | application\* | `aws:ResourceTag/${TagKey}` |
| `es:DescribeDomain` | Grants permission to view a description of the domain configuration for the specified OpenSearch Service domain, including the domain ID, service endpoint, and ARN | Read | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:DescribeDomainAutoTunes` | Grants permission to view the Auto-Tune configuration of the domain for the specified OpenSearch Service domain, including the Auto-Tune state and maintenance schedules | Read | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:DescribeDomainChangeProgress` | Grants permission to view detail stage progress of an OpenSearch Service domain | Read | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:DescribeDomainConfig` | Grants permission to view a description of the configuration options and status of an OpenSearch Service domain | Read | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:DescribeDomainHealth` | Grants permission to view information about domain and node health, the standby Availability Zone, number of nodes per Availability Zone, and shard count per node | Read | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:DescribeDomainNodes` | Grants permission to view information about nodes configured for the domain and their configurations- the node id, type of node, status of node, Availability Zone, instance type and storage | Read | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:DescribeDomainReplication` | Grants permission to retrieve the replication relationship details for an OpenSearch Service domain | Read | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:DescribeDomains` | Grants permission to view a description of the domain configuration for up to five specified OpenSearch Service domains | List | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:DescribeDryRunProgress` | Grants permission to describe the status of a pre-update validation check on an OpenSearch Service domain | Read | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:DescribeElasticsearchDomain` | Grants permission to view a description of the domain configuration for the specified OpenSearch Service domain, including the domain ID, service endpoint, and ARN. This permission is deprecated. Use DescribeDomain instead | Read | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:DescribeElasticsearchDomainConfig` | Grants permission to view a description of the configuration and status of an OpenSearch Service domain. This permission is deprecated. Use DescribeDomainConfig instead | Read | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:DescribeElasticsearchDomains` | Grants permission to view a description of the domain configuration for up to five specified Amazon OpenSearch domains. This permission is deprecated. Use DescribeDomains instead | List | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:DescribeElasticsearchInstanceTypeLimits` | Grants permission to view the instance count, storage, and master node limits for a given OpenSearch version and instance type. This permission is deprecated. Use DescribeInstanceTypeLimits instead | List | not listed | not listed |
| `es:DescribeInboundConnections` | Grants permission to list all the inbound cross-cluster search connections for a destination domain | List | not listed | not listed |
| `es:DescribeInboundCrossClusterSearchConnections` | Grants permission to list all the inbound cross-cluster search connections for a destination domain. This permission is deprecated. Use DescribeInboundConnections instead | List | not listed | not listed |
| `es:DescribeInsightDetails` | Grants permission to view detailed information about insights for an OpenSearch Service domain | Read | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:DescribeInstanceTypeLimits` | Grants permission to view the instance count, storage, and master node limits for a given engine version and instance type | List | not listed | not listed |
| `es:DescribeOutboundConnections` | Grants permission to list all the outbound cross-cluster search connections for a source domain | List | not listed | not listed |
| `es:DescribeOutboundCrossClusterSearchConnections` | Grants permission to list all the outbound cross-cluster search connections for a source domain. This permission is deprecated. Use DescribeOutboundConnections instead | List | not listed | not listed |
| `es:DescribePackages` | Grants permission to describe all packages available to OpenSearch Service domains | Read | not listed | not listed |
| `es:DescribeReservedElasticsearchInstanceOfferings` | Grants permission to fetch Reserved Instance offerings for Amazon OpenSearch Service. This permission is deprecated. Use DescribeReservedInstanceOfferings instead | List | not listed | not listed |
| `es:DescribeReservedElasticsearchInstances` | Grants permission to fetch OpenSearch Service Reserved Instances that have already been purchased. This permission is deprecated. Use DescribeReservedInstances instead | List | not listed | not listed |
| `es:DescribeReservedInstanceOfferings` | Grants permission to fetch Reserved Instance offerings for OpenSearch Service | List | not listed | not listed |
| `es:DescribeReservedInstances` | Grants permission to fetch OpenSearch Service Reserved Instances that have already been purchased | List | not listed | not listed |
| `es:DescribeVpcEndpoints` | Grants permission to describe one or more Amazon OpenSearch Service-managed VPC endpoints | List | not listed | not listed |
| `es:DetachDataSource` | Grants permission to detach a data source from an OpenSearch Application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `es:DissociatePackage` | Grants permission to disassociate a package from the specified OpenSearch Service domain | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:DissociatePackages` | Grants permission to disassociate multiple packages from the specified OpenSearch Service domain | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:ESCrossClusterGet` | Grants permission to send cross-cluster requests to a destination domain | Read | domain | `aws:ResourceTag/${TagKey}` |
| `es:ESHttpDelete` | Grants permission to send HTTP DELETE requests to the OpenSearch APIs | Write | domain | `aws:ResourceTag/${TagKey}` |
| `es:ESHttpGet` | Grants permission to send HTTP GET requests to the OpenSearch APIs | Read | domain | `aws:ResourceTag/${TagKey}` |
| `es:ESHttpHead` | Grants permission to send HTTP HEAD requests to the OpenSearch APIs | Read | domain | `aws:ResourceTag/${TagKey}` |
| `es:ESHttpPatch` | Grants permission to send HTTP PATCH requests to the OpenSearch APIs | Write | domain | `aws:ResourceTag/${TagKey}` |
| `es:ESHttpPost` | Grants permission to send HTTP POST requests to the OpenSearch APIs | Write | domain | `aws:ResourceTag/${TagKey}` |
| `es:ESHttpPut` | Grants permission to send HTTP PUT requests to the OpenSearch APIs | Write | domain | `aws:ResourceTag/${TagKey}` |
| `es:FailoverReplication` | Grants permission to promote the secondary domain of a replication relationship when the primary is unavailable. Requires the permission on both domains | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:GetApplication` | Grants permission to get information about an OpenSearch Application | Read | application\* | `aws:ResourceTag/${TagKey}` |
| `es:GetCapability` | Grants permission to get a registered capability for an OpenSearch Application | Read | application\* | `aws:ResourceTag/${TagKey}` |
| `es:GetCompatibleElasticsearchVersions` | Grants permission to fetch a list of compatible OpenSearch and Elasticsearch versions to which an OpenSearch Service domain can be upgraded. This permission is deprecated. Use GetCompatibleVersions instead | List | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:GetCompatibleVersions` | Grants permission to fetch list of compatible engine versions to which an OpenSearch Service domain can be upgraded | List | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:GetDataSource` | Grants permission to get the data source for the OpenSearch Service domain | Read | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:GetDefaultApplicationSetting` | Grants permission to get the default application setting for OpenSearch Service | Read | application\* | `aws:ResourceTag/${TagKey}` |
| `es:GetDirectQueryDataSource` | Grants permission to get the data source for the provided OpenSearch arns | Read | datasource\* | `aws:ResourceTag/${TagKey}` |
| `es:GetDomainMaintenanceStatus` | Grants permission to retrieve the status of maintenance action for the node | Read | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:GetIndex` | Grants permission to get index for the OpenSearch Service domain | Read | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:GetIngestionJob` | Grants permission to retrieve an ingestion job on an OpenSearch Service domain | Read | ingestion-job\* | `aws:ResourceTag/${TagKey}` |
| `es:GetIngestionStream` | Grants permission to retrieve an ingestion stream on an OpenSearch Service domain | Read | ingestion-stream\* | `aws:ResourceTag/${TagKey}` |
| `es:GetMigration` | Grants permission to get the status and progress of a migration job for an OpenSearch Application | Read | application\* | `aws:ResourceTag/${TagKey}` |
| `es:GetPackageVersionHistory` | Grants permission to fetch the version history for a package | Read | not listed | not listed |
| `es:GetUpgradeHistory` | Grants permission to fetch the upgrade history of a given OpenSearch Service domain | Read | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:GetUpgradeStatus` | Grants permission to fetch the upgrade status of a given OpenSearch Service domain | Read | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:InsightFeedback` | Grants permission to submit feedback for OpenSearch domain insight | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:ListApplications` | Grants permission to list OpenSearch Applications | List | application\* | `aws:ResourceTag/${TagKey}` |
| `es:ListDataSourceAttachments` | Grants permission to list data source attachments for an OpenSearch Application | List | application\* | `aws:ResourceTag/${TagKey}` |
| `es:ListDataSources` | Grants permission to retrieve a list of data source for the OpenSearch Service domain | List | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:ListDirectQueryDataSources` | Grants permission to retrieve a list of data source for the provided OpenSearch arns | List | datasource\* | `aws:ResourceTag/${TagKey}` |
| `es:ListDomainMaintenances` | Grants permission to retrieve a list of maintenance actions for the OpenSearch Service domain | List | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:ListDomainNames` | Grants permission to display the names of all OpenSearch Service domains that the current user owns | List | not listed | not listed |
| `es:ListDomainsForPackage` | Grants permission to list all OpenSearch Service domains that a package is associated with | List | not listed | not listed |
| `es:ListElasticsearchInstanceTypeDetails` | Grants permission to list all instance types and available features for a given OpenSearch version. This permission is deprecated. Use ListInstanceTypeDetails instead | List | not listed | not listed |
| `es:ListElasticsearchInstanceTypes` | Grants permission to list all EC2 instance types that are supported for a given OpenSearch version | List | not listed | not listed |
| `es:ListElasticsearchVersions` | Grants permission to list all supported OpenSearch versions on Amazon OpenSearch Service. This permission is deprecated. Use ListVersions instead | List | not listed | not listed |
| `es:ListIngestionJobs` | Grants permission to list the ingestion jobs on an OpenSearch Service domain | List | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:ListIngestionStreams` | Grants permission to list the ingestion streams on an OpenSearch Service domain | List | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:ListInsights` | Grants permission to list insights for OpenSearch Service domains in the account | List | domain | `aws:ResourceTag/${TagKey}` |
| `es:ListInstanceTypeDetails` | Grants permission to list all instance types and available features for a given OpenSearch or Elasticsearch version | List | not listed | not listed |
| `es:ListMigrations` | Grants permission to list migration jobs for an OpenSearch Application | List | application\* | `aws:ResourceTag/${TagKey}` |
| `es:ListPackagesForDomain` | Grants permission to list all packages associated with the OpenSearch Service domain | List | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:ListScheduledActions` | Grants permission to retrieve a list of configuration changes that are scheduled for a OpenSearch Service domain | List | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:ListTags` | Grants permission to display all resource tags for an OpenSearch Service domain, data source, application, ingestion job, or ingestion stream | Read | application, datasource, domain, ingestion-job, ingestion-stream | `aws:ResourceTag/${TagKey}` |
| `es:ListVersions` | Grants permission to list all supported OpenSearch and Elasticsearch versions in Amazon OpenSearch Service | List | not listed | not listed |
| `es:ListVpcEndpointAccess` | Grants permission to retrieve information about each AWS principal that is allowed to access a given Amazon OpenSearch Service domain through the use of an interface VPC endpoint | List | not listed | not listed |
| `es:ListVpcEndpoints` | Grants permission to retrieve all Amazon OpenSearch Service-managed VPC endpoints in the current AWS account and Region | List | not listed | not listed |
| `es:ListVpcEndpointsForDomain` | Grants permission to retrieve all Amazon OpenSearch Service-managed VPC endpoints associated with a particular domain | List | not listed | not listed |
| `es:PurchaseReservedElasticsearchInstanceOffering` | Grants permission to purchase OpenSearch Service Reserved Instances. This permission is deprecated. Use PurchaseReservedInstanceOffering instead | Write | not listed | not listed |
| `es:PurchaseReservedInstanceOffering` | Grants permission to purchase OpenSearch reserved instances | Write | not listed | not listed |
| `es:PutDefaultApplicationSetting` | Grants permission to set or remove the default application setting for OpenSearch Service | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `es:RegisterCapability` | Grants permission to register a capability for an OpenSearch Application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `es:RejectInboundConnection` | Grants permission to the destination domain owner to reject an inbound cross-cluster search connection request | Write | not listed | not listed |
| `es:RejectInboundCrossClusterSearchConnection` | Grants permission to the destination domain owner to reject an inbound cross-cluster search connection request. This permission is deprecated. Use RejectInboundConnection instead | Write | not listed | not listed |
| `es:RemoveReplicationPeer` | Grants permission to end the replication relationship between two OpenSearch Service domains. Requires the permission on both domains | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:RemoveTags` | Grants permission to remove resource tags from an OpenSearch Service domain, data source, application, ingestion job, or ingestion stream | Tagging, Write | application, datasource, domain, ingestion-job, ingestion-stream | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `es:RevokeVpcEndpointAccess` | Grants permission to revoke access to an Amazon OpenSearch Service domain that was provided through an interface VPC endpoint | Write | not listed | not listed |
| `es:RollbackElasticsearchServiceSoftwareUpdate` | Grants permission to rollback a service software update of an elasticsearch domain to its previous version | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:RollbackServiceSoftwareUpdate` | Grants permission to rollback a service software update of an opensearch domain to its previous version | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:StartDomainMaintenance` | Grants permission to initiate the maintenance on the node | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:StartElasticsearchServiceSoftwareUpdate` | Grants permission to start a service software update of a domain. This permission is deprecated. Use StartServiceSoftwareUpdate instead | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:StartMigration` | Grants permission to initiate a migration of saved objects to an OpenSearch Application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `es:StartServiceSoftwareUpdate` | Grants permission to start a service software update of a domain | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:SwitchoverReplication` | Grants permission to swap the primary and secondary roles of a replication relationship between two OpenSearch Service domains without data loss. Requires the permission on both domains | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:UpdateApplication` | Grants permission to update an OpenSearch Application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `es:UpdateClone` | Grants permission to manage an in-progress cloned blue/green upgrade of an OpenSearch Service domain | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:UpdateDataSource` | Grants permission to update the data source for the OpenSearch Service domain | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:UpdateDirectQueryDataSource` | Grants permission to update the data source for the provided OpenSearch arns | Write | datasource\* | `aws:ResourceTag/${TagKey}` |
| `es:UpdateDomainConfig` | Grants permission to modify the configuration of an OpenSearch Service domain, such as the instance type or number of instances | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:UpdateElasticsearchDomainConfig` | Grants permission to modify the configuration of an OpenSearch Service domain, such as the instance type or number of instances. This permission is deprecated. Use UpdateDomainConfig instead | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:UpdateIndex` | Grants permission to update index for the OpenSearch Service domain | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:UpdatePackage` | Grants permission to update a package for use with OpenSearch Service domains | Write | not listed | not listed |
| `es:UpdatePackageScope` | Grants permission to update scope a package | Write | not listed | not listed |
| `es:UpdateScheduledAction` | Grants permission to reschedule a planned OpenSearch Service domain configuration change for a later time | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:UpdateVpcEndpoint` | Grants permission to modify an Amazon OpenSearch Service-managed interface VPC endpoint | Write | not listed | not listed |
| `es:UpgradeDomain` | Grants permission to initiate upgrade of an OpenSearch Service domain to a given version | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `es:UpgradeElasticsearchDomain` | Grants permission to initiate upgrade of an OpenSearch Service domain to a specified version. This permission is deprecated. Use UpgradeDomain instead | Write | domain\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `application` | `arn:${Partition}:opensearch:${Region}:${Account}:application/${AppId}` | `aws:ResourceTag/${TagKey}` |
| `datasource` | `arn:${Partition}:opensearch:${Region}:${Account}:datasource/${DataSourceName}` | `aws:ResourceTag/${TagKey}` |
| `domain` | `arn:${Partition}:es:${Region}:${Account}:domain/${DomainName}` | `aws:ResourceTag/${TagKey}` |
| `es_role` | `arn:${Partition}:iam::${Account}:role/aws-service-role/es.amazonaws.com/AWSServiceRoleForAmazonOpenSearchService` | `aws:ResourceTag/${TagKey}` |
| `ingestion-job` | `arn:${Partition}:es:${Region}:${Account}:domain/${DomainName}/ingestion-job/${IngestionJobId}` | `aws:ResourceTag/${TagKey}` |
| `ingestion-stream` | `arn:${Partition}:es:${Region}:${Account}:domain/${DomainName}/ingestion-stream/${IngestionStreamId}` | `aws:ResourceTag/${TagKey}` |
| `opensearchservice_role` | `arn:${Partition}:iam::${Account}:role/aws-service-role/opensearchservice.amazonaws.com/AWSServiceRoleForAmazonOpenSearchService` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access based on the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access based on the tags associated with the resource | String |
| `aws:TagKeys` | Filters access based on the tag keys that are passed in the request | ArrayOfString |
| `es:SecurityGroupIds` | Filters access by the security group IDs specified in the VPC options of the request | ArrayOfString |
| `es:SubnetIds` | Filters access by the subnet IDs specified in the VPC options of the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AcceptInboundCrossClusterSearchConnection` | not listed | `es:AcceptInboundConnection`, `es:AcceptInboundCrossClusterSearchConnection` |
| `AddTags` | not listed | `es:AddTags` |
| `AssociatePackage` | not listed | `es:AssociatePackage`, `iam:PassRole` |
| `AuthorizeVpcEndpointAccess` | not listed | `es:AuthorizeVpcEndpointAccess` |
| `CancelDomainConfigChange` | not listed | `es:CancelDomainConfigChange` |
| `CancelElasticsearchServiceSoftwareUpdate` | not listed | `es:CancelElasticsearchServiceSoftwareUpdate`, `es:CancelServiceSoftwareUpdate` |
| `CreateElasticsearchDomain` | not listed | `es:AddTags`, `es:CreateDomain`, `es:CreateElasticsearchDomain`, `iam:PassRole` |
| `CreateOutboundCrossClusterSearchConnection` | not listed | `es:CreateOutboundConnection`, `es:CreateOutboundCrossClusterSearchConnection` |
| `CreatePackage` | not listed | `es:CreatePackage` |
| `CreateVpcEndpoint` | not listed | `es:CreateVpcEndpoint` |
| `DeleteElasticsearchDomain` | not listed | `es:DeleteDomain`, `es:DeleteElasticsearchDomain` |
| `DeleteElasticsearchServiceRole` | not listed | `es:DeleteElasticsearchServiceRole` |
| `DeleteInboundCrossClusterSearchConnection` | not listed | `es:DeleteInboundCrossClusterSearchConnection` |
| `DeleteOutboundCrossClusterSearchConnection` | not listed | `es:DeleteOutboundConnection`, `es:DeleteOutboundCrossClusterSearchConnection` |
| `DeletePackage` | not listed | `es:DeletePackage` |
| `DeleteVpcEndpoint` | not listed | `es:DeleteVpcEndpoint` |
| `DescribeDomainAutoTunes` | not listed | `es:DescribeDomainAutoTunes` |
| `DescribeDomainChangeProgress` | not listed | `es:DescribeDomainChangeProgress` |
| `DescribeElasticsearchDomain` | not listed | `es:DescribeDomain`, `es:DescribeElasticsearchDomain` |
| `DescribeElasticsearchDomainConfig` | not listed | `es:DescribeDomainConfig`, `es:DescribeElasticsearchDomainConfig` |
| `DescribeElasticsearchDomains` | not listed | `es:DescribeDomains`, `es:DescribeElasticsearchDomains` |
| `DescribeElasticsearchInstanceTypeLimits` | not listed | `es:DescribeElasticsearchInstanceTypeLimits`, `es:DescribeInstanceTypeLimits` |
| `DescribeInboundCrossClusterSearchConnections` | not listed | `es:DescribeInboundConnections`, `es:DescribeInboundCrossClusterSearchConnections` |
| `DescribeOutboundCrossClusterSearchConnections` | not listed | `es:DescribeOutboundConnections`, `es:DescribeOutboundCrossClusterSearchConnections` |
| `DescribePackages` | not listed | `es:DescribePackages` |
| `DescribeReservedElasticsearchInstanceOfferings` | not listed | `es:DescribeReservedElasticsearchInstanceOfferings`, `es:DescribeReservedInstanceOfferings` |
| `DescribeReservedElasticsearchInstances` | not listed | `es:DescribeReservedElasticsearchInstances`, `es:DescribeReservedInstances` |
| `DescribeVpcEndpoints` | not listed | `es:DescribeVpcEndpoints` |
| `DissociatePackage` | not listed | `es:DissociatePackage` |
| `GetCompatibleElasticsearchVersions` | not listed | `es:GetCompatibleElasticsearchVersions`, `es:GetCompatibleVersions` |
| `GetPackageVersionHistory` | not listed | `es:GetPackageVersionHistory` |
| `GetUpgradeHistory` | not listed | `es:GetUpgradeHistory` |
| `GetUpgradeStatus` | not listed | `es:GetUpgradeStatus` |
| `ListDomainNames` | not listed | `es:ListDomainNames` |
| `ListDomainsForPackage` | not listed | `es:ListDomainsForPackage` |
| `ListElasticsearchInstanceTypes` | not listed | `es:ListElasticsearchInstanceTypes` |
| `ListElasticsearchVersions` | not listed | `es:ListElasticsearchVersions`, `es:ListVersions` |
| `ListPackagesForDomain` | not listed | `es:ListPackagesForDomain` |
| `ListTags` | not listed | `es:ListTags` |
| `ListVpcEndpointAccess` | not listed | `es:ListVpcEndpointAccess` |
| `ListVpcEndpoints` | not listed | `es:ListVpcEndpoints` |
| `ListVpcEndpointsForDomain` | not listed | `es:ListVpcEndpointsForDomain` |
| `PurchaseReservedElasticsearchInstanceOffering` | not listed | `es:PurchaseReservedElasticsearchInstanceOffering`, `es:PurchaseReservedInstanceOffering` |
| `RejectInboundCrossClusterSearchConnection` | not listed | `es:RejectInboundConnection`, `es:RejectInboundCrossClusterSearchConnection` |
| `RemoveTags` | not listed | `es:RemoveTags` |
| `RevokeVpcEndpointAccess` | not listed | `es:RevokeVpcEndpointAccess` |
| `StartElasticsearchServiceSoftwareUpdate` | not listed | `es:StartElasticsearchServiceSoftwareUpdate`, `es:StartServiceSoftwareUpdate` |
| `UpdateClone` | not listed | `es:UpdateClone` |
| `UpdateElasticsearchDomainConfig` | not listed | `es:UpdateDomainConfig`, `es:UpdateElasticsearchDomainConfig`, `iam:PassRole` |
| `UpdatePackage` | not listed | `es:UpdatePackage` |
| `UpdateVpcEndpoint` | not listed | `es:UpdateVpcEndpoint` |
| `UpgradeElasticsearchDomain` | not listed | `es:UpgradeDomain`, `es:UpgradeElasticsearchDomain` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_es.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/opensearch-service/latest/developerguide/ac.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/opensearch-service/latest/developerguide/ac.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
