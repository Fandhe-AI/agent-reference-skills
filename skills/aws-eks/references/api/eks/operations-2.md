---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/eks/service/2017-11-01/eks-2017-11-01.json
---

# Amazon Elastic Kubernetes Service operations (eks) (part 2/2)

## Signature / Usage

Operations of `eks` (sdkId `EKS`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `ListPodIdentityAssociations`

- List the EKS Pod Identity associations in a cluster. You can filter the list by the namespace that the association is in or the service account that the association uses.
- HTTP: `GET /clusters/{clusterName}/pod-identity-associations` (success 200)
- CLI: `aws eks list-pod-identity-associations`
- boto3: `list_pod_identity_associations` (client `eks`)
- IAM actions: `eks:ListPodIdentityAssociations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `associations`, pageSize `maxResults`

Request (`ListPodIdentityAssociationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | uri | yes |  | The name of the cluster that the associations are in. |
| `namespace` | string | query `namespace` | no |  | The name of the Kubernetes namespace inside the cluster that the associations are in. |
| `serviceAccount` | string | query `serviceAccount` | no |  | The name of the Kubernetes service account that the associations use. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of EKS Pod Identity association results returned by `ListPodIdentityAssociations` in paginated output. When you use this parameter, `ListPodIdentityAssociations` returns only `maxResults` results in a single page along with a `nextToken` response element. You can see the remaining results of the initial request by sending another `ListPodIdentityAssociations` request with the returned `nextToken` value. This value can be between 1 and 100. If you don't use this parameter, `ListPodIdentityAssociations` returns up to 100 results and a `nextToken` value if applicable. |
| `nextToken` | string | query `nextToken` | no |  | The `nextToken` value returned from a previous paginated `ListUpdates` request where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value.<br>Note:<br>This token should be treated as an opaque identifier that is used only to retrieve the next items in a list and not for other programmatic purposes. |

Response (`ListPodIdentityAssociationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `associations` | list<[PodIdentityAssociationSummary](shapes-2.md#podidentityassociationsummary)> | body |  | The list of summarized descriptions of the associations that are in the cluster and match any filters that you provided.<br>Each summary is simplified by removing these fields compared to the full [`PodIdentityAssociation`](https://docs.aws.amazon.com/eks/latest/APIReference/API_PodIdentityAssociation.html):<br>- The IAM role: `roleArn`<br>- The timestamp that the association was created at: `createdAt`<br>- The most recent timestamp that the association was modified at:. `modifiedAt`<br>- The tags on the association: `tags` |
| `nextToken` | string | body |  | The `nextToken` value to include in a future `ListPodIdentityAssociations` request. When the results of a `ListPodIdentityAssociations` request exceed `maxResults`, you can use this value to retrieve the next page of results. This value is `null` when there are no more results to return.<br>Note:<br>This token should be treated as an opaque identifier that is used only to retrieve the next items in a list and not for other programmatic purposes. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception)

### `ListTagsForResource`

- List the tags for an Amazon EKS resource.
- HTTP: `GET /tags/{resourceArn}` (success 200)
- CLI: `aws eks list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `eks`)
- IAM actions: `eks:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) that identifies the resource to list tags for. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body | length 1..50 | The tags for the resource. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception)

Example from the model (`smithy.api#examples` of `ListTagsForResource`, lines 11349-11360 of the model file, verbatim): To list tags for a cluster

```json
          {
            "title": "To list tags for a cluster",
            "documentation": "This example lists all of the tags for the `beta` cluster.",
            "input": {
              "resourceArn": "arn:aws:eks:us-west-2:012345678910:cluster/beta"
            },
            "output": {
              "tags": {
                "aws:tag:domain": "beta"
              }
            }
          }
```

### `ListUpdates`

- Lists the updates associated with an Amazon EKS resource in your Amazon Web Services account, in the specified Amazon Web Services Region.
- HTTP: `GET /clusters/{name}/updates` (success 200)
- CLI: `aws eks list-updates`
- boto3: `list_updates` (client `eks`)
- IAM actions: `eks:ListUpdates`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `updateIds`, pageSize `maxResults`

Request (`ListUpdatesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | uri | yes |  | The name of the Amazon EKS cluster to list updates for. |
| `nodegroupName` | string | query `nodegroupName` | no |  | The name of the Amazon EKS managed node group to list updates for. |
| `addonName` | string | query `addonName` | no |  | The names of the installed add-ons that have available updates. |
| `capabilityName` | string | query `capabilityName` | no |  | The name of the capability for which you want to list updates. |
| `nextToken` | string | query `nextToken` | no |  | The `nextToken` value returned from a previous paginated request, where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. This value is null when there are no more results to return.<br>Note:<br>This token should be treated as an opaque identifier that is used only to retrieve the next items in a list and not for other programmatic purposes. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results, returned in paginated output. You receive `maxResults` in a single page, along with a `nextToken` response element. You can see the remaining results of the initial request by sending another request with the returned `nextToken` value. This value can be between 1 and 100. If you don't use this parameter, 100 results and a `nextToken` value, if applicable, are returned. |

Response (`ListUpdatesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `updateIds` | list<string> | body |  | A list of all the updates for the specified cluster and Region. |
| `nextToken` | string | body |  | The `nextToken` value returned from a previous paginated request, where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. This value is null when there are no more results to return.<br>Note:<br>This token should be treated as an opaque identifier that is used only to retrieve the next items in a list and not for other programmatic purposes. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception)

### `RegisterCluster`

- Connects a Kubernetes cluster to the Amazon EKS control plane.<br>Any Kubernetes cluster can be connected to the Amazon EKS control plane to view current information about the cluster and its nodes.<br>Cluster connection requires two steps. First, send a [`RegisterClusterRequest`](https://docs.aws.amazon.com/eks/latest/APIReference/API_RegisterClusterRequest.html) to add it to the Amazon EKS control plane.<br>Second, a [Manifest](https://amazon-eks.s3.us-west-2.amazonaws.com/eks-connector/manifests/eks-connector/latest/eks-connector.yaml) containing the `activationID` and `activationCode` must be applied to the Kubernetes cluster through it's native provider to provide visibility.<br>After the manifest is updated and applied, the connected cluster is visible to the Amazon EKS control plane. If the manifest isn't applied within three days, the connected cluster will no longer be visible and must be deregistered using `DeregisterCluster`.
- HTTP: `POST /cluster-registrations` (success 200)
- CLI: `aws eks register-cluster`
- boto3: `register_cluster` (client `eks`)
- IAM actions: `eks:RegisterCluster`, `eks:TagResource`, `iam:PassRole`

Request (`RegisterClusterRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..100; pattern `^[0-9A-Za-z][A-Za-z0-9\-_]*$` | A unique name for this cluster in your Amazon Web Services Region. |
| `connectorConfig` | [ConnectorConfigRequest](shapes-1.md#connectorconfigrequest) | body | yes |  | The configuration settings required to connect the Kubernetes cluster to the Amazon EKS control plane. |
| `clientRequestToken` | string | body | no |  | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `tags` | map<string, string> | body | no | length 1..50 | Metadata that assists with categorization and organization. Each tag consists of a key and an optional value. You define both. Tags don't propagate to any other cluster or Amazon Web Services resources. |

Response (`RegisterClusterResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `cluster` | [Cluster](shapes-2.md#cluster) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceLimitExceededException`](shapes-2.md#resourcelimitexceededexception), [`ResourcePropagationDelayException`](shapes-2.md#resourcepropagationdelayexception), [`ServerException`](shapes-2.md#serverexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `StartInsightsRefresh`

- Initiates an on-demand refresh operation for cluster insights, getting the latest analysis outside of the standard refresh schedule.
- HTTP: `POST /clusters/{clusterName}/insights-refresh` (success 200)
- CLI: `aws eks start-insights-refresh`
- boto3: `start_insights_refresh` (client `eks`)
- IAM actions: `eks:StartInsightsRefresh`

Request (`StartInsightsRefreshRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | uri | yes |  | The name of the cluster for the refresh insights operation. |

Response (`StartInsightsRefreshResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `message` | string | body |  | The message associated with the insights refresh operation. |
| `status` | [InsightsRefreshStatus](shapes-1.md#insightsrefreshstatus) | body |  | The current status of the insights refresh operation. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception)

### `TagResource`

- Associates the specified tags to an Amazon EKS resource with the specified `resourceArn`. If existing tags on a resource are not specified in the request parameters, they aren't changed. When a resource is deleted, the tags associated with that resource are also deleted. Tags that you create for Amazon EKS resources don't propagate to any other resources associated with the cluster. For example, if you tag a cluster with this operation, that tag doesn't automatically propagate to the subnets and nodes associated with the cluster.
- HTTP: `POST /tags/{resourceArn}` (success 200)
- CLI: `aws eks tag-resource`
- boto3: `tag_resource` (client `eks`)
- IAM actions: `eks:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the resource to add tags to. |
| `tags` | map<string, string> | body | yes | length 1..50 | Metadata that assists with categorization and organization. Each tag consists of a key and an optional value. You define both. Tags don't propagate to any other cluster or Amazon Web Services resources. |

Response (`TagResourceResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `UntagResource`

- Deletes specified tags from an Amazon EKS resource.
- HTTP: `DELETE /tags/{resourceArn}` (success 200)
- CLI: `aws eks untag-resource`
- boto3: `untag_resource` (client `eks`)
- IAM actions: `eks:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the resource to delete tags from. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length 1..50 | The keys of the tags to remove. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `UpdateAccessEntry`

- Updates an access entry.
- HTTP: `POST /clusters/{clusterName}/access-entries/{principalArn}` (success 200)
- CLI: `aws eks update-access-entry`
- boto3: `update_access_entry` (client `eks`)
- IAM actions: `eks:UpdateAccessEntry`

Request (`UpdateAccessEntryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | uri | yes |  | The name of your cluster. |
| `principalArn` | string | uri | yes |  | The ARN of the IAM principal for the `AccessEntry`. |
| `kubernetesGroups` | list<string> | body | no |  | The value for `name` that you've specified for `kind: Group` as a `subject` in a Kubernetes `RoleBinding` or `ClusterRoleBinding` object. Amazon EKS doesn't confirm that the value for `name` exists in any bindings on your cluster. You can specify one or more names.<br>Kubernetes authorizes the `principalArn` of the access entry to access any cluster objects that you've specified in a Kubernetes `Role` or `ClusterRole` object that is also specified in a binding's `roleRef`. For more information about creating Kubernetes `RoleBinding`, `ClusterRoleBinding`, `Role`, or `ClusterRole` objects, see [Using RBAC Authorization in the Kubernetes documentation](https://kubernetes.io/docs/reference/access-authn-authz/rbac/).<br>If you want Amazon EKS to authorize the `principalArn` (instead of, or in addition to Kubernetes authorizing the `principalArn`), you can associate one or more access policies to the access entry using `AssociateAccessPolicy`. If you associate any access policies, the `principalARN` has all permissions assigned in the associated access policies and all permissions in any Kubernetes `Role` or `ClusterRole` objects that the group names are bound to. |
| `clientRequestToken` | string | body | no |  | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `username` | string | body | no |  | The username to authenticate to Kubernetes with. We recommend not specifying a username and letting Amazon EKS specify it for you. For more information about the value Amazon EKS specifies for you, or constraints before specifying your own username, see [Creating access entries](https://docs.aws.amazon.com/eks/latest/userguide/access-entries.html#creating-access-entries) in the Amazon EKS User Guide. |

Response (`UpdateAccessEntryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `accessEntry` | [AccessEntry](shapes-1.md#accessentry) | body |  | The ARN of the IAM principal for the `AccessEntry`. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception)

### `UpdateAddon`

- Updates an Amazon EKS add-on.
- HTTP: `POST /clusters/{clusterName}/addons/{addonName}/update` (success 200)
- CLI: `aws eks update-addon`
- boto3: `update_addon` (client `eks`)
- IAM actions: `eks:UpdateAddon`, `iam:PassRole`

Request (`UpdateAddonRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | uri | yes | length 1..100; pattern `^[0-9A-Za-z][A-Za-z0-9\-_]*$` | The name of your cluster. |
| `addonName` | string | uri | yes |  | The name of the add-on. The name must match one of the names returned by [`ListAddons`](https://docs.aws.amazon.com/eks/latest/APIReference/API_ListAddons.html). |
| `addonVersion` | string | body | no |  | The version of the add-on. The version must match one of the versions returned by [`DescribeAddonVersions`](https://docs.aws.amazon.com/eks/latest/APIReference/API_DescribeAddonVersions.html). |
| `serviceAccountRoleArn` | string | body | no | length 1..255 | The Amazon Resource Name (ARN) of an existing IAM role to bind to the add-on's service account. The role must be assigned the IAM permissions required by the add-on. If you don't specify an existing IAM role, then the add-on uses the permissions assigned to the node IAM role. For more information, see [Amazon EKS node IAM role](https://docs.aws.amazon.com/eks/latest/userguide/create-node-role.html) in the Amazon EKS User Guide.<br>Note:<br>To specify an existing IAM role, you must have an IAM OpenID Connect (OIDC) provider created for your cluster. For more information, see [Enabling IAM roles for service accounts on your cluster](https://docs.aws.amazon.com/eks/latest/userguide/enable-iam-roles-for-service-accounts.html) in the Amazon EKS User Guide. |
| `resolveConflicts` | [ResolveConflicts](shapes-2.md#resolveconflicts) | body | no |  | How to resolve field value conflicts for an Amazon EKS add-on if you've changed a value from the Amazon EKS default value. Conflicts are handled based on the option you choose:<br>- None – Amazon EKS doesn't change the value. The update might fail.<br>- Overwrite – Amazon EKS overwrites the changed value back to the Amazon EKS default value.<br>- Preserve – Amazon EKS preserves the value. If you choose this option, we recommend that you test any field and value changes on a non-production cluster before updating the add-on on your production cluster. |
| `clientRequestToken` | string | body | no |  | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `configurationValues` | string | body | no |  | The set of configuration values for the add-on that's created. The values that you provide are validated against the schema returned by `DescribeAddonConfiguration`. |
| `podIdentityAssociations` | list<[AddonPodIdentityAssociations](shapes-1.md#addonpodidentityassociations)> | body | no |  | An array of EKS Pod Identity associations to be updated. Each association maps a Kubernetes service account to an IAM role. If this value is left blank, no change. If an empty array is provided, existing associations owned by the add-on are deleted.<br>For more information, see [Attach an IAM Role to an Amazon EKS add-on using EKS Pod Identity](https://docs.aws.amazon.com/eks/latest/userguide/add-ons-iam.html) in the Amazon EKS User Guide. |

Response (`UpdateAddonResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `update` | [Update](shapes-2.md#update) | body |  |  |

Errors: [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception)

### `UpdateCapability`

- Updates the configuration of a managed capability in your Amazon EKS cluster. You can update the IAM role, configuration settings, and delete propagation policy for a capability.<br>When you update a capability, Amazon EKS applies the changes and may restart capability components as needed. The capability remains available during the update process, but some operations may be temporarily unavailable.
- HTTP: `POST /clusters/{clusterName}/capabilities/{capabilityName}` (success 200)
- CLI: `aws eks update-capability`
- boto3: `update_capability` (client `eks`)
- IAM actions: `eks:UpdateCapability`, `iam:PassRole`

Request (`UpdateCapabilityRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | uri | yes |  | The name of the Amazon EKS cluster that contains the capability you want to update configuration for. |
| `capabilityName` | string | uri | yes |  | The name of the capability to update configuration for. |
| `roleArn` | string | body | no |  | The Amazon Resource Name (ARN) of the IAM role that the capability uses to interact with Amazon Web Services services. If you specify a new role ARN, the capability will start using the new role for all subsequent operations. |
| `configuration` | [UpdateCapabilityConfiguration](shapes-2.md#updatecapabilityconfiguration) | body | no |  | The updated configuration settings for the capability. You only need to specify the configuration parameters you want to change. For Argo CD capabilities, you can update RBAC role mappings and network access settings. |
| `clientRequestToken` | string | body | no |  | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. This token is valid for 24 hours after creation. |
| `deletePropagationPolicy` | [CapabilityDeletePropagationPolicy](shapes-1.md#capabilitydeletepropagationpolicy) | body | no |  | The updated delete propagation policy for the capability. Currently, the only supported value is `RETAIN`. |

Response (`UpdateCapabilityResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `update` | [Update](shapes-2.md#update) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception)

### `UpdateClusterConfig`

- Updates an Amazon EKS cluster configuration. Your cluster continues to function during the update. The response output includes an update ID that you can use to track the status of your cluster update with `DescribeUpdate`.<br>You can use this operation to do the following actions:<br>- You can use this API operation to enable or disable exporting the Kubernetes control plane logs for your cluster to CloudWatch Logs. By default, cluster control plane logs aren't exported to CloudWatch Logs. For more information, see [Amazon EKS Cluster control plane logs](https://docs.aws.amazon.com/eks/latest/userguide/control-plane-logs.html) in the Amazon EKS User Guide .<br>Note:<br>CloudWatch Logs ingestion, archive storage, and data scanning rates apply to exported control plane logs. For more information, see [CloudWatch Pricing](http://aws.amazon.com/cloudwatch/pricing/).<br>- You can also use this API operation to enable or disable public and private access to your cluster's Kubernetes API server endpoint. By default, public access is enabled, and private access is disabled. For more information, see [Cluster API server endpoint](https://docs.aws.amazon.com/eks/latest/userguide/cluster-endpoint.html) in the Amazon EKS User Guide .<br>- You can also use this API operation to choose different subnets and security groups for the cluster. You must specify at least two subnets that are in different Availability Zones. You can't change which VPC the subnets are from, the subnets must be in the same VPC as the subnets that the cluster was created with. For more information about the VPC requirements, see [https://docs.aws.amazon.com/eks/latest/userguide/network_reqs.html](https://docs.aws.amazon.com/eks/latest/userguide/network_reqs.html) in the Amazon EKS User Guide .<br>- You can also use this API operation to enable or disable ARC zonal shift. If zonal shift is enabled, Amazon Web Services configures zonal autoshift for the cluster.<br>- You can also use this API operation to add, change, or remove the configuration in the cluster for EKS Hybrid Nodes. To remove the configuration, use the `remoteNetworkConfig` key with an object containing both subkeys with empty arrays for each. Here is an inline example: `"remoteNetworkConfig": { "remoteNodeNetworks": [], "remotePodNetworks": [] }`.<br>Cluster updates are asynchronous, and they should finish within a few minutes. During an update, the cluster status moves to `UPDATING` (this status transition is eventually consistent). When the update is complete (either `Failed` or `Successful`), the cluster status moves to `Active`.
- HTTP: `POST /clusters/{name}/update-config` (success 200)
- CLI: `aws eks update-cluster-config`
- boto3: `update_cluster_config` (client `eks`)
- IAM actions: `eks:CreateAccessEntry`, `eks:UpdateClusterConfig`, `iam:PassRole`

Request (`UpdateClusterConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | uri | yes |  | The name of the Amazon EKS cluster to update. |
| `resourcesVpcConfig` | [VpcConfigRequest](shapes-2.md#vpcconfigrequest) | body | no |  | An object representing the VPC configuration to use for the cluster update. You can use this parameter to update the control plane egress mode, the subnets used by the cluster, the security groups, and the endpoint access settings. |
| `logging` | [Logging](shapes-1.md#logging) | body | no |  | Enable or disable exporting the Kubernetes control plane logs for your cluster to CloudWatch Logs . By default, cluster control plane logs aren't exported to CloudWatch Logs . For more information, see [Amazon EKS cluster control plane logs](https://docs.aws.amazon.com/eks/latest/userguide/control-plane-logs.html) in the Amazon EKS User Guide .<br>Note:<br>CloudWatch Logs ingestion, archive storage, and data scanning rates apply to exported control plane logs. For more information, see [CloudWatch Pricing](http://aws.amazon.com/cloudwatch/pricing/). |
| `clientRequestToken` | string | body | no |  | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `accessConfig` | [UpdateAccessConfigRequest](shapes-2.md#updateaccessconfigrequest) | body | no |  | The access configuration for the cluster. |
| `upgradePolicy` | [UpgradePolicyRequest](shapes-2.md#upgradepolicyrequest) | body | no |  | You can enable or disable extended support for clusters currently on standard support. You cannot disable extended support once it starts. You must enable extended support before your cluster exits standard support. |
| `zonalShiftConfig` | [ZonalShiftConfigRequest](shapes-2.md#zonalshiftconfigrequest) | body | no |  | Enable or disable ARC zonal shift for the cluster. If zonal shift is enabled, Amazon Web Services configures zonal autoshift for the cluster.<br>Zonal shift is a feature of Amazon Application Recovery Controller (ARC). ARC zonal shift is designed to be a temporary measure that allows you to move traffic for a resource away from an impaired AZ until the zonal shift expires or you cancel it. You can extend the zonal shift if necessary.<br>You can start a zonal shift for an EKS cluster, or you can allow Amazon Web Services to do it for you by enabling zonal autoshift. This shift updates the flow of east-to-west network traffic in your cluster to only consider network endpoints for Pods running on worker nodes in healthy AZs. Additionally, any ALB or NLB handling ingress traffic for applications in your EKS cluster will automatically route traffic to targets in the healthy AZs. For more information about zonal shift in EKS, see [Learn about Amazon Application Recovery Controller (ARC) Zonal Shift in Amazon EKS](https://docs.aws.amazon.com/eks/latest/userguide/zone-shift.html) in the Amazon EKS User Guide . |
| `computeConfig` | [ComputeConfigRequest](shapes-1.md#computeconfigrequest) | body | no |  | Update the configuration of the compute capability of your EKS Auto Mode cluster. For example, enable the capability. |
| `kubernetesNetworkConfig` | [KubernetesNetworkConfigRequest](shapes-1.md#kubernetesnetworkconfigrequest) | body | no |  |  |
| `storageConfig` | [StorageConfigRequest](shapes-2.md#storageconfigrequest) | body | no |  | Update the configuration of the block storage capability of your EKS Auto Mode cluster. For example, enable the capability. |
| `remoteNetworkConfig` | [RemoteNetworkConfigRequest](shapes-2.md#remotenetworkconfigrequest) | body | no |  |  |
| `deletionProtection` | boolean | body | no |  | Specifies whether to enable or disable deletion protection for the cluster. When enabled (`true`), the cluster cannot be deleted until deletion protection is explicitly disabled. When disabled (`false`), the cluster can be deleted normally. |
| `controlPlaneScalingConfig` | [ControlPlaneScalingConfig](shapes-2.md#controlplanescalingconfig) | body | no |  | The control plane scaling tier configuration. For more information, see EKS Provisioned Control Plane in the Amazon EKS User Guide. |
| `kubeApiServerConfig` | [KubeApiServerConfigRequest](shapes-2.md#kubeapiserverconfigrequest) | body | no |  | The Kubernetes API server configuration for the updated cluster. |
| `kubeSchedulerConfig` | [KubeSchedulerConfigRequest](shapes-2.md#kubeschedulerconfigrequest) | body | no |  | The Kubernetes scheduler configuration for the updated cluster. |
| `kubeControllerManagerConfig` | [KubeControllerManagerConfigRequest](shapes-2.md#kubecontrollermanagerconfigrequest) | body | no |  | The Kubernetes controller manager configuration for the updated cluster. |

Response (`UpdateClusterConfigResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `update` | [Update](shapes-2.md#update) | body |  |  |

Errors: [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `UpdateClusterVersion`

- Updates an Amazon EKS cluster to the specified Kubernetes version. Your cluster continues to function during the update. The response output includes an update ID that you can use to track the status of your cluster update with the [`DescribeUpdate`](https://docs.aws.amazon.com/eks/latest/APIReference/API_DescribeUpdate.html) API operation.<br>Cluster updates are asynchronous, and they should finish within a few minutes. During an update, the cluster status moves to `UPDATING` (this status transition is eventually consistent). When the update is complete (either `Failed` or `Successful`), the cluster status moves to `Active`.<br>If your cluster has managed node groups attached to it, all of your node groups' Kubernetes versions must match the cluster's Kubernetes version in order to update the cluster to a new Kubernetes version.
- HTTP: `POST /clusters/{name}/updates` (success 200)
- CLI: `aws eks update-cluster-version`
- boto3: `update_cluster_version` (client `eks`)
- IAM actions: `eks:UpdateClusterVersion`

Request (`UpdateClusterVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | uri | yes |  | The name of the Amazon EKS cluster to update. |
| `version` | string | body | yes |  | The desired Kubernetes version following a successful update. |
| `clientRequestToken` | string | body | no |  | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `force` | boolean | body | no | model default `false` | Set this value to `true` to override upgrade-blocking or rollback-blocking readiness checks when updating a cluster. |
| `rollbackConfig` | [RollbackConfig](shapes-2.md#rollbackconfig) | body | no |  | The rollback configuration for the cluster version rollback. |

Response (`UpdateClusterVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `update` | [Update](shapes-2.md#update) | body |  | The full description of the specified update |

Errors: [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `UpdateEksAnywhereSubscription`

- Update an EKS Anywhere Subscription. Only auto renewal and tags can be updated after subscription creation.
- HTTP: `POST /eks-anywhere-subscriptions/{id}` (success 200)
- CLI: `aws eks update-eks-anywhere-subscription`
- boto3: `update_eks_anywhere_subscription` (client `eks`)
- IAM actions: `eks:UpdateEksAnywhereSubscription`

Request (`UpdateEksAnywhereSubscriptionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes |  | The ID of the subscription. |
| `autoRenew` | boolean | body | yes | model default `false` | A boolean indicating whether or not to automatically renew the subscription. |
| `clientRequestToken` | string | body | no |  | Unique, case-sensitive identifier to ensure the idempotency of the request. |

Response (`UpdateEksAnywhereSubscriptionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `subscription` | [EksAnywhereSubscription](shapes-1.md#eksanywheresubscription) | body |  | The full description of the updated subscription. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception)

### `UpdateNodegroupConfig`

- Updates an Amazon EKS managed node group configuration. Your node group continues to function during the update. The response output includes an update ID that you can use to track the status of your node group update with the [`DescribeUpdate`](https://docs.aws.amazon.com/eks/latest/APIReference/API_DescribeUpdate.html) API operation. You can update the Kubernetes labels and taints for a node group and the scaling and version update configuration.
- HTTP: `POST /clusters/{clusterName}/node-groups/{nodegroupName}/update-config` (success 200)
- CLI: `aws eks update-nodegroup-config`
- boto3: `update_nodegroup_config` (client `eks`)
- IAM actions: `eks:UpdateNodegroupConfig`

Request (`UpdateNodegroupConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | uri | yes |  | The name of your cluster. |
| `nodegroupName` | string | uri | yes |  | The name of the managed node group to update. |
| `labels` | [UpdateLabelsPayload](shapes-2.md#updatelabelspayload) | body | no |  | The Kubernetes `labels` to apply to the nodes in the node group after the update. |
| `taints` | [UpdateTaintsPayload](shapes-2.md#updatetaintspayload) | body | no |  | The Kubernetes taints to be applied to the nodes in the node group after the update. For more information, see [Node taints on managed node groups](https://docs.aws.amazon.com/eks/latest/userguide/node-taints-managed-node-groups.html). |
| `scalingConfig` | [NodegroupScalingConfig](shapes-1.md#nodegroupscalingconfig) | body | no |  | The scaling configuration details for the Auto Scaling group after the update. |
| `updateConfig` | [NodegroupUpdateConfig](shapes-1.md#nodegroupupdateconfig) | body | no |  | The node group update configuration. |
| `nodeRepairConfig` | [NodeRepairConfig](shapes-2.md#noderepairconfig) | body | no |  | The node auto repair configuration for the node group. |
| `warmPoolConfig` | [WarmPoolConfig](shapes-2.md#warmpoolconfig) | body | no |  | The warm pool configuration to apply to the node group. You can use this to add a warm pool to an existing node group or modify the settings of an existing warm pool. |
| `clientRequestToken` | string | body | no |  | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`UpdateNodegroupConfigResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `update` | [Update](shapes-2.md#update) | body |  |  |

Errors: [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception)

### `UpdateNodegroupVersion`

- Updates the Kubernetes version or AMI version of an Amazon EKS managed node group.<br>You can update a node group using a launch template only if the node group was originally deployed with a launch template. Additionally, the launch template ID or name must match what was used when the node group was created. You can update the launch template version with necessary changes.<br>If you need to update a custom AMI in a node group that was deployed with a launch template, then update your custom AMI, specify the new ID in a new version of the launch template, and then update the node group to the new version of the launch template.<br>If you update without a launch template, then you can update to the latest available AMI version of a node group's current Kubernetes version by not specifying a Kubernetes version in the request. You can update to the latest AMI version of your cluster's current Kubernetes version by specifying your cluster's Kubernetes version in the request. For information about Linux versions, see [Amazon EKS optimized Amazon Linux AMI versions](https://docs.aws.amazon.com/eks/latest/userguide/eks-linux-ami-versions.html) in the Amazon EKS User Guide. For information about Windows versions, see [Amazon EKS optimized Windows AMI versions](https://docs.aws.amazon.com/eks/latest/userguide/eks-ami-versions-windows.html) in the Amazon EKS User Guide.<br>You cannot roll back a node group to an earlier Kubernetes version or AMI version.<br>When a node in a managed node group is terminated due to a scaling action or update, every `Pod` on that node is drained first. Amazon EKS attempts to drain the nodes gracefully and will fail if it is unable to do so. You can `force` the update if Amazon EKS is unable to drain the nodes as a result of a `Pod` disruption budget issue.
- HTTP: `POST /clusters/{clusterName}/node-groups/{nodegroupName}/update-version` (success 200)
- CLI: `aws eks update-nodegroup-version`
- boto3: `update_nodegroup_version` (client `eks`)
- IAM actions: `eks:UpdateNodegroupVersion`

Request (`UpdateNodegroupVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | uri | yes |  | The name of your cluster. |
| `nodegroupName` | string | uri | yes |  | The name of the managed node group to update. |
| `version` | string | body | no |  | The Kubernetes version to update to. If no version is specified, then the node group will be updated to match the cluster's current Kubernetes version, and the latest available AMI for that version will be used. You can also specify the Kubernetes version of the cluster to update the node group to the latest AMI version of the cluster's Kubernetes version. If you specify `launchTemplate`, and your launch template uses a custom AMI, then don't specify `version`, or the node group update will fail. For more information about using launch templates with Amazon EKS, see [Customizing managed nodes with launch templates](https://docs.aws.amazon.com/eks/latest/userguide/launch-templates.html) in the Amazon EKS User Guide. |
| `releaseVersion` | string | body | no |  | The AMI version of the Amazon EKS optimized AMI to use for the update. By default, the latest available AMI version for the node group's Kubernetes version is used. For information about Linux versions, see [Amazon EKS optimized Amazon Linux AMI versions](https://docs.aws.amazon.com/eks/latest/userguide/eks-linux-ami-versions.html) in the Amazon EKS User Guide. Amazon EKS managed node groups support the November 2022 and later releases of the Windows AMIs. For information about Windows versions, see [Amazon EKS optimized Windows AMI versions](https://docs.aws.amazon.com/eks/latest/userguide/eks-ami-versions-windows.html) in the Amazon EKS User Guide.<br>If you specify `launchTemplate`, and your launch template uses a custom AMI, then don't specify `releaseVersion`, or the node group update will fail. For more information about using launch templates with Amazon EKS, see [Customizing managed nodes with launch templates](https://docs.aws.amazon.com/eks/latest/userguide/launch-templates.html) in the Amazon EKS User Guide. |
| `launchTemplate` | [LaunchTemplateSpecification](shapes-1.md#launchtemplatespecification) | body | no |  | An object representing a node group's launch template specification. You can only update a node group using a launch template if the node group was originally deployed with a launch template. When updating, you must specify the same launch template ID or name that was used to create the node group. |
| `force` | boolean | body | no | model default `false` | Force the update if any `Pod` on the existing node group can't be drained due to a `Pod` disruption budget issue. If an update fails because all Pods can't be drained, you can force the update after it fails to terminate the old node whether or not any `Pod` is running on the node. |
| `clientRequestToken` | string | body | no |  | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`UpdateNodegroupVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `update` | [Update](shapes-2.md#update) | body |  |  |

Errors: [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception)

### `UpdatePodIdentityAssociation`

- Updates a EKS Pod Identity association. In an update, you can change the IAM role, the target IAM role, `disableSessionTags`, or `workloadIdentityConfig`. You must change at least one of these in an update. An association can't be moved between clusters, namespaces, or service accounts. If you need to edit the namespace or service account, you need to delete the association and then create a new association with your desired settings.<br>Similar to Amazon Web Services IAM behavior, EKS Pod Identity associations are eventually consistent, and may take several seconds to be effective after the initial API call returns successfully. You must design your applications to account for these potential delays. We recommend that you don’t include association create/updates in the critical, high-availability code paths of your application. Instead, make changes in a separate initialization or setup routine that you run less frequently.<br>You can set a target IAM role in the same or a different account for advanced scenarios. With a target role, EKS Pod Identity automatically performs two role assumptions in sequence: first assuming the role in the association that is in this account, then using those credentials to assume the target IAM role. This process provides your Pod with temporary credentials that have the permissions defined in the target role, allowing secure access to resources in another Amazon Web Services account.
- HTTP: `POST /clusters/{clusterName}/pod-identity-associations/{associationId}` (success 200)
- CLI: `aws eks update-pod-identity-association`
- boto3: `update_pod_identity_association` (client `eks`)
- IAM actions: `eks:UpdatePodIdentityAssociation`, `iam:PassRole`, `iam:PassWorkloadIdentityTemplate`

Request (`UpdatePodIdentityAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | uri | yes |  | The name of the cluster that you want to update the association in. |
| `associationId` | string | uri | yes |  | The ID of the association to be updated. |
| `roleArn` | string | body | no |  | The new IAM role to change in the association. |
| `clientRequestToken` | string | body | no |  | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `disableSessionTags` | boolean | body | no |  | Disable the automatic sessions tags that are appended by EKS Pod Identity.<br>EKS Pod Identity adds a pre-defined set of session tags when it assumes the role. You can use these tags to author a single role that can work across resources by allowing access to Amazon Web Services resources based on matching tags. By default, EKS Pod Identity attaches six tags, including tags for cluster name, namespace, and service account name. For the list of tags added by EKS Pod Identity, see [List of session tags added by EKS Pod Identity](https://docs.aws.amazon.com/eks/latest/userguide/pod-id-abac.html#pod-id-abac-tags) in the Amazon EKS User Guide.<br>Amazon Web Services compresses inline session policies, managed policy ARNs, and session tags into a packed binary format that has a separate limit. If you receive a `PackedPolicyTooLarge` error indicating the packed binary format has exceeded the size limit, you can attempt to reduce the size by disabling the session tags added by EKS Pod Identity. |
| `targetRoleArn` | string | body | no |  | The Amazon Resource Name (ARN) of the target IAM role to associate with the service account. This role is assumed by using the EKS Pod Identity association role, then the credentials for this role are injected into the Pod.<br>When you run applications on Amazon EKS, your application might need to access Amazon Web Services resources from a different role that exists in the same or different Amazon Web Services account. For example, your application running in “Account A” might need to access resources, such as buckets in “Account B” or within “Account A” itself. You can create a association to access Amazon Web Services resources in “Account B” by creating two IAM roles: a role in “Account A” and a role in “Account B” (which can be the same or different account), each with the necessary trust and permission policies. After you provide these roles in the IAM role and Target IAM role fields, EKS will perform role chaining to ensure your application gets the required permissions. This means Role A will assume Role B, allowing your Pods to securely access resources like S3 buckets in the target account. |
| `policy` | string | body | no |  | An optional IAM policy in JSON format (as an escaped string) that applies additional restrictions to this pod identity association beyond the IAM policies attached to the IAM role. This policy is applied as the intersection of the role's policies and this policy, allowing you to reduce the permissions that applications in the pods can use. Use this policy to enforce least privilege access while still leveraging a shared IAM role across multiple applications.<br>Important considerations<br>- Session tags: When using this policy, `disableSessionTags` must be set to `true`.<br>- Target role permissions: If you specify both a `TargetRoleArn` and a policy, the policy restrictions apply only to the target role's permissions, not to the initial role used for assuming the target role. |
| `workloadIdentityConfig` | [WorkloadIdentityConfigRequest](shapes-2.md#workloadidentityconfigrequest) | body | no |  | The workload identity configuration to change on the association. Omit a member to keep its current value. To change the template or provider, provide both ARNs, even if only one changes. Changing the ARNs doesn't change `enabled`.<br>- Enable: Set `enabled` to `true`. Provide `templateArn` and `providerArn` unless the association already has them. The trust policy of the IAM role must allow `sts:SetContext`. Workload identity applies only to Pods that are created after it's enabled. Recreate existing Pods to have them receive the identity.<br>- Disable: Set `enabled` to `false`. The association keeps its ARNs, so you can enable workload identity again without providing them.<br>- Clear the ARNs: Set `templateArn` and `providerArn` to an empty string. You can do this only while workload identity is disabled, or in the same request that disables it.<br>You can't use `targetRoleArn` while workload identity is enabled. To switch to workload identity, set `enabled` to `true` and clear `targetRoleArn` in the same request. To switch back, set `enabled` to `false` and set `targetRoleArn` in the same request.<br>Changes to workload identity can take several hours to take effect. Workloads that are already running might continue to receive new workload identities until their current session expires, and identities that were already issued remain valid until they expire. |

Response (`UpdatePodIdentityAssociationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `association` | [PodIdentityAssociation](shapes-2.md#podidentityassociation) | body |  | The full description of the association that was updated. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/eks/service/2017-11-01/eks-2017-11-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_eks.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/eks/2017-11-01/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/eks/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
