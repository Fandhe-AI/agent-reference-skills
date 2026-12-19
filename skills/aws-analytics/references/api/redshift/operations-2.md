---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/redshift/service/2012-12-01/redshift-2012-12-01.json
---

# Amazon Redshift operations (redshift) (part 2/3)

## Signature / Usage

Operations of `redshift` (sdkId `Redshift`, protocol `awsQuery`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `DescribeClusterParameters`, built from the `awsQuery` protocol (`Action` and the service `version`); no values or body.

```http
POST / HTTP/1.1

Action=DescribeClusterParameters&Version=2012-12-01
```

## Options / Props

### `DescribeClusterParameters`

- Returns a detailed list of parameters contained within the specified Amazon Redshift parameter group. For each parameter the response includes information such as parameter name, description, data type, value, whether the parameter value is modifiable, and so on.<br>You can specify source filter to retrieve parameters of only specific type. For example, to retrieve parameters that were modified by a user action such as from ModifyClusterParameterGroup, you can specify source equal to user.<br>For more information about parameters and parameter groups, go to [Amazon Redshift Parameter Groups](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-parameter-groups.html) in the Amazon Redshift Cluster Management Guide.
- HTTP: `POST /` with `Action=DescribeClusterParameters`
- CLI: `aws redshift describe-cluster-parameters`
- boto3: `describe_cluster_parameters` (client `redshift`)
- IAM actions: `redshift:DescribeClusterParameters`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Parameters`, pageSize `MaxRecords`

Request (`DescribeClusterParametersMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterGroupName` | string | yes | length 0..2147483647 | The name of a cluster parameter group for which to return details. |
| `Source` | string | no | length 0..2147483647 | The parameter types to return. Specify `user` to show parameters that are different form the default. Similarly, specify `engine-default` to show parameters that are the same as the default parameter group.<br>Default: All parameter types returned.<br>Valid Values: `user` \| `engine-default` |
| `MaxRecords` | integer | no |  | The maximum number of response records to return in each call. If the number of remaining response records exceeds the specified `MaxRecords` value, a value is returned in a `marker` field of the response. You can retrieve the next set of records by retrying the command with the returned marker value.<br>Default: `100`<br>Constraints: minimum 20, maximum 100. |
| `Marker` | string | no | length 0..2147483647 | An optional parameter that specifies the starting point to return a set of response records. When the results of a DescribeClusterParameters request exceed the value specified in `MaxRecords`, Amazon Web Services returns a value in the `Marker` field of the response. You can retrieve the next set of response records by providing the returned marker value in the `Marker` parameter and retrying the request. |

Response (`ClusterParameterGroupDetails`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Parameters` | list<[Parameter](shapes-2.md#parameter)> |  | A list of Parameter instances. Each instance lists the parameters of one cluster parameter group. |
| `Marker` | string | length 0..2147483647 | A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned marker value in the `Marker` parameter and retrying the command. If the `Marker` field is empty, all response records have been retrieved for the request. |

Errors: [`ClusterParameterGroupNotFoundFault`](shapes-1.md#clusterparametergroupnotfoundfault)

### `DescribeClusterSecurityGroups`

- Returns information about Amazon Redshift security groups. If the name of a security group is specified, the response will contain only information about only that security group.<br>For information about managing security groups, go to [Amazon Redshift Cluster Security Groups](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-security-groups.html) in the Amazon Redshift Cluster Management Guide.<br>If you specify both tag keys and tag values in the same request, Amazon Redshift returns all security groups that match any combination of the specified keys and values. For example, if you have `owner` and `environment` for tag keys, and `admin` and `test` for tag values, all security groups that have any combination of those values are returned.<br>If both tag keys and values are omitted from the request, security groups are returned regardless of whether they have tag keys or values associated with them.
- HTTP: `POST /` with `Action=DescribeClusterSecurityGroups`
- CLI: `aws redshift describe-cluster-security-groups`
- boto3: `describe_cluster_security_groups` (client `redshift`)
- IAM actions: `redshift:DescribeClusterSecurityGroups`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `ClusterSecurityGroups`, pageSize `MaxRecords`

Request (`DescribeClusterSecurityGroupsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterSecurityGroupName` | string | no | length 0..2147483647 | The name of a cluster security group for which you are requesting details. You must specify either the Marker parameter or a ClusterSecurityGroupName parameter, but not both.<br>Example: `securitygroup1` |
| `MaxRecords` | integer | no |  | The maximum number of response records to return in each call. If the number of remaining response records exceeds the specified `MaxRecords` value, a value is returned in a `marker` field of the response. You can retrieve the next set of records by retrying the command with the returned marker value.<br>Default: `100`<br>Constraints: minimum 20, maximum 100. |
| `Marker` | string | no | length 0..2147483647 | An optional parameter that specifies the starting point to return a set of response records. When the results of a DescribeClusterSecurityGroups request exceed the value specified in `MaxRecords`, Amazon Web Services returns a value in the `Marker` field of the response. You can retrieve the next set of response records by providing the returned marker value in the `Marker` parameter and retrying the request.<br>Constraints: You must specify either the ClusterSecurityGroupName parameter or the Marker parameter, but not both. |
| `TagKeys` | list<string> | no |  | A tag key or keys for which you want to return all matching cluster security groups that are associated with the specified key or keys. For example, suppose that you have security groups that are tagged with keys called `owner` and `environment`. If you specify both of these tag keys in the request, Amazon Redshift returns a response with the security groups that have either or both of these tag keys associated with them. |
| `TagValues` | list<string> | no |  | A tag value or values for which you want to return all matching cluster security groups that are associated with the specified tag value or values. For example, suppose that you have security groups that are tagged with values called `admin` and `test`. If you specify both of these tag values in the request, Amazon Redshift returns a response with the security groups that have either or both of these tag values associated with them. |

Response (`ClusterSecurityGroupMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string | length 0..2147483647 | A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned marker value in the `Marker` parameter and retrying the command. If the `Marker` field is empty, all response records have been retrieved for the request. |
| `ClusterSecurityGroups` | list<[ClusterSecurityGroup](shapes-2.md#clustersecuritygroup)> |  | A list of ClusterSecurityGroup instances. |

Errors: [`ClusterSecurityGroupNotFoundFault`](shapes-1.md#clustersecuritygroupnotfoundfault), [`InvalidTagFault`](shapes-1.md#invalidtagfault)

### `DescribeClusterSnapshots`

- Returns one or more snapshot objects, which contain metadata about your cluster snapshots. By default, this operation returns information about all snapshots of all clusters that are owned by your Amazon Web Services account. No information is returned for snapshots owned by inactive Amazon Web Services accounts.<br>If you specify both tag keys and tag values in the same request, Amazon Redshift returns all snapshots that match any combination of the specified keys and values. For example, if you have `owner` and `environment` for tag keys, and `admin` and `test` for tag values, all snapshots that have any combination of those values are returned. Only snapshots that you own are returned in the response; shared snapshots are not returned with the tag key and tag value request parameters.<br>If both tag keys and values are omitted from the request, snapshots are returned regardless of whether they have tag keys or values associated with them.
- HTTP: `POST /` with `Action=DescribeClusterSnapshots`
- CLI: `aws redshift describe-cluster-snapshots`
- boto3: `describe_cluster_snapshots` (client `redshift`)
- IAM actions: `redshift:DescribeClusterSnapshots`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Snapshots`, pageSize `MaxRecords`

Request (`DescribeClusterSnapshotsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | no | length 0..2147483647 | The identifier of the cluster which generated the requested snapshots. |
| `SnapshotIdentifier` | string | no | length 0..2147483647 | The snapshot identifier of the snapshot about which to return information. |
| `SnapshotArn` | string | no | length 0..2147483647 | The Amazon Resource Name (ARN) of the snapshot associated with the message to describe cluster snapshots. |
| `SnapshotType` | string | no | length 0..2147483647 | The type of snapshots for which you are requesting information. By default, snapshots of all types are returned.<br>Valid Values: `automated` \| `manual` |
| `StartTime` | timestamp | no |  | A value that requests only snapshots created at or after the specified time. The time value is specified in ISO 8601 format. For more information about ISO 8601, go to the [ISO8601 Wikipedia page.](http://en.wikipedia.org/wiki/ISO_8601)<br>Example: `2012-07-16T18:00:00Z` |
| `EndTime` | timestamp | no |  | A time value that requests only snapshots created at or before the specified time. The time value is specified in ISO 8601 format. For more information about ISO 8601, go to the [ISO8601 Wikipedia page.](http://en.wikipedia.org/wiki/ISO_8601)<br>Example: `2012-07-16T18:00:00Z` |
| `MaxRecords` | integer | no |  | The maximum number of response records to return in each call. If the number of remaining response records exceeds the specified `MaxRecords` value, a value is returned in a `marker` field of the response. You can retrieve the next set of records by retrying the command with the returned marker value.<br>Default: `100`<br>Constraints: minimum 20, maximum 100. |
| `Marker` | string | no | length 0..2147483647 | An optional parameter that specifies the starting point to return a set of response records. When the results of a DescribeClusterSnapshots request exceed the value specified in `MaxRecords`, Amazon Web Services returns a value in the `Marker` field of the response. You can retrieve the next set of response records by providing the returned marker value in the `Marker` parameter and retrying the request. |
| `OwnerAccount` | string | no | length 0..2147483647 | The Amazon Web Services account used to create or copy the snapshot. Use this field to filter the results to snapshots owned by a particular account. To describe snapshots you own, either specify your Amazon Web Services account, or do not specify the parameter. |
| `TagKeys` | list<string> | no |  | A tag key or keys for which you want to return all matching cluster snapshots that are associated with the specified key or keys. For example, suppose that you have snapshots that are tagged with keys called `owner` and `environment`. If you specify both of these tag keys in the request, Amazon Redshift returns a response with the snapshots that have either or both of these tag keys associated with them. |
| `TagValues` | list<string> | no |  | A tag value or values for which you want to return all matching cluster snapshots that are associated with the specified tag value or values. For example, suppose that you have snapshots that are tagged with values called `admin` and `test`. If you specify both of these tag values in the request, Amazon Redshift returns a response with the snapshots that have either or both of these tag values associated with them. |
| `ClusterExists` | boolean | no |  | A value that indicates whether to return snapshots only for an existing cluster. You can perform table-level restore only by using a snapshot of an existing cluster, that is, a cluster that has not been deleted. Values for this parameter work as follows:<br>- If `ClusterExists` is set to `true`, `ClusterIdentifier` is required.<br>- If `ClusterExists` is set to `false` and `ClusterIdentifier` isn't specified, all snapshots associated with deleted clusters (orphaned snapshots) are returned.<br>- If `ClusterExists` is set to `false` and `ClusterIdentifier` is specified for a deleted cluster, snapshots associated with that cluster are returned.<br>- If `ClusterExists` is set to `false` and `ClusterIdentifier` is specified for an existing cluster, no snapshots are returned. |
| `SortingEntities` | list<[SnapshotSortingEntity](shapes-2.md#snapshotsortingentity)> | no |  |  |

Response (`SnapshotMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string | length 0..2147483647 | A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned marker value in the `Marker` parameter and retrying the command. If the `Marker` field is empty, all response records have been retrieved for the request. |
| `Snapshots` | list<[Snapshot](shapes-2.md#snapshot)> |  | A list of Snapshot instances. |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`ClusterSnapshotNotFoundFault`](shapes-1.md#clustersnapshotnotfoundfault), [`InvalidTagFault`](shapes-1.md#invalidtagfault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `DescribeClusterSubnetGroups`

- Returns one or more cluster subnet group objects, which contain metadata about your cluster subnet groups. By default, this operation returns information about all cluster subnet groups that are defined in your Amazon Web Services account.<br>If you specify both tag keys and tag values in the same request, Amazon Redshift returns all subnet groups that match any combination of the specified keys and values. For example, if you have `owner` and `environment` for tag keys, and `admin` and `test` for tag values, all subnet groups that have any combination of those values are returned.<br>If both tag keys and values are omitted from the request, subnet groups are returned regardless of whether they have tag keys or values associated with them.
- HTTP: `POST /` with `Action=DescribeClusterSubnetGroups`
- CLI: `aws redshift describe-cluster-subnet-groups`
- boto3: `describe_cluster_subnet_groups` (client `redshift`)
- IAM actions: `redshift:DescribeClusterSubnetGroups`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `ClusterSubnetGroups`, pageSize `MaxRecords`

Request (`DescribeClusterSubnetGroupsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterSubnetGroupName` | string | no | length 0..2147483647 | The name of the cluster subnet group for which information is requested. |
| `MaxRecords` | integer | no |  | The maximum number of response records to return in each call. If the number of remaining response records exceeds the specified `MaxRecords` value, a value is returned in a `marker` field of the response. You can retrieve the next set of records by retrying the command with the returned marker value.<br>Default: `100`<br>Constraints: minimum 20, maximum 100. |
| `Marker` | string | no | length 0..2147483647 | An optional parameter that specifies the starting point to return a set of response records. When the results of a DescribeClusterSubnetGroups request exceed the value specified in `MaxRecords`, Amazon Web Services returns a value in the `Marker` field of the response. You can retrieve the next set of response records by providing the returned marker value in the `Marker` parameter and retrying the request. |
| `TagKeys` | list<string> | no |  | A tag key or keys for which you want to return all matching cluster subnet groups that are associated with the specified key or keys. For example, suppose that you have subnet groups that are tagged with keys called `owner` and `environment`. If you specify both of these tag keys in the request, Amazon Redshift returns a response with the subnet groups that have either or both of these tag keys associated with them. |
| `TagValues` | list<string> | no |  | A tag value or values for which you want to return all matching cluster subnet groups that are associated with the specified tag value or values. For example, suppose that you have subnet groups that are tagged with values called `admin` and `test`. If you specify both of these tag values in the request, Amazon Redshift returns a response with the subnet groups that have either or both of these tag values associated with them. |

Response (`ClusterSubnetGroupMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string | length 0..2147483647 | A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned marker value in the `Marker` parameter and retrying the command. If the `Marker` field is empty, all response records have been retrieved for the request. |
| `ClusterSubnetGroups` | list<[ClusterSubnetGroup](shapes-2.md#clustersubnetgroup)> |  | A list of ClusterSubnetGroup instances. |

Errors: [`ClusterSubnetGroupNotFoundFault`](shapes-1.md#clustersubnetgroupnotfoundfault), [`InvalidTagFault`](shapes-1.md#invalidtagfault)

### `DescribeClusterTracks`

- Returns a list of all the available maintenance tracks.
- HTTP: `POST /` with `Action=DescribeClusterTracks`
- CLI: `aws redshift describe-cluster-tracks`
- boto3: `describe_cluster_tracks` (client `redshift`)
- IAM actions: `redshift:DescribeClusterTracks`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `MaintenanceTracks`, pageSize `MaxRecords`

Request (`DescribeClusterTracksMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaintenanceTrackName` | string | no | length 0..2147483647 | The name of the maintenance track. |
| `MaxRecords` | integer | no |  | An integer value for the maximum number of maintenance tracks to return. |
| `Marker` | string | no | length 0..2147483647 | An optional parameter that specifies the starting point to return a set of response records. When the results of a `DescribeClusterTracks` request exceed the value specified in `MaxRecords`, Amazon Redshift returns a value in the `Marker` field of the response. You can retrieve the next set of response records by providing the returned marker value in the `Marker` parameter and retrying the request. |

Response (`TrackListMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MaintenanceTracks` | list<[MaintenanceTrack](shapes-2.md#maintenancetrack)> |  | A list of maintenance tracks output by the `DescribeClusterTracks` operation. |
| `Marker` | string | length 0..2147483647 | The starting point to return a set of response tracklist records. You can retrieve the next set of response records by providing the returned marker value in the `Marker` parameter and retrying the request. |

Errors: [`InvalidClusterTrackFault`](shapes-1.md#invalidclustertrackfault), [`UnauthorizedOperation`](shapes-2.md#unauthorizedoperation)

### `DescribeClusterVersions`

- Returns descriptions of the available Amazon Redshift cluster versions. You can call this operation even before creating any clusters to learn more about the Amazon Redshift versions. For more information about managing clusters, go to [Amazon Redshift Clusters](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-clusters.html) in the Amazon Redshift Cluster Management Guide.
- HTTP: `POST /` with `Action=DescribeClusterVersions`
- CLI: `aws redshift describe-cluster-versions`
- boto3: `describe_cluster_versions` (client `redshift`)
- IAM actions: `redshift:DescribeClusterVersions`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `ClusterVersions`, pageSize `MaxRecords`

Request (`DescribeClusterVersionsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterVersion` | string | no | length 0..2147483647 | The specific cluster version to return.<br>Example: `1.0` |
| `ClusterParameterGroupFamily` | string | no | length 0..2147483647 | The name of a specific cluster parameter group family to return details for.<br>Constraints:<br>- Must be 1 to 255 alphanumeric characters<br>- First character must be a letter<br>- Cannot end with a hyphen or contain two consecutive hyphens |
| `MaxRecords` | integer | no |  | The maximum number of response records to return in each call. If the number of remaining response records exceeds the specified `MaxRecords` value, a value is returned in a `marker` field of the response. You can retrieve the next set of records by retrying the command with the returned marker value.<br>Default: `100`<br>Constraints: minimum 20, maximum 100. |
| `Marker` | string | no | length 0..2147483647 | An optional parameter that specifies the starting point to return a set of response records. When the results of a DescribeClusterVersions request exceed the value specified in `MaxRecords`, Amazon Web Services returns a value in the `Marker` field of the response. You can retrieve the next set of response records by providing the returned marker value in the `Marker` parameter and retrying the request. |

Response (`ClusterVersionsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string | length 0..2147483647 | A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned marker value in the `Marker` parameter and retrying the command. If the `Marker` field is empty, all response records have been retrieved for the request. |
| `ClusterVersions` | list<[ClusterVersion](shapes-1.md#clusterversion)> |  | A list of `Version` elements. |

### `DescribeClusters`

- Returns properties of provisioned clusters including general cluster properties, cluster database properties, maintenance and backup properties, and security and access properties. This operation supports pagination. For more information about managing clusters, go to [Amazon Redshift Clusters](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-clusters.html) in the Amazon Redshift Cluster Management Guide.<br>If you specify both tag keys and tag values in the same request, Amazon Redshift returns all clusters that match any combination of the specified keys and values. For example, if you have `owner` and `environment` for tag keys, and `admin` and `test` for tag values, all clusters that have any combination of those values are returned.<br>If both tag keys and values are omitted from the request, clusters are returned regardless of whether they have tag keys or values associated with them.
- HTTP: `POST /` with `Action=DescribeClusters`
- CLI: `aws redshift describe-clusters`
- boto3: `describe_clusters` (client `redshift`)
- IAM actions: `redshift:DescribeClusters`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Clusters`, pageSize `MaxRecords`

Request (`DescribeClustersMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | no | length 0..2147483647 | The unique identifier of a cluster whose properties you are requesting. This parameter is case sensitive.<br>The default is that all clusters defined for an account are returned. |
| `MaxRecords` | integer | no |  | The maximum number of response records to return in each call. If the number of remaining response records exceeds the specified `MaxRecords` value, a value is returned in a `marker` field of the response. You can retrieve the next set of records by retrying the command with the returned marker value.<br>Default: `100`<br>Constraints: minimum 20, maximum 100. |
| `Marker` | string | no | length 0..2147483647 | An optional parameter that specifies the starting point to return a set of response records. When the results of a DescribeClusters request exceed the value specified in `MaxRecords`, Amazon Web Services returns a value in the `Marker` field of the response. You can retrieve the next set of response records by providing the returned marker value in the `Marker` parameter and retrying the request.<br>Constraints: You can specify either the ClusterIdentifier parameter or the Marker parameter, but not both. |
| `TagKeys` | list<string> | no |  | A tag key or keys for which you want to return all matching clusters that are associated with the specified key or keys. For example, suppose that you have clusters that are tagged with keys called `owner` and `environment`. If you specify both of these tag keys in the request, Amazon Redshift returns a response with the clusters that have either or both of these tag keys associated with them. |
| `TagValues` | list<string> | no |  | A tag value or values for which you want to return all matching clusters that are associated with the specified tag value or values. For example, suppose that you have clusters that are tagged with values called `admin` and `test`. If you specify both of these tag values in the request, Amazon Redshift returns a response with the clusters that have either or both of these tag values associated with them. |

Response (`ClustersMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string | length 0..2147483647 | A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned marker value in the `Marker` parameter and retrying the command. If the `Marker` field is empty, all response records have been retrieved for the request. |
| `Clusters` | list<[Cluster](shapes-3.md#cluster)> |  | A list of `Cluster` objects, where each object describes one cluster. |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`InvalidTagFault`](shapes-1.md#invalidtagfault)

### `DescribeCustomDomainAssociations`

- Contains information about custom domain associations for a cluster.
- HTTP: `POST /` with `Action=DescribeCustomDomainAssociations`
- CLI: `aws redshift describe-custom-domain-associations`
- boto3: `describe_custom_domain_associations` (client `redshift`)
- IAM actions: `redshift:DescribeCustomDomainAssociations`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Associations`, pageSize `MaxRecords`

Request (`DescribeCustomDomainAssociationsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomDomainName` | string | no | length 1..253; pattern `^(((?!-)[A-Za-z0-9-]{0,62}[A-Za-z0-9])\.)+((?!-)[A-Za-z0-9-]{1,62}[A-Za-z0-9])$` | The custom domain name for the custom domain association. |
| `CustomDomainCertificateArn` | string | no | length 20..2048; pattern `^arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The certificate Amazon Resource Name (ARN) for the custom domain association. |
| `MaxRecords` | integer | no |  | The maximum records setting for the associated custom domain. |
| `Marker` | string | no | length 0..2147483647 | The marker for the custom domain association. |

Response (`CustomDomainAssociationsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string | length 0..2147483647 | The marker for the custom domain association. |
| `Associations` | list<[Association](shapes-1.md#association)> |  | The associations for the custom domain. |

Errors: [`CustomDomainAssociationNotFoundFault`](shapes-1.md#customdomainassociationnotfoundfault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `DescribeDataShares`

- Shows the status of any inbound or outbound datashares available in the specified account.
- HTTP: `POST /` with `Action=DescribeDataShares`
- CLI: `aws redshift describe-data-shares`
- boto3: `describe_data_shares` (client `redshift`)
- IAM actions: `redshift:DescribeDataShares`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `DataShares`, pageSize `MaxRecords`

Request (`DescribeDataSharesMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataShareArn` | string | no | length 0..2147483647 | The Amazon resource name (ARN) of the datashare to describe details of. |
| `MaxRecords` | integer | no |  | The maximum number of response records to return in each call. If the number of remaining response records exceeds the specified `MaxRecords` value, a value is returned in a `marker` field of the response. You can retrieve the next set of records by retrying the command with the returned marker value. |
| `Marker` | string | no | length 0..2147483647 | An optional parameter that specifies the starting point to return a set of response records. When the results of a DescribeDataShares request exceed the value specified in `MaxRecords`, Amazon Web Services returns a value in the `Marker` field of the response. You can retrieve the next set of response records by providing the returned marker value in the `Marker` parameter and retrying the request. |

Response (`DescribeDataSharesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DataShares` | list<[DataShare](shapes-1.md#datashare)> |  | The results returned from describing datashares. |
| `Marker` | string | length 0..2147483647 | An optional parameter that specifies the starting point to return a set of response records. When the results of a DescribeDataShares request exceed the value specified in `MaxRecords`, Amazon Web Services returns a value in the `Marker` field of the response. You can retrieve the next set of response records by providing the returned marker value in the `Marker` parameter and retrying the request. |

Errors: [`InvalidDataShareFault`](shapes-1.md#invaliddatasharefault)

### `DescribeDataSharesForConsumer`

- Returns a list of datashares where the account identifier being called is a consumer account identifier.
- HTTP: `POST /` with `Action=DescribeDataSharesForConsumer`
- CLI: `aws redshift describe-data-shares-for-consumer`
- boto3: `describe_data_shares_for_consumer` (client `redshift`)
- IAM actions: `redshift:DescribeDataSharesForConsumer`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `DataShares`, pageSize `MaxRecords`

Request (`DescribeDataSharesForConsumerMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConsumerArn` | string | no | length 0..2147483647 | The Amazon Resource Name (ARN) of the consumer namespace that returns in the list of datashares. |
| `Status` | [DataShareStatusForConsumer](shapes-1.md#datasharestatusforconsumer) | no |  | An identifier giving the status of a datashare in the consumer cluster. If this field is specified, Amazon Redshift returns the list of datashares that have the specified status. |
| `MaxRecords` | integer | no |  | The maximum number of response records to return in each call. If the number of remaining response records exceeds the specified `MaxRecords` value, a value is returned in a `marker` field of the response. You can retrieve the next set of records by retrying the command with the returned marker value. |
| `Marker` | string | no | length 0..2147483647 | An optional parameter that specifies the starting point to return a set of response records. When the results of a DescribeDataSharesForConsumer request exceed the value specified in `MaxRecords`, Amazon Web Services returns a value in the `Marker` field of the response. You can retrieve the next set of response records by providing the returned marker value in the `Marker` parameter and retrying the request. |

Response (`DescribeDataSharesForConsumerResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DataShares` | list<[DataShare](shapes-1.md#datashare)> |  | Shows the results of datashares available for consumers. |
| `Marker` | string | length 0..2147483647 | An optional parameter that specifies the starting point to return a set of response records. When the results of a DescribeDataSharesForConsumer request exceed the value specified in `MaxRecords`, Amazon Web Services returns a value in the `Marker` field of the response. You can retrieve the next set of response records by providing the returned marker value in the `Marker` parameter and retrying the request. |

Errors: [`InvalidNamespaceFault`](shapes-1.md#invalidnamespacefault)

### `DescribeDataSharesForProducer`

- Returns a list of datashares when the account identifier being called is a producer account identifier.
- HTTP: `POST /` with `Action=DescribeDataSharesForProducer`
- CLI: `aws redshift describe-data-shares-for-producer`
- boto3: `describe_data_shares_for_producer` (client `redshift`)
- IAM actions: `redshift:DescribeDataSharesForProducer`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `DataShares`, pageSize `MaxRecords`

Request (`DescribeDataSharesForProducerMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProducerArn` | string | no | length 0..2147483647 | The Amazon Resource Name (ARN) of the producer namespace that returns in the list of datashares. |
| `Status` | [DataShareStatusForProducer](shapes-1.md#datasharestatusforproducer) | no |  | An identifier giving the status of a datashare in the producer. If this field is specified, Amazon Redshift returns the list of datashares that have the specified status. |
| `MaxRecords` | integer | no |  | The maximum number of response records to return in each call. If the number of remaining response records exceeds the specified `MaxRecords` value, a value is returned in a `marker` field of the response. You can retrieve the next set of records by retrying the command with the returned marker value. |
| `Marker` | string | no | length 0..2147483647 | An optional parameter that specifies the starting point to return a set of response records. When the results of a DescribeDataSharesForProducer request exceed the value specified in `MaxRecords`, Amazon Web Services returns a value in the `Marker` field of the response. You can retrieve the next set of response records by providing the returned marker value in the `Marker` parameter and retrying the request. |

Response (`DescribeDataSharesForProducerResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DataShares` | list<[DataShare](shapes-1.md#datashare)> |  | Shows the results of datashares available for producers. |
| `Marker` | string | length 0..2147483647 | An optional parameter that specifies the starting point to return a set of response records. When the results of a DescribeDataSharesForProducer request exceed the value specified in `MaxRecords`, Amazon Web Services returns a value in the `Marker` field of the response. You can retrieve the next set of response records by providing the returned marker value in the `Marker` parameter and retrying the request. |

Errors: [`InvalidNamespaceFault`](shapes-1.md#invalidnamespacefault)

### `DescribeDefaultClusterParameters`

- Returns a list of parameter settings for the specified parameter group family.<br>For more information about parameters and parameter groups, go to [Amazon Redshift Parameter Groups](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-parameter-groups.html) in the Amazon Redshift Cluster Management Guide.
- HTTP: `POST /` with `Action=DescribeDefaultClusterParameters`
- CLI: `aws redshift describe-default-cluster-parameters`
- boto3: `describe_default_cluster_parameters` (client `redshift`)
- IAM actions: `redshift:DescribeDefaultClusterParameters`
- Paginated: inputToken `Marker`, outputToken `DefaultClusterParameters.Marker`, items `DefaultClusterParameters.Parameters`, pageSize `MaxRecords`

Request (`DescribeDefaultClusterParametersMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterGroupFamily` | string | yes | length 0..2147483647 | The name of the cluster parameter group family. |
| `MaxRecords` | integer | no |  | The maximum number of response records to return in each call. If the number of remaining response records exceeds the specified `MaxRecords` value, a value is returned in a `marker` field of the response. You can retrieve the next set of records by retrying the command with the returned marker value.<br>Default: `100`<br>Constraints: minimum 20, maximum 100. |
| `Marker` | string | no | length 0..2147483647 | An optional parameter that specifies the starting point to return a set of response records. When the results of a DescribeDefaultClusterParameters request exceed the value specified in `MaxRecords`, Amazon Web Services returns a value in the `Marker` field of the response. You can retrieve the next set of response records by providing the returned marker value in the `Marker` parameter and retrying the request. |

Response (`DescribeDefaultClusterParametersResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DefaultClusterParameters` | [DefaultClusterParameters](shapes-2.md#defaultclusterparameters) |  |  |

### `DescribeEndpointAccess`

- Describes a Redshift-managed VPC endpoint.
- HTTP: `POST /` with `Action=DescribeEndpointAccess`
- CLI: `aws redshift describe-endpoint-access`
- boto3: `describe_endpoint_access` (client `redshift`)
- IAM actions: `redshift:DescribeEndpointAccess`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `EndpointAccessList`, pageSize `MaxRecords`

Request (`DescribeEndpointAccessMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | no | length 0..2147483647 | The cluster identifier associated with the described endpoint. |
| `ResourceOwner` | string | no | length 0..2147483647 | The Amazon Web Services account ID of the owner of the cluster. |
| `EndpointName` | string | no | length 0..2147483647 | The name of the endpoint to be described. |
| `VpcId` | string | no | length 0..2147483647 | The virtual private cloud (VPC) identifier with access to the cluster. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a `Marker` is included in the response so that the remaining results can be retrieved. |
| `Marker` | string | no | length 0..2147483647 | An optional pagination token provided by a previous `DescribeEndpointAccess` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by the `MaxRecords` parameter. |

Response (`EndpointAccessList`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EndpointAccessList` | list<[EndpointAccess](shapes-3.md#endpointaccess)> |  | The list of endpoints with access to the cluster. |
| `Marker` | string | length 0..2147483647 | An optional pagination token provided by a previous `DescribeEndpointAccess` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by the `MaxRecords` parameter. |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`EndpointNotFoundFault`](shapes-1.md#endpointnotfoundfault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault)

### `DescribeEndpointAuthorization`

- Describes an endpoint authorization.
- HTTP: `POST /` with `Action=DescribeEndpointAuthorization`
- CLI: `aws redshift describe-endpoint-authorization`
- boto3: `describe_endpoint_authorization` (client `redshift`)
- IAM actions: `redshift:DescribeEndpointAuthorization`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `EndpointAuthorizationList`, pageSize `MaxRecords`

Request (`DescribeEndpointAuthorizationMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | no | length 0..2147483647 | The cluster identifier of the cluster to access. |
| `Account` | string | no | length 0..2147483647 | The Amazon Web Services account ID of either the cluster owner (grantor) or grantee. If `Grantee` parameter is true, then the `Account` value is of the grantor. |
| `Grantee` | boolean | no |  | Indicates whether to check authorization from a grantor or grantee point of view. If true, Amazon Redshift returns endpoint authorizations that you've been granted. If false (default), checks authorization from a grantor point of view. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a `Marker` is included in the response so that the remaining results can be retrieved. |
| `Marker` | string | no | length 0..2147483647 | An optional pagination token provided by a previous `DescribeEndpointAuthorization` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by the `MaxRecords` parameter. |

Response (`EndpointAuthorizationList`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EndpointAuthorizationList` | list<[EndpointAuthorization](shapes-1.md#endpointauthorization)> |  | The authorizations to an endpoint. |
| `Marker` | string | length 0..2147483647 | An optional pagination token provided by a previous `DescribeEndpointAuthorization` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by the `MaxRecords` parameter. |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `DescribeEventCategories`

- Displays a list of event categories for all event source types, or for a specified source type. For a list of the event categories and source types, go to [Amazon Redshift Event Notifications](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-event-notifications.html).
- HTTP: `POST /` with `Action=DescribeEventCategories`
- CLI: `aws redshift describe-event-categories`
- boto3: `describe_event_categories` (client `redshift`)
- IAM actions: `redshift:DescribeEventCategories`

Request (`DescribeEventCategoriesMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceType` | string | no | length 0..2147483647 | The source type, such as cluster or parameter group, to which the described event categories apply.<br>Valid values: cluster, cluster-snapshot, cluster-parameter-group, cluster-security-group, and scheduled-action. |

Response (`EventCategoriesMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventCategoriesMapList` | list<[EventCategoriesMap](shapes-1.md#eventcategoriesmap)> |  | A list of event categories descriptions. |

### `DescribeEventSubscriptions`

- Lists descriptions of all the Amazon Redshift event notification subscriptions for a customer account. If you specify a subscription name, lists the description for that subscription.<br>If you specify both tag keys and tag values in the same request, Amazon Redshift returns all event notification subscriptions that match any combination of the specified keys and values. For example, if you have `owner` and `environment` for tag keys, and `admin` and `test` for tag values, all subscriptions that have any combination of those values are returned.<br>If both tag keys and values are omitted from the request, subscriptions are returned regardless of whether they have tag keys or values associated with them.
- HTTP: `POST /` with `Action=DescribeEventSubscriptions`
- CLI: `aws redshift describe-event-subscriptions`
- boto3: `describe_event_subscriptions` (client `redshift`)
- IAM actions: `redshift:DescribeEventSubscriptions`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `EventSubscriptionsList`, pageSize `MaxRecords`

Request (`DescribeEventSubscriptionsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubscriptionName` | string | no | length 0..2147483647 | The name of the Amazon Redshift event notification subscription to be described. |
| `MaxRecords` | integer | no |  | The maximum number of response records to return in each call. If the number of remaining response records exceeds the specified `MaxRecords` value, a value is returned in a `marker` field of the response. You can retrieve the next set of records by retrying the command with the returned marker value.<br>Default: `100`<br>Constraints: minimum 20, maximum 100. |
| `Marker` | string | no | length 0..2147483647 | An optional parameter that specifies the starting point to return a set of response records. When the results of a DescribeEventSubscriptions request exceed the value specified in `MaxRecords`, Amazon Web Services returns a value in the `Marker` field of the response. You can retrieve the next set of response records by providing the returned marker value in the `Marker` parameter and retrying the request. |
| `TagKeys` | list<string> | no |  | A tag key or keys for which you want to return all matching event notification subscriptions that are associated with the specified key or keys. For example, suppose that you have subscriptions that are tagged with keys called `owner` and `environment`. If you specify both of these tag keys in the request, Amazon Redshift returns a response with the subscriptions that have either or both of these tag keys associated with them. |
| `TagValues` | list<string> | no |  | A tag value or values for which you want to return all matching event notification subscriptions that are associated with the specified tag value or values. For example, suppose that you have subscriptions that are tagged with values called `admin` and `test`. If you specify both of these tag values in the request, Amazon Redshift returns a response with the subscriptions that have either or both of these tag values associated with them. |

Response (`EventSubscriptionsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string | length 0..2147483647 | A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned marker value in the `Marker` parameter and retrying the command. If the `Marker` field is empty, all response records have been retrieved for the request. |
| `EventSubscriptionsList` | list<[EventSubscription](shapes-2.md#eventsubscription)> |  | A list of event subscriptions. |

Errors: [`InvalidTagFault`](shapes-1.md#invalidtagfault), [`SubscriptionNotFoundFault`](shapes-2.md#subscriptionnotfoundfault)

### `DescribeEvents`

- Returns events related to clusters, security groups, snapshots, and parameter groups for the past 14 days. Events specific to a particular cluster, security group, snapshot or parameter group can be obtained by providing the name as a parameter. By default, the past hour of events are returned.
- HTTP: `POST /` with `Action=DescribeEvents`
- CLI: `aws redshift describe-events`
- boto3: `describe_events` (client `redshift`)
- IAM actions: `redshift:DescribeEvents`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Events`, pageSize `MaxRecords`

Request (`DescribeEventsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceIdentifier` | string | no | length 0..2147483647 | The identifier of the event source for which events will be returned. If this parameter is not specified, then all sources are included in the response.<br>Constraints:<br>If SourceIdentifier is supplied, SourceType must also be provided.<br>- Specify a cluster identifier when SourceType is `cluster`.<br>- Specify a cluster security group name when SourceType is `cluster-security-group`.<br>- Specify a cluster parameter group name when SourceType is `cluster-parameter-group`.<br>- Specify a cluster snapshot identifier when SourceType is `cluster-snapshot`. |
| `SourceType` | [SourceType](shapes-2.md#sourcetype) | no |  | The event source to retrieve events for. If no value is specified, all events are returned.<br>Constraints:<br>If SourceType is supplied, SourceIdentifier must also be provided.<br>- Specify `cluster` when SourceIdentifier is a cluster identifier.<br>- Specify `cluster-security-group` when SourceIdentifier is a cluster security group name.<br>- Specify `cluster-parameter-group` when SourceIdentifier is a cluster parameter group name.<br>- Specify `cluster-snapshot` when SourceIdentifier is a cluster snapshot identifier. |
| `StartTime` | timestamp | no |  | The beginning of the time interval to retrieve events for, specified in ISO 8601 format. For more information about ISO 8601, go to the [ISO8601 Wikipedia page.](http://en.wikipedia.org/wiki/ISO_8601)<br>Example: `2009-07-08T18:00Z` |
| `EndTime` | timestamp | no |  | The end of the time interval for which to retrieve events, specified in ISO 8601 format. For more information about ISO 8601, go to the [ISO8601 Wikipedia page.](http://en.wikipedia.org/wiki/ISO_8601)<br>Example: `2009-07-08T18:00Z` |
| `Duration` | integer | no |  | The number of minutes prior to the time of the request for which to retrieve events. For example, if the request is sent at 18:00 and you specify a duration of 60, then only events which have occurred after 17:00 will be returned.<br>Default: `60` |
| `MaxRecords` | integer | no |  | The maximum number of response records to return in each call. If the number of remaining response records exceeds the specified `MaxRecords` value, a value is returned in a `marker` field of the response. You can retrieve the next set of records by retrying the command with the returned marker value.<br>Default: `100`<br>Constraints: minimum 20, maximum 100. |
| `Marker` | string | no | length 0..2147483647 | An optional parameter that specifies the starting point to return a set of response records. When the results of a DescribeEvents request exceed the value specified in `MaxRecords`, Amazon Web Services returns a value in the `Marker` field of the response. You can retrieve the next set of response records by providing the returned marker value in the `Marker` parameter and retrying the request. |

Response (`EventsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string | length 0..2147483647 | A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned marker value in the `Marker` parameter and retrying the command. If the `Marker` field is empty, all response records have been retrieved for the request. |
| `Events` | list<[Event](shapes-2.md#event)> |  | A list of `Event` instances. |

### `DescribeHsmClientCertificates`

- Returns information about the specified HSM client certificate. If no certificate ID is specified, returns information about all the HSM certificates owned by your Amazon Web Services account.<br>If you specify both tag keys and tag values in the same request, Amazon Redshift returns all HSM client certificates that match any combination of the specified keys and values. For example, if you have `owner` and `environment` for tag keys, and `admin` and `test` for tag values, all HSM client certificates that have any combination of those values are returned.<br>If both tag keys and values are omitted from the request, HSM client certificates are returned regardless of whether they have tag keys or values associated with them.
- HTTP: `POST /` with `Action=DescribeHsmClientCertificates`
- CLI: `aws redshift describe-hsm-client-certificates`
- boto3: `describe_hsm_client_certificates` (client `redshift`)
- IAM actions: `redshift:DescribeHsmClientCertificates`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `HsmClientCertificates`, pageSize `MaxRecords`

Request (`DescribeHsmClientCertificatesMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HsmClientCertificateIdentifier` | string | no | length 0..2147483647 | The identifier of a specific HSM client certificate for which you want information. If no identifier is specified, information is returned for all HSM client certificates owned by your Amazon Web Services account. |
| `MaxRecords` | integer | no |  | The maximum number of response records to return in each call. If the number of remaining response records exceeds the specified `MaxRecords` value, a value is returned in a `marker` field of the response. You can retrieve the next set of records by retrying the command with the returned marker value.<br>Default: `100`<br>Constraints: minimum 20, maximum 100. |
| `Marker` | string | no | length 0..2147483647 | An optional parameter that specifies the starting point to return a set of response records. When the results of a DescribeHsmClientCertificates request exceed the value specified in `MaxRecords`, Amazon Web Services returns a value in the `Marker` field of the response. You can retrieve the next set of response records by providing the returned marker value in the `Marker` parameter and retrying the request. |
| `TagKeys` | list<string> | no |  | A tag key or keys for which you want to return all matching HSM client certificates that are associated with the specified key or keys. For example, suppose that you have HSM client certificates that are tagged with keys called `owner` and `environment`. If you specify both of these tag keys in the request, Amazon Redshift returns a response with the HSM client certificates that have either or both of these tag keys associated with them. |
| `TagValues` | list<string> | no |  | A tag value or values for which you want to return all matching HSM client certificates that are associated with the specified tag value or values. For example, suppose that you have HSM client certificates that are tagged with values called `admin` and `test`. If you specify both of these tag values in the request, Amazon Redshift returns a response with the HSM client certificates that have either or both of these tag values associated with them. |

Response (`HsmClientCertificateMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string | length 0..2147483647 | A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned marker value in the `Marker` parameter and retrying the command. If the `Marker` field is empty, all response records have been retrieved for the request. |
| `HsmClientCertificates` | list<[HsmClientCertificate](shapes-2.md#hsmclientcertificate)> |  | A list of the identifiers for one or more HSM client certificates used by Amazon Redshift clusters to store and retrieve database encryption keys in an HSM. |

Errors: [`HsmClientCertificateNotFoundFault`](shapes-1.md#hsmclientcertificatenotfoundfault), [`InvalidTagFault`](shapes-1.md#invalidtagfault)

### `DescribeHsmConfigurations`

- Returns information about the specified Amazon Redshift HSM configuration. If no configuration ID is specified, returns information about all the HSM configurations owned by your Amazon Web Services account.<br>If you specify both tag keys and tag values in the same request, Amazon Redshift returns all HSM connections that match any combination of the specified keys and values. For example, if you have `owner` and `environment` for tag keys, and `admin` and `test` for tag values, all HSM connections that have any combination of those values are returned.<br>If both tag keys and values are omitted from the request, HSM connections are returned regardless of whether they have tag keys or values associated with them.
- HTTP: `POST /` with `Action=DescribeHsmConfigurations`
- CLI: `aws redshift describe-hsm-configurations`
- boto3: `describe_hsm_configurations` (client `redshift`)
- IAM actions: `redshift:DescribeHsmConfigurations`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `HsmConfigurations`, pageSize `MaxRecords`

Request (`DescribeHsmConfigurationsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HsmConfigurationIdentifier` | string | no | length 0..2147483647 | The identifier of a specific Amazon Redshift HSM configuration to be described. If no identifier is specified, information is returned for all HSM configurations owned by your Amazon Web Services account. |
| `MaxRecords` | integer | no |  | The maximum number of response records to return in each call. If the number of remaining response records exceeds the specified `MaxRecords` value, a value is returned in a `marker` field of the response. You can retrieve the next set of records by retrying the command with the returned marker value.<br>Default: `100`<br>Constraints: minimum 20, maximum 100. |
| `Marker` | string | no | length 0..2147483647 | An optional parameter that specifies the starting point to return a set of response records. When the results of a DescribeHsmConfigurations request exceed the value specified in `MaxRecords`, Amazon Web Services returns a value in the `Marker` field of the response. You can retrieve the next set of response records by providing the returned marker value in the `Marker` parameter and retrying the request. |
| `TagKeys` | list<string> | no |  | A tag key or keys for which you want to return all matching HSM configurations that are associated with the specified key or keys. For example, suppose that you have HSM configurations that are tagged with keys called `owner` and `environment`. If you specify both of these tag keys in the request, Amazon Redshift returns a response with the HSM configurations that have either or both of these tag keys associated with them. |
| `TagValues` | list<string> | no |  | A tag value or values for which you want to return all matching HSM configurations that are associated with the specified tag value or values. For example, suppose that you have HSM configurations that are tagged with values called `admin` and `test`. If you specify both of these tag values in the request, Amazon Redshift returns a response with the HSM configurations that have either or both of these tag values associated with them. |

Response (`HsmConfigurationMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string | length 0..2147483647 | A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned marker value in the `Marker` parameter and retrying the command. If the `Marker` field is empty, all response records have been retrieved for the request. |
| `HsmConfigurations` | list<[HsmConfiguration](shapes-2.md#hsmconfiguration)> |  | A list of `HsmConfiguration` objects. |

Errors: [`HsmConfigurationNotFoundFault`](shapes-1.md#hsmconfigurationnotfoundfault), [`InvalidTagFault`](shapes-1.md#invalidtagfault)

### `DescribeInboundIntegrations`

- Returns a list of inbound integrations.
- HTTP: `POST /` with `Action=DescribeInboundIntegrations`
- CLI: `aws redshift describe-inbound-integrations`
- boto3: `describe_inbound_integrations` (client `redshift`)
- IAM actions: `redshift:DescribeInboundIntegrations`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `InboundIntegrations`, pageSize `MaxRecords`

Request (`DescribeInboundIntegrationsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IntegrationArn` | string | no | length 1..255; pattern `^arn:aws[a-z\-]*:.+:[a-z0-9\-]*:[0-9]*:integration:[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) of the inbound integration. |
| `TargetArn` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:redshift(-serverless)?:[a-z0-9\-]+:[0-9]{12}:(namespace\/\|namespace:)[a-z0-9\-]+$` | The Amazon Resource Name (ARN) of the target of an inbound integration. |
| `MaxRecords` | integer | no |  | The maximum number of response records to return in each call. If the number of remaining response records exceeds the specified `MaxRecords` value, a value is returned in a `marker` field of the response. You can retrieve the next set of records by retrying the command with the returned marker value.<br>Default: `100`<br>Constraints: minimum 20, maximum 100. |
| `Marker` | string | no | length 0..2147483647 | An optional parameter that specifies the starting point to return a set of response records. When the results of a DescribeInboundIntegrations request exceed the value specified in `MaxRecords`, Amazon Web Services returns a value in the `Marker` field of the response. You can retrieve the next set of response records by providing the returned marker value in the `Marker` parameter and retrying the request. |

Response (`InboundIntegrationsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string | length 0..2147483647 | A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned marker value in the `Marker` parameter and retrying the command. If the `Marker` field is empty, all response records have been retrieved for the request. |
| `InboundIntegrations` | list<[InboundIntegration](shapes-3.md#inboundintegration)> |  | A list of InboundIntegration instances. |

Errors: [`IntegrationNotFoundFault`](shapes-1.md#integrationnotfoundfault), [`InvalidNamespaceFault`](shapes-1.md#invalidnamespacefault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `DescribeIntegrations`

- Describes one or more zero-ETL or S3 event integrations with Amazon Redshift.
- HTTP: `POST /` with `Action=DescribeIntegrations`
- CLI: `aws redshift describe-integrations`
- boto3: `describe_integrations` (client `redshift`)
- IAM actions: `redshift:DescribeIntegrations`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Integrations`, pageSize `MaxRecords`

Request (`DescribeIntegrationsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IntegrationArn` | string | no | length 1..255; pattern `^arn:aws[a-z\-]*:redshift:[a-z0-9\-]*:[0-9]*:integration:[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique identifier of the integration. |
| `MaxRecords` | integer | no |  | The maximum number of response records to return in each call. If the number of remaining response records exceeds the specified `MaxRecords` value, a value is returned in a `marker` field of the response. You can retrieve the next set of records by retrying the command with the returned marker value.<br>Default: `100`<br>Constraints: minimum 20, maximum 100. |
| `Marker` | string | no | length 0..2147483647 | An optional pagination token provided by a previous `DescribeIntegrations` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords`. |
| `Filters` | list<[DescribeIntegrationsFilter](shapes-1.md#describeintegrationsfilter)> | no |  | A filter that specifies one or more resources to return. |

Response (`IntegrationsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string | length 0..2147483647 | A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned marker value in the `Marker` parameter and retrying the command. If the `Marker` field is empty, all response records have been retrieved for the request. |
| `Integrations` | list<[Integration](shapes-3.md#integration)> |  | List of integrations that are described. |

Errors: [`IntegrationNotFoundFault`](shapes-1.md#integrationnotfoundfault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `DescribeLoggingStatus`

- Describes whether information, such as queries and connection attempts, is being logged for the specified Amazon Redshift cluster.
- HTTP: `POST /` with `Action=DescribeLoggingStatus`
- CLI: `aws redshift describe-logging-status`
- boto3: `describe_logging_status` (client `redshift`)
- IAM actions: `redshift:DescribeLoggingStatus`

Request (`DescribeLoggingStatusMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | yes | length 0..2147483647 | The identifier of the cluster from which to get the logging status.<br>Example: `examplecluster` |

Response (`LoggingStatus`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LoggingEnabled` | boolean |  | `true` if logging is on, `false` if logging is off. |
| `BucketName` | string | length 0..2147483647 | The name of the S3 bucket where the log files are stored. |
| `S3KeyPrefix` | string | length 0..256; pattern `^[\p{L}\p{Z}\p{N}_.:/=+\-@]*$` | The prefix applied to the log file names. |
| `LastSuccessfulDeliveryTime` | timestamp |  | The last time that logs were delivered. |
| `LastFailureTime` | timestamp |  | The last time when logs failed to be delivered. |
| `LastFailureMessage` | string | length 0..2147483647 | The message indicating that logs failed to be delivered. |
| `LogDestinationType` | [LogDestinationType](shapes-1.md#logdestinationtype) |  | The log destination type. An enum with possible values of `s3`, `cloudwatch`, and `s3table`. |
| `LogExports` | list<string> |  | The collection of exported log types. When `LogDestinationType` is `s3` or `cloudwatch`, possible values are `connectionlog`, `useractivitylog`, and `userlog`. When `LogDestinationType` is `s3table`, the values are the names of the system tables being published. |
| `S3Tables` | [S3TablePublishStatus](shapes-2.md#s3tablepublishstatus) |  | The status of system table publishing to S3 Tables. This field is populated only when system table publishing is active. |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `DescribeNodeConfigurationOptions`

- Returns properties of possible node configurations such as node type, number of nodes, and disk usage for the specified action type.
- HTTP: `POST /` with `Action=DescribeNodeConfigurationOptions`
- CLI: `aws redshift describe-node-configuration-options`
- boto3: `describe_node_configuration_options` (client `redshift`)
- IAM actions: `redshift:DescribeNodeConfigurationOptions`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `NodeConfigurationOptionList`, pageSize `MaxRecords`

Request (`DescribeNodeConfigurationOptionsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActionType` | [ActionType](shapes-1.md#actiontype) | yes |  | The action type to evaluate for possible node configurations. Specify "restore-cluster" to get configuration combinations based on an existing snapshot. Specify "recommend-node-config" to get configuration recommendations based on an existing cluster or snapshot. Specify "resize-cluster" to get configuration combinations for elastic resize based on an existing cluster. |
| `ClusterIdentifier` | string | no | length 0..2147483647 | The identifier of the cluster to evaluate for possible node configurations. |
| `SnapshotIdentifier` | string | no | length 0..2147483647 | The identifier of the snapshot to evaluate for possible node configurations. |
| `SnapshotArn` | string | no | length 0..2147483647 | The Amazon Resource Name (ARN) of the snapshot associated with the message to describe node configuration. |
| `OwnerAccount` | string | no | length 0..2147483647 | The Amazon Web Services account used to create or copy the snapshot. Required if you are restoring a snapshot you do not own, optional if you own the snapshot. |
| `Filters` | list<[NodeConfigurationOptionsFilter](shapes-1.md#nodeconfigurationoptionsfilter)> | no |  | A set of name, operator, and value items to filter the results. |
| `Marker` | string | no | length 0..2147483647 | An optional parameter that specifies the starting point to return a set of response records. When the results of a DescribeNodeConfigurationOptions request exceed the value specified in `MaxRecords`, Amazon Web Services returns a value in the `Marker` field of the response. You can retrieve the next set of response records by providing the returned marker value in the `Marker` parameter and retrying the request. |
| `MaxRecords` | integer | no |  | The maximum number of response records to return in each call. If the number of remaining response records exceeds the specified `MaxRecords` value, a value is returned in a `marker` field of the response. You can retrieve the next set of records by retrying the command with the returned marker value.<br>Default: `500`<br>Constraints: minimum 100, maximum 500. |

Response (`NodeConfigurationOptionsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NodeConfigurationOptionList` | list<[NodeConfigurationOption](shapes-1.md#nodeconfigurationoption)> |  | A list of valid node configurations. |
| `Marker` | string | length 0..2147483647 | A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned marker value in the `Marker` parameter and retrying the command. If the `Marker` field is empty, all response records have been retrieved for the request. |

Errors: [`AccessToSnapshotDeniedFault`](shapes-1.md#accesstosnapshotdeniedfault), [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`ClusterSnapshotNotFoundFault`](shapes-1.md#clustersnapshotnotfoundfault), [`InvalidClusterSnapshotStateFault`](shapes-1.md#invalidclustersnapshotstatefault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `DescribeOrderableClusterOptions`

- Returns a list of orderable cluster options. Before you create a new cluster you can use this operation to find what options are available, such as the EC2 Availability Zones (AZ) in the specific Amazon Web Services Region that you can specify, and the node types you can request. The node types differ by available storage, memory, CPU and price. With the cost involved you might want to obtain a list of cluster options in the specific region and specify values when creating a cluster. For more information about managing clusters, go to [Amazon Redshift Clusters](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-clusters.html) in the Amazon Redshift Cluster Management Guide.
- HTTP: `POST /` with `Action=DescribeOrderableClusterOptions`
- CLI: `aws redshift describe-orderable-cluster-options`
- boto3: `describe_orderable_cluster_options` (client `redshift`)
- IAM actions: `redshift:DescribeOrderableClusterOptions`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `OrderableClusterOptions`, pageSize `MaxRecords`

Request (`DescribeOrderableClusterOptionsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterVersion` | string | no | length 0..2147483647 | The version filter value. Specify this parameter to show only the available offerings matching the specified version.<br>Default: All versions.<br>Constraints: Must be one of the version returned from DescribeClusterVersions. |
| `NodeType` | string | no | length 0..2147483647 | The node type filter value. Specify this parameter to show only the available offerings matching the specified node type. |
| `MaxRecords` | integer | no |  | The maximum number of response records to return in each call. If the number of remaining response records exceeds the specified `MaxRecords` value, a value is returned in a `marker` field of the response. You can retrieve the next set of records by retrying the command with the returned marker value.<br>Default: `100`<br>Constraints: minimum 20, maximum 100. |
| `Marker` | string | no | length 0..2147483647 | An optional parameter that specifies the starting point to return a set of response records. When the results of a DescribeOrderableClusterOptions request exceed the value specified in `MaxRecords`, Amazon Web Services returns a value in the `Marker` field of the response. You can retrieve the next set of response records by providing the returned marker value in the `Marker` parameter and retrying the request. |

Response (`OrderableClusterOptionsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OrderableClusterOptions` | list<[OrderableClusterOption](shapes-2.md#orderableclusteroption)> |  | An `OrderableClusterOption` structure containing information about orderable options for the cluster. |
| `Marker` | string | length 0..2147483647 | A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned marker value in the `Marker` parameter and retrying the command. If the `Marker` field is empty, all response records have been retrieved for the request. |

### `DescribePartners`

- Returns information about the partner integrations defined for a cluster.
- HTTP: `POST /` with `Action=DescribePartners`
- CLI: `aws redshift describe-partners`
- boto3: `describe_partners` (client `redshift`)
- IAM actions: `redshift:DescribePartners`

Request (`DescribePartnersInputMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | length 12..12; pattern `^[0-9]+$` | The Amazon Web Services account ID that owns the cluster. |
| `ClusterIdentifier` | string | yes | length 0..63; pattern `^[a-zA-Z0-9\-]+$` | The cluster identifier of the cluster whose partner integration is being described. |
| `DatabaseName` | string | no | length 0..127; pattern `^[\p{L}_][\p{L}\p{N}@$#_]+$` | The name of the database whose partner integration is being described. If database name is not specified, then all databases in the cluster are described. |
| `PartnerName` | string | no | length 0..255; pattern `^[a-zA-Z0-9\-_]+$` | The name of the partner that is being described. If partner name is not specified, then all partner integrations are described. |

Response (`DescribePartnersOutputMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PartnerIntegrationInfoList` | list<[PartnerIntegrationInfo](shapes-2.md#partnerintegrationinfo)> |  | A list of partner integrations. |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`UnauthorizedPartnerIntegrationFault`](shapes-2.md#unauthorizedpartnerintegrationfault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `DescribeQev2IdcApplications`

- Lists the Amazon Redshift Query Editor (QEV2) IAM Identity Center applications. To retrieve additional results, use the MaxRecords and Marker parameters.
- HTTP: `POST /` with `Action=DescribeQev2IdcApplications`
- CLI: `aws redshift describe-qev2-idc-applications`
- boto3: `describe_qev2_idc_applications` (client `redshift`)
- IAM actions: `redshift:DescribeQev2IdcApplications`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Qev2IdcApplications`, pageSize `MaxRecords`

Request (`DescribeQev2IdcApplicationsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Qev2IdcApplicationArn` | string | no | length 0..2147483647 | The Amazon Resource Name (ARN) for the Amazon Redshift Query Editor (QEV2) application that integrates with IAM Identity Center. |
| `MaxRecords` | integer | no |  | The maximum number of response records to return in each call. If the number of remaining response records exceeds the specified MaxRecords value, a value is returned in a marker field of the response. You can retrieve the next set of records by retrying the command with the returned marker value. |
| `Marker` | string | no | length 0..2147483647 | A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned marker value in the Marker parameter and retrying the command. If the Marker field is empty, all response records have been retrieved for the request. |

Response (`DescribeQev2IdcApplicationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Qev2IdcApplications` | list<[Qev2IdcApplication](shapes-2.md#qev2idcapplication)> |  | The list of Amazon Redshift Query Editor (QEV2) IAM Identity Center applications. |
| `Marker` | string | length 0..2147483647 | A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned marker value in the Marker parameter and retrying the command. If the Marker field is empty, all response records have been retrieved for the request. |

Errors: [`DependentServiceAccessDeniedFault`](shapes-1.md#dependentserviceaccessdeniedfault), [`DependentServiceUnavailableFault`](shapes-1.md#dependentserviceunavailablefault), [`Qev2IdcApplicationNotExistsFault`](shapes-2.md#qev2idcapplicationnotexistsfault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `DescribeRedshiftIdcApplications`

- Lists the Amazon Redshift IAM Identity Center applications.
- HTTP: `POST /` with `Action=DescribeRedshiftIdcApplications`
- CLI: `aws redshift describe-redshift-idc-applications`
- boto3: `describe_redshift_idc_applications` (client `redshift`)
- IAM actions: `redshift:DescribeRedshiftIdcApplications`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `RedshiftIdcApplications`, pageSize `MaxRecords`

Request (`DescribeRedshiftIdcApplicationsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RedshiftIdcApplicationArn` | string | no | length 0..2147483647 | The ARN for the Redshift application that integrates with IAM Identity Center. |
| `MaxRecords` | integer | no |  | The maximum number of response records to return in each call. If the number of remaining response records exceeds the specified MaxRecords value, a value is returned in a marker field of the response. You can retrieve the next set of records by retrying the command with the returned marker value. |
| `Marker` | string | no | length 0..2147483647 | A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned marker value in the Marker parameter and retrying the command. If the Marker field is empty, all response records have been retrieved for the request. |

Response (`DescribeRedshiftIdcApplicationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RedshiftIdcApplications` | list<[RedshiftIdcApplication](shapes-2.md#redshiftidcapplication)> |  | The list of Amazon Redshift IAM Identity Center applications. |
| `Marker` | string | length 0..2147483647 | A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned marker value in the Marker parameter and retrying the command. If the Marker field is empty, all response records have been retrieved for the request. |

Errors: [`DependentServiceAccessDeniedFault`](shapes-1.md#dependentserviceaccessdeniedfault), [`DependentServiceUnavailableFault`](shapes-1.md#dependentserviceunavailablefault), [`RedshiftIdcApplicationNotExistsFault`](shapes-2.md#redshiftidcapplicationnotexistsfault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `DescribeReservedNodeExchangeStatus`

- Returns exchange status details and associated metadata for a reserved-node exchange. Statuses include such values as in progress and requested.
- HTTP: `POST /` with `Action=DescribeReservedNodeExchangeStatus`
- CLI: `aws redshift describe-reserved-node-exchange-status`
- boto3: `describe_reserved_node_exchange_status` (client `redshift`)
- IAM actions: `redshift:DescribeReservedNodeExchangeStatus`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `ReservedNodeExchangeStatusDetails`, pageSize `MaxRecords`

Request (`DescribeReservedNodeExchangeStatusInputMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReservedNodeId` | string | no | length 0..2147483647 | The identifier of the source reserved node in a reserved-node exchange request. |
| `ReservedNodeExchangeRequestId` | string | no | length 0..2147483647 | The identifier of the reserved-node exchange request. |
| `MaxRecords` | integer | no |  | The maximum number of response records to return in each call. If the number of remaining response records exceeds the specified `MaxRecords` value, a value is returned in a `Marker` field of the response. You can retrieve the next set of records by retrying the command with the returned marker value. |
| `Marker` | string | no | length 0..2147483647 | An optional pagination token provided by a previous `DescribeReservedNodeExchangeStatus` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by the `MaxRecords` parameter. You can retrieve the next set of response records by providing the returned marker value in the `Marker` parameter and retrying the request. |

Response (`DescribeReservedNodeExchangeStatusOutputMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReservedNodeExchangeStatusDetails` | list<[ReservedNodeExchangeStatus](shapes-2.md#reservednodeexchangestatus)> |  | The details of the reserved-node exchange request, including the status, request time, source reserved-node identifier, and additional details. |
| `Marker` | string | length 0..2147483647 | A pagination token provided by a previous `DescribeReservedNodeExchangeStatus` request. |

Errors: [`ReservedNodeExchangeNotFoundFault`](shapes-2.md#reservednodeexchangenotfoundfault), [`ReservedNodeNotFoundFault`](shapes-2.md#reservednodenotfoundfault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `DescribeReservedNodeOfferings`

- Returns a list of the available reserved node offerings by Amazon Redshift with their descriptions including the node type, the fixed and recurring costs of reserving the node and duration the node will be reserved for you. These descriptions help you determine which reserve node offering you want to purchase. You then use the unique offering ID in you call to PurchaseReservedNodeOffering to reserve one or more nodes for your Amazon Redshift cluster.<br>For more information about reserved node offerings, go to [Purchasing Reserved Nodes](https://docs.aws.amazon.com/redshift/latest/mgmt/purchase-reserved-node-instance.html) in the Amazon Redshift Cluster Management Guide.
- HTTP: `POST /` with `Action=DescribeReservedNodeOfferings`
- CLI: `aws redshift describe-reserved-node-offerings`
- boto3: `describe_reserved_node_offerings` (client `redshift`)
- IAM actions: `redshift:DescribeReservedNodeOfferings`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `ReservedNodeOfferings`, pageSize `MaxRecords`

Request (`DescribeReservedNodeOfferingsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReservedNodeOfferingId` | string | no | length 0..2147483647 | The unique identifier for the offering. |
| `MaxRecords` | integer | no |  | The maximum number of response records to return in each call. If the number of remaining response records exceeds the specified `MaxRecords` value, a value is returned in a `marker` field of the response. You can retrieve the next set of records by retrying the command with the returned marker value.<br>Default: `100`<br>Constraints: minimum 20, maximum 100. |
| `Marker` | string | no | length 0..2147483647 | An optional parameter that specifies the starting point to return a set of response records. When the results of a DescribeReservedNodeOfferings request exceed the value specified in `MaxRecords`, Amazon Web Services returns a value in the `Marker` field of the response. You can retrieve the next set of response records by providing the returned marker value in the `Marker` parameter and retrying the request. |

Response (`ReservedNodeOfferingsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string | length 0..2147483647 | A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned marker value in the `Marker` parameter and retrying the command. If the `Marker` field is empty, all response records have been retrieved for the request. |
| `ReservedNodeOfferings` | list<[ReservedNodeOffering](shapes-2.md#reservednodeoffering)> |  | A list of `ReservedNodeOffering` objects. |

Errors: [`DependentServiceUnavailableFault`](shapes-1.md#dependentserviceunavailablefault), [`ReservedNodeOfferingNotFoundFault`](shapes-2.md#reservednodeofferingnotfoundfault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `DescribeReservedNodes`

- Returns the descriptions of the reserved nodes.
- HTTP: `POST /` with `Action=DescribeReservedNodes`
- CLI: `aws redshift describe-reserved-nodes`
- boto3: `describe_reserved_nodes` (client `redshift`)
- IAM actions: `redshift:DescribeReservedNodes`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `ReservedNodes`, pageSize `MaxRecords`

Request (`DescribeReservedNodesMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReservedNodeId` | string | no | length 0..2147483647 | Identifier for the node reservation. |
| `MaxRecords` | integer | no |  | The maximum number of response records to return in each call. If the number of remaining response records exceeds the specified `MaxRecords` value, a value is returned in a `marker` field of the response. You can retrieve the next set of records by retrying the command with the returned marker value.<br>Default: `100`<br>Constraints: minimum 20, maximum 100. |
| `Marker` | string | no | length 0..2147483647 | An optional parameter that specifies the starting point to return a set of response records. When the results of a DescribeReservedNodes request exceed the value specified in `MaxRecords`, Amazon Web Services returns a value in the `Marker` field of the response. You can retrieve the next set of response records by providing the returned marker value in the `Marker` parameter and retrying the request. |

Response (`ReservedNodesMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string | length 0..2147483647 | A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned marker value in the `Marker` parameter and retrying the command. If the `Marker` field is empty, all response records have been retrieved for the request. |
| `ReservedNodes` | list<[ReservedNode](shapes-2.md#reservednode)> |  | The list of `ReservedNode` objects. |

Errors: [`DependentServiceUnavailableFault`](shapes-1.md#dependentserviceunavailablefault), [`ReservedNodeNotFoundFault`](shapes-2.md#reservednodenotfoundfault)

### `DescribeResize`

- Returns information about the last resize operation for the specified cluster. If no resize operation has ever been initiated for the specified cluster, a `HTTP 404` error is returned. If a resize operation was initiated and completed, the status of the resize remains as `SUCCEEDED` until the next resize.<br>A resize operation can be requested using ModifyCluster and specifying a different number or type of nodes for the cluster.
- HTTP: `POST /` with `Action=DescribeResize`
- CLI: `aws redshift describe-resize`
- boto3: `describe_resize` (client `redshift`)
- IAM actions: `redshift:DescribeResize`

Request (`DescribeResizeMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | yes | length 0..2147483647 | The unique identifier of a cluster whose resize progress you are requesting. This parameter is case-sensitive.<br>By default, resize operations for all clusters defined for an Amazon Web Services account are returned. |

Response (`ResizeProgressMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TargetNodeType` | string | length 0..2147483647 | The node type that the cluster will have after the resize operation is complete. |
| `TargetNumberOfNodes` | integer |  | The number of nodes that the cluster will have after the resize operation is complete. |
| `TargetClusterType` | string | length 0..2147483647 | The cluster type after the resize operation is complete.<br>Valid Values: `multi-node` \| `single-node` |
| `Status` | string | length 0..2147483647 | The status of the resize operation.<br>Valid Values: `NONE` \| `IN_PROGRESS` \| `FAILED` \| `SUCCEEDED` \| `CANCELLING` |
| `ImportTablesCompleted` | list<string> |  | The names of tables that have been completely imported .<br>Valid Values: List of table names. |
| `ImportTablesInProgress` | list<string> |  | The names of tables that are being currently imported.<br>Valid Values: List of table names. |
| `ImportTablesNotStarted` | list<string> |  | The names of tables that have not been yet imported.<br>Valid Values: List of table names |
| `AvgResizeRateInMegaBytesPerSecond` | double |  | The average rate of the resize operation over the last few minutes, measured in megabytes per second. After the resize operation completes, this value shows the average rate of the entire resize operation. |
| `TotalResizeDataInMegaBytes` | long |  | The estimated total amount of data, in megabytes, on the cluster before the resize operation began. |
| `ProgressInMegaBytes` | long |  | While the resize operation is in progress, this value shows the current amount of data, in megabytes, that has been processed so far. When the resize operation is complete, this value shows the total amount of data, in megabytes, on the cluster, which may be more or less than TotalResizeDataInMegaBytes (the estimated total amount of data before resize). |
| `ElapsedTimeInSeconds` | long |  | The amount of seconds that have elapsed since the resize operation began. After the resize operation completes, this value shows the total actual time, in seconds, for the resize operation. |
| `EstimatedTimeToCompletionInSeconds` | long |  | The estimated time remaining, in seconds, until the resize operation is complete. This value is calculated based on the average resize rate and the estimated amount of data remaining to be processed. Once the resize operation is complete, this value will be 0. |
| `ResizeType` | string | length 0..2147483647 | An enum with possible values of `ClassicResize` and `ElasticResize`. These values describe the type of resize operation being performed. |
| `Message` | string | length 0..2147483647 | An optional string to provide additional details about the resize action. |
| `TargetEncryptionType` | string | length 0..2147483647 | The type of encryption for the cluster after the resize is complete.<br>Possible values are `KMS` and `None`. |
| `DataTransferProgressPercent` | double |  | The percent of data transferred from source cluster to target cluster. |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`ResizeNotFoundFault`](shapes-2.md#resizenotfoundfault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `DescribeScheduledActions`

- Describes properties of scheduled actions.
- HTTP: `POST /` with `Action=DescribeScheduledActions`
- CLI: `aws redshift describe-scheduled-actions`
- boto3: `describe_scheduled_actions` (client `redshift`)
- IAM actions: `redshift:DescribeScheduledActions`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `ScheduledActions`, pageSize `MaxRecords`

Request (`DescribeScheduledActionsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScheduledActionName` | string | no | length 0..2147483647 | The name of the scheduled action to retrieve. |
| `TargetActionType` | [ScheduledActionTypeValues](shapes-2.md#scheduledactiontypevalues) | no |  | The type of the scheduled actions to retrieve. |
| `StartTime` | timestamp | no |  | The start time in UTC of the scheduled actions to retrieve. Only active scheduled actions that have invocations after this time are retrieved. |
| `EndTime` | timestamp | no |  | The end time in UTC of the scheduled action to retrieve. Only active scheduled actions that have invocations before this time are retrieved. |
| `Active` | boolean | no |  | If true, retrieve only active scheduled actions. If false, retrieve only disabled scheduled actions. |
| `Filters` | list<[ScheduledActionFilter](shapes-2.md#scheduledactionfilter)> | no |  | List of scheduled action filters. |
| `Marker` | string | no | length 0..2147483647 | An optional parameter that specifies the starting point to return a set of response records. When the results of a DescribeScheduledActions request exceed the value specified in `MaxRecords`, Amazon Web Services returns a value in the `Marker` field of the response. You can retrieve the next set of response records by providing the returned marker value in the `Marker` parameter and retrying the request. |
| `MaxRecords` | integer | no |  | The maximum number of response records to return in each call. If the number of remaining response records exceeds the specified `MaxRecords` value, a value is returned in a `marker` field of the response. You can retrieve the next set of records by retrying the command with the returned marker value.<br>Default: `100`<br>Constraints: minimum 20, maximum 100. |

Response (`ScheduledActionsMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string | length 0..2147483647 | An optional parameter that specifies the starting point to return a set of response records. When the results of a DescribeScheduledActions request exceed the value specified in `MaxRecords`, Amazon Web Services returns a value in the `Marker` field of the response. You can retrieve the next set of response records by providing the returned marker value in the `Marker` parameter and retrying the request. |
| `ScheduledActions` | list<[ScheduledAction](shapes-2.md#scheduledaction)> |  | List of retrieved scheduled actions. |

Errors: [`ScheduledActionNotFoundFault`](shapes-2.md#scheduledactionnotfoundfault), [`UnauthorizedOperation`](shapes-2.md#unauthorizedoperation)

### `DescribeSnapshotCopyGrants`

- Returns a list of snapshot copy grants owned by the Amazon Web Services account in the destination region.<br>For more information about managing snapshot copy grants, go to [Amazon Redshift Database Encryption](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-db-encryption.html) in the Amazon Redshift Cluster Management Guide.
- HTTP: `POST /` with `Action=DescribeSnapshotCopyGrants`
- CLI: `aws redshift describe-snapshot-copy-grants`
- boto3: `describe_snapshot_copy_grants` (client `redshift`)
- IAM actions: `redshift:DescribeSnapshotCopyGrants`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `SnapshotCopyGrants`, pageSize `MaxRecords`

Request (`DescribeSnapshotCopyGrantsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotCopyGrantName` | string | no | length 0..2147483647 | The name of the snapshot copy grant. |
| `MaxRecords` | integer | no |  | The maximum number of response records to return in each call. If the number of remaining response records exceeds the specified `MaxRecords` value, a value is returned in a `marker` field of the response. You can retrieve the next set of records by retrying the command with the returned marker value.<br>Default: `100`<br>Constraints: minimum 20, maximum 100. |
| `Marker` | string | no | length 0..2147483647 | An optional parameter that specifies the starting point to return a set of response records. When the results of a `DescribeSnapshotCopyGrant` request exceed the value specified in `MaxRecords`, Amazon Web Services returns a value in the `Marker` field of the response. You can retrieve the next set of response records by providing the returned marker value in the `Marker` parameter and retrying the request.<br>Constraints: You can specify either the SnapshotCopyGrantName parameter or the Marker parameter, but not both. |
| `TagKeys` | list<string> | no |  | A tag key or keys for which you want to return all matching resources that are associated with the specified key or keys. For example, suppose that you have resources tagged with keys called `owner` and `environment`. If you specify both of these tag keys in the request, Amazon Redshift returns a response with all resources that have either or both of these tag keys associated with them. |
| `TagValues` | list<string> | no |  | A tag value or values for which you want to return all matching resources that are associated with the specified value or values. For example, suppose that you have resources tagged with values called `admin` and `test`. If you specify both of these tag values in the request, Amazon Redshift returns a response with all resources that have either or both of these tag values associated with them. |

Response (`SnapshotCopyGrantMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string | length 0..2147483647 | An optional parameter that specifies the starting point to return a set of response records. When the results of a `DescribeSnapshotCopyGrant` request exceed the value specified in `MaxRecords`, Amazon Web Services returns a value in the `Marker` field of the response. You can retrieve the next set of response records by providing the returned marker value in the `Marker` parameter and retrying the request.<br>Constraints: You can specify either the SnapshotCopyGrantName parameter or the Marker parameter, but not both. |
| `SnapshotCopyGrants` | list<[SnapshotCopyGrant](shapes-2.md#snapshotcopygrant)> |  | The list of `SnapshotCopyGrant` objects. |

Errors: [`InvalidTagFault`](shapes-1.md#invalidtagfault), [`SnapshotCopyGrantNotFoundFault`](shapes-2.md#snapshotcopygrantnotfoundfault)

### `DescribeSnapshotSchedules`

- Returns a list of snapshot schedules.
- HTTP: `POST /` with `Action=DescribeSnapshotSchedules`
- CLI: `aws redshift describe-snapshot-schedules`
- boto3: `describe_snapshot_schedules` (client `redshift`)
- IAM actions: `redshift:DescribeSnapshotSchedules`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `SnapshotSchedules`, pageSize `MaxRecords`

Request (`DescribeSnapshotSchedulesMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | no | length 0..2147483647 | The unique identifier for the cluster whose snapshot schedules you want to view. |
| `ScheduleIdentifier` | string | no | length 0..2147483647 | A unique identifier for a snapshot schedule. |
| `TagKeys` | list<string> | no |  | The key value for a snapshot schedule tag. |
| `TagValues` | list<string> | no |  | The value corresponding to the key of the snapshot schedule tag. |
| `Marker` | string | no | length 0..2147483647 | A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned marker value in the `marker` parameter and retrying the command. If the `marker` field is empty, all response records have been retrieved for the request. |
| `MaxRecords` | integer | no |  | The maximum number or response records to return in each call. If the number of remaining response records exceeds the specified `MaxRecords` value, a value is returned in a `marker` field of the response. You can retrieve the next set of records by retrying the command with the returned `marker` value. |

Response (`DescribeSnapshotSchedulesOutputMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SnapshotSchedules` | list<[SnapshotSchedule](shapes-2.md#snapshotschedule)> |  | A list of SnapshotSchedules. |
| `Marker` | string | length 0..2147483647 | A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned marker value in the `marker` parameter and retrying the command. If the `marker` field is empty, all response records have been retrieved for the request. |

### `DescribeStorage`

- Returns account level backups storage size and provisional storage.
- HTTP: `POST /` with `Action=DescribeStorage`
- CLI: `aws redshift describe-storage`
- boto3: `describe_storage` (client `redshift`)
- IAM actions: `redshift:DescribeStorage`

Request: none

Response (`CustomerStorageMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TotalBackupSizeInMegaBytes` | double |  | The total amount of storage currently used for snapshots. |
| `TotalProvisionedStorageInMegaBytes` | double |  | The total amount of storage currently provisioned. |

### `DescribeTableRestoreStatus`

- Lists the status of one or more table restore requests made using the RestoreTableFromClusterSnapshot API action. If you don't specify a value for the `TableRestoreRequestId` parameter, then `DescribeTableRestoreStatus` returns the status of all table restore requests ordered by the date and time of the request in ascending order. Otherwise `DescribeTableRestoreStatus` returns the status of the table specified by `TableRestoreRequestId`.
- HTTP: `POST /` with `Action=DescribeTableRestoreStatus`
- CLI: `aws redshift describe-table-restore-status`
- boto3: `describe_table_restore_status` (client `redshift`)
- IAM actions: `redshift:DescribeTableRestoreStatus`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `TableRestoreStatusDetails`, pageSize `MaxRecords`

Request (`DescribeTableRestoreStatusMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | no | length 0..2147483647 | The Amazon Redshift cluster that the table is being restored to. |
| `TableRestoreRequestId` | string | no | length 0..2147483647 | The identifier of the table restore request to return status for. If you don't specify a `TableRestoreRequestId` value, then `DescribeTableRestoreStatus` returns the status of all in-progress table restore requests. |
| `MaxRecords` | integer | no |  | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, a pagination token called a marker is included in the response so that the remaining results can be retrieved. |
| `Marker` | string | no | length 0..2147483647 | An optional pagination token provided by a previous `DescribeTableRestoreStatus` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by the `MaxRecords` parameter. |

Response (`TableRestoreStatusMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TableRestoreStatusDetails` | list<[TableRestoreStatus](shapes-2.md#tablerestorestatus)> |  | A list of status details for one or more table restore requests. |
| `Marker` | string | length 0..2147483647 | A pagination token that can be used in a subsequent DescribeTableRestoreStatus request. |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`TableRestoreNotFoundFault`](shapes-2.md#tablerestorenotfoundfault)

### `DescribeTags`

- Returns a list of tags. You can return tags from a specific resource by specifying an ARN, or you can return all tags for a given type of resource, such as clusters, snapshots, and so on.<br>The following are limitations for `DescribeTags`:<br>- You cannot specify an ARN and a resource-type value together in the same request.<br>- You cannot use the `MaxRecords` and `Marker` parameters together with the ARN parameter.<br>- The `MaxRecords` parameter can be a range from 10 to 50 results to return in a request.<br>If you specify both tag keys and tag values in the same request, Amazon Redshift returns all resources that match any combination of the specified keys and values. For example, if you have `owner` and `environment` for tag keys, and `admin` and `test` for tag values, all resources that have any combination of those values are returned.<br>If both tag keys and values are omitted from the request, resources are returned regardless of whether they have tag keys or values associated with them.
- HTTP: `POST /` with `Action=DescribeTags`
- CLI: `aws redshift describe-tags`
- boto3: `describe_tags` (client `redshift`)
- IAM actions: `redshift:DescribeTags`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `TaggedResources`, pageSize `MaxRecords`

Request (`DescribeTagsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceName` | string | no | length 0..2147483647 | The Amazon Resource Name (ARN) for which you want to describe the tag or tags. For example, `arn:aws:redshift:us-east-2:123456789:cluster:t1`. |
| `ResourceType` | string | no | length 0..2147483647 | The type of resource with which you want to view tags. Valid resource types are:<br>- Cluster<br>- CIDR/IP<br>- EC2 security group<br>- Snapshot<br>- Cluster security group<br>- Subnet group<br>- HSM connection<br>- HSM certificate<br>- Parameter group<br>- Snapshot copy grant<br>- Integration (zero-ETL integration or S3 event integration)<br>Note:<br>To describe the tags associated with an `integration`, don't specify `ResourceType`, instead specify the `ResourceName` of the integration.<br>For more information about Amazon Redshift resource types and constructing ARNs, go to [Specifying Policy Elements: Actions, Effects, Resources, and Principals](https://docs.aws.amazon.com/redshift/latest/mgmt/redshift-iam-access-control-overview.html#redshift-iam-access-control-specify-actions) in the Amazon Redshift Cluster Management Guide. |
| `MaxRecords` | integer | no |  | The maximum number or response records to return in each call. If the number of remaining response records exceeds the specified `MaxRecords` value, a value is returned in a `marker` field of the response. You can retrieve the next set of records by retrying the command with the returned `marker` value. |
| `Marker` | string | no | length 0..2147483647 | A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned marker value in the `marker` parameter and retrying the command. If the `marker` field is empty, all response records have been retrieved for the request. |
| `TagKeys` | list<string> | no |  | A tag key or keys for which you want to return all matching resources that are associated with the specified key or keys. For example, suppose that you have resources tagged with keys called `owner` and `environment`. If you specify both of these tag keys in the request, Amazon Redshift returns a response with all resources that have either or both of these tag keys associated with them. |
| `TagValues` | list<string> | no |  | A tag value or values for which you want to return all matching resources that are associated with the specified value or values. For example, suppose that you have resources tagged with values called `admin` and `test`. If you specify both of these tag values in the request, Amazon Redshift returns a response with all resources that have either or both of these tag values associated with them. |

Response (`TaggedResourceListMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TaggedResources` | list<[TaggedResource](shapes-2.md#taggedresource)> |  | A list of tags with their associated resources. |
| `Marker` | string | length 0..2147483647 | A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned marker value in the `Marker` parameter and retrying the command. If the `Marker` field is empty, all response records have been retrieved for the request. |

Errors: [`InvalidTagFault`](shapes-1.md#invalidtagfault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault)

### `DescribeUsageLimits`

- Shows usage limits on a cluster. Results are filtered based on the combination of input usage limit identifier, cluster identifier, and feature type parameters:<br>- If usage limit identifier, cluster identifier, and feature type are not provided, then all usage limit objects for the current account in the current region are returned.<br>- If usage limit identifier is provided, then the corresponding usage limit object is returned.<br>- If cluster identifier is provided, then all usage limit objects for the specified cluster are returned.<br>- If cluster identifier and feature type are provided, then all usage limit objects for the combination of cluster and feature are returned.
- HTTP: `POST /` with `Action=DescribeUsageLimits`
- CLI: `aws redshift describe-usage-limits`
- boto3: `describe_usage_limits` (client `redshift`)
- IAM actions: `redshift:DescribeUsageLimits`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `UsageLimits`, pageSize `MaxRecords`

Request (`DescribeUsageLimitsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UsageLimitId` | string | no | length 0..2147483647 | The identifier of the usage limit to describe. |
| `ClusterIdentifier` | string | no | length 0..2147483647 | The identifier of the cluster for which you want to describe usage limits. |
| `FeatureType` | [UsageLimitFeatureType](shapes-2.md#usagelimitfeaturetype) | no |  | The feature type for which you want to describe usage limits. |
| `MaxRecords` | integer | no |  | The maximum number of response records to return in each call. If the number of remaining response records exceeds the specified `MaxRecords` value, a value is returned in a `marker` field of the response. You can retrieve the next set of records by retrying the command with the returned marker value.<br>Default: `100`<br>Constraints: minimum 20, maximum 100. |
| `Marker` | string | no | length 0..2147483647 | An optional parameter that specifies the starting point to return a set of response records. When the results of a DescribeUsageLimits request exceed the value specified in `MaxRecords`, Amazon Web Services returns a value in the `Marker` field of the response. You can retrieve the next set of response records by providing the returned marker value in the `Marker` parameter and retrying the request. |
| `TagKeys` | list<string> | no |  | A tag key or keys for which you want to return all matching usage limit objects that are associated with the specified key or keys. For example, suppose that you have parameter groups that are tagged with keys called `owner` and `environment`. If you specify both of these tag keys in the request, Amazon Redshift returns a response with the usage limit objects have either or both of these tag keys associated with them. |
| `TagValues` | list<string> | no |  | A tag value or values for which you want to return all matching usage limit objects that are associated with the specified tag value or values. For example, suppose that you have parameter groups that are tagged with values called `admin` and `test`. If you specify both of these tag values in the request, Amazon Redshift returns a response with the usage limit objects that have either or both of these tag values associated with them. |

Response (`UsageLimitList`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UsageLimits` | list<[UsageLimit](shapes-3.md#usagelimit)> |  | Contains the output from the DescribeUsageLimits action. |
| `Marker` | string | length 0..2147483647 | A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned marker value in the `Marker` parameter and retrying the command. If the `Marker` field is empty, all response records have been retrieved for the request. |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `DisableLogging`

- Stops logging information, such as queries and connection attempts, for the specified Amazon Redshift cluster.
- HTTP: `POST /` with `Action=DisableLogging`
- CLI: `aws redshift disable-logging`
- boto3: `disable_logging` (client `redshift`)
- IAM actions: `redshift:DisableLogging`

Request (`DisableLoggingMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | yes | length 0..2147483647 | The identifier of the cluster on which logging is to be stopped.<br>Example: `examplecluster` |
| `LogDestinationType` | [LogDestinationType](shapes-1.md#logdestinationtype) | no |  | The log destination type. An enum with possible values of `s3`, `cloudwatch`, and `s3table`. When set to `s3table`, stops system table publishing. When omitted, the operation disables audit logging. |
| `LogExports` | list<string> | no |  | The collection of log types to stop exporting. When `LogDestinationType` is `s3table`, the values are the names of the system tables to stop publishing. Omitting this parameter or passing `all` stops publishing all system tables. |

Response (`LoggingStatus`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LoggingEnabled` | boolean |  | `true` if logging is on, `false` if logging is off. |
| `BucketName` | string | length 0..2147483647 | The name of the S3 bucket where the log files are stored. |
| `S3KeyPrefix` | string | length 0..256; pattern `^[\p{L}\p{Z}\p{N}_.:/=+\-@]*$` | The prefix applied to the log file names. |
| `LastSuccessfulDeliveryTime` | timestamp |  | The last time that logs were delivered. |
| `LastFailureTime` | timestamp |  | The last time when logs failed to be delivered. |
| `LastFailureMessage` | string | length 0..2147483647 | The message indicating that logs failed to be delivered. |
| `LogDestinationType` | [LogDestinationType](shapes-1.md#logdestinationtype) |  | The log destination type. An enum with possible values of `s3`, `cloudwatch`, and `s3table`. |
| `LogExports` | list<string> |  | The collection of exported log types. When `LogDestinationType` is `s3` or `cloudwatch`, possible values are `connectionlog`, `useractivitylog`, and `userlog`. When `LogDestinationType` is `s3table`, the values are the names of the system tables being published. |
| `S3Tables` | [S3TablePublishStatus](shapes-2.md#s3tablepublishstatus) |  | The status of system table publishing to S3 Tables. This field is populated only when system table publishing is active. |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `DisableSnapshotCopy`

- Disables the automatic copying of snapshots from one region to another region for a specified cluster.<br>If your cluster and its snapshots are encrypted using an encrypted symmetric key from Key Management Service, use DeleteSnapshotCopyGrant to delete the grant that grants Amazon Redshift permission to the key in the destination region.
- HTTP: `POST /` with `Action=DisableSnapshotCopy`
- CLI: `aws redshift disable-snapshot-copy`
- boto3: `disable_snapshot_copy` (client `redshift`)
- IAM actions: `redshift:DisableSnapshotCopy`

Request (`DisableSnapshotCopyMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | yes | length 0..2147483647 | The unique identifier of the source cluster that you want to disable copying of snapshots to a destination region.<br>Constraints: Must be the valid name of an existing cluster that has cross-region snapshot copy enabled. |

Response (`DisableSnapshotCopyResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Cluster` | [Cluster](shapes-3.md#cluster) |  |  |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault), [`SnapshotCopyAlreadyDisabledFault`](shapes-2.md#snapshotcopyalreadydisabledfault), [`UnauthorizedOperation`](shapes-2.md#unauthorizedoperation), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `DisassociateDataShareConsumer`

- From a datashare consumer account, remove association for the specified datashare.
- HTTP: `POST /` with `Action=DisassociateDataShareConsumer`
- CLI: `aws redshift disassociate-data-share-consumer`
- boto3: `disassociate_data_share_consumer` (client `redshift`)
- IAM actions: `redshift:DisassociateDataShareConsumer`

Request (`DisassociateDataShareConsumerMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataShareArn` | string | yes | length 0..2147483647 | The Amazon Resource Name (ARN) of the datashare to remove association for. |
| `DisassociateEntireAccount` | boolean | no |  | A value that specifies whether association for the datashare is removed from the entire account. |
| `ConsumerArn` | string | no | length 0..2147483647 | The Amazon Resource Name (ARN) of the consumer namespace that association for the datashare is removed from. |
| `ConsumerRegion` | string | no | length 0..2147483647 | From a datashare consumer account, removes association of a datashare from all the existing and future namespaces in the specified Amazon Web Services Region. |

Response (`DataShare`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DataShareArn` | string | length 0..2147483647 | The Amazon Resource Name (ARN) of the datashare that the consumer is to use. |
| `ProducerArn` | string | length 0..2147483647 | The Amazon Resource Name (ARN) of the producer namespace. |
| `AllowPubliclyAccessibleConsumers` | boolean |  | A value that specifies whether the datashare can be shared to a publicly accessible cluster. |
| `DataShareAssociations` | list<[DataShareAssociation](shapes-1.md#datashareassociation)> |  | A value that specifies when the datashare has an association between producer and data consumers. |
| `ManagedBy` | string | length 0..2147483647 | The identifier of a datashare to show its managing entity. |
| `DataShareType` | [DataShareType](shapes-1.md#datasharetype) |  | The type of the datashare created by RegisterNamespace. |

Errors: [`InvalidDataShareFault`](shapes-1.md#invaliddatasharefault), [`InvalidNamespaceFault`](shapes-1.md#invalidnamespacefault)

### `EnableLogging`

- Starts logging information, such as queries and connection attempts, for the specified Amazon Redshift cluster.
- HTTP: `POST /` with `Action=EnableLogging`
- CLI: `aws redshift enable-logging`
- boto3: `enable_logging` (client `redshift`)
- IAM actions: `redshift:EnableLogging`

Request (`EnableLoggingMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | yes | length 0..2147483647 | The identifier of the cluster on which logging is to be started.<br>Example: `examplecluster` |
| `BucketName` | string | no | length 0..2147483647 | The name of an existing S3 bucket where the log files are to be stored.<br>Constraints:<br>- Must be in the same region as the cluster<br>- The cluster must have read bucket and put object permissions |
| `S3KeyPrefix` | string | no | length 0..256; pattern `^[\p{L}\p{Z}\p{N}_.:/=+\-@]*$` | The prefix applied to the log file names.<br>Valid characters are any letter from any language, any whitespace character, any numeric character, and the following characters: underscore (`_`), period (`.`), colon (`:`), slash (`/`), equal (`=`), plus (`+`), backslash (`\`), hyphen (`-`), at symbol (`@`). |
| `LogDestinationType` | [LogDestinationType](shapes-1.md#logdestinationtype) | no |  | The log destination type. An enum with possible values of `s3`, `cloudwatch`, and `s3table`. |
| `LogExports` | list<string> | no |  | The collection of exported log types. When `LogDestinationType` is `s3` or `cloudwatch`, possible values are `connectionlog`, `useractivitylog`, and `userlog`. When `LogDestinationType` is `s3table`, the values are the names of the system tables to publish. Omitting this parameter, passing an empty list, or including the value `all` publishes all current and future system tables. |
| `S3TableKmsKeyId` | string | no | length 0..2147483647 | The identifier of a customer managed KMS key used to encrypt the S3 tables. This parameter is valid only when `LogDestinationType` is `s3table`. |
| `S3TableGranularity` | string | no | length 0..2147483647 | The scope of system table publishing. Valid values are `cluster` and `account`. A value of `cluster` scopes publishing to the individual cluster. A value of `account` scopes publishing to the Amazon Web Services account. This parameter is valid only when `LogDestinationType` is `s3table`. |

Response (`LoggingStatus`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LoggingEnabled` | boolean |  | `true` if logging is on, `false` if logging is off. |
| `BucketName` | string | length 0..2147483647 | The name of the S3 bucket where the log files are stored. |
| `S3KeyPrefix` | string | length 0..256; pattern `^[\p{L}\p{Z}\p{N}_.:/=+\-@]*$` | The prefix applied to the log file names. |
| `LastSuccessfulDeliveryTime` | timestamp |  | The last time that logs were delivered. |
| `LastFailureTime` | timestamp |  | The last time when logs failed to be delivered. |
| `LastFailureMessage` | string | length 0..2147483647 | The message indicating that logs failed to be delivered. |
| `LogDestinationType` | [LogDestinationType](shapes-1.md#logdestinationtype) |  | The log destination type. An enum with possible values of `s3`, `cloudwatch`, and `s3table`. |
| `LogExports` | list<string> |  | The collection of exported log types. When `LogDestinationType` is `s3` or `cloudwatch`, possible values are `connectionlog`, `useractivitylog`, and `userlog`. When `LogDestinationType` is `s3table`, the values are the names of the system tables being published. |
| `S3Tables` | [S3TablePublishStatus](shapes-2.md#s3tablepublishstatus) |  | The status of system table publishing to S3 Tables. This field is populated only when system table publishing is active. |

Errors: [`BucketNotFoundFault`](shapes-1.md#bucketnotfoundfault), [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`InsufficientS3BucketPolicyFault`](shapes-1.md#insufficients3bucketpolicyfault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault), [`InvalidS3BucketNameFault`](shapes-1.md#invalids3bucketnamefault), [`InvalidS3KeyPrefixFault`](shapes-1.md#invalids3keyprefixfault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `EnableSnapshotCopy`

- Enables the automatic copy of snapshots from one region to another region for a specified cluster.
- HTTP: `POST /` with `Action=EnableSnapshotCopy`
- CLI: `aws redshift enable-snapshot-copy`
- boto3: `enable_snapshot_copy` (client `redshift`)
- IAM actions: `redshift:EnableSnapshotCopy`

Request (`EnableSnapshotCopyMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | yes | length 0..2147483647 | The unique identifier of the source cluster to copy snapshots from.<br>Constraints: Must be the valid name of an existing cluster that does not already have cross-region snapshot copy enabled. |
| `DestinationRegion` | string | yes | length 0..2147483647 | The destination Amazon Web Services Region that you want to copy snapshots to.<br>Constraints: Must be the name of a valid Amazon Web Services Region. For more information, see [Regions and Endpoints](https://docs.aws.amazon.com/general/latest/gr/rande.html#redshift_region) in the Amazon Web Services General Reference. |
| `RetentionPeriod` | integer | no |  | The number of days to retain automated snapshots in the destination region after they are copied from the source region.<br>Default: 7.<br>Constraints: Must be at least 1 and no more than 35. |
| `SnapshotCopyGrantName` | string | no | length 0..2147483647 | The name of the snapshot copy grant to use when snapshots of an Amazon Web Services KMS-encrypted cluster are copied to the destination region. |
| `ManualSnapshotRetentionPeriod` | integer | no |  | The number of days to retain newly copied snapshots in the destination Amazon Web Services Region after they are copied from the source Amazon Web Services Region. If the value is -1, the manual snapshot is retained indefinitely.<br>The value must be either -1 or an integer between 1 and 3,653. |

Response (`EnableSnapshotCopyResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Cluster` | [Cluster](shapes-3.md#cluster) |  |  |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`CopyToRegionDisabledFault`](shapes-1.md#copytoregiondisabledfault), [`DependentServiceRequestThrottlingFault`](shapes-1.md#dependentservicerequestthrottlingfault), [`IncompatibleOrderableOptions`](shapes-1.md#incompatibleorderableoptions), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault), [`InvalidRetentionPeriodFault`](shapes-1.md#invalidretentionperiodfault), [`LimitExceededFault`](shapes-1.md#limitexceededfault), [`SnapshotCopyAlreadyEnabledFault`](shapes-2.md#snapshotcopyalreadyenabledfault), [`SnapshotCopyGrantNotFoundFault`](shapes-2.md#snapshotcopygrantnotfoundfault), [`UnauthorizedOperation`](shapes-2.md#unauthorizedoperation), [`UnknownSnapshotCopyRegionFault`](shapes-2.md#unknownsnapshotcopyregionfault)

### `FailoverPrimaryCompute`

- Fails over the primary compute unit of the specified Multi-AZ cluster to another Availability Zone.
- HTTP: `POST /` with `Action=FailoverPrimaryCompute`
- CLI: `aws redshift failover-primary-compute`
- boto3: `failover_primary_compute` (client `redshift`)
- IAM actions: `redshift:FailoverPrimaryCompute`

Request (`FailoverPrimaryComputeInputMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | yes | length 0..2147483647 | The unique identifier of the cluster for which the primary compute unit will be failed over to another Availability Zone. |

Response (`FailoverPrimaryComputeResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Cluster` | [Cluster](shapes-3.md#cluster) |  |  |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault), [`UnauthorizedOperation`](shapes-2.md#unauthorizedoperation), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `GetClusterCredentials`

- Returns a database user name and temporary password with temporary authorization to log on to an Amazon Redshift database. The action returns the database user name prefixed with `IAM:` if `AutoCreate` is `False` or `IAMA:` if `AutoCreate` is `True`. You can optionally specify one or more database user groups that the user will join at log on. By default, the temporary credentials expire in 900 seconds. You can optionally specify a duration between 900 seconds (15 minutes) and 3600 seconds (60 minutes). For more information, see [Using IAM Authentication to Generate Database User Credentials](https://docs.aws.amazon.com/redshift/latest/mgmt/generating-user-credentials.html) in the Amazon Redshift Cluster Management Guide.<br>The Identity and Access Management (IAM) user or role that runs GetClusterCredentials must have an IAM policy attached that allows access to all necessary actions and resources. For more information about permissions, see [Resource Policies for GetClusterCredentials](https://docs.aws.amazon.com/redshift/latest/mgmt/redshift-iam-access-control-identity-based.html#redshift-policy-resources.getclustercredentials-resources) in the Amazon Redshift Cluster Management Guide.<br>If the `DbGroups` parameter is specified, the IAM policy must allow the `redshift:JoinGroup` action with access to the listed `dbgroups`.<br>In addition, if the `AutoCreate` parameter is set to `True`, then the policy must include the `redshift:CreateClusterUser` permission.<br>If the `DbName` parameter is specified, the IAM policy must allow access to the resource `dbname` for the specified database name.
- HTTP: `POST /` with `Action=GetClusterCredentials`
- CLI: `aws redshift get-cluster-credentials`
- boto3: `get_cluster_credentials` (client `redshift`)
- IAM actions: `redshift:CreateClusterUser`, `redshift:GetClusterCredentials`, `redshift:JoinGroup`

Request (`GetClusterCredentialsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DbUser` | string | yes | length 0..2147483647 | The name of a database user. If a user name matching `DbUser` exists in the database, the temporary user credentials have the same permissions as the existing user. If `DbUser` doesn't exist in the database and `Autocreate` is `True`, a new user is created using the value for `DbUser` with PUBLIC permissions. If a database user matching the value for `DbUser` doesn't exist and `Autocreate` is `False`, then the command succeeds but the connection attempt will fail because the user doesn't exist in the database.<br>For more information, see [CREATE USER](https://docs.aws.amazon.com/redshift/latest/dg/r_CREATE_USER.html) in the Amazon Redshift Database Developer Guide.<br>Constraints:<br>- Must be 1 to 64 alphanumeric characters or hyphens. The user name can't be `PUBLIC`.<br>- Must contain uppercase or lowercase letters, numbers, underscore, plus sign, period (dot), at symbol (@), or hyphen.<br>- First character must be a letter.<br>- Must not contain a colon ( : ) or slash ( / ).<br>- Cannot be a reserved word. A list of reserved words can be found in [Reserved Words](http://docs.aws.amazon.com/redshift/latest/dg/r_pg_keywords.html) in the Amazon Redshift Database Developer Guide. |
| `DbName` | string | no | length 0..2147483647 | The name of a database that `DbUser` is authorized to log on to. If `DbName` is not specified, `DbUser` can log on to any existing database.<br>Constraints:<br>- Must be 1 to 64 alphanumeric characters or hyphens<br>- Must contain uppercase or lowercase letters, numbers, underscore, plus sign, period (dot), at symbol (@), or hyphen.<br>- First character must be a letter.<br>- Must not contain a colon ( : ) or slash ( / ).<br>- Cannot be a reserved word. A list of reserved words can be found in [Reserved Words](http://docs.aws.amazon.com/redshift/latest/dg/r_pg_keywords.html) in the Amazon Redshift Database Developer Guide. |
| `ClusterIdentifier` | string | no | length 0..2147483647 | The unique identifier of the cluster that contains the database for which you are requesting credentials. This parameter is case sensitive. |
| `DurationSeconds` | integer | no |  | The number of seconds until the returned temporary password expires.<br>Constraint: minimum 900, maximum 3600.<br>Default: 900 |
| `AutoCreate` | boolean | no |  | Create a database user with the name specified for the user named in `DbUser` if one does not exist. |
| `DbGroups` | list<string> | no |  | A list of the names of existing database groups that the user named in `DbUser` will join for the current session, in addition to any group memberships for an existing user. If not specified, a new user is added only to PUBLIC.<br>Database group name constraints<br>- Must be 1 to 64 alphanumeric characters or hyphens<br>- Must contain only lowercase letters, numbers, underscore, plus sign, period (dot), at symbol (@), or hyphen.<br>- First character must be a letter.<br>- Must not contain a colon ( : ) or slash ( / ).<br>- Cannot be a reserved word. A list of reserved words can be found in [Reserved Words](http://docs.aws.amazon.com/redshift/latest/dg/r_pg_keywords.html) in the Amazon Redshift Database Developer Guide. |
| `CustomDomainName` | string | no | length 0..2147483647 | The custom domain name for the cluster credentials. |

Response (`ClusterCredentials`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DbUser` | string | length 0..2147483647 | A database user name that is authorized to log on to the database `DbName` using the password `DbPassword`. If the specified DbUser exists in the database, the new user name has the same database permissions as the the user named in DbUser. By default, the user is added to PUBLIC. If the `DbGroups` parameter is specifed, `DbUser` is added to the listed groups for any sessions created using these credentials. |
| `DbPassword` | string | sensitive | A temporary password that authorizes the user name returned by `DbUser` to log on to the database `DbName`. |
| `Expiration` | timestamp |  | The date and time the password in `DbPassword` expires. |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `GetClusterCredentialsWithIAM`

- Returns a database user name and temporary password with temporary authorization to log in to an Amazon Redshift database. The database user is mapped 1:1 to the source Identity and Access Management (IAM) identity. For more information about IAM identities, see [IAM Identities (users, user groups, and roles)](https://docs.aws.amazon.com/IAM/latest/UserGuide/id.html) in the Amazon Web Services Identity and Access Management User Guide.<br>The Identity and Access Management (IAM) identity that runs this operation must have an IAM policy attached that allows access to all necessary actions and resources. For more information about permissions, see [Using identity-based policies (IAM policies)](https://docs.aws.amazon.com/redshift/latest/mgmt/redshift-iam-access-control-identity-based.html) in the Amazon Redshift Cluster Management Guide.
- HTTP: `POST /` with `Action=GetClusterCredentialsWithIAM`
- CLI: `aws redshift get-cluster-credentials-with-iam`
- boto3: `get_cluster_credentials_with_iam` (client `redshift`)
- IAM actions: `redshift:GetClusterCredentialsWithIAM`

Request (`GetClusterCredentialsWithIAMMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DbName` | string | no | length 0..2147483647 | The name of the database for which you are requesting credentials. If the database name is specified, the IAM policy must allow access to the resource `dbname` for the specified database name. If the database name is not specified, access to all databases is allowed. |
| `ClusterIdentifier` | string | no | length 0..2147483647 | The unique identifier of the cluster that contains the database for which you are requesting credentials. |
| `DurationSeconds` | integer | no |  | The number of seconds until the returned temporary password expires.<br>Range: 900-3600. Default: 900. |
| `CustomDomainName` | string | no | length 0..2147483647 | The custom domain name for the IAM message cluster credentials. |

Response (`ClusterExtendedCredentials`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DbUser` | string | length 0..2147483647 | A database user name that you provide when you connect to a database. The database user is mapped 1:1 to the source IAM identity. |
| `DbPassword` | string | sensitive | A temporary password that you provide when you connect to a database. |
| `Expiration` | timestamp |  | The time (UTC) when the temporary password expires. After this timestamp, a log in with the temporary password fails. |
| `NextRefreshTime` | timestamp |  | Reserved for future use. |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `GetIdentityCenterAuthToken`

- Generates an encrypted authentication token that propagates the caller's Amazon Web Services IAM Identity Center identity to Amazon Redshift clusters. This API extracts the Amazon Web Services IAM Identity Center identity from enhanced credentials and creates a secure token that Amazon Redshift drivers can use for authentication.<br>The token is encrypted using Key Management Service (KMS) and can only be decrypted by the specified Amazon Redshift clusters. The token contains the caller's Amazon Web Services IAM Identity Center identity information and is valid for a limited time period.<br>This API is exclusively for use with Amazon Web Services IAM Identity Center enhanced credentials. If the caller is not using enhanced credentials with embedded Amazon Web Services IAM Identity Center identity, the API will return an error.
- HTTP: `POST /` with `Action=GetIdentityCenterAuthToken`
- CLI: `aws redshift get-identity-center-auth-token`
- boto3: `get_identity_center_auth_token` (client `redshift`)
- IAM actions: `redshift:GetIdentityCenterAuthToken`

Request (`GetIdentityCenterAuthTokenRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIds` | list<string> | yes |  | A list of cluster identifiers that the generated token can be used with. The token will be scoped to only allow authentication to the specified clusters.<br>Constraints:<br>- `ClusterIds` must contain at least 1 cluster identifier.<br>- `ClusterIds` can hold a maximum of 20 cluster identifiers.<br>- Cluster identifiers must be 1 to 63 characters in length.<br>- The characters accepted for cluster identifiers are the following:<br>- Alphanumeric characters<br>- Hyphens<br>- Cluster identifiers must start with a letter.<br>- Cluster identifiers can't end with a hyphen or contain two consecutive hyphens. |

Response (`GetIdentityCenterAuthTokenResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Token` | string | sensitive | The encrypted authentication token containing the caller's Amazon Web Services IAM Identity Center identity information. This token is encrypted using Key Management Service and can only be decrypted by the specified Amazon Redshift clusters. Use this token with Amazon Redshift drivers to authenticate using your Amazon Web Services IAM Identity Center identity. |
| `ExpirationTime` | timestamp |  | The time (UTC) when the token expires. After this timestamp, the token will no longer be valid for authentication. |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault), [`RedshiftInvalidParameterFault`](shapes-2.md#redshiftinvalidparameterfault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `GetReservedNodeExchangeConfigurationOptions`

- Gets the configuration options for the reserved-node exchange. These options include information about the source reserved node and target reserved node offering. Details include the node type, the price, the node count, and the offering type.
- HTTP: `POST /` with `Action=GetReservedNodeExchangeConfigurationOptions`
- CLI: `aws redshift get-reserved-node-exchange-configuration-options`
- boto3: `get_reserved_node_exchange_configuration_options` (client `redshift`)
- IAM actions: `redshift:GetReservedNodeExchangeConfigurationOptions`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `ReservedNodeConfigurationOptionList`, pageSize `MaxRecords`

Request (`GetReservedNodeExchangeConfigurationOptionsInputMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActionType` | [ReservedNodeExchangeActionType](shapes-2.md#reservednodeexchangeactiontype) | yes |  | The action type of the reserved-node configuration. The action type can be an exchange initiated from either a snapshot or a resize. |
| `ClusterIdentifier` | string | no | length 0..2147483647 | The identifier for the cluster that is the source for a reserved-node exchange. |
| `SnapshotIdentifier` | string | no | length 0..2147483647 | The identifier for the snapshot that is the source for the reserved-node exchange. |
| `MaxRecords` | integer | no |  | The maximum number of response records to return in each call. If the number of remaining response records exceeds the specified `MaxRecords` value, a value is returned in a `Marker` field of the response. You can retrieve the next set of records by retrying the command with the returned marker value. |
| `Marker` | string | no | length 0..2147483647 | An optional pagination token provided by a previous `GetReservedNodeExchangeConfigurationOptions` request. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by the `MaxRecords` parameter. You can retrieve the next set of response records by providing the returned marker value in the `Marker` parameter and retrying the request. |

Response (`GetReservedNodeExchangeConfigurationOptionsOutputMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string | length 0..2147483647 | A pagination token provided by a previous `GetReservedNodeExchangeConfigurationOptions` request. |
| `ReservedNodeConfigurationOptionList` | list<[ReservedNodeConfigurationOption](shapes-2.md#reservednodeconfigurationoption)> |  | the configuration options for the reserved-node exchange. These options include information about the source reserved node and target reserved node. Details include the node type, the price, the node count, and the offering type. |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`ClusterSnapshotNotFoundFault`](shapes-1.md#clustersnapshotnotfoundfault), [`DependentServiceUnavailableFault`](shapes-1.md#dependentserviceunavailablefault), [`InvalidReservedNodeStateFault`](shapes-1.md#invalidreservednodestatefault), [`ReservedNodeAlreadyMigratedFault`](shapes-2.md#reservednodealreadymigratedfault), [`ReservedNodeNotFoundFault`](shapes-2.md#reservednodenotfoundfault), [`ReservedNodeOfferingNotFoundFault`](shapes-2.md#reservednodeofferingnotfoundfault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `GetReservedNodeExchangeOfferings`

- Returns an array of DC2 ReservedNodeOfferings that matches the payment type, term, and usage price of the given DC1 reserved node.
- HTTP: `POST /` with `Action=GetReservedNodeExchangeOfferings`
- CLI: `aws redshift get-reserved-node-exchange-offerings`
- boto3: `get_reserved_node_exchange_offerings` (client `redshift`)
- IAM actions: `redshift:GetReservedNodeExchangeOfferings`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `ReservedNodeOfferings`, pageSize `MaxRecords`

Request (`GetReservedNodeExchangeOfferingsInputMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReservedNodeId` | string | yes | length 0..2147483647 | A string representing the node identifier for the DC1 Reserved Node to be exchanged. |
| `MaxRecords` | integer | no |  | An integer setting the maximum number of ReservedNodeOfferings to retrieve. |
| `Marker` | string | no | length 0..2147483647 | A value that indicates the starting point for the next set of ReservedNodeOfferings. |

Response (`GetReservedNodeExchangeOfferingsOutputMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Marker` | string | length 0..2147483647 | An optional parameter that specifies the starting point for returning a set of response records. When the results of a `GetReservedNodeExchangeOfferings` request exceed the value specified in MaxRecords, Amazon Redshift returns a value in the marker field of the response. You can retrieve the next set of response records by providing the returned marker value in the marker parameter and retrying the request. |
| `ReservedNodeOfferings` | list<[ReservedNodeOffering](shapes-2.md#reservednodeoffering)> |  | Returns an array of ReservedNodeOffering objects. |

Errors: [`DependentServiceUnavailableFault`](shapes-1.md#dependentserviceunavailablefault), [`InvalidReservedNodeStateFault`](shapes-1.md#invalidreservednodestatefault), [`ReservedNodeAlreadyMigratedFault`](shapes-2.md#reservednodealreadymigratedfault), [`ReservedNodeNotFoundFault`](shapes-2.md#reservednodenotfoundfault), [`ReservedNodeOfferingNotFoundFault`](shapes-2.md#reservednodeofferingnotfoundfault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `GetResourcePolicy`

- Get the resource policy for a specified resource.
- HTTP: `POST /` with `Action=GetResourcePolicy`
- CLI: `aws redshift get-resource-policy`
- boto3: `get_resource_policy` (client `redshift`)
- IAM actions: `redshift:GetResourcePolicy`

Request (`GetResourcePolicyMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 0..2147483647 | The Amazon Resource Name (ARN) of the resource of which its resource policy is fetched. |

Response (`GetResourcePolicyResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourcePolicy` | [ResourcePolicy](shapes-2.md#resourcepolicy) |  | The content of the resource policy. |

Errors: [`InvalidPolicyFault`](shapes-1.md#invalidpolicyfault), [`ResourceNotFoundFault`](shapes-2.md#resourcenotfoundfault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `ListRecommendations`

- List the Amazon Redshift Advisor recommendations for one or multiple Amazon Redshift clusters in an Amazon Web Services account.
- HTTP: `POST /` with `Action=ListRecommendations`
- CLI: `aws redshift list-recommendations`
- boto3: `list_recommendations` (client `redshift`)
- IAM actions: `redshift:ListRecommendations`, `redshift:ViewQueriesInConsole`
- Paginated: inputToken `Marker`, outputToken `Marker`, items `Recommendations`, pageSize `MaxRecords`

Request (`ListRecommendationsMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | no | length 0..2147483647 | The unique identifier of the Amazon Redshift cluster for which the list of Advisor recommendations is returned. If the neither the cluster identifier and the cluster namespace ARN parameters are specified, then recommendations for all clusters in the account are returned. |
| `NamespaceArn` | string | no | length 0..2147483647 | The Amazon Redshift cluster namespace Amazon Resource Name (ARN) for which the list of Advisor recommendations is returned. If the neither the cluster identifier and the cluster namespace ARN parameters are specified, then recommendations for all clusters in the account are returned. |
| `MaxRecords` | integer | no |  | The maximum number of response records to return in each call. If the number of remaining response records exceeds the specified MaxRecords value, a value is returned in a marker field of the response. You can retrieve the next set of records by retrying the command with the returned marker value. |
| `Marker` | string | no | length 0..2147483647 | A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned marker value in the Marker parameter and retrying the command. If the Marker field is empty, all response records have been retrieved for the request. |

Response (`ListRecommendationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Recommendations` | list<[Recommendation](shapes-2.md#recommendation)> |  | The Advisor recommendations for action on the Amazon Redshift cluster. |
| `Marker` | string | length 0..2147483647 | A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned marker value in the Marker parameter and retrying the command. If the Marker field is empty, all response records have been retrieved for the request. |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `ModifyAccountAttributes`

- Modifies the account-level settings for Amazon Redshift in the current Amazon Web Services Region. Account-level settings are the default for provisioned clusters and Redshift Serverless namespaces in the Region that don't override them.
- HTTP: `POST /` with `Action=ModifyAccountAttributes`
- CLI: `aws redshift modify-account-attributes`
- boto3: `modify_account_attributes` (client `redshift`)
- IAM actions: `redshift:ModifyAccountAttributes`

Request (`ModifyAccountAttributesMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityConfiguration` | [AccountIdentityConfiguration](shapes-1.md#accountidentityconfiguration) | no |  | The identity configuration to apply to the account. |

Response (`ModifyAccountAttributesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IdentityConfiguration` | [AccountIdentityConfiguration](shapes-1.md#accountidentityconfiguration) |  | The account's identity configuration after the change. |

Errors: [`UnauthorizedOperation`](shapes-2.md#unauthorizedoperation), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `ModifyAquaConfiguration`

- This operation is retired. Calling this operation does not change AQUA configuration. Amazon Redshift automatically determines whether to use AQUA (Advanced Query Accelerator).
- HTTP: `POST /` with `Action=ModifyAquaConfiguration`
- CLI: `aws redshift modify-aqua-configuration`
- boto3: `modify_aqua_configuration` (client `redshift`)
- IAM actions: `redshift:ModifyAquaConfiguration`

Request (`ModifyAquaInputMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterIdentifier` | string | yes | length 0..2147483647 | The identifier of the cluster to be modified. |
| `AquaConfigurationStatus` | [AquaConfigurationStatus](shapes-1.md#aquaconfigurationstatus) | no |  | This parameter is retired. Amazon Redshift automatically determines whether to use AQUA (Advanced Query Accelerator). |

Response (`ModifyAquaOutputMessage`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AquaConfiguration` | [AquaConfiguration](shapes-1.md#aquaconfiguration) |  | This parameter is retired. Amazon Redshift automatically determines whether to use AQUA (Advanced Query Accelerator). |

Errors: [`ClusterNotFoundFault`](shapes-1.md#clusternotfoundfault), [`InvalidClusterStateFault`](shapes-1.md#invalidclusterstatefault), [`UnsupportedOperationFault`](shapes-2.md#unsupportedoperationfault)

### `ModifyAuthenticationProfile`

- Modifies an authentication profile.
- HTTP: `POST /` with `Action=ModifyAuthenticationProfile`
- CLI: `aws redshift modify-authentication-profile`
- boto3: `modify_authentication_profile` (client `redshift`)
- IAM actions: `redshift:ModifyAuthenticationProfile`

Request (`ModifyAuthenticationProfileMessage`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuthenticationProfileName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9\-]+$` | The name of the authentication profile to replace. |
| `AuthenticationProfileContent` | string | yes | length 0..2147483647 | The new content of the authentication profile in JSON format. The maximum length of the JSON string is determined by a quota for your account. |

Response (`ModifyAuthenticationProfileResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AuthenticationProfileName` | string | length 0..63; pattern `^[a-zA-Z0-9\-]+$` | The name of the authentication profile that was replaced. |
| `AuthenticationProfileContent` | string | length 0..2147483647 | The updated content of the authentication profile in JSON format. |

Errors: [`AuthenticationProfileNotFoundFault`](shapes-1.md#authenticationprofilenotfoundfault), [`AuthenticationProfileQuotaExceededFault`](shapes-1.md#authenticationprofilequotaexceededfault), [`InvalidAuthenticationProfileRequestFault`](shapes-1.md#invalidauthenticationprofilerequestfault)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/redshift/service/2012-12-01/redshift-2012-12-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: the model description of the operation `ModifyAquaConfiguration` says "This operation is retired. Calling this operation does not change AQUA configuration. Amazon Redshift automatically determines whether to use AQUA (Advanced Query Accelerator).".
- Deprecated: input members of the operation `ModifyAquaConfiguration`: the model description of `AquaConfigurationStatus` says "This parameter is retired. Amazon Redshift automatically determines whether to use AQUA (Advanced Query Accelerator).".
- Deprecated: output members of the operation `ModifyAquaConfiguration`: the model description of `AquaConfiguration` says "This parameter is retired. Amazon Redshift automatically determines whether to use AQUA (Advanced Query Accelerator).".
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_redshift.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `ModifyAccountAttributes`: `redshift:ModifyAccountAttributes` (linked to https://docs.aws.amazon.com/redshift/latest/APIReference/API_ModifyAccountAttributes.html).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/redshift/2012-12-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/redshift/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
