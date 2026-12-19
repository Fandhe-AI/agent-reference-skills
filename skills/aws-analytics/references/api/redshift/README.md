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
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `redshift`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `redshift`. | [shapes-2.md](shapes-2.md) |
| Data types (shapes-3) | Structures, unions, enums and errors referenced by the operations of `redshift`. | [shapes-3.md](shapes-3.md) |
