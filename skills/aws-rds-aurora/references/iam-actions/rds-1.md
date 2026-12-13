---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_rds.html
---

# Amazon RDS IAM actions, resources and condition keys (`rds`) (part 1/2)

## Signature / Usage

Use `rds:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `rds` from the Service Authorization Reference. This prefix is split into 2 pages; each page continues the tables of the previous one.

Snippet taken from https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/security_iam_id-based-policy-examples-create-and-modify-examples.html (lines 242-251 of its Markdown twin https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/security_iam_id-based-policy-examples-create-and-modify-examples.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
   "Version":"2012-10-17",
   "Statement": [
      {
         "Effect": "Deny",
         "Action": "rds:*",
         "Resource": "arn:aws:rds:us-east-1:123456789012:db:mydb"
      }
   ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `rds:AddRoleToDBCluster` | Grants permission to associate an Identity and Access Management (IAM) role from an Aurora DB cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `rds:cluster-tag/${TagKey}` |
| `rds:AddRoleToDBInstance` | Grants permission to associate an AWS Identity and Access Management (IAM) role with a DB instance | Write | db\* | `aws:ResourceTag/${TagKey}`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:db-tag/${TagKey}`, `rds:MultiAz`, `rds:Piops`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:Vpc` |
| `rds:AddSourceIdentifierToSubscription` | Grants permission to add a source identifier to an existing RDS event notification subscription | Write | es\* | `aws:ResourceTag/${TagKey}`, `rds:es-tag/${TagKey}` |
| `rds:AddTagsToResource` | Grants permission to add metadata tags to an Amazon RDS resource | Tagging, Write | auto-backup, cev, cluster, cluster-auto-backup, cluster-endpoint, cluster-pg, cluster-snapshot, db, db-capacity-reservation, deployment, es, global-cluster, integration, og, pg, proxy, proxy-endpoint, ri, secgrp, shardgrp, snapshot, snapshot-tenant-database, subgrp, target-group, tenant-database | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `rds:req-tag/${TagKey}`, `rds:TagsFromRequest`, `rds:cluster-tag/${TagKey}`, `rds:cluster-pg-tag/${TagKey}`, `rds:cluster-snapshot-tag/${TagKey}`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:db-tag/${TagKey}`, `rds:MultiAz`, `rds:Piops`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:Vpc`, `rds:es-tag/${TagKey}`, `rds:og-tag/${TagKey}`, `rds:pg-tag/${TagKey}`, `rds:ri-tag/${TagKey}`, `rds:secgrp-tag/${TagKey}`, `rds:snapshot-tag/${TagKey}`, `rds:subgrp-tag/${TagKey}` |
| `rds:ApplyPendingMaintenanceAction` | Grants permission to apply a pending maintenance action to a resource | Write | cluster, db | `aws:ResourceTag/${TagKey}`, `rds:cluster-tag/${TagKey}`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:db-tag/${TagKey}`, `rds:MultiAz`, `rds:Piops`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:Vpc` |
| `rds:AuthorizeDBSecurityGroupIngress` | Grants permission to enable ingress to a DBSecurityGroup using one of two forms of authorization | Permissions management, Write | secgrp\* | `aws:ResourceTag/${TagKey}`, `rds:secgrp-tag/${TagKey}` |
| `rds:BacktrackDBCluster` | Grants permission to backtrack a DB cluster to a specific time, without creating a new DB cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `rds:cluster-tag/${TagKey}` |
| `rds:CancelDBCapacityReservation` | Grants permission to cancel a DB capacity reservation | Write | db-capacity-reservation\* | `aws:ResourceTag/${TagKey}` |
| `rds:CancelExportTask` | Grants permission to cancel an export task in progress | Write | not listed | not listed |
| `rds:CopyDBClusterParameterGroup` | Grants permission to copy the specified DB cluster parameter group | Write | cluster-pg\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `rds:cluster-pg-tag/${TagKey}`, `rds:req-tag/${TagKey}` |
| `rds:CopyDBClusterSnapshot` | Grants permission to create a snapshot of a DB cluster | Write | cluster-snapshot\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `rds:cluster-snapshot-tag/${TagKey}`, `rds:req-tag/${TagKey}` |
| `rds:CopyDBParameterGroup` | Grants permission to copy the specified DB parameter group | Write | pg\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `rds:pg-tag/${TagKey}`, `rds:req-tag/${TagKey}` |
| `rds:CopyDBSnapshot` | Grants permission to copy the specified DB snapshot | Write | snapshot\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `rds:CopyOptionGroup`, `rds:req-tag/${TagKey}`, `rds:snapshot-tag/${TagKey}` |
| `rds:CopyOptionGroup` | Grants permission to copy the specified option group | Write | og\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `rds:og-tag/${TagKey}`, `rds:req-tag/${TagKey}` |
| `rds:CreateBlueGreenDeployment` | Grants permission to create a blue-green deployment for a given source cluster or instance | Write | cluster, cluster-pg, db, deployment\*, pg | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `rds:cluster-pg-tag/${TagKey}`, `rds:cluster-tag/${TagKey}`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:db-tag/${TagKey}`, `rds:MultiAz`, `rds:pg-tag/${TagKey}`, `rds:Piops`, `rds:req-tag/${TagKey}`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:Vpc` |
| `rds:CreateCustomDBEngineVersion` | Grants permission to create a custom engine version | Write | cev\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `rds:req-tag/${TagKey}` |
| `rds:CreateDBCapacityReservation` | Grants permission to create a DB capacity reservation that reserves DB instance capacity in one or more Availability Zones | Write | db-capacity-reservation\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `rds:req-tag/${TagKey}` |
| `rds:CreateDBCluster` | Grants permission to create a new DB cluster | Write | cluster\*, cluster-pg\*, db, global-cluster, og\*, subgrp\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `rds:cluster-tag/${TagKey}`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:ManageMasterUserPassword`, `rds:Piops`, `rds:req-tag/${TagKey}`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:VpcNetworkingEnabled`, `rds:cluster-pg-tag/${TagKey}`, `rds:db-tag/${TagKey}`, `rds:MultiAz`, `rds:Vpc`, `rds:og-tag/${TagKey}`, `rds:subgrp-tag/${TagKey}` |
| `rds:CreateDBClusterEndpoint` | Grants permission to create a new custom endpoint and associates it with an Amazon Aurora DB cluster or Amazon DocumentDB cluster | Write | cluster\*, cluster-endpoint\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `rds:cluster-tag/${TagKey}`, `rds:EndpointType`, `rds:req-tag/${TagKey}` |
| `rds:CreateDBClusterParameterGroup` | Grants permission to create a new DB cluster parameter group | Write | cluster-pg\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `rds:cluster-pg-tag/${TagKey}`, `rds:req-tag/${TagKey}` |
| `rds:CreateDBClusterSnapshot` | Grants permission to create a snapshot of a DB cluster | Write | cluster\*, cluster-snapshot\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `rds:cluster-tag/${TagKey}`, `rds:req-tag/${TagKey}`, `rds:cluster-snapshot-tag/${TagKey}` |
| `rds:CreateDBInstance` | Grants permission to create a new DB instance | Write | cluster, db\*, db-capacity-reservation, og, pg, secgrp, subgrp | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `rds:BackupTarget`, `rds:cluster-tag/${TagKey}`, `rds:ManageMasterUserPassword`, `rds:PubliclyAccessible`, `rds:req-tag/${TagKey}`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:db-tag/${TagKey}`, `rds:MultiAz`, `rds:Piops`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:Vpc`, `rds:og-tag/${TagKey}`, `rds:pg-tag/${TagKey}`, `rds:secgrp-tag/${TagKey}`, `rds:subgrp-tag/${TagKey}` |
| `rds:CreateDBInstanceReadReplica` | Grants permission to create a DB instance that acts as a Read Replica of a source DB instance | Write | cluster\*, db\*, db-capacity-reservation, og\*, pg\*, subgrp\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `rds:cluster-tag/${TagKey}`, `rds:PubliclyAccessible`, `rds:req-tag/${TagKey}`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:db-tag/${TagKey}`, `rds:MultiAz`, `rds:Piops`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:Vpc`, `rds:og-tag/${TagKey}`, `rds:pg-tag/${TagKey}`, `rds:subgrp-tag/${TagKey}` |
| `rds:CreateDBParameterGroup` | Grants permission to create a new DB parameter group | Write | pg\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `rds:pg-tag/${TagKey}`, `rds:req-tag/${TagKey}` |
| `rds:CreateDBProxy` | Grants permission to create a database proxy | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `rds:CreateDBProxyEndpoint` | Grants permission to create a database proxy endpoint | Write | proxy\*, proxy-endpoint\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `rds:CreateDBSecurityGroup` | Grants permission to create a new DB security group. DB security groups control access to a DB instance | Write | secgrp\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `rds:req-tag/${TagKey}`, `rds:secgrp-tag/${TagKey}` |
| `rds:CreateDBShardGroup` | Grants permission to create a new Aurora Limitless Database DB shard group | Write | cluster\*, shardgrp\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `rds:cluster-tag/${TagKey}`, `rds:PubliclyAccessible`, `rds:req-tag/${TagKey}` |
| `rds:CreateDBSnapshot` | Grants permission to create a DBSnapshot | Write | db\*, snapshot\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `rds:BackupTarget`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:db-tag/${TagKey}`, `rds:MultiAz`, `rds:Piops`, `rds:req-tag/${TagKey}`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:Vpc`, `rds:snapshot-tag/${TagKey}` |
| `rds:CreateDBSubnetGroup` | Grants permission to create a new DB subnet group | Write | subgrp\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `rds:req-tag/${TagKey}`, `rds:subgrp-tag/${TagKey}` |
| `rds:CreateEventSubscription` | Grants permission to create an RDS event notification subscription | Write | es\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `rds:es-tag/${TagKey}`, `rds:req-tag/${TagKey}` |
| `rds:CreateGlobalCluster` | Grants permission to create an Aurora global database or DocumentDB global database spread across multiple regions | Write | cluster\*, global-cluster\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `rds:cluster-tag/${TagKey}`, `rds:req-tag/${TagKey}` |
| `rds:CreateIntegration` | Grants permission to create an Aurora zero-ETL integration with Redshift | Write | cluster\*, db, integration\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `rds:cluster-tag/${TagKey}`, `rds:req-tag/${TagKey}`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:db-tag/${TagKey}`, `rds:MultiAz`, `rds:Piops`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:Vpc` |
| `rds:CreateOptionGroup` | Grants permission to create a new option group | Write | og\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `rds:og-tag/${TagKey}`, `rds:req-tag/${TagKey}` |
| `rds:CreateTenantDatabase` | Grants permission to create a new tenant database | Write | db\*, tenant-database\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:db-tag/${TagKey}`, `rds:ManageMasterUserPassword`, `rds:MultiAz`, `rds:Piops`, `rds:req-tag/${TagKey}`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:TenantDatabaseName`, `rds:Vpc` |
| `rds:DeleteBlueGreenDeployment` | Grants permission to delete blue green deployments | Write | deployment\* | `aws:ResourceTag/${TagKey}` |
| `rds:DeleteCustomDBEngineVersion` | Grants permission to delete an existing custom engine version | Write | cev\* | `aws:ResourceTag/${TagKey}` |
| `rds:DeleteDBCluster` | Grants permission to delete a previously provisioned DB cluster | Write | cluster\*, cluster-snapshot\* | `aws:ResourceTag/${TagKey}`, `rds:cluster-tag/${TagKey}`, `rds:cluster-snapshot-tag/${TagKey}` |
| `rds:DeleteDBClusterAutomatedBackup` | Grants permission to delete cluster automated backups based on the source cluster's DbClusterResourceId value or the restorable cluster's resource ID | Write | cluster-auto-backup\* | `aws:ResourceTag/${TagKey}` |
| `rds:DeleteDBClusterEndpoint` | Grants permission to delete a custom endpoint and removes it from an Amazon Aurora DB cluster or Amazon DocumentDB cluster | Write | cluster-endpoint\* | `aws:ResourceTag/${TagKey}` |
| `rds:DeleteDBClusterParameterGroup` | Grants permission to delete a specified DB cluster parameter group | Write | cluster-pg\* | `aws:ResourceTag/${TagKey}`, `rds:cluster-pg-tag/${TagKey}` |
| `rds:DeleteDBClusterSnapshot` | Grants permission to delete a DB cluster snapshot | Write | cluster-snapshot\* | `aws:ResourceTag/${TagKey}`, `rds:cluster-snapshot-tag/${TagKey}` |
| `rds:DeleteDBInstance` | Grants permission to delete a previously provisioned DB instance | Write | db\* | `aws:ResourceTag/${TagKey}`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:db-tag/${TagKey}`, `rds:MultiAz`, `rds:Piops`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:Vpc` |
| `rds:DeleteDBInstanceAutomatedBackup` | Grants permission to delete automated backups based on the source instance's DbiResourceId value or the restorable instance's resource ID | Write | auto-backup\* | `aws:ResourceTag/${TagKey}` |
| `rds:DeleteDBParameterGroup` | Grants permission to delete a specified DBParameterGroup | Write | pg\* | `aws:ResourceTag/${TagKey}`, `rds:pg-tag/${TagKey}` |
| `rds:DeleteDBProxy` | Grants permission to delete a database proxy | Write | proxy\* | `aws:ResourceTag/${TagKey}` |
| `rds:DeleteDBProxyEndpoint` | Grants permission to delete a database proxy endpoint | Write | proxy-endpoint\* | `aws:ResourceTag/${TagKey}` |
| `rds:DeleteDBSecurityGroup` | Grants permission to delete a DB security group | Write | secgrp\* | `aws:ResourceTag/${TagKey}`, `rds:secgrp-tag/${TagKey}` |
| `rds:DeleteDBShardGroup` | Grants permission to delete an Aurora Limitless Database DB shard group | Write | shardgrp\* | `aws:ResourceTag/${TagKey}` |
| `rds:DeleteDBSnapshot` | Grants permission to delete a DBSnapshot | Write | snapshot\* | `aws:ResourceTag/${TagKey}`, `rds:snapshot-tag/${TagKey}` |
| `rds:DeleteDBSubnetGroup` | Grants permission to delete a DB subnet group | Write | subgrp\* | `aws:ResourceTag/${TagKey}`, `rds:subgrp-tag/${TagKey}` |
| `rds:DeleteEventSubscription` | Grants permission to delete an RDS event notification subscription | Write | es\* | `aws:ResourceTag/${TagKey}`, `rds:es-tag/${TagKey}` |
| `rds:DeleteGlobalCluster` | Grants permission to delete a global database cluster | Write | global-cluster\* | `aws:ResourceTag/${TagKey}` |
| `rds:DeleteIntegration` | Grants permission to delete an Aurora zero-ETL integration with Redshift | Write | integration\* | `aws:ResourceTag/${TagKey}` |
| `rds:DeleteOptionGroup` | Grants permission to delete an existing option group | Write | og\* | `aws:ResourceTag/${TagKey}`, `rds:og-tag/${TagKey}` |
| `rds:DeleteTenantDatabase` | Grants permission to delete a tenant database | Write | db\*, tenant-database\* | `aws:ResourceTag/${TagKey}`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:db-tag/${TagKey}`, `rds:MultiAz`, `rds:Piops`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:Vpc` |
| `rds:DeregisterDBProxyTargets` | Grants permission to remove targets from a database proxy target group | Write | cluster\*, db\*, proxy\*, target-group\* | `aws:ResourceTag/${TagKey}`, `rds:cluster-tag/${TagKey}`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:db-tag/${TagKey}`, `rds:MultiAz`, `rds:Piops`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:Vpc` |
| `rds:DescribeAccountAttributes` | Grants permission to list all of the attributes for a customer account | List | not listed | not listed |
| `rds:DescribeBlueGreenDeployments` | Grants permission to describe blue green deployments | List | deployment | `aws:ResourceTag/${TagKey}` |
| `rds:DescribeCertificates` | Grants permission to list the set of CA certificates provided by Amazon RDS for this AWS account | List | not listed | not listed |
| `rds:DescribeDBCapacityReservations` | Grants permission to return information about DB capacity reservations | List | db-capacity-reservation | `aws:ResourceTag/${TagKey}` |
| `rds:DescribeDBClusterAutomatedBackups` | Grants permission to return a list of cluster automated backups for both current and deleted clusters | List | cluster, cluster-auto-backup | `aws:ResourceTag/${TagKey}`, `rds:cluster-tag/${TagKey}` |
| `rds:DescribeDBClusterBacktracks` | Grants permission to return information about backtracks for a DB cluster | List | cluster\* | `aws:ResourceTag/${TagKey}`, `rds:cluster-tag/${TagKey}` |
| `rds:DescribeDBClusterEndpoints` | Grants permission to return information about endpoints for an Amazon Aurora DB cluster | List | cluster, cluster-endpoint | `aws:ResourceTag/${TagKey}`, `rds:cluster-tag/${TagKey}` |
| `rds:DescribeDBClusterParameterGroups` | Grants permission to return a list of DBClusterParameterGroup descriptions | List | cluster-pg | `aws:ResourceTag/${TagKey}`, `rds:cluster-pg-tag/${TagKey}` |
| `rds:DescribeDBClusterParameters` | Grants permission to return the detailed parameter list for a particular DB cluster parameter group | List | cluster-pg\* | `aws:ResourceTag/${TagKey}`, `rds:cluster-pg-tag/${TagKey}` |
| `rds:DescribeDBClusterSnapshotAttributes` | Grants permission to return a list of DB cluster snapshot attribute names and values for a manual DB cluster snapshot | List | cluster-snapshot\* | `aws:ResourceTag/${TagKey}`, `rds:cluster-snapshot-tag/${TagKey}` |
| `rds:DescribeDBClusterSnapshots` | Grants permission to return information about DB cluster snapshots | List | cluster, cluster-snapshot | `aws:ResourceTag/${TagKey}`, `rds:cluster-tag/${TagKey}`, `rds:cluster-snapshot-tag/${TagKey}` |
| `rds:DescribeDBClusters` | Grants permission to return information about provisioned Aurora DB clusters or DocumentDB clusters | List | cluster | `aws:ResourceTag/${TagKey}`, `rds:cluster-tag/${TagKey}` |
| `rds:DescribeDBEngineVersions` | Grants permission to return a list of the available DB engines | List | not listed | not listed |
| `rds:DescribeDBInstanceAutomatedBackups` | Grants permission to return a list of automated backups for both current and deleted instances | List | auto-backup, db | `aws:ResourceTag/${TagKey}`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:db-tag/${TagKey}`, `rds:MultiAz`, `rds:Piops`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:Vpc` |
| `rds:DescribeDBInstances` | Grants permission to return information about provisioned RDS instances | List | db | `aws:ResourceTag/${TagKey}`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:db-tag/${TagKey}`, `rds:MultiAz`, `rds:Piops`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:Vpc` |
| `rds:DescribeDBLogFiles` | Grants permission to return a list of DB log files for the DB instance | List | db\* | `aws:ResourceTag/${TagKey}`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:db-tag/${TagKey}`, `rds:MultiAz`, `rds:Piops`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:Vpc` |
| `rds:DescribeDBMajorEngineVersions` | Grants permission to return information specific for each DB major engine versions | List | not listed | not listed |
| `rds:DescribeDBParameterGroups` | Grants permission to return a list of DBParameterGroup descriptions | List | pg | `aws:ResourceTag/${TagKey}`, `rds:pg-tag/${TagKey}` |
| `rds:DescribeDBParameters` | Grants permission to return the detailed parameter list for a particular DB parameter group | List | pg\* | `aws:ResourceTag/${TagKey}`, `rds:pg-tag/${TagKey}` |
| `rds:DescribeDBProxies` | Grants permission to view proxies | List | proxy | `aws:ResourceTag/${TagKey}` |
| `rds:DescribeDBProxyEndpoints` | Grants permission to view proxy endpoints | List | proxy, proxy-endpoint | `aws:ResourceTag/${TagKey}` |
| `rds:DescribeDBProxyTargetGroups` | Grants permission to view database proxy target group details | List | proxy\* | `aws:ResourceTag/${TagKey}` |
| `rds:DescribeDBProxyTargets` | Grants permission to view database proxy target details | List | proxy\*, target-group\* | `aws:ResourceTag/${TagKey}` |
| `rds:DescribeDBRecommendations` | Grants permission to list recommendation details | List | not listed | not listed |
| `rds:DescribeDBSecurityGroups` | Grants permission to return a list of DBSecurityGroup descriptions | List | secgrp | `aws:ResourceTag/${TagKey}`, `rds:secgrp-tag/${TagKey}` |
| `rds:DescribeDBShardGroups` | Grants permission to return information about all Aurora Limitless Database DB shard groups for this account. You can filter by shard group(s) | List | shardgrp | `aws:ResourceTag/${TagKey}` |
| `rds:DescribeDBSnapshotAttributes` | Grants permission to return a list of DB snapshot attribute names and values for a manual DB snapshot | List | snapshot\* | `aws:ResourceTag/${TagKey}`, `rds:snapshot-tag/${TagKey}` |
| `rds:DescribeDBSnapshotTenantDatabases` | Grants permission to return information about tenant databases in DB snapshots. You can filter by Region or snapshot | List | db, snapshot, snapshot-tenant-database | `aws:ResourceTag/${TagKey}`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:db-tag/${TagKey}`, `rds:MultiAz`, `rds:Piops`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:Vpc`, `rds:snapshot-tag/${TagKey}` |
| `rds:DescribeDBSnapshots` | Grants permission to return information about DB snapshots | List | db, snapshot | `aws:ResourceTag/${TagKey}`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:db-tag/${TagKey}`, `rds:MultiAz`, `rds:Piops`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:Vpc`, `rds:snapshot-tag/${TagKey}` |
| `rds:DescribeDBSubnetGroups` | Grants permission to return a list of DBSubnetGroup descriptions | List | subgrp | `aws:ResourceTag/${TagKey}`, `rds:subgrp-tag/${TagKey}` |
| `rds:DescribeEngineDefaultClusterParameters` | Grants permission to return the default engine and system parameter information for the cluster database engine | List | not listed | not listed |
| `rds:DescribeEngineDefaultParameters` | Grants permission to return the default engine and system parameter information for the specified database engine | List | not listed | not listed |
| `rds:DescribeEventCategories` | Grants permission to display a list of categories for all event source types, or, if specified, for a specified source type | List | not listed | not listed |
| `rds:DescribeEventSubscriptions` | Grants permission to list all the subscription descriptions for a customer account | List | es | `aws:ResourceTag/${TagKey}`, `rds:es-tag/${TagKey}` |
| `rds:DescribeEvents` | Grants permission to return events related to DB instances, DB security groups, DB snapshots, and DB parameter groups for the past 14 days | List | not listed | not listed |
| `rds:DescribeExportTasks` | Grants permission to return information about the export tasks | List | cluster, cluster-snapshot, snapshot | `aws:ResourceTag/${TagKey}`, `rds:cluster-tag/${TagKey}`, `rds:cluster-snapshot-tag/${TagKey}`, `rds:snapshot-tag/${TagKey}` |
| `rds:DescribeGlobalClusters` | Grants permission to return information about Aurora global database clusters or DocumentDB global database clusters | List | global-cluster | `aws:ResourceTag/${TagKey}` |
| `rds:DescribeIntegrations` | Grants permission to describe an Aurora zero-ETL integration with Redshift | List | integration | `aws:ResourceTag/${TagKey}` |
| `rds:DescribeOptionGroupOptions` | Grants permission to describe all available options | List | not listed | not listed |
| `rds:DescribeOptionGroups` | Grants permission to describe the available option groups | List | og | `aws:ResourceTag/${TagKey}`, `rds:og-tag/${TagKey}` |
| `rds:DescribeOrderableDBInstanceOptions` | Grants permission to return a list of orderable DB instance options for the specified engine | List | not listed | not listed |
| `rds:DescribePendingMaintenanceActions` | Grants permission to return a list of resources (for example, DB instances) that have at least one pending maintenance action | List | cluster, db | `aws:ResourceTag/${TagKey}`, `rds:cluster-tag/${TagKey}`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:db-tag/${TagKey}`, `rds:MultiAz`, `rds:Piops`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:Vpc` |
| `rds:DescribeReservedDBInstances` | Grants permission to return information about reserved DB instances for this account, or about a specified reserved DB instance | List | ri | `aws:ResourceTag/${TagKey}`, `rds:ri-tag/${TagKey}` |
| `rds:DescribeReservedDBInstancesOfferings` | Grants permission to list available reserved DB instance offerings | List | not listed | not listed |
| `rds:DescribeSourceRegions` | Grants permission to return a list of the source AWS Regions where the current AWS Region can create a Read Replica or copy a DB snapshot from | List | not listed | not listed |
| `rds:DescribeTenantDatabases` | Grants permission to return information about provisioned tenant databases. You can filter by Region or snapshot | List | db, tenant-database | `aws:ResourceTag/${TagKey}`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:db-tag/${TagKey}`, `rds:MultiAz`, `rds:Piops`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:Vpc` |
| `rds:DescribeValidDBInstanceModifications` | Grants permission to list available modifications you can make to your DB instance | List | db\* | `aws:ResourceTag/${TagKey}`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:db-tag/${TagKey}`, `rds:MultiAz`, `rds:Piops`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:Vpc` |
| `rds:DisableHttpEndpoint` | Grants permission to disable http endpoint for a DB cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `rds:cluster-tag/${TagKey}` |
| `rds:DownloadCompleteDBLogFile` | Grants permission to download specified log file | Read | db\* | `aws:ResourceTag/${TagKey}`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:db-tag/${TagKey}`, `rds:MultiAz`, `rds:Piops`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:Vpc` |
| `rds:DownloadDBLogFilePortion` | Grants permission to download all or a portion of the specified log file, up to 1 MB in size | Read | db\* | `aws:ResourceTag/${TagKey}`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:db-tag/${TagKey}`, `rds:MultiAz`, `rds:Piops`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:Vpc` |
| `rds:EnableHttpEndpoint` | Grants permission to enable http endpoint for a DB cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `rds:cluster-tag/${TagKey}` |
| `rds:FailoverDBCluster` | Grants permission to force a failover for a DB cluster | Write | cluster\*, db | `aws:ResourceTag/${TagKey}`, `rds:cluster-tag/${TagKey}`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:db-tag/${TagKey}`, `rds:MultiAz`, `rds:Piops`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:Vpc` |
| `rds:FailoverGlobalCluster` | Grants permission to failover a global cluster | Write | cluster\*, global-cluster\* | `aws:ResourceTag/${TagKey}`, `rds:cluster-tag/${TagKey}` |
| `rds:ListTagsForResource` | Grants permission to list all tags on an Amazon RDS resource | Read | auto-backup, cev, cluster, cluster-auto-backup, cluster-endpoint, cluster-pg, cluster-snapshot, db, db-capacity-reservation, es, global-cluster, integration, og, pg, proxy, proxy-endpoint, ri, secgrp, shardgrp, snapshot, snapshot-tenant-database, subgrp, target-group, tenant-database | `aws:ResourceTag/${TagKey}`, `rds:cluster-tag/${TagKey}`, `rds:cluster-pg-tag/${TagKey}`, `rds:cluster-snapshot-tag/${TagKey}`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:db-tag/${TagKey}`, `rds:MultiAz`, `rds:Piops`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:Vpc`, `rds:es-tag/${TagKey}`, `rds:og-tag/${TagKey}`, `rds:pg-tag/${TagKey}`, `rds:ri-tag/${TagKey}`, `rds:secgrp-tag/${TagKey}`, `rds:snapshot-tag/${TagKey}`, `rds:subgrp-tag/${TagKey}` |
| `rds:ModifyActivityStream` | Grants permission to modify a database activity stream | Write | db\* | `aws:ResourceTag/${TagKey}`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:db-tag/${TagKey}`, `rds:MultiAz`, `rds:Piops`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:Vpc` |
| `rds:ModifyCertificates` | Grants permission to modify the system-default Secure Sockets Layer/Transport Layer Security (SSL/TLS) certificate for Amazon RDS for new DB instances | Write | not listed | not listed |
| `rds:ModifyCurrentDBClusterCapacity` | Grants permission to modify current cluster capacity for an Amazon Aurora Serverless DB cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `rds:cluster-tag/${TagKey}` |
| `rds:ModifyCustomDBEngineVersion` | Grants permission to modify an existing custom engine version | Write | cev\* | `aws:ResourceTag/${TagKey}` |
| `rds:ModifyDBCapacityReservation` | Grants permission to modify settings for a DB capacity reservation | Write | db-capacity-reservation\* | `aws:ResourceTag/${TagKey}` |
| `rds:ModifyDBCluster` | Grants permission to modify a setting for an Amazon Aurora DB cluster or Amazon DocumentDB cluster | Write | cluster\*, cluster-pg, og, pg, subgrp | `aws:ResourceTag/${TagKey}`, `rds:cluster-tag/${TagKey}`, `rds:DatabaseClass`, `rds:ManageMasterUserPassword`, `rds:Piops`, `rds:StorageSize`, `rds:cluster-pg-tag/${TagKey}`, `rds:og-tag/${TagKey}`, `rds:pg-tag/${TagKey}`, `rds:subgrp-tag/${TagKey}` |
| `rds:ModifyDBClusterEndpoint` | Grants permission to modify the properties of an endpoint in an Amazon Aurora DB cluster or Amazon DocumentDB cluster | Write | cluster-endpoint\* | `aws:ResourceTag/${TagKey}` |
| `rds:ModifyDBClusterParameterGroup` | Grants permission to modify the parameters of a DB cluster parameter group | Write | cluster-pg\* | `aws:ResourceTag/${TagKey}`, `rds:cluster-pg-tag/${TagKey}` |
| `rds:ModifyDBClusterSnapshotAttribute` | Grants permission to add an attribute and values to, or removes an attribute and values from, a manual DB cluster snapshot | Write | cluster-snapshot\* | `aws:ResourceTag/${TagKey}`, `rds:cluster-snapshot-tag/${TagKey}` |
| `rds:ModifyDBInstance` | Grants permission to modify settings for a DB instance | Write | db\*, db-capacity-reservation, og, pg, secgrp, subgrp | `aws:ResourceTag/${TagKey}`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:db-tag/${TagKey}`, `rds:ManageMasterUserPassword`, `rds:MultiAz`, `rds:Piops`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:Vpc`, `rds:og-tag/${TagKey}`, `rds:pg-tag/${TagKey}`, `rds:secgrp-tag/${TagKey}`, `rds:subgrp-tag/${TagKey}` |
| `rds:ModifyDBParameterGroup` | Grants permission to modify the parameters of a DB parameter group | Write | pg\* | `aws:ResourceTag/${TagKey}`, `rds:pg-tag/${TagKey}` |
| `rds:ModifyDBProxy` | Grants permission to modify database proxy | Write | proxy\* | `aws:ResourceTag/${TagKey}` |
| `rds:ModifyDBProxyEndpoint` | Grants permission to modify database proxy endpoint | Write | proxy-endpoint\* | `aws:ResourceTag/${TagKey}` |
| `rds:ModifyDBProxyTargetGroup` | Grants permission to modify target group for a database proxy | Write | target-group\* | `aws:ResourceTag/${TagKey}` |
| `rds:ModifyDBRecommendation` | Grants permission to modify recommendation | Write | not listed | not listed |
| `rds:ModifyDBShardGroup` | Grants permission to modify properties of an Aurora Limitless Database DB shard group | Write | shardgrp\* | `aws:ResourceTag/${TagKey}` |
| `rds:ModifyDBSnapshot` | Grants permission to update a manual DB snapshot, which can be encrypted or not encrypted, with a new engine version | Write | og, snapshot\* | `aws:ResourceTag/${TagKey}`, `rds:og-tag/${TagKey}`, `rds:snapshot-tag/${TagKey}` |
| `rds:ModifyDBSnapshotAttribute` | Grants permission to add an attribute and values to, or removes an attribute and values from, a manual DB snapshot | Write | snapshot\* | `aws:ResourceTag/${TagKey}`, `rds:snapshot-tag/${TagKey}` |
| `rds:ModifyDBSubnetGroup` | Grants permission to modify an existing DB subnet group | Write | subgrp\* | `aws:ResourceTag/${TagKey}`, `rds:subgrp-tag/${TagKey}` |
| `rds:ModifyEventSubscription` | Grants permission to modify an existing RDS event notification subscription | Write | es\* | `aws:ResourceTag/${TagKey}`, `rds:es-tag/${TagKey}` |
| `rds:ModifyGlobalCluster` | Grants permission to modify a setting for an Amazon Aurora global cluster or Amazon DocumentDB global cluster | Write | global-cluster\* | `aws:ResourceTag/${TagKey}` |
| `rds:ModifyIntegration` | Grants permission to modify an Aurora zero-ETL integration with Redshift | Write | integration\* | `aws:ResourceTag/${TagKey}` |
| `rds:ModifyOptionGroup` | Grants permission to modify an existing option group | Write | og\* | `aws:ResourceTag/${TagKey}`, `rds:og-tag/${TagKey}` |
| `rds:ModifyTenantDatabase` | Grants permission to modify a tenant database | Write | db\*, tenant-database\* | `aws:ResourceTag/${TagKey}`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:db-tag/${TagKey}`, `rds:ManageMasterUserPassword`, `rds:MultiAz`, `rds:Piops`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:TenantDatabaseName`, `rds:Vpc` |
| `rds:PromoteReadReplica` | Grants permission to promote a Read Replica DB instance to a standalone DB instance | Write | db\* | `aws:ResourceTag/${TagKey}`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:db-tag/${TagKey}`, `rds:MultiAz`, `rds:Piops`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:Vpc` |
| `rds:PromoteReadReplicaDBCluster` | Grants permission to promote a Read Replica DB cluster to a standalone DB cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `rds:cluster-tag/${TagKey}` |
| `rds:PurchaseReservedDBInstancesOffering` | Grants permission to purchase a reserved DB instance offering | Write | ri\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `rds:req-tag/${TagKey}`, `rds:ri-tag/${TagKey}` |
| `rds:RebootDBCluster` | Grants permission to reboot a previously provisioned DB cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `rds:cluster-tag/${TagKey}` |
| `rds:RebootDBInstance` | Grants permission to restart the database engine service | Write | db\* | `aws:ResourceTag/${TagKey}`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:db-tag/${TagKey}`, `rds:MultiAz`, `rds:Piops`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:Vpc` |
| `rds:RebootDBShardGroup` | Grants permission to reboot an Aurora Limitless Database DB shard group | Write | shardgrp\* | `aws:ResourceTag/${TagKey}` |
| `rds:RegisterDBProxyTargets` | Grants permission to add targets to a database proxy target group | Write | db, target-group\* | `aws:ResourceTag/${TagKey}`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:db-tag/${TagKey}`, `rds:MultiAz`, `rds:Piops`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:Vpc` |
| `rds:RemoveFromGlobalCluster` | Grants permission to detach an Aurora secondary cluster from an Aurora global database cluster or DocumentDB global cluster | Write | cluster\*, global-cluster\* | `aws:ResourceTag/${TagKey}`, `rds:cluster-tag/${TagKey}` |
| `rds:RemoveRoleFromDBCluster` | Grants permission to disassociate an AWS Identity and Access Management (IAM) role from an Amazon Aurora DB cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `rds:cluster-tag/${TagKey}` |
| `rds:RemoveRoleFromDBInstance` | Grants permission to disassociate an AWS Identity and Access Management (IAM) role from a DB instance | Write | db\* | `aws:ResourceTag/${TagKey}`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:db-tag/${TagKey}`, `rds:MultiAz`, `rds:Piops`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:Vpc` |
| `rds:RemoveSourceIdentifierFromSubscription` | Grants permission to remove a source identifier from an existing RDS event notification subscription | Write | es\* | `aws:ResourceTag/${TagKey}`, `rds:es-tag/${TagKey}` |
| `rds:RemoveTagsFromResource` | Grants permission to remove metadata tags from an Amazon RDS resource | Tagging, Write | auto-backup, cev, cluster, cluster-auto-backup, cluster-endpoint, cluster-pg, cluster-snapshot, db, db-capacity-reservation, deployment, es, global-cluster, integration, og, pg, proxy, proxy-endpoint, ri, secgrp, shardgrp, snapshot, snapshot-tenant-database, subgrp, target-group, tenant-database | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `rds:req-tag/${TagKey}`, `rds:cluster-tag/${TagKey}`, `rds:cluster-pg-tag/${TagKey}`, `rds:cluster-snapshot-tag/${TagKey}`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:db-tag/${TagKey}`, `rds:MultiAz`, `rds:Piops`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:Vpc`, `rds:es-tag/${TagKey}`, `rds:og-tag/${TagKey}`, `rds:pg-tag/${TagKey}`, `rds:ri-tag/${TagKey}`, `rds:secgrp-tag/${TagKey}`, `rds:snapshot-tag/${TagKey}`, `rds:subgrp-tag/${TagKey}` |
| `rds:ResetDBClusterParameterGroup` | Grants permission to modify the parameters of a DB cluster parameter group to the default value | Write | cluster-pg\* | `aws:ResourceTag/${TagKey}`, `rds:cluster-pg-tag/${TagKey}` |
| `rds:ResetDBParameterGroup` | Grants permission to modify the parameters of a DB parameter group to the engine/system default value | Write | pg\* | `aws:ResourceTag/${TagKey}`, `rds:pg-tag/${TagKey}` |
| `rds:RestoreDBClusterFromS3` | Grants permission to create an Amazon Aurora DB cluster from data stored in an Amazon S3 bucket | Write | cluster\*, cluster-pg\*, og\*, subgrp\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `rds:cluster-tag/${TagKey}`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:ManageMasterUserPassword`, `rds:req-tag/${TagKey}`, `rds:StorageEncrypted`, `rds:VpcNetworkingEnabled`, `rds:cluster-pg-tag/${TagKey}`, `rds:og-tag/${TagKey}`, `rds:subgrp-tag/${TagKey}` |
| `rds:RestoreDBClusterFromSnapshot` | Grants permission to create a new DB cluster from a DB cluster snapshot | Write | cluster\*, cluster-pg\*, cluster-snapshot, og\*, snapshot, subgrp\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `rds:cluster-tag/${TagKey}`, `rds:DatabaseClass`, `rds:Piops`, `rds:req-tag/${TagKey}`, `rds:StorageSize`, `rds:VpcNetworkingEnabled`, `rds:cluster-pg-tag/${TagKey}`, `rds:cluster-snapshot-tag/${TagKey}`, `rds:og-tag/${TagKey}`, `rds:snapshot-tag/${TagKey}`, `rds:subgrp-tag/${TagKey}` |
| `rds:RestoreDBClusterToPointInTime` | Grants permission to restore a DB cluster to an arbitrary point in time | Write | cluster\*, cluster-auto-backup, cluster-pg\*, og\*, subgrp\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `rds:cluster-tag/${TagKey}`, `rds:DatabaseClass`, `rds:Piops`, `rds:req-tag/${TagKey}`, `rds:StorageSize`, `rds:VpcNetworkingEnabled`, `rds:cluster-pg-tag/${TagKey}`, `rds:og-tag/${TagKey}`, `rds:subgrp-tag/${TagKey}` |
| `rds:RestoreDBInstanceFromDBSnapshot` | Grants permission to create a new DB instance from a DB snapshot | Write | cluster-snapshot, db\*, db-capacity-reservation, og\*, pg\*, snapshot, subgrp\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `rds:BackupTarget`, `rds:cluster-snapshot-tag/${TagKey}`, `rds:ManageMasterUserPassword`, `rds:PubliclyAccessible`, `rds:req-tag/${TagKey}`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:db-tag/${TagKey}`, `rds:MultiAz`, `rds:Piops`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:Vpc`, `rds:og-tag/${TagKey}`, `rds:pg-tag/${TagKey}`, `rds:snapshot-tag/${TagKey}`, `rds:subgrp-tag/${TagKey}` |
| `rds:RestoreDBInstanceFromS3` | Grants permission to create a new DB instance from an Amazon S3 bucket | Write | db\*, db-capacity-reservation, og\*, pg\*, secgrp, subgrp\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:db-tag/${TagKey}`, `rds:ManageMasterUserPassword`, `rds:MultiAz`, `rds:Piops`, `rds:PubliclyAccessible`, `rds:req-tag/${TagKey}`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:Vpc`, `rds:og-tag/${TagKey}`, `rds:pg-tag/${TagKey}`, `rds:secgrp-tag/${TagKey}`, `rds:subgrp-tag/${TagKey}` |
| `rds:RestoreDBInstanceToPointInTime` | Grants permission to restore a DB instance to an arbitrary point in time | Write | auto-backup, db\*, db-capacity-reservation, og\*, pg\*, subgrp\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `rds:BackupTarget`, `rds:ManageMasterUserPassword`, `rds:PubliclyAccessible`, `rds:req-tag/${TagKey}`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:db-tag/${TagKey}`, `rds:MultiAz`, `rds:Piops`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:Vpc`, `rds:og-tag/${TagKey}`, `rds:pg-tag/${TagKey}`, `rds:subgrp-tag/${TagKey}` |
| `rds:RevokeDBSecurityGroupIngress` | Grants permission to revoke ingress from a DBSecurityGroup for previously authorized IP ranges or EC2 or VPC Security Groups | Write | secgrp\* | `aws:ResourceTag/${TagKey}`, `rds:secgrp-tag/${TagKey}` |
| `rds:StartActivityStream` | Grants permission to start Activity Stream | Write | cluster, db | `aws:ResourceTag/${TagKey}`, `rds:cluster-tag/${TagKey}`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:db-tag/${TagKey}`, `rds:MultiAz`, `rds:Piops`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:Vpc` |
| `rds:StartDBCluster` | Grants permission to start the DB cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `rds:cluster-tag/${TagKey}` |
| `rds:StartDBInstance` | Grants permission to start the DB instance | Write | db\*, db-capacity-reservation | `aws:ResourceTag/${TagKey}`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:db-tag/${TagKey}`, `rds:MultiAz`, `rds:Piops`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:Vpc` |
| `rds:StartDBInstanceAutomatedBackupsReplication` | Grants permission to start replication of automated backups to a different AWS Region | Write | auto-backup\*, db\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `rds:req-tag/${TagKey}`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:db-tag/${TagKey}`, `rds:MultiAz`, `rds:Piops`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:Vpc` |
| `rds:StartExportTask` | Grants permission to start a new Export task for a DB snapshot | Write | cluster, cluster-snapshot, snapshot | `aws:ResourceTag/${TagKey}`, `rds:cluster-tag/${TagKey}`, `rds:cluster-snapshot-tag/${TagKey}`, `rds:snapshot-tag/${TagKey}` |
| `rds:StopActivityStream` | Grants permission to stop Activity Stream | Write | cluster, db | `aws:ResourceTag/${TagKey}`, `rds:cluster-tag/${TagKey}`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:db-tag/${TagKey}`, `rds:MultiAz`, `rds:Piops`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:Vpc` |
| `rds:StopDBCluster` | Grants permission to stop the DB cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `rds:cluster-tag/${TagKey}` |
| `rds:StopDBInstance` | Grants permission to stop the DB instance | Write | db\*, snapshot | `aws:ResourceTag/${TagKey}`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:db-tag/${TagKey}`, `rds:MultiAz`, `rds:Piops`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:Vpc`, `rds:snapshot-tag/${TagKey}` |
| `rds:StopDBInstanceAutomatedBackupsReplication` | Grants permission to stop automated backup replication for a DB instance | Write | db\* | `aws:ResourceTag/${TagKey}`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:db-tag/${TagKey}`, `rds:MultiAz`, `rds:Piops`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:Vpc` |
| `rds:SwitchoverBlueGreenDeployment` | Grants permission to switch a blue-green deployment from source instance or cluster to target | Write | deployment\* | `aws:ResourceTag/${TagKey}` |
| `rds:SwitchoverGlobalCluster` | Grants permission to switchover a global cluster | Write | cluster\*, global-cluster\* | `aws:ResourceTag/${TagKey}`, `rds:cluster-tag/${TagKey}` |
| `rds:SwitchoverReadReplica` | Grants permission to switch over a read replica, making it the new primary database | Write | db\* | `aws:ResourceTag/${TagKey}`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:db-tag/${TagKey}`, `rds:MultiAz`, `rds:Piops`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:Vpc` |
| `rds:CopyCustomDBEngineVersion` | Grants permission to copy a custom engine version | Write | cev\* | `aws:ResourceTag/${TagKey}` |
| `rds:CrossRegionCommunication` | Grants permission to access a resource in the remote Region when executing cross-Region operations, such as cross-Region snapshot copy or cross-Region read replica creation | Write | cluster-snapshot, db, snapshot | `aws:ResourceTag/${TagKey}`, `rds:cluster-snapshot-tag/${TagKey}`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:db-tag/${TagKey}`, `rds:MultiAz`, `rds:Piops`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:Vpc`, `rds:snapshot-tag/${TagKey}` |
| `rds:DescribeRecommendationGroups` | Grants permission to return information about recommendation groups | Read | not listed | not listed |
| `rds:DescribeRecommendations` | Grants permission to return information about recommendations | Read | not listed | not listed |
| `rds:DescribeSchemas` | Grants permission to return the database schema metadata of an RDS resource that is opted in to AWS Schema Catalog schema discovery | Read | not listed | not listed |
| `rds:DisableInternetAccessGateway` | Grants permission to disable Internet Access Gateway for a DB cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `rds:cluster-tag/${TagKey}` |
| `rds:DisableVpcNetworking` | Grants permission to disable VPC networking for a DB cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `rds:cluster-tag/${TagKey}` |
| `rds:EnableInternetAccessGateway` | Grants permission to enable Internet Access Gateway for a DB cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `rds:cluster-tag/${TagKey}` |
| `rds:EnableVpcNetworking` | Grants permission to enable VPC networking for a DB cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `rds:cluster-tag/${TagKey}` |
| `rds:ModifyRecommendation` | Grants permission to modify recommendation | Write | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `auto-backup` | `arn:${Partition}:rds:${Region}:${Account}:auto-backup:${DbInstanceAutomatedBackupId}` | `aws:ResourceTag/${TagKey}` |
| `cev` | `arn:${Partition}:rds:${Region}:${Account}:cev:${Engine}/${EngineVersion}/${CustomDbEngineVersionId}` | `aws:ResourceTag/${TagKey}` |
| `cluster` | `arn:${Partition}:rds:${Region}:${Account}:cluster:${DbClusterInstanceName}` | `aws:ResourceTag/${TagKey}`, `rds:cluster-tag/${TagKey}` |
| `cluster-auto-backup` | `arn:${Partition}:rds:${Region}:${Account}:cluster-auto-backup:${DbClusterAutomatedBackupId}` | `aws:ResourceTag/${TagKey}` |
| `cluster-endpoint` | `arn:${Partition}:rds:${Region}:${Account}:cluster-endpoint:${DbClusterEndpoint}` | `aws:ResourceTag/${TagKey}` |
| `cluster-pg` | `arn:${Partition}:rds:${Region}:${Account}:cluster-pg:${ClusterParameterGroupName}` | `aws:ResourceTag/${TagKey}`, `rds:cluster-pg-tag/${TagKey}` |
| `cluster-snapshot` | `arn:${Partition}:rds:${Region}:${Account}:cluster-snapshot:${ClusterSnapshotName}` | `aws:ResourceTag/${TagKey}`, `rds:cluster-snapshot-tag/${TagKey}` |
| `db` | `arn:${Partition}:rds:${Region}:${Account}:db:${DbInstanceName}` | `aws:ResourceTag/${TagKey}`, `rds:DatabaseClass`, `rds:DatabaseEngine`, `rds:DatabaseName`, `rds:MultiAz`, `rds:Piops`, `rds:StorageEncrypted`, `rds:StorageSize`, `rds:Vpc`, `rds:db-tag/${TagKey}` |
| `db-capacity-reservation` | `arn:${Partition}:rds:${Region}:${Account}:db-capacity-reservation:${DBCapacityReservationIdentifier}` | `aws:ResourceTag/${TagKey}` |
| `deployment` | `arn:${Partition}:rds:${Region}:${Account}:deployment:${BlueGreenDeploymentIdentifier}` | `aws:ResourceTag/${TagKey}` |
| `es` | `arn:${Partition}:rds:${Region}:${Account}:es:${SubscriptionName}` | `aws:ResourceTag/${TagKey}`, `rds:es-tag/${TagKey}` |
| `global-cluster` | `arn:${Partition}:rds::${Account}:global-cluster:${GlobalCluster}` | `aws:ResourceTag/${TagKey}` |
| `integration` | `arn:${Partition}:rds:${Region}:${Account}:integration:${IntegrationIdentifier}` | `aws:ResourceTag/${TagKey}` |
| `og` | `arn:${Partition}:rds:${Region}:${Account}:og:${OptionGroupName}` | `aws:ResourceTag/${TagKey}`, `rds:og-tag/${TagKey}` |
| `pg` | `arn:${Partition}:rds:${Region}:${Account}:pg:${ParameterGroupName}` | `aws:ResourceTag/${TagKey}`, `rds:pg-tag/${TagKey}` |
| `proxy` | `arn:${Partition}:rds:${Region}:${Account}:db-proxy:${DbProxyId}` | `aws:ResourceTag/${TagKey}` |
| `proxy-endpoint` | `arn:${Partition}:rds:${Region}:${Account}:db-proxy-endpoint:${DbProxyEndpointId}` | `aws:ResourceTag/${TagKey}` |
| `ri` | `arn:${Partition}:rds:${Region}:${Account}:ri:${ReservedDbInstanceName}` | `aws:ResourceTag/${TagKey}`, `rds:ri-tag/${TagKey}` |
| `secgrp` | `arn:${Partition}:rds:${Region}:${Account}:secgrp:${SecurityGroupName}` | `aws:ResourceTag/${TagKey}`, `rds:secgrp-tag/${TagKey}` |
| `shardgrp` | `arn:${Partition}:rds:${Region}:${Account}:shard-group:${DbShardGroupResourceId}` | `aws:ResourceTag/${TagKey}` |
| `snapshot` | `arn:${Partition}:rds:${Region}:${Account}:snapshot:${SnapshotName}` | `aws:ResourceTag/${TagKey}`, `rds:snapshot-tag/${TagKey}` |
| `snapshot-tenant-database` | `arn:${Partition}:rds:${Region}:${Account}:snapshot-tenant-database:${SnapshotName}:${TenantResourceId}` | `aws:ResourceTag/${TagKey}` |
| `subgrp` | `arn:${Partition}:rds:${Region}:${Account}:subgrp:${SubnetGroupName}` | `aws:ResourceTag/${TagKey}`, `rds:subgrp-tag/${TagKey}` |
| `target-group` | `arn:${Partition}:rds:${Region}:${Account}:target-group:${TargetGroupId}` | `aws:ResourceTag/${TagKey}` |
| `tenant-database` | `arn:${Partition}:rds:${Region}:${Account}:tenant-database:${TenantResourceId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the set of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the set of tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the set of tag keys in the request | ArrayOfString |
| `rds:BackupTarget` | Filters access by the type of backup target. One of: region, outposts | String |
| `rds:CopyOptionGroup` | Filters access by the value that specifies whether the CopyDBSnapshot action requires copying the DB option group | Bool |
| `rds:DatabaseClass` | Filters access by the type of DB instance class | String |
| `rds:DatabaseEngine` | Filters access by the database engine. For possible values refer to the engine parameter in CreateDBInstance API | String |
| `rds:DatabaseName` | Filters access by the user-defined name of the database on the DB instance | String |
| `rds:EndpointType` | Filters access by the type of the endpoint. One of: READER, WRITER, CUSTOM | String |
| `rds:ManageMasterUserPassword` | Filters access by the value that specifies whether RDS manages master user password in AWS Secrets Manager for the DB instance or cluster | Bool |
| `rds:MultiAz` | Filters access by the value that specifies whether the DB instance runs in multiple Availability Zones. To indicate that the DB instance is using Multi-AZ, specify true | Bool |
| `rds:Piops` | Filters access by the value that contains the number of Provisioned IOPS (PIOPS) that the instance supports. To indicate a DB instance that does not have PIOPS enabled, specify 0 | Numeric |
| `rds:PubliclyAccessible` | Filters access by the value that specifies whether the DB Instance or DB ShardGroup is publicly accessible | Bool |
| `rds:StorageEncrypted` | Filters access by the value that specifies whether the DB instance storage should be encrypted. To enforce storage encryption, specify true | Bool |
| `rds:StorageSize` | Filters access by the storage volume size (in GB) | Numeric |
| `rds:TagsFromRequest` | Filters access for rds:AddTagsToResource based on whether tags are explicitly specified in the Tags or TagSpecification request parameters. Evaluates to true when tags are provided in these parameters. Evaluates as false when tags are implicitly inherited from source resources | Bool |
| `rds:TenantDatabaseName` | Filters access by the tenant database name in CreateTenantDatabase and by the new tenant database name in ModifyTenantDatabase | String |
| `rds:Vpc` | Filters access by the value that specifies whether the DB instance runs in an Amazon Virtual Private Cloud (Amazon VPC). To indicate that the DB instance runs in an Amazon VPC, specify true | Bool |
| `rds:VpcNetworkingEnabled` | Filters access by the value that specifies whether the DB cluster created by the request uses VPC networking. Evaluates to true when the EnableVPCNetworking request parameter is true or isn't specified. Evaluates to false when EnableVPCNetworking is false, or when WithExpressConfiguration is true and EnableVPCNetworking isn't specified | Bool |
| `rds:cluster-pg-tag/${TagKey}` | Filters access by the tag attached to a DB cluster parameter group | String |
| `rds:cluster-snapshot-tag/${TagKey}` | Filters access by the tag attached to a DB cluster snapshot | String |
| `rds:cluster-tag/${TagKey}` | Filters access by the tag attached to a DB cluster | String |
| `rds:db-tag/${TagKey}` | Filters access by the tag attached to a DB instance | String |
| `rds:es-tag/${TagKey}` | Filters access by the tag attached to an event subscription | String |
| `rds:og-tag/${TagKey}` | Filters access by the tag attached to a DB option group | String |
| `rds:pg-tag/${TagKey}` | Filters access by the tag attached to a DB parameter group | String |
| `rds:req-tag/${TagKey}` | Filters access by the set of tag keys and values that can be used to tag a resource | String |
| `rds:ri-tag/${TagKey}` | Filters access by the tag attached to a reserved DB instance | String |
| `rds:secgrp-tag/${TagKey}` | Filters access by the tag attached to a DB security group | String |
| `rds:snapshot-tag/${TagKey}` | Filters access by the tag attached to a DB snapshot | String |
| `rds:subgrp-tag/${TagKey}` | Filters access by the tag attached to a DB subnet group | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AddSourceIdentifierToSubscription` | `docdb` | `rds:AddSourceIdentifierToSubscription` |
| `AddTagsToResource` | `docdb` | `rds:AddTagsToResource` |
| `ApplyPendingMaintenanceAction` | `docdb` | `rds:ApplyPendingMaintenanceAction` |
| `CopyDBClusterParameterGroup` | `docdb` | `rds:AddTagsToResource`, `rds:CopyDBClusterParameterGroup` |
| `CopyDBClusterSnapshot` | `docdb` | `rds:AddTagsToResource`, `rds:CopyDBClusterSnapshot` |
| `CreateDBCluster` | `docdb` | `rds:AddRoleToDBCluster`, `rds:AddTagsToResource`, `rds:CreateDBCluster`, `rds:CreateDBInstance`, `rds:DisableVpcNetworking`, `rds:EnableInternetAccessGateway`, `iam:PassRole` |
| `CreateDBClusterParameterGroup` | `docdb` | `rds:AddTagsToResource`, `rds:CreateDBClusterParameterGroup` |
| `CreateDBClusterSnapshot` | `docdb` | `rds:AddTagsToResource`, `rds:CreateDBClusterSnapshot` |
| `CreateDBInstance` | `docdb` | `rds:AddTagsToResource`, `rds:CreateDBInstance`, `rds:CreateTenantDatabase`, `iam:PassRole` |
| `CreateDBSubnetGroup` | `docdb` | `rds:AddTagsToResource`, `rds:CreateDBSubnetGroup` |
| `CreateEventSubscription` | `docdb` | `rds:AddTagsToResource`, `rds:CreateEventSubscription` |
| `CreateGlobalCluster` | `docdb` | `rds:AddTagsToResource`, `rds:CreateGlobalCluster` |
| `DeleteDBCluster` | `docdb` | `rds:AddTagsToResource`, `rds:CreateDBClusterSnapshot`, `rds:DeleteDBCluster`, `rds:DeleteDBInstance` |
| `DeleteDBClusterParameterGroup` | `docdb` | `rds:DeleteDBClusterParameterGroup` |
| `DeleteDBClusterSnapshot` | `docdb` | `rds:DeleteDBClusterSnapshot` |
| `DeleteDBInstance` | `docdb` | `rds:AddTagsToResource`, `rds:CreateDBSnapshot`, `rds:DeleteDBInstance`, `rds:DeleteTenantDatabase` |
| `DeleteDBSubnetGroup` | `docdb` | `rds:DeleteDBSubnetGroup` |
| `DeleteEventSubscription` | `docdb` | `rds:DeleteEventSubscription` |
| `DeleteGlobalCluster` | `docdb` | `rds:DeleteGlobalCluster` |
| `DescribeCertificates` | `docdb` | `rds:DescribeCertificates` |
| `DescribeDBClusterParameterGroups` | `docdb` | `rds:DescribeDBClusterParameterGroups` |
| `DescribeDBClusterParameters` | `docdb` | `rds:DescribeDBClusterParameters` |
| `DescribeDBClusterSnapshotAttributes` | `docdb` | `rds:DescribeDBClusterSnapshotAttributes` |
| `DescribeDBClusterSnapshots` | `docdb` | `rds:DescribeDBClusterSnapshots` |
| `DescribeDBClusters` | `docdb` | `rds:DescribeDBClusters` |
| `DescribeDBEngineVersions` | `docdb` | `rds:DescribeDBEngineVersions` |
| `DescribeDBInstances` | `docdb` | `rds:DescribeDBInstances` |
| `DescribeDBSubnetGroups` | `docdb` | `rds:DescribeDBSubnetGroups` |
| `DescribeEngineDefaultClusterParameters` | `docdb` | `rds:DescribeEngineDefaultClusterParameters` |
| `DescribeEventCategories` | `docdb` | `rds:DescribeEventCategories` |
| `DescribeEventSubscriptions` | `docdb` | `rds:DescribeEventSubscriptions` |
| `DescribeEvents` | `docdb` | `rds:DescribeEvents` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_rds.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/security_iam_id-based-policy-examples-create-and-modify-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/security_iam_id-based-policy-examples-create-and-modify-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- Other parts of this prefix: [rds-2.md](rds-2.md).

## Related

- [README](README.md)
