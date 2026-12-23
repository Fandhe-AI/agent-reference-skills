# Amazon Relational Database Service API (rds)

| Name | Description | Path |
|---|---|---|
| `AddDBClusterToDBClusterGroup` | Adds an Aurora DB cluster to a DB cluster group. | [operations-8.md](operations-8.md#adddbclustertodbclustergroup) |
| `AddRoleToDBCluster` | Associates an Identity and Access Management (IAM) role with a DB cluster. | [operations-1.md](operations-1.md#addroletodbcluster) |
| `AddRoleToDBInstance` | Associates an Amazon Web Services Identity and Access Management (IAM) role with a DB instance. | [operations-1.md](operations-1.md#addroletodbinstance) |
| `AddSourceIdentifierToSubscription` | Adds a source identifier to an existing RDS event notification subscription. | [operations-1.md](operations-1.md#addsourceidentifiertosubscription) |
| `AddTagsToResource` | Adds metadata tags to an Amazon RDS resource. | [operations-1.md](operations-1.md#addtagstoresource) |
| `ApplyPendingMaintenanceAction` | Applies a pending maintenance action to a resource (for example, to a DB instance). | [operations-1.md](operations-1.md#applypendingmaintenanceaction) |
| `AuthorizeDBSecurityGroupIngress` | Enables ingress to a DBSecurityGroup using one of two forms of authorization. | [operations-1.md](operations-1.md#authorizedbsecuritygroupingress) |
| `BacktrackDBCluster` | Backtracks a DB cluster to a specific time, without creating a new DB cluster. | [operations-1.md](operations-1.md#backtrackdbcluster) |
| `CancelDBCapacityReservation` | Cancels a DB capacity reservation. | [operations-1.md](operations-1.md#canceldbcapacityreservation) |
| `CancelExportTask` | Cancels an export task in progress that is exporting a snapshot or cluster to Amazon S3. | [operations-1.md](operations-1.md#cancelexporttask) |
| `CopyDBClusterParameterGroup` | Copies the specified DB cluster parameter group. | [operations-1.md](operations-1.md#copydbclusterparametergroup) |
| `CopyDBClusterSnapshot` | Copies a snapshot of a DB cluster. | [operations-1.md](operations-1.md#copydbclustersnapshot) |
| `CopyDBParameterGroup` | Copies the specified DB parameter group. | [operations-1.md](operations-1.md#copydbparametergroup) |
| `CopyDBSnapshot` | Copies the specified DB snapshot. | [operations-1.md](operations-1.md#copydbsnapshot) |
| `CopyOptionGroup` | Copies the specified option group. | [operations-1.md](operations-1.md#copyoptiongroup) |
| `CreateBlueGreenDeployment` | Creates a blue/green deployment. | [operations-1.md](operations-1.md#createbluegreendeployment) |
| `CreateBranch` | Creates a branch of an Amazon Aurora PostgreSQL DB cluster, called the root DB cluster of the branch. | [operations-8.md](operations-8.md#createbranch) |
| `CreateCustomDBEngineVersion` | Creates a custom DB engine version (CEV). | [operations-1.md](operations-1.md#createcustomdbengineversion) |
| `CreateDBCapacityReservation` | Creates a DB capacity reservation. | [operations-1.md](operations-1.md#createdbcapacityreservation) |
| `CreateDBCluster` | Creates a new Amazon Aurora DB cluster or Multi-AZ DB cluster. | [operations-1.md](operations-1.md#createdbcluster) |
| `CreateDBClusterEndpoint` | Creates a new custom endpoint and associates it with an Amazon Aurora DB cluster. | [operations-1.md](operations-1.md#createdbclusterendpoint) |
| `CreateDBClusterGroup` | Creates a DB cluster group. | [operations-8.md](operations-8.md#createdbclustergroup) |
| `CreateDBClusterGroupSnapshot` | Creates a snapshot of a DB cluster group. | [operations-8.md](operations-8.md#createdbclustergroupsnapshot) |
| `CreateDBClusterParameterGroup` | Creates a new DB cluster parameter group. | [operations-2.md](operations-2.md#createdbclusterparametergroup) |
| `CreateDBClusterSnapshot` | Creates a snapshot of a DB cluster. | [operations-2.md](operations-2.md#createdbclustersnapshot) |
| `CreateDBInstance` | Creates a new DB instance. | [operations-2.md](operations-2.md#createdbinstance) |
| `CreateDBInstanceReadReplica` | Creates a new DB instance that acts as a read replica for an existing source DB instance or Multi-AZ DB cluster. | [operations-2.md](operations-2.md#createdbinstancereadreplica) |
| `CreateDBParameterGroup` | Creates a new DB parameter group. | [operations-2.md](operations-2.md#createdbparametergroup) |
| `CreateDBProxy` | Creates a new DB proxy. | [operations-2.md](operations-2.md#createdbproxy) |
| `CreateDBProxyEndpoint` | Creates a `DBProxyEndpoint`. | [operations-2.md](operations-2.md#createdbproxyendpoint) |
| `CreateDBSecurityGroup` | Creates a new DB security group. | [operations-2.md](operations-2.md#createdbsecuritygroup) |
| `CreateDBShardGroup` | Creates a new DB shard group for Aurora Limitless Database. | [operations-2.md](operations-2.md#createdbshardgroup) |
| `CreateDBSnapshot` | Creates a snapshot of a DB instance. | [operations-2.md](operations-2.md#createdbsnapshot) |
| `CreateDBSubnetGroup` | Creates a new DB subnet group. | [operations-2.md](operations-2.md#createdbsubnetgroup) |
| `CreateDataGroup` | Creates a data group in an Aurora DB cluster. | [operations-8.md](operations-8.md#createdatagroup) |
| `CreateEventSubscription` | Creates an RDS event notification subscription. | [operations-2.md](operations-2.md#createeventsubscription) |
| `CreateGlobalCluster` | Creates an Aurora global database spread across multiple Amazon Web Services Regions. | [operations-2.md](operations-2.md#createglobalcluster) |
| `CreateIntegration` | Creates a zero-ETL integration with Amazon Redshift. | [operations-2.md](operations-2.md#createintegration) |
| `CreateOptionGroup` | Creates a new option group. | [operations-2.md](operations-2.md#createoptiongroup) |
| `CreateTenantDatabase` | Creates a tenant database in a DB instance that uses the multi-tenant configuration. | [operations-2.md](operations-2.md#createtenantdatabase) |
| `DeleteBlueGreenDeployment` | Deletes a blue/green deployment. | [operations-2.md](operations-2.md#deletebluegreendeployment) |
| `DeleteBranch` | Deletes a branch. | [operations-8.md](operations-8.md#deletebranch) |
| `DeleteCustomDBEngineVersion` | Deletes a custom engine version. | [operations-2.md](operations-2.md#deletecustomdbengineversion) |
| `DeleteDBCluster` | The DeleteDBCluster action deletes a previously provisioned DB cluster. | [operations-2.md](operations-2.md#deletedbcluster) |
| `DeleteDBClusterAutomatedBackup` | Deletes automated backups using the `DbClusterResourceId` value of the source DB cluster or the Amazon Resource Name ... | [operations-2.md](operations-2.md#deletedbclusterautomatedbackup) |
| `DeleteDBClusterEndpoint` | Deletes a custom endpoint and removes it from an Amazon Aurora DB cluster. | [operations-2.md](operations-2.md#deletedbclusterendpoint) |
| `DeleteDBClusterGroup` | Deletes a DB cluster group. | [operations-8.md](operations-8.md#deletedbclustergroup) |
| `DeleteDBClusterGroupAutomatedBackup` | Deletes the automated backups of a DB cluster group. | [operations-8.md](operations-8.md#deletedbclustergroupautomatedbackup) |
| `DeleteDBClusterGroupSnapshot` | Deletes a DB cluster group snapshot. | [operations-8.md](operations-8.md#deletedbclustergroupsnapshot) |
| `DeleteDBClusterParameterGroup` | Deletes a specified DB cluster parameter group. | [operations-2.md](operations-2.md#deletedbclusterparametergroup) |
| `DeleteDBClusterSnapshot` | Deletes a DB cluster snapshot. | [operations-2.md](operations-2.md#deletedbclustersnapshot) |
| `DeleteDBInstance` | Deletes a previously provisioned DB instance. | [operations-2.md](operations-2.md#deletedbinstance) |
| `DeleteDBInstanceAutomatedBackup` | Deletes automated backups using the `DbiResourceId` value of the source DB instance or the Amazon Resource Name (ARN) ... | [operations-3.md](operations-3.md#deletedbinstanceautomatedbackup) |
| `DeleteDBParameterGroup` | Deletes a specified DB parameter group. | [operations-3.md](operations-3.md#deletedbparametergroup) |
| `DeleteDBProxy` | Deletes an existing DB proxy. | [operations-3.md](operations-3.md#deletedbproxy) |
| `DeleteDBProxyEndpoint` | Deletes a `DBProxyEndpoint`. | [operations-3.md](operations-3.md#deletedbproxyendpoint) |
| `DeleteDBSecurityGroup` | Deletes a DB security group. | [operations-3.md](operations-3.md#deletedbsecuritygroup) |
| `DeleteDBShardGroup` | Deletes an Aurora Limitless Database DB shard group. | [operations-3.md](operations-3.md#deletedbshardgroup) |
| `DeleteDBSnapshot` | Deletes a DB snapshot. | [operations-3.md](operations-3.md#deletedbsnapshot) |
| `DeleteDBSubnetGroup` | Deletes a DB subnet group. | [operations-3.md](operations-3.md#deletedbsubnetgroup) |
| `DeleteDataGroup` | Deletes a data group. | [operations-8.md](operations-8.md#deletedatagroup) |
| `DeleteEventSubscription` | Deletes an RDS event notification subscription. | [operations-3.md](operations-3.md#deleteeventsubscription) |
| `DeleteGlobalCluster` | Deletes a global database cluster. | [operations-3.md](operations-3.md#deleteglobalcluster) |
| `DeleteIntegration` | Deletes a zero-ETL integration with Amazon Redshift. | [operations-3.md](operations-3.md#deleteintegration) |
| `DeleteOptionGroup` | Deletes an existing option group. | [operations-3.md](operations-3.md#deleteoptiongroup) |
| `DeleteTenantDatabase` | Deletes a tenant database from your DB instance. | [operations-3.md](operations-3.md#deletetenantdatabase) |
| `DeregisterDBProxyTargets` | Remove the association between one or more `DBProxyTarget` data structures and a `DBProxyTargetGroup`. | [operations-3.md](operations-3.md#deregisterdbproxytargets) |
| `DescribeAccountAttributes` | Lists all of the attributes for a customer account. | [operations-3.md](operations-3.md#describeaccountattributes) |
| `DescribeBlueGreenDeployments` | Describes one or more blue/green deployments. | [operations-3.md](operations-3.md#describebluegreendeployments) |
| `DescribeBranches` | Describes branches. | [operations-8.md](operations-8.md#describebranches) |
| `DescribeCertificates` | Lists the set of certificate authority (CA) certificates provided by Amazon RDS for this Amazon Web Services account. | [operations-3.md](operations-3.md#describecertificates) |
| `DescribeDBCapacityReservations` | Describes one or more DB capacity reservations. | [operations-3.md](operations-3.md#describedbcapacityreservations) |
| `DescribeDBClusterAutomatedBackups` | Displays backups for both current and deleted DB clusters. | [operations-3.md](operations-3.md#describedbclusterautomatedbackups) |
| `DescribeDBClusterBacktracks` | Returns information about backtracks for a DB cluster. | [operations-3.md](operations-3.md#describedbclusterbacktracks) |
| `DescribeDBClusterEndpoints` | Returns information about endpoints for an Amazon Aurora DB cluster. | [operations-3.md](operations-3.md#describedbclusterendpoints) |
| `DescribeDBClusterGroupAutomatedBackupMembers` | Returns the DB clusters that were members of a DB cluster group at a specified point in time, from the automated ... | [operations-8.md](operations-8.md#describedbclustergroupautomatedbackupmembers) |
| `DescribeDBClusterGroupAutomatedBackups` | Returns the automated backups of DB cluster groups, including retained automated backups of deleted DB cluster groups. | [operations-8.md](operations-8.md#describedbclustergroupautomatedbackups) |
| `DescribeDBClusterGroupSnapshots` | Returns information about DB cluster group snapshots. | [operations-8.md](operations-8.md#describedbclustergroupsnapshots) |
| `DescribeDBClusterGroups` | Returns information about DB cluster groups. | [operations-8.md](operations-8.md#describedbclustergroups) |
| `DescribeDBClusterParameterGroups` | Returns a list of `DBClusterParameterGroup` descriptions. | [operations-3.md](operations-3.md#describedbclusterparametergroups) |
| `DescribeDBClusterParameters` | Returns the detailed parameter list for a particular DB cluster parameter group. | [operations-3.md](operations-3.md#describedbclusterparameters) |
| `DescribeDBClusterSnapshotAttributes` | Returns a list of DB cluster snapshot attribute names and values for a manual DB cluster snapshot. | [operations-3.md](operations-3.md#describedbclustersnapshotattributes) |
| `DescribeDBClusterSnapshotDataGroups` | Returns information about the data groups in DB cluster snapshots. | [operations-9.md](operations-9.md#describedbclustersnapshotdatagroups) |
| `DescribeDBClusterSnapshots` | Returns information about DB cluster snapshots. | [operations-4.md](operations-4.md#describedbclustersnapshots) |
| `DescribeDBClusters` | Describes existing Amazon Aurora DB clusters and Multi-AZ DB clusters. | [operations-4.md](operations-4.md#describedbclusters) |
| `DescribeDBEngineVersions` | Describes the properties of specific versions of DB engines. | [operations-4.md](operations-4.md#describedbengineversions) |
| `DescribeDBInstanceAutomatedBackups` | Displays backups for both current and deleted instances. | [operations-4.md](operations-4.md#describedbinstanceautomatedbackups) |
| `DescribeDBInstances` | Describes provisioned RDS instances. | [operations-4.md](operations-4.md#describedbinstances) |
| `DescribeDBLogFiles` | Returns a list of DB log files for the DB instance. | [operations-4.md](operations-4.md#describedblogfiles) |
| `DescribeDBMajorEngineVersions` | Describes the properties of specific major versions of DB engines. | [operations-4.md](operations-4.md#describedbmajorengineversions) |
| `DescribeDBParameterGroups` | Returns a list of `DBParameterGroup` descriptions. | [operations-4.md](operations-4.md#describedbparametergroups) |
| `DescribeDBParameters` | Returns the detailed parameter list for a particular DB parameter group. | [operations-4.md](operations-4.md#describedbparameters) |
| `DescribeDBProxies` | Returns information about DB proxies. | [operations-4.md](operations-4.md#describedbproxies) |
| `DescribeDBProxyEndpoints` | Returns information about DB proxy endpoints. | [operations-4.md](operations-4.md#describedbproxyendpoints) |
| `DescribeDBProxyTargetGroups` | Returns information about DB proxy target groups, represented by `DBProxyTargetGroup` data structures. | [operations-4.md](operations-4.md#describedbproxytargetgroups) |
| `DescribeDBProxyTargets` | Returns information about `DBProxyTarget` objects. | [operations-4.md](operations-4.md#describedbproxytargets) |
| `DescribeDBRecommendations` | Describes the recommendations to resolve the issues for your DB instances, DB clusters, and DB parameter groups. | [operations-4.md](operations-4.md#describedbrecommendations) |
| `DescribeDBSecurityGroups` | Returns a list of `DBSecurityGroup` descriptions. | [operations-4.md](operations-4.md#describedbsecuritygroups) |
| `DescribeDBShardGroups` | Describes existing Aurora Limitless Database DB shard groups. | [operations-4.md](operations-4.md#describedbshardgroups) |
| `DescribeDBSnapshotAttributes` | Returns a list of DB snapshot attribute names and values for a manual DB snapshot. | [operations-4.md](operations-4.md#describedbsnapshotattributes) |
| `DescribeDBSnapshotTenantDatabases` | Describes the tenant databases that exist in a DB snapshot. | [operations-4.md](operations-4.md#describedbsnapshottenantdatabases) |
| `DescribeDBSnapshots` | Returns information about DB snapshots. | [operations-4.md](operations-4.md#describedbsnapshots) |
| `DescribeDBSubnetGroups` | Returns a list of DBSubnetGroup descriptions. | [operations-4.md](operations-4.md#describedbsubnetgroups) |
| `DescribeDataGroupRestoreWindows` | Returns the times to which you can restore a data group. | [operations-9.md](operations-9.md#describedatagrouprestorewindows) |
| `DescribeDataGroups` | Returns information about data groups. | [operations-9.md](operations-9.md#describedatagroups) |
| `DescribeEngineDefaultClusterParameters` | Returns the default engine and system parameter information for the cluster database engine. | [operations-4.md](operations-4.md#describeenginedefaultclusterparameters) |
| `DescribeEngineDefaultParameters` | Returns the default engine and system parameter information for the specified database engine. | [operations-4.md](operations-4.md#describeenginedefaultparameters) |
| `DescribeEventCategories` | Displays a list of categories for all event source types, or, if specified, for a specified source type. | [operations-4.md](operations-4.md#describeeventcategories) |
| `DescribeEventSubscriptions` | Lists all the subscription descriptions for a customer account. | [operations-4.md](operations-4.md#describeeventsubscriptions) |
| `DescribeEvents` | Returns events related to DB instances, DB clusters, DB parameter groups, DB security groups, DB snapshots, DB cluster ... | [operations-5.md](operations-5.md#describeevents) |
| `DescribeExportTasks` | Returns information about a snapshot or cluster export to Amazon S3. | [operations-5.md](operations-5.md#describeexporttasks) |
| `DescribeGlobalClusters` | Returns information about Aurora global database clusters. | [operations-5.md](operations-5.md#describeglobalclusters) |
| `DescribeIntegrations` | Describe one or more zero-ETL integrations with Amazon Redshift. | [operations-5.md](operations-5.md#describeintegrations) |
| `DescribeOptionGroupOptions` | Describes all available options for the specified engine. | [operations-5.md](operations-5.md#describeoptiongroupoptions) |
| `DescribeOptionGroups` | Describes the available option groups. | [operations-5.md](operations-5.md#describeoptiongroups) |
| `DescribeOrderableDBInstanceOptions` | Describes the orderable DB instance options for a specified DB engine. | [operations-5.md](operations-5.md#describeorderabledbinstanceoptions) |
| `DescribePendingMaintenanceActions` | Returns a list of resources (for example, DB instances) that have at least one pending maintenance action. | [operations-5.md](operations-5.md#describependingmaintenanceactions) |
| `DescribeReservedDBInstances` | Returns information about reserved DB instances for this account, or about a specified reserved DB instance. | [operations-5.md](operations-5.md#describereserveddbinstances) |
| `DescribeReservedDBInstancesOfferings` | Lists available reserved DB instance offerings. | [operations-5.md](operations-5.md#describereserveddbinstancesofferings) |
| `DescribeServerlessV2PlatformVersions` | Describes the properties of specific platform versions for Aurora Serverless v2. | [operations-5.md](operations-5.md#describeserverlessv2platformversions) |
| `DescribeSourceRegions` | Returns a list of the source Amazon Web Services Regions where the current Amazon Web Services Region can create a read ... | [operations-5.md](operations-5.md#describesourceregions) |
| `DescribeTenantDatabases` | Describes the tenant databases in a DB instance that uses the multi-tenant configuration. | [operations-5.md](operations-5.md#describetenantdatabases) |
| `DescribeValidDBInstanceModifications` | You can call `DescribeValidDBInstanceModifications` to learn what modifications you can make to your DB instance. | [operations-5.md](operations-5.md#describevaliddbinstancemodifications) |
| `DisableHttpEndpoint` | Disables the HTTP endpoint for the specified DB cluster. | [operations-5.md](operations-5.md#disablehttpendpoint) |
| `DownloadDBLogFilePortion` | Downloads all or a portion of the specified log file, up to 1 MB in size. | [operations-5.md](operations-5.md#downloaddblogfileportion) |
| `EnableHttpEndpoint` | Enables the HTTP endpoint for the DB cluster. | [operations-5.md](operations-5.md#enablehttpendpoint) |
| `FailoverDBCluster` | Forces a failover for a DB cluster. | [operations-5.md](operations-5.md#failoverdbcluster) |
| `FailoverGlobalCluster` | Promotes the specified secondary DB cluster to be the primary DB cluster in the global database cluster to fail over or ... | [operations-5.md](operations-5.md#failoverglobalcluster) |
| `ListTagsForResource` | Lists all tags on an Amazon RDS resource. | [operations-5.md](operations-5.md#listtagsforresource) |
| `ModifyActivityStream` | Changes the audit policy state of a database activity stream to either locked (default) or unlocked. | [operations-5.md](operations-5.md#modifyactivitystream) |
| `ModifyCertificates` | Override the system-default Secure Sockets Layer/Transport Layer Security (SSL/TLS) certificate for Amazon RDS for new ... | [operations-5.md](operations-5.md#modifycertificates) |
| `ModifyCurrentDBClusterCapacity` | Set the capacity of an Aurora Serverless v1 DB cluster to a specific value. | [operations-5.md](operations-5.md#modifycurrentdbclustercapacity) |
| `ModifyCustomDBEngineVersion` | Modifies the status of a custom engine version (CEV). | [operations-5.md](operations-5.md#modifycustomdbengineversion) |
| `ModifyDBCapacityReservation` | Modifies a DB capacity reservation. | [operations-5.md](operations-5.md#modifydbcapacityreservation) |
| `ModifyDBCluster` | Modifies the settings of an Amazon Aurora DB cluster or a Multi-AZ DB cluster. | [operations-6.md](operations-6.md#modifydbcluster) |
| `ModifyDBClusterEndpoint` | Modifies the properties of an endpoint in an Amazon Aurora DB cluster. | [operations-6.md](operations-6.md#modifydbclusterendpoint) |
| `ModifyDBClusterGroup` | Modifies the settings of a DB cluster group. | [operations-9.md](operations-9.md#modifydbclustergroup) |
| `ModifyDBClusterParameterGroup` | Modifies the parameters of a DB cluster parameter group. | [operations-6.md](operations-6.md#modifydbclusterparametergroup) |
| `ModifyDBClusterSnapshotAttribute` | Adds an attribute and values to, or removes an attribute and values from, a manual DB cluster snapshot. | [operations-6.md](operations-6.md#modifydbclustersnapshotattribute) |
| `ModifyDBInstance` | Modifies settings for a DB instance. | [operations-6.md](operations-6.md#modifydbinstance) |
| `ModifyDBParameterGroup` | Modifies the parameters of a DB parameter group. | [operations-6.md](operations-6.md#modifydbparametergroup) |
| `ModifyDBProxy` | Changes the settings for an existing DB proxy. | [operations-6.md](operations-6.md#modifydbproxy) |
| `ModifyDBProxyEndpoint` | Changes the settings for an existing DB proxy endpoint. | [operations-6.md](operations-6.md#modifydbproxyendpoint) |
| `ModifyDBProxyTargetGroup` | Modifies the properties of a `DBProxyTargetGroup`. | [operations-6.md](operations-6.md#modifydbproxytargetgroup) |
| `ModifyDBRecommendation` | Updates the recommendation status and recommended action status for the specified recommendation. | [operations-6.md](operations-6.md#modifydbrecommendation) |
| `ModifyDBShardGroup` | Modifies the settings of an Aurora Limitless Database DB shard group. | [operations-6.md](operations-6.md#modifydbshardgroup) |
| `ModifyDBSnapshot` | Updates a manual DB snapshot with a new engine version. | [operations-6.md](operations-6.md#modifydbsnapshot) |
| `ModifyDBSnapshotAttribute` | Adds an attribute and values to, or removes an attribute and values from, a manual DB snapshot. | [operations-6.md](operations-6.md#modifydbsnapshotattribute) |
| `ModifyDBSubnetGroup` | Modifies an existing DB subnet group. | [operations-6.md](operations-6.md#modifydbsubnetgroup) |
| `ModifyDataGroup` | Modifies the settings of a data group. | [operations-9.md](operations-9.md#modifydatagroup) |
| `ModifyEventSubscription` | Modifies an existing RDS event notification subscription. | [operations-6.md](operations-6.md#modifyeventsubscription) |
| `ModifyGlobalCluster` | Modifies a setting for an Amazon Aurora global database cluster. | [operations-6.md](operations-6.md#modifyglobalcluster) |
| `ModifyIntegration` | Modifies a zero-ETL integration with Amazon Redshift. | [operations-6.md](operations-6.md#modifyintegration) |
| `ModifyOptionGroup` | Modifies an existing option group. | [operations-6.md](operations-6.md#modifyoptiongroup) |
| `ModifyTenantDatabase` | Modifies an existing tenant database in a DB instance. | [operations-6.md](operations-6.md#modifytenantdatabase) |
| `MoveDataGroup` | Runs one step of moving a data group from its DB cluster to another Aurora DB cluster in the same Amazon Web Services ... | [operations-9.md](operations-9.md#movedatagroup) |
| `PromoteReadReplica` | Promotes a read replica DB instance to a standalone DB instance. | [operations-6.md](operations-6.md#promotereadreplica) |
| `PromoteReadReplicaDBCluster` | Promotes a read replica DB cluster to a standalone DB cluster. | [operations-6.md](operations-6.md#promotereadreplicadbcluster) |
| `PurchaseReservedDBInstancesOffering` | Purchases a reserved DB instance offering. | [operations-6.md](operations-6.md#purchasereserveddbinstancesoffering) |
| `RebootDBCluster` | You might need to reboot your DB cluster, usually for maintenance reasons. | [operations-6.md](operations-6.md#rebootdbcluster) |
| `RebootDBInstance` | You might need to reboot your DB instance, usually for maintenance reasons. | [operations-6.md](operations-6.md#rebootdbinstance) |
| `RebootDBShardGroup` | You might need to reboot your DB shard group, usually for maintenance reasons. | [operations-7.md](operations-7.md#rebootdbshardgroup) |
| `RegisterDBProxyTargets` | Associate one or more `DBProxyTarget` data structures with a `DBProxyTargetGroup`. | [operations-7.md](operations-7.md#registerdbproxytargets) |
| `RemoveDBClusterFromDBClusterGroup` | Removes a DB cluster from a DB cluster group. | [operations-9.md](operations-9.md#removedbclusterfromdbclustergroup) |
| `RemoveFromGlobalCluster` | Detaches an Aurora secondary cluster from an Aurora global database cluster. | [operations-7.md](operations-7.md#removefromglobalcluster) |
| `RemoveRoleFromDBCluster` | Removes the asssociation of an Amazon Web Services Identity and Access Management (IAM) role from a DB cluster. | [operations-7.md](operations-7.md#removerolefromdbcluster) |
| `RemoveRoleFromDBInstance` | Disassociates an Amazon Web Services Identity and Access Management (IAM) role from a DB instance. | [operations-7.md](operations-7.md#removerolefromdbinstance) |
| `RemoveSourceIdentifierFromSubscription` | Removes a source identifier from an existing RDS event notification subscription. | [operations-7.md](operations-7.md#removesourceidentifierfromsubscription) |
| `RemoveTagsFromResource` | Removes metadata tags from an Amazon RDS resource. | [operations-7.md](operations-7.md#removetagsfromresource) |
| `ResetDBClusterParameterGroup` | Modifies the parameters of a DB cluster parameter group to the default value. | [operations-7.md](operations-7.md#resetdbclusterparametergroup) |
| `ResetDBParameterGroup` | Modifies the parameters of a DB parameter group to the engine/system default value. | [operations-7.md](operations-7.md#resetdbparametergroup) |
| `RestoreDBClusterFromS3` | Creates an Amazon Aurora DB cluster from MySQL data stored in an Amazon S3 bucket. | [operations-7.md](operations-7.md#restoredbclusterfroms3) |
| `RestoreDBClusterFromSnapshot` | Creates a new DB cluster from a DB snapshot or DB cluster snapshot. | [operations-7.md](operations-7.md#restoredbclusterfromsnapshot) |
| `RestoreDBClusterGroupFromSnapshot` | Creates a new DB cluster group from a DB cluster group snapshot. | [operations-9.md](operations-9.md#restoredbclustergroupfromsnapshot) |
| `RestoreDBClusterGroupToPointInTime` | Restores a DB cluster group to a specified point in time. | [operations-9.md](operations-9.md#restoredbclustergrouptopointintime) |
| `RestoreDBClusterToPointInTime` | Restores a DB cluster to an arbitrary point in time. | [operations-7.md](operations-7.md#restoredbclustertopointintime) |
| `RestoreDBInstanceFromDBSnapshot` | Creates a new DB instance from a DB snapshot. | [operations-7.md](operations-7.md#restoredbinstancefromdbsnapshot) |
| `RestoreDBInstanceFromS3` | Amazon Relational Database Service (Amazon RDS) supports importing MySQL databases by using backup files. | [operations-7.md](operations-7.md#restoredbinstancefroms3) |
| `RestoreDBInstanceToPointInTime` | Restores a DB instance to an arbitrary point in time. | [operations-7.md](operations-7.md#restoredbinstancetopointintime) |
| `ResyncIntegration` | Resynchronizes the data in an integration with an Amazon S3 Tables target. | [operations-9.md](operations-9.md#resyncintegration) |
| `RevokeDBSecurityGroupIngress` | Revokes ingress from a DBSecurityGroup for previously authorized IP ranges or EC2 or VPC security groups. | [operations-7.md](operations-7.md#revokedbsecuritygroupingress) |
| `StartActivityStream` | Starts a database activity stream to monitor activity on the database. | [operations-7.md](operations-7.md#startactivitystream) |
| `StartDBCluster` | Starts an Amazon Aurora DB cluster that was stopped using the Amazon Web Services console, the stop-db-cluster CLI ... | [operations-7.md](operations-7.md#startdbcluster) |
| `StartDBInstance` | Starts an Amazon RDS DB instance that was stopped using the Amazon Web Services console, the stop-db-instance CLI ... | [operations-7.md](operations-7.md#startdbinstance) |
| `StartDBInstanceAutomatedBackupsReplication` | Enables replication of automated backups to a different Amazon Web Services Region. | [operations-7.md](operations-7.md#startdbinstanceautomatedbackupsreplication) |
| `StartExportTask` | Starts an export of DB snapshot or DB cluster data to Amazon S3. | [operations-8.md](operations-8.md#startexporttask) |
| `StopActivityStream` | Stops a database activity stream that was started using the Amazon Web Services console, the `start-activity-stream` ... | [operations-8.md](operations-8.md#stopactivitystream) |
| `StopDBCluster` | Stops an Amazon Aurora DB cluster. | [operations-8.md](operations-8.md#stopdbcluster) |
| `StopDBInstance` | Stops an Amazon RDS DB instance temporarily. | [operations-8.md](operations-8.md#stopdbinstance) |
| `StopDBInstanceAutomatedBackupsReplication` | Stops automated backup replication for a DB instance. | [operations-8.md](operations-8.md#stopdbinstanceautomatedbackupsreplication) |
| `SwitchoverBlueGreenDeployment` | Switches over a blue/green deployment. | [operations-8.md](operations-8.md#switchoverbluegreendeployment) |
| `SwitchoverGlobalCluster` | Switches over the specified secondary DB cluster to be the new primary DB cluster in the global database cluster. | [operations-8.md](operations-8.md#switchoverglobalcluster) |
| `SwitchoverReadReplica` | Switches over an Oracle standby database in an Oracle Data Guard environment, making it the new primary database. | [operations-8.md](operations-8.md#switchoverreadreplica) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `rds`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `rds`. | [shapes-2.md](shapes-2.md) |
| Data types (shapes-3) | Structures, unions, enums and errors referenced by the operations of `rds`. | [shapes-3.md](shapes-3.md) |
| Data types (shapes-4) | Structures, unions, enums and errors referenced by the operations of `rds`. | [shapes-4.md](shapes-4.md) |

## Notes

- Interim update: this service is being updated in two steps. [operations-1.md](operations-1.md), [operations-2.md](operations-2.md), [operations-3.md](operations-3.md), [operations-5.md](operations-5.md), [operations-6.md](operations-6.md), [operations-7.md](operations-7.md), [operations-8.md](operations-8.md), [shapes-2.md](shapes-2.md), [shapes-3.md](shapes-3.md) mix two revisions: the sections named in the "Interim update" line of each page are generated from api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, the Service Authorization Reference retrieved 2026-12-23, botocore 1.45.7 and AWS CLI 2.44.7, and the rest of each page follows its Source lines.
