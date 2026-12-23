---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/dsql/service/2018-05-10/dsql-2018-05-10.json
---

# Amazon Aurora DSQL operations (dsql)

## Signature / Usage

Operations of `dsql` (sdkId `DSQL`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `CreateCluster`

- The CreateCluster API allows you to create both single-Region clusters and multi-Region clusters. Use the multiRegionProperties parameter to create a multi-Region cluster. A multi-Region cluster has either two peer Regions and a witness Region, or three peer Regions and no witness Region.<br>Note:<br>Creating multi-Region clusters requires additional IAM permissions beyond those needed for single-Region clusters, as detailed in the Required permissions section below.<br>Required permissions<br>dsql:CreateCluster<br>Required to create a cluster.<br>Resources: `arn:aws:dsql:region:account-id:cluster/*`<br>dsql:TagResource<br>Permission to add tags to a resource.<br>Resources: `arn:aws:dsql:region:account-id:cluster/*`<br>dsql:PutMultiRegionProperties<br>Permission to configure multi-Region properties for a cluster.<br>Resources: `arn:aws:dsql:region:account-id:cluster/*`<br>dsql:AddPeerCluster<br>When specifying `multiRegionProperties.clusters`, permission to add peer clusters.<br>Resources:<br>- Local cluster: `arn:aws:dsql:region:account-id:cluster/*`<br>- Each peer cluster: exact ARN of each specified peer cluster<br>dsql:UpdateClusterRecoveryConfiguration<br>With this permission, you can set the cluster's recovery period. You need this permission when you specify `recoveryPeriodInDays`.<br>Resources: `arn:aws:dsql:region:account-id:cluster/*`<br>dsql:CreateClusterFromSource<br>With this permission, you can create a cluster from a source cluster's data. You need this permission when you specify `source`.<br>Resources: exact ARN of the source cluster<br>dsql:PutWitnessRegion<br>When specifying `multiRegionProperties.witnessRegion`, permission to set a witness Region. This permission is checked both in the cluster Region and in the witness Region.<br>Resources: `arn:aws:dsql:region:account-id:cluster/*`<br>Condition Keys: `dsql:WitnessRegion` (matching the specified witness region)<br>Important:<br>- The witness Region specified in `multiRegionProperties.witnessRegion` cannot be the same as the cluster's Region.
- HTTP: `POST /cluster` (success 200)
- CLI: `aws dsql create-cluster`
- boto3: `create_cluster` (client `dsql`)
- IAM actions: `dsql:AddPeerCluster`, `dsql:CreateCluster`, `dsql:CreateClusterFromSource`, `dsql:DeleteClusterPolicy`, `dsql:PutClusterPolicy`, `dsql:PutMultiRegionProperties`, `dsql:PutWitnessRegion`, `dsql:TagResource`, `dsql:UpdateClusterRecoveryConfiguration`

Request (`CreateClusterInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `deletionProtectionEnabled` | boolean | body | no | model default `true` | If enabled, you can't delete your cluster. You must first disable this property before you can delete your cluster. |
| `kmsEncryptionKey` | string | body | no | length 1..2048; pattern `^[a-zA-Z0-9:/_-]+$` | The KMS key that encrypts and protects the data on your cluster. You can specify the ARN, ID, or alias of an existing key or have Amazon Web Services create a default key for you. |
| `tags` | map<string, string> | body | no | length 0..200 | A map of key and value pairs to use to tag your cluster. |
| `clientToken` | string | body | no | length 1..128; pattern `^[!-~]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Idempotency ensures that an API request completes only once. With an idempotent request, if the original request completes successfully, the subsequent retries with the same client token return the result from the original successful request and they have no additional effect.<br>If you don't specify a client token, the Amazon Web Services SDK automatically generates one. |
| `multiRegionProperties` | [MultiRegionProperties](shapes-1.md#multiregionproperties) | body | no |  | Specifies the multi-Region cluster configuration for the new cluster, such as the `multiRegionEnabled` setting, a witness Region, or a set of peer clusters. The members you provide depend on the cluster's topology. |
| `policy` | string | body | no | length 1..20480 | An optional resource-based policy document in JSON format that defines access permissions for the cluster. |
| `recoveryPeriodInDays` | integer | body | no | range 0..35 | The number of days that you can recover the cluster to an earlier point in time. To opt the cluster out of point-in-time recovery, specify 0.<br>If you don't specify `recoveryPeriodInDays` and you create a new cluster, it defaults to 0. If you create a cluster from a source and don't specify it, the new cluster copies the source cluster's recovery period, unless the new cluster is ephemeral.<br>You can't recover an ephemeral cluster to an earlier point in time. If you specify `ephemeral`, the recovery period is 0, even if you create the cluster from a source cluster that has a recovery period. If you specify `ephemeral` and a `recoveryPeriodInDays` greater than 0, the request fails. |
| `source` | [ClusterSource](shapes-1.md#clustersource) | body | no |  | The data to create the cluster from. To create a cluster from a source cluster's data at a point in time, specify `pointInTime`. If you omit this parameter, the cluster is created empty.<br>Creating a cluster from a source doesn't change the source cluster. The new cluster is `CREATING` until its data is restored. While it is, GetCluster returns its progress in `creationProgressPercent`.<br>To create an ephemeral copy of the source cluster, also specify `ephemeral` and `earlyAccess`.<br>To create a multi-Region cluster from a multi-Region source, call CreateCluster in each Region with that Region's source cluster and the same point in time, then peer the new clusters. If the Regions don't agree on the source, the clusters fail when they peer, and GetCluster returns the reason in `statusReason`. |
| `metricGroups` | list<[MetricGroupRequest](shapes-1.md#metricgrouprequest)> | body | no | length ..20 | The metric groups to enable for advanced monitoring on the cluster. Advanced monitoring collects detailed database metrics and logs to help you analyze and resolve performance issues. If you omit this parameter, no metric groups are enabled. |
| `bypassPolicyLockoutSafetyCheck` | boolean | body | no | model default `false` | An optional field that controls whether to bypass the lockout prevention check. When set to true, this parameter allows you to apply a policy that might lock you out of the cluster. Use with caution. |
| `ephemeral` | string | body | no | length 1..64; pattern `^P(?:\d+W\|(?:\d+D)?(?:T(?:\d+H)?(?:\d+M)?(?:\d+S)?)?)$` | The amount of time that the cluster exists before Aurora DSQL deletes it automatically, as an ISO 8601 duration such as `PT12H` or `P3D`. The maximum is 7 days (`P7D`). If you omit this parameter, the cluster isn't ephemeral.<br>If you specify `ephemeral`, you must also specify at least one feature in `earlyAccess`. You can't create an ephemeral multi-Region cluster, and you can't change how long an ephemeral cluster exists after you create it.<br>You can't recover an ephemeral cluster to an earlier point in time. Its recovery period is 0, even if you create it from a source cluster that has a recovery period. If you specify `ephemeral` and a `recoveryPeriodInDays` greater than 0, the request fails. |
| `earlyAccess` | list<string> | body | no | length ..32 | The early-access features to enable for the cluster. Each feature can appear only once. For example:<br>version-upgrades<br>Makes the cluster eligible for a major version upgrade. To upgrade the cluster, use the Aurora DSQL console.<br>preview-versions<br>You can create the cluster on a preview major version. You must specify the preview version in `versions`.<br>Both `version-upgrades` and `preview-versions` require an ephemeral cluster, so you must also specify `ephemeral`:<br>- To create an ephemeral cluster on a preview version, specify `ephemeral`, `preview-versions` in `earlyAccess`, and one preview version in `versions`.<br>- To create an ephemeral cluster from a source, specify `ephemeral` and `version-upgrades` in `earlyAccess`, and omit `versions`. You can't specify `preview-versions` together with `source`.<br>You can't add or remove early-access features after you create the cluster. |
| `versions` | list<[CreateClusterVersionEntry](shapes-1.md#createclusterversionentry)> | body | no |  | The major version to create the cluster on. Specify one version. If you omit this parameter, Aurora DSQL chooses the version.<br>To create a cluster on a preview version, such as `MVR.2026.1`, also specify `preview-versions` in `earlyAccess` and a duration in `ephemeral`.<br>You can't specify `versions` together with `source`. A cluster that you create from a source uses the source cluster's version. |

Response (`CreateClusterOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | body | pattern `^[a-z0-9]{26}$` | The ID of the created cluster. |
| `arn` | string | body | pattern `^arn:aws(-[^:]+)?:dsql:[a-z0-9-]{1,20}:[0-9]{12}:cluster/[a-z0-9]{26}$` | The ARN of the created cluster. |
| `status` | [ClusterStatus](shapes-1.md#clusterstatus) | body |  | The status of the created cluster. |
| `creationTime` | timestamp | body |  | The time when Aurora DSQL created the cluster. |
| `multiRegionProperties` | [MultiRegionProperties](shapes-1.md#multiregionproperties) | body |  | The multi-Region cluster configuration details that were set during cluster creation |
| `encryptionDetails` | [EncryptionDetails](shapes-1.md#encryptiondetails) | body |  | The encryption configuration for the cluster that was specified during the creation process, including the KMS key identifier and encryption state. |
| `deletionProtectionEnabled` | boolean | body |  | Whether deletion protection is enabled on this cluster. |
| `endpoint` | string | body | pattern `^[a-zA-Z0-9.-]+$` | The connection endpoint for the created cluster. |
| `recoveryDetails` | [RecoveryDetails](shapes-1.md#recoverydetails) | body |  | The point-in-time recovery settings of the created cluster. |
| `source` | [ClusterSourceDetails](shapes-1.md#clustersourcedetails) | body |  | The source cluster that you created the cluster from. Absent if you created an empty cluster. |
| `metricGroups` | list<[MetricGroupResponse](shapes-1.md#metricgroupresponse)> | body | length ..20 | The metric groups that you enabled for advanced monitoring on the created cluster. |
| `versions` | list<[VersionEntryResponse](shapes-1.md#versionentryresponse)> | body |  | The major versions of the created cluster, with the action and status of each. |
| `ephemeral` | [EphemeralDetails](shapes-1.md#ephemeraldetails) | body |  | When Aurora DSQL deletes the created cluster automatically. Absent if the cluster isn't ephemeral. |
| `earlyAccess` | list<string> | body | length ..32 | The early-access features that you requested for the created cluster. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `CreateCluster`, lines 437-445 of the model file, verbatim): Create Cluster

```json
          {
            "title": "Create Cluster",
            "input": {
              "deletionProtectionEnabled": false,
              "tags": {
                "MyKey": "MyValue"
              }
            }
          }
```

### `CreateStream`

- Creates a new change data capture (CDC) stream for an Aurora DSQL cluster. The stream captures database changes and delivers them to the specified target destination.<br>Required permissions<br>dsql:CreateStream<br>Permission to create a new stream.<br>Resources: `arn:aws:dsql:region:account-id:cluster/cluster-id`<br>iam:PassRole<br>Permission to pass the IAM role specified in the target definition to the Aurora DSQL service.<br>Resources: ARN of the IAM role specified in `targetDefinition.kinesis.roleArn`<br>kms:Decrypt<br>Required when the cluster uses a customer managed KMS key (CMK). Permission to decrypt data using the cluster's CMK.<br>Resources: ARN of the KMS key used by the cluster
- HTTP: `POST /stream/{clusterIdentifier}` (success 200)
- CLI: `aws dsql create-stream`
- boto3: `create_stream` (client `dsql`)
- IAM actions: `dsql:CreateStream`, `dsql:TagResource`, `iam:PassRole`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `kms:Decrypt`

Request (`CreateStreamInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterIdentifier` | string | uri | yes | pattern `^[a-z0-9]{26}$` | The ID of the cluster for which to create the stream. |
| `targetDefinition` | [TargetDefinition](shapes-1.md#targetdefinition) | body | yes |  | The target destination configuration for the stream. Contains Kinesis stream configuration including stream ARN and IAM role ARN. |
| `ordering` | [StreamOrdering](shapes-1.md#streamordering) | body | yes |  | The ordering mode for the stream. Determines how change events are ordered when delivered to the target. |
| `format` | [StreamFormat](shapes-1.md#streamformat) | body | yes |  | The format of the stream records. |
| `tags` | map<string, string> | body | no | length 0..200 | A map of key and value pairs to use to tag your stream. |
| `clientToken` | string | body | no | length 1..128; pattern `^[!-~]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Idempotency ensures that an API request completes only once. With an idempotent request, if the original request completes successfully, the subsequent retries with the same client token return the result from the original successful request and they have no additional effect.<br>If you don't specify a client token, the Amazon Web Services SDK automatically generates one. |

Response (`CreateStreamOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `clusterIdentifier` | string | body | pattern `^[a-z0-9]{26}$` | The ID of the cluster for the created stream. |
| `streamIdentifier` | string | body | pattern `^[a-z0-9]{26}$` | The ID of the created stream. |
| `arn` | string | body | pattern `^arn:aws(-[^:]+)?:dsql:[a-z0-9-]{1,20}:[0-9]{12}:cluster/[a-z0-9]{26}/stream/[a-z0-9]{26}$` | The ARN of the created stream. |
| `status` | [StreamStatus](shapes-1.md#streamstatus) | body |  | The status of the created stream. |
| `creationTime` | timestamp | body |  | The time when Aurora DSQL created the stream. |
| `ordering` | [StreamOrdering](shapes-1.md#streamordering) | body |  | The ordering mode of the created stream. |
| `format` | [StreamFormat](shapes-1.md#streamformat) | body |  | The format of the created stream records. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteCluster`

- Deletes a cluster in Amazon Aurora DSQL.
- HTTP: `DELETE /cluster/{identifier}` (success 200)
- CLI: `aws dsql delete-cluster`
- boto3: `delete_cluster` (client `dsql`)
- IAM actions: `dsql:DeleteCluster`
- Idempotent

Request (`DeleteClusterInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `identifier` | string | uri | yes | pattern `^[a-z0-9]{26}$` | The ID of the cluster to delete. |
| `clientToken` | string | query `client-token` | no | length 1..128; pattern `^[!-~]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Idempotency ensures that an API request completes only once. With an idempotent request, if the original request completes successfully. The subsequent retries with the same client token return the result from the original successful request and they have no additional effect.<br>If you don't specify a client token, the Amazon Web Services SDK automatically generates one. |

Response (`DeleteClusterOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | body | pattern `^[a-z0-9]{26}$` | The ID of the deleted cluster. |
| `arn` | string | body | pattern `^arn:aws(-[^:]+)?:dsql:[a-z0-9-]{1,20}:[0-9]{12}:cluster/[a-z0-9]{26}$` | The ARN of the deleted cluster. |
| `status` | [ClusterStatus](shapes-1.md#clusterstatus) | body |  | The status of the cluster. |
| `creationTime` | timestamp | body |  | The time of when the cluster was created. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `DeleteCluster`, lines 1251-1256 of the model file, verbatim): Delete Cluster

```json
          {
            "title": "Delete Cluster",
            "input": {
              "identifier": "kiqenqglxyl2snyvkvnj2c3s2e"
            }
          }
```

### `DeleteClusterPolicy`

- Deletes the resource-based policy attached to a cluster. This removes all access permissions defined by the policy, reverting to default access controls.
- HTTP: `DELETE /cluster/{identifier}/policy` (success 200)
- CLI: `aws dsql delete-cluster-policy`
- boto3: `delete_cluster_policy` (client `dsql`)
- IAM actions: `dsql:DeleteClusterPolicy`
- Idempotent

Request (`DeleteClusterPolicyInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `identifier` | string | uri | yes | pattern `^[a-z0-9]{26}$` |  |
| `expectedPolicyVersion` | string | query `expected-policy-version` | no |  | The expected version of the policy to delete. This parameter ensures that you're deleting the correct version of the policy and helps prevent accidental deletions. |
| `clientToken` | string | query `client-token` | no | length 1..128; pattern `^[!-~]+$` |  |

Response (`DeleteClusterPolicyOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyVersion` | string | body |  | The version of the policy that was deleted. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteStream`

- Deletes a stream from a cluster.
- HTTP: `DELETE /stream/{clusterIdentifier}/{streamIdentifier}` (success 200)
- CLI: `aws dsql delete-stream`
- boto3: `delete_stream` (client `dsql`)
- IAM actions: `dsql:DeleteStream`
- Idempotent

Request (`DeleteStreamInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterIdentifier` | string | uri | yes | pattern `^[a-z0-9]{26}$` | The ID of the cluster containing the stream to delete. |
| `streamIdentifier` | string | uri | yes | pattern `^[a-z0-9]{26}$` | The ID of the stream to delete. |
| `clientToken` | string | query `client-token` | no | length 1..128; pattern `^[!-~]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Idempotency ensures that an API request completes only once. With an idempotent request, if the original request completes successfully, the subsequent retries with the same client token return the result from the original successful request and they have no additional effect.<br>If you don't specify a client token, the Amazon Web Services SDK automatically generates one. |

Response (`DeleteStreamOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `clusterIdentifier` | string | body | pattern `^[a-z0-9]{26}$` | The ID of the cluster for the deleted stream. |
| `streamIdentifier` | string | body | pattern `^[a-z0-9]{26}$` | The ID of the deleted stream. |
| `arn` | string | body | pattern `^arn:aws(-[^:]+)?:dsql:[a-z0-9-]{1,20}:[0-9]{12}:cluster/[a-z0-9]{26}/stream/[a-z0-9]{26}$` | The ARN of the deleted stream. |
| `status` | [StreamStatus](shapes-1.md#streamstatus) | body |  | The status of the stream. |
| `creationTime` | timestamp | body |  | The time when the stream was created. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetCluster`

- Retrieves information about a cluster.
- HTTP: `GET /cluster/{identifier}` (success 200)
- CLI: `aws dsql get-cluster`
- boto3: `get_cluster` (client `dsql`)
- IAM actions: `dsql:GetCluster`
- Read-only

Request (`GetClusterInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `identifier` | string | uri | yes | pattern `^[a-z0-9]{26}$` | The ID of the cluster to retrieve. |
| `includeDeleted` | boolean | query `include-deleted` | no |  | Specifies whether to return a deleted cluster that you can still recover. If `true`, a deleted cluster is returned with the status `DELETED` until its `recoverableUntil` time. If you omit this parameter or specify `false`, a deleted cluster isn't found. |

Response (`GetClusterOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | body | pattern `^[a-z0-9]{26}$` | The ID of the retrieved cluster. |
| `arn` | string | body | pattern `^arn:aws(-[^:]+)?:dsql:[a-z0-9-]{1,20}:[0-9]{12}:cluster/[a-z0-9]{26}$` | The ARN of the retrieved cluster. |
| `status` | [ClusterStatus](shapes-1.md#clusterstatus) | body |  | The status of the retrieved cluster. |
| `creationTime` | timestamp | body |  | The time of when the cluster was created. |
| `deletionProtectionEnabled` | boolean | body |  | Whether deletion protection is enabled in this cluster. |
| `deletionTime` | timestamp | body |  | The last point in time that Aurora DSQL keeps data for the cluster. It's close to the time when you deleted the cluster. Present only when the status is `DELETING` or `DELETED`. |
| `multiRegionProperties` | [MultiRegionProperties](shapes-1.md#multiregionproperties) | body |  | The current multi-Region cluster configuration, which includes the peer clusters and, for a cluster that has a witness Region, the witness Region. |
| `tags` | map<string, string> | body | length 0..200 |  |
| `encryptionDetails` | [EncryptionDetails](shapes-1.md#encryptiondetails) | body |  | The current encryption configuration details for the cluster. |
| `endpoint` | string | body | pattern `^[a-zA-Z0-9.-]+$` | The connection endpoint for the cluster. |
| `recoveryDetails` | [RecoveryDetails](shapes-1.md#recoverydetails) | body |  | The point-in-time recovery settings and recovery window of the cluster. |
| `source` | [ClusterSourceDetails](shapes-1.md#clustersourcedetails) | body |  | The source cluster that you created the cluster from. Absent if you created an empty cluster. |
| `creationProgressPercent` | integer | body | range 0..100 | The percentage of the cluster's data restored so far when you create the cluster from a source. Present only while a cluster that you create from a source is `CREATING`. |
| `statusReason` | [ClusterStatusReason](shapes-1.md#clusterstatusreason) | body |  | The reason that the cluster is in its current status. Present only when the status is `FAILED`. |
| `metricGroups` | list<[MetricGroupResponse](shapes-1.md#metricgroupresponse)> | body | length ..20 | The metric groups that you enabled for advanced monitoring on the cluster. If you haven't enabled any metric groups, the list is empty. |
| `versions` | list<[VersionEntryResponse](shapes-1.md#versionentryresponse)> | body |  | The major versions of the cluster. Each entry shows the version, the most recent action for it, and the status of that action. |
| `ephemeral` | [EphemeralDetails](shapes-1.md#ephemeraldetails) | body |  | When Aurora DSQL deletes the cluster automatically. Present only on ephemeral clusters. |
| `earlyAccess` | list<string> | body | length ..32 | The early-access features that are in effect on the cluster. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `GetCluster`, lines 1658-1663 of the model file, verbatim): Get Cluster

```json
          {
            "title": "Get Cluster",
            "input": {
              "identifier": "kiqenqglxyl2snyvkvnj2c3s2e"
            }
          }
```

### `GetClusterPolicy`

- Retrieves the resource-based policy document attached to a cluster. This policy defines the access permissions and conditions for the cluster.
- HTTP: `GET /cluster/{identifier}/policy` (success 200)
- CLI: `aws dsql get-cluster-policy`
- boto3: `get_cluster_policy` (client `dsql`)
- IAM actions: `dsql:GetClusterPolicy`
- Read-only

Request (`GetClusterPolicyInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `identifier` | string | uri | yes | pattern `^[a-z0-9]{26}$` | The ID of the cluster to retrieve the policy from. |

Response (`GetClusterPolicyOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policy` | string | body | length 1..20480 | The resource-based policy document attached to the cluster, returned as a JSON string. |
| `policyVersion` | string | body |  | The version of the policy document. This version number is incremented each time the policy is updated. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetStream`

- Retrieves information about a stream.
- HTTP: `GET /stream/{clusterIdentifier}/{streamIdentifier}` (success 200)
- CLI: `aws dsql get-stream`
- boto3: `get_stream` (client `dsql`)
- IAM actions: `dsql:GetStream`
- Read-only

Request (`GetStreamInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterIdentifier` | string | uri | yes | pattern `^[a-z0-9]{26}$` | The ID of the cluster containing the stream to retrieve. |
| `streamIdentifier` | string | uri | yes | pattern `^[a-z0-9]{26}$` | The ID of the stream to retrieve. |

Response (`GetStreamOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `clusterIdentifier` | string | body | pattern `^[a-z0-9]{26}$` | The ID of the cluster for the retrieved stream. |
| `streamIdentifier` | string | body | pattern `^[a-z0-9]{26}$` | The ID of the retrieved stream. |
| `arn` | string | body | pattern `^arn:aws(-[^:]+)?:dsql:[a-z0-9-]{1,20}:[0-9]{12}:cluster/[a-z0-9]{26}/stream/[a-z0-9]{26}$` | The ARN of the retrieved stream. |
| `status` | [StreamStatus](shapes-1.md#streamstatus) | body |  | The current status of the retrieved stream. |
| `creationTime` | timestamp | body |  | The time when the stream was created. |
| `ordering` | [StreamOrdering](shapes-1.md#streamordering) | body |  | The ordering mode of the stream. |
| `format` | [StreamFormat](shapes-1.md#streamformat) | body |  | The format of the stream records. |
| `targetDefinition` | [TargetDefinition](shapes-1.md#targetdefinition) | body |  | The target definition for the stream destination. |
| `statusReason` | [StatusReason](shapes-1.md#statusreason) | body |  | Stream status reason with error code and timestamp (if applicable). |
| `tags` | map<string, string> | body | length 0..200 | A map of tags associated with the stream. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetVpcEndpointServiceName`

- Retrieves the VPC endpoint service name.
- HTTP: `GET /clusters/{identifier}/vpc-endpoint-service-name` (success 200)
- CLI: `aws dsql get-vpc-endpoint-service-name`
- boto3: `get_vpc_endpoint_service_name` (client `dsql`)
- IAM actions: `dsql:GetVpcEndpointServiceName`
- Read-only

Request (`GetVpcEndpointServiceNameInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `identifier` | string | uri | yes | pattern `^[a-z0-9]{26}$` | The ID of the cluster to retrieve. |

Response (`GetVpcEndpointServiceNameOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `serviceName` | string | body | length 1..128; pattern `^com\.amazonaws\.[a-z0-9-]+\.dsql[a-z0-9-]*$` | The VPC endpoint service name. |
| `clusterVpcEndpoint` | string | body | pattern `^[a-zA-Z0-9.-]+$` | The VPC connection endpoint for the cluster. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetVpcEndpointServiceName`, lines 2127-2132 of the model file, verbatim): Get VPC Endpoint Service Name

```json
          {
            "title": "Get VPC Endpoint Service Name",
            "input": {
              "identifier": "kiqenqglxyl2snyvkvnj2c3s2e"
            }
          }
```

### `ListClusters`

- Retrieves information about a list of clusters.
- HTTP: `GET /cluster` (success 200)
- CLI: `aws dsql list-clusters`
- boto3: `list_clusters` (client `dsql`)
- IAM actions: `dsql:ListClusters`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `clusters`
- Read-only

Request (`ListClustersInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `max-results` | no | range 1..100; model default `20` | An optional parameter that specifies the maximum number of results to return. You can use nextToken to display the next page of results. |
| `nextToken` | string | query `next-token` | no |  | If your initial ListClusters operation returns a nextToken, you can include the returned nextToken in following ListClusters operations, which returns results in the next page. |
| `includeDeleted` | boolean | query `include-deleted` | no |  | Specifies whether to include deleted clusters that you can still recover. If `true`, the list includes deleted clusters whose `recoverableUntil` time hasn't passed. If you omit this parameter or specify `false`, deleted clusters aren't listed. |

Response (`ListClustersOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | If nextToken is returned, there are more results available. The value of nextToken is a unique pagination token for each page. To retrieve the next page, make the call again using the returned token. |
| `clusters` | list<[ClusterSummary](shapes-1.md#clustersummary)> | body |  | An array of the returned clusters. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `ListClusters`, lines 2298-2303 of the model file, verbatim): List Clusters

```json
          {
            "title": "List Clusters",
            "input": {
              "maxResults": 20
            }
          }
```

### `ListStreams`

- Retrieves information about a list of streams for a cluster.
- HTTP: `GET /stream/{clusterIdentifier}` (success 200)
- CLI: `aws dsql list-streams`
- boto3: `list_streams` (client `dsql`)
- IAM actions: `dsql:ListStreams`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `streams`
- Read-only

Request (`ListStreamsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterIdentifier` | string | uri | yes | pattern `^[a-z0-9]{26}$` | The ID of the cluster for which to list streams. |
| `maxResults` | integer | query `max-results` | no | range 1..100; model default `10` | An optional parameter that specifies the maximum number of results to return. You can use nextToken to display the next page of results. Default: 10. |
| `nextToken` | string | query `next-token` | no |  | If your initial ListStreams operation returns a nextToken, you can include the returned nextToken in following ListStreams operations, which returns results in the next page. |

Response (`ListStreamsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | If nextToken is returned, there are more results available. The value of nextToken is a unique pagination token for each page. To retrieve the next page, make the call again using the returned token. |
| `streams` | list<[StreamSummary](shapes-1.md#streamsummary)> | body |  | An array of the returned streams. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListTagsForResource`

- Lists all of the tags for a resource.
- HTTP: `GET /tags/{resourceArn}`
- CLI: `aws dsql list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `dsql`)
- IAM actions: `dsql:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..1011; pattern `^arn:.+$` | The ARN of the resource for which you want to list the tags. |

Response (`ListTagsForResourceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body | length 0..200 | A map of key and value pairs that you used to tag your resource. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `ListTagsForResource`, lines 2486-2491 of the model file, verbatim): List Tags For Resource

```json
          {
            "title": "List Tags For Resource",
            "input": {
              "resourceArn": "arn:aws:dsql:us-east-1:111111222222:cluster/kiqenqglxyl2snyvkvnj2c3s2e"
            }
          }
```

### `PutClusterPolicy`

- Attaches a resource-based policy to a cluster. This policy defines access permissions and conditions for the cluster, allowing you to control which principals can perform actions on the cluster.
- HTTP: `POST /cluster/{identifier}/policy` (success 200)
- CLI: `aws dsql put-cluster-policy`
- boto3: `put_cluster_policy` (client `dsql`)
- IAM actions: `dsql:DeleteClusterPolicy`, `dsql:PutClusterPolicy`
- Idempotent

Request (`PutClusterPolicyInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `identifier` | string | uri | yes | pattern `^[a-z0-9]{26}$` |  |
| `policy` | string | body | yes | length 1..20480 | The resource-based policy document to attach to the cluster. This should be a valid JSON policy document that defines permissions and conditions. |
| `bypassPolicyLockoutSafetyCheck` | boolean | body | no | model default `false` | A flag that allows you to bypass the policy lockout safety check. When set to true, this parameter allows you to apply a policy that might lock you out of the cluster. Use with caution. |
| `expectedPolicyVersion` | string | body | no |  | The expected version of the current policy. This parameter ensures that you're updating the correct version of the policy and helps prevent concurrent modification conflicts. |
| `clientToken` | string | body | no | length 1..128; pattern `^[!-~]+$` |  |

Response (`PutClusterPolicyOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policyVersion` | string | body |  | The version of the policy after it has been updated or created. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Tags a resource with a map of key and value pairs.
- HTTP: `POST /tags/{resourceArn}`
- CLI: `aws dsql tag-resource`
- boto3: `tag_resource` (client `dsql`)
- IAM actions: `dsql:TagResource`
- Idempotent

Request (`TagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..1011; pattern `^arn:.+$` | The ARN of the resource that you want to tag. |
| `tags` | map<string, string> | body | yes | length 0..200 | A map of key and value pairs to use to tag your resource. |

Response: none

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception)

Example from the model (`smithy.api#examples` of `TagResource`, lines 3289-3297 of the model file, verbatim): Tag Resource

```json
          {
            "title": "Tag Resource",
            "input": {
              "resourceArn": "arn:aws:dsql:us-east-1:111111222222:cluster/kiqenqglxyl2snyvkvnj2c3s2e",
              "tags": {
                "MyKey": "MyValue"
              }
            }
          }
```

### `UntagResource`

- Removes a tag from a resource.
- HTTP: `DELETE /tags/{resourceArn}`
- CLI: `aws dsql untag-resource`
- boto3: `untag_resource` (client `dsql`)
- IAM actions: `dsql:UntagResource`
- Idempotent

Request (`UntagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..1011; pattern `^arn:.+$` | The ARN of the resource from which to remove tags. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length 0..200 | The array of keys of the tags that you want to remove. |

Response: none

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `UntagResource`, lines 3442-3451 of the model file, verbatim): Untag Resource

```json
          {
            "title": "Untag Resource",
            "input": {
              "resourceArn": "arn:aws:dsql:us-east-1:111111222222:cluster/kiqenqglxyl2snyvkvnj2c3s2e",
              "tagKeys": [
                "MyKeyA",
                "MyKeyB"
              ]
            }
          }
```

### `UpdateCluster`

- The UpdateCluster API allows you to modify both single-Region and multi-Region cluster configurations. Use the multiRegionProperties parameter to set the peer clusters of a multi-Region cluster. For a cluster that has a witness Region, you can also set the witness Region.<br>Note:<br>UpdateCluster accepts multiRegionProperties when a multi-Region cluster is in the `PENDING_SETUP` state. After peering completes, UpdateCluster rejects any request that includes multiRegionProperties. To use a different witness Region or peer clusters, create a new multi-Region cluster.<br>Note that updating multi-Region clusters requires additional IAM permissions beyond those needed for standard cluster updates, as detailed in the Permissions section.<br>Required permissions<br>dsql:UpdateCluster<br>Permission to update a DSQL cluster.<br>Resources: `arn:aws:dsql:region:account-id:cluster/cluster-id`<br>dsql:UpdateClusterRecoveryConfiguration<br>With this permission, you can set the cluster's recovery period. You need this permission when you specify `recoveryPeriodInDays`.<br>Resources: `arn:aws:dsql:region:account-id:cluster/cluster-id`<br>dsql:PutMultiRegionProperties<br>Permission to configure multi-Region properties for a cluster.<br>Resources: `arn:aws:dsql:region:account-id:cluster/cluster-id`<br>dsql:GetCluster<br>Permission to retrieve cluster information.<br>Resources: `arn:aws:dsql:region:account-id:cluster/cluster-id`<br>dsql:AddPeerCluster<br>Permission to add peer clusters.<br>Resources:<br>- Local cluster: `arn:aws:dsql:region:account-id:cluster/cluster-id`<br>- Each peer cluster: exact ARN of each specified peer cluster<br>dsql:RemovePeerCluster<br>Permission to remove peer clusters. When you list peer clusters in `multiRegionProperties.clusters`, you need this permission for each current peer cluster that your list omits.<br>Resources:<br>- Each removed peer cluster: exact ARN of each removed peer cluster, in its own Region<br>dsql:PutWitnessRegion<br>Permission to set a witness Region.<br>Resources: `arn:aws:dsql:region:account-id:cluster/cluster-id`<br>Condition Keys: dsql:WitnessRegion (matching the specified witness Region)<br>This permission is checked both in the cluster Region and in the witness Region.<br>Important:<br>- The witness Region specified in `multiRegionProperties.witnessRegion` cannot be the same as the cluster's Region.<br>- When you list peer clusters in `multiRegionProperties.clusters`, you need `dsql:AddPeerCluster` for every peer cluster in your request. You need `dsql:RemovePeerCluster` only for the peer clusters that the update removes.
- HTTP: `POST /cluster/{identifier}` (success 200)
- CLI: `aws dsql update-cluster`
- boto3: `update_cluster` (client `dsql`)
- IAM actions: `dsql:AddPeerCluster`, `dsql:GetCluster`, `dsql:PutMultiRegionProperties`, `dsql:PutWitnessRegion`, `dsql:RemovePeerCluster`, `dsql:UpdateCluster`, `dsql:UpdateClusterRecoveryConfiguration`

Request (`UpdateClusterInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `identifier` | string | uri | yes | pattern `^[a-z0-9]{26}$` | The ID of the cluster you want to update. |
| `deletionProtectionEnabled` | boolean | body | no |  | Specifies whether to enable deletion protection in your cluster. |
| `kmsEncryptionKey` | string | body | no | length 1..2048; pattern `^[a-zA-Z0-9:/_-]+$` | The KMS key that encrypts and protects the data on your cluster. You can specify the ARN, ID, or alias of an existing key or have Amazon Web Services create a default key for you.<br>To switch to the key owned by Amazon Web Services, specify the reserved value `AWS_OWNED_KMS_KEY`. |
| `clientToken` | string | body | no | length 1..128; pattern `^[!-~]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Idempotency ensures that an API request completes only once. With an idempotent request, if the original request completes successfully. The subsequent retries with the same client token return the result from the original successful request and they have no additional effect.<br>If you don't specify a client token, the Amazon Web Services SDK automatically generates one. |
| `multiRegionProperties` | [MultiRegionProperties](shapes-1.md#multiregionproperties) | body | no |  | The new multi-Region cluster configuration settings to be applied during an update operation. |
| `recoveryPeriodInDays` | integer | body | no | range 0..35 | The number of days that you can recover the cluster to an earlier point in time. To opt the cluster out of point-in-time recovery, specify 0. If you omit this parameter, the recovery period doesn't change.<br>You can't specify a value greater than 0 for an ephemeral cluster. |
| `metricGroups` | list<[MetricGroupRequest](shapes-1.md#metricgrouprequest)> | body | no | length ..20 | The complete set of metric groups to enable for advanced monitoring on the cluster. This list replaces the current set, so any metric group that you don't include is disabled. To disable all metric groups, specify an empty list (`[]`). If you omit this parameter, the current setting doesn't change.<br>To view the metric groups enabled on a cluster, use GetCluster. |

Response (`UpdateClusterOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | body | pattern `^[a-z0-9]{26}$` | The ID of the cluster to update. |
| `arn` | string | body | pattern `^arn:aws(-[^:]+)?:dsql:[a-z0-9-]{1,20}:[0-9]{12}:cluster/[a-z0-9]{26}$` | The ARN of the updated cluster. |
| `status` | [ClusterStatus](shapes-1.md#clusterstatus) | body |  | The status of the updated cluster. |
| `creationTime` | timestamp | body |  | The time of when the cluster was created. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateCluster`, lines 3509-3515 of the model file, verbatim): Update Cluster

```json
          {
            "title": "Update Cluster",
            "input": {
              "identifier": "kiqenqglxyl2snyvkvnj2c3s2e",
              "deletionProtectionEnabled": false
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/dsql/service/2018-05-10/dsql-2018-05-10.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_dsql.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/dsql/2018-05-10/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/dsql/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
