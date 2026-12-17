---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/dsql/service/2018-05-10/dsql-2018-05-10.json
---

# Amazon Aurora DSQL operations (dsql)

## Signature / Usage

Operations of `dsql` (sdkId `DSQL`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `CreateCluster`

- The CreateCluster API allows you to create both single-Region clusters and multi-Region clusters. With the addition of the multiRegionProperties parameter, you can create a cluster with witness Region support and establish peer relationships with clusters in other Regions during creation.<br>Note:<br>Creating multi-Region clusters requires additional IAM permissions beyond those needed for single-Region clusters, as detailed in the Required permissions section below.<br>Required permissions<br>dsql:CreateCluster<br>Required to create a cluster.<br>Resources: `arn:aws:dsql:region:account-id:cluster/*`<br>dsql:TagResource<br>Permission to add tags to a resource.<br>Resources: `arn:aws:dsql:region:account-id:cluster/*`<br>dsql:PutMultiRegionProperties<br>Permission to configure multi-Region properties for a cluster.<br>Resources: `arn:aws:dsql:region:account-id:cluster/*`<br>dsql:AddPeerCluster<br>When specifying `multiRegionProperties.clusters`, permission to add peer clusters.<br>Resources:<br>- Local cluster: `arn:aws:dsql:region:account-id:cluster/*`<br>- Each peer cluster: exact ARN of each specified peer cluster<br>dsql:PutWitnessRegion<br>When specifying `multiRegionProperties.witnessRegion`, permission to set a witness Region. This permission is checked both in the cluster Region and in the witness Region.<br>Resources: `arn:aws:dsql:region:account-id:cluster/*`<br>Condition Keys: `dsql:WitnessRegion` (matching the specified witness region)<br>Important:<br>- The witness Region specified in `multiRegionProperties.witnessRegion` cannot be the same as the cluster's Region.
- HTTP: `POST /cluster` (success 200)
- CLI: `aws dsql create-cluster`
- boto3: `create_cluster` (client `dsql`)
- IAM actions: `dsql:AddPeerCluster`, `dsql:CreateCluster`, `dsql:DeleteClusterPolicy`, `dsql:PutClusterPolicy`, `dsql:PutMultiRegionProperties`, `dsql:PutWitnessRegion`, `dsql:TagResource`

Request (`CreateClusterInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `deletionProtectionEnabled` | boolean | body | no | model default `true` | If enabled, you can't delete your cluster. You must first disable this property before you can delete your cluster. |
| `kmsEncryptionKey` | string | body | no | length 1..2048; pattern `^[a-zA-Z0-9:/_-]+$` | The KMS key that encrypts and protects the data on your cluster. You can specify the ARN, ID, or alias of an existing key or have Amazon Web Services create a default key for you. |
| `tags` | map<string, string> | body | no | length 0..200 | A map of key and value pairs to use to tag your cluster. |
| `clientToken` | string | body | no | length 1..128; pattern `^[!-~]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Idempotency ensures that an API request completes only once. With an idempotent request, if the original request completes successfully, the subsequent retries with the same client token return the result from the original successful request and they have no additional effect.<br>If you don't specify a client token, the Amazon Web Services SDK automatically generates one. |
| `multiRegionProperties` | [MultiRegionProperties](shapes-1.md#multiregionproperties) | body | no |  | The configuration settings when creating a multi-Region cluster, including the witness region and linked cluster properties. |
| `policy` | string | body | no | length 1..20480 | An optional resource-based policy document in JSON format that defines access permissions for the cluster. |
| `metricGroups` | list<[MetricGroupRequest](shapes-1.md#metricgrouprequest)> | body | no | length ..20 | The metric groups to enable for advanced monitoring on the cluster. Advanced monitoring collects detailed, query-level database metrics to help you analyze and resolve performance issues. If you omit this parameter, no metric groups are enabled. |
| `bypassPolicyLockoutSafetyCheck` | boolean | body | no | model default `false` | An optional field that controls whether to bypass the lockout prevention check. When set to true, this parameter allows you to apply a policy that might lock you out of the cluster. Use with caution. |

Response (`CreateClusterOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | body | pattern `^[a-z0-9]{26}$` | The ID of the created cluster. |
| `arn` | string | body | pattern `^arn:aws(-[^:]+)?:dsql:[a-z0-9-]{1,20}:[0-9]{12}:cluster/[a-z0-9]{26}$` | The ARN of the created cluster. |
| `status` | [ClusterStatus](shapes-1.md#clusterstatus) | body |  | The status of the created cluster. |
| `creationTime` | timestamp | body |  | The time of when created the cluster. |
| `multiRegionProperties` | [MultiRegionProperties](shapes-1.md#multiregionproperties) | body |  | The multi-Region cluster configuration details that were set during cluster creation |
| `encryptionDetails` | [EncryptionDetails](shapes-1.md#encryptiondetails) | body |  | The encryption configuration for the cluster that was specified during the creation process, including the KMS key identifier and encryption state. |
| `deletionProtectionEnabled` | boolean | body |  | Whether deletion protection is enabled on this cluster. |
| `endpoint` | string | body | pattern `^[a-zA-Z0-9.-]+$` | The connection endpoint for the created cluster. |
| `metricGroups` | list<[MetricGroupResponse](shapes-1.md#metricgroupresponse)> | body | length ..20 | The metric groups that you enabled for advanced monitoring on the created cluster. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `CreateCluster`, lines 297-305 of the model file, verbatim): Create Cluster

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

- Creates a new change data capture (CDC) stream for a cluster. The stream captures database changes and delivers them to the specified target destination.<br>Required permissions<br>dsql:CreateStream<br>Permission to create a new stream.<br>Resources: `arn:aws:dsql:region:account-id:cluster/cluster-id`<br>iam:PassRole<br>Permission to pass the IAM role specified in the target definition to the service.<br>Resources: ARN of the IAM role specified in `targetDefinition.kinesis.roleArn`<br>kms:Decrypt<br>Required when the cluster uses a customer managed KMS key (CMK). Permission to decrypt data using the cluster's CMK.<br>Resources: ARN of the KMS key used by the cluster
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
| `creationTime` | timestamp | body |  | The time when created the stream. |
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

Example from the model (`smithy.api#examples` of `DeleteCluster`, lines 1016-1021 of the model file, verbatim): Delete Cluster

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

Response (`GetClusterOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | body | pattern `^[a-z0-9]{26}$` | The ID of the retrieved cluster. |
| `arn` | string | body | pattern `^arn:aws(-[^:]+)?:dsql:[a-z0-9-]{1,20}:[0-9]{12}:cluster/[a-z0-9]{26}$` | The ARN of the retrieved cluster. |
| `status` | [ClusterStatus](shapes-1.md#clusterstatus) | body |  | The status of the retrieved cluster. |
| `creationTime` | timestamp | body |  | The time of when the cluster was created. |
| `deletionProtectionEnabled` | boolean | body |  | Whether deletion protection is enabled in this cluster. |
| `multiRegionProperties` | [MultiRegionProperties](shapes-1.md#multiregionproperties) | body |  | Returns the current multi-Region cluster configuration, including witness region and linked cluster information. |
| `tags` | map<string, string> | body | length 0..200 |  |
| `encryptionDetails` | [EncryptionDetails](shapes-1.md#encryptiondetails) | body |  | The current encryption configuration details for the cluster. |
| `endpoint` | string | body | pattern `^[a-zA-Z0-9.-]+$` | The connection endpoint for the cluster. |
| `metricGroups` | list<[MetricGroupResponse](shapes-1.md#metricgroupresponse)> | body | length ..20 | The metric groups that you enabled for advanced monitoring on the cluster. If you haven't enabled any metric groups, the list is empty. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `GetCluster`, lines 1377-1382 of the model file, verbatim): Get Cluster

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

Example from the model (`smithy.api#examples` of `GetVpcEndpointServiceName`, lines 1782-1787 of the model file, verbatim): Get VPC Endpoint Service Name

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

Response (`ListClustersOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | If nextToken is returned, there are more results available. The value of nextToken is a unique pagination token for each page. To retrieve the next page, make the call again using the returned token. |
| `clusters` | list<[ClusterSummary](shapes-1.md#clustersummary)> | body |  | An array of the returned clusters. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `ListClusters`, lines 1947-1952 of the model file, verbatim): List Clusters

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

Example from the model (`smithy.api#examples` of `ListTagsForResource`, lines 2128-2133 of the model file, verbatim): List Tags For Resource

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

Example from the model (`smithy.api#examples` of `TagResource`, lines 2820-2828 of the model file, verbatim): Tag Resource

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

Example from the model (`smithy.api#examples` of `UntagResource`, lines 2943-2952 of the model file, verbatim): Untag Resource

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

- The UpdateCluster API allows you to modify both single-Region and multi-Region cluster configurations. With the multiRegionProperties parameter, you can add or modify witness Region support and manage peer relationships with clusters in other Regions.<br>Note:<br>Note that updating multi-Region clusters requires additional IAM permissions beyond those needed for standard cluster updates, as detailed in the Permissions section.<br>Required permissions<br>dsql:UpdateCluster<br>Permission to update a DSQL cluster.<br>Resources: `arn:aws:dsql:region:account-id:cluster/cluster-id`<br>dsql:PutMultiRegionProperties<br>Permission to configure multi-Region properties for a cluster.<br>Resources: `arn:aws:dsql:region:account-id:cluster/cluster-id`<br>dsql:GetCluster<br>Permission to retrieve cluster information.<br>Resources: `arn:aws:dsql:region:account-id:cluster/cluster-id`<br>dsql:AddPeerCluster<br>Permission to add peer clusters.<br>Resources:<br>- Local cluster: `arn:aws:dsql:region:account-id:cluster/cluster-id`<br>- Each peer cluster: exact ARN of each specified peer cluster<br>dsql:RemovePeerCluster<br>Permission to remove peer clusters. When you list peer clusters in `multiRegionProperties.clusters`, you need this permission for each current peer cluster that your list omits.<br>Resources:<br>- Each removed peer cluster: exact ARN of each removed peer cluster, in its own Region<br>dsql:PutWitnessRegion<br>Permission to set a witness Region.<br>Resources: `arn:aws:dsql:region:account-id:cluster/cluster-id`<br>Condition Keys: dsql:WitnessRegion (matching the specified witness Region)<br>This permission is checked both in the cluster Region and in the witness Region.<br>Important:<br>- The witness Region specified in `multiRegionProperties.witnessRegion` cannot be the same as the cluster's Region.<br>- When you list peer clusters in `multiRegionProperties.clusters`, you need `dsql:AddPeerCluster` for every peer cluster in your request. You need `dsql:RemovePeerCluster` only for the peer clusters that the update removes.
- HTTP: `POST /cluster/{identifier}` (success 200)
- CLI: `aws dsql update-cluster`
- boto3: `update_cluster` (client `dsql`)
- IAM actions: `dsql:AddPeerCluster`, `dsql:GetCluster`, `dsql:PutMultiRegionProperties`, `dsql:PutWitnessRegion`, `dsql:RemovePeerCluster`, `dsql:UpdateCluster`

Request (`UpdateClusterInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `identifier` | string | uri | yes | pattern `^[a-z0-9]{26}$` | The ID of the cluster you want to update. |
| `deletionProtectionEnabled` | boolean | body | no |  | Specifies whether to enable deletion protection in your cluster. |
| `kmsEncryptionKey` | string | body | no | length 1..2048; pattern `^[a-zA-Z0-9:/_-]+$` | The KMS key that encrypts and protects the data on your cluster. You can specify the ARN, ID, or alias of an existing key or have Amazon Web Services create a default key for you.<br>To switch to the key owned by Amazon Web Services, specify the reserved value `AWS_OWNED_KMS_KEY`. |
| `clientToken` | string | body | no | length 1..128; pattern `^[!-~]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Idempotency ensures that an API request completes only once. With an idempotent request, if the original request completes successfully. The subsequent retries with the same client token return the result from the original successful request and they have no additional effect.<br>If you don't specify a client token, the Amazon Web Services SDK automatically generates one. |
| `multiRegionProperties` | [MultiRegionProperties](shapes-1.md#multiregionproperties) | body | no |  | The new multi-Region cluster configuration settings to be applied during an update operation. |
| `metricGroups` | list<[MetricGroupRequest](shapes-1.md#metricgrouprequest)> | body | no | length ..20 | The complete set of metric groups to enable for advanced monitoring on the cluster. This list replaces the current set, so any metric group that you don't include is disabled. To disable all metric groups, specify an empty list (`[]`). If you omit this parameter, the current setting doesn't change.<br>To view the metric groups enabled on a cluster, use GetCluster. |

Response (`UpdateClusterOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | body | pattern `^[a-z0-9]{26}$` | The ID of the cluster to update. |
| `arn` | string | body | pattern `^arn:aws(-[^:]+)?:dsql:[a-z0-9-]{1,20}:[0-9]{12}:cluster/[a-z0-9]{26}$` | The ARN of the updated cluster. |
| `status` | [ClusterStatus](shapes-1.md#clusterstatus) | body |  | The status of the updated cluster. |
| `creationTime` | timestamp | body |  | The time of when the cluster was created. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateCluster`, lines 3010-3016 of the model file, verbatim): Update Cluster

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

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/dsql/service/2018-05-10/dsql-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_dsql.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/dsql/2018-05-10/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/dsql/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
