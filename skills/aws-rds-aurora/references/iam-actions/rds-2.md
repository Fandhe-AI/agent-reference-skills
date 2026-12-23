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

### Condition keys (continued)

| Condition key | Description | Type |
|---|---|---|
| `aws:TagKeys` | Filters access by the set of tag keys in the request | ArrayOfString |
| `rds:BackupRetentionPeriod` | Filters access by the number of days for which automated backups of the DB cluster group are retained. Evaluates to the BackupRetentionPeriod request parameter when it is specified. When it isn't specified, evaluates to 7 for CreateDBClusterGroup and to the current retention period of the DB cluster group for ModifyDBClusterGroup | Numeric |
| `rds:BackupTarget` | Filters access by the type of backup target. One of: region, outposts | String |
| `rds:CopyOptionGroup` | Filters access by the value that specifies whether the CopyDBSnapshot action requires copying the DB option group | Bool |
| `rds:DatabaseClass` | Filters access by the type of DB instance class | String |
| `rds:DatabaseEngine` | Filters access by the database engine. For possible values refer to the engine parameter in CreateDBInstance API | String |
| `rds:DatabaseName` | Filters access by the user-defined name of the database on the DB instance | String |
| `rds:DeletionProtection` | Filters access by whether deletion protection is enabled on the DB cluster group. Evaluates to the DeletionProtection request parameter when it is specified. When it isn't specified, evaluates to false for create and restore requests and to the current setting of the DB cluster group for ModifyDBClusterGroup | Bool |
| `rds:EndpointType` | Filters access by the type of the endpoint. One of: READER, WRITER, CUSTOM | String |
| `rds:EngineVersion` | Filters access by the target engine version specified in the EngineVersion request parameter of ModifyDBClusterGroup. The key isn't present when EngineVersion isn't specified | String |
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
| `CreateDBCluster` | `docdb` | `rds:AddRoleToDBCluster`, `rds:AddTagsToResource`, `rds:CreateDBCluster`, `rds:CreateDBInstance`, `rds:DisableVpcNetworking`, `rds:EnableInternetAccessGateway`, `rds:EnableVpcNetworking`, `iam:PassRole` |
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
| `DescribeGlobalClusters` | `docdb` | `rds:DescribeGlobalClusters` |
| `DescribeOrderableDBInstanceOptions` | `docdb` | `rds:DescribeOrderableDBInstanceOptions` |
| `DescribePendingMaintenanceActions` | `docdb` | `rds:DescribePendingMaintenanceActions` |
| `FailoverDBCluster` | `docdb` | `rds:FailoverDBCluster` |
| `FailoverGlobalCluster` | `docdb` | `rds:FailoverGlobalCluster` |
| `ListTagsForResource` | `docdb` | `rds:ListTagsForResource` |
| `ModifyDBCluster` | `docdb` | `rds:DisableInternetAccessGateway`, `rds:DisableVpcNetworking`, `rds:EnableInternetAccessGateway`, `rds:EnableVpcNetworking`, `rds:ModifyDBCluster`, `rds:ModifyDBInstance`, `iam:PassRole` |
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
| `CreateDBCluster` | `neptune` | `rds:AddRoleToDBCluster`, `rds:AddTagsToResource`, `rds:CreateDBCluster`, `rds:CreateDBInstance`, `rds:DisableVpcNetworking`, `rds:EnableInternetAccessGateway`, `rds:EnableVpcNetworking`, `iam:PassRole` |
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
| `ModifyDBCluster` | `neptune` | `rds:DisableInternetAccessGateway`, `rds:DisableVpcNetworking`, `rds:EnableInternetAccessGateway`, `rds:EnableVpcNetworking`, `rds:ModifyDBCluster`, `rds:ModifyDBInstance`, `iam:PassRole` |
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
| `AddDBClusterToDBClusterGroup` | `rds` | `rds:AddDBClusterToDBClusterGroup` |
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
| `CreateBranch` | `rds` | `rds:AddTagsToResource`, `rds:CreateBranch` |
| `CreateCustomDBEngineVersion` | `rds` | `rds:AddTagsToResource`, `rds:CreateCustomDBEngineVersion` |
| `CreateDBCapacityReservation` | `rds` | `rds:AddTagsToResource`, `rds:CreateDBCapacityReservation` |
| `CreateDBCluster` | `rds` | `rds:AddRoleToDBCluster`, `rds:AddTagsToResource`, `rds:CreateDBCluster`, `rds:CreateDBInstance`, `rds:DisableVpcNetworking`, `rds:EnableInternetAccessGateway`, `rds:EnableVpcNetworking`, `iam:PassRole` |
| `CreateDBClusterEndpoint` | `rds` | `rds:AddTagsToResource`, `rds:CreateDBClusterEndpoint` |
| `CreateDBClusterGroup` | `rds` | `rds:AddTagsToResource`, `rds:CreateDBClusterGroup`, `rds:CreateDBClusterGroupAutomatedBackup` |
| `CreateDBClusterGroupSnapshot` | `rds` | `rds:AddTagsToResource`, `rds:CreateDBClusterGroupSnapshot` |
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
| `CreateDataGroup` | `rds` | `rds:AddTagsToDataGroup`, `rds:AddTagsToResource`, `rds:CreateDataGroup` |
| `CreateEventSubscription` | `rds` | `rds:AddTagsToResource`, `rds:CreateEventSubscription` |
| `CreateGlobalCluster` | `rds` | `rds:AddTagsToResource`, `rds:CreateGlobalCluster` |
| `CreateIntegration` | `rds` | `rds:AddTagsToResource`, `rds:CreateIntegration` |
| `CreateOptionGroup` | `rds` | `rds:AddTagsToResource`, `rds:CreateOptionGroup` |
| `CreateTenantDatabase` | `rds` | `rds:AddTagsToResource`, `rds:CreateTenantDatabase` |
| `DeleteBlueGreenDeployment` | `rds` | `rds:DeleteBlueGreenDeployment`, `rds:DeleteDBCluster`, `rds:DeleteDBClusterEndpoint`, `rds:DeleteDBInstance`, `rds:DeleteGlobalCluster`, `rds:PromoteReadReplica`, `rds:PromoteReadReplicaDBCluster`, `rds:RemoveFromGlobalCluster` |
| `DeleteBranch` | `rds` | `rds:DeleteBranch` |
| `DeleteCustomDBEngineVersion` | `rds` | `rds:DeleteCustomDBEngineVersion` |
| `DeleteDBCluster` | `rds` | `rds:AddTagsToResource`, `rds:CreateDBClusterSnapshot`, `rds:DeleteDBCluster`, `rds:DeleteDBInstance` |
| `DeleteDBClusterAutomatedBackup` | `rds` | `rds:DeleteDBClusterAutomatedBackup` |
| `DeleteDBClusterEndpoint` | `rds` | `rds:DeleteDBClusterEndpoint` |
| `DeleteDBClusterGroup` | `rds` | `rds:DeleteDBClusterGroup`, `rds:DeleteDBClusterGroupAutomatedBackup` |
| `DeleteDBClusterGroupAutomatedBackup` | `rds` | `rds:DeleteDBClusterGroupAutomatedBackup` |
| `DeleteDBClusterGroupSnapshot` | `rds` | `rds:DeleteDBClusterGroupSnapshot` |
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
| `DeleteDataGroup` | `rds` | `rds:DeleteDataGroup` |
| `DeleteEventSubscription` | `rds` | `rds:DeleteEventSubscription` |
| `DeleteGlobalCluster` | `rds` | `rds:DeleteGlobalCluster` |
| `DeleteIntegration` | `rds` | `rds:DeleteIntegration` |
| `DeleteOptionGroup` | `rds` | `rds:DeleteOptionGroup` |
| `DeleteTenantDatabase` | `rds` | `rds:AddTagsToResource`, `rds:CreateDBSnapshot`, `rds:DeleteTenantDatabase` |
| `DeregisterDBProxyTargets` | `rds` | `rds:DeregisterDBProxyTargets` |
| `DescribeAccountAttributes` | `rds` | `rds:DescribeAccountAttributes` |
| `DescribeBlueGreenDeployments` | `rds` | `rds:DescribeBlueGreenDeployments` |
| `DescribeBranches` | `rds` | `rds:DescribeBranches` |
| `DescribeCertificates` | `rds` | `rds:DescribeCertificates` |
| `DescribeDBCapacityReservations` | `rds` | `rds:DescribeDBCapacityReservations` |
| `DescribeDBClusterAutomatedBackups` | `rds` | `rds:DescribeDBClusterAutomatedBackups` |
| `DescribeDBClusterBacktracks` | `rds` | `rds:DescribeDBClusterBacktracks` |
| `DescribeDBClusterEndpoints` | `rds` | `rds:DescribeDBClusterEndpoints` |
| `DescribeDBClusterGroupAutomatedBackupMembers` | `rds` | `rds:DescribeDBClusterGroupAutomatedBackupMembers` |
| `DescribeDBClusterGroupAutomatedBackups` | `rds` | `rds:DescribeDBClusterGroupAutomatedBackups` |
| `DescribeDBClusterGroupSnapshots` | `rds` | `rds:DescribeDBClusterGroupSnapshots` |
| `DescribeDBClusterGroups` | `rds` | `rds:DescribeDBClusterGroups` |
| `DescribeDBClusterParameterGroups` | `rds` | `rds:DescribeDBClusterParameterGroups` |
| `DescribeDBClusterParameters` | `rds` | `rds:DescribeDBClusterParameters` |
| `DescribeDBClusterSnapshotAttributes` | `rds` | `rds:DescribeDBClusterSnapshotAttributes` |
| `DescribeDBClusterSnapshotDataGroups` | `rds` | `rds:DescribeDBClusterSnapshotDataGroups` |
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
| `DescribeDataGroupRestoreWindows` | `rds` | `rds:DescribeDataGroupRestoreWindows` |
| `DescribeDataGroups` | `rds` | `rds:DescribeDataGroups` |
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
| `ModifyDBCluster` | `rds` | `rds:DisableInternetAccessGateway`, `rds:DisableVpcNetworking`, `rds:EnableInternetAccessGateway`, `rds:EnableVpcNetworking`, `rds:ModifyDBCluster`, `rds:ModifyDBInstance`, `iam:PassRole` |
| `ModifyDBClusterEndpoint` | `rds` | `rds:ModifyDBClusterEndpoint` |
| `ModifyDBClusterGroup` | `rds` | `rds:ModifyDBCluster`, `rds:ModifyDBClusterGroup` |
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
| `ModifyDataGroup` | `rds` | `rds:ModifyDataGroup` |
| `ModifyEventSubscription` | `rds` | `rds:ModifyEventSubscription` |
| `ModifyGlobalCluster` | `rds` | `rds:ModifyGlobalCluster` |
| `ModifyIntegration` | `rds` | `rds:ModifyIntegration` |
| `ModifyOptionGroup` | `rds` | `rds:ModifyOptionGroup`, `iam:PassRole` |
| `ModifyTenantDatabase` | `rds` | `rds:ModifyTenantDatabase` |
| `MoveDataGroup` | `rds` | `rds:MoveDataGroup` |
| `PromoteReadReplica` | `rds` | `rds:AddTagsToResource`, `rds:PromoteReadReplica` |
| `PromoteReadReplicaDBCluster` | `rds` | `rds:PromoteReadReplicaDBCluster` |
| `PurchaseReservedDBInstancesOffering` | `rds` | `rds:AddTagsToResource`, `rds:PurchaseReservedDBInstancesOffering` |
| `RebootDBCluster` | `rds` | `rds:RebootDBCluster`, `rds:RebootDBInstance` |
| `RebootDBInstance` | `rds` | `rds:RebootDBInstance` |
| `RebootDBShardGroup` | `rds` | `rds:RebootDBShardGroup` |
| `RegisterDBProxyTargets` | `rds` | `rds:RegisterDBProxyTargets` |
| `RemoveDBClusterFromDBClusterGroup` | `rds` | `rds:RemoveDBClusterFromDBClusterGroup` |
| `RemoveFromGlobalCluster` | `rds` | `rds:RemoveFromGlobalCluster` |
| `RemoveRoleFromDBCluster` | `rds` | `rds:RemoveRoleFromDBCluster`, `iam:PassRole` |
| `RemoveRoleFromDBInstance` | `rds` | `rds:RemoveRoleFromDBInstance`, `iam:PassRole` |
| `RemoveSourceIdentifierFromSubscription` | `rds` | `rds:RemoveSourceIdentifierFromSubscription` |
| `RemoveTagsFromResource` | `rds` | `rds:RemoveTagsFromResource` |
| `ResetDBClusterParameterGroup` | `rds` | `rds:ResetDBClusterParameterGroup` |
| `ResetDBParameterGroup` | `rds` | `rds:ResetDBParameterGroup` |
| `RestoreDBClusterFromS3` | `rds` | `rds:AddRoleToDBCluster`, `rds:AddTagsToResource`, `rds:RestoreDBClusterFromS3`, `iam:PassRole` |
| `RestoreDBClusterFromSnapshot` | `rds` | `rds:AddRoleToDBCluster`, `rds:AddTagsToResource`, `rds:CreateDBInstance`, `rds:DisableVpcNetworking`, `rds:EnableInternetAccessGateway`, `rds:EnableVpcNetworking`, `rds:RestoreDBClusterFromSnapshot`, `iam:PassRole` |
| `RestoreDBClusterGroupToPointInTime` | `rds` | `rds:AddTagsToResource`, `rds:CreateDBClusterGroupAutomatedBackup`, `rds:RestoreDBClusterGroupToPointInTime`, `rds:RestoreDBClusterToPointInTime` |
| `RestoreDBClusterToPointInTime` | `rds` | `rds:AddRoleToDBCluster`, `rds:AddTagsToResource`, `rds:CreateDBInstance`, `rds:DisableVpcNetworking`, `rds:EnableInternetAccessGateway`, `rds:EnableVpcNetworking`, `rds:RestoreDBClusterToPointInTime`, `iam:PassRole` |
| `RestoreDBInstanceFromDBSnapshot` | `rds` | `rds:AddTagsToResource`, `rds:CreateTenantDatabase`, `rds:RestoreDBInstanceFromDBSnapshot`, `iam:PassRole` |
| `RestoreDBInstanceFromS3` | `rds` | `rds:AddTagsToResource`, `rds:RestoreDBInstanceFromS3`, `iam:PassRole` |
| `RestoreDBInstanceToPointInTime` | `rds` | `rds:AddTagsToResource`, `rds:CreateTenantDatabase`, `rds:RestoreDBInstanceToPointInTime`, `iam:PassRole` |
| `ResyncIntegration` | `rds` | `rds:ResyncIntegration` |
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

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_rds.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/security_iam_id-based-policy-examples-create-and-modify-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/security_iam_id-based-policy-examples-create-and-modify-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- API operations without an entry: the "API operations defined by" section of the reference has 316 entries for this prefix (the rows of "API operations and the actions they authorize"). For 1 further operation of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.
- Other parts of this prefix: [rds-1.md](rds-1.md).

## Related

- [README](README.md)
