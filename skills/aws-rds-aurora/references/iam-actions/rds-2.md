---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_rds.html
---

# Amazon RDS IAM actions, resources and condition keys (`rds`) (part 2/2)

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

### API operations and the actions they authorize (continued)

| Operation | SDK client | IAM actions |
|---|---|---|
| `DescribeGlobalClusters` | `docdb` | `rds:DescribeGlobalClusters` |
| `DescribeOrderableDBInstanceOptions` | `docdb` | `rds:DescribeOrderableDBInstanceOptions` |
| `DescribePendingMaintenanceActions` | `docdb` | `rds:DescribePendingMaintenanceActions` |
| `FailoverDBCluster` | `docdb` | `rds:FailoverDBCluster` |
| `FailoverGlobalCluster` | `docdb` | `rds:FailoverGlobalCluster` |
| `ListTagsForResource` | `docdb` | `rds:ListTagsForResource` |
| `ModifyDBCluster` | `docdb` | `rds:DisableInternetAccessGateway`, `rds:EnableVpcNetworking`, `rds:ModifyDBCluster`, `rds:ModifyDBInstance`, `iam:PassRole` |
| `ModifyDBClusterParameterGroup` | `docdb` | `rds:ModifyDBClusterParameterGroup` |
| `ModifyDBClusterSnapshotAttribute` | `docdb` | `rds:ModifyDBClusterSnapshotAttribute` |
| `ModifyDBInstance` | `docdb` | `rds:AddTagsToResource`, `rds:CreateTenantDatabase`, `rds:ModifyDBInstance`, `iam:PassRole` |
| `ModifyDBSubnetGroup` | `docdb` | `rds:ModifyDBSubnetGroup` |
| `ModifyEventSubscription` | `docdb` | `rds:ModifyEventSubscription` |
| `ModifyGlobalCluster` | `docdb` | `rds:ModifyGlobalCluster` |
| `RebootDBInstance` | `docdb` | `rds:RebootDBInstance` |
| `RemoveFromGlobalCluster` | `docdb` | `rds:RemoveFromGlobalCluster` |
| `RemoveSourceIdentifierFromSubscription` | `docdb` | `rds:RemoveSourceIdentifierFromSubscription` |
| `RemoveTagsFromResource` | `docdb` | `rds:RemoveTagsFromResource` |
| `ResetDBClusterParameterGroup` | `docdb` | `rds:ResetDBClusterParameterGroup` |
| `RestoreDBClusterFromSnapshot` | `docdb` | `rds:AddRoleToDBCluster`, `rds:AddTagsToResource`, `rds:CreateDBInstance`, `rds:DisableVpcNetworking`, `rds:EnableInternetAccessGateway`, `rds:EnableVpcNetworking`, `rds:RestoreDBClusterFromSnapshot`, `iam:PassRole` |
| `RestoreDBClusterToPointInTime` | `docdb` | `rds:AddRoleToDBCluster`, `rds:AddTagsToResource`, `rds:CreateDBInstance`, `rds:DisableVpcNetworking`, `rds:EnableInternetAccessGateway`, `rds:EnableVpcNetworking`, `rds:RestoreDBClusterToPointInTime`, `iam:PassRole` |
| `StartDBCluster` | `docdb` | `rds:StartDBCluster` |
| `StopDBCluster` | `docdb` | `rds:StopDBCluster` |
| `SwitchoverGlobalCluster` | `docdb` | `rds:SwitchoverGlobalCluster` |
| `AddRoleToDBCluster` | `neptune` | `rds:AddRoleToDBCluster`, `iam:PassRole` |
| `AddSourceIdentifierToSubscription` | `neptune` | `rds:AddSourceIdentifierToSubscription` |
| `AddTagsToResource` | `neptune` | `rds:AddTagsToResource` |
| `ApplyPendingMaintenanceAction` | `neptune` | `rds:ApplyPendingMaintenanceAction` |
| `CopyDBClusterParameterGroup` | `neptune` | `rds:AddTagsToResource`, `rds:CopyDBClusterParameterGroup` |
| `CopyDBClusterSnapshot` | `neptune` | `rds:AddTagsToResource`, `rds:CopyDBClusterSnapshot` |
| `CopyDBParameterGroup` | `neptune` | `rds:AddTagsToResource`, `rds:CopyDBParameterGroup` |
| `CreateDBCluster` | `neptune` | `rds:AddRoleToDBCluster`, `rds:AddTagsToResource`, `rds:CreateDBCluster`, `rds:CreateDBInstance`, `rds:DisableVpcNetworking`, `rds:EnableInternetAccessGateway`, `iam:PassRole` |
| `CreateDBClusterEndpoint` | `neptune` | `rds:AddTagsToResource`, `rds:CreateDBClusterEndpoint` |
| `CreateDBClusterParameterGroup` | `neptune` | `rds:AddTagsToResource`, `rds:CreateDBClusterParameterGroup` |
| `CreateDBClusterSnapshot` | `neptune` | `rds:AddTagsToResource`, `rds:CreateDBClusterSnapshot` |
| `CreateDBInstance` | `neptune` | `rds:AddTagsToResource`, `rds:CreateDBInstance`, `rds:CreateTenantDatabase`, `iam:PassRole` |
| `CreateDBParameterGroup` | `neptune` | `rds:AddTagsToResource`, `rds:CreateDBParameterGroup` |
| `CreateDBSubnetGroup` | `neptune` | `rds:AddTagsToResource`, `rds:CreateDBSubnetGroup` |
| `CreateEventSubscription` | `neptune` | `rds:AddTagsToResource`, `rds:CreateEventSubscription` |
| `CreateGlobalCluster` | `neptune` | `rds:AddTagsToResource`, `rds:CreateGlobalCluster` |
| `DeleteDBCluster` | `neptune` | `rds:AddTagsToResource`, `rds:CreateDBClusterSnapshot`, `rds:DeleteDBCluster`, `rds:DeleteDBInstance` |
| `DeleteDBClusterEndpoint` | `neptune` | `rds:DeleteDBClusterEndpoint` |
| `DeleteDBClusterParameterGroup` | `neptune` | `rds:DeleteDBClusterParameterGroup` |
| `DeleteDBClusterSnapshot` | `neptune` | `rds:DeleteDBClusterSnapshot` |
| `DeleteDBInstance` | `neptune` | `rds:AddTagsToResource`, `rds:CreateDBSnapshot`, `rds:DeleteDBInstance`, `rds:DeleteTenantDatabase` |
| `DeleteDBParameterGroup` | `neptune` | `rds:DeleteDBParameterGroup` |
| `DeleteDBSubnetGroup` | `neptune` | `rds:DeleteDBSubnetGroup` |
| `DeleteEventSubscription` | `neptune` | `rds:DeleteEventSubscription` |
| `DeleteGlobalCluster` | `neptune` | `rds:DeleteGlobalCluster` |
| `DescribeDBClusterEndpoints` | `neptune` | `rds:DescribeDBClusterEndpoints` |
| `DescribeDBClusterParameterGroups` | `neptune` | `rds:DescribeDBClusterParameterGroups` |
| `DescribeDBClusterParameters` | `neptune` | `rds:DescribeDBClusterParameters` |
| `DescribeDBClusterSnapshotAttributes` | `neptune` | `rds:DescribeDBClusterSnapshotAttributes` |
| `DescribeDBClusterSnapshots` | `neptune` | `rds:DescribeDBClusterSnapshots` |
| `DescribeDBClusters` | `neptune` | `rds:DescribeDBClusters` |
| `DescribeDBEngineVersions` | `neptune` | `rds:DescribeDBEngineVersions` |
| `DescribeDBInstances` | `neptune` | `rds:DescribeDBInstances` |
| `DescribeDBParameterGroups` | `neptune` | `rds:DescribeDBParameterGroups` |
| `DescribeDBParameters` | `neptune` | `rds:DescribeDBParameters` |
| `DescribeDBSubnetGroups` | `neptune` | `rds:DescribeDBSubnetGroups` |
| `DescribeEngineDefaultClusterParameters` | `neptune` | `rds:DescribeEngineDefaultClusterParameters` |
| `DescribeEngineDefaultParameters` | `neptune` | `rds:DescribeEngineDefaultParameters` |
| `DescribeEventCategories` | `neptune` | `rds:DescribeEventCategories` |
| `DescribeEventSubscriptions` | `neptune` | `rds:DescribeEventSubscriptions` |
| `DescribeEvents` | `neptune` | `rds:DescribeEvents` |
| `DescribeGlobalClusters` | `neptune` | `rds:DescribeGlobalClusters` |
| `DescribeOrderableDBInstanceOptions` | `neptune` | `rds:DescribeOrderableDBInstanceOptions` |
| `DescribePendingMaintenanceActions` | `neptune` | `rds:DescribePendingMaintenanceActions` |
| `DescribeValidDBInstanceModifications` | `neptune` | `rds:DescribeValidDBInstanceModifications` |
| `FailoverDBCluster` | `neptune` | `rds:FailoverDBCluster` |
| `FailoverGlobalCluster` | `neptune` | `rds:FailoverGlobalCluster` |
| `ListTagsForResource` | `neptune` | `rds:ListTagsForResource` |
| `ModifyDBCluster` | `neptune` | `rds:DisableInternetAccessGateway`, `rds:EnableVpcNetworking`, `rds:ModifyDBCluster`, `rds:ModifyDBInstance`, `iam:PassRole` |
| `ModifyDBClusterEndpoint` | `neptune` | `rds:ModifyDBClusterEndpoint` |
| `ModifyDBClusterParameterGroup` | `neptune` | `rds:ModifyDBClusterParameterGroup` |
| `ModifyDBClusterSnapshotAttribute` | `neptune` | `rds:ModifyDBClusterSnapshotAttribute` |
| `ModifyDBInstance` | `neptune` | `rds:AddTagsToResource`, `rds:CreateTenantDatabase`, `rds:ModifyDBInstance`, `iam:PassRole` |
| `ModifyDBParameterGroup` | `neptune` | `rds:ModifyDBParameterGroup` |
| `ModifyDBSubnetGroup` | `neptune` | `rds:ModifyDBSubnetGroup` |
| `ModifyEventSubscription` | `neptune` | `rds:ModifyEventSubscription` |
| `ModifyGlobalCluster` | `neptune` | `rds:ModifyGlobalCluster` |
| `PromoteReadReplicaDBCluster` | `neptune` | `rds:PromoteReadReplicaDBCluster` |
| `RebootDBInstance` | `neptune` | `rds:RebootDBInstance` |
| `RemoveFromGlobalCluster` | `neptune` | `rds:RemoveFromGlobalCluster` |
| `RemoveRoleFromDBCluster` | `neptune` | `rds:RemoveRoleFromDBCluster`, `iam:PassRole` |
| `RemoveSourceIdentifierFromSubscription` | `neptune` | `rds:RemoveSourceIdentifierFromSubscription` |
| `RemoveTagsFromResource` | `neptune` | `rds:RemoveTagsFromResource` |
| `ResetDBClusterParameterGroup` | `neptune` | `rds:ResetDBClusterParameterGroup` |
| `ResetDBParameterGroup` | `neptune` | `rds:ResetDBParameterGroup` |
| `RestoreDBClusterFromSnapshot` | `neptune` | `rds:AddRoleToDBCluster`, `rds:AddTagsToResource`, `rds:CreateDBInstance`, `rds:DisableVpcNetworking`, `rds:EnableInternetAccessGateway`, `rds:EnableVpcNetworking`, `rds:RestoreDBClusterFromSnapshot`, `iam:PassRole` |
| `RestoreDBClusterToPointInTime` | `neptune` | `rds:AddRoleToDBCluster`, `rds:AddTagsToResource`, `rds:CreateDBInstance`, `rds:DisableVpcNetworking`, `rds:EnableInternetAccessGateway`, `rds:EnableVpcNetworking`, `rds:RestoreDBClusterToPointInTime`, `iam:PassRole` |
| `StartDBCluster` | `neptune` | `rds:StartDBCluster` |
| `StopDBCluster` | `neptune` | `rds:StopDBCluster` |
| `SwitchoverGlobalCluster` | `neptune` | `rds:SwitchoverGlobalCluster` |
| `AddRoleToDBCluster` | `rds` | `rds:AddRoleToDBCluster`, `iam:PassRole` |
| `AddRoleToDBInstance` | `rds` | `rds:AddRoleToDBInstance`, `iam:PassRole` |
| `AddSourceIdentifierToSubscription` | `rds` | `rds:AddSourceIdentifierToSubscription` |
| `AddTagsToResource` | `rds` | `rds:AddTagsToResource` |
| `ApplyPendingMaintenanceAction` | `rds` | `rds:ApplyPendingMaintenanceAction` |
| `AuthorizeDBSecurityGroupIngress` | `rds` | `rds:AuthorizeDBSecurityGroupIngress` |
| `BacktrackDBCluster` | `rds` | `rds:BacktrackDBCluster` |
| `CancelDBCapacityReservation` | `rds` | `rds:CancelDBCapacityReservation` |
| `CancelExportTask` | `rds` | `rds:CancelExportTask` |
| `CopyDBClusterParameterGroup` | `rds` | `rds:AddTagsToResource`, `rds:CopyDBClusterParameterGroup` |
| `CopyDBClusterSnapshot` | `rds` | `rds:AddTagsToResource`, `rds:CopyDBClusterSnapshot` |
| `CopyDBParameterGroup` | `rds` | `rds:AddTagsToResource`, `rds:CopyDBParameterGroup` |
| `CopyDBSnapshot` | `rds` | `rds:AddTagsToResource`, `rds:CopyCustomDBEngineVersion`, `rds:CopyDBSnapshot` |
| `CopyOptionGroup` | `rds` | `rds:AddTagsToResource`, `rds:CopyOptionGroup` |
| `CreateBlueGreenDeployment` | `rds` | `rds:AddTagsToResource`, `rds:CreateBlueGreenDeployment`, `rds:CreateDBCluster`, `rds:CreateDBClusterEndpoint`, `rds:CreateDBInstance`, `rds:CreateDBInstanceReadReplica`, `rds:CreateGlobalCluster`, `iam:PassRole` |
| `CreateCustomDBEngineVersion` | `rds` | `rds:AddTagsToResource`, `rds:CreateCustomDBEngineVersion` |
| `CreateDBCapacityReservation` | `rds` | `rds:AddTagsToResource`, `rds:CreateDBCapacityReservation` |
| `CreateDBCluster` | `rds` | `rds:AddRoleToDBCluster`, `rds:AddTagsToResource`, `rds:CreateDBCluster`, `rds:CreateDBInstance`, `rds:DisableVpcNetworking`, `rds:EnableInternetAccessGateway`, `iam:PassRole` |
| `CreateDBClusterEndpoint` | `rds` | `rds:AddTagsToResource`, `rds:CreateDBClusterEndpoint` |
| `CreateDBClusterParameterGroup` | `rds` | `rds:AddTagsToResource`, `rds:CreateDBClusterParameterGroup` |
| `CreateDBClusterSnapshot` | `rds` | `rds:AddTagsToResource`, `rds:CreateDBClusterSnapshot` |
| `CreateDBInstance` | `rds` | `rds:AddTagsToResource`, `rds:CreateDBInstance`, `rds:CreateTenantDatabase`, `iam:PassRole` |
| `CreateDBInstanceReadReplica` | `rds` | `rds:AddTagsToResource`, `rds:CreateDBInstanceReadReplica`, `rds:CreateTenantDatabase`, `iam:PassRole` |
| `CreateDBParameterGroup` | `rds` | `rds:AddTagsToResource`, `rds:CreateDBParameterGroup` |
| `CreateDBProxy` | `rds` | `rds:AddTagsToResource`, `rds:CreateDBProxy`, `iam:PassRole` |
| `CreateDBProxyEndpoint` | `rds` | `rds:AddTagsToResource`, `rds:CreateDBProxyEndpoint` |
| `CreateDBSecurityGroup` | `rds` | `rds:AddTagsToResource`, `rds:CreateDBSecurityGroup` |
| `CreateDBShardGroup` | `rds` | `rds:AddTagsToResource`, `rds:CreateDBShardGroup` |
| `CreateDBSnapshot` | `rds` | `rds:AddTagsToResource`, `rds:CreateDBSnapshot` |
| `CreateDBSubnetGroup` | `rds` | `rds:AddTagsToResource`, `rds:CreateDBSubnetGroup` |
| `CreateEventSubscription` | `rds` | `rds:AddTagsToResource`, `rds:CreateEventSubscription` |
| `CreateGlobalCluster` | `rds` | `rds:AddTagsToResource`, `rds:CreateGlobalCluster` |
| `CreateIntegration` | `rds` | `rds:AddTagsToResource`, `rds:CreateIntegration` |
| `CreateOptionGroup` | `rds` | `rds:AddTagsToResource`, `rds:CreateOptionGroup` |
| `CreateTenantDatabase` | `rds` | `rds:AddTagsToResource`, `rds:CreateTenantDatabase` |
| `DeleteBlueGreenDeployment` | `rds` | `rds:DeleteBlueGreenDeployment`, `rds:DeleteDBCluster`, `rds:DeleteDBClusterEndpoint`, `rds:DeleteDBInstance`, `rds:DeleteGlobalCluster`, `rds:PromoteReadReplica`, `rds:PromoteReadReplicaDBCluster`, `rds:RemoveFromGlobalCluster` |
| `DeleteCustomDBEngineVersion` | `rds` | `rds:DeleteCustomDBEngineVersion` |
| `DeleteDBCluster` | `rds` | `rds:AddTagsToResource`, `rds:CreateDBClusterSnapshot`, `rds:DeleteDBCluster`, `rds:DeleteDBInstance` |
| `DeleteDBClusterAutomatedBackup` | `rds` | `rds:DeleteDBClusterAutomatedBackup` |
| `DeleteDBClusterEndpoint` | `rds` | `rds:DeleteDBClusterEndpoint` |
| `DeleteDBClusterParameterGroup` | `rds` | `rds:DeleteDBClusterParameterGroup` |
| `DeleteDBClusterSnapshot` | `rds` | `rds:DeleteDBClusterSnapshot` |
| `DeleteDBInstance` | `rds` | `rds:AddTagsToResource`, `rds:CreateDBSnapshot`, `rds:DeleteDBInstance`, `rds:DeleteTenantDatabase` |
| `DeleteDBInstanceAutomatedBackup` | `rds` | `rds:DeleteDBInstanceAutomatedBackup` |
| `DeleteDBParameterGroup` | `rds` | `rds:DeleteDBParameterGroup` |
| `DeleteDBProxy` | `rds` | `rds:DeleteDBProxy` |
| `DeleteDBProxyEndpoint` | `rds` | `rds:DeleteDBProxyEndpoint` |
| `DeleteDBSecurityGroup` | `rds` | `rds:DeleteDBSecurityGroup` |
| `DeleteDBShardGroup` | `rds` | `rds:DeleteDBShardGroup` |
| `DeleteDBSnapshot` | `rds` | `rds:DeleteDBSnapshot` |
| `DeleteDBSubnetGroup` | `rds` | `rds:DeleteDBSubnetGroup` |
| `DeleteEventSubscription` | `rds` | `rds:DeleteEventSubscription` |
| `DeleteGlobalCluster` | `rds` | `rds:DeleteGlobalCluster` |
| `DeleteIntegration` | `rds` | `rds:DeleteIntegration` |
| `DeleteOptionGroup` | `rds` | `rds:DeleteOptionGroup` |
| `DeleteTenantDatabase` | `rds` | `rds:AddTagsToResource`, `rds:CreateDBSnapshot`, `rds:DeleteTenantDatabase` |
| `DeregisterDBProxyTargets` | `rds` | `rds:DeregisterDBProxyTargets` |
| `DescribeAccountAttributes` | `rds` | `rds:DescribeAccountAttributes` |
| `DescribeBlueGreenDeployments` | `rds` | `rds:DescribeBlueGreenDeployments` |
| `DescribeCertificates` | `rds` | `rds:DescribeCertificates` |
| `DescribeDBCapacityReservations` | `rds` | `rds:DescribeDBCapacityReservations` |
| `DescribeDBClusterAutomatedBackups` | `rds` | `rds:DescribeDBClusterAutomatedBackups` |
| `DescribeDBClusterBacktracks` | `rds` | `rds:DescribeDBClusterBacktracks` |
| `DescribeDBClusterEndpoints` | `rds` | `rds:DescribeDBClusterEndpoints` |
| `DescribeDBClusterParameterGroups` | `rds` | `rds:DescribeDBClusterParameterGroups` |
| `DescribeDBClusterParameters` | `rds` | `rds:DescribeDBClusterParameters` |
| `DescribeDBClusterSnapshotAttributes` | `rds` | `rds:DescribeDBClusterSnapshotAttributes` |
| `DescribeDBClusterSnapshots` | `rds` | `rds:DescribeDBClusterSnapshots` |
| `DescribeDBClusters` | `rds` | `rds:DescribeDBClusters` |
| `DescribeDBEngineVersions` | `rds` | `rds:DescribeDBEngineVersions` |
| `DescribeDBInstanceAutomatedBackups` | `rds` | `rds:DescribeDBInstanceAutomatedBackups` |
| `DescribeDBInstances` | `rds` | `rds:DescribeDBInstances` |
| `DescribeDBLogFiles` | `rds` | `rds:DescribeDBLogFiles` |
| `DescribeDBMajorEngineVersions` | `rds` | `rds:DescribeDBMajorEngineVersions` |
| `DescribeDBParameterGroups` | `rds` | `rds:DescribeDBParameterGroups` |
| `DescribeDBParameters` | `rds` | `rds:DescribeDBParameters` |
| `DescribeDBProxies` | `rds` | `rds:DescribeDBProxies` |
| `DescribeDBProxyEndpoints` | `rds` | `rds:DescribeDBProxyEndpoints` |
| `DescribeDBProxyTargetGroups` | `rds` | `rds:DescribeDBProxyTargetGroups` |
| `DescribeDBProxyTargets` | `rds` | `rds:DescribeDBProxyTargets` |
| `DescribeDBRecommendations` | `rds` | `rds:DescribeDBRecommendations` |
| `DescribeDBSecurityGroups` | `rds` | `rds:DescribeDBSecurityGroups` |
| `DescribeDBShardGroups` | `rds` | `rds:DescribeDBShardGroups` |
| `DescribeDBSnapshotAttributes` | `rds` | `rds:DescribeDBSnapshotAttributes` |
| `DescribeDBSnapshotTenantDatabases` | `rds` | `rds:DescribeDBSnapshotTenantDatabases` |
| `DescribeDBSnapshots` | `rds` | `rds:DescribeDBSnapshots` |
| `DescribeDBSubnetGroups` | `rds` | `rds:DescribeDBSubnetGroups` |
| `DescribeEngineDefaultClusterParameters` | `rds` | `rds:DescribeEngineDefaultClusterParameters` |
| `DescribeEngineDefaultParameters` | `rds` | `rds:DescribeEngineDefaultParameters` |
| `DescribeEventCategories` | `rds` | `rds:DescribeEventCategories` |
| `DescribeEventSubscriptions` | `rds` | `rds:DescribeEventSubscriptions` |
| `DescribeEvents` | `rds` | `rds:DescribeEvents` |
| `DescribeExportTasks` | `rds` | `rds:DescribeExportTasks` |
| `DescribeGlobalClusters` | `rds` | `rds:DescribeGlobalClusters` |
| `DescribeIntegrations` | `rds` | `rds:DescribeIntegrations` |
| `DescribeOptionGroupOptions` | `rds` | `rds:DescribeOptionGroupOptions` |
| `DescribeOptionGroups` | `rds` | `rds:DescribeOptionGroups` |
| `DescribeOrderableDBInstanceOptions` | `rds` | `rds:DescribeOrderableDBInstanceOptions` |
| `DescribePendingMaintenanceActions` | `rds` | `rds:DescribePendingMaintenanceActions` |
| `DescribeReservedDBInstances` | `rds` | `rds:DescribeReservedDBInstances` |
| `DescribeReservedDBInstancesOfferings` | `rds` | `rds:DescribeReservedDBInstancesOfferings` |
| `DescribeSourceRegions` | `rds` | `rds:DescribeSourceRegions` |
| `DescribeTenantDatabases` | `rds` | `rds:DescribeTenantDatabases` |
| `DescribeValidDBInstanceModifications` | `rds` | `rds:DescribeValidDBInstanceModifications` |
| `DisableHttpEndpoint` | `rds` | `rds:DisableHttpEndpoint` |
| `DownloadDBLogFilePortion` | `rds` | `rds:DownloadDBLogFilePortion` |
| `EnableHttpEndpoint` | `rds` | `rds:EnableHttpEndpoint` |
| `FailoverDBCluster` | `rds` | `rds:FailoverDBCluster` |
| `FailoverGlobalCluster` | `rds` | `rds:FailoverGlobalCluster` |
| `ListTagsForResource` | `rds` | `rds:ListTagsForResource` |
| `ModifyActivityStream` | `rds` | `rds:ModifyActivityStream` |
| `ModifyCertificates` | `rds` | `rds:ModifyCertificates` |
| `ModifyCurrentDBClusterCapacity` | `rds` | `rds:ModifyCurrentDBClusterCapacity` |
| `ModifyCustomDBEngineVersion` | `rds` | `rds:ModifyCustomDBEngineVersion` |
| `ModifyDBCapacityReservation` | `rds` | `rds:ModifyDBCapacityReservation` |
| `ModifyDBCluster` | `rds` | `rds:DisableInternetAccessGateway`, `rds:EnableVpcNetworking`, `rds:ModifyDBCluster`, `rds:ModifyDBInstance`, `iam:PassRole` |
| `ModifyDBClusterEndpoint` | `rds` | `rds:ModifyDBClusterEndpoint` |
| `ModifyDBClusterParameterGroup` | `rds` | `rds:ModifyDBClusterParameterGroup` |
| `ModifyDBClusterSnapshotAttribute` | `rds` | `rds:ModifyDBClusterSnapshotAttribute` |
| `ModifyDBInstance` | `rds` | `rds:AddTagsToResource`, `rds:CreateTenantDatabase`, `rds:ModifyDBInstance`, `iam:PassRole` |
| `ModifyDBParameterGroup` | `rds` | `rds:ModifyDBParameterGroup` |
| `ModifyDBProxy` | `rds` | `rds:ModifyDBProxy`, `iam:PassRole` |
| `ModifyDBProxyEndpoint` | `rds` | `rds:ModifyDBProxyEndpoint` |
| `ModifyDBProxyTargetGroup` | `rds` | `rds:ModifyDBProxyTargetGroup` |
| `ModifyDBRecommendation` | `rds` | `rds:ModifyDBRecommendation` |
| `ModifyDBShardGroup` | `rds` | `rds:ModifyDBShardGroup` |
| `ModifyDBSnapshot` | `rds` | `rds:ModifyDBSnapshot` |
| `ModifyDBSnapshotAttribute` | `rds` | `rds:ModifyDBSnapshotAttribute` |
| `ModifyDBSubnetGroup` | `rds` | `rds:ModifyDBSubnetGroup` |
| `ModifyEventSubscription` | `rds` | `rds:ModifyEventSubscription` |
| `ModifyGlobalCluster` | `rds` | `rds:ModifyGlobalCluster` |
| `ModifyIntegration` | `rds` | `rds:ModifyIntegration` |
| `ModifyOptionGroup` | `rds` | `rds:ModifyOptionGroup`, `iam:PassRole` |
| `ModifyTenantDatabase` | `rds` | `rds:ModifyTenantDatabase` |
| `PromoteReadReplica` | `rds` | `rds:AddTagsToResource`, `rds:PromoteReadReplica` |
| `PromoteReadReplicaDBCluster` | `rds` | `rds:PromoteReadReplicaDBCluster` |
| `PurchaseReservedDBInstancesOffering` | `rds` | `rds:AddTagsToResource`, `rds:PurchaseReservedDBInstancesOffering` |
| `RebootDBCluster` | `rds` | `rds:RebootDBCluster`, `rds:RebootDBInstance` |
| `RebootDBInstance` | `rds` | `rds:RebootDBInstance` |
| `RebootDBShardGroup` | `rds` | `rds:RebootDBShardGroup` |
| `RegisterDBProxyTargets` | `rds` | `rds:RegisterDBProxyTargets` |
| `RemoveFromGlobalCluster` | `rds` | `rds:RemoveFromGlobalCluster` |
| `RemoveRoleFromDBCluster` | `rds` | `rds:RemoveRoleFromDBCluster`, `iam:PassRole` |
| `RemoveRoleFromDBInstance` | `rds` | `rds:RemoveRoleFromDBInstance`, `iam:PassRole` |
| `RemoveSourceIdentifierFromSubscription` | `rds` | `rds:RemoveSourceIdentifierFromSubscription` |
| `RemoveTagsFromResource` | `rds` | `rds:RemoveTagsFromResource` |
| `ResetDBClusterParameterGroup` | `rds` | `rds:ResetDBClusterParameterGroup` |
| `ResetDBParameterGroup` | `rds` | `rds:ResetDBParameterGroup` |
| `RestoreDBClusterFromS3` | `rds` | `rds:AddRoleToDBCluster`, `rds:AddTagsToResource`, `rds:RestoreDBClusterFromS3`, `iam:PassRole` |
| `RestoreDBClusterFromSnapshot` | `rds` | `rds:AddRoleToDBCluster`, `rds:AddTagsToResource`, `rds:CreateDBInstance`, `rds:DisableVpcNetworking`, `rds:EnableInternetAccessGateway`, `rds:EnableVpcNetworking`, `rds:RestoreDBClusterFromSnapshot`, `iam:PassRole` |
| `RestoreDBClusterToPointInTime` | `rds` | `rds:AddRoleToDBCluster`, `rds:AddTagsToResource`, `rds:CreateDBInstance`, `rds:DisableVpcNetworking`, `rds:EnableInternetAccessGateway`, `rds:EnableVpcNetworking`, `rds:RestoreDBClusterToPointInTime`, `iam:PassRole` |
| `RestoreDBInstanceFromDBSnapshot` | `rds` | `rds:AddTagsToResource`, `rds:CreateTenantDatabase`, `rds:RestoreDBInstanceFromDBSnapshot`, `iam:PassRole` |
| `RestoreDBInstanceFromS3` | `rds` | `rds:AddTagsToResource`, `rds:RestoreDBInstanceFromS3`, `iam:PassRole` |
| `RestoreDBInstanceToPointInTime` | `rds` | `rds:AddTagsToResource`, `rds:CreateTenantDatabase`, `rds:RestoreDBInstanceToPointInTime`, `iam:PassRole` |
| `RevokeDBSecurityGroupIngress` | `rds` | `rds:RevokeDBSecurityGroupIngress` |
| `StartActivityStream` | `rds` | `rds:StartActivityStream` |
| `StartDBCluster` | `rds` | `rds:StartDBCluster` |
| `StartDBInstance` | `rds` | `rds:StartDBInstance` |
| `StartDBInstanceAutomatedBackupsReplication` | `rds` | `rds:AddTagsToResource`, `rds:StartDBInstanceAutomatedBackupsReplication` |
| `StartExportTask` | `rds` | `rds:StartExportTask`, `iam:PassRole` |
| `StopActivityStream` | `rds` | `rds:StopActivityStream` |
| `StopDBCluster` | `rds` | `rds:StopDBCluster` |
| `StopDBInstance` | `rds` | `rds:AddTagsToResource`, `rds:CreateDBSnapshot`, `rds:StopDBInstance` |
| `StopDBInstanceAutomatedBackupsReplication` | `rds` | `rds:StopDBInstanceAutomatedBackupsReplication` |
| `SwitchoverBlueGreenDeployment` | `rds` | `rds:ModifyDBCluster`, `rds:ModifyDBInstance`, `rds:ModifyGlobalCluster`, `rds:PromoteReadReplica`, `rds:PromoteReadReplicaDBCluster`, `rds:SwitchoverBlueGreenDeployment` |
| `SwitchoverGlobalCluster` | `rds` | `rds:SwitchoverGlobalCluster` |
| `SwitchoverReadReplica` | `rds` | `rds:SwitchoverReadReplica` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_rds.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/security_iam_id-based-policy-examples-create-and-modify-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/security_iam_id-based-policy-examples-create-and-modify-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- Other parts of this prefix: [rds-1.md](rds-1.md).

## Related

- [README](README.md)
