---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/odb/service/2024-08-20/odb-2024-08-20.json
---

# odb operations (odb) (part 2/2)

## Signature / Usage

Operations of `odb` (sdkId `odb`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `ListDbNodes`, built from the `awsJson1_0` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: Odb.ListDbNodes
```

## Options / Props

### `ListDbNodes`

- Returns information about the DB nodes for the specified VM cluster.
- HTTP: `POST /` with `X-Amz-Target: Odb.ListDbNodes`
- CLI: `aws odb list-db-nodes`
- boto3: `list_db_nodes` (client `odb`)
- IAM actions: `odb:ListDbNodes`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `dbNodes`
- Read-only

Request (`ListDbNodesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxResults` | integer | no | range 1..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output.<br>Default: `10` |
| `nextToken` | string | no | length 1..8192 | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `cloudVmClusterId` | string | no | length 6..64; pattern `^[a-zA-Z0-9_~.-]+$` | The unique identifier of the VM cluster. You must specify either this parameter or `exadbVmClusterId`. |
| `exadbVmClusterId` | string | no | length 6..64; pattern `^[a-zA-Z0-9_~.-]+$` | The unique identifier of the Exascale VM cluster. You must specify either this parameter or `cloudVmClusterId`. |

Response (`ListDbNodesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |
| `dbNodes` | list<[DbNodeSummary](shapes-1.md#dbnodesummary)> |  | The list of DB nodes along with their properties. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListDbServers`

- Returns information about the database servers that belong to the specified Exadata infrastructure.
- HTTP: `POST /` with `X-Amz-Target: Odb.ListDbServers`
- CLI: `aws odb list-db-servers`
- boto3: `list_db_servers` (client `odb`)
- IAM actions: `odb:ListDbServers`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `dbServers`
- Read-only

Request (`ListDbServersInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cloudExadataInfrastructureId` | string | yes | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier of the Oracle Exadata infrastructure. |
| `maxResults` | integer | no | range 1..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output.<br>Default: `10` |
| `nextToken` | string | no | length 1..8192 | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |

Response (`ListDbServersOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |
| `dbServers` | list<[DbServerSummary](shapes-2.md#dbserversummary)> |  | The list of database servers along with their properties. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListDbSystemShapes`

- Returns information about the shapes that are available for an Exadata infrastructure.
- HTTP: `POST /` with `X-Amz-Target: Odb.ListDbSystemShapes`
- CLI: `aws odb list-db-system-shapes`
- boto3: `list_db_system_shapes` (client `odb`)
- IAM actions: `odb:ListDbSystemShapes`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `dbSystemShapes`
- Read-only

Request (`ListDbSystemShapesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxResults` | integer | no | range 1..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output.<br>Default: `10` |
| `nextToken` | string | no | length 1..8192 | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `availabilityZone` | string | no | length 1..255 | The logical name of the AZ, for example, us-east-1a. This name varies depending on the account. |
| `availabilityZoneId` | string | no | length 1..255 | The physical ID of the AZ, for example, use1-az4. This ID persists across accounts. |
| `shapeFamily` | string | no | length 1..255 | The shape family to filter results by. |

Response (`ListDbSystemShapesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |
| `dbSystemShapes` | list<[DbSystemShapeSummary](shapes-2.md#dbsystemshapesummary)> |  | The list of shapes and their properties. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListExadbVmClusters`

- Returns information about the Exascale VM clusters owned by your Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: Odb.ListExadbVmClusters`
- CLI: `aws odb list-exadb-vm-clusters`
- boto3: `list_exadb_vm_clusters` (client `odb`)
- IAM actions: `odb:ListExadbVmClusters`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `exadbVmClusters`
- Read-only

Request (`ListExadbVmClustersInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `exascaleDbStorageVaultId` | string | no | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier of the Exascale storage vault to list the associated Exascale VM clusters. |
| `maxResults` | integer | no | range 1..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. |
| `nextToken` | string | no | length 1..8192 | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |

Response (`ListExadbVmClustersOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |
| `exadbVmClusters` | list<[ExadbVmClusterSummary](shapes-2.md#exadbvmclustersummary)> |  | The list of Exascale VM clusters. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListExascaleDbStorageVaults`

- Returns information about the Exascale storage vaults owned by your Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: Odb.ListExascaleDbStorageVaults`
- CLI: `aws odb list-exascale-db-storage-vaults`
- boto3: `list_exascale_db_storage_vaults` (client `odb`)
- IAM actions: `odb:ListExascaleDbStorageVaults`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `exascaleDbStorageVaults`
- Read-only

Request (`ListExascaleDbStorageVaultsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxResults` | integer | no | range 1..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. |
| `nextToken` | string | no | length 1..8192 | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `cloudExadataInfrastructureId` | string | no | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier or Amazon Resource Name (ARN) of an Exadata infrastructure. If you specify this value, the operation returns only the Exascale storage vaults on that infrastructure that you own or that are shared with you. The infrastructure can be one that's shared with you through Amazon Web Services Resource Access Manager (Amazon Web Services RAM). You can't combine this filter with a `vaultType` of `EXASCALE_INFRASTRUCTURE`. |
| `vaultType` | [ExascaleDbStorageVaultType](shapes-1.md#exascaledbstoragevaulttype) | no |  | The type of Exascale storage vaults to return. Specify `DEDICATED_INFRASTRUCTURE` to return Exascale storage vaults on dedicated Exadata infrastructure, or `EXASCALE_INFRASTRUCTURE` to return Exascale storage vaults for Exascale VM clusters. If you don't specify a value, the operation returns both types. You can't combine `EXASCALE_INFRASTRUCTURE` with the `cloudExadataInfrastructureId` filter. |

Response (`ListExascaleDbStorageVaultsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |
| `exascaleDbStorageVaults` | list<[ExascaleDbStorageVaultSummary](shapes-2.md#exascaledbstoragevaultsummary)> |  | The list of Exascale storage vaults. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListFlexComponents`

- Returns information about the flex components that are available for an Exadata infrastructure.
- HTTP: `POST /` with `X-Amz-Target: Odb.ListFlexComponents`
- CLI: `aws odb list-flex-components`
- boto3: `list_flex_components` (client `odb`)
- IAM actions: `odb:ListFlexComponents`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `flexComponents`
- Read-only

Request (`ListFlexComponentsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxResults` | integer | no | range 1..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. |
| `nextToken` | string | no | length 1..8192 | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `shape` | string | no | length 1..256 | The shape to return flex components for. For a list of valid shapes, use the `ListDbSystemShapes` operation. |

Response (`ListFlexComponentsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |
| `flexComponents` | list<[FlexComponentSummary](shapes-1.md#flexcomponentsummary)> |  | The list of flex components along with their properties. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListGiMinorVersions`

- Returns a list of the Oracle Grid Infrastructure (GI) minor versions for the specified major version.
- HTTP: `POST /` with `X-Amz-Target: Odb.ListGiMinorVersions`
- CLI: `aws odb list-gi-minor-versions`
- boto3: `list_gi_minor_versions` (client `odb`)
- IAM actions: `odb:ListGiMinorVersions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `giMinorVersions`
- Read-only

Request (`ListGiMinorVersionsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `giVersion` | string | yes | length 1..255 | The Oracle Grid Infrastructure (GI) major version. |
| `maxResults` | integer | no | range 1..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. |
| `nextToken` | string | no | length 1..8192 | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `shapeFamily` | string | no | length 1..255 | The shape family for the GI minor version. |
| `availabilityZone` | string | no | length 1..255 | The Availability Zone to filter GI minor versions. |
| `availabilityZoneId` | string | no | length 1..255 | The Availability Zone ID to filter GI minor versions. |

Response (`ListGiMinorVersionsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |
| `giMinorVersions` | list<[GiMinorVersionSummary](shapes-1.md#giminorversionsummary)> |  | The list of GI minor versions. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListGiVersions`

- Returns information about Oracle Grid Infrastructure (GI) software versions that are available for a VM cluster for the specified shape.
- HTTP: `POST /` with `X-Amz-Target: Odb.ListGiVersions`
- CLI: `aws odb list-gi-versions`
- boto3: `list_gi_versions` (client `odb`)
- IAM actions: `odb:ListGiVersions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `giVersions`
- Read-only

Request (`ListGiVersionsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxResults` | integer | no | range 1..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output.<br>Default: `10` |
| `nextToken` | string | no | length 1..8192 | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `shape` | string | no | length 1..255 | The shape to return GI versions for. For a list of valid shapes, use the `ListDbSystemShapes` operation.. |

Response (`ListGiVersionsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |
| `giVersions` | list<[GiVersionSummary](shapes-1.md#giversionsummary)> |  | The list of GI versions and their properties. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListOdbNetworks`

- Returns information about the ODB networks owned by your Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: Odb.ListOdbNetworks`
- CLI: `aws odb list-odb-networks`
- boto3: `list_odb_networks` (client `odb`)
- IAM actions: `odb:ListOdbNetworks`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `odbNetworks`
- Read-only

Request (`ListOdbNetworksInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxResults` | integer | no | range 1..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output.<br>Default: `10` |
| `nextToken` | string | no | length 1..8192 | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |

Response (`ListOdbNetworksOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |
| `odbNetworks` | list<[OdbNetworkSummary](shapes-2.md#odbnetworksummary)> |  | The list of ODB networks. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListOdbPeeringConnections`

- Lists all ODB peering connections or those associated with a specific ODB network.
- HTTP: `POST /` with `X-Amz-Target: Odb.ListOdbPeeringConnections`
- CLI: `aws odb list-odb-peering-connections`
- boto3: `list_odb_peering_connections` (client `odb`)
- IAM actions: `odb:ListOdbPeeringConnections`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `odbPeeringConnections`
- Read-only

Request (`ListOdbPeeringConnectionsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxResults` | integer | no | range 1..1000 | The maximum number of ODB peering connections to return in the response.<br>Default: `20`<br>Constraints:<br>- Must be between 1 and 100. |
| `nextToken` | string | no | length 1..8192 | The pagination token for the next page of ODB peering connections. |
| `odbNetworkId` | string | no | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The identifier of the ODB network to list peering connections for.<br>If not specified, lists all ODB peering connections in the account. |

Response (`ListOdbPeeringConnectionsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string |  | The pagination token for the next page of ODB peering connections. |
| `odbPeeringConnections` | list<[OdbPeeringConnectionSummary](shapes-2.md#odbpeeringconnectionsummary)> |  | The list of ODB peering connections. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListSystemVersions`

- Returns information about the system versions that are available for a VM cluster for the specified `giVersion` and `shape`.
- HTTP: `POST /` with `X-Amz-Target: Odb.ListSystemVersions`
- CLI: `aws odb list-system-versions`
- boto3: `list_system_versions` (client `odb`)
- IAM actions: `odb:ListSystemVersions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `systemVersions`
- Read-only

Request (`ListSystemVersionsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxResults` | integer | no | range 1..1000 | The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output.<br>Default: `10` |
| `nextToken` | string | no | length 1..8192 | The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request. |
| `giVersion` | string | yes | length 1..30 | The software version of the Exadata Grid Infrastructure (GI). |
| `shape` | string | yes | length 1..255 | The Exadata hardware system model. |

Response (`ListSystemVersionsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string |  | The token to include in another request to get the next page of items. This value is `null` when there are no more items to return. |
| `systemVersions` | list<[SystemVersionSummary](shapes-2.md#systemversionsummary)> |  | The list of system versions. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListTagsForResource`

- Returns information about the tags applied to this resource.
- HTTP: `POST /` with `X-Amz-Target: Odb.ListTagsForResource`
- CLI: `aws odb list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `odb`)
- IAM actions: `odb:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-z0-9-_]{6,64}$` | The Amazon Resource Name (ARN) of the resource to list tags for. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `tags` | map<string, string> | length ..200 | The list of tags applied to the resource. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `RebootAutonomousDatabase`

- Reboots the specified Autonomous Database.
- HTTP: `POST /` with `X-Amz-Target: Odb.RebootAutonomousDatabase`
- CLI: `aws odb reboot-autonomous-database`
- boto3: `reboot_autonomous_database` (client `odb`)
- IAM actions: `odb:RebootAutonomousDatabase`

Request (`RebootAutonomousDatabaseInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `autonomousDatabaseId` | string | yes | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier of the Autonomous Database to reboot. |
| `isOnlineReboot` | boolean | no |  | Specifies whether to perform an online reboot of the Autonomous Database without interrupting active connections. |

Response (`RebootAutonomousDatabaseOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `autonomousDatabaseId` | string |  | The unique identifier of the Autonomous Database that was rebooted. |
| `displayName` | string |  | The user-friendly name of the Autonomous Database. |
| `status` | [AutonomousDatabaseResourceStatus](shapes-1.md#autonomousdatabaseresourcestatus) |  | The current status of the Autonomous Database after the reboot operation. |
| `statusReason` | string |  | Additional information about the status of the Autonomous Database after the reboot operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `RebootDbNode`

- Reboots the specified DB node in a VM cluster.
- HTTP: `POST /` with `X-Amz-Target: Odb.RebootDbNode`
- CLI: `aws odb reboot-db-node`
- boto3: `reboot_db_node` (client `odb`)
- IAM actions: `odb:RebootDbNode`

Request (`RebootDbNodeInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cloudVmClusterId` | string | no | length 6..64; pattern `^[a-zA-Z0-9_~.-]+$` | The unique identifier of the VM cluster that contains the DB node to reboot. You must specify either this parameter or `exadbVmClusterId`. |
| `exadbVmClusterId` | string | no | length 6..64; pattern `^[a-zA-Z0-9_~.-]+$` | The unique identifier of the Exascale VM cluster that contains the DB node to reboot. You must specify either this parameter or `cloudVmClusterId`. |
| `dbNodeId` | string | yes | length 6..64; pattern `^[a-zA-Z0-9_~.-]+$` | The unique identifier of the DB node to reboot. |

Response (`RebootDbNodeOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `dbNodeId` | string |  | The unique identifier of the DB node that was rebooted. |
| `status` | [DbNodeResourceStatus](shapes-1.md#dbnoderesourcestatus) |  | The current status of the DB node after the reboot operation. |
| `statusReason` | string |  | Additional information about the status of the DB node after the reboot operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `RestoreAutonomousDatabase`

- Restores the specified Autonomous Database to a point in time.
- HTTP: `POST /` with `X-Amz-Target: Odb.RestoreAutonomousDatabase`
- CLI: `aws odb restore-autonomous-database`
- boto3: `restore_autonomous_database` (client `odb`)
- IAM actions: `odb:RestoreAutonomousDatabase`

Request (`RestoreAutonomousDatabaseInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `autonomousDatabaseId` | string | yes | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier of the Autonomous Database to restore. |
| `timestamp` | timestamp | yes |  | The date and time to which to restore the Autonomous Database. |

Response (`RestoreAutonomousDatabaseOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `autonomousDatabaseId` | string |  | The unique identifier of the Autonomous Database that was restored. |
| `displayName` | string |  | The user-friendly name of the Autonomous Database. |
| `status` | [AutonomousDatabaseResourceStatus](shapes-1.md#autonomousdatabaseresourcestatus) |  | The current status of the Autonomous Database after the restore operation. |
| `statusReason` | string |  | Additional information about the status of the Autonomous Database after the restore operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ShrinkAutonomousDatabase`

- Shrinks the storage of the specified Autonomous Database to reclaim unused space.
- HTTP: `POST /` with `X-Amz-Target: Odb.ShrinkAutonomousDatabase`
- CLI: `aws odb shrink-autonomous-database`
- boto3: `shrink_autonomous_database` (client `odb`)
- IAM actions: `odb:ShrinkAutonomousDatabase`

Request (`ShrinkAutonomousDatabaseInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `autonomousDatabaseId` | string | yes | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier of the Autonomous Database to shrink. |

Response (`ShrinkAutonomousDatabaseOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `autonomousDatabaseId` | string |  | The unique identifier of the Autonomous Database that was shrunk. |
| `displayName` | string |  | The user-friendly name of the Autonomous Database. |
| `status` | [AutonomousDatabaseResourceStatus](shapes-1.md#autonomousdatabaseresourcestatus) |  | The current status of the Autonomous Database after the shrink operation. |
| `statusReason` | string |  | Additional information about the status of the Autonomous Database after the shrink operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `StartAutonomousDatabase`

- Starts the specified Autonomous Database.
- HTTP: `POST /` with `X-Amz-Target: Odb.StartAutonomousDatabase`
- CLI: `aws odb start-autonomous-database`
- boto3: `start_autonomous_database` (client `odb`)
- IAM actions: `odb:StartAutonomousDatabase`

Request (`StartAutonomousDatabaseInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `autonomousDatabaseId` | string | yes | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier of the Autonomous Database to start. |

Response (`StartAutonomousDatabaseOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `autonomousDatabaseId` | string |  | The unique identifier of the Autonomous Database that was started. |
| `displayName` | string |  | The user-friendly name of the Autonomous Database. |
| `status` | [AutonomousDatabaseResourceStatus](shapes-1.md#autonomousdatabaseresourcestatus) |  | The current status of the Autonomous Database after the start operation. |
| `statusReason` | string |  | Additional information about the status of the Autonomous Database after the start operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `StartAutonomousDatabaseRefresh`

- Starts a refresh of the specified refreshable clone Autonomous Database with data from its source database. The refresh runs asynchronously. To track its progress, check the `refreshableStatus` of the Autonomous Database.
- HTTP: `POST /` with `X-Amz-Target: Odb.StartAutonomousDatabaseRefresh`
- CLI: `aws odb start-autonomous-database-refresh`
- boto3: `start_autonomous_database_refresh` (client `odb`)
- IAM actions: not listed in the Service Authorization Reference

Request (`StartAutonomousDatabaseRefreshInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `autonomousDatabaseId` | string | yes | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier of the refreshable clone Autonomous Database to refresh. |
| `timeOfRefreshCutoff` | timestamp | no |  | The date and time up to which the refreshable clone Autonomous Database is refreshed from its source database. Data committed on the source database after this time isn't applied to the refreshable clone. The time must be at least 1 minute and at most 7 days in the past, and later than the clone's last refresh point. |

Response (`StartAutonomousDatabaseRefreshOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `autonomousDatabaseId` | string |  | The unique identifier of the refreshable clone Autonomous Database that is being refreshed. |
| `displayName` | string |  | The user-friendly name of the Autonomous Database. |
| `status` | [AutonomousDatabaseResourceStatus](shapes-1.md#autonomousdatabaseresourcestatus) |  | The current status of the Autonomous Database. |
| `statusReason` | string |  | Additional information about the current status of the Autonomous Database. |
| `refreshableStatus` | [RefreshableStatus](shapes-1.md#refreshablestatus) |  | The refresh status of the refreshable clone Autonomous Database. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `StartDbNode`

- Starts the specified DB node in a VM cluster.
- HTTP: `POST /` with `X-Amz-Target: Odb.StartDbNode`
- CLI: `aws odb start-db-node`
- boto3: `start_db_node` (client `odb`)
- IAM actions: `odb:StartDbNode`

Request (`StartDbNodeInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cloudVmClusterId` | string | no | length 6..64; pattern `^[a-zA-Z0-9_~.-]+$` | The unique identifier of the VM cluster that contains the DB node to start. You must specify either this parameter or `exadbVmClusterId`. |
| `exadbVmClusterId` | string | no | length 6..64; pattern `^[a-zA-Z0-9_~.-]+$` | The unique identifier of the Exascale VM cluster that contains the DB node to start. You must specify either this parameter or `cloudVmClusterId`. |
| `dbNodeId` | string | yes | length 6..64; pattern `^[a-zA-Z0-9_~.-]+$` | The unique identifier of the DB node to start. |

Response (`StartDbNodeOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `dbNodeId` | string |  | The unique identifier of the DB node that was started. |
| `status` | [DbNodeResourceStatus](shapes-1.md#dbnoderesourcestatus) |  | The current status of the DB node after the start operation. |
| `statusReason` | string |  | Additional information about the status of the DB node after the start operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `StopAutonomousDatabase`

- Stops the specified Autonomous Database.
- HTTP: `POST /` with `X-Amz-Target: Odb.StopAutonomousDatabase`
- CLI: `aws odb stop-autonomous-database`
- boto3: `stop_autonomous_database` (client `odb`)
- IAM actions: `odb:StopAutonomousDatabase`

Request (`StopAutonomousDatabaseInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `autonomousDatabaseId` | string | yes | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier of the Autonomous Database to stop. |

Response (`StopAutonomousDatabaseOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `autonomousDatabaseId` | string |  | The unique identifier of the Autonomous Database that was stopped. |
| `displayName` | string |  | The user-friendly name of the Autonomous Database. |
| `status` | [AutonomousDatabaseResourceStatus](shapes-1.md#autonomousdatabaseresourcestatus) |  | The current status of the Autonomous Database after the stop operation. |
| `statusReason` | string |  | Additional information about the status of the Autonomous Database after the stop operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `StopDbNode`

- Stops the specified DB node in a VM cluster.
- HTTP: `POST /` with `X-Amz-Target: Odb.StopDbNode`
- CLI: `aws odb stop-db-node`
- boto3: `stop_db_node` (client `odb`)
- IAM actions: `odb:StopDbNode`

Request (`StopDbNodeInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cloudVmClusterId` | string | no | length 6..64; pattern `^[a-zA-Z0-9_~.-]+$` | The unique identifier of the VM cluster that contains the DB node to stop. You must specify either this parameter or `exadbVmClusterId`. |
| `exadbVmClusterId` | string | no | length 6..64; pattern `^[a-zA-Z0-9_~.-]+$` | The unique identifier of the Exascale VM cluster that contains the DB node to stop. You must specify either this parameter or `cloudVmClusterId`. |
| `dbNodeId` | string | yes | length 6..64; pattern `^[a-zA-Z0-9_~.-]+$` | The unique identifier of the DB node to stop. |

Response (`StopDbNodeOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `dbNodeId` | string |  | The unique identifier of the DB node that was stopped. |
| `status` | [DbNodeResourceStatus](shapes-1.md#dbnoderesourcestatus) |  | The current status of the DB node after the stop operation. |
| `statusReason` | string |  | Additional information about the status of the DB node after the stop operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `SwitchoverAutonomousDatabase`

- Performs a switchover of the specified Autonomous Database to a standby peer database.
- HTTP: `POST /` with `X-Amz-Target: Odb.SwitchoverAutonomousDatabase`
- CLI: `aws odb switchover-autonomous-database`
- boto3: `switchover_autonomous_database` (client `odb`)
- IAM actions: `odb:SwitchoverAutonomousDatabase`

Request (`SwitchoverAutonomousDatabaseInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `autonomousDatabaseId` | string | yes | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier of the Autonomous Database to switch over. |
| `peerDbArn` | string | no | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-z0-9-_]{6,64}$` | The Amazon Resource Name (ARN) of the peer Autonomous Database to switch over to. |

Response (`SwitchoverAutonomousDatabaseOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `autonomousDatabaseId` | string |  | The unique identifier of the Autonomous Database that was switched over. |
| `displayName` | string |  | The user-friendly name of the Autonomous Database. |
| `status` | [AutonomousDatabaseResourceStatus](shapes-1.md#autonomousdatabaseresourcestatus) |  | The current status of the Autonomous Database after the switchover operation. |
| `statusReason` | string |  | Additional information about the status of the Autonomous Database after the switchover operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `TagResource`

- Applies tags to the specified resource.
- HTTP: `POST /` with `X-Amz-Target: Odb.TagResource`
- CLI: `aws odb tag-resource`
- boto3: `tag_resource` (client `odb`)
- IAM actions: `odb:TagResource`
- Idempotent

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-z0-9-_]{6,64}$` | The Amazon Resource Name (ARN) of the resource to apply tags to. |
| `tags` | map<string, string> | yes | length 1..200 | The list of tags to apply to the resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception)

### `UntagResource`

- Removes tags from the specified resource.
- HTTP: `POST /` with `X-Amz-Target: Odb.UntagResource`
- CLI: `aws odb untag-resource`
- boto3: `untag_resource` (client `odb`)
- IAM actions: `odb:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 20..2048; pattern `^arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-z0-9-_]{6,64}$` | The Amazon Resource Name (ARN) of the resource to remove tags from. |
| `tagKeys` | list<string> | yes | length 1..200 | The names (keys) of the tags to remove from the resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateAutonomousDatabase`

- Updates the properties of an Autonomous Database.
- HTTP: `POST /` with `X-Amz-Target: Odb.UpdateAutonomousDatabase`
- CLI: `aws odb update-autonomous-database`
- boto3: `update_autonomous_database` (client `odb`)
- IAM actions: `odb:UpdateAutonomousDatabase`

Request (`UpdateAutonomousDatabaseInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `autonomousDatabaseId` | string | yes | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier of the Autonomous Database to update. |
| `adminPassword` | string | no | length 12..30; sensitive | The new password for the `ADMIN` user of the Autonomous Database. |
| `computeCount` | double | no | range 0.1..512 | The compute capacity, in number of ECPUs or OCPUs, to assign to the Autonomous Database. |
| `cpuCoreCount` | integer | no | range 1..128 | The number of CPU cores to allocate to the Autonomous Database. |
| `dataStorageSizeInTBs` | integer | no | range 1..384 | The size, in terabytes (TB), of the data volume to allocate for the Autonomous Database. |
| `dataStorageSizeInGBs` | integer | no | range 20..393216 | The size, in gigabytes (GB), of the data volume to allocate for the Autonomous Database. |
| `displayName` | string | no | length 1..255; pattern `^[a-zA-Z_](?!.*--)[a-zA-Z0-9_-]*$` | The new user-friendly name for the Autonomous Database. |
| `dbName` | string | no | length 1..30 | The new name of the Autonomous Database. |
| `dbVersion` | string | no | length 1..255 | The Oracle Database software version to use for the Autonomous Database. |
| `dbWorkload` | [DbWorkload](shapes-1.md#dbworkload) | no |  | The intended use of the Autonomous Database, such as transaction processing, data warehouse, JSON database, or APEX. |
| `dbToolsDetails` | list<[DatabaseTool](shapes-1.md#databasetool)> | no |  | The list of database management tools to enable for the Autonomous Database. |
| `databaseEdition` | [DatabaseEdition](shapes-1.md#databaseedition) | no |  | The Oracle Database edition to apply to the Autonomous Database. |
| `licenseModel` | [LicenseModel](shapes-1.md#licensemodel) | no |  | The Oracle license model to apply to the Autonomous Database. |
| `isAutoScalingEnabled` | boolean | no |  | Specifies whether to enable automatic scaling of the compute resources for the Autonomous Database. |
| `isAutoScalingForStorageEnabled` | boolean | no |  | Specifies whether to enable automatic scaling of the storage for the Autonomous Database. |
| `isBackupRetentionLocked` | boolean | no |  | Specifies whether to lock the backup retention period of the Autonomous Database to prevent it from being shortened. |
| `isLocalDataGuardEnabled` | boolean | no |  | Specifies whether to enable local Oracle Data Guard for the Autonomous Database. |
| `isMtlsConnectionRequired` | boolean | no |  | Specifies whether mutual TLS (mTLS) authentication is required to connect to the Autonomous Database. |
| `isRefreshableClone` | boolean | no |  | Specifies whether the Autonomous Database is a refreshable clone. |
| `isDisconnectPeer` | boolean | no |  | Specifies whether to disconnect the Autonomous Database from its peer database. |
| `backupRetentionPeriodInDays` | integer | no | range 1..60 | The retention period, in days, for automatic backups of the Autonomous Database. |
| `byolComputeCountLimit` | double | no | range 2.. | The maximum number of compute resources that you can allocate to the Autonomous Database under the bring-your-own-license (BYOL) model. |
| `localAdgAutoFailoverMaxDataLossLimit` | integer | no | range 0..3600 | The maximum data loss limit, in seconds, for automatic failover to the local Oracle Data Guard standby database. |
| `autonomousMaintenanceScheduleType` | [AutonomousMaintenanceScheduleType](shapes-1.md#autonomousmaintenancescheduletype) | no |  | The maintenance schedule type for the Autonomous Database. |
| `customerContactsToSendToOCI` | list<[CustomerContact](shapes-1.md#customercontact)> | no |  | The list of customer contacts to receive operational notifications from OCI for the Autonomous Database. |
| `scheduledOperations` | list<[ScheduledOperationDetails](shapes-2.md#scheduledoperationdetails)> | no |  | The list of scheduled start and stop times for the Autonomous Database. |
| `longTermBackupSchedule` | [LongTermBackupSchedule](shapes-1.md#longtermbackupschedule) | no |  | The long-term backup schedule for the Autonomous Database. |
| `openMode` | [OpenMode](shapes-1.md#openmode) | no |  | The mode in which to open the Autonomous Database, either read-only or read/write. |
| `permissionLevel` | [PermissionLevel](shapes-1.md#permissionlevel) | no |  | The permission level of the Autonomous Database. |
| `refreshableMode` | [RefreshableMode](shapes-1.md#refreshablemode) | no |  | The refresh mode of the refreshable clone Autonomous Database. |
| `privateEndpointIp` | string | no |  | The private endpoint IP address for the Autonomous Database. |
| `privateEndpointLabel` | string | no |  | The private endpoint label for the Autonomous Database. |
| `peerDbId` | string | no | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier of the peer Autonomous Database. |
| `resourcePoolLeaderId` | string | no | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier of the resource pool leader Autonomous Database. |
| `resourcePoolSummary` | [ResourcePoolSummary](shapes-1.md#resourcepoolsummary) | no |  | The configuration of the resource pool for the Autonomous Database. |
| `standbyAllowlistedIpsSource` | [StandbyAllowlistedIpsSource](shapes-2.md#standbyallowlistedipssource) | no |  | The source of the allowlisted IP addresses for the standby Autonomous Database. |
| `standbyAllowlistedIps` | list<string> | no | length 1..1024 | The list of IP addresses that are allowed to access the standby Autonomous Database. |
| `allowlistedIps` | list<string> | no | length 1..1024 | The list of IP addresses that are allowed to access the Autonomous Database. |
| `autoRefreshFrequencyInSeconds` | integer | no | range 3600..604800 | The frequency, in seconds, at which the refreshable clone Autonomous Database is automatically refreshed. |
| `autoRefreshPointLagInSeconds` | integer | no | range 0..604800 | The time lag, in seconds, between the refreshable clone and its source Autonomous Database. |
| `timeOfAutoRefreshStart` | timestamp | no |  | The date and time at which the automatic refresh of the refreshable clone Autonomous Database starts. |
| `encryptionKeyProvider` | [EncryptionKeyProviderInput](shapes-1.md#encryptionkeyproviderinput) | no |  | The provider of the encryption key to use for the Autonomous Database. |
| `encryptionKeyConfiguration` | [EncryptionKeyConfigurationInput](shapes-1.md#encryptionkeyconfigurationinput) | no |  | The configuration of the encryption key to use for the Autonomous Database. |
| `adminPasswordSource` | [AdminPasswordSource](shapes-1.md#adminpasswordsource) | no |  | The source of the admin password for the Autonomous Database. When set to `CUSTOMER_MANAGED_AWS_SECRET`, the admin password is retrieved from an Amazon Web Services Secrets Manager secret. |
| `adminPasswordSourceConfiguration` | [AdminPasswordSourceConfigurationInput](shapes-1.md#adminpasswordsourceconfigurationinput) | no |  | The configuration of the admin password source for the Autonomous Database. |

Response (`UpdateAutonomousDatabaseOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `autonomousDatabaseId` | string |  | The unique identifier of the Autonomous Database that was updated. |
| `displayName` | string |  | The user-friendly name of the Autonomous Database that was updated. |
| `status` | [AutonomousDatabaseResourceStatus](shapes-1.md#autonomousdatabaseresourcestatus) |  | The current status of the Autonomous Database. |
| `statusReason` | string |  | Additional information about the current status of the Autonomous Database, if applicable. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateAutonomousDatabaseBackup`

- Updates the properties of an Autonomous Database backup.
- HTTP: `POST /` with `X-Amz-Target: Odb.UpdateAutonomousDatabaseBackup`
- CLI: `aws odb update-autonomous-database-backup`
- boto3: `update_autonomous_database_backup` (client `odb`)
- IAM actions: `odb:UpdateAutonomousDatabaseBackup`

Request (`UpdateAutonomousDatabaseBackupInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `autonomousDatabaseBackupId` | string | yes | length 6..64; pattern `^[a-zA-Z0-9_~.-]+$` | The unique identifier of the Autonomous Database backup to update. |
| `retentionPeriodInDays` | integer | no | range 90..3650 | The retention period, in days, for the Autonomous Database backup. |

Response (`UpdateAutonomousDatabaseBackupOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `displayName` | string |  | The user-friendly name of the Autonomous Database backup. |
| `status` | [ResourceStatus](shapes-1.md#resourcestatus) |  | The current status of the Autonomous Database backup. |
| `statusReason` | string |  | Additional information about the current status of the Autonomous Database backup, if applicable. |
| `autonomousDatabaseBackupId` | string |  | The unique identifier of the Autonomous Database backup that was updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateCloudAutonomousVmCluster`

- Updates the properties of the specified Autonomous VM cluster.
- HTTP: `POST /` with `X-Amz-Target: Odb.UpdateCloudAutonomousVmCluster`
- CLI: `aws odb update-cloud-autonomous-vm-cluster`
- boto3: `update_cloud_autonomous_vm_cluster` (client `odb`)
- IAM actions: `odb:UpdateCloudAutonomousVmCluster`
- Idempotent

Request (`UpdateCloudAutonomousVmClusterInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cloudAutonomousVmClusterId` | string | yes | length 6..64; pattern `^[a-zA-Z0-9_~.-]+$` | The unique identifier of the Autonomous VM cluster to update. |
| `autonomousDataStorageSizeInTBs` | double | no | range 0.. | The data storage size to allocate for Autonomous Databases in the Autonomous VM cluster, in terabytes (TB). |
| `cpuCoreCountPerNode` | integer | no | range 0.. | The number of CPU cores to enable per node in the Autonomous VM cluster. If you don't specify a value, the existing number of CPU cores per node is retained. |
| `description` | string | no | length 1..400 | A user-provided description of the Autonomous VM cluster. |
| `displayName` | string | no | length 1..255; pattern `^[a-zA-Z_](?!.*--)[a-zA-Z0-9_-]*$` | A new user-friendly name for the Autonomous VM cluster. |
| `licenseModel` | [LicenseModel](shapes-1.md#licensemodel) | no |  | The Oracle license model to apply to the Autonomous VM cluster. |
| `maintenanceWindow` | [MaintenanceWindow](shapes-1.md#maintenancewindow) | no |  | The scheduling details for the maintenance window. Patching and system updates take place during the maintenance window. |
| `totalContainerDatabases` | integer | no | range 0.. | The total number of Autonomous Container Databases that can be created in the Autonomous VM cluster. |

Response (`UpdateCloudAutonomousVmClusterOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `displayName` | string |  | The user-friendly name of the updated Autonomous VM cluster. |
| `status` | [ResourceStatus](shapes-1.md#resourcestatus) |  | The current status of the Autonomous VM cluster. |
| `statusReason` | string |  | Additional information about the current status of the Autonomous VM cluster, if applicable. |
| `cloudAutonomousVmClusterId` | string |  | The unique identifier of the updated Autonomous VM cluster. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateCloudExadataInfrastructure`

- Updates the properties of an Exadata infrastructure resource.
- HTTP: `POST /` with `X-Amz-Target: Odb.UpdateCloudExadataInfrastructure`
- CLI: `aws odb update-cloud-exadata-infrastructure`
- boto3: `update_cloud_exadata_infrastructure` (client `odb`)
- IAM actions: `odb:UpdateCloudExadataInfrastructure`

Request (`UpdateCloudExadataInfrastructureInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cloudExadataInfrastructureId` | string | yes | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier of the Exadata infrastructure to update. |
| `displayName` | string | no | length 1..255; pattern `^[a-zA-Z_](?!.*--)[a-zA-Z0-9_-]*$` | A new user-friendly name for the Exadata infrastructure. |
| `computeCount` | integer | no |  | The number of database servers for the Exadata infrastructure. |
| `maintenanceWindow` | [MaintenanceWindow](shapes-1.md#maintenancewindow) | no |  | The maintenance window configuration for the Exadata Cloud infrastructure.<br>This allows you to define when maintenance operations such as patching and updates can be performed on the infrastructure. |
| `storageCount` | integer | no |  | The number of storage servers to activate for the Exadata infrastructure. |

Response (`UpdateCloudExadataInfrastructureOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `displayName` | string |  | The user-friendly name of the updated Exadata infrastructure. |
| `status` | [ResourceStatus](shapes-1.md#resourcestatus) |  | The current status of the Exadata infrastructure after the update operation. |
| `statusReason` | string |  | Additional information about the status of the Exadata infrastructure after the update operation. |
| `cloudExadataInfrastructureId` | string |  | The unique identifier of the updated Exadata infrastructure. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateCloudExadataInfrastructureStorageCapacity`

- Adds storage capacity to the specified Exadata infrastructure.
- HTTP: `POST /` with `X-Amz-Target: Odb.UpdateCloudExadataInfrastructureStorageCapacity`
- CLI: `aws odb update-cloud-exadata-infrastructure-storage-capacity`
- boto3: `update_cloud_exadata_infrastructure_storage_capacity` (client `odb`)
- IAM actions: `odb:UpdateCloudExadataInfrastructureStorageCapacity`

Request (`UpdateCloudExadataInfrastructureStorageCapacityInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cloudExadataInfrastructureId` | string | yes | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier or Amazon Resource Name (ARN) of the Exadata infrastructure to update. |

Response (`UpdateCloudExadataInfrastructureStorageCapacityOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `displayName` | string |  | The user-friendly name of the updated Exadata infrastructure. |
| `status` | [ResourceStatus](shapes-1.md#resourcestatus) |  | The current status of the Exadata infrastructure. |
| `statusReason` | string |  | Additional information about the current status of the Exadata infrastructure, if applicable. |
| `cloudExadataInfrastructureId` | string |  | The unique identifier of the updated Exadata infrastructure. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateCloudVmCluster`

- Updates the properties of the specified VM cluster.
- HTTP: `POST /` with `X-Amz-Target: Odb.UpdateCloudVmCluster`
- CLI: `aws odb update-cloud-vm-cluster`
- boto3: `update_cloud_vm_cluster` (client `odb`)
- IAM actions: `odb:UpdateCloudVmCluster`

Request (`UpdateCloudVmClusterInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cloudVmClusterId` | string | yes | length 6..64; pattern `^[a-zA-Z0-9_~.-]+$` | The unique identifier of the VM cluster to update. |
| `cpuCoreCount` | integer | no | range 0.. | The number of CPU cores to enable on the VM cluster. If you don't specify a value, the existing number of CPU cores is retained. |
| `dataCollectionOptions` | [DataCollectionOptions](shapes-1.md#datacollectionoptions) | no |  | The set of preferences for the diagnostic collection options for the VM cluster. |
| `dataStorageSizeInTBs` | double | no | range 0.. | The size of the data disk group, in terabytes (TB), to allocate for the VM cluster. |
| `dbNodeStorageSizeInGBs` | integer | no | range 0.. | The amount of local node storage, in gigabytes (GB), to allocate for the VM cluster. |
| `displayName` | string | no | length 1..255; pattern `^[a-zA-Z_](?!.*--)[a-zA-Z0-9_-]*$` | A new user-friendly name for the VM cluster. |
| `sshPublicKeys` | list<string> | no | length 1..1024 | The public key portion of one or more key pairs used for SSH access to the VM cluster. |
| `licenseModel` | [LicenseModel](shapes-1.md#licensemodel) | no |  | The Oracle license model to apply to the VM cluster. |
| `memorySizeInGBs` | integer | no | range 0.. | The amount of memory, in gigabytes (GB), to allocate for the VM cluster. |
| `storageSizeInGBs` | integer | no | range 0.. | The amount of local node storage, in gigabytes (GB), to allocate to the VM cluster. |

Response (`UpdateCloudVmClusterOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `displayName` | string |  | The user-friendly name of the updated VM cluster. |
| `status` | [ResourceStatus](shapes-1.md#resourcestatus) |  | The current status of the VM cluster. |
| `statusReason` | string |  | Additional information about the current status of the VM cluster, if applicable. |
| `cloudVmClusterId` | string |  | The unique identifier of the updated VM cluster. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateExadbVmCluster`

- Updates the specified Exascale VM cluster.
- HTTP: `POST /` with `X-Amz-Target: Odb.UpdateExadbVmCluster`
- CLI: `aws odb update-exadb-vm-cluster`
- boto3: `update_exadb_vm_cluster` (client `odb`)
- IAM actions: `odb:UpdateExadbVmCluster`

Request (`UpdateExadbVmClusterInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `exadbVmClusterId` | string | yes | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier of the Exascale VM cluster to update. |
| `dataCollectionOptions` | [DataCollectionOptions](shapes-1.md#datacollectionoptions) | no |  | The set of preferences for the various diagnostic collection options for the Exascale VM cluster. |
| `displayName` | string | no | length 1..255; pattern `^[a-zA-Z_](?!.*--)[a-zA-Z0-9_-]*$` | A new user-friendly name for the Exascale VM cluster. |
| `enabledEcpuCount` | integer | no | range 0.. | The number of ECPUs to enable for the Exascale VM cluster. |
| `gridImageId` | string | no | length 1..255 | The Grid Infrastructure software image ID for the Exascale VM cluster. |
| `licenseModel` | [LicenseModel](shapes-1.md#licensemodel) | no |  | The Oracle license model to apply to the Exascale VM cluster. |
| `sshPublicKeys` | list<string> | no | length 1..1024 | The public key portion of one or more key pairs used for SSH access to the Exascale VM cluster. |
| `systemVersion` | string | no | length 1..255 | The version of the operating system of the image for the Exascale VM cluster. |
| `totalEcpuCount` | integer | no | range 2.. | The total number of ECPUs for the Exascale VM cluster. |
| `updateAction` | [UpdateAction](shapes-2.md#updateaction) | no |  | The update action to perform on the Exascale VM cluster. |
| `vmFileSystemStorageTotalSizeInGBs` | integer | no | range 0.. | The total amount of file system storage, in gigabytes (GB), for the Exascale VM cluster. |

Response (`UpdateExadbVmClusterOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `displayName` | string |  | The user-friendly name for the Exascale VM cluster. |
| `status` | [ResourceStatus](shapes-1.md#resourcestatus) |  | The current status of the Exascale VM cluster. |
| `statusReason` | string |  | Additional information about the status of the Exascale VM cluster. |
| `exadbVmClusterId` | string |  | The unique identifier of the Exascale VM cluster. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateExascaleCloudExadataInfrastructure`

- Configures or updates the Exascale storage on an Exadata infrastructure. After you configure Exascale storage, you can create Exascale storage vaults on the infrastructure and VM clusters that use Exascale storage.
- HTTP: `POST /` with `X-Amz-Target: Odb.UpdateExascaleCloudExadataInfrastructure`
- CLI: `aws odb update-exascale-cloud-exadata-infrastructure`
- boto3: `update_exascale_cloud_exadata_infrastructure` (client `odb`)
- IAM actions: `odb:UpdateExascaleCloudExadataInfrastructure`

Request (`UpdateExascaleCloudExadataInfrastructureInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cloudExadataInfrastructureId` | string | yes | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier or Amazon Resource Name (ARN) of the Exadata infrastructure to update. |
| `totalStorageSizeInGBs` | integer | yes |  | The total amount of Exascale storage, in gigabytes (GB), to configure on the Exadata infrastructure. |
| `totalVmStorageSizeInGBs` | integer | no |  | The total amount of Exascale storage, in gigabytes (GB), to allocate for VM storage on the Exadata infrastructure. VM clusters that store their VM file systems or VM backups in Exascale storage use this capacity. |

Response (`UpdateExascaleCloudExadataInfrastructureOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `displayName` | string |  | The user-friendly name of the updated Exadata infrastructure. |
| `status` | [ResourceStatus](shapes-1.md#resourcestatus) |  | The current status of the Exadata infrastructure after the update operation. |
| `statusReason` | string |  | Additional information about the status of the Exadata infrastructure after the update operation. |
| `cloudExadataInfrastructureId` | string |  | The unique identifier of the updated Exadata infrastructure. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateExascaleDbStorageVault`

- Updates the specified Exascale storage vault.
- HTTP: `POST /` with `X-Amz-Target: Odb.UpdateExascaleDbStorageVault`
- CLI: `aws odb update-exascale-db-storage-vault`
- boto3: `update_exascale_db_storage_vault` (client `odb`)
- IAM actions: `odb:UpdateExascaleDbStorageVault`

Request (`UpdateExascaleDbStorageVaultInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `exascaleDbStorageVaultId` | string | yes | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier of the Exascale storage vault to update. |
| `additionalFlashCacheInPercent` | integer | no | range 0.. | The additional flash cache percentage for the Exascale storage vault. |
| `autoscaleLimitInGBs` | integer | no | range 0.. | The autoscale limit in gigabytes (GB) for the Exascale storage vault. |
| `description` | string | no | length 1..400 | A new description for the Exascale storage vault. |
| `displayName` | string | no | length 1..255; pattern `^[a-zA-Z_](?!.*--)[a-zA-Z0-9_-]*$` | A new user-friendly name for the Exascale storage vault. |
| `highCapacityDatabaseStorageTotalSizeInGBs` | integer | no | range 0.. | The total size of the high-capacity database storage, in gigabytes (GB), for the Exascale storage vault. |
| `isAutoscaleEnabled` | boolean | no |  | Specifies whether autoscaling is enabled for the Exascale storage vault. |

Response (`UpdateExascaleDbStorageVaultOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `displayName` | string |  | The user-friendly name for the Exascale storage vault. |
| `status` | [ResourceStatus](shapes-1.md#resourcestatus) |  | The current status of the Exascale storage vault. |
| `statusReason` | string |  | Additional information about the status of the Exascale storage vault. |
| `exascaleDbStorageVaultId` | string |  | The unique identifier of the Exascale storage vault. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateOdbNetwork`

- Updates properties of a specified ODB network.
- HTTP: `POST /` with `X-Amz-Target: Odb.UpdateOdbNetwork`
- CLI: `aws odb update-odb-network`
- boto3: `update_odb_network` (client `odb`)
- IAM actions: `odb:UpdateOdbNetwork`

Request (`UpdateOdbNetworkInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `odbNetworkId` | string | yes | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The unique identifier of the ODB network to update. |
| `displayName` | string | no | length 1..255; pattern `^[a-zA-Z_](?!.*--)[a-zA-Z0-9_-]*$` | The new user-friendly name of the ODB network. |
| `peeredCidrsToBeAdded` | list<string> | no | length 1..1024 | The list of CIDR ranges from the peered VPC that allow access to the ODB network. |
| `peeredCidrsToBeRemoved` | list<string> | no | length 1..1024 | The list of CIDR ranges from the peered VPC to remove from the ODB network. |
| `s3Access` | [Access](shapes-1.md#access) | no |  | Specifies the updated configuration for Amazon S3 access from the ODB network. |
| `zeroEtlAccess` | [Access](shapes-1.md#access) | no |  | Specifies the updated configuration for Zero-ETL access from the ODB network. |
| `stsAccess` | [Access](shapes-1.md#access) | no |  | The Amazon Web Services Security Token Service (STS) access configuration for the ODB network. |
| `kmsAccess` | [Access](shapes-1.md#access) | no |  | The Amazon Web Services Key Management Service (KMS) access configuration for the ODB network. |
| `s3PolicyDocument` | string | no | length 3..20480 | Specifies the updated endpoint policy for Amazon S3 access from the ODB network. |
| `stsPolicyDocument` | string | no | length 3..20480 | The Amazon Web Services Security Token Service (STS) policy document that defines permissions for token service usage within the ODB network. |
| `kmsPolicyDocument` | string | no | length 3..20480 | The Amazon Web Services Key Management Service (KMS) policy document that defines permissions for key usage within the ODB network. |
| `crossRegionS3RestoreSourcesToEnable` | list<string> | no | length 1..1024 | The cross-Region Amazon S3 restore sources to enable for the ODB network. |
| `crossRegionS3RestoreSourcesToDisable` | list<string> | no | length 1..1024 | The cross-Region Amazon S3 restore sources to disable for the ODB network. |

Response (`UpdateOdbNetworkOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `displayName` | string |  | The user-friendly name of the ODB network. |
| `status` | [ResourceStatus](shapes-1.md#resourcestatus) |  | The current status of the ODB network. |
| `statusReason` | string |  | Additional information about the status of the ODB network. |
| `odbNetworkId` | string |  | The unique identifier of the ODB network. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateOdbPeeringConnection`

- Modifies the settings of an Oracle Database@Amazon Web Services peering connection. You can update the display name and add or remove CIDR blocks from the peering connection.
- HTTP: `POST /` with `X-Amz-Target: Odb.UpdateOdbPeeringConnection`
- CLI: `aws odb update-odb-peering-connection`
- boto3: `update_odb_peering_connection` (client `odb`)
- IAM actions: `odb:UpdateOdbPeeringConnection`

Request (`UpdateOdbPeeringConnectionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `odbPeeringConnectionId` | string | yes | length 6..2048; pattern `^(arn:(?:aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):[a-z0-9-]+:[a-z0-9-]*:[0-9]+:[a-z0-9-]+/[a-zA-Z0-9_~.-]{6,64}\|[a-zA-Z0-9_~.-]{6,64})$` | The identifier of the Oracle Database@Amazon Web Services peering connection to update. |
| `displayName` | string | no | length 1..255; pattern `^[a-zA-Z_](?!.*--)[a-zA-Z0-9_-]*$` | A new display name for the peering connection. |
| `peerNetworkCidrsToBeAdded` | list<string> | no |  | A list of CIDR blocks to add to the peering connection. These CIDR blocks define the IP address ranges that can communicate through the peering connection. The CIDR blocks must not overlap with existing CIDR blocks in the Oracle Database@Amazon Web Services network. |
| `peerNetworkCidrsToBeRemoved` | list<string> | no |  | A list of CIDR blocks to remove from the peering connection. The CIDR blocks must currently exist in the peering connection. |

Response (`UpdateOdbPeeringConnectionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `displayName` | string |  | The display name of the peering connection. |
| `status` | [ResourceStatus](shapes-1.md#resourcestatus) |  | The status of the peering connection update operation. |
| `statusReason` | string |  | Additional information about the status of the peering connection update operation. |
| `odbPeeringConnectionId` | string |  | The identifier of the Oracle Database@Amazon Web Services peering connection that was updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/odb/service/2024-08-20/odb-2024-08-20.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_odb.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/odb/2024-08-20/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/odb/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
