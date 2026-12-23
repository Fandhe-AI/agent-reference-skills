---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/eks/service/2017-11-01/eks-2017-11-01.json
---

# Amazon Elastic Kubernetes Service data types (eks) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `eks`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/eks/service/2017-11-01/eks-2017-11-01.json#L4768-L4781 (shape `ControlPlaneScalingConfig`, lines 4768-4781 of the model file, verbatim):

```json
    "com.amazonaws.eks#ControlPlaneScalingConfig": {
      "type": "structure",
      "members": {
        "tier": {
          "target": "com.amazonaws.eks#ProvisionedControlPlaneTier",
          "traits": {
            "smithy.api#documentation": "<p>The control plane scaling tier configuration. Available options are <code>standard</code>, <code>tier-xl</code>, <code>tier-2xl</code>, <code>tier-4xl, or tier-8xl</code>. For more information, see EKS Provisioned Control Plane in the Amazon EKS User Guide.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The control plane scaling tier configuration. For more information, see EKS Provisioned Control Plane in the Amazon EKS User Guide.</p>"
      }
    },
```

## Options / Props

### ArgoCdConfigRequest

- Kind: structure
- Configuration settings for an Argo CD capability. This includes the Kubernetes namespace, IAM Identity CenterIAM; Identity Center integration, RBAC role mappings, and network access configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `namespace` | string | no |  | The Kubernetes namespace where Argo CD resources will be created. If not specified, the default namespace is used. |
| `awsIdc` | [ArgoCdAwsIdcConfigRequest](shapes-1.md#argocdawsidcconfigrequest) | yes |  | Configuration for IAM Identity CenterIAM; Identity Center integration. When configured, users can authenticate to Argo CD using their IAM Identity CenterIAM; Identity Center credentials. |
| `rbacRoleMappings` | list<[ArgoCdRoleMapping](shapes-2.md#argocdrolemapping)> | no |  | A list of role mappings that define which IAM Identity CenterIAM; Identity Center users or groups have which Argo CD roles. Each mapping associates an Argo CD role (`ADMIN`, `EDITOR`, or `VIEWER`) with one or more IAM Identity CenterIAM; Identity Center identities. |
| `networkAccess` | [ArgoCdNetworkAccessConfigRequest](shapes-1.md#argocdnetworkaccessconfigrequest) | no |  | Configuration for network access to the Argo CD capability's managed API server endpoint. By default, the Argo CD server is accessible via a public endpoint. You can optionally specify one or more VPC endpoint IDs to enable private connectivity from your VPCs. When VPC endpoints are configured, public access is blocked and the Argo CD server is only accessible through the specified VPC endpoints. |
| `endpointPrefix` | string | no | length 1..50; pattern `^[a-z0-9]([a-z0-9-]*[a-z0-9])?$` | An optional prefix used to construct the hostname of the Argo CD server endpoint. If not specified, Amazon EKS automatically generates the endpoint. This value can't be changed after the capability is created. |

### ArgoCdConfigResponse

- Kind: structure
- The response object containing Argo CD configuration details, including the server URL that you use to access the Argo CD web interface and API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `namespace` | string | no |  | The Kubernetes namespace where Argo CD resources are monitored by your Argo CD Capability. |
| `awsIdc` | [ArgoCdAwsIdcConfigResponse](shapes-1.md#argocdawsidcconfigresponse) | no |  | The IAM Identity CenterIAM; Identity Center integration configuration. |
| `rbacRoleMappings` | list<[ArgoCdRoleMapping](shapes-2.md#argocdrolemapping)> | no |  | The list of role mappings that define which IAM Identity CenterIAM; Identity Center users or groups have which Argo CD roles. |
| `networkAccess` | [ArgoCdNetworkAccessConfigResponse](shapes-1.md#argocdnetworkaccessconfigresponse) | no |  | The network access configuration for the Argo CD capability's managed API server endpoint. If VPC endpoint IDs are specified, public access is blocked and the Argo CD server is only accessible through the specified VPC endpoints. |
| `serverUrl` | string | no |  | The URL of the Argo CD server. Use this URL to access the Argo CD web interface and API. |
| `endpointPrefix` | string | no | length 1..50; pattern `^[a-z0-9]([a-z0-9-]*[a-z0-9])?$` | The prefix that was configured for the hostname of the Argo CD server endpoint when the capability was created. |

### ArgoCdRoleMapping

- Kind: structure
- A mapping between an Argo CD role and IAM Identity CenterIAM; Identity Center identities. This defines which users or groups have specific permissions in Argo CD.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `role` | [ArgoCdRole](shapes-1.md#argocdrole) | yes |  | The Argo CD role to assign. Valid values are:<br>- `ADMIN` – Full administrative access to Argo CD.<br>- `EDITOR` – Edit access to Argo CD resources.<br>- `VIEWER` – Read-only access to Argo CD resources. |
| `identities` | list<[SsoIdentity](shapes-2.md#ssoidentity)> | yes |  | A list of IAM Identity CenterIAM; Identity Center identities (users or groups) that should be assigned this Argo CD role. |

### Capability

- Kind: structure
- An object representing a managed capability in an Amazon EKS cluster. This includes all configuration, status, and health information for the capability.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `capabilityName` | string | no |  | The unique name of the capability within the cluster. |
| `arn` | string | no |  | The Amazon Resource Name (ARN) of the capability. |
| `clusterName` | string | no |  | The name of the Amazon EKS cluster that contains this capability. |
| `type` | [CapabilityType](shapes-1.md#capabilitytype) | no |  | The type of capability. Valid values are `ACK`, `ARGOCD`, or `KRO`. |
| `roleArn` | string | no |  | The Amazon Resource Name (ARN) of the IAM role that the capability uses to interact with Amazon Web Services services. |
| `status` | [CapabilityStatus](shapes-1.md#capabilitystatus) | no |  | The current status of the capability. Valid values include:<br>- `CREATING` – The capability is being created.<br>- `ACTIVE` – The capability is running and available.<br>- `UPDATING` – The capability is being updated.<br>- `DELETING` – The capability is being deleted.<br>- `CREATE_FAILED` – The capability creation failed.<br>- `UPDATE_FAILED` – The capability update failed.<br>- `DELETE_FAILED` – The capability deletion failed. |
| `version` | string | no |  | The version of the capability software that is currently running. |
| `configuration` | [CapabilityConfigurationResponse](shapes-2.md#capabilityconfigurationresponse) | no |  | The configuration settings for the capability. The structure varies depending on the capability type. |
| `tags` | map<string, string> | no | length 1..50 |  |
| `health` | [CapabilityHealth](shapes-1.md#capabilityhealth) | no |  | Health information for the capability, including any issues that may be affecting its operation. |
| `createdAt` | timestamp | no |  | The Unix epoch timestamp in seconds for when the capability was created. |
| `modifiedAt` | timestamp | no |  | The Unix epoch timestamp in seconds for when the capability was last modified. |
| `deletePropagationPolicy` | [CapabilityDeletePropagationPolicy](shapes-1.md#capabilitydeletepropagationpolicy) | no |  | The delete propagation policy for the capability. Currently, the only supported value is `RETAIN`, which keeps all resources managed by the capability when the capability is deleted. |

### CapabilityConfigurationRequest

- Kind: structure
- Configuration settings for a capability. The structure of this object varies depending on the capability type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `argoCd` | [ArgoCdConfigRequest](shapes-2.md#argocdconfigrequest) | no |  | Configuration settings specific to Argo CD capabilities. This field is only used when creating or updating an Argo CD capability. |
| `ack` | [AckConfigRequest](shapes-1.md#ackconfigrequest) | no |  | Configuration settings specific to ACK (Amazon Web Services Controllers for Kubernetes) capabilities. This field is only used when creating or updating an ACK capability. |

### CapabilityConfigurationResponse

- Kind: structure
- The response object containing capability configuration details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `argoCd` | [ArgoCdConfigResponse](shapes-2.md#argocdconfigresponse) | no |  | Configuration settings for an Argo CD capability, including the server URL and other Argo CD-specific settings. |
| `ack` | [AckConfigResponse](shapes-1.md#ackconfigresponse) | no |  | Configuration settings for an ACK (Amazon Web Services Controllers for Kubernetes) capability, including the cross-namespace reference setting and the list of disabled services. |

### Cluster

- Kind: structure
- An object representing an Amazon EKS cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of your cluster. |
| `arn` | string | no |  | The Amazon Resource Name (ARN) of the cluster. |
| `createdAt` | timestamp | no |  | The Unix epoch timestamp at object creation. |
| `version` | string | no |  | The Kubernetes server version for the cluster. |
| `endpoint` | string | no |  | The endpoint for your Kubernetes API server. |
| `roleArn` | string | no |  | The Amazon Resource Name (ARN) of the IAM role that provides permissions for the Kubernetes control plane to make calls to Amazon Web Services API operations on your behalf. |
| `resourcesVpcConfig` | [VpcConfigResponse](shapes-2.md#vpcconfigresponse) | no |  | The VPC configuration used by the cluster control plane. Amazon EKS VPC resources have specific requirements to work properly with Kubernetes. For more information, see [Cluster VPC considerations](https://docs.aws.amazon.com/eks/latest/userguide/network_reqs.html) and [Cluster security group considerations](https://docs.aws.amazon.com/eks/latest/userguide/sec-group-reqs.html) in the Amazon EKS User Guide. |
| `kubernetesNetworkConfig` | [KubernetesNetworkConfigResponse](shapes-1.md#kubernetesnetworkconfigresponse) | no |  | The Kubernetes network configuration for the cluster. |
| `logging` | [Logging](shapes-1.md#logging) | no |  | The logging configuration for your cluster. |
| `identity` | [Identity](shapes-2.md#identity) | no |  | The identity provider information for the cluster. |
| `status` | [ClusterStatus](shapes-1.md#clusterstatus) | no |  | The current status of the cluster. |
| `certificateAuthority` | [Certificate](shapes-1.md#certificate) | no |  | The `certificate-authority-data` for your cluster. |
| `clientRequestToken` | string | no |  | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `platformVersion` | string | no |  | The platform version of your Amazon EKS cluster. For more information about clusters deployed on the Amazon Web Services Cloud, see [Platform versions](https://docs.aws.amazon.com/eks/latest/userguide/platform-versions.html) in the Amazon EKS User Guide . For more information about local clusters deployed on an Outpost, see [Amazon EKS local cluster platform versions](https://docs.aws.amazon.com/eks/latest/userguide/eks-outposts-platform-versions.html) in the Amazon EKS User Guide . |
| `tags` | map<string, string> | no | length 1..50 | Metadata that assists with categorization and organization. Each tag consists of a key and an optional value. You define both. Tags don't propagate to any other cluster or Amazon Web Services resources. |
| `encryptionConfig` | list<[EncryptionConfig](shapes-2.md#encryptionconfig)> | no | length 0..1 | The encryption configuration for the cluster. |
| `connectorConfig` | [ConnectorConfigResponse](shapes-1.md#connectorconfigresponse) | no |  | The configuration used to connect to a cluster for registration. |
| `id` | string | no |  | The ID of your local Amazon EKS cluster on an Amazon Web Services Outpost. This property isn't available for an Amazon EKS cluster on the Amazon Web Services cloud. |
| `health` | [ClusterHealth](shapes-1.md#clusterhealth) | no |  | An object representing the health of your Amazon EKS cluster. |
| `outpostConfig` | [OutpostConfigResponse](shapes-2.md#outpostconfigresponse) | no |  | An object representing the configuration of your local Amazon EKS cluster on an Amazon Web Services Outpost. This object isn't available for clusters on the Amazon Web Services cloud. |
| `accessConfig` | [AccessConfigResponse](shapes-1.md#accessconfigresponse) | no |  | The access configuration for the cluster. |
| `upgradePolicy` | [UpgradePolicyResponse](shapes-2.md#upgradepolicyresponse) | no |  | This value indicates if extended support is enabled or disabled for the cluster.<br>[Learn more about EKS Extended Support in the Amazon EKS User Guide.](https://docs.aws.amazon.com/eks/latest/userguide/extended-support-control.html) |
| `zonalShiftConfig` | [ZonalShiftConfigResponse](shapes-2.md#zonalshiftconfigresponse) | no |  | The configuration for zonal shift for the cluster. |
| `remoteNetworkConfig` | [RemoteNetworkConfigResponse](shapes-2.md#remotenetworkconfigresponse) | no |  | The configuration in the cluster for EKS Hybrid Nodes. You can add, change, or remove this configuration after the cluster is created. |
| `computeConfig` | [ComputeConfigResponse](shapes-1.md#computeconfigresponse) | no |  | Indicates the current configuration of the compute capability on your EKS Auto Mode cluster. For example, if the capability is enabled or disabled. If the compute capability is enabled, EKS Auto Mode will create and delete EC2 Managed Instances in your Amazon Web Services account. For more information, see EKS Auto Mode compute capability in the Amazon EKS User Guide. |
| `storageConfig` | [StorageConfigResponse](shapes-2.md#storageconfigresponse) | no |  | Indicates the current configuration of the block storage capability on your EKS Auto Mode cluster. For example, if the capability is enabled or disabled. If the block storage capability is enabled, EKS Auto Mode will create and delete EBS volumes in your Amazon Web Services account. For more information, see EKS Auto Mode block storage capability in the Amazon EKS User Guide. |
| `deletionProtection` | boolean | no |  | The current deletion protection setting for the cluster. When `true`, deletion protection is enabled and the cluster cannot be deleted until protection is disabled. When `false`, the cluster can be deleted normally. This setting only applies to clusters in an active state. |
| `controlPlaneScalingConfig` | [ControlPlaneScalingConfig](shapes-2.md#controlplanescalingconfig) | no |  | The control plane scaling tier configuration. For more information, see EKS Provisioned Control Plane in the Amazon EKS User Guide. |
| `kubeApiServerConfig` | [KubeApiServerConfigResponse](shapes-2.md#kubeapiserverconfigresponse) | no |  | The Kubernetes API server configuration for the cluster. |
| `kubeSchedulerConfig` | [KubeSchedulerConfigResponse](shapes-2.md#kubeschedulerconfigresponse) | no |  | The Kubernetes scheduler configuration for the cluster. |
| `kubeControllerManagerConfig` | [KubeControllerManagerConfigResponse](shapes-2.md#kubecontrollermanagerconfigresponse) | no |  | The Kubernetes controller manager configuration for the cluster. |

### ClusterVersionInformation

- Kind: structure
- Contains details about a specific EKS cluster version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterVersion` | string | no |  | The Kubernetes version for the cluster. |
| `clusterType` | string | no |  | The type of cluster this version is for. |
| `defaultPlatformVersion` | string | no |  | Default platform version for this Kubernetes version. |
| `defaultVersion` | boolean | no | model default `false` | Indicates if this is a default version. |
| `releaseDate` | timestamp | no |  | The release date of this cluster version. |
| `endOfStandardSupportDate` | timestamp | no |  | Date when standard support ends for this version. |
| `endOfExtendedSupportDate` | timestamp | no |  | Date when extended support ends for this version. |
| `status` | [ClusterVersionStatus](shapes-1.md#clusterversionstatus) | no |  | Important:<br>This field is deprecated. Use `versionStatus` instead, as that field matches for input and output of this action.<br>Current status of this cluster version. |
| `versionStatus` | [VersionStatus](shapes-2.md#versionstatus) | no |  | Current status of this cluster version. |
| `kubernetesPatchVersion` | string | no |  | The patch version of Kubernetes for this cluster version. |
| `controlPlaneScalingTiers` | list<[ControlPlaneScalingTierInfo](shapes-2.md#controlplanescalingtierinfo)> | no | length 0..10 | The available provisioned control plane scaling tiers and their capabilities for this Kubernetes version. |
| `controlPlaneComponentConfig` | [ControlPlaneConfigInfo](shapes-2.md#controlplaneconfiginfo) | no |  | The default control plane component configuration and constraints for this Kubernetes version. |

### ControlPlaneConfigInfo

- Kind: structure
- The control plane component configuration defaults and constraints.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `kubeApiServerConfig` | [KubeApiServerVersionConfig](shapes-2.md#kubeapiserverversionconfig) | no |  | The Kubernetes API server configuration defaults and constraints. |
| `kubeSchedulerConfig` | [KubeSchedulerVersionConfig](shapes-2.md#kubeschedulerversionconfig) | no |  | The Kubernetes scheduler configuration defaults and constraints. |
| `kubeControllerManagerConfig` | [KubeControllerManagerVersionConfig](shapes-2.md#kubecontrollermanagerversionconfig) | no |  | The Kubernetes controller manager configuration defaults and constraints. |

### ControlPlanePlacementRequest

- Kind: structure
- The placement configuration for all the control plane instances of your local Amazon EKS cluster on an Amazon Web Services Outpost. For more information, see [Capacity considerations](https://docs.aws.amazon.com/eks/latest/userguide/eks-outposts-capacity-considerations.html) in the Amazon EKS User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `groupName` | string | no |  | The name of the placement group for the Kubernetes control plane instances. This setting can't be changed after cluster creation. |
| `spreadLevel` | [SpreadLevel](shapes-2.md#spreadlevel) | no |  | Optional parameter to specify the placement group spread level for control plane instances. If not provided, Amazon EKS will deploy control plane instances without a placement group. |

### ControlPlanePlacementResponse

- Kind: structure
- The placement configuration for all the control plane instances of your local Amazon EKS cluster on an Amazon Web Services Outpost. For more information, see [Capacity considerations](https://docs.aws.amazon.com/eks/latest/userguide/eks-outposts-capacity-considerations.html) in the Amazon EKS User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `groupName` | string | no |  | The name of the placement group for the Kubernetes control plane instances. |
| `spreadLevel` | [SpreadLevel](shapes-2.md#spreadlevel) | no |  | The spread level used with the placement group for control plane instances on your local Amazon EKS cluster on Amazon Web Services Outposts. |

### ControlPlaneScalingConfig

- Kind: structure
- The control plane scaling tier configuration. For more information, see EKS Provisioned Control Plane in the Amazon EKS User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tier` | [ProvisionedControlPlaneTier](shapes-2.md#provisionedcontrolplanetier) | no |  | The control plane scaling tier configuration. Available options are `standard`, `tier-xl`, `tier-2xl`, `tier-4xl, or tier-8xl`. For more information, see EKS Provisioned Control Plane in the Amazon EKS User Guide. |

### ControlPlaneScalingTierInfo

- Kind: structure
- Information about a provisioned control plane scaling tier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tierName` | string | no |  | The name of the scaling tier. |
| `apiRequestConcurrency` | integer | no |  | The maximum API request concurrency supported by this tier. |
| `podSchedulingRatePerSecond` | integer | no |  | The maximum pod scheduling rate per second supported by this tier. |
| `clusterDatabaseSizeGb` | integer | no |  | The maximum cluster database size in GB supported by this tier. |
| `controlPlaneComponentConfigOverrides` | [ControlPlaneConfigInfo](shapes-2.md#controlplaneconfiginfo) | no |  | The control plane component configuration overrides specific to this scaling tier. |

### EncryptionConfig

- Kind: structure
- The encryption configuration for the cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resources` | list<string> | no | deprecated: Deprecated. Amazon EKS encrypts all Kubernetes API data by default, so this value no longer determines which resources are encrypted. | Important:<br>Amazon EKS encrypts all Kubernetes API data with envelope encryption by default for clusters running Kubernetes version 1.28 or higher, so this field no longer affects which resources are encrypted.<br>Specifies the resources to be encrypted. The only supported value is `secrets`. |
| `provider` | [Provider](shapes-2.md#provider) | no |  | Key Management Service (KMS) key. Either the ARN or the alias can be used. |

### EtcdPlacementRequest

- Kind: structure
- The placement configuration for the etcd instances of your local Amazon EKS cluster on an Amazon Web Services Outpost. For more information, see [Capacity considerations](https://docs.aws.amazon.com/eks/latest/userguide/eks-outposts-capacity-considerations.html) in the Amazon EKS User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spreadLevel` | [SpreadLevel](shapes-2.md#spreadlevel) | no |  | Optional parameter to specify the placement group spread level for etcd instances. If not provided, Amazon EKS will deploy etcd instances without a placement group. |

### EtcdPlacementResponse

- Kind: structure
- The placement configuration for the etcd instances of your local Amazon EKS cluster on an Amazon Web Services Outpost. For more information, see [Capacity considerations](https://docs.aws.amazon.com/eks/latest/userguide/eks-outposts-capacity-considerations.html) in the Amazon EKS User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spreadLevel` | [SpreadLevel](shapes-2.md#spreadlevel) | no |  | The spread level used with the placement group for etcd instances on your local Amazon EKS cluster on Amazon Web Services Outposts. |

### Identity

- Kind: structure
- An object representing an identity provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oidc` | [OIDC](shapes-2.md#oidc) | no |  | An object representing the [OpenID Connect](https://openid.net/connect/) identity provider information. |

### IdentityProviderConfigResponse

- Kind: structure
- The full description of your identity configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oidc` | [OidcIdentityProviderConfig](shapes-2.md#oidcidentityproviderconfig) | no |  | An object representing an OpenID Connect (OIDC) identity provider configuration. |

### KubeApiServerConfigRequest

- Kind: structure
- The configuration for the Kubernetes API server on an Amazon EKS cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventTtl` | string | no |  | The duration that Kubernetes events are retained. Valid values are single-unit durations such as `30m` or `1h`. |
| `serviceNodePortRange` | [ServiceNodePortRange](shapes-2.md#servicenodeportrange) | no |  | The port range for NodePort services. |

### KubeApiServerConfigResponse

- Kind: structure
- The Kubernetes API server configuration for an Amazon EKS cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventTtl` | string | no |  | The duration that Kubernetes events are retained. |
| `serviceNodePortRange` | [ServiceNodePortRange](shapes-2.md#servicenodeportrange) | no |  | The port range for NodePort services. |

### KubeApiServerVersionConfig

- Kind: structure
- The Kubernetes API server version-specific configuration defaults and constraints.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventTtl` | [DurationParameterConfig](shapes-1.md#durationparameterconfig) | no |  | The event TTL configuration with default value and constraints. |
| `serviceNodePortRange` | [PortRangeParameterConfig](shapes-2.md#portrangeparameterconfig) | no |  | The service node port range configuration with default value and constraints. |

### KubeControllerManagerConfigRequest

- Kind: structure
- The configuration for the Kubernetes controller manager on an Amazon EKS cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `podGcControllerConfig` | [PodGcControllerConfigRequest](shapes-2.md#podgccontrollerconfigrequest) | no |  | The pod garbage collection controller configuration. |
| `horizontalPodAutoscalerControllerConfig` | [HorizontalPodAutoscalerControllerConfigRequest](shapes-1.md#horizontalpodautoscalercontrollerconfigrequest) | no |  | The horizontal pod autoscaler controller configuration. |

### KubeControllerManagerConfigResponse

- Kind: structure
- The Kubernetes controller manager configuration for an Amazon EKS cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `podGcControllerConfig` | [PodGcControllerConfigResponse](shapes-2.md#podgccontrollerconfigresponse) | no |  | The pod garbage collection controller configuration. |
| `horizontalPodAutoscalerControllerConfig` | [HorizontalPodAutoscalerControllerConfigResponse](shapes-1.md#horizontalpodautoscalercontrollerconfigresponse) | no |  | The horizontal pod autoscaler controller configuration. |

### KubeControllerManagerVersionConfig

- Kind: structure
- The Kubernetes controller manager version-specific configuration defaults and constraints.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `podGcControllerConfig` | [PodGcControllerVersionConfig](shapes-2.md#podgccontrollerversionconfig) | no |  | The pod garbage collection controller configuration with default value and constraints. |
| `horizontalPodAutoscalerControllerConfig` | [HorizontalPodAutoscalerControllerVersionConfig](shapes-1.md#horizontalpodautoscalercontrollerversionconfig) | no |  | The horizontal pod autoscaler controller configuration with default value and constraints. |

### KubeSchedulerConfigRequest

- Kind: structure
- The configuration for the Kubernetes scheduler on an Amazon EKS cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nodeResourcesFit` | [NodeResourcesFitConfig](shapes-2.md#noderesourcesfitconfig) | no |  | The node resource fit scoring configuration for the scheduler. |

### KubeSchedulerConfigResponse

- Kind: structure
- The Kubernetes scheduler configuration for an Amazon EKS cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nodeResourcesFit` | [NodeResourcesFitConfig](shapes-2.md#noderesourcesfitconfig) | no |  | The node resource fit scoring configuration for the scheduler. |

### KubeSchedulerVersionConfig

- Kind: structure
- The Kubernetes scheduler version-specific configuration defaults and constraints.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nodeResourcesFit` | [NodeResourcesFitVersionConfig](shapes-2.md#noderesourcesfitversionconfig) | no |  | The NodeResourcesFit configuration with default value and constraints. |

### NodeRepairConfig

- Kind: structure
- The node auto repair configuration for the node group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | no |  | Specifies whether to enable node auto repair for the node group. Node auto repair is disabled by default. |
| `maxUnhealthyNodeThresholdCount` | integer | no | range 1.. | Specify a count threshold of unhealthy nodes, above which node auto repair actions will stop. When using this, you cannot also set `maxUnhealthyNodeThresholdPercentage` at the same time. |
| `maxUnhealthyNodeThresholdPercentage` | integer | no | range 1..100 | Specify a percentage threshold of unhealthy nodes, above which node auto repair actions will stop. When using this, you cannot also set `maxUnhealthyNodeThresholdCount` at the same time. |
| `maxParallelNodesRepairedCount` | integer | no | range 1.. | Specify the maximum number of nodes that can be repaired concurrently or in parallel, expressed as a count of unhealthy nodes. This gives you finer-grained control over the pace of node replacements. When using this, you cannot also set `maxParallelNodesRepairedPercentage` at the same time. |
| `maxParallelNodesRepairedPercentage` | integer | no | range 1..100 | Specify the maximum number of nodes that can be repaired concurrently or in parallel, expressed as a percentage of unhealthy nodes. This gives you finer-grained control over the pace of node replacements. When using this, you cannot also set `maxParallelNodesRepairedCount` at the same time. |
| `nodeRepairConfigOverrides` | list<[NodeRepairConfigOverrides](shapes-2.md#noderepairconfigoverrides)> | no |  | Specify granular overrides for specific repair actions. These overrides control the repair action and the repair delay time before a node is considered eligible for repair. If you use this, you must specify all the values. |

### NodeRepairConfigOverrides

- Kind: structure
- Specify granular overrides for specific repair actions. These overrides control the repair action and the repair delay time before a node is considered eligible for repair. If you use this, you must specify all the values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nodeMonitoringCondition` | string | no |  | Specify an unhealthy condition reported by the node monitoring agent that this override would apply to. |
| `nodeUnhealthyReason` | string | no |  | Specify a reason reported by the node monitoring agent that this override would apply to. |
| `minRepairWaitTimeMins` | integer | no | range 1.. | Specify the minimum time in minutes to wait before attempting to repair a node with this specific `nodeMonitoringCondition` and `nodeUnhealthyReason`. |
| `repairAction` | [RepairAction](shapes-2.md#repairaction) | no |  | Specify the repair action to take for nodes when all of the specified conditions are met. |

### NodeResourcesFitConfig

- Kind: structure
- The NodeResourcesFit plugin configuration for the Kubernetes scheduler.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scoringStrategy` | [ScoringStrategy](shapes-2.md#scoringstrategy) | no |  | The scoring strategy used to rank nodes during scheduling. |

### NodeResourcesFitVersionConfig

- Kind: structure
- The NodeResourcesFit version configuration with default value and constraints.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scoringStrategy` | [ScoringStrategyConfig](shapes-2.md#scoringstrategyconfig) | no |  | The scoring strategy configuration with default value and constraints. |

### Nodegroup

- Kind: structure
- An object representing an Amazon EKS managed node group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nodegroupName` | string | no |  | The name associated with an Amazon EKS managed node group. |
| `nodegroupArn` | string | no |  | The Amazon Resource Name (ARN) associated with the managed node group. |
| `clusterName` | string | no |  | The name of your cluster. |
| `version` | string | no |  | The Kubernetes version of the managed node group. |
| `releaseVersion` | string | no |  | If the node group was deployed using a launch template with a custom AMI, then this is the AMI ID that was specified in the launch template. For node groups that weren't deployed using a launch template, this is the version of the Amazon EKS optimized AMI that the node group was deployed with. |
| `createdAt` | timestamp | no |  | The Unix epoch timestamp at object creation. |
| `modifiedAt` | timestamp | no |  | The Unix epoch timestamp for the last modification to the object. |
| `status` | [NodegroupStatus](shapes-1.md#nodegroupstatus) | no |  | The current status of the managed node group. |
| `capacityType` | [CapacityTypes](shapes-1.md#capacitytypes) | no |  | The capacity type of your managed node group. |
| `scalingConfig` | [NodegroupScalingConfig](shapes-1.md#nodegroupscalingconfig) | no |  | The scaling configuration details for the Auto Scaling group that is associated with your node group. |
| `instanceTypes` | list<string> | no |  | If the node group wasn't deployed with a launch template, then this is the instance type that is associated with the node group. If the node group was deployed with a launch template, then this is `null`. |
| `subnets` | list<string> | no |  | The subnets that were specified for the Auto Scaling group that is associated with your node group. |
| `remoteAccess` | [RemoteAccessConfig](shapes-2.md#remoteaccessconfig) | no |  | If the node group wasn't deployed with a launch template, then this is the remote access configuration that is associated with the node group. If the node group was deployed with a launch template, then this is `null`. |
| `amiType` | [AMITypes](shapes-1.md#amitypes) | no |  | If the node group was deployed using a launch template with a custom AMI, then this is `CUSTOM`. For node groups that weren't deployed using a launch template, this is the AMI type that was specified in the node group configuration. |
| `nodeRole` | string | no |  | The IAM role associated with your node group. The Amazon EKS node `kubelet` daemon makes calls to Amazon Web Services APIs on your behalf. Nodes receive permissions for these API calls through an IAM instance profile and associated policies. |
| `labels` | map<string, string> | no |  | The Kubernetes `labels` applied to the nodes in the node group.<br>Note:<br>Only `labels` that are applied with the Amazon EKS API are shown here. There may be other Kubernetes `labels` applied to the nodes in this group. |
| `taints` | list<[Taint](shapes-2.md#taint)> | no |  | The Kubernetes taints to be applied to the nodes in the node group when they are created. Effect is one of `No_Schedule`, `Prefer_No_Schedule`, or `No_Execute`. Kubernetes taints can be used together with tolerations to control how workloads are scheduled to your nodes. For more information, see [Node taints on managed node groups](https://docs.aws.amazon.com/eks/latest/userguide/node-taints-managed-node-groups.html). |
| `resources` | [NodegroupResources](shapes-1.md#nodegroupresources) | no |  | The resources associated with the node group, such as Auto Scaling groups and security groups for remote access. |
| `diskSize` | integer | no |  | If the node group wasn't deployed with a launch template, then this is the disk size in the node group configuration. If the node group was deployed with a launch template, then this is `null`. |
| `health` | [NodegroupHealth](shapes-1.md#nodegrouphealth) | no |  | The health status of the node group. If there are issues with your node group's health, they are listed here. |
| `updateConfig` | [NodegroupUpdateConfig](shapes-1.md#nodegroupupdateconfig) | no |  | The node group update configuration. |
| `nodeRepairConfig` | [NodeRepairConfig](shapes-2.md#noderepairconfig) | no |  | The node auto repair configuration for the node group. |
| `launchTemplate` | [LaunchTemplateSpecification](shapes-1.md#launchtemplatespecification) | no |  | If a launch template was used to create the node group, then this is the launch template that was used. |
| `tags` | map<string, string> | no | length 1..50 | Metadata that assists with categorization and organization. Each tag consists of a key and an optional value. You define both. Tags don't propagate to any other cluster or Amazon Web Services resources. |
| `warmPoolConfig` | [WarmPoolConfig](shapes-2.md#warmpoolconfig) | no |  | The warm pool configuration attached to the node group. Amazon EKS manages warm pools throughout the node group lifecycle using the `AWSServiceRoleForAmazonEKSNodegroup` service-linked role to create, update, and delete warm pool resources. |

### OIDC

- Kind: structure
- An object representing the [OpenID Connect](https://openid.net/connect/) (OIDC) identity provider information for the cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `issuer` | string | no |  | The issuer URL for the OIDC identity provider. |

### OidcIdentityProviderConfig

- Kind: structure
- An object representing the configuration for an OpenID Connect (OIDC) identity provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identityProviderConfigName` | string | no |  | The name of the configuration. |
| `identityProviderConfigArn` | string | no |  | The ARN of the configuration. |
| `clusterName` | string | no |  | The name of your cluster. |
| `issuerUrl` | string | no |  | The URL of the OIDC identity provider that allows the API server to discover public signing keys for verifying tokens. |
| `clientId` | string | no |  | This is also known as audience. The ID of the client application that makes authentication requests to the OIDC identity provider. |
| `usernameClaim` | string | no |  | The JSON Web token (JWT) claim that is used as the username. |
| `usernamePrefix` | string | no |  | The prefix that is prepended to username claims to prevent clashes with existing names. The prefix can't contain `system:` |
| `groupsClaim` | string | no |  | The JSON web token (JWT) claim that the provider uses to return your groups. |
| `groupsPrefix` | string | no |  | The prefix that is prepended to group claims to prevent clashes with existing names (such as `system:` groups). For example, the value`oidc:` creates group names like `oidc:engineering` and `oidc:infra`. The prefix can't contain `system:` |
| `requiredClaims` | map<string, string> | no |  | The key-value pairs that describe required claims in the identity token. If set, each claim is verified to be present in the token with a matching value. |
| `tags` | map<string, string> | no | length 1..50 | Metadata that assists with categorization and organization. Each tag consists of a key and an optional value. You define both. Tags don't propagate to any other cluster or Amazon Web Services resources. |
| `status` | [configStatus](shapes-2.md#configstatus) | no |  | The status of the OIDC identity provider. |

### OidcIdentityProviderConfigRequest

- Kind: structure
- An object representing an OpenID Connect (OIDC) configuration. Before associating an OIDC identity provider to your cluster, review the considerations in [Authenticating users for your cluster from an OIDC identity provider](https://docs.aws.amazon.com/eks/latest/userguide/authenticate-oidc-identity-provider.html) in the Amazon EKS User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identityProviderConfigName` | string | yes |  | The name of the OIDC provider configuration. |
| `issuerUrl` | string | yes |  | The URL of the OIDC identity provider that allows the API server to discover public signing keys for verifying tokens. The URL must begin with `https://` and should correspond to the `iss` claim in the provider's OIDC ID tokens. Based on the OIDC standard, path components are allowed but query parameters are not. Typically the URL consists of only a hostname, like `https://server.example.org` or `https://example.com`. This URL should point to the level below `.well-known/openid-configuration` and must be publicly accessible over the internet. |
| `clientId` | string | yes |  | This is also known as audience. The ID for the client application that makes authentication requests to the OIDC identity provider. |
| `usernameClaim` | string | no |  | The JSON Web Token (JWT) claim to use as the username. The default is `sub`, which is expected to be a unique identifier of the end user. You can choose other claims, such as `email` or `name`, depending on the OIDC identity provider. Claims other than `email` are prefixed with the issuer URL to prevent naming clashes with other plug-ins. |
| `usernamePrefix` | string | no |  | The prefix that is prepended to username claims to prevent clashes with existing names. If you do not provide this field, and `username` is a value other than `email`, the prefix defaults to `issuerurl#`. You can use the value `-` to disable all prefixing. |
| `groupsClaim` | string | no |  | The JWT claim that the provider uses to return your groups. |
| `groupsPrefix` | string | no |  | The prefix that is prepended to group claims to prevent clashes with existing names (such as `system:` groups). For example, the value`oidc:` will create group names like `oidc:engineering` and `oidc:infra`. |
| `requiredClaims` | map<string, string> | no |  | The key value pairs that describe required claims in the identity token. If set, each claim is verified to be present in the token with a matching value. For the maximum number of claims that you can require, see [Amazon EKS service quotas](https://docs.aws.amazon.com/eks/latest/userguide/service-quotas.html) in the Amazon EKS User Guide. |

### OutpostConfigRequest

- Kind: structure
- The configuration of your local Amazon EKS cluster on an Amazon Web Services Outpost. Before creating a cluster on an Outpost, review [Creating a local cluster on an Outpost](https://docs.aws.amazon.com/eks/latest/userguide/eks-outposts-local-cluster-create.html) in the Amazon EKS User Guide. This API isn't available for Amazon EKS clusters on the Amazon Web Services cloud.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `outpostArns` | list<string> | yes |  | The ARN of the Outpost that you want to use for your local Amazon EKS cluster on Outposts. Only a single Outpost ARN is supported. |
| `controlPlaneInstanceType` | string | yes |  | The Amazon EC2 instance type for the Kubernetes control plane instances of your local Amazon EKS cluster on Amazon Web Services Outposts. This instance type applies to all control plane instances and cannot be changed after cluster creation.<br>For more information, see [Capacity considerations](https://docs.aws.amazon.com/eks/latest/userguide/eks-outposts-capacity-considerations.html) in the Amazon EKS User Guide. |
| `controlPlanePlacement` | [ControlPlanePlacementRequest](shapes-2.md#controlplaneplacementrequest) | no |  | An object representing the placement configuration for all the control plane instances of your local Amazon EKS cluster on an Amazon Web Services Outpost. For more information, see [Capacity considerations](https://docs.aws.amazon.com/eks/latest/userguide/eks-outposts-capacity-considerations.html) in the Amazon EKS User Guide. |
| `etcdInstanceType` | string | no |  | The Amazon EC2 instance type for etcd instances of your local Amazon EKS cluster on Amazon Web Services Outposts. This instance type applies to all etcd instances and cannot be changed after cluster creation. |
| `etcdPlacement` | [EtcdPlacementRequest](shapes-2.md#etcdplacementrequest) | no |  | An object representing the placement configuration for the etcd instances of your local Amazon EKS cluster on an Amazon Web Services Outpost. For more information, see [Capacity considerations](https://docs.aws.amazon.com/eks/latest/userguide/eks-outposts-capacity-considerations.html) in the Amazon EKS User Guide. |

### OutpostConfigResponse

- Kind: structure
- An object representing the configuration of your local Amazon EKS cluster on an Amazon Web Services Outpost. This API isn't available for Amazon EKS clusters on the Amazon Web Services cloud.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `outpostArns` | list<string> | yes |  | The ARN of the Outpost that you specified for use with your local Amazon EKS cluster on Outposts. |
| `controlPlaneInstanceType` | string | yes |  | The Amazon EC2 instance type for the Kubernetes control plane instances of your local Amazon EKS cluster on Amazon Web Services Outposts. The instance type is the same for all control plane instances. |
| `controlPlanePlacement` | [ControlPlanePlacementResponse](shapes-2.md#controlplaneplacementresponse) | no |  | An object representing the placement configuration for all the control plane instances of your local Amazon EKS cluster on an Amazon Web Services Outpost. For more information, see [Capacity considerations](https://docs.aws.amazon.com/eks/latest/userguide/eks-outposts-capacity-considerations.html) in the Amazon EKS User Guide. |
| `etcdInstanceType` | string | no |  | The Amazon EC2 instance type for etcd instances of your local Amazon EKS cluster on Amazon Web Services Outposts. The instance type is the same for all etcd instances. |
| `etcdPlacement` | [EtcdPlacementResponse](shapes-2.md#etcdplacementresponse) | no |  | An object representing the placement configuration for the etcd instances of your local Amazon EKS cluster on an Amazon Web Services Outpost. For more information, see [Capacity considerations](https://docs.aws.amazon.com/eks/latest/userguide/eks-outposts-capacity-considerations.html) in the Amazon EKS User Guide. |

### PodGcControllerConfigRequest

- Kind: structure
- The pod garbage collection controller configuration for the Kubernetes controller manager.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `terminatedPodGcThreshold` | integer | no | range 1..1000000 | The number of terminated pods that can exist before the garbage collector starts deleting them. |

### PodGcControllerConfigResponse

- Kind: structure
- The pod garbage collection controller configuration for the Kubernetes controller manager.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `terminatedPodGcThreshold` | integer | no | range 1..1000000 | The number of terminated pods that can exist before the garbage collector starts deleting them. |

### PodGcControllerVersionConfig

- Kind: structure
- The pod garbage collection controller version configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `terminatedPodGcThreshold` | [IntegerParameterConfig](shapes-1.md#integerparameterconfig) | no |  | The terminated pod garbage collection threshold configuration with default value and constraints. |

### PodIdentityAssociation

- Kind: structure
- Amazon EKS Pod Identity associations provide the ability to manage credentials for your applications, similar to the way that Amazon EC2 instance profiles provide credentials to Amazon EC2 instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterName` | string | no |  | The name of the cluster that the association is in. |
| `namespace` | string | no |  | The name of the Kubernetes namespace inside the cluster to create the association in. The service account and the Pods that use the service account must be in this namespace. |
| `serviceAccount` | string | no |  | The name of the Kubernetes service account inside the cluster to associate the IAM credentials with. |
| `roleArn` | string | no |  | The Amazon Resource Name (ARN) of the IAM role to associate with the service account. The EKS Pod Identity agent manages credentials to assume this role for applications in the containers in the Pods that use this service account. |
| `associationArn` | string | no |  | The Amazon Resource Name (ARN) of the association. |
| `associationId` | string | no |  | The ID of the association. |
| `tags` | map<string, string> | no | length 1..50 | Metadata that assists with categorization and organization. Each tag consists of a key and an optional value. You define both. Tags don't propagate to any other cluster or Amazon Web Services resources.<br>The following basic restrictions apply to tags:<br>- Maximum number of tags per resource – 50<br>- For each resource, each tag key must be unique, and each tag key can have only one value.<br>- Maximum key length – 128 Unicode characters in UTF-8<br>- Maximum value length – 256 Unicode characters in UTF-8<br>- If your tagging schema is used across multiple services and resources, remember that other services may have restrictions on allowed characters. Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following characters: + - = . \_ : / @.<br>- Tag keys and values are case-sensitive.<br>- Do not use `aws:`, `AWS:`, or any upper or lowercase combination of such as a prefix for either keys or values as it is reserved for Amazon Web Services use. You cannot edit or delete tag keys or values with this prefix. Tags with this prefix do not count against your tags per resource limit. |
| `createdAt` | timestamp | no |  | The timestamp that the association was created at. |
| `modifiedAt` | timestamp | no |  | The most recent timestamp that the association was modified at. |
| `ownerArn` | string | no |  | If defined, the EKS Pod Identity association is owned by an Amazon EKS add-on. |
| `disableSessionTags` | boolean | no |  | The state of the automatic sessions tags. The value of true disables these tags.<br>EKS Pod Identity adds a pre-defined set of session tags when it assumes the role. You can use these tags to author a single role that can work across resources by allowing access to Amazon Web Services resources based on matching tags. By default, EKS Pod Identity attaches six tags, including tags for cluster name, namespace, and service account name. For the list of tags added by EKS Pod Identity, see [List of session tags added by EKS Pod Identity](https://docs.aws.amazon.com/eks/latest/userguide/pod-id-abac.html#pod-id-abac-tags) in the Amazon EKS User Guide. |
| `targetRoleArn` | string | no |  | The Amazon Resource Name (ARN) of the target IAM role to associate with the service account. This role is assumed by using the EKS Pod Identity association role, then the credentials for this role are injected into the Pod. |
| `externalId` | string | no |  | The unique identifier for this EKS Pod Identity association for a target IAM role. You put this value in the trust policy of the target role, in a `Condition` to match the `sts.ExternalId`. This ensures that the target role can only be assumed by this association. This prevents the confused deputy problem. For more information about the confused deputy problem, see [The confused deputy problem](https://docs.aws.amazon.com/IAM/latest/UserGuide/confused-deputy.html) in the IAM User Guide.<br>If you want to use the same target role with multiple associations or other roles, use independent statements in the trust policy to allow `sts:AssumeRole` access from each role. |
| `policy` | string | no |  | An optional IAM policy in JSON format (as an escaped string) that applies additional restrictions to this pod identity association beyond the IAM policies attached to the IAM role. This policy is applied as the intersection of the role's policies and this policy, allowing you to reduce the permissions that applications in the pods can use. Use this policy to enforce least privilege access while still leveraging a shared IAM role across multiple applications. |
| `workloadIdentityConfig` | [WorkloadIdentityConfigResponse](shapes-2.md#workloadidentityconfigresponse) | no |  | The workload identity configuration of the association. This object is absent if workload identity was never configured for the association. It shows the stored configuration. After a change, workloads that are already running might use the previous configuration until their current session expires. |

### PodIdentityAssociationSummary

- Kind: structure
- The summarized description of the association.<br>Each summary is simplified by removing these fields compared to the full [`PodIdentityAssociation`](https://docs.aws.amazon.com/eks/latest/APIReference/API_PodIdentityAssociation.html):<br>- The IAM role: `roleArn`<br>- The timestamp that the association was created at: `createdAt`<br>- The most recent timestamp that the association was modified at:. `modifiedAt`<br>- The tags on the association: `tags`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterName` | string | no |  | The name of the cluster that the association is in. |
| `namespace` | string | no |  | The name of the Kubernetes namespace inside the cluster to create the association in. The service account and the Pods that use the service account must be in this namespace. |
| `serviceAccount` | string | no |  | The name of the Kubernetes service account inside the cluster to associate the IAM credentials with. |
| `associationArn` | string | no |  | The Amazon Resource Name (ARN) of the association. |
| `associationId` | string | no |  | The ID of the association. |
| `ownerArn` | string | no |  | If defined, the association is owned by an Amazon EKS add-on. |

### PortRangeConstraints

- Kind: structure
- Constraints for a port range parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `minPort` | [IntegerRangeConstraint](shapes-1.md#integerrangeconstraint) | no |  | The constraints for the minimum port value. |
| `maxPort` | [IntegerRangeConstraint](shapes-1.md#integerrangeconstraint) | no |  | The constraints for the maximum port value. |

### PortRangeParameterConfig

- Kind: structure
- A port range parameter configuration with default value and constraints.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `defaultValue` | [ServiceNodePortRange](shapes-2.md#servicenodeportrange) | no |  | The default port range value. |
| `constraints` | [PortRangeConstraints](shapes-2.md#portrangeconstraints) | no |  | The constraints for the port range parameter. |

### Provider

- Kind: structure
- Identifies the Key Management Service (KMS) key used to encrypt the secrets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `keyArn` | string | no |  | Amazon Resource Name (ARN) or alias of the KMS key. The KMS key must be symmetric and created in the same Amazon Web Services Region as the cluster. If the KMS key was created in a different account, the [IAM principal](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_terms-and-concepts.html) must have access to the KMS key. For more information, see [Allowing users in other accounts to use a KMS key](https://docs.aws.amazon.com/kms/latest/developerguide/key-policy-modifying-external-accounts.html) in the Key Management Service Developer Guide. |

### ProvisionedControlPlaneTier

- Kind: enum

| Value | Description |
|---|---|
| `standard` |  |
| `tier-xl` |  |
| `tier-2xl` |  |
| `tier-4xl` |  |
| `tier-8xl` |  |

### RemoteAccessConfig

- Kind: structure
- An object representing the remote access configuration for the managed node group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ec2SshKey` | string | no |  | The Amazon EC2 SSH key name that provides access for SSH communication with the nodes in the managed node group. For more information, see [Amazon EC2 key pairs and Linux instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-key-pairs.html) in the Amazon Elastic Compute Cloud User Guide for Linux Instances. For Windows, an Amazon EC2 SSH key is used to obtain the RDP password. For more information, see [Amazon EC2 key pairs and Windows instances](https://docs.aws.amazon.com/AWSEC2/latest/WindowsGuide/ec2-key-pairs.html) in the Amazon Elastic Compute Cloud User Guide for Windows Instances. |
| `sourceSecurityGroups` | list<string> | no |  | The security group IDs that are allowed SSH access (port 22) to the nodes. For Windows, the port is 3389. If you specify an Amazon EC2 SSH key but don't specify a source security group when you create a managed node group, then the port on the nodes is opened to the internet (`0.0.0.0/0`). For more information, see [Security Groups for Your VPC](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_SecurityGroups.html) in the Amazon Virtual Private Cloud User Guide. |

### RemoteNetworkConfigRequest

- Kind: structure
- The configuration in the cluster for EKS Hybrid Nodes. You can add, change, or remove this configuration after the cluster is created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `remoteNodeNetworks` | list<[RemoteNodeNetwork](shapes-2.md#remotenodenetwork)> | no | length 0..1 | The list of network CIDRs that can contain hybrid nodes.<br>These CIDR blocks define the expected IP address range of the hybrid nodes that join the cluster. These blocks are typically determined by your network administrator.<br>Enter one or more IPv4 CIDR blocks in decimal dotted-quad notation (for example, `10.2.0.0/16`).<br>It must satisfy the following requirements:<br>- Each block must be within an `IPv4` RFC-1918 network range. Minimum allowed size is /32, maximum allowed size is /8. Publicly-routable addresses aren't supported.<br>- Each block cannot overlap with the range of the VPC CIDR blocks for your EKS resources, or the block of the Kubernetes service IP range.<br>- Each block must have a route to the VPC that uses the VPC CIDR blocks, not public IPs or Elastic IPs. There are many options including Transit Gateway, Site-to-Site VPN, or Direct Connect.<br>- Each host must allow outbound connection to the EKS cluster control plane on TCP ports `443` and `10250`.<br>- Each host must allow inbound connection from the EKS cluster control plane on TCP port 10250 for logs, exec and port-forward operations.<br>- Each host must allow TCP and UDP network connectivity to and from other hosts that are running `CoreDNS` on UDP port `53` for service and pod DNS names. |
| `remotePodNetworks` | list<[RemotePodNetwork](shapes-2.md#remotepodnetwork)> | no | length 0..1 | The list of network CIDRs that can contain pods that run Kubernetes webhooks on hybrid nodes.<br>These CIDR blocks are determined by configuring your Container Network Interface (CNI) plugin. We recommend the Calico CNI or Cilium CNI. Note that the Amazon VPC CNI plugin for Kubernetes isn't available for on-premises and edge locations.<br>Enter one or more IPv4 CIDR blocks in decimal dotted-quad notation (for example, `10.2.0.0/16`).<br>It must satisfy the following requirements:<br>- Each block must be within an `IPv4` RFC-1918 network range. Minimum allowed size is /32, maximum allowed size is /8. Publicly-routable addresses aren't supported.<br>- Each block cannot overlap with the range of the VPC CIDR blocks for your EKS resources, or the block of the Kubernetes service IP range. |

### RemoteNetworkConfigResponse

- Kind: structure
- The configuration in the cluster for EKS Hybrid Nodes. You can add, change, or remove this configuration after the cluster is created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `remoteNodeNetworks` | list<[RemoteNodeNetwork](shapes-2.md#remotenodenetwork)> | no | length 0..1 | The list of network CIDRs that can contain hybrid nodes. |
| `remotePodNetworks` | list<[RemotePodNetwork](shapes-2.md#remotepodnetwork)> | no | length 0..1 | The list of network CIDRs that can contain pods that run Kubernetes webhooks on hybrid nodes. |

### RemoteNodeNetwork

- Kind: structure
- A network CIDR that can contain hybrid nodes.<br>These CIDR blocks define the expected IP address range of the hybrid nodes that join the cluster. These blocks are typically determined by your network administrator.<br>Enter one or more IPv4 CIDR blocks in decimal dotted-quad notation (for example, `10.2.0.0/16`).<br>It must satisfy the following requirements:<br>- Each block must be within an `IPv4` RFC-1918 network range. Minimum allowed size is /32, maximum allowed size is /8. Publicly-routable addresses aren't supported.<br>- Each block cannot overlap with the range of the VPC CIDR blocks for your EKS resources, or the block of the Kubernetes service IP range.<br>- Each block must have a route to the VPC that uses the VPC CIDR blocks, not public IPs or Elastic IPs. There are many options including Transit Gateway, Site-to-Site VPN, or Direct Connect.<br>- Each host must allow outbound connection to the EKS cluster control plane on TCP ports `443` and `10250`.<br>- Each host must allow inbound connection from the EKS cluster control plane on TCP port 10250 for logs, exec and port-forward operations.<br>- Each host must allow TCP and UDP network connectivity to and from other hosts that are running `CoreDNS` on UDP port `53` for service and pod DNS names.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cidrs` | list<string> | no |  | A network CIDR that can contain hybrid nodes.<br>These CIDR blocks define the expected IP address range of the hybrid nodes that join the cluster. These blocks are typically determined by your network administrator.<br>Enter one or more IPv4 CIDR blocks in decimal dotted-quad notation (for example, `10.2.0.0/16`).<br>It must satisfy the following requirements:<br>- Each block must be within an `IPv4` RFC-1918 network range. Minimum allowed size is /32, maximum allowed size is /8. Publicly-routable addresses aren't supported.<br>- Each block cannot overlap with the range of the VPC CIDR blocks for your EKS resources, or the block of the Kubernetes service IP range.<br>- Each block must have a route to the VPC that uses the VPC CIDR blocks, not public IPs or Elastic IPs. There are many options including Transit Gateway, Site-to-Site VPN, or Direct Connect.<br>- Each host must allow outbound connection to the EKS cluster control plane on TCP ports `443` and `10250`.<br>- Each host must allow inbound connection from the EKS cluster control plane on TCP port 10250 for logs, exec and port-forward operations.<br>- Each host must allow TCP and UDP network connectivity to and from other hosts that are running `CoreDNS` on UDP port `53` for service and pod DNS names. |

### RemotePodNetwork

- Kind: structure
- A network CIDR that can contain pods that run Kubernetes webhooks on hybrid nodes.<br>These CIDR blocks are determined by configuring your Container Network Interface (CNI) plugin. We recommend the Calico CNI or Cilium CNI. Note that the Amazon VPC CNI plugin for Kubernetes isn't available for on-premises and edge locations.<br>Enter one or more IPv4 CIDR blocks in decimal dotted-quad notation (for example, `10.2.0.0/16`).<br>It must satisfy the following requirements:<br>- Each block must be within an `IPv4` RFC-1918 network range. Minimum allowed size is /32, maximum allowed size is /8. Publicly-routable addresses aren't supported.<br>- Each block cannot overlap with the range of the VPC CIDR blocks for your EKS resources, or the block of the Kubernetes service IP range.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cidrs` | list<string> | no |  | A network CIDR that can contain pods that run Kubernetes webhooks on hybrid nodes.<br>These CIDR blocks are determined by configuring your Container Network Interface (CNI) plugin. We recommend the Calico CNI or Cilium CNI. Note that the Amazon VPC CNI plugin for Kubernetes isn't available for on-premises and edge locations.<br>Enter one or more IPv4 CIDR blocks in decimal dotted-quad notation (for example, `10.2.0.0/16`).<br>It must satisfy the following requirements:<br>- Each block must be within an `IPv4` RFC-1918 network range. Minimum allowed size is /32, maximum allowed size is /8. Publicly-routable addresses aren't supported.<br>- Each block cannot overlap with the range of the VPC CIDR blocks for your EKS resources, or the block of the Kubernetes service IP range. |

### RepairAction

- Kind: enum

| Value | Description |
|---|---|
| `Replace` |  |
| `Reboot` |  |
| `NoAction` |  |

### ResolveConflicts

- Kind: enum

| Value | Description |
|---|---|
| `OVERWRITE` |  |
| `NONE` |  |
| `PRESERVE` |  |

### ResourceConstraints

- Kind: structure
- Constraints for resource weight entries.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [AllowedValuesConstraint](shapes-1.md#allowedvaluesconstraint) | no |  | The allowed values for resource names. |
| `weight` | [IntegerRangeConstraint](shapes-1.md#integerrangeconstraint) | no |  | The allowed range for resource weight values. |

### ResourceInUseException

- Kind: structure (error, client, HTTP 409)
- The specified resource is in use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterName` | string | no |  | The Amazon EKS cluster associated with the exception. |
| `nodegroupName` | string | no |  | The Amazon EKS managed node group associated with the exception. |
| `addonName` | string | no |  | The specified add-on name is in use. |
| `message` | string | no |  | The Amazon EKS message associated with the exception. |

### ResourceLimitExceededException

- Kind: structure (error, client, HTTP 400)
- You have encountered a service limit on the specified resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterName` | string | no |  | The Amazon EKS cluster associated with the exception. |
| `nodegroupName` | string | no |  | The Amazon EKS managed node group associated with the exception. |
| `subscriptionId` | string | no |  | The Amazon EKS subscription ID with the exception. |
| `message` | string | no |  | The Amazon EKS message associated with the exception. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource could not be found. You can view your available clusters with `ListClusters`. You can view your available managed node groups with `ListNodegroups`. Amazon EKS clusters and node groups are Amazon Web Services Region specific.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterName` | string | no |  | The Amazon EKS cluster associated with the exception. |
| `nodegroupName` | string | no |  | The Amazon EKS managed node group associated with the exception. |
| `fargateProfileName` | string | no |  | The Fargate profile associated with the exception. |
| `addonName` | string | no |  | The Amazon EKS add-on name associated with the exception. |
| `subscriptionId` | string | no |  | The Amazon EKS subscription ID with the exception. |
| `message` | string | no |  | The Amazon EKS message associated with the exception. |

### ResourcePropagationDelayException

- Kind: structure (error, client, HTTP 428)
- Required resources (such as service-linked roles) were created and are still propagating. Retry later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Required resources (such as service-linked roles) were created and are still propagating. Retry later. |

### ResourceWeight

- Kind: structure
- A resource weight entry for the scheduler scoring strategy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..253 | The name of the resource (for example, `cpu` or `memory`). |
| `weight` | integer | no | range 1..100 | The weight assigned to the resource for scoring. Must be between 1 and 100. |

### RollbackConfig

- Kind: structure
- The rollback configuration for the cluster version rollback.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timeoutMinutes` | integer | no |  | The length of time in minutes to wait before cancelling the update. Timeout is a minimum-bound property, meaning the timeout occurs no sooner than the time you specify, but can occur shortly thereafter. This value can be between 120 (2 hours) and 10080 (7 days). Default: `720` (12 hours) if not specified. |

### ScoringStrategy

- Kind: structure
- The scoring strategy configuration for the NodeResourcesFit scheduler plugin.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [ScoringStrategyType](shapes-2.md#scoringstrategytype) | no |  | The scoring strategy type. Valid values are `LeastAllocated` or `MostAllocated`. |
| `resources` | list<[ResourceWeight](shapes-2.md#resourceweight)> | no | length 0..100 | The resource weights used for scoring nodes. |

### ScoringStrategyConfig

- Kind: structure
- The scoring strategy configuration with default value and constraints.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `defaultValue` | [ScoringStrategy](shapes-2.md#scoringstrategy) | no |  | The default scoring strategy. |
| `constraints` | [ScoringStrategyConstraints](shapes-2.md#scoringstrategyconstraints) | no |  | The constraints for the scoring strategy. |

### ScoringStrategyConstraints

- Kind: structure
- Constraints for the scoring strategy configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scoringStrategy` | [AllowedValuesConstraint](shapes-1.md#allowedvaluesconstraint) | no |  | The allowed values for the scoring strategy type. |
| `resources` | [ResourceConstraints](shapes-2.md#resourceconstraints) | no |  | The constraints for resource weights. |

### ScoringStrategyType

- Kind: enum
- The scoring strategy type for the NodeResourcesFit scheduler plugin.

| Value | Description |
|---|---|
| `LeastAllocated` |  |
| `MostAllocated` |  |

### ServerException

- Kind: structure (error, server, HTTP 500)
- These errors are usually caused by a server-side issue.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterName` | string | no |  | The Amazon EKS cluster associated with the exception. |
| `nodegroupName` | string | no |  | The Amazon EKS managed node group associated with the exception. |
| `addonName` | string | no |  | The Amazon EKS add-on name associated with the exception. |
| `subscriptionId` | string | no |  | The Amazon EKS subscription ID with the exception. |
| `message` | string | no |  | These errors are usually caused by a server-side issue. |

### ServiceNodePortRange

- Kind: structure
- The port range for Kubernetes NodePort services.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `minPort` | integer | no | model default `0` | The minimum port number in the range. |
| `maxPort` | integer | no | model default `0` | The maximum port number in the range. |

### ServiceUnavailableException

- Kind: structure (error, server, HTTP 503)
- The service is unavailable. Back off and retry the operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The request has failed due to a temporary failure of the server. |

### SpreadLevel

- Kind: enum

| Value | Description |
|---|---|
| `host` |  |
| `rack` |  |

### SsoIdentity

- Kind: structure
- An IAM Identity CenterIAM; Identity Center identity (user or group) that can be assigned permissions in a capability.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The unique identifier of the IAM Identity CenterIAM; Identity Center user or group. |
| `type` | [SsoIdentityType](shapes-2.md#ssoidentitytype) | yes |  | The type of identity. Valid values are `SSO_USER` or `SSO_GROUP`. |

### SsoIdentityType

- Kind: enum

| Value | Description |
|---|---|
| `SSO_USER` |  |
| `SSO_GROUP` |  |

### StorageConfigRequest

- Kind: structure
- Request to update the configuration of the storage capability of your EKS Auto Mode cluster. For example, enable the capability. For more information, see EKS Auto Mode block storage capability in the Amazon EKS User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `blockStorage` | [BlockStorage](shapes-1.md#blockstorage) | no |  | Request to configure EBS Block Storage settings for your EKS Auto Mode cluster. |

### StorageConfigResponse

- Kind: structure
- Indicates the status of the request to update the block storage capability of your EKS Auto Mode cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `blockStorage` | [BlockStorage](shapes-1.md#blockstorage) | no |  | Indicates the current configuration of the block storage capability on your EKS Auto Mode cluster. For example, if the capability is enabled or disabled. |

### SupportType

- Kind: enum

| Value | Description |
|---|---|
| `STANDARD` |  |
| `EXTENDED` |  |

### Taint

- Kind: structure
- A property that allows a node to repel a `Pod`. For more information, see [Node taints on managed node groups](https://docs.aws.amazon.com/eks/latest/userguide/node-taints-managed-node-groups.html) in the Amazon EKS User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | no | length 1..63 | The key of the taint. |
| `value` | string | no | length 0..63 | The value of the taint. |
| `effect` | [TaintEffect](shapes-2.md#tainteffect) | no |  | The effect of the taint. |

### TaintEffect

- Kind: enum

| Value | Description |
|---|---|
| `NO_SCHEDULE` |  |
| `NO_EXECUTE` |  |
| `PREFER_NO_SCHEDULE` |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request or operation couldn't be performed because a service is throttling requests.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterName` | string | no |  | The Amazon EKS cluster associated with the exception. |
| `message` | string | no |  |  |

### UnsupportedAvailabilityZoneException

- Kind: structure (error, client, HTTP 400)
- At least one of your specified cluster subnets is in an Availability Zone that does not support Amazon EKS. The exception output specifies the supported Availability Zones for your account, from which you can choose subnets for your cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | At least one of your specified cluster subnets is in an Availability Zone that does not support Amazon EKS. The exception output specifies the supported Availability Zones for your account, from which you can choose subnets for your cluster. |
| `clusterName` | string | no |  | The Amazon EKS cluster associated with the exception. |
| `nodegroupName` | string | no |  | The Amazon EKS managed node group associated with the exception. |
| `validZones` | list<string> | no |  | The supported Availability Zones for your account. Choose subnets in these Availability Zones for your cluster. |

### Update

- Kind: structure
- An object representing an asynchronous update.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no |  | A UUID that is used to track the update. |
| `status` | [UpdateStatus](shapes-2.md#updatestatus) | no |  | The current status of the update. |
| `type` | [UpdateType](shapes-2.md#updatetype) | no |  | The type of the update.<br>A `PlatformVersionUpdate` is an update that Amazon EKS applies to the platform version of your cluster. Amazon EKS starts these updates; you don't request them. The update parameters contain the Kubernetes version of the cluster (`Version`), the new platform version (`PlatformVersion`), and the platform version before the update (`PreviousPlatformVersion`). |
| `params` | list<[UpdateParam](shapes-2.md#updateparam)> | no |  | A key-value map that contains the parameters associated with the update. |
| `createdAt` | timestamp | no |  | The Unix epoch timestamp at object creation. |
| `errors` | list<[ErrorDetail](shapes-1.md#errordetail)> | no |  | Any errors associated with a `Failed` update. |
| `cancellation` | [Cancellation](shapes-1.md#cancellation) | no |  | The latest cancellation information for the update. This field is present only if any cancellation is attempted for the update. |

### UpdateAccessConfigRequest

- Kind: structure
- The access configuration information for the cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `authenticationMode` | [AuthenticationMode](shapes-1.md#authenticationmode) | no |  | The desired authentication mode for the cluster. |

### UpdateAckConfig

- Kind: structure
- Configuration updates for an ACK (Amazon Web Services Controllers for Kubernetes) capability. You only need to specify the fields that you want to update.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enableCrossNamespace` | boolean | no |  | Specifies whether ACK controllers resolve resource references to resources in a different Kubernetes namespace. Set this value to `false` to require references to remain within the same namespace, or `true` to allow cross-namespace references. If you omit this field, the current value is unchanged. |
| `disabledServices` | list<string> | no | length 0..200 | An updated list of ACK service names whose controllers are turned off for this capability. This list replaces the previous list instead of merging with it, so specify the complete set of services that you want turned off. If you omit this field, the previous list is unchanged. To turn all services back on, specify an empty list. |

### UpdateArgoCdConfig

- Kind: structure
- Configuration updates for an Argo CD capability. You only need to specify the fields you want to update.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `rbacRoleMappings` | [UpdateRoleMappings](shapes-2.md#updaterolemappings) | no |  | Updated RBAC role mappings for the Argo CD capability. You can add, update, or remove role mappings. |
| `networkAccess` | [ArgoCdNetworkAccessConfigRequest](shapes-1.md#argocdnetworkaccessconfigrequest) | no |  | Updated network access configuration for the Argo CD capability's managed API server endpoint. You can add or remove VPC endpoint associations to control which VPCs have private access to the Argo CD server. |

### UpdateCapabilityConfiguration

- Kind: structure
- Configuration updates for a capability. The structure varies depending on the capability type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `argoCd` | [UpdateArgoCdConfig](shapes-2.md#updateargocdconfig) | no |  | Configuration updates specific to Argo CD capabilities. |
| `ack` | [UpdateAckConfig](shapes-2.md#updateackconfig) | no |  | Configuration updates specific to ACK (Amazon Web Services Controllers for Kubernetes) capabilities. |

### UpdateLabelsPayload

- Kind: structure
- An object representing a Kubernetes `label` change for a managed node group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `addOrUpdateLabels` | map<string, string> | no |  | The Kubernetes `labels` to add or update. |
| `removeLabels` | list<string> | no |  | The Kubernetes `labels` to remove. |

### UpdateParam

- Kind: structure
- An object representing the details of an update request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [UpdateParamType](shapes-2.md#updateparamtype) | no |  | The keys associated with an update request.<br>For a `PlatformVersionUpdate`, `PreviousPlatformVersion` is the platform version of the cluster before the update. |
| `value` | string | no |  | The value of the keys submitted as part of an update request. |

### UpdateParamType

- Kind: enum

| Value | Description |
|---|---|
| `Version` |  |
| `PlatformVersion` |  |
| `EndpointPrivateAccess` |  |
| `EndpointPublicAccess` |  |
| `ClusterLogging` |  |
| `DesiredSize` |  |
| `LabelsToAdd` |  |
| `LabelsToRemove` |  |
| `TaintsToAdd` |  |
| `TaintsToRemove` |  |
| `MaxSize` |  |
| `MinSize` |  |
| `ReleaseVersion` |  |
| `PublicAccessCidrs` |  |
| `LaunchTemplateName` |  |
| `LaunchTemplateVersion` |  |
| `IdentityProviderConfig` |  |
| `EncryptionConfig` |  |
| `AddonVersion` |  |
| `ServiceAccountRoleArn` |  |
| `ResolveConflicts` |  |
| `MaxUnavailable` |  |
| `MaxUnavailablePercentage` |  |
| `NodeRepairEnabled` |  |
| `UpdateStrategy` |  |
| `ConfigurationValues` |  |
| `SecurityGroups` |  |
| `Subnets` |  |
| `AuthenticationMode` |  |
| `PodIdentityAssociations` |  |
| `UpgradePolicy` |  |
| `ZonalShiftConfig` |  |
| `ComputeConfig` |  |
| `StorageConfig` |  |
| `KubernetesNetworkConfig` |  |
| `RemoteNetworkConfig` |  |
| `DeletionProtection` |  |
| `NodeRepairConfig` |  |
| `RoleArn` |  |
| `RoleMappingsToAddOrUpdate` |  |
| `RoleMappingsToRemove` |  |
| `NetworkAccess` |  |
| `VendedLogs` |  |
| `UpdatedTier` |  |
| `PreviousTier` |  |
| `EnableCrossNamespace` |  |
| `DisabledServices` |  |
| `WarmPoolEnabled` |  |
| `WarmPoolMaxGroupPreparedCapacity` |  |
| `WarmPoolMinSize` |  |
| `WarmPoolState` |  |
| `WarmPoolReuseOnScaleIn` |  |
| `ControlPlaneEgressMode` |  |
| `KubeApiServerConfig` |  |
| `KubeSchedulerConfig` |  |
| `KubeControllerManagerConfig` |  |
| `ActiveCertificateAuthority` |  |
| `TrustedCertificateAuthorities` |  |
| `CertificateAuthorityId` |  |
| `SigningStatus` |  |
| `PreviousPlatformVersion` |  |

### UpdateRoleMappings

- Kind: structure
- Updates to RBAC role mappings for an Argo CD capability. You can add, update, or remove role mappings in a single operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `addOrUpdateRoleMappings` | list<[ArgoCdRoleMapping](shapes-2.md#argocdrolemapping)> | no |  | A list of role mappings to add or update. If a mapping for the specified role already exists, it will be updated with the new identities. If it doesn't exist, a new mapping will be created. |
| `removeRoleMappings` | list<[ArgoCdRoleMapping](shapes-2.md#argocdrolemapping)> | no |  | A list of role mappings to remove from the RBAC configuration. Each mapping specifies an Argo CD role (`ADMIN`, `EDITOR`, or `VIEWER`) and the identities to remove from that role. |

### UpdateStatus

- Kind: enum

| Value | Description |
|---|---|
| `InProgress` |  |
| `Failed` |  |
| `Cancelled` |  |
| `Successful` |  |

### UpdateTaintsPayload

- Kind: structure
- An object representing the details of an update to a taints payload. For more information, see [Node taints on managed node groups](https://docs.aws.amazon.com/eks/latest/userguide/node-taints-managed-node-groups.html) in the Amazon EKS User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `addOrUpdateTaints` | list<[Taint](shapes-2.md#taint)> | no |  | Kubernetes taints to be added or updated. |
| `removeTaints` | list<[Taint](shapes-2.md#taint)> | no |  | Kubernetes taints to remove. |

### UpdateType

- Kind: enum

| Value | Description |
|---|---|
| `VersionUpdate` |  |
| `EndpointAccessUpdate` |  |
| `LoggingUpdate` |  |
| `ConfigUpdate` |  |
| `AssociateIdentityProviderConfig` |  |
| `DisassociateIdentityProviderConfig` |  |
| `AssociateEncryptionConfig` |  |
| `AddonUpdate` |  |
| `VpcConfigUpdate` |  |
| `AccessConfigUpdate` |  |
| `UpgradePolicyUpdate` |  |
| `ZonalShiftConfigUpdate` |  |
| `AutoModeUpdate` |  |
| `RemoteNetworkConfigUpdate` |  |
| `DeletionProtectionUpdate` |  |
| `CapabilityUpdate` |  |
| `ControlPlaneScalingConfigUpdate` |  |
| `VendedLogsUpdate` |  |
| `ControlPlaneEgressUpdate` |  |
| `VersionRollback` |  |
| `ControlPlaneComponentConfigUpdate` |  |
| `CertificateAuthorityUpdate` |  |
| `PlatformVersionUpdate` |  |

### UpgradePolicyRequest

- Kind: structure
- The support policy to use for the cluster. Extended support allows you to remain on specific Kubernetes versions for longer. Clusters in extended support have higher costs. The default value is `EXTENDED`. Use `STANDARD` to disable extended support.<br>[Learn more about EKS Extended Support in the Amazon EKS User Guide.](https://docs.aws.amazon.com/eks/latest/userguide/extended-support-control.html)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `supportType` | [SupportType](shapes-2.md#supporttype) | no |  | If the cluster is set to `EXTENDED`, it will enter extended support at the end of standard support. If the cluster is set to `STANDARD`, it will be automatically upgraded at the end of standard support.<br>[Learn more about EKS Extended Support in the Amazon EKS User Guide.](https://docs.aws.amazon.com/eks/latest/userguide/extended-support-control.html) |

### UpgradePolicyResponse

- Kind: structure
- This value indicates if extended support is enabled or disabled for the cluster.<br>[Learn more about EKS Extended Support in the Amazon EKS User Guide.](https://docs.aws.amazon.com/eks/latest/userguide/extended-support-control.html)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `supportType` | [SupportType](shapes-2.md#supporttype) | no |  | If the cluster is set to `EXTENDED`, it will enter extended support at the end of standard support. If the cluster is set to `STANDARD`, it will be automatically upgraded at the end of standard support.<br>[Learn more about EKS Extended Support in the Amazon EKS User Guide.](https://docs.aws.amazon.com/eks/latest/userguide/extended-support-control.html) |

### VersionStatus

- Kind: enum

| Value | Description |
|---|---|
| `UNSUPPORTED` |  |
| `STANDARD_SUPPORT` |  |
| `EXTENDED_SUPPORT` |  |

### VpcConfigRequest

- Kind: structure
- An object representing the VPC configuration to use for an Amazon EKS cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `subnetIds` | list<string> | no |  | Specify subnets for your Amazon EKS nodes. Amazon EKS creates cross-account elastic network interfaces in these subnets to allow communication between your nodes and the Kubernetes control plane. |
| `securityGroupIds` | list<string> | no |  | Specify one or more security groups for the cross-account elastic network interfaces that Amazon EKS creates to use that allow communication between your nodes and the Kubernetes control plane. If you don't specify any security groups, then familiarize yourself with the difference between Amazon EKS defaults for clusters deployed with Kubernetes. For more information, see [Amazon EKS security group considerations](https://docs.aws.amazon.com/eks/latest/userguide/sec-group-reqs.html) in the Amazon EKS User Guide . |
| `endpointPublicAccess` | boolean | no |  | Set this value to `false` to disable public access to your cluster's Kubernetes API server endpoint. If you disable public access, your cluster's Kubernetes API server can only receive requests from within the cluster VPC. The default value for this parameter is `true`, which enables public access for your Kubernetes API server. The endpoint domain name and IP address family depends on the value of the `ipFamily` for the cluster. For more information, see [Cluster API server endpoint](https://docs.aws.amazon.com/eks/latest/userguide/cluster-endpoint.html) in the Amazon EKS User Guide . |
| `endpointPrivateAccess` | boolean | no |  | Set this value to `true` to enable private access for your cluster's Kubernetes API server endpoint. If you enable private access, Kubernetes API requests from within your cluster's VPC use the private VPC endpoint. The default value for this parameter is `false`, which disables private access for your Kubernetes API server. If you disable private access and you have nodes or Fargate pods in the cluster, then ensure that `publicAccessCidrs` includes the necessary CIDR blocks for communication with the nodes or Fargate pods. For more information, see [Cluster API server endpoint](https://docs.aws.amazon.com/eks/latest/userguide/cluster-endpoint.html) in the Amazon EKS User Guide . |
| `publicAccessCidrs` | list<string> | no |  | The CIDR blocks that are allowed access to your cluster's public Kubernetes API server endpoint. Communication to the endpoint from addresses outside of the CIDR blocks that you specify is denied. The default value is `0.0.0.0/0` and additionally `::/0` for dual-stack `IPv6` clusters. If you've disabled private endpoint access, make sure that you specify the necessary CIDR blocks for every node and Fargate `Pod` in the cluster. For more information, see [Cluster API server endpoint](https://docs.aws.amazon.com/eks/latest/userguide/cluster-endpoint.html) in the Amazon EKS User Guide .<br>Note that the public endpoints are dual-stack for only `IPv6` clusters that are made after October 2024. You can't add `IPv6` CIDR blocks to `IPv4` clusters or `IPv6` clusters that were made before October 2024. |
| `controlPlaneEgressMode` | [ControlPlaneEgressModeType](shapes-1.md#controlplaneegressmodetype) | no |  | Specifies the control plane egress routing mode for the cluster. If the cluster is set to `AWS_MANAGED`, Amazon EKS manages the egress path from the control plane and you don't need to configure NAT gateways or other routing infrastructure for control plane traffic. If the cluster is set to `CUSTOMER_ROUTED`, you manage the egress path from the control plane in your VPC subnets. You are responsible for ensuring that the control plane can reach required endpoints such as webhook servers and OIDC providers. The default value is `AWS_MANAGED`. Once set to `CUSTOMER_ROUTED`, this setting cannot be changed back to `AWS_MANAGED` on the same cluster.<br>[Learn more about control plane egress routing in the Amazon EKS User Guide.](https://docs.aws.amazon.com/eks/latest/userguide/control-plane-egress.html) |

### VpcConfigResponse

- Kind: structure
- An object representing an Amazon EKS cluster VPC configuration response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `subnetIds` | list<string> | no |  | The subnets associated with your cluster. |
| `securityGroupIds` | list<string> | no |  | The security groups associated with the cross-account elastic network interfaces that are used to allow communication between your nodes and the Kubernetes control plane. |
| `clusterSecurityGroupId` | string | no |  | The cluster security group that was created by Amazon EKS for the cluster. Managed node groups use this security group for control-plane-to-data-plane communication. |
| `vpcId` | string | no |  | The VPC associated with your cluster. |
| `endpointPublicAccess` | boolean | no | model default `false` | Whether the public API server endpoint is enabled. |
| `endpointPrivateAccess` | boolean | no | model default `false` | This parameter indicates whether the Amazon EKS private API server endpoint is enabled. If the Amazon EKS private API server endpoint is enabled, Kubernetes API requests that originate from within your cluster's VPC use the private VPC endpoint instead of traversing the internet. If this value is disabled and you have nodes or Fargate pods in the cluster, then ensure that `publicAccessCidrs` includes the necessary CIDR blocks for communication with the nodes or Fargate pods. For more information, see [Cluster API server endpoint](https://docs.aws.amazon.com/eks/latest/userguide/cluster-endpoint.html) in the Amazon EKS User Guide . |
| `publicAccessCidrs` | list<string> | no |  | The CIDR blocks that are allowed access to your cluster's public Kubernetes API server endpoint. Communication to the endpoint from addresses outside of the CIDR blocks that you specify is denied. The default value is `0.0.0.0/0` and additionally `::/0` for dual-stack `IPv6` clusters. If you've disabled private endpoint access, make sure that you specify the necessary CIDR blocks for every node and Fargate `Pod` in the cluster. For more information, see [Cluster API server endpoint](https://docs.aws.amazon.com/eks/latest/userguide/cluster-endpoint.html) in the Amazon EKS User Guide .<br>Note that the public endpoints are dual-stack for only `IPv6` clusters that are made after October 2024. You can't add `IPv6` CIDR blocks to `IPv4` clusters or `IPv6` clusters that were made before October 2024. |
| `controlPlaneEgressMode` | [ControlPlaneEgressModeType](shapes-1.md#controlplaneegressmodetype) | no |  | The current control plane egress routing mode for the cluster. If the cluster is set to `AWS_MANAGED`, Amazon EKS manages the egress path from the control plane. If the cluster is set to `CUSTOMER_ROUTED`, you manage the egress path from the control plane in your VPC subnets.<br>[Learn more about control plane egress routing in the Amazon EKS User Guide.](https://docs.aws.amazon.com/eks/latest/userguide/control-plane-egress.html) |

### WarmPoolConfig

- Kind: structure
- The configuration for an Amazon EC2 Auto Scaling warm pool attached to an Amazon EKS managed node group. Warm pools maintain pre-initialized EC2 instances alongside your Auto Scaling group that have already completed the bootup initialization process and can be kept in a `Stopped`, `Running`, or `Hibernated` state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | no |  | Specifies whether to attach warm pools on the managed node group. Set to `true` to enable the warm pool, or `false` to disable and remove it. If not specified during an update, the current value is preserved. |
| `minSize` | integer | no | range 0.. | The minimum number of instances to maintain in the warm pool. Default: `0`. Size your warm pool based on scaling patterns to balance cost and availability. Start with 10-20% of expected peak capacity. |
| `maxGroupPreparedCapacity` | integer | no |  | The maximum total number of instances across the warm pool and Auto Scaling group combined. This value controls the total prepared capacity available for your node group. |
| `poolState` | [WarmPoolState](shapes-2.md#warmpoolstate) | no |  | The desired state for warm pool instances. Default: `Stopped`. Valid values are `Stopped` (most cost-effective with EBS storage costs only), `Running` (fastest transition time with full EC2 costs), and `Hibernated` (balance between cost and speed, only supported on specific instance types). Warm pool instances in the `Hibernated` state are not supported with Bottlerocket AMIs. |
| `reuseOnScaleIn` | boolean | no |  | Indicates whether instances should return to the warm pool during scale-in events instead of being terminated. Default: `false`. Enable this to reduce costs by reusing instances. This feature is not supported for Bottlerocket AMIs. |

### WarmPoolState

- Kind: enum

| Value | Description |
|---|---|
| `STOPPED` |  |
| `RUNNING` |  |
| `HIBERNATED` |  |

### WorkloadIdentityConfigRequest

- Kind: structure
- The workload identity configuration for an EKS Pod Identity association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | no |  | Whether workload identity is enabled for the association. This value is required when you include `workloadIdentityConfig` in a create request. When you update an association, omit this value to keep the current value. |
| `templateArn` | string | no |  | The Amazon Resource Name (ARN) of the IAM workload identity template to use for the association. The template defines how attested facts about the workload, such as its Kubernetes namespace, service account, and Pod, are rendered into the workload's SPIFFE ID. The template's policy defines the attestation that a Pod must satisfy to receive a workload identity.<br>The template must be in the same Amazon Web Services account as the cluster. Provide `templateArn` and `providerArn` together. |
| `providerArn` | string | no |  | The Amazon Resource Name (ARN) of the IAM Workload Identity Provider to use for the association. The provider is the authority that issues the workload's identity context. It can be in the same Amazon Web Services account as the cluster, or it can be an organization-level provider. Provide `providerArn` and `templateArn` together. |

### WorkloadIdentityConfigResponse

- Kind: structure
- The workload identity configuration that's stored on an EKS Pod Identity association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | no |  | Whether workload identity is enabled for the association. When this value is `false`, the `templateArn` and `providerArn` values, if present, aren't in effect. |
| `templateArn` | string | no |  | The Amazon Resource Name (ARN) of the IAM workload identity template that's stored on the association. |
| `providerArn` | string | no |  | The Amazon Resource Name (ARN) of the IAM Workload Identity Provider that's stored on the association. |

### ZonalShiftConfigRequest

- Kind: structure
- The configuration for zonal shift for the cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | no |  | If zonal shift is enabled, Amazon Web Services configures zonal autoshift for the cluster. |

### ZonalShiftConfigResponse

- Kind: structure
- The status of zonal shift configuration for the cluster

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | no |  | Whether the zonal shift is enabled. |

### configStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `DELETING` |  |
| `ACTIVE` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/eks/service/2017-11-01/eks-2017-11-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Deprecated: members of the data type `ClusterVersionInformation`: the model description of `status` says "This field is deprecated. Use versionStatus instead, as that field matches for input and output of this action.".
- Deprecated: members of the data type `EncryptionConfig`: `resources` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Deprecated. Amazon EKS encrypts all Kubernetes API data by default, so this value no longer determines which resources are encrypted.", since "2025-03-05").

## Related

- [README](README.md)
