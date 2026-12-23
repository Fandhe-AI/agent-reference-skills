# Amazon OpenSearch Service API (opensearch)

| Name | Description | Path |
|---|---|---|
| `AcceptInboundConnection` | Allows the destination Amazon OpenSearch Service domain owner to accept an inbound cross-cluster search connection ... | [operations-1.md](operations-1.md#acceptinboundconnection) |
| `AddDataSource` | Creates a new direct-query data source to the specified domain. | [operations-1.md](operations-1.md#adddatasource) |
| `AddDirectQueryDataSource` | Adds a new data source in Amazon OpenSearch Service so that you can perform direct queries on external data. | [operations-1.md](operations-1.md#adddirectquerydatasource) |
| `AddReplicationPeer` | Starts replicating a domain to a peer domain in another AWS Region. | [operations-1.md](operations-1.md#addreplicationpeer) |
| `AddTags` | Attaches tags to an existing Amazon OpenSearch Service domain, data source, or application. | [operations-1.md](operations-1.md#addtags) |
| `AssociatePackage` | Associates a package with an Amazon OpenSearch Service domain. | [operations-1.md](operations-1.md#associatepackage) |
| `AssociatePackages` | Operation in the Amazon OpenSearch Service API for associating multiple packages with a domain simultaneously. | [operations-1.md](operations-1.md#associatepackages) |
| `AttachDataSource` | Attaches a data source to an OpenSearch application. | [operations-1.md](operations-1.md#attachdatasource) |
| `AuthorizeVpcEndpointAccess` | Provides access to an Amazon OpenSearch Service domain through the use of an interface VPC endpoint. | [operations-1.md](operations-1.md#authorizevpcendpointaccess) |
| `CancelDomainConfigChange` | Cancels a pending configuration change on an Amazon OpenSearch Service domain. | [operations-1.md](operations-1.md#canceldomainconfigchange) |
| `CancelIngestionJob` | Cancels an in-progress ingestion job. | [operations-2.md](operations-2.md#cancelingestionjob) |
| `CancelServiceSoftwareUpdate` | Cancels a scheduled service software update for an Amazon OpenSearch Service domain. | [operations-1.md](operations-1.md#cancelservicesoftwareupdate) |
| `CompareDomainConfiguration` | Compares the metadata of two domains and reports where they differ. | [operations-1.md](operations-1.md#comparedomainconfiguration) |
| `CreateApplication` | Creates an OpenSearch UI application. | [operations-1.md](operations-1.md#createapplication) |
| `CreateDomain` | Creates an Amazon OpenSearch Service domain. | [operations-1.md](operations-1.md#createdomain) |
| `CreateIndex` | Creates an OpenSearch index with optional automatic semantic enrichment for specified text fields. | [operations-1.md](operations-1.md#createindex) |
| `CreateIngestionJob` | Creates an ingestion job that performs a one-time bulk ingestion of data from an Amazon S3 bucket into an index in an ... | [operations-2.md](operations-2.md#createingestionjob) |
| `CreateIngestionStream` | Creates an ingestion stream that continuously ingests data from Amazon S3 buckets into an index in an OpenSearch ... | [operations-2.md](operations-2.md#createingestionstream) |
| `CreateOutboundConnection` | Creates a new cross-cluster search connection from a source Amazon OpenSearch Service domain to a destination domain. | [operations-1.md](operations-1.md#createoutboundconnection) |
| `CreatePackage` | Creates a package for use with Amazon OpenSearch Service domains. | [operations-1.md](operations-1.md#createpackage) |
| `CreateVpcEndpoint` | Creates an Amazon OpenSearch Service-managed VPC endpoint. | [operations-1.md](operations-1.md#createvpcendpoint) |
| `DeleteApplication` | Deletes a specified OpenSearch application. | [operations-1.md](operations-1.md#deleteapplication) |
| `DeleteDataSource` | Deletes a direct-query data source. | [operations-1.md](operations-1.md#deletedatasource) |
| `DeleteDirectQueryDataSource` | Deletes a previously configured direct query data source from Amazon OpenSearch Service. | [operations-1.md](operations-1.md#deletedirectquerydatasource) |
| `DeleteDomain` | Deletes an Amazon OpenSearch Service domain and all of its data. | [operations-1.md](operations-1.md#deletedomain) |
| `DeleteInboundConnection` | Allows the destination Amazon OpenSearch Service domain owner to delete an existing inbound cross-cluster search ... | [operations-1.md](operations-1.md#deleteinboundconnection) |
| `DeleteIndex` | Deletes an OpenSearch index. | [operations-1.md](operations-1.md#deleteindex) |
| `DeleteIngestionStream` | Deletes an ingestion stream. | [operations-2.md](operations-2.md#deleteingestionstream) |
| `DeleteOutboundConnection` | Allows the source Amazon OpenSearch Service domain owner to delete an existing outbound cross-cluster search connection. | [operations-1.md](operations-1.md#deleteoutboundconnection) |
| `DeletePackage` | Deletes an Amazon OpenSearch Service package. | [operations-1.md](operations-1.md#deletepackage) |
| `DeleteVpcEndpoint` | Deletes an Amazon OpenSearch Service-managed interface VPC endpoint. | [operations-1.md](operations-1.md#deletevpcendpoint) |
| `DeregisterCapability` | Deregisters a capability from an OpenSearch UI application. | [operations-1.md](operations-1.md#deregistercapability) |
| `DescribeDataSourceAttachment` | Returns the current status and details of a specific data source attachment for an OpenSearch application. | [operations-1.md](operations-1.md#describedatasourceattachment) |
| `DescribeDomain` | Describes the domain configuration for the specified Amazon OpenSearch Service domain, including the domain ID, domain ... | [operations-1.md](operations-1.md#describedomain) |
| `DescribeDomainAutoTunes` | Returns the list of optimizations that Auto-Tune has made to an Amazon OpenSearch Service domain. | [operations-1.md](operations-1.md#describedomainautotunes) |
| `DescribeDomainChangeProgress` | Returns information about the current blue/green deployment happening on an Amazon OpenSearch Service domain. | [operations-1.md](operations-1.md#describedomainchangeprogress) |
| `DescribeDomainConfig` | Returns the configuration of an Amazon OpenSearch Service domain. | [operations-1.md](operations-1.md#describedomainconfig) |
| `DescribeDomainHealth` | Returns information about domain and node health, the standby Availability Zone, number of nodes per Availability Zone, ... | [operations-1.md](operations-1.md#describedomainhealth) |
| `DescribeDomainNodes` | Returns information about domain and nodes, including data nodes, master nodes, ultrawarm nodes, Availability Zone(s), ... | [operations-1.md](operations-1.md#describedomainnodes) |
| `DescribeDomainReplication` | Describes the replication arrangement that a domain participates in, including the domain's role and the state of its ... | [operations-1.md](operations-1.md#describedomainreplication) |
| `DescribeDomains` | Returns domain configuration information about the specified Amazon OpenSearch Service domains. | [operations-1.md](operations-1.md#describedomains) |
| `DescribeDryRunProgress` | Describes the progress of a pre-update dry run analysis on an Amazon OpenSearch Service domain. | [operations-1.md](operations-1.md#describedryrunprogress) |
| `DescribeInboundConnections` | Lists all the inbound cross-cluster search connections for a destination (remote) Amazon OpenSearch Service domain. | [operations-1.md](operations-1.md#describeinboundconnections) |
| `DescribeInsightDetails` | Describes the details of an existing insight for an Amazon OpenSearch Service domain. | [operations-1.md](operations-1.md#describeinsightdetails) |
| `DescribeInstanceTypeLimits` | Describes the instance count, storage, and master node limits for a given OpenSearch or Elasticsearch version and ... | [operations-1.md](operations-1.md#describeinstancetypelimits) |
| `DescribeOutboundConnections` | Lists all the outbound cross-cluster connections for a local (source) Amazon OpenSearch Service domain. | [operations-1.md](operations-1.md#describeoutboundconnections) |
| `DescribePackages` | Describes all packages available to OpenSearch Service. | [operations-1.md](operations-1.md#describepackages) |
| `DescribeReservedInstanceOfferings` | Describes the available Amazon OpenSearch Service Reserved Instance offerings for a given Region. | [operations-1.md](operations-1.md#describereservedinstanceofferings) |
| `DescribeReservedInstances` | Describes the Amazon OpenSearch Service instances that you have reserved in a given Region. | [operations-1.md](operations-1.md#describereservedinstances) |
| `DescribeVpcEndpoints` | Describes one or more Amazon OpenSearch Service-managed VPC endpoints. | [operations-1.md](operations-1.md#describevpcendpoints) |
| `DetachDataSource` | Removes a data source from an OpenSearch application. | [operations-1.md](operations-1.md#detachdatasource) |
| `DissociatePackage` | Removes a package from the specified Amazon OpenSearch Service domain. | [operations-1.md](operations-1.md#dissociatepackage) |
| `DissociatePackages` | Dissociates multiple packages from a domain simultaneously. | [operations-1.md](operations-1.md#dissociatepackages) |
| `FailoverReplication` | Promotes a secondary domain to primary without coordinating with the current primary. | [operations-1.md](operations-1.md#failoverreplication) |
| `GetApplication` | Retrieves the configuration and status of an existing OpenSearch application. | [operations-1.md](operations-1.md#getapplication) |
| `GetCapability` | Retrieves information about a registered capability for an OpenSearch UI application, including its configuration and ... | [operations-1.md](operations-1.md#getcapability) |
| `GetCompatibleVersions` | Returns a map of OpenSearch or Elasticsearch versions and the versions you can upgrade them to. | [operations-1.md](operations-1.md#getcompatibleversions) |
| `GetDataSource` | Retrieves information about a direct query data source. | [operations-1.md](operations-1.md#getdatasource) |
| `GetDefaultApplicationSetting` | Gets the ARN of the current default application. | [operations-1.md](operations-1.md#getdefaultapplicationsetting) |
| `GetDirectQueryDataSource` | Returns detailed configuration information for a specific direct query data source in Amazon OpenSearch Service. | [operations-1.md](operations-1.md#getdirectquerydatasource) |
| `GetDomainMaintenanceStatus` | The status of the maintenance action. | [operations-1.md](operations-1.md#getdomainmaintenancestatus) |
| `GetIndex` | Retrieves information about an OpenSearch index including its schema and semantic enrichment configuration. | [operations-1.md](operations-1.md#getindex) |
| `GetIngestionJob` | Returns information about an ingestion job, including its configuration, status, and processing state. | [operations-2.md](operations-2.md#getingestionjob) |
| `GetIngestionStream` | Returns information about an ingestion stream, including its configuration, status, and processing state. | [operations-2.md](operations-2.md#getingestionstream) |
| `GetMigration` | Retrieves the current status and progress of a migration job, including the number of exported and imported objects and ... | [operations-2.md](operations-2.md#getmigration) |
| `GetPackageVersionHistory` | Returns a list of Amazon OpenSearch Service package versions, along with their creation time, commit message, and ... | [operations-2.md](operations-2.md#getpackageversionhistory) |
| `GetUpgradeHistory` | Retrieves the complete history of the last 10 upgrades performed on an Amazon OpenSearch Service domain. | [operations-2.md](operations-2.md#getupgradehistory) |
| `GetUpgradeStatus` | Returns the most recent status of the last upgrade or upgrade eligibility check performed on an Amazon OpenSearch ... | [operations-2.md](operations-2.md#getupgradestatus) |
| `InsightFeedback` | Submits feedback for an existing insight in an Amazon OpenSearch Service domain. | [operations-2.md](operations-2.md#insightfeedback) |
| `ListApplications` | Lists all OpenSearch applications under your account. | [operations-2.md](operations-2.md#listapplications) |
| `ListDataSourceAttachments` | Returns a paginated list of all data source attachments for an OpenSearch application, including attachments in all ... | [operations-2.md](operations-2.md#listdatasourceattachments) |
| `ListDataSources` | Lists direct-query data sources for a specific domain. | [operations-2.md](operations-2.md#listdatasources) |
| `ListDirectQueryDataSources` | Lists an inventory of all the direct query data sources that you have configured within Amazon OpenSearch Service. | [operations-2.md](operations-2.md#listdirectquerydatasources) |
| `ListDomainMaintenances` | A list of maintenance actions for the domain. | [operations-2.md](operations-2.md#listdomainmaintenances) |
| `ListDomainNames` | Returns the names of all Amazon OpenSearch Service domains owned by the current user in the active Region. | [operations-2.md](operations-2.md#listdomainnames) |
| `ListDomainsForPackage` | Lists all Amazon OpenSearch Service domains associated with a given package. | [operations-2.md](operations-2.md#listdomainsforpackage) |
| `ListIngestionJobs` | Returns a list of ingestion jobs in a domain. | [operations-2.md](operations-2.md#listingestionjobs) |
| `ListIngestionStreams` | Returns a list of ingestion streams in a domain. | [operations-2.md](operations-2.md#listingestionstreams) |
| `ListInsights` | Lists insights for an Amazon OpenSearch Service domain or Amazon Web Services account. | [operations-2.md](operations-2.md#listinsights) |
| `ListInstanceTypeDetails` | Lists all instance types and available features for a given OpenSearch or Elasticsearch version. | [operations-2.md](operations-2.md#listinstancetypedetails) |
| `ListMigrations` | Lists migration jobs for an Amazon OpenSearch Service application. | [operations-2.md](operations-2.md#listmigrations) |
| `ListPackagesForDomain` | Lists all packages associated with an Amazon OpenSearch Service domain. | [operations-2.md](operations-2.md#listpackagesfordomain) |
| `ListScheduledActions` | Retrieves a list of configuration changes that are scheduled for a domain. | [operations-2.md](operations-2.md#listscheduledactions) |
| `ListTags` | Returns all resource tags for an Amazon OpenSearch Service domain, data source, or application. | [operations-2.md](operations-2.md#listtags) |
| `ListVersions` | Lists all versions of OpenSearch and Elasticsearch that Amazon OpenSearch Service supports. | [operations-2.md](operations-2.md#listversions) |
| `ListVpcEndpointAccess` | Retrieves information about each Amazon Web Services principal that is allowed to access a given Amazon OpenSearch ... | [operations-2.md](operations-2.md#listvpcendpointaccess) |
| `ListVpcEndpoints` | Retrieves all Amazon OpenSearch Service-managed VPC endpoints in the current Amazon Web Services account and Region. | [operations-2.md](operations-2.md#listvpcendpoints) |
| `ListVpcEndpointsForDomain` | Retrieves all Amazon OpenSearch Service-managed VPC endpoints associated with a particular domain. | [operations-2.md](operations-2.md#listvpcendpointsfordomain) |
| `PurchaseReservedInstanceOffering` | Allows you to purchase Amazon OpenSearch Service Reserved Instances. | [operations-2.md](operations-2.md#purchasereservedinstanceoffering) |
| `PutDefaultApplicationSetting` | Sets the default application to the application with the specified ARN. | [operations-2.md](operations-2.md#putdefaultapplicationsetting) |
| `RegisterCapability` | Registers a capability for an OpenSearch UI application. | [operations-2.md](operations-2.md#registercapability) |
| `RejectInboundConnection` | Allows the remote Amazon OpenSearch Service domain owner to reject an inbound cross-cluster connection request. | [operations-2.md](operations-2.md#rejectinboundconnection) |
| `RemoveReplicationPeer` | Stops replicating a domain to its peer. | [operations-2.md](operations-2.md#removereplicationpeer) |
| `RemoveTags` | Removes the specified set of tags from an Amazon OpenSearch Service domain, data source, or application. | [operations-2.md](operations-2.md#removetags) |
| `RevokeVpcEndpointAccess` | Revokes access to an Amazon OpenSearch Service domain that was provided through an interface VPC endpoint. | [operations-2.md](operations-2.md#revokevpcendpointaccess) |
| `RollbackServiceSoftwareUpdate` | Rolls back a service software update for a domain to the previous version. | [operations-2.md](operations-2.md#rollbackservicesoftwareupdate) |
| `StartDomainMaintenance` | Starts the node maintenance process on the data node. | [operations-2.md](operations-2.md#startdomainmaintenance) |
| `StartMigration` | Initiates a migration job to migrate saved objects from a data source to an Amazon OpenSearch Service application ... | [operations-2.md](operations-2.md#startmigration) |
| `StartServiceSoftwareUpdate` | Schedules a service software update for an Amazon OpenSearch Service domain. | [operations-2.md](operations-2.md#startservicesoftwareupdate) |
| `SwitchoverReplication` | Promotes a secondary domain to primary, coordinating with the current primary so that no writes are lost. | [operations-2.md](operations-2.md#switchoverreplication) |
| `UpdateApplication` | Updates the configuration and settings of an existing OpenSearch application. | [operations-2.md](operations-2.md#updateapplication) |
| `UpdateClone` | Manages a cloned blue/green upgrade that is in progress on a domain. | [operations-2.md](operations-2.md#updateclone) |
| `UpdateDataSource` | Updates a direct-query data source. | [operations-2.md](operations-2.md#updatedatasource) |
| `UpdateDirectQueryDataSource` | Updates the configuration or properties of an existing direct query data source in Amazon OpenSearch Service. | [operations-2.md](operations-2.md#updatedirectquerydatasource) |
| `UpdateDomainConfig` | Modifies the cluster configuration of the specified Amazon OpenSearch Service domain. | [operations-2.md](operations-2.md#updatedomainconfig) |
| `UpdateIndex` | Updates an existing OpenSearch index schema and semantic enrichment configuration. | [operations-2.md](operations-2.md#updateindex) |
| `UpdatePackage` | Updates a package for use with Amazon OpenSearch Service domains. | [operations-2.md](operations-2.md#updatepackage) |
| `UpdatePackageScope` | Updates the scope of a package. | [operations-2.md](operations-2.md#updatepackagescope) |
| `UpdateScheduledAction` | Reschedules a planned domain configuration change for a later time. | [operations-2.md](operations-2.md#updatescheduledaction) |
| `UpdateVpcEndpoint` | Modifies an Amazon OpenSearch Service-managed interface VPC endpoint. | [operations-2.md](operations-2.md#updatevpcendpoint) |
| `UpgradeDomain` | Allows you to either upgrade your Amazon OpenSearch Service domain or perform an upgrade eligibility check to a ... | [operations-2.md](operations-2.md#upgradedomain) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `opensearch`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `opensearch`. | [shapes-2.md](shapes-2.md) |
| Data types (shapes-3) | Structures, unions, enums and errors referenced by the operations of `opensearch`. | [shapes-3.md](shapes-3.md) |
