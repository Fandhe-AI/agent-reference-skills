# Amazon Redshift API (redshift)

| Name | Description | Path |
|---|---|---|
| `AcceptReservedNodeExchange` | Exchanges a DC1 Reserved Node for a DC2 Reserved Node with no changes to the configuration (term, payment type, or ... | [operations-1.md](operations-1.md#acceptreservednodeexchange) |
| `AddPartner` | Adds a partner integration to a cluster. | [operations-1.md](operations-1.md#addpartner) |
| `AssociateDataShareConsumer` | From a datashare consumer account, associates a datashare with the account (AssociateEntireAccount) or the specified ... | [operations-1.md](operations-1.md#associatedatashareconsumer) |
| `AuthorizeClusterSecurityGroupIngress` | Adds an inbound (ingress) rule to an Amazon Redshift security group. | [operations-1.md](operations-1.md#authorizeclustersecuritygroupingress) |
| `AuthorizeDataShare` | From a data producer account, authorizes the sharing of a datashare with one or more consumer accounts or managing ... | [operations-1.md](operations-1.md#authorizedatashare) |
| `AuthorizeEndpointAccess` | Grants access to a cluster. | [operations-1.md](operations-1.md#authorizeendpointaccess) |
| `AuthorizeSnapshotAccess` | Authorizes the specified Amazon Web Services account to restore the specified snapshot. | [operations-1.md](operations-1.md#authorizesnapshotaccess) |
| `BatchDeleteClusterSnapshots` | Deletes a set of cluster snapshots. | [operations-1.md](operations-1.md#batchdeleteclustersnapshots) |
| `BatchModifyClusterSnapshots` | Modifies the settings for a set of cluster snapshots. | [operations-1.md](operations-1.md#batchmodifyclustersnapshots) |
| `CancelResize` | Cancels a resize operation for a cluster. | [operations-1.md](operations-1.md#cancelresize) |
| `CopyClusterSnapshot` | Copies the specified automated cluster snapshot to a new manual cluster snapshot. | [operations-1.md](operations-1.md#copyclustersnapshot) |
| `CreateAuthenticationProfile` | Creates an authentication profile with the specified parameters. | [operations-1.md](operations-1.md#createauthenticationprofile) |
| `CreateCluster` | Creates a new cluster with the specified parameters. | [operations-1.md](operations-1.md#createcluster) |
| `CreateClusterParameterGroup` | Creates an Amazon Redshift parameter group. | [operations-1.md](operations-1.md#createclusterparametergroup) |
| `CreateClusterSecurityGroup` | Creates a new Amazon Redshift security group. | [operations-1.md](operations-1.md#createclustersecuritygroup) |
| `CreateClusterSnapshot` | Creates a manual snapshot of the specified cluster. | [operations-1.md](operations-1.md#createclustersnapshot) |
| `CreateClusterSubnetGroup` | Creates a new Amazon Redshift subnet group. | [operations-1.md](operations-1.md#createclustersubnetgroup) |
| `CreateCustomDomainAssociation` | Used to create a custom domain name for a cluster. | [operations-1.md](operations-1.md#createcustomdomainassociation) |
| `CreateEndpointAccess` | Creates a Redshift-managed VPC endpoint. | [operations-1.md](operations-1.md#createendpointaccess) |
| `CreateEventSubscription` | Creates an Amazon Redshift event notification subscription. | [operations-1.md](operations-1.md#createeventsubscription) |
| `CreateHsmClientCertificate` | Creates an HSM client certificate that an Amazon Redshift cluster will use to connect to the client's HSM in order to ... | [operations-1.md](operations-1.md#createhsmclientcertificate) |
| `CreateHsmConfiguration` | Creates an HSM configuration that contains the information required by an Amazon Redshift cluster to store and use ... | [operations-1.md](operations-1.md#createhsmconfiguration) |
| `CreateIntegration` | Creates a zero-ETL integration or S3 event integration with Amazon Redshift. | [operations-1.md](operations-1.md#createintegration) |
| `CreateQev2IdcApplication` | Creates an Amazon Redshift Query Editor (QEV2) IAM Identity Center application. | [operations-1.md](operations-1.md#createqev2idcapplication) |
| `CreateRedshiftIdcApplication` | Creates an Amazon Redshift application for use with IAM Identity Center. | [operations-1.md](operations-1.md#createredshiftidcapplication) |
| `CreateScheduledAction` | Creates a scheduled action. | [operations-1.md](operations-1.md#createscheduledaction) |
| `CreateSnapshotCopyGrant` | Creates a snapshot copy grant that permits Amazon Redshift to use an encrypted symmetric key from Key Management ... | [operations-1.md](operations-1.md#createsnapshotcopygrant) |
| `CreateSnapshotSchedule` | Create a snapshot schedule that can be associated to a cluster and which overrides the default system backup schedule. | [operations-1.md](operations-1.md#createsnapshotschedule) |
| `CreateTags` | Adds tags to a cluster. | [operations-1.md](operations-1.md#createtags) |
| `CreateUsageLimit` | Creates a usage limit for a specified Amazon Redshift feature on a cluster. | [operations-1.md](operations-1.md#createusagelimit) |
| `DeauthorizeDataShare` | From a datashare producer account, removes authorization from the specified datashare. | [operations-1.md](operations-1.md#deauthorizedatashare) |
| `DeleteAuthenticationProfile` | Deletes an authentication profile. | [operations-1.md](operations-1.md#deleteauthenticationprofile) |
| `DeleteCluster` | Deletes a previously provisioned cluster without its final snapshot being created. | [operations-1.md](operations-1.md#deletecluster) |
| `DeleteClusterParameterGroup` | Deletes a specified Amazon Redshift parameter group. | [operations-1.md](operations-1.md#deleteclusterparametergroup) |
| `DeleteClusterSecurityGroup` | Deletes an Amazon Redshift security group. | [operations-1.md](operations-1.md#deleteclustersecuritygroup) |
| `DeleteClusterSnapshot` | Deletes the specified manual snapshot. | [operations-1.md](operations-1.md#deleteclustersnapshot) |
| `DeleteClusterSubnetGroup` | Deletes the specified cluster subnet group. | [operations-1.md](operations-1.md#deleteclustersubnetgroup) |
| `DeleteCustomDomainAssociation` | Contains information about deleting a custom domain association for a cluster. | [operations-1.md](operations-1.md#deletecustomdomainassociation) |
| `DeleteEndpointAccess` | Deletes a Redshift-managed VPC endpoint. | [operations-1.md](operations-1.md#deleteendpointaccess) |
| `DeleteEventSubscription` | Deletes an Amazon Redshift event notification subscription. | [operations-1.md](operations-1.md#deleteeventsubscription) |
| `DeleteHsmClientCertificate` | Deletes the specified HSM client certificate. | [operations-1.md](operations-1.md#deletehsmclientcertificate) |
| `DeleteHsmConfiguration` | Deletes the specified Amazon Redshift HSM configuration. | [operations-1.md](operations-1.md#deletehsmconfiguration) |
| `DeleteIntegration` | Deletes a zero-ETL integration or S3 event integration with Amazon Redshift. | [operations-1.md](operations-1.md#deleteintegration) |
| `DeletePartner` | Deletes a partner integration from a cluster. | [operations-1.md](operations-1.md#deletepartner) |
| `DeleteQev2IdcApplication` | Deletes an Amazon Redshift Query Editor (QEV2) IAM Identity Center application. | [operations-1.md](operations-1.md#deleteqev2idcapplication) |
| `DeleteRedshiftIdcApplication` | Deletes an Amazon Redshift IAM Identity Center application. | [operations-1.md](operations-1.md#deleteredshiftidcapplication) |
| `DeleteResourcePolicy` | Deletes the resource policy for a specified resource. | [operations-1.md](operations-1.md#deleteresourcepolicy) |
| `DeleteScheduledAction` | Deletes a scheduled action. | [operations-1.md](operations-1.md#deletescheduledaction) |
| `DeleteSnapshotCopyGrant` | Deletes the specified snapshot copy grant. | [operations-1.md](operations-1.md#deletesnapshotcopygrant) |
| `DeleteSnapshotSchedule` | Deletes a snapshot schedule. | [operations-1.md](operations-1.md#deletesnapshotschedule) |
| `DeleteTags` | Deletes tags from a resource. | [operations-1.md](operations-1.md#deletetags) |
| `DeleteUsageLimit` | Deletes a usage limit from a cluster. | [operations-1.md](operations-1.md#deleteusagelimit) |
| `DeregisterNamespace` | Deregisters a cluster or serverless namespace from the Amazon Web Services Glue Data Catalog. | [operations-1.md](operations-1.md#deregisternamespace) |
| `DescribeAccountAttributes` | Returns the attributes and account-level settings of your Amazon Redshift account, grouped by functional area. | [operations-1.md](operations-1.md#describeaccountattributes) |
| `DescribeAuthenticationProfiles` | Describes an authentication profile. | [operations-1.md](operations-1.md#describeauthenticationprofiles) |
| `DescribeClusterDbRevisions` | Returns an array of `ClusterDbRevision` objects. | [operations-1.md](operations-1.md#describeclusterdbrevisions) |
| `DescribeClusterParameterGroups` | Returns a list of Amazon Redshift parameter groups, including parameter groups you created and the default parameter ... | [operations-1.md](operations-1.md#describeclusterparametergroups) |
| `DescribeClusterParameters` | Returns a detailed list of parameters contained within the specified Amazon Redshift parameter group. | [operations-2.md](operations-2.md#describeclusterparameters) |
| `DescribeClusterSecurityGroups` | Returns information about Amazon Redshift security groups. | [operations-2.md](operations-2.md#describeclustersecuritygroups) |
| `DescribeClusterSnapshots` | Returns one or more snapshot objects, which contain metadata about your cluster snapshots. | [operations-2.md](operations-2.md#describeclustersnapshots) |
| `DescribeClusterSubnetGroups` | Returns one or more cluster subnet group objects, which contain metadata about your cluster subnet groups. | [operations-2.md](operations-2.md#describeclustersubnetgroups) |
| `DescribeClusterTracks` | Returns a list of all the available maintenance tracks. | [operations-2.md](operations-2.md#describeclustertracks) |
| `DescribeClusterVersions` | Returns descriptions of the available Amazon Redshift cluster versions. | [operations-2.md](operations-2.md#describeclusterversions) |
| `DescribeClusters` | Returns properties of provisioned clusters including general cluster properties, cluster database properties, ... | [operations-2.md](operations-2.md#describeclusters) |
| `DescribeCustomDomainAssociations` | Contains information about custom domain associations for a cluster. | [operations-2.md](operations-2.md#describecustomdomainassociations) |
| `DescribeDataShares` | Shows the status of any inbound or outbound datashares available in the specified account. | [operations-2.md](operations-2.md#describedatashares) |
| `DescribeDataSharesForConsumer` | Returns a list of datashares where the account identifier being called is a consumer account identifier. | [operations-2.md](operations-2.md#describedatasharesforconsumer) |
| `DescribeDataSharesForProducer` | Returns a list of datashares when the account identifier being called is a producer account identifier. | [operations-2.md](operations-2.md#describedatasharesforproducer) |
| `DescribeDefaultClusterParameters` | Returns a list of parameter settings for the specified parameter group family. | [operations-2.md](operations-2.md#describedefaultclusterparameters) |
| `DescribeEndpointAccess` | Describes a Redshift-managed VPC endpoint. | [operations-2.md](operations-2.md#describeendpointaccess) |
| `DescribeEndpointAuthorization` | Describes an endpoint authorization. | [operations-2.md](operations-2.md#describeendpointauthorization) |
| `DescribeEventCategories` | Displays a list of event categories for all event source types, or for a specified source type. | [operations-2.md](operations-2.md#describeeventcategories) |
| `DescribeEventSubscriptions` | Lists descriptions of all the Amazon Redshift event notification subscriptions for a customer account. | [operations-2.md](operations-2.md#describeeventsubscriptions) |
| `DescribeEvents` | Returns events related to clusters, security groups, snapshots, and parameter groups for the past 14 days. | [operations-2.md](operations-2.md#describeevents) |
| `DescribeHsmClientCertificates` | Returns information about the specified HSM client certificate. | [operations-2.md](operations-2.md#describehsmclientcertificates) |
| `DescribeHsmConfigurations` | Returns information about the specified Amazon Redshift HSM configuration. | [operations-2.md](operations-2.md#describehsmconfigurations) |
| `DescribeInboundIntegrations` | Returns a list of inbound integrations. | [operations-2.md](operations-2.md#describeinboundintegrations) |
| `DescribeIntegrations` | Describes one or more zero-ETL or S3 event integrations with Amazon Redshift. | [operations-2.md](operations-2.md#describeintegrations) |
| `DescribeLoggingStatus` | Describes whether information, such as queries and connection attempts, is being logged for the specified Amazon ... | [operations-2.md](operations-2.md#describeloggingstatus) |
| `DescribeNodeConfigurationOptions` | Returns properties of possible node configurations such as node type, number of nodes, and disk usage for the specified ... | [operations-2.md](operations-2.md#describenodeconfigurationoptions) |
| `DescribeOrderableClusterOptions` | Returns a list of orderable cluster options. | [operations-2.md](operations-2.md#describeorderableclusteroptions) |
| `DescribePartners` | Returns information about the partner integrations defined for a cluster. | [operations-2.md](operations-2.md#describepartners) |
| `DescribeQev2IdcApplications` | Lists the Amazon Redshift Query Editor (QEV2) IAM Identity Center applications. | [operations-2.md](operations-2.md#describeqev2idcapplications) |
| `DescribeRedshiftIdcApplications` | Lists the Amazon Redshift IAM Identity Center applications. | [operations-2.md](operations-2.md#describeredshiftidcapplications) |
| `DescribeReservedNodeExchangeStatus` | Returns exchange status details and associated metadata for a reserved-node exchange. | [operations-2.md](operations-2.md#describereservednodeexchangestatus) |
| `DescribeReservedNodeOfferings` | Returns a list of the available reserved node offerings by Amazon Redshift with their descriptions including the node ... | [operations-2.md](operations-2.md#describereservednodeofferings) |
| `DescribeReservedNodes` | Returns the descriptions of the reserved nodes. | [operations-2.md](operations-2.md#describereservednodes) |
| `DescribeResize` | Returns information about the last resize operation for the specified cluster. | [operations-2.md](operations-2.md#describeresize) |
| `DescribeScheduledActions` | Describes properties of scheduled actions. | [operations-2.md](operations-2.md#describescheduledactions) |
| `DescribeSnapshotCopyGrants` | Returns a list of snapshot copy grants owned by the Amazon Web Services account in the destination region. | [operations-2.md](operations-2.md#describesnapshotcopygrants) |
| `DescribeSnapshotSchedules` | Returns a list of snapshot schedules. | [operations-2.md](operations-2.md#describesnapshotschedules) |
| `DescribeStorage` | Returns account level backups storage size and provisional storage. | [operations-2.md](operations-2.md#describestorage) |
| `DescribeTableRestoreStatus` | Lists the status of one or more table restore requests made using the RestoreTableFromClusterSnapshot API action. | [operations-2.md](operations-2.md#describetablerestorestatus) |
| `DescribeTags` | Returns a list of tags. | [operations-2.md](operations-2.md#describetags) |
| `DescribeUsageLimits` | Shows usage limits on a cluster. | [operations-2.md](operations-2.md#describeusagelimits) |
| `DisableLogging` | Stops logging information, such as queries and connection attempts, for the specified Amazon Redshift cluster. | [operations-2.md](operations-2.md#disablelogging) |
| `DisableSnapshotCopy` | Disables the automatic copying of snapshots from one region to another region for a specified cluster. | [operations-2.md](operations-2.md#disablesnapshotcopy) |
| `DisassociateDataShareConsumer` | From a datashare consumer account, remove association for the specified datashare. | [operations-2.md](operations-2.md#disassociatedatashareconsumer) |
| `EnableLogging` | Starts logging information, such as queries and connection attempts, for the specified Amazon Redshift cluster. | [operations-2.md](operations-2.md#enablelogging) |
| `EnableSnapshotCopy` | Enables the automatic copy of snapshots from one region to another region for a specified cluster. | [operations-2.md](operations-2.md#enablesnapshotcopy) |
| `FailoverPrimaryCompute` | Fails over the primary compute unit of the specified Multi-AZ cluster to another Availability Zone. | [operations-2.md](operations-2.md#failoverprimarycompute) |
| `GetClusterCredentials` | Returns a database user name and temporary password with temporary authorization to log on to an Amazon Redshift ... | [operations-2.md](operations-2.md#getclustercredentials) |
| `GetClusterCredentialsWithIAM` | Returns a database user name and temporary password with temporary authorization to log in to an Amazon Redshift ... | [operations-2.md](operations-2.md#getclustercredentialswithiam) |
| `GetIdentityCenterAuthToken` | Generates an encrypted authentication token that propagates the caller's Amazon Web Services IAM Identity Center ... | [operations-2.md](operations-2.md#getidentitycenterauthtoken) |
| `GetReservedNodeExchangeConfigurationOptions` | Gets the configuration options for the reserved-node exchange. | [operations-2.md](operations-2.md#getreservednodeexchangeconfigurationoptions) |
| `GetReservedNodeExchangeOfferings` | Returns an array of DC2 ReservedNodeOfferings that matches the payment type, term, and usage price of the given DC1 ... | [operations-2.md](operations-2.md#getreservednodeexchangeofferings) |
| `GetResourcePolicy` | Get the resource policy for a specified resource. | [operations-2.md](operations-2.md#getresourcepolicy) |
| `ListRecommendations` | List the Amazon Redshift Advisor recommendations for one or multiple Amazon Redshift clusters in an Amazon Web Services ... | [operations-2.md](operations-2.md#listrecommendations) |
| `ModifyAccountAttributes` | Modifies the account-level settings for Amazon Redshift in the current Amazon Web Services Region. | [operations-2.md](operations-2.md#modifyaccountattributes) |
| `ModifyAquaConfiguration` | This operation is retired. | [operations-2.md](operations-2.md#modifyaquaconfiguration) |
| `ModifyAuthenticationProfile` | Modifies an authentication profile. | [operations-2.md](operations-2.md#modifyauthenticationprofile) |
| `ModifyCluster` | Modifies the settings for a cluster. | [operations-3.md](operations-3.md#modifycluster) |
| `ModifyClusterDbRevision` | Modifies the database revision of a cluster. | [operations-3.md](operations-3.md#modifyclusterdbrevision) |
| `ModifyClusterIamRoles` | Modifies the list of Identity and Access Management (IAM) roles that can be used by the cluster to access other Amazon ... | [operations-3.md](operations-3.md#modifyclusteriamroles) |
| `ModifyClusterMaintenance` | Modifies the maintenance settings of a cluster. | [operations-3.md](operations-3.md#modifyclustermaintenance) |
| `ModifyClusterParameterGroup` | Modifies the parameters of a parameter group. | [operations-3.md](operations-3.md#modifyclusterparametergroup) |
| `ModifyClusterSnapshot` | Modifies the settings for a snapshot. | [operations-3.md](operations-3.md#modifyclustersnapshot) |
| `ModifyClusterSnapshotSchedule` | Modifies a snapshot schedule for a cluster. | [operations-3.md](operations-3.md#modifyclustersnapshotschedule) |
| `ModifyClusterSubnetGroup` | Modifies a cluster subnet group to include the specified list of VPC subnets. | [operations-3.md](operations-3.md#modifyclustersubnetgroup) |
| `ModifyCustomDomainAssociation` | Contains information for changing a custom domain association. | [operations-3.md](operations-3.md#modifycustomdomainassociation) |
| `ModifyEndpointAccess` | Modifies a Redshift-managed VPC endpoint. | [operations-3.md](operations-3.md#modifyendpointaccess) |
| `ModifyEventSubscription` | Modifies an existing Amazon Redshift event notification subscription. | [operations-3.md](operations-3.md#modifyeventsubscription) |
| `ModifyIntegration` | Modifies a zero-ETL integration or S3 event integration with Amazon Redshift. | [operations-3.md](operations-3.md#modifyintegration) |
| `ModifyLakehouseConfiguration` | Modifies the lakehouse configuration for a cluster. | [operations-3.md](operations-3.md#modifylakehouseconfiguration) |
| `ModifyQev2IdcApplication` | Modifies an Amazon Redshift Query Editor (QEV2) IAM Identity Center application. | [operations-3.md](operations-3.md#modifyqev2idcapplication) |
| `ModifyRedshiftIdcApplication` | Changes an existing Amazon Redshift IAM Identity Center application. | [operations-3.md](operations-3.md#modifyredshiftidcapplication) |
| `ModifyScheduledAction` | Modifies a scheduled action. | [operations-3.md](operations-3.md#modifyscheduledaction) |
| `ModifySnapshotCopyRetentionPeriod` | Modifies the number of days to retain snapshots in the destination Amazon Web Services Region after they are copied ... | [operations-3.md](operations-3.md#modifysnapshotcopyretentionperiod) |
| `ModifySnapshotSchedule` | Modifies a snapshot schedule. | [operations-3.md](operations-3.md#modifysnapshotschedule) |
| `ModifyUsageLimit` | Modifies a usage limit in a cluster. | [operations-3.md](operations-3.md#modifyusagelimit) |
| `PauseCluster` | Pauses a cluster. | [operations-3.md](operations-3.md#pausecluster) |
| `PurchaseReservedNodeOffering` | Allows you to purchase reserved nodes. | [operations-3.md](operations-3.md#purchasereservednodeoffering) |
| `PutResourcePolicy` | Updates the resource policy for a specified resource. | [operations-3.md](operations-3.md#putresourcepolicy) |
| `RebootCluster` | Reboots a cluster. | [operations-3.md](operations-3.md#rebootcluster) |
| `RegisterNamespace` | Registers a cluster or serverless namespace to the Amazon Web Services Glue Data Catalog. | [operations-3.md](operations-3.md#registernamespace) |
| `RejectDataShare` | From a datashare consumer account, rejects the specified datashare. | [operations-3.md](operations-3.md#rejectdatashare) |
| `ResetClusterParameterGroup` | Sets one or more parameters of the specified parameter group to their default values and sets the source values of the ... | [operations-3.md](operations-3.md#resetclusterparametergroup) |
| `ResizeCluster` | Changes the size of the cluster. | [operations-3.md](operations-3.md#resizecluster) |
| `RestoreFromClusterSnapshot` | Creates a new cluster from a snapshot. | [operations-3.md](operations-3.md#restorefromclustersnapshot) |
| `RestoreTableFromClusterSnapshot` | Creates a new table from a table in an Amazon Redshift cluster snapshot. | [operations-3.md](operations-3.md#restoretablefromclustersnapshot) |
| `ResumeCluster` | Resumes a paused cluster. | [operations-3.md](operations-3.md#resumecluster) |
| `RevokeClusterSecurityGroupIngress` | Revokes an ingress rule in an Amazon Redshift security group for a previously authorized IP range or Amazon EC2 ... | [operations-3.md](operations-3.md#revokeclustersecuritygroupingress) |
| `RevokeEndpointAccess` | Revokes access to a cluster. | [operations-3.md](operations-3.md#revokeendpointaccess) |
| `RevokeSnapshotAccess` | Removes the ability of the specified Amazon Web Services account to restore the specified snapshot. | [operations-3.md](operations-3.md#revokesnapshotaccess) |
| `RotateEncryptionKey` | Rotates the encryption keys for a cluster. | [operations-3.md](operations-3.md#rotateencryptionkey) |
| `UpdatePartnerStatus` | Updates the status of a partner integration. | [operations-3.md](operations-3.md#updatepartnerstatus) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `redshift`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `redshift`. | [shapes-2.md](shapes-2.md) |
| Data types (shapes-3) | Structures, unions, enums and errors referenced by the operations of `redshift`. | [shapes-3.md](shapes-3.md) |
