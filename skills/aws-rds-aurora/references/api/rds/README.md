# Amazon Relational Database Service API (rds)

| Name | Description | Path |
|---|---|---|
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
| `CreateCustomDBEngineVersion` | Creates a custom DB engine version (CEV). | [operations-1.md](operations-1.md#createcustomdbengineversion) |
| `CreateDBCapacityReservation` | Creates a DB capacity reservation. | [operations-1.md](operations-1.md#createdbcapacityreservation) |
| `CreateDBCluster` | Creates a new Amazon Aurora DB cluster or Multi-AZ DB cluster. | [operations-1.md](operations-1.md#createdbcluster) |
| `CreateDBClusterEndpoint` | Creates a new custom endpoint and associates it with an Amazon Aurora DB cluster. | [operations-1.md](operations-1.md#createdbclusterendpoint) |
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
| `CreateEventSubscription` | Creates an RDS event notification subscription. | [operations-2.md](operations-2.md#createeventsubscription) |
| `CreateGlobalCluster` | Creates an Aurora global database spread across multiple Amazon Web Services Regions. | [operations-2.md](operations-2.md#createglobalcluster) |
| `CreateIntegration` | Creates a zero-ETL integration with Amazon Redshift. | [operations-2.md](operations-2.md#createintegration) |
| `CreateOptionGroup` | Creates a new option group. | [operations-2.md](operations-2.md#createoptiongroup) |
| `CreateTenantDatabase` | Creates a tenant database in a DB instance that uses the multi-tenant configuration. | [operations-2.md](operations-2.md#createtenantdatabase) |
| `DeleteBlueGreenDeployment` | Deletes a blue/green deployment. | [operations-2.md](operations-2.md#deletebluegreendeployment) |
| `DeleteCustomDBEngineVersion` | Deletes a custom engine version. | [operations-2.md](operations-2.md#deletecustomdbengineversion) |
| `DeleteDBCluster` | The DeleteDBCluster action deletes a previously provisioned DB cluster. | [operations-2.md](operations-2.md#deletedbcluster) |
| `DeleteDBClusterAutomatedBackup` | Deletes automated backups using the `DbClusterResourceId` value of the source DB cluster or the Amazon Resource Name ... | [operations-2.md](operations-2.md#deletedbclusterautomatedbackup) |
| `DeleteDBClusterEndpoint` | Deletes a custom endpoint and removes it from an Amazon Aurora DB cluster. | [operations-2.md](operations-2.md#deletedbclusterendpoint) |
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
| `DeleteEventSubscription` | Deletes an RDS event notification subscription. | [operations-3.md](operations-3.md#deleteeventsubscription) |
| `DeleteGlobalCluster` | Deletes a global database cluster. | [operations-3.md](operations-3.md#deleteglobalcluster) |
| `DeleteIntegration` | Deletes a zero-ETL integration with Amazon Redshift. | [operations-3.md](operations-3.md#deleteintegration) |
| `DeleteOptionGroup` | Deletes an existing option group. | [operations-3.md](operations-3.md#deleteoptiongroup) |
| `DeleteTenantDatabase` | Deletes a tenant database from your DB instance. | [operations-3.md](operations-3.md#deletetenantdatabase) |
| `DeregisterDBProxyTargets` | Remove the association between one or more `DBProxyTarget` data structures and a `DBProxyTargetGroup`. | [operations-3.md](operations-3.md#deregisterdbproxytargets) |
| `DescribeAccountAttributes` | Lists all of the attributes for a customer account. | [operations-3.md](operations-3.md#describeaccountattributes) |
| `DescribeBlueGreenDeployments` | Describes one or more blue/green deployments. | [operations-3.md](operations-3.md#describebluegreendeployments) |
| `DescribeCertificates` | Lists the set of certificate authority (CA) certificates provided by Amazon RDS for this Amazon Web Services account. | [operations-3.md](operations-3.md#describecertificates) |
| `DescribeDBCapacityReservations` | Describes one or more DB capacity reservations. | [operations-3.md](operations-3.md#describedbcapacityreservations) |
| `DescribeDBClusterAutomatedBackups` | Displays backups for both current and deleted DB clusters. | [operations-3.md](operations-3.md#describedbclusterautomatedbackups) |
| `DescribeDBClusterBacktracks` | Returns information about backtracks for a DB cluster. | [operations-3.md](operations-3.md#describedbclusterbacktracks) |
| `DescribeDBClusterEndpoints` | Returns information about endpoints for an Amazon Aurora DB cluster. | [operations-3.md](operations-3.md#describedbclusterendpoints) |
| `DescribeDBClusterParameterGroups` | Returns a list of `DBClusterParameterGroup` descriptions. | [operations-3.md](operations-3.md#describedbclusterparametergroups) |
| `DescribeDBClusterParameters` | Returns the detailed parameter list for a particular DB cluster parameter group. | [operations-3.md](operations-3.md#describedbclusterparameters) |
| `DescribeDBClusterSnapshotAttributes` | Returns a list of DB cluster snapshot attribute names and values for a manual DB cluster snapshot. | [operations-3.md](operations-3.md#describedbclustersnapshotattributes) |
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
| `ModifyEventSubscription` | Modifies an existing RDS event notification subscription. | [operations-6.md](operations-6.md#modifyeventsubscription) |
| `ModifyGlobalCluster` | Modifies a setting for an Amazon Aurora global database cluster. | [operations-6.md](operations-6.md#modifyglobalcluster) |
| `ModifyIntegration` | Modifies a zero-ETL integration with Amazon Redshift. | [operations-6.md](operations-6.md#modifyintegration) |
| `ModifyOptionGroup` | Modifies an existing option group. | [operations-6.md](operations-6.md#modifyoptiongroup) |
| `ModifyTenantDatabase` | Modifies an existing tenant database in a DB instance. | [operations-6.md](operations-6.md#modifytenantdatabase) |
| `PromoteReadReplica` | Promotes a read replica DB instance to a standalone DB instance. | [operations-6.md](operations-6.md#promotereadreplica) |
| `PromoteReadReplicaDBCluster` | Promotes a read replica DB cluster to a standalone DB cluster. | [operations-6.md](operations-6.md#promotereadreplicadbcluster) |
| `PurchaseReservedDBInstancesOffering` | Purchases a reserved DB instance offering. | [operations-6.md](operations-6.md#purchasereserveddbinstancesoffering) |
| `RebootDBCluster` | You might need to reboot your DB cluster, usually for maintenance reasons. | [operations-6.md](operations-6.md#rebootdbcluster) |
| `RebootDBInstance` | You might need to reboot your DB instance, usually for maintenance reasons. | [operations-6.md](operations-6.md#rebootdbinstance) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `rds`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `rds`. | [shapes-2.md](shapes-2.md) |
| Data types (shapes-3) | Structures, unions, enums and errors referenced by the operations of `rds`. | [shapes-3.md](shapes-3.md) |
