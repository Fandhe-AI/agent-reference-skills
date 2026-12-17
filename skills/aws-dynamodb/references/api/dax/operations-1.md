---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/dax/service/2017-04-19/dax-2017-04-19.json
---

# Amazon DynamoDB Accelerator (DAX) operations (dax)

## Signature / Usage

Operations of `dax` (sdkId `DAX`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateCluster`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AmazonDAXV3.CreateCluster
```

## Options / Props

### `CreateCluster`

- Creates a DAX cluster. All nodes in the cluster run the same DAX caching software.
- HTTP: `POST /` with `X-Amz-Target: AmazonDAXV3.CreateCluster`
- CLI: `aws dax create-cluster`
- boto3: `create_cluster` (client `dax`)
- IAM actions: `dax:CreateCluster`, `dax:TagResource`, `iam:PassRole`

Request (`CreateClusterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterName` | string | yes |  | The cluster identifier. This parameter is stored as a lowercase string.<br>Constraints:<br>- A name must contain from 1 to 20 alphanumeric characters or hyphens.<br>- The first character must be a letter.<br>- A name cannot end with a hyphen or contain two consecutive hyphens. |
| `NodeType` | string | yes |  | The compute and memory capacity of the nodes in the cluster. |
| `Description` | string | no |  | A description of the cluster. |
| `ReplicationFactor` | integer | yes | model default `0` | The number of nodes in the DAX cluster. A replication factor of 1 will create a single-node cluster, without any read replicas. For additional fault tolerance, you can create a multiple node cluster with one or more read replicas. To do this, set `ReplicationFactor` to a number between 3 (one primary and two read replicas) and 10 (one primary and nine read replicas). `If the AvailabilityZones` parameter is provided, its length must equal the `ReplicationFactor`.<br>Note:<br>Amazon Web Services recommends that you have at least two read replicas per cluster. |
| `AvailabilityZones` | list<string> | no |  | The Availability Zones (AZs) in which the cluster nodes will reside after the cluster has been created or updated. If provided, the length of this list must equal the `ReplicationFactor` parameter. If you omit this parameter, DAX will spread the nodes across Availability Zones for the highest availability. |
| `SubnetGroupName` | string | no |  | The name of the subnet group to be used for the replication group.<br>Important:<br>DAX clusters can only run in an Amazon VPC environment. All of the subnets that you specify in a subnet group must exist in the same VPC. |
| `SecurityGroupIds` | list<string> | no |  | A list of security group IDs to be assigned to each node in the DAX cluster. (Each of the security group ID is system-generated.)<br>If this parameter is not specified, DAX assigns the default VPC security group to each node. |
| `PreferredMaintenanceWindow` | string | no |  | Specifies the weekly time range during which maintenance on the DAX cluster is performed. It is specified as a range in the format ddd:hh24:mi-ddd:hh24:mi (24H Clock UTC). The minimum maintenance window is a 60 minute period. Valid values for `ddd` are:<br>- `sun`<br>- `mon`<br>- `tue`<br>- `wed`<br>- `thu`<br>- `fri`<br>- `sat`<br>Example: `sun:05:00-sun:09:00`<br>Note:<br>If you don't specify a preferred maintenance window when you create or modify a cache cluster, DAX assigns a 60-minute maintenance window on a randomly selected day of the week. |
| `NotificationTopicArn` | string | no |  | The Amazon Resource Name (ARN) of the Amazon SNS topic to which notifications will be sent.<br>Note:<br>The Amazon SNS topic owner must be same as the DAX cluster owner. |
| `IamRoleArn` | string | yes |  | A valid Amazon Resource Name (ARN) that identifies an IAM role. At runtime, DAX will assume this role and use the role's permissions to access DynamoDB on your behalf. |
| `ParameterGroupName` | string | no |  | The parameter group to be associated with the DAX cluster. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A set of tags to associate with the DAX cluster. |
| `SSESpecification` | [SSESpecification](shapes-1.md#ssespecification) | no |  | Represents the settings used to enable server-side encryption on the cluster. |
| `ClusterEndpointEncryptionType` | [ClusterEndpointEncryptionType](shapes-1.md#clusterendpointencryptiontype) | no |  | The type of encryption the cluster's endpoint should support. Values are:<br>- `NONE` for no encryption<br>- `TLS` for Transport Layer Security |
| `NetworkType` | [NetworkType](shapes-1.md#networktype) | no |  | Specifies the IP protocol(s) the cluster uses for network communications. Values are:<br>- `ipv4` - The cluster is accessible only through IPv4 addresses<br>- `ipv6` - The cluster is accessible only through IPv6 addresses<br>- `dual_stack` - The cluster is accessible through both IPv4 and IPv6 addresses.<br>Note:<br>If no explicit `NetworkType` is provided, the network type is derived based on the subnet group's configuration. |

Response (`CreateClusterResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Cluster` | [Cluster](shapes-1.md#cluster) |  | A description of the DAX cluster that you have created. |

Errors: [`ClusterAlreadyExistsFault`](shapes-1.md#clusteralreadyexistsfault), [`ClusterQuotaForCustomerExceededFault`](shapes-1.md#clusterquotaforcustomerexceededfault), [`InsufficientClusterCapacityFault`](shapes-1.md#insufficientclustercapacityfault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterGroupStateFault`](shapes-1.md#invalidparametergroupstatefault), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidVPCNetworkStateFault`](shapes-1.md#invalidvpcnetworkstatefault), [`NodeQuotaForClusterExceededFault`](shapes-1.md#nodequotaforclusterexceededfault), [`NodeQuotaForCustomerExceededFault`](shapes-1.md#nodequotaforcustomerexceededfault), [`ParameterGroupNotFoundFault`](shapes-1.md#parametergroupnotfoundfault), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`SubnetGroupNotFoundFault`](shapes-1.md#subnetgroupnotfoundfault), [`TagQuotaPerResourceExceeded`](shapes-1.md#tagquotaperresourceexceeded)

### `CreateParameterGroup`

- Creates a new parameter group. A parameter group is a collection of parameters that you apply to all of the nodes in a DAX cluster.
- HTTP: `POST /` with `X-Amz-Target: AmazonDAXV3.CreateParameterGroup`
- CLI: `aws dax create-parameter-group`
- boto3: `create_parameter_group` (client `dax`)
- IAM actions: `dax:CreateParameterGroup`

Request (`CreateParameterGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterGroupName` | string | yes |  | The name of the parameter group to apply to all of the clusters in this replication group. |
| `Description` | string | no |  | A description of the parameter group. |

Response (`CreateParameterGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ParameterGroup` | [ParameterGroup](shapes-1.md#parametergroup) |  | Represents the output of a CreateParameterGroup action. |

Errors: [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterGroupStateFault`](shapes-1.md#invalidparametergroupstatefault), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ParameterGroupAlreadyExistsFault`](shapes-1.md#parametergroupalreadyexistsfault), [`ParameterGroupQuotaExceededFault`](shapes-1.md#parametergroupquotaexceededfault), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault)

### `CreateSubnetGroup`

- Creates a new subnet group.
- HTTP: `POST /` with `X-Amz-Target: AmazonDAXV3.CreateSubnetGroup`
- CLI: `aws dax create-subnet-group`
- boto3: `create_subnet_group` (client `dax`)
- IAM actions: `dax:CreateSubnetGroup`

Request (`CreateSubnetGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetGroupName` | string | yes |  | A name for the subnet group. This value is stored as a lowercase string. |
| `Description` | string | no |  | A description for the subnet group |
| `SubnetIds` | list<string> | yes |  | A list of VPC subnet IDs for the subnet group. |

Response (`CreateSubnetGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SubnetGroup` | [SubnetGroup](shapes-1.md#subnetgroup) |  | Represents the output of a CreateSubnetGroup operation. |

Errors: [`InvalidSubnet`](shapes-1.md#invalidsubnet), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault), [`SubnetGroupAlreadyExistsFault`](shapes-1.md#subnetgroupalreadyexistsfault), [`SubnetGroupQuotaExceededFault`](shapes-1.md#subnetgroupquotaexceededfault), [`SubnetNotAllowedFault`](shapes-1.md#subnetnotallowedfault), [`SubnetQuotaExceededFault`](shapes-1.md#subnetquotaexceededfault)

### `DecreaseReplicationFactor`

- Removes one or more nodes from a DAX cluster.<br>Note:<br>You cannot use `DecreaseReplicationFactor` to remove the last node in a DAX cluster. If you need to do this, use `DeleteCluster` instead.
- HTTP: `POST /` with `X-Amz-Target: AmazonDAXV3.DecreaseReplicationFactor`
- CLI: `aws dax decrease-replication-factor`
- boto3: `decrease_replication_factor` (client `dax`)
- IAM actions: `dax:DecreaseReplicationFactor`

Request (`DecreaseReplicationFactorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterName` | string | yes |  | The name of the DAX cluster from which you want to remove nodes. |
| `NewReplicationFactor` | integer | yes | model default `0` | The new number of nodes for the DAX cluster. |
| `AvailabilityZones` | list<string> | no |  | The Availability Zone(s) from which to remove nodes. |
| `NodeIdsToRemove` | list<string> | no |  | The unique identifiers of the nodes to be removed from the cluster. |

Response (`DecreaseReplicationFactorResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Cluster` | [Cluster](shapes-1.md#cluster) |  | A description of the DAX cluster, after you have decreased its replication factor. |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`NodeNotFoundFault`](shapes-1.md#nodenotfoundfault), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault)

### `DeleteCluster`

- Deletes a previously provisioned DAX cluster. DeleteCluster deletes all associated nodes, node endpoints and the DAX cluster itself. When you receive a successful response from this action, DAX immediately begins deleting the cluster; you cannot cancel or revert this action.
- HTTP: `POST /` with `X-Amz-Target: AmazonDAXV3.DeleteCluster`
- CLI: `aws dax delete-cluster`
- boto3: `delete_cluster` (client `dax`)
- IAM actions: `dax:DeleteCluster`

Request (`DeleteClusterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterName` | string | yes |  | The name of the cluster to be deleted. |

Response (`DeleteClusterResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Cluster` | [Cluster](shapes-1.md#cluster) |  | A description of the DAX cluster that is being deleted. |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault)

### `DeleteParameterGroup`

- Deletes the specified parameter group. You cannot delete a parameter group if it is associated with any DAX clusters.
- HTTP: `POST /` with `X-Amz-Target: AmazonDAXV3.DeleteParameterGroup`
- CLI: `aws dax delete-parameter-group`
- boto3: `delete_parameter_group` (client `dax`)
- IAM actions: `dax:DeleteParameterGroup`

Request (`DeleteParameterGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterGroupName` | string | yes |  | The name of the parameter group to delete. |

Response (`DeleteParameterGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DeletionMessage` | string |  | A user-specified message for this action (i.e., a reason for deleting the parameter group). |

Errors: [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterGroupStateFault`](shapes-1.md#invalidparametergroupstatefault), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ParameterGroupNotFoundFault`](shapes-1.md#parametergroupnotfoundfault), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault)

### `DeleteSubnetGroup`

- Deletes a subnet group.<br>Note:<br>You cannot delete a subnet group if it is associated with any DAX clusters.
- HTTP: `POST /` with `X-Amz-Target: AmazonDAXV3.DeleteSubnetGroup`
- CLI: `aws dax delete-subnet-group`
- boto3: `delete_subnet_group` (client `dax`)
- IAM actions: `dax:DeleteSubnetGroup`

Request (`DeleteSubnetGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetGroupName` | string | yes |  | The name of the subnet group to delete. |

Response (`DeleteSubnetGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DeletionMessage` | string |  | A user-specified message for this action (i.e., a reason for deleting the subnet group). |

Errors: [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault), [`SubnetGroupInUseFault`](shapes-1.md#subnetgroupinusefault), [`SubnetGroupNotFoundFault`](shapes-1.md#subnetgroupnotfoundfault)

### `DescribeClusters`

- Returns information about all provisioned DAX clusters if no cluster identifier is specified, or about a specific DAX cluster if a cluster identifier is supplied.<br>If the cluster is in the CREATING state, only cluster level information will be displayed until all of the nodes are successfully provisioned.<br>If the cluster is in the DELETING state, only cluster level information will be displayed.<br>If nodes are currently being added to the DAX cluster, node endpoint information and creation time for the additional nodes will not be displayed until they are completely provisioned. When the DAX cluster state is available, the cluster is ready for use.<br>If nodes are currently being removed from the DAX cluster, no endpoint information for the removed nodes is displayed.
- HTTP: `POST /` with `X-Amz-Target: AmazonDAXV3.DescribeClusters`
- CLI: `aws dax describe-clusters`
- boto3: `describe_clusters` (client `dax`)
- IAM actions: `dax:DescribeClusters`

Request (`DescribeClustersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterNames` | list<string> | no |  | The names of the DAX clusters being described. |
| `MaxResults` | integer | no |  | The maximum number of results to include in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that the remaining results can be retrieved.<br>The value for `MaxResults` must be between 20 and 100. |
| `NextToken` | string | no |  | An optional token returned from a prior request. Use this token for pagination of results from this action. If this parameter is specified, the response includes only results beyond the token, up to the value specified by `MaxResults`. |

Response (`DescribeClustersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | Provides an identifier to allow retrieval of paginated results. |
| `Clusters` | list<[Cluster](shapes-1.md#cluster)> |  | The descriptions of your DAX clusters, in response to a DescribeClusters request. |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault)

### `DescribeDefaultParameters`

- Returns the default system parameter information for the DAX caching software.
- HTTP: `POST /` with `X-Amz-Target: AmazonDAXV3.DescribeDefaultParameters`
- CLI: `aws dax describe-default-parameters`
- boto3: `describe_default_parameters` (client `dax`)
- IAM actions: `dax:DescribeDefaultParameters`

Request (`DescribeDefaultParametersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no |  | The maximum number of results to include in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that the remaining results can be retrieved.<br>The value for `MaxResults` must be between 20 and 100. |
| `NextToken` | string | no |  | An optional token returned from a prior request. Use this token for pagination of results from this action. If this parameter is specified, the response includes only results beyond the token, up to the value specified by `MaxResults`. |

Response (`DescribeDefaultParametersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | Provides an identifier to allow retrieval of paginated results. |
| `Parameters` | list<[Parameter](shapes-1.md#parameter)> |  | A list of parameters. Each element in the list represents one parameter. |

Errors: [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault)

### `DescribeEvents`

- Returns events related to DAX clusters and parameter groups. You can obtain events specific to a particular DAX cluster or parameter group by providing the name as a parameter.<br>By default, only the events occurring within the last 24 hours are returned; however, you can retrieve up to 14 days' worth of events if necessary.
- HTTP: `POST /` with `X-Amz-Target: AmazonDAXV3.DescribeEvents`
- CLI: `aws dax describe-events`
- boto3: `describe_events` (client `dax`)
- IAM actions: `dax:DescribeEvents`

Request (`DescribeEventsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceName` | string | no |  | The identifier of the event source for which events will be returned. If not specified, then all sources are included in the response. |
| `SourceType` | [SourceType](shapes-1.md#sourcetype) | no |  | The event source to retrieve events for. If no value is specified, all events are returned. |
| `StartTime` | timestamp | no |  | The beginning of the time interval to retrieve events for, specified in ISO 8601 format. |
| `EndTime` | timestamp | no |  | The end of the time interval for which to retrieve events, specified in ISO 8601 format. |
| `Duration` | integer | no |  | The number of minutes' worth of events to retrieve. |
| `MaxResults` | integer | no |  | The maximum number of results to include in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that the remaining results can be retrieved.<br>The value for `MaxResults` must be between 20 and 100. |
| `NextToken` | string | no |  | An optional token returned from a prior request. Use this token for pagination of results from this action. If this parameter is specified, the response includes only results beyond the token, up to the value specified by `MaxResults`. |

Response (`DescribeEventsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | Provides an identifier to allow retrieval of paginated results. |
| `Events` | list<[Event](shapes-1.md#event)> |  | An array of events. Each element in the array represents one event. |

Errors: [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault)

### `DescribeParameterGroups`

- Returns a list of parameter group descriptions. If a parameter group name is specified, the list will contain only the descriptions for that group.
- HTTP: `POST /` with `X-Amz-Target: AmazonDAXV3.DescribeParameterGroups`
- CLI: `aws dax describe-parameter-groups`
- boto3: `describe_parameter_groups` (client `dax`)
- IAM actions: `dax:DescribeParameterGroups`

Request (`DescribeParameterGroupsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterGroupNames` | list<string> | no |  | The names of the parameter groups. |
| `MaxResults` | integer | no |  | The maximum number of results to include in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that the remaining results can be retrieved.<br>The value for `MaxResults` must be between 20 and 100. |
| `NextToken` | string | no |  | An optional token returned from a prior request. Use this token for pagination of results from this action. If this parameter is specified, the response includes only results beyond the token, up to the value specified by `MaxResults`. |

Response (`DescribeParameterGroupsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | Provides an identifier to allow retrieval of paginated results. |
| `ParameterGroups` | list<[ParameterGroup](shapes-1.md#parametergroup)> |  | An array of parameter groups. Each element in the array represents one parameter group. |

Errors: [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ParameterGroupNotFoundFault`](shapes-1.md#parametergroupnotfoundfault), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault)

### `DescribeParameters`

- Returns the detailed parameter list for a particular parameter group.
- HTTP: `POST /` with `X-Amz-Target: AmazonDAXV3.DescribeParameters`
- CLI: `aws dax describe-parameters`
- boto3: `describe_parameters` (client `dax`)
- IAM actions: `dax:DescribeParameters`

Request (`DescribeParametersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterGroupName` | string | yes |  | The name of the parameter group. |
| `Source` | string | no |  | How the parameter is defined. For example, `system` denotes a system-defined parameter. |
| `MaxResults` | integer | no |  | The maximum number of results to include in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that the remaining results can be retrieved.<br>The value for `MaxResults` must be between 20 and 100. |
| `NextToken` | string | no |  | An optional token returned from a prior request. Use this token for pagination of results from this action. If this parameter is specified, the response includes only results beyond the token, up to the value specified by `MaxResults`. |

Response (`DescribeParametersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | Provides an identifier to allow retrieval of paginated results. |
| `Parameters` | list<[Parameter](shapes-1.md#parameter)> |  | A list of parameters within a parameter group. Each element in the list represents one parameter. |

Errors: [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ParameterGroupNotFoundFault`](shapes-1.md#parametergroupnotfoundfault), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault)

### `DescribeSubnetGroups`

- Returns a list of subnet group descriptions. If a subnet group name is specified, the list will contain only the description of that group.
- HTTP: `POST /` with `X-Amz-Target: AmazonDAXV3.DescribeSubnetGroups`
- CLI: `aws dax describe-subnet-groups`
- boto3: `describe_subnet_groups` (client `dax`)
- IAM actions: `dax:DescribeSubnetGroups`

Request (`DescribeSubnetGroupsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetGroupNames` | list<string> | no |  | The name of the subnet group. |
| `MaxResults` | integer | no |  | The maximum number of results to include in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that the remaining results can be retrieved.<br>The value for `MaxResults` must be between 20 and 100. |
| `NextToken` | string | no |  | An optional token returned from a prior request. Use this token for pagination of results from this action. If this parameter is specified, the response includes only results beyond the token, up to the value specified by `MaxResults`. |

Response (`DescribeSubnetGroupsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | Provides an identifier to allow retrieval of paginated results. |
| `SubnetGroups` | list<[SubnetGroup](shapes-1.md#subnetgroup)> |  | An array of subnet groups. Each element in the array represents a single subnet group. |

Errors: [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault), [`SubnetGroupNotFoundFault`](shapes-1.md#subnetgroupnotfoundfault)

### `IncreaseReplicationFactor`

- Adds one or more nodes to a DAX cluster.
- HTTP: `POST /` with `X-Amz-Target: AmazonDAXV3.IncreaseReplicationFactor`
- CLI: `aws dax increase-replication-factor`
- boto3: `increase_replication_factor` (client `dax`)
- IAM actions: `dax:IncreaseReplicationFactor`

Request (`IncreaseReplicationFactorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterName` | string | yes |  | The name of the DAX cluster that will receive additional nodes. |
| `NewReplicationFactor` | integer | yes | model default `0` | The new number of nodes for the DAX cluster. |
| `AvailabilityZones` | list<string> | no |  | The Availability Zones (AZs) in which the cluster nodes will be created. All nodes belonging to the cluster are placed in these Availability Zones. Use this parameter if you want to distribute the nodes across multiple AZs. |

Response (`IncreaseReplicationFactorResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Cluster` | [Cluster](shapes-1.md#cluster) |  | A description of the DAX cluster, with its new replication factor. |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`InsufficientClusterCapacityFault`](shapes-1.md#insufficientclustercapacityfault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidVPCNetworkStateFault`](shapes-1.md#invalidvpcnetworkstatefault), [`NodeQuotaForClusterExceededFault`](shapes-1.md#nodequotaforclusterexceededfault), [`NodeQuotaForCustomerExceededFault`](shapes-1.md#nodequotaforcustomerexceededfault), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault)

### `ListTags`

- List all of the tags for a DAX cluster. You can call `ListTags` up to 10 times per second, per account.
- HTTP: `POST /` with `X-Amz-Target: AmazonDAXV3.ListTags`
- CLI: `aws dax list-tags`
- boto3: `list_tags` (client `dax`)
- IAM actions: `dax:ListTags`

Request (`ListTagsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceName` | string | yes |  | The name of the DAX resource to which the tags belong. |
| `NextToken` | string | no |  | An optional token returned from a prior request. Use this token for pagination of results from this action. If this parameter is specified, the response includes only results beyond the token. |

Response (`ListTagsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> |  | A list of tags currently associated with the DAX cluster. |
| `NextToken` | string |  | If this value is present, there are additional results to be displayed. To retrieve them, call `ListTags` again, with `NextToken` set to this value. |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`InvalidARNFault`](shapes-1.md#invalidarnfault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault)

### `RebootNode`

- Reboots a single node of a DAX cluster. The reboot action takes place as soon as possible. During the reboot, the node status is set to REBOOTING.<br>Note:<br>`RebootNode` restarts the DAX engine process and does not remove the contents of the cache.
- HTTP: `POST /` with `X-Amz-Target: AmazonDAXV3.RebootNode`
- CLI: `aws dax reboot-node`
- boto3: `reboot_node` (client `dax`)
- IAM actions: `dax:RebootNode`

Request (`RebootNodeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterName` | string | yes |  | The name of the DAX cluster containing the node to be rebooted. |
| `NodeId` | string | yes |  | The system-assigned ID of the node to be rebooted. |

Response (`RebootNodeResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Cluster` | [Cluster](shapes-1.md#cluster) |  | A description of the DAX cluster after a node has been rebooted. |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`NodeNotFoundFault`](shapes-1.md#nodenotfoundfault), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault)

### `TagResource`

- Associates a set of tags with a DAX resource. You can call `TagResource` up to 5 times per second, per account.
- HTTP: `POST /` with `X-Amz-Target: AmazonDAXV3.TagResource`
- CLI: `aws dax tag-resource`
- boto3: `tag_resource` (client `dax`)
- IAM actions: `dax:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceName` | string | yes |  | The name of the DAX resource to which tags should be added. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes |  | The tags to be assigned to the DAX resource. |

Response (`TagResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> |  | The list of tags that are associated with the DAX resource. |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`InvalidARNFault`](shapes-1.md#invalidarnfault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault), [`TagQuotaPerResourceExceeded`](shapes-1.md#tagquotaperresourceexceeded)

### `UntagResource`

- Removes the association of tags from a DAX resource. You can call `UntagResource` up to 5 times per second, per account.
- HTTP: `POST /` with `X-Amz-Target: AmazonDAXV3.UntagResource`
- CLI: `aws dax untag-resource`
- boto3: `untag_resource` (client `dax`)
- IAM actions: `dax:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceName` | string | yes |  | The name of the DAX resource from which the tags should be removed. |
| `TagKeys` | list<string> | yes |  | A list of tag keys. If the DAX cluster has any tags with these keys, then the tags are removed from the cluster. |

Response (`UntagResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> |  | The tag keys that have been removed from the cluster. |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`InvalidARNFault`](shapes-1.md#invalidarnfault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault), [`TagNotFoundFault`](shapes-1.md#tagnotfoundfault)

### `UpdateCluster`

- Modifies the settings for a DAX cluster. You can use this action to change one or more cluster configuration parameters by specifying the parameters and the new values.
- HTTP: `POST /` with `X-Amz-Target: AmazonDAXV3.UpdateCluster`
- CLI: `aws dax update-cluster`
- boto3: `update_cluster` (client `dax`)
- IAM actions: `dax:UpdateCluster`

Request (`UpdateClusterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterName` | string | yes |  | The name of the DAX cluster to be modified. |
| `Description` | string | no |  | A description of the changes being made to the cluster. |
| `PreferredMaintenanceWindow` | string | no |  | A range of time when maintenance of DAX cluster software will be performed. For example: `sun:01:00-sun:09:00`. Cluster maintenance normally takes less than 30 minutes, and is performed automatically within the maintenance window. |
| `NotificationTopicArn` | string | no |  | The Amazon Resource Name (ARN) that identifies the topic. |
| `NotificationTopicStatus` | string | no |  | The current state of the topic. A value of “active” means that notifications will be sent to the topic. A value of “inactive” means that notifications will not be sent to the topic. |
| `ParameterGroupName` | string | no |  | The name of a parameter group for this cluster. |
| `SecurityGroupIds` | list<string> | no |  | A list of user-specified security group IDs to be assigned to each node in the DAX cluster. If this parameter is not specified, DAX assigns the default VPC security group to each node. |

Response (`UpdateClusterResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Cluster` | [Cluster](shapes-1.md#cluster) |  | A description of the DAX cluster, after it has been modified. |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault), [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterGroupStateFault`](shapes-1.md#invalidparametergroupstatefault), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ParameterGroupNotFoundFault`](shapes-1.md#parametergroupnotfoundfault), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault)

### `UpdateParameterGroup`

- Modifies the parameters of a parameter group. You can modify up to 20 parameters in a single request by submitting a list parameter name and value pairs.
- HTTP: `POST /` with `X-Amz-Target: AmazonDAXV3.UpdateParameterGroup`
- CLI: `aws dax update-parameter-group`
- boto3: `update_parameter_group` (client `dax`)
- IAM actions: `dax:UpdateParameterGroup`

Request (`UpdateParameterGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterGroupName` | string | yes |  | The name of the parameter group. |
| `ParameterNameValues` | list<[ParameterNameValue](shapes-1.md#parameternamevalue)> | yes |  | An array of name-value pairs for the parameters in the group. Each element in the array represents a single parameter.<br>Note:<br>`record-ttl-millis` and `query-ttl-millis` are the only supported parameter names. For more details, see [Configuring TTL Settings](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.cluster-management.html#DAX.cluster-management.custom-settings.ttl). |

Response (`UpdateParameterGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ParameterGroup` | [ParameterGroup](shapes-1.md#parametergroup) |  | The parameter group that has been modified. |

Errors: [`InvalidParameterCombinationException`](shapes-1.md#invalidparametercombinationexception), [`InvalidParameterGroupStateFault`](shapes-1.md#invalidparametergroupstatefault), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`ParameterGroupNotFoundFault`](shapes-1.md#parametergroupnotfoundfault), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault)

### `UpdateSubnetGroup`

- Modifies an existing subnet group.
- HTTP: `POST /` with `X-Amz-Target: AmazonDAXV3.UpdateSubnetGroup`
- CLI: `aws dax update-subnet-group`
- boto3: `update_subnet_group` (client `dax`)
- IAM actions: `dax:UpdateSubnetGroup`

Request (`UpdateSubnetGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetGroupName` | string | yes |  | The name of the subnet group. |
| `Description` | string | no |  | A description of the subnet group. |
| `SubnetIds` | list<string> | no |  | A list of subnet IDs in the subnet group. |

Response (`UpdateSubnetGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SubnetGroup` | [SubnetGroup](shapes-1.md#subnetgroup) |  | The subnet group that has been modified. |

Errors: [`InvalidSubnet`](shapes-1.md#invalidsubnet), [`ServiceLinkedRoleNotFoundFault`](shapes-1.md#servicelinkedrolenotfoundfault), [`SubnetGroupNotFoundFault`](shapes-1.md#subnetgroupnotfoundfault), [`SubnetInUse`](shapes-1.md#subnetinuse), [`SubnetNotAllowedFault`](shapes-1.md#subnetnotallowedfault), [`SubnetQuotaExceededFault`](shapes-1.md#subnetquotaexceededfault)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/dax/service/2017-04-19/dax-2017-04-19.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_dax.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/dax/2017-04-19/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/dax/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
