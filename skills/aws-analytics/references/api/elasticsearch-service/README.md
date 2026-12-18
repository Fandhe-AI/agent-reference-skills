# Amazon Elasticsearch Service API (elasticsearch-service)

| Name | Description | Path |
|---|---|---|
| `AcceptInboundCrossClusterSearchConnection` | Allows the destination domain owner to accept an inbound cross-cluster search connection request. | [operations-1.md](operations-1.md#acceptinboundcrossclustersearchconnection) |
| `AddTags` | Attaches tags to an existing Elasticsearch domain. | [operations-1.md](operations-1.md#addtags) |
| `AssociatePackage` | Associates a package with an Amazon ES domain. | [operations-1.md](operations-1.md#associatepackage) |
| `AuthorizeVpcEndpointAccess` | Provides access to an Amazon OpenSearch Service domain through the use of an interface VPC endpoint. | [operations-1.md](operations-1.md#authorizevpcendpointaccess) |
| `CancelDomainConfigChange` | Cancels a pending configuration change on an Amazon OpenSearch Service domain. | [operations-1.md](operations-1.md#canceldomainconfigchange) |
| `CancelElasticsearchServiceSoftwareUpdate` | Cancels a scheduled service software update for an Amazon ES domain. | [operations-1.md](operations-1.md#cancelelasticsearchservicesoftwareupdate) |
| `CreateElasticsearchDomain` | Creates a new Elasticsearch domain. | [operations-1.md](operations-1.md#createelasticsearchdomain) |
| `CreateOutboundCrossClusterSearchConnection` | Creates a new cross-cluster search connection from a source domain to a destination domain. | [operations-1.md](operations-1.md#createoutboundcrossclustersearchconnection) |
| `CreatePackage` | Create a package for use with Amazon ES domains. | [operations-1.md](operations-1.md#createpackage) |
| `CreateVpcEndpoint` | Creates an Amazon OpenSearch Service-managed VPC endpoint. | [operations-1.md](operations-1.md#createvpcendpoint) |
| `DeleteElasticsearchDomain` | Permanently deletes the specified Elasticsearch domain and all of its data. | [operations-1.md](operations-1.md#deleteelasticsearchdomain) |
| `DeleteElasticsearchServiceRole` | Deletes the service-linked role that Elasticsearch Service uses to manage and maintain VPC domains. | [operations-1.md](operations-1.md#deleteelasticsearchservicerole) |
| `DeleteInboundCrossClusterSearchConnection` | Allows the destination domain owner to delete an existing inbound cross-cluster search connection. | [operations-1.md](operations-1.md#deleteinboundcrossclustersearchconnection) |
| `DeleteOutboundCrossClusterSearchConnection` | Allows the source domain owner to delete an existing outbound cross-cluster search connection. | [operations-1.md](operations-1.md#deleteoutboundcrossclustersearchconnection) |
| `DeletePackage` | Delete the package. | [operations-1.md](operations-1.md#deletepackage) |
| `DeleteVpcEndpoint` | Deletes an Amazon OpenSearch Service-managed interface VPC endpoint. | [operations-1.md](operations-1.md#deletevpcendpoint) |
| `DescribeDomainAutoTunes` | Provides scheduled Auto-Tune action details for the Elasticsearch domain, such as Auto-Tune action type, description, ... | [operations-1.md](operations-1.md#describedomainautotunes) |
| `DescribeDomainChangeProgress` | Returns information about the current blue/green deployment happening on a domain, including a change ID, status, and ... | [operations-1.md](operations-1.md#describedomainchangeprogress) |
| `DescribeElasticsearchDomain` | Returns domain configuration information about the specified Elasticsearch domain, including the domain ID, domain ... | [operations-1.md](operations-1.md#describeelasticsearchdomain) |
| `DescribeElasticsearchDomainConfig` | Provides cluster configuration information about the specified Elasticsearch domain, such as the state, creation date, ... | [operations-1.md](operations-1.md#describeelasticsearchdomainconfig) |
| `DescribeElasticsearchDomains` | Returns domain configuration information about the specified Elasticsearch domains, including the domain ID, domain ... | [operations-1.md](operations-1.md#describeelasticsearchdomains) |
| `DescribeElasticsearchInstanceTypeLimits` | Describe Elasticsearch Limits for a given InstanceType and ElasticsearchVersion. | [operations-1.md](operations-1.md#describeelasticsearchinstancetypelimits) |
| `DescribeInboundCrossClusterSearchConnections` | Lists all the inbound cross-cluster search connections for a destination domain. | [operations-1.md](operations-1.md#describeinboundcrossclustersearchconnections) |
| `DescribeOutboundCrossClusterSearchConnections` | Lists all the outbound cross-cluster search connections for a source domain. | [operations-1.md](operations-1.md#describeoutboundcrossclustersearchconnections) |
| `DescribePackages` | Describes all packages available to Amazon ES. | [operations-1.md](operations-1.md#describepackages) |
| `DescribeReservedElasticsearchInstanceOfferings` | Lists available reserved Elasticsearch instance offerings. | [operations-1.md](operations-1.md#describereservedelasticsearchinstanceofferings) |
| `DescribeReservedElasticsearchInstances` | Returns information about reserved Elasticsearch instances for this account. | [operations-1.md](operations-1.md#describereservedelasticsearchinstances) |
| `DescribeVpcEndpoints` | Describes one or more Amazon OpenSearch Service-managed VPC endpoints. | [operations-1.md](operations-1.md#describevpcendpoints) |
| `DissociatePackage` | Dissociates a package from the Amazon ES domain. | [operations-1.md](operations-1.md#dissociatepackage) |
| `GetCompatibleElasticsearchVersions` | Returns a list of upgrade compatible Elastisearch versions. | [operations-1.md](operations-1.md#getcompatibleelasticsearchversions) |
| `GetPackageVersionHistory` | Returns a list of versions of the package, along with their creation time and commit message. | [operations-1.md](operations-1.md#getpackageversionhistory) |
| `GetUpgradeHistory` | Retrieves the complete history of the last 10 upgrades that were performed on the domain. | [operations-1.md](operations-1.md#getupgradehistory) |
| `GetUpgradeStatus` | Retrieves the latest status of the last upgrade or upgrade eligibility check that was performed on the domain. | [operations-1.md](operations-1.md#getupgradestatus) |
| `ListDomainNames` | Returns the name of all Elasticsearch domains owned by the current user's account. | [operations-1.md](operations-1.md#listdomainnames) |
| `ListDomainsForPackage` | Lists all Amazon ES domains associated with the package. | [operations-1.md](operations-1.md#listdomainsforpackage) |
| `ListElasticsearchInstanceTypes` | List all Elasticsearch instance types that are supported for given ElasticsearchVersion | [operations-1.md](operations-1.md#listelasticsearchinstancetypes) |
| `ListElasticsearchVersions` | List all supported Elasticsearch versions | [operations-1.md](operations-1.md#listelasticsearchversions) |
| `ListPackagesForDomain` | Lists all packages associated with the Amazon ES domain. | [operations-1.md](operations-1.md#listpackagesfordomain) |
| `ListTags` | Returns all tags for the given Elasticsearch domain. | [operations-1.md](operations-1.md#listtags) |
| `ListVpcEndpointAccess` | Retrieves information about each principal that is allowed to access a given Amazon OpenSearch Service domain through ... | [operations-1.md](operations-1.md#listvpcendpointaccess) |
| `ListVpcEndpoints` | Retrieves all Amazon OpenSearch Service-managed VPC endpoints in the current account and Region. | [operations-1.md](operations-1.md#listvpcendpoints) |
| `ListVpcEndpointsForDomain` | Retrieves all Amazon OpenSearch Service-managed VPC endpoints associated with a particular domain. | [operations-1.md](operations-1.md#listvpcendpointsfordomain) |
| `PurchaseReservedElasticsearchInstanceOffering` | Allows you to purchase reserved Elasticsearch instances. | [operations-1.md](operations-1.md#purchasereservedelasticsearchinstanceoffering) |
| `RejectInboundCrossClusterSearchConnection` | Allows the destination domain owner to reject an inbound cross-cluster search connection request. | [operations-1.md](operations-1.md#rejectinboundcrossclustersearchconnection) |
| `RemoveTags` | Removes the specified set of tags from the specified Elasticsearch domain. | [operations-1.md](operations-1.md#removetags) |
| `RevokeVpcEndpointAccess` | Revokes access to an Amazon OpenSearch Service domain that was provided through an interface VPC endpoint. | [operations-1.md](operations-1.md#revokevpcendpointaccess) |
| `StartElasticsearchServiceSoftwareUpdate` | Schedules a service software update for an Amazon ES domain. | [operations-1.md](operations-1.md#startelasticsearchservicesoftwareupdate) |
| `UpdateClone` | Manages a cloned blue/green upgrade that is in progress on a domain. | [operations-1.md](operations-1.md#updateclone) |
| `UpdateElasticsearchDomainConfig` | Modifies the cluster configuration of the specified Elasticsearch domain, setting as setting the instance type and the ... | [operations-1.md](operations-1.md#updateelasticsearchdomainconfig) |
| `UpdatePackage` | Updates a package for use with Amazon ES domains. | [operations-1.md](operations-1.md#updatepackage) |
| `UpdateVpcEndpoint` | Modifies an Amazon OpenSearch Service-managed interface VPC endpoint. | [operations-1.md](operations-1.md#updatevpcendpoint) |
| `UpgradeElasticsearchDomain` | Allows you to either upgrade your domain or perform an Upgrade eligibility check to a compatible Elasticsearch version. | [operations-1.md](operations-1.md#upgradeelasticsearchdomain) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `elasticsearch-service`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `elasticsearch-service`. | [shapes-2.md](shapes-2.md) |
