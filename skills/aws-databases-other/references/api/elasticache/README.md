# Amazon ElastiCache API (elasticache)

| Name | Description | Path |
|---|---|---|
| `AddTagsToResource` | A tag is a key-value pair where the key and value are case-sensitive. | [operations-1.md](operations-1.md#addtagstoresource) |
| `AuthorizeCacheSecurityGroupIngress` | Allows network ingress to a cache security group. | [operations-1.md](operations-1.md#authorizecachesecuritygroupingress) |
| `BatchApplyUpdateAction` | Apply the service update. | [operations-1.md](operations-1.md#batchapplyupdateaction) |
| `BatchStopUpdateAction` | Stop the service update. | [operations-1.md](operations-1.md#batchstopupdateaction) |
| `CompleteMigration` | Completes the migration of data. | [operations-1.md](operations-1.md#completemigration) |
| `CopyServerlessCacheSnapshot` | Creates a copy of an existing serverless cache’s snapshot. | [operations-1.md](operations-1.md#copyserverlesscachesnapshot) |
| `CopySnapshot` | Makes a copy of an existing snapshot. | [operations-1.md](operations-1.md#copysnapshot) |
| `CreateCacheCluster` | Creates a cluster. | [operations-1.md](operations-1.md#createcachecluster) |
| `CreateCacheParameterGroup` | Creates a new Amazon ElastiCache cache parameter group. | [operations-1.md](operations-1.md#createcacheparametergroup) |
| `CreateCacheSecurityGroup` | Creates a new cache security group. | [operations-1.md](operations-1.md#createcachesecuritygroup) |
| `CreateCacheSubnetGroup` | Creates a new cache subnet group. | [operations-1.md](operations-1.md#createcachesubnetgroup) |
| `CreateGlobalReplicationGroup` | Global Datastore offers fully managed, fast, reliable and secure cross-region replication. | [operations-1.md](operations-1.md#createglobalreplicationgroup) |
| `CreateReplicationGroup` | Creates a Valkey or Redis OSS (cluster mode disabled) or a Valkey or Redis OSS (cluster mode enabled) replication group. | [operations-1.md](operations-1.md#createreplicationgroup) |
| `CreateServerlessCache` | Creates a serverless cache. | [operations-1.md](operations-1.md#createserverlesscache) |
| `CreateServerlessCacheSnapshot` | This API creates a copy of an entire ServerlessCache at a specific moment in time. | [operations-1.md](operations-1.md#createserverlesscachesnapshot) |
| `CreateSnapshot` | Creates a copy of an entire cluster or replication group at a specific moment in time. | [operations-1.md](operations-1.md#createsnapshot) |
| `CreateUser` | For Valkey engine version 7.2 onwards and Redis OSS 6.0 to 7.1: Creates a user. | [operations-1.md](operations-1.md#createuser) |
| `CreateUserGroup` | For Valkey engine version 7.2 onwards and Redis OSS 6.0 to 7.1: Creates a user group. | [operations-1.md](operations-1.md#createusergroup) |
| `DecreaseNodeGroupsInGlobalReplicationGroup` | Decreases the number of node groups in a Global datastore | [operations-1.md](operations-1.md#decreasenodegroupsinglobalreplicationgroup) |
| `DecreaseReplicaCount` | Dynamically decreases the number of replicas in a Valkey or Redis OSS (cluster mode disabled) replication group or the ... | [operations-1.md](operations-1.md#decreasereplicacount) |
| `DeleteCacheCluster` | Deletes a previously provisioned cluster. | [operations-1.md](operations-1.md#deletecachecluster) |
| `DeleteCacheParameterGroup` | Deletes the specified cache parameter group. | [operations-1.md](operations-1.md#deletecacheparametergroup) |
| `DeleteCacheSecurityGroup` | Deletes a cache security group. | [operations-1.md](operations-1.md#deletecachesecuritygroup) |
| `DeleteCacheSubnetGroup` | Deletes a cache subnet group. | [operations-1.md](operations-1.md#deletecachesubnetgroup) |
| `DeleteGlobalReplicationGroup` | Since the Global Datastore has only a primary cluster, you can delete the Global Datastore while retaining the primary ... | [operations-1.md](operations-1.md#deleteglobalreplicationgroup) |
| `DeleteReplicationGroup` | Deletes an existing replication group. | [operations-1.md](operations-1.md#deletereplicationgroup) |
| `DeleteServerlessCache` | Deletes a specified existing serverless cache. | [operations-1.md](operations-1.md#deleteserverlesscache) |
| `DeleteServerlessCacheSnapshot` | Deletes an existing serverless cache snapshot. | [operations-1.md](operations-1.md#deleteserverlesscachesnapshot) |
| `DeleteSnapshot` | Deletes an existing snapshot. | [operations-1.md](operations-1.md#deletesnapshot) |
| `DeleteUser` | For Valkey engine version 7.2 onwards and Redis OSS 6.0 onwards: Deletes a user. | [operations-1.md](operations-1.md#deleteuser) |
| `DeleteUserGroup` | For Valkey engine version 7.2 onwards and Redis OSS 6.0 onwards: Deletes a user group. | [operations-2.md](operations-2.md#deleteusergroup) |
| `DescribeCacheClusters` | Returns information about all provisioned clusters if no cluster identifier is specified, or about a specific cache ... | [operations-2.md](operations-2.md#describecacheclusters) |
| `DescribeCacheEngineVersions` | Returns a list of the available cache engines and their versions. | [operations-2.md](operations-2.md#describecacheengineversions) |
| `DescribeCacheParameterGroups` | Returns a list of cache parameter group descriptions. | [operations-2.md](operations-2.md#describecacheparametergroups) |
| `DescribeCacheParameters` | Returns the detailed parameter list for a particular cache parameter group. | [operations-2.md](operations-2.md#describecacheparameters) |
| `DescribeCacheSecurityGroups` | Returns a list of cache security group descriptions. | [operations-2.md](operations-2.md#describecachesecuritygroups) |
| `DescribeCacheSubnetGroups` | Returns a list of cache subnet group descriptions. | [operations-2.md](operations-2.md#describecachesubnetgroups) |
| `DescribeEngineDefaultParameters` | Returns the default engine and system parameter information for the specified cache engine. | [operations-3.md](operations-3.md#describeenginedefaultparameters) |
| `DescribeEvents` | Returns events related to clusters, cache security groups, and cache parameter groups. | [operations-3.md](operations-3.md#describeevents) |
| `DescribeGlobalReplicationGroups` | Returns information about a particular global replication group. | [operations-3.md](operations-3.md#describeglobalreplicationgroups) |
| `DescribeReplicationGroups` | Returns information about a particular replication group. | [operations-3.md](operations-3.md#describereplicationgroups) |
| `DescribeReservedCacheNodes` | Returns information about reserved cache nodes for this account, or about a specified reserved cache node. | [operations-3.md](operations-3.md#describereservedcachenodes) |
| `DescribeReservedCacheNodesOfferings` | Lists available reserved cache node offerings. | [operations-3.md](operations-3.md#describereservedcachenodesofferings) |
| `DescribeServerlessCacheSnapshots` | Returns information about serverless cache snapshots. | [operations-3.md](operations-3.md#describeserverlesscachesnapshots) |
| `DescribeServerlessCaches` | Returns information about a specific serverless cache. | [operations-3.md](operations-3.md#describeserverlesscaches) |
| `DescribeServiceUpdates` | Returns details of the service updates | [operations-3.md](operations-3.md#describeserviceupdates) |
| `DescribeSnapshots` | Returns information about cluster or replication group snapshots. | [operations-3.md](operations-3.md#describesnapshots) |
| `DescribeUpdateActions` | Returns details of the update actions | [operations-3.md](operations-3.md#describeupdateactions) |
| `DescribeUserGroups` | Returns a list of user groups. | [operations-4.md](operations-4.md#describeusergroups) |
| `DescribeUsers` | Returns a list of users. | [operations-4.md](operations-4.md#describeusers) |
| `DisassociateGlobalReplicationGroup` | Remove a secondary cluster from the Global datastore using the Global datastore name. | [operations-4.md](operations-4.md#disassociateglobalreplicationgroup) |
| `ExportServerlessCacheSnapshot` | Provides the functionality to export the serverless cache snapshot data to Amazon S3. | [operations-4.md](operations-4.md#exportserverlesscachesnapshot) |
| `FailoverGlobalReplicationGroup` | Used to failover the primary region to a secondary region. | [operations-4.md](operations-4.md#failoverglobalreplicationgroup) |
| `IncreaseNodeGroupsInGlobalReplicationGroup` | Increase the number of node groups in the Global datastore | [operations-4.md](operations-4.md#increasenodegroupsinglobalreplicationgroup) |
| `IncreaseReplicaCount` | Dynamically increases the number of replicas in a Valkey or Redis OSS (cluster mode disabled) replication group or the ... | [operations-4.md](operations-4.md#increasereplicacount) |
| `ListAllowedNodeTypeModifications` | Lists all available node types that you can scale with your cluster's replication group's current node type. | [operations-4.md](operations-4.md#listallowednodetypemodifications) |
| `ListTagsForResource` | Lists all tags currently on a named resource. | [operations-4.md](operations-4.md#listtagsforresource) |
| `ModifyCacheCluster` | Modifies the settings for a cluster. | [operations-4.md](operations-4.md#modifycachecluster) |
| `ModifyCacheParameterGroup` | Modifies the parameters of a cache parameter group. | [operations-4.md](operations-4.md#modifycacheparametergroup) |
| `ModifyCacheSubnetGroup` | Modifies an existing cache subnet group. | [operations-4.md](operations-4.md#modifycachesubnetgroup) |
| `ModifyGlobalReplicationGroup` | Modifies the settings for a Global datastore. | [operations-4.md](operations-4.md#modifyglobalreplicationgroup) |
| `ModifyReplicationGroup` | Modifies the settings for a replication group. | [operations-4.md](operations-4.md#modifyreplicationgroup) |
| `ModifyReplicationGroupShardConfiguration` | Modifies a replication group's shards (node groups) by allowing you to add shards, remove shards, or rebalance the ... | [operations-4.md](operations-4.md#modifyreplicationgroupshardconfiguration) |
| `ModifyServerlessCache` | This API modifies the attributes of a serverless cache. | [operations-4.md](operations-4.md#modifyserverlesscache) |
| `ModifyUser` | Changes user password(s) and/or access string. | [operations-4.md](operations-4.md#modifyuser) |
| `ModifyUserGroup` | Changes the list of users that belong to the user group. | [operations-4.md](operations-4.md#modifyusergroup) |
| `PrepareMigration` | Prepares the serverless cache for data migration by validating the configuration and setting up the migration resources. | [operations-4.md](operations-4.md#preparemigration) |
| `PurchaseReservedCacheNodesOffering` | Allows you to purchase a reserved cache node offering. | [operations-4.md](operations-4.md#purchasereservedcachenodesoffering) |
| `RebalanceSlotsInGlobalReplicationGroup` | Redistribute slots to ensure uniform distribution across existing shards in the cluster. | [operations-4.md](operations-4.md#rebalanceslotsinglobalreplicationgroup) |
| `RebootCacheCluster` | Reboots some, or all, of the cache nodes within a provisioned cluster. | [operations-4.md](operations-4.md#rebootcachecluster) |
| `RemoveTagsFromResource` | Removes the tags identified by the `TagKeys` list from the named resource. | [operations-4.md](operations-4.md#removetagsfromresource) |
| `ResetCacheParameterGroup` | Modifies the parameters of a cache parameter group to the engine or system default value. | [operations-4.md](operations-4.md#resetcacheparametergroup) |
| `RevokeCacheSecurityGroupIngress` | Revokes ingress from a cache security group. | [operations-4.md](operations-4.md#revokecachesecuritygroupingress) |
| `StartMigration` | Starts the migration of data. | [operations-4.md](operations-4.md#startmigration) |
| `StopMigration` | Stops an ongoing data sync between the source and the serverless cache. | [operations-4.md](operations-4.md#stopmigration) |
| `TestFailover` | Represents the input of a `TestFailover` operation which tests automatic failover on a specified node group (called ... | [operations-4.md](operations-4.md#testfailover) |
| `TestMigration` | Async API to test connection between source and target replication group. | [operations-4.md](operations-4.md#testmigration) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `elasticache`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `elasticache`. | [shapes-2.md](shapes-2.md) |
