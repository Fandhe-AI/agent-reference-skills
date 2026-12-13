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
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `rds`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `rds`. | [shapes-2.md](shapes-2.md) |
| Data types (shapes-3) | Structures, unions, enums and errors referenced by the operations of `rds`. | [shapes-3.md](shapes-3.md) |
