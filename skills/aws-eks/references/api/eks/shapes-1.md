---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/eks/service/2017-11-01/eks-2017-11-01.json
---

# Amazon Elastic Kubernetes Service data types (eks) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `eks`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/eks/service/2017-11-01/eks-2017-11-01.json#L3337-L3347 (shape `CapabilityDeletePropagationPolicy`, lines 3337-3347 of the model file, verbatim):

```json
    "com.amazonaws.eks#CapabilityDeletePropagationPolicy": {
      "type": "enum",
      "members": {
        "RETAIN": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "RETAIN"
          }
        }
      }
    },
```

## Options / Props

### AMITypes

- Kind: enum

| Value | Description |
|---|---|
| `AL2_x86_64` |  |
| `AL2_x86_64_GPU` |  |
| `AL2_ARM_64` |  |
| `CUSTOM` |  |
| `BOTTLEROCKET_ARM_64` |  |
| `BOTTLEROCKET_x86_64` |  |
| `BOTTLEROCKET_ARM_64_FIPS` |  |
| `BOTTLEROCKET_x86_64_FIPS` |  |
| `BOTTLEROCKET_ARM_64_NVIDIA` |  |
| `BOTTLEROCKET_x86_64_NVIDIA` |  |
| `BOTTLEROCKET_ARM_64_NVIDIA_FIPS` |  |
| `BOTTLEROCKET_x86_64_NVIDIA_FIPS` |  |
| `WINDOWS_CORE_2019_x86_64` |  |
| `WINDOWS_FULL_2019_x86_64` |  |
| `WINDOWS_CORE_2022_x86_64` |  |
| `WINDOWS_FULL_2022_x86_64` |  |
| `WINDOWS_CORE_2025_x86_64` |  |
| `WINDOWS_FULL_2025_x86_64` |  |
| `AL2023_x86_64_STANDARD` |  |
| `AL2023_ARM_64_STANDARD` |  |
| `AL2023_x86_64_NEURON` |  |
| `AL2023_x86_64_NVIDIA` |  |
| `AL2023_ARM_64_NVIDIA` |  |

### AccessConfigResponse

- Kind: structure
- The access configuration for the cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bootstrapClusterCreatorAdminPermissions` | boolean | no |  | Specifies whether or not the cluster creator IAM principal was set as a cluster admin access entry during cluster creation time. |
| `authenticationMode` | [AuthenticationMode](shapes-1.md#authenticationmode) | no |  | The current authentication mode of the cluster. |

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You don't have permissions to perform the requested operation. The [IAM principal](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_terms-and-concepts.html) making the request must have at least one IAM permissions policy attached that grants the required permissions. For more information, see [Access management](https://docs.aws.amazon.com/IAM/latest/UserGuide/access.html) in the IAM User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | You do not have sufficient access to perform this action. |

### AccessEntry

- Kind: structure
- An access entry allows an IAM principal (user or role) to access your cluster. Access entries can replace the need to maintain the `aws-auth` `ConfigMap` for authentication. For more information about access entries, see [Access entries](https://docs.aws.amazon.com/eks/latest/userguide/access-entries.html) in the Amazon EKS User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterName` | string | no |  | The name of your cluster. |
| `principalArn` | string | no |  | The ARN of the IAM principal for the access entry. If you ever delete the IAM principal with this ARN, the access entry isn't automatically deleted. We recommend that you delete the access entry with an ARN for an IAM principal that you delete. If you don't delete the access entry and ever recreate the IAM principal, even if it has the same ARN, the access entry won't work. This is because even though the ARN is the same for the recreated IAM principal, the `roleID` or `userID` (you can see this with the Security Token Service `GetCallerIdentity` API) is different for the recreated IAM principal than it was for the original IAM principal. Even though you don't see the IAM principal's `roleID` or `userID` for an access entry, Amazon EKS stores it with the access entry. |
| `kubernetesGroups` | list<string> | no |  | A `name` that you've specified in a Kubernetes `RoleBinding` or `ClusterRoleBinding` object so that Kubernetes authorizes the `principalARN` access to cluster objects. |
| `accessEntryArn` | string | no |  | The ARN of the access entry. |
| `createdAt` | timestamp | no |  | The Unix epoch timestamp at object creation. |
| `modifiedAt` | timestamp | no |  | The Unix epoch timestamp for the last modification to the object. |
| `tags` | map<string, string> | no | length 1..50 | Metadata that assists with categorization and organization. Each tag consists of a key and an optional value. You define both. Tags don't propagate to any other cluster or Amazon Web Services resources. |
| `username` | string | no |  | The `name` of a user that can authenticate to your cluster. |
| `type` | string | no |  | The type of the access entry. |

### AccessPolicy

- Kind: structure
- An access policy includes permissions that allow Amazon EKS to authorize an IAM principal to work with Kubernetes objects on your cluster. The policies are managed by Amazon EKS, but they're not IAM policies. You can't view the permissions in the policies using the API. The permissions for many of the policies are similar to the Kubernetes `cluster-admin`, `admin`, `edit`, and `view` cluster roles. For more information about these cluster roles, see [User-facing roles](https://kubernetes.io/docs/reference/access-authn-authz/rbac/#user-facing-roles) in the Kubernetes documentation. To view the contents of the policies, see [Access policy permissions](https://docs.aws.amazon.com/eks/latest/userguide/access-policies.html#access-policy-permissions) in the Amazon EKS User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the access policy. |
| `arn` | string | no |  | The ARN of the access policy. |

### AccessScope

- Kind: structure
- The scope of an `AccessPolicy` that's associated to an `AccessEntry`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [AccessScopeType](shapes-1.md#accessscopetype) | no |  | The scope type of an access policy. |
| `namespaces` | list<string> | no |  | A Kubernetes `namespace` that an access policy is scoped to. A value is required if you specified `namespace` for `Type`. |

### AccessScopeType

- Kind: enum

| Value | Description |
|---|---|
| `cluster` |  |
| `namespace` |  |

### AckConfigRequest

- Kind: structure
- Configuration settings for an ACK (Amazon Web Services Controllers for Kubernetes) capability. This includes whether controllers can resolve cross-namespace resource references and which ACK service controllers are disabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enableCrossNamespace` | boolean | no |  | Specifies whether ACK controllers resolve resource references to resources in a different Kubernetes namespace. Set this value to `true` to allow references to resolve to resources in another namespace. If you don't specify this value, or you omit the `ack` configuration entirely, the capability is created with this value set to `false` and references must remain within the same namespace. |
| `disabledServices` | list<string> | no | length 0..200 | A list of ACK service names whose controllers are turned off for this capability, for example `s3`, `ec2`, and `iam`. Resources of a disabled service aren't reconciled until you re-enable the service. To keep all services enabled, omit this field or specify an empty list. An unrecognized service name is accepted and stored but turns nothing off, and `DescribeCapability` returns the list exactly as you supplied it. For more information, see [ACK capability configuration options](https://docs.aws.amazon.com/eks/latest/userguide/create-ack-capability.html#ack-configuration-options) in the Amazon EKS User Guide. |

### AckConfigResponse

- Kind: structure
- The response object containing configuration details for an ACK (Amazon Web Services Controllers for Kubernetes) capability.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enableCrossNamespace` | boolean | no |  | Indicates whether ACK controllers resolve resource references to resources in a different Kubernetes namespace. This value reflects the setting that's in effect, and is `false` if you never specified a value. Capabilities that were using cross-namespace references before this setting became available have this value set to `true`, so their behavior is unchanged. |
| `disabledServices` | list<string> | no | length 0..200 | The list of ACK service names whose controllers are turned off for this capability. Existing custom resource definitions remain installed, and resources of a disabled service aren't reconciled until the service is re-enabled. |

### ActiveCertificateAuthority

- Kind: structure
- Identifies the certificate authority that is currently signing certificates for the cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no |  | The unique identifier of the certificate authority that is currently signing certificates for the cluster. |
| `activatedBy` | [CertificateAuthorityActivatedBy](shapes-1.md#certificateauthorityactivatedby) | no |  | The entity that activated the current signing certificate authority, either `CUSTOMER` or `EKS`. |

### Addon

- Kind: structure
- An Amazon EKS add-on. For more information, see [Amazon EKS add-ons](https://docs.aws.amazon.com/eks/latest/userguide/eks-add-ons.html) in the Amazon EKS User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `addonName` | string | no |  | The name of the add-on. |
| `clusterName` | string | no | length 1..100; pattern `^[0-9A-Za-z][A-Za-z0-9\-_]*$` | The name of your cluster. |
| `status` | [AddonStatus](shapes-1.md#addonstatus) | no |  | The status of the add-on. |
| `addonVersion` | string | no |  | The version of the add-on. |
| `health` | [AddonHealth](shapes-1.md#addonhealth) | no |  | An object that represents the health of the add-on. |
| `addonArn` | string | no |  | The Amazon Resource Name (ARN) of the add-on. |
| `createdAt` | timestamp | no |  | The Unix epoch timestamp at object creation. |
| `modifiedAt` | timestamp | no |  | The Unix epoch timestamp for the last modification to the object. |
| `serviceAccountRoleArn` | string | no |  | The Amazon Resource Name (ARN) of the IAM role that's bound to the Kubernetes `ServiceAccount` object that the add-on uses. |
| `tags` | map<string, string> | no | length 1..50 | Metadata that assists with categorization and organization. Each tag consists of a key and an optional value. You define both. Tags don't propagate to any other cluster or Amazon Web Services resources. |
| `publisher` | string | no |  | The publisher of the add-on. |
| `owner` | string | no |  | The owner of the add-on. |
| `marketplaceInformation` | [MarketplaceInformation](shapes-1.md#marketplaceinformation) | no |  | Information about an Amazon EKS add-on from the Amazon Web Services Marketplace. |
| `configurationValues` | string | no |  | The configuration values that you provided. |
| `podIdentityAssociations` | list<string> | no |  | An array of EKS Pod Identity associations owned by the add-on. Each association maps a role to a service account in a namespace in the cluster.<br>For more information, see [Attach an IAM Role to an Amazon EKS add-on using EKS Pod Identity](https://docs.aws.amazon.com/eks/latest/userguide/add-ons-iam.html) in the Amazon EKS User Guide. |
| `namespaceConfig` | [AddonNamespaceConfigResponse](shapes-1.md#addonnamespaceconfigresponse) | no |  | The namespace configuration for the addon. This specifies the Kubernetes namespace where the addon is installed. |

### AddonCompatibilityDetail

- Kind: structure
- The summary information about the Amazon EKS add-on compatibility for the next Kubernetes version for an insight check in the `UPGRADE_READINESS` category.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the Amazon EKS add-on. |
| `compatibleVersions` | list<string> | no |  | The list of compatible Amazon EKS add-on versions for the next Kubernetes version. |

### AddonHealth

- Kind: structure
- The health of the add-on.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `issues` | list<[AddonIssue](shapes-1.md#addonissue)> | no |  | An object representing the health issues for an add-on. |

### AddonInfo

- Kind: structure
- Information about an add-on.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `addonName` | string | no |  | The name of the add-on. |
| `type` | string | no |  | The type of the add-on. |
| `addonVersions` | list<[AddonVersionInfo](shapes-1.md#addonversioninfo)> | no |  | An object representing information about available add-on versions and compatible Kubernetes versions. |
| `publisher` | string | no |  | The publisher of the add-on. |
| `owner` | string | no |  | The owner of the add-on. |
| `marketplaceInformation` | [MarketplaceInformation](shapes-1.md#marketplaceinformation) | no |  | Information about the add-on from the Amazon Web Services Marketplace. |
| `defaultNamespace` | string | no |  | The default Kubernetes namespace where this addon is typically installed if no custom namespace is specified. |

### AddonIssue

- Kind: structure
- An issue related to an add-on.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | [AddonIssueCode](shapes-1.md#addonissuecode) | no |  | A code that describes the type of issue. |
| `message` | string | no |  | A message that provides details about the issue and what might cause it. |
| `resourceIds` | list<string> | no |  | The resource IDs of the issue. |

### AddonIssueCode

- Kind: enum

| Value | Description |
|---|---|
| `AccessDenied` |  |
| `InternalFailure` |  |
| `ClusterUnreachable` |  |
| `InsufficientNumberOfReplicas` |  |
| `ConfigurationConflict` |  |
| `AdmissionRequestDenied` |  |
| `UnsupportedAddonModification` |  |
| `K8sResourceNotFound` |  |
| `AddonSubscriptionNeeded` |  |
| `AddonPermissionFailure` |  |

### AddonNamespaceConfigRequest

- Kind: structure
- The namespace configuration request object for specifying a custom namespace when creating an addon.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `namespace` | string | no | length 1..63 | The name of the Kubernetes namespace to install the addon in. Must be a valid RFC 1123 DNS label. |

### AddonNamespaceConfigResponse

- Kind: structure
- The namespace configuration response object containing information about the namespace where an addon is installed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `namespace` | string | no | length 1..63 | The name of the Kubernetes namespace where the addon is installed. |

### AddonPodIdentityAssociations

- Kind: structure
- A type of EKS Pod Identity association owned by an Amazon EKS add-on.<br>Each association maps a role to a service account in a namespace in the cluster.<br>For more information, see [Attach an IAM Role to an Amazon EKS add-on using EKS Pod Identity](https://docs.aws.amazon.com/eks/latest/userguide/add-ons-iam.html) in the Amazon EKS User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceAccount` | string | yes |  | The name of a Kubernetes Service Account. |
| `roleArn` | string | yes |  | The ARN of an IAM Role. |

### AddonPodIdentityConfiguration

- Kind: structure
- Information about how to configure IAM for an add-on.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceAccount` | string | no |  | The Kubernetes Service Account name used by the add-on. |
| `recommendedManagedPolicies` | list<string> | no |  | A suggested IAM Policy for the add-on. |

### AddonStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `CREATE_FAILED` |  |
| `UPDATING` |  |
| `DELETING` |  |
| `DELETE_FAILED` |  |
| `DEGRADED` |  |
| `UPDATE_FAILED` |  |

### AddonVersionInfo

- Kind: structure
- Information about an add-on version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `addonVersion` | string | no |  | The version of the add-on. |
| `architecture` | list<string> | no |  | The architectures that the version supports. |
| `computeTypes` | list<string> | no |  | Indicates the compute type of the add-on version. |
| `compatibilities` | list<[Compatibility](shapes-1.md#compatibility)> | no |  | An object representing the compatibilities of a version. |
| `requiresConfiguration` | boolean | no | model default `false` | Whether the add-on requires configuration. |
| `requiresIamPermissions` | boolean | no | model default `false` | Indicates if the add-on requires IAM Permissions to operate, such as networking permissions. |

### AllowedValuesConstraint

- Kind: structure
- A constraint specifying the allowed values for a parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allowedValues` | list<string> | no | length 0..20 | The list of allowed values. |

### ArgoCdAwsIdcConfigRequest

- Kind: structure
- Configuration for integrating Argo CD with IAM Identity CenterIAM; Identity Center. This allows you to use your organization's identity provider for authentication to Argo CD.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `idcInstanceArn` | string | yes |  | The Amazon Resource Name (ARN) of the IAM Identity CenterIAM; Identity Center instance to use for authentication. |
| `idcRegion` | string | no |  | The Region where your IAM Identity CenterIAM; Identity Center instance is located. |

### ArgoCdAwsIdcConfigResponse

- Kind: structure
- The response object containing IAM Identity CenterIAM; Identity Center configuration details for an Argo CD capability.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `idcInstanceArn` | string | no |  | The Amazon Resource Name (ARN) of the IAM Identity CenterIAM; Identity Center instance used for authentication. |
| `idcRegion` | string | no |  | The Region where the IAM Identity CenterIAM; Identity Center instance is located. |
| `idcManagedApplicationArn` | string | no |  | The Amazon Resource Name (ARN) of the managed application created in IAM Identity CenterIAM; Identity Center for this Argo CD capability. This application is automatically created and managed by Amazon EKS. |

### ArgoCdNetworkAccessConfigRequest

- Kind: structure
- Configuration for network access to the Argo CD capability's managed API server endpoint. When VPC endpoint IDs are specified, public access is blocked and the Argo CD server is only accessible through the specified VPC endpoints.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vpceIds` | list<string> | no |  | A list of VPC endpoint IDs to associate with the managed Argo CD API server endpoint. Each VPC endpoint provides private connectivity from a specific VPC to the Argo CD server. You can specify multiple VPC endpoint IDs to enable access from multiple VPCs. |

### ArgoCdNetworkAccessConfigResponse

- Kind: structure
- The response object containing network access configuration for the Argo CD capability's managed API server endpoint. If VPC endpoint IDs are present, public access is blocked and the Argo CD server is only accessible through the specified VPC endpoints.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vpceIds` | list<string> | no |  | The list of VPC endpoint IDs associated with the managed Argo CD API server endpoint. Each VPC endpoint provides private connectivity from a specific VPC to the Argo CD server. |

### ArgoCdRole

- Kind: enum

| Value | Description |
|---|---|
| `ADMIN` |  |
| `EDITOR` |  |
| `VIEWER` |  |

### AssociatedAccessPolicy

- Kind: structure
- An access policy association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyArn` | string | no |  | The ARN of the `AccessPolicy`. |
| `accessScope` | [AccessScope](shapes-1.md#accessscope) | no |  | The scope of the access policy. |
| `associatedAt` | timestamp | no |  | The date and time the `AccessPolicy` was associated with an `AccessEntry`. |
| `modifiedAt` | timestamp | no |  | The Unix epoch timestamp for the last modification to the object. |

### AuthenticationMode

- Kind: enum

| Value | Description |
|---|---|
| `API` |  |
| `API_AND_CONFIG_MAP` |  |
| `CONFIG_MAP` |  |

### AutoScalingGroup

- Kind: structure
- An Auto Scaling group that is associated with an Amazon EKS managed node group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the Auto Scaling group associated with an Amazon EKS managed node group. |

### BadRequestException

- Kind: structure (error, client, HTTP 400)
- This exception is thrown if the request contains a semantic error. The precise meaning will depend on the API, and will be documented in the error message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | This exception is thrown if the request contains a semantic error. The precise meaning will depend on the API, and will be documented in the error message. |

### BlockStorage

- Kind: structure
- Indicates the current configuration of the block storage capability on your EKS Auto Mode cluster. For example, if the capability is enabled or disabled. If the block storage capability is enabled, EKS Auto Mode will create and delete EBS volumes in your Amazon Web Services account. For more information, see EKS Auto Mode block storage capability in the Amazon EKS User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | no |  | Indicates if the block storage capability is enabled on your EKS Auto Mode cluster. If the block storage capability is enabled, EKS Auto Mode will create and delete EBS volumes in your Amazon Web Services account. |

### Cancellation

- Kind: structure
- Contains information about the latest cancellation of an update to an Amazon EKS cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [CancellationStatus](shapes-1.md#cancellationstatus) | no |  | The current status of the cancellation. Valid values are `InProgress`, `Failed`, and `Successful`. |
| `reason` | string | no |  | A message providing additional details about the cancellation, such as the reason for the cancellation or failure details. |

### CancellationStatus

- Kind: enum

| Value | Description |
|---|---|
| `InProgress` |  |
| `Failed` |  |
| `Successful` |  |

### CapabilityDeletePropagationPolicy

- Kind: enum

| Value | Description |
|---|---|
| `RETAIN` |  |

### CapabilityHealth

- Kind: structure
- Health information for a capability, including any issues that may be affecting its operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `issues` | list<[CapabilityIssue](shapes-1.md#capabilityissue)> | no |  | A list of issues affecting the capability. If this list is empty, the capability is healthy. |

### CapabilityIssue

- Kind: structure
- An issue affecting a capability's health or operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | [CapabilityIssueCode](shapes-1.md#capabilityissuecode) | no |  | A code identifying the type of issue. This can be used to programmatically handle specific issue types. |
| `message` | string | no |  | A human-readable message describing the issue and potential remediation steps. |

### CapabilityIssueCode

- Kind: enum

| Value | Description |
|---|---|
| `AccessDenied` |  |
| `ClusterUnreachable` |  |

### CapabilityStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `CREATE_FAILED` |  |
| `UPDATING` |  |
| `DELETING` |  |
| `DELETE_FAILED` |  |
| `ACTIVE` |  |
| `DEGRADED` |  |

### CapabilitySummary

- Kind: structure
- A summary of a capability, containing basic information without the full configuration details. This is returned by the `ListCapabilities` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `capabilityName` | string | no |  | The unique name of the capability within the cluster. |
| `arn` | string | no |  | The Amazon Resource Name (ARN) of the capability. |
| `type` | [CapabilityType](shapes-1.md#capabilitytype) | no |  | The type of capability. Valid values are `ACK`, `ARGOCD`, or `KRO`. |
| `status` | [CapabilityStatus](shapes-1.md#capabilitystatus) | no |  | The current status of the capability. |
| `version` | string | no |  | The version of the capability software that is currently running. |
| `createdAt` | timestamp | no |  | The Unix epoch timestamp in seconds for when the capability was created. |
| `modifiedAt` | timestamp | no |  | The Unix epoch timestamp in seconds for when the capability was last modified. |

### CapabilityType

- Kind: enum

| Value | Description |
|---|---|
| `ACK` |  |
| `KRO` |  |
| `ARGOCD` |  |

### CapacityTypes

- Kind: enum

| Value | Description |
|---|---|
| `ON_DEMAND` |  |
| `SPOT` |  |
| `CAPACITY_BLOCK` |  |

### Category

- Kind: enum

| Value | Description |
|---|---|
| `UPGRADE_READINESS` |  |
| `MISCONFIGURATION` |  |
| `ROLLBACK_READINESS` |  |
| `CA_ROTATION` |  |

### Certificate

- Kind: structure
- An object representing the `certificate-authority-data` for your cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `data` | string | no |  | The Base64-encoded certificate data required to communicate with your cluster. Add this to the `certificate-authority-data` section of the `kubeconfig` file for your cluster. |
| `active` | [ActiveCertificateAuthority](shapes-1.md#activecertificateauthority) | no |  | An object identifying the certificate authority that is currently signing certificates for the cluster. |

### CertificateAuthority

- Kind: structure
- An object representing a certificate authority (CA) for an Amazon EKS cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no |  | The unique identifier of the certificate authority. |
| `createdAt` | timestamp | no |  | The Unix epoch timestamp in seconds for when the certificate authority was created. |
| `createdBy` | [CertificateAuthorityCreatedBy](shapes-1.md#certificateauthoritycreatedby) | no |  | The entity that created the certificate authority. Certificate authorities that you create are `CUSTOMER`; those that Amazon EKS provisions on your behalf, such as a cluster's initial certificate authority, are `EKS`. |
| `activatedAt` | timestamp | no |  | The Unix epoch timestamp in seconds for when the certificate authority was last activated as the cluster's signer. This value is absent if the certificate authority has never been activated. |
| `activatedBy` | [CertificateAuthorityActivatedBy](shapes-1.md#certificateauthorityactivatedby) | no |  | The entity that most recently activated the certificate authority. A value of `EKS` indicates that Amazon EKS activated it automatically; `CUSTOMER` indicates that you activated it. |
| `signingStatus` | [CertificateAuthoritySigningStatus](shapes-1.md#certificateauthoritysigningstatus) | no |  | The signing status of the certificate authority. `IN_USE` means the certificate authority is currently signing certificates for the cluster, `ACTIVATING` means it's being promoted to the signer, and `NOT_USED` means it's trusted by the cluster (for example, a successor CA during a rotation, or a retired outgoing CA) but isn't the signer. |
| `distributionStatus` | [CertificateAuthorityDistributionStatus](shapes-1.md#certificateauthoritydistributionstatus) | no |  | The distribution status of the certificate authority, which tracks whether Amazon EKS has distributed its trust to the Amazon Web Services managed components in your cluster (the control plane, Amazon EKS Auto Mode instances, and Amazon Web Services Fargate nodes). Valid values are `IN_PROGRESS`, `COMPLETE`, `FAILED`, and `DELETING`. A successor CA can only be activated after its distribution status is `COMPLETE`. |
| `validity` | [CertificateAuthorityValidity](shapes-1.md#certificateauthorityvalidity) | no |  | The validity period of the certificate authority's certificate. |
| `scheduledEvents` | [CertificateAuthorityScheduledEvents](shapes-1.md#certificateauthorityscheduledevents) | no |  | The scheduled auto-activation events for the certificate authority, computed from its validity period. |
| `rollbackAvailable` | boolean | no |  | Indicates whether CA rollback is still available for this certificate authority. After you activate a successor CA, rollback lets you revert to the outgoing CA for a limited period while you finish updating any worker nodes or clients that were missed. |
| `data` | string | no |  | The Base64-encoded public certificate of the certificate authority. |

### CertificateAuthorityActivatedBy

- Kind: enum

| Value | Description |
|---|---|
| `EKS` |  |
| `CUSTOMER` |  |

### CertificateAuthorityCreatedBy

- Kind: enum

| Value | Description |
|---|---|
| `EKS` |  |
| `CUSTOMER` |  |

### CertificateAuthorityDistributionStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `COMPLETE` |  |
| `FAILED` |  |
| `DELETING` |  |

### CertificateAuthorityScheduledEvents

- Kind: structure
- The scheduled events during which Amazon EKS may automatically activate a certificate authority, computed from its validity period. These events help ensure that a cluster's signing certificate authority is rotated before its certificate expires.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `firstAutoActivation` | timestamp | no |  | The earliest Unix epoch timestamp in seconds at which Amazon EKS may automatically activate this certificate authority. |
| `finalAutoActivation` | timestamp | no |  | The Unix epoch timestamp in seconds by which Amazon EKS will automatically activate this certificate authority if you haven't already activated it. |

### CertificateAuthoritySigningStatus

- Kind: enum

| Value | Description |
|---|---|
| `NOT_USED` |  |
| `ACTIVATING` |  |
| `IN_USE` |  |

### CertificateAuthoritySummary

- Kind: structure
- Summary information about a certificate authority (CA) for an Amazon EKS cluster, returned by [`ListCertificateAuthorities`](https://docs.aws.amazon.com/eks/latest/APIReference/API_ListCertificateAuthorities.html) and the certificate-authority write operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no |  | The unique identifier of the certificate authority. |
| `createdAt` | timestamp | no |  | The Unix epoch timestamp in seconds for when the certificate authority was created. |
| `createdBy` | [CertificateAuthorityCreatedBy](shapes-1.md#certificateauthoritycreatedby) | no |  | The entity that created the certificate authority, either `CUSTOMER` or `EKS`. |
| `activatedAt` | timestamp | no |  | The Unix epoch timestamp in seconds for when the certificate authority was last activated. This value is absent if the certificate authority has never been activated. |
| `activatedBy` | [CertificateAuthorityActivatedBy](shapes-1.md#certificateauthorityactivatedby) | no |  | The entity that most recently activated the certificate authority, either `CUSTOMER` or `EKS`. |
| `signingStatus` | [CertificateAuthoritySigningStatus](shapes-1.md#certificateauthoritysigningstatus) | no |  | The signing status of the certificate authority: `IN_USE`, `ACTIVATING`, or `NOT_USED`. |
| `distributionStatus` | [CertificateAuthorityDistributionStatus](shapes-1.md#certificateauthoritydistributionstatus) | no |  | The distribution status of the certificate authority: `IN_PROGRESS`, `COMPLETE`, `FAILED`, or `DELETING`. |

### CertificateAuthorityValidity

- Kind: structure
- The validity period of a certificate authority's certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `notBefore` | timestamp | no |  | The Unix epoch timestamp in seconds for the start of the certificate authority's validity period. |
| `notAfter` | timestamp | no |  | The Unix epoch timestamp in seconds for the end of the certificate authority's validity period. |

### ClientException

- Kind: structure (error, client, HTTP 400)
- These errors are usually caused by a client action. Actions can include using an action or resource on behalf of an [IAM principal](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_terms-and-concepts.html) that doesn't have permissions to use the action or resource or specifying an identifier that is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterName` | string | no |  | The Amazon EKS cluster associated with the exception. |
| `nodegroupName` | string | no |  | The Amazon EKS managed node group associated with the exception. |
| `addonName` | string | no |  | The Amazon EKS add-on name associated with the exception. |
| `subscriptionId` | string | no |  | The Amazon EKS subscription ID with the exception. |
| `message` | string | no |  | These errors are usually caused by a client action. Actions can include using an action or resource on behalf of an [IAM principal](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_terms-and-concepts.html) that doesn't have permissions to use the action or resource or specifying an identifier that is not valid. |

### ClientStat

- Kind: structure
- Details about clients using the deprecated resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userAgent` | string | no |  | The user agent of the Kubernetes client using the deprecated resource. |
| `numberOfRequestsLast30Days` | integer | no | model default `0` | The number of requests from the Kubernetes client seen over the last 30 days. |
| `lastRequestTime` | timestamp | no |  | The timestamp of the last request seen from the Kubernetes client. |

### ClusterHealth

- Kind: structure
- An object representing the health of your Amazon EKS cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `issues` | list<[ClusterIssue](shapes-1.md#clusterissue)> | no |  | An object representing the health issues of your Amazon EKS cluster. |

### ClusterIssue

- Kind: structure
- An issue with your Amazon EKS cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | [ClusterIssueCode](shapes-1.md#clusterissuecode) | no |  | The error code of the issue. |
| `message` | string | no |  | A description of the issue. |
| `resourceIds` | list<string> | no |  | The resource IDs that the issue relates to. |

### ClusterIssueCode

- Kind: enum

| Value | Description |
|---|---|
| `AccessDenied` |  |
| `ClusterUnreachable` |  |
| `ConfigurationConflict` |  |
| `InternalFailure` |  |
| `ResourceLimitExceeded` |  |
| `ResourceNotFound` |  |
| `IamRoleNotFound` |  |
| `VpcNotFound` |  |
| `InsufficientFreeAddresses` |  |
| `Ec2ServiceNotSubscribed` |  |
| `Ec2SubnetNotFound` |  |
| `Ec2SecurityGroupNotFound` |  |
| `KmsGrantRevoked` |  |
| `KmsKeyNotFound` |  |
| `KmsKeyMarkedForDeletion` |  |
| `KmsKeyDisabled` |  |
| `StsRegionalEndpointDisabled` |  |
| `UnsupportedVersion` |  |
| `Other` |  |

### ClusterStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `DELETING` |  |
| `FAILED` |  |
| `UPDATING` |  |
| `PENDING` |  |

### ClusterVersionStatus

- Kind: enum

| Value | Description |
|---|---|
| `unsupported` |  |
| `standard-support` |  |
| `extended-support` |  |

### Compatibility

- Kind: structure
- Compatibility information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterVersion` | string | no |  | The supported Kubernetes version of the cluster. |
| `platformVersions` | list<string> | no |  | The supported compute platform. |
| `defaultVersion` | boolean | no | model default `false` | The supported default version. |

### ComputeConfigRequest

- Kind: structure
- Request to update the configuration of the compute capability of your EKS Auto Mode cluster. For example, enable the capability. For more information, see EKS Auto Mode compute capability in the Amazon EKS User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | no |  | Request to enable or disable the compute capability on your EKS Auto Mode cluster. If the compute capability is enabled, EKS Auto Mode will create and delete EC2 Managed Instances in your Amazon Web Services account. |
| `nodePools` | list<string> | no |  | Configuration for node pools that defines the compute resources for your EKS Auto Mode cluster. For more information, see EKS Auto Mode Node Pools in the Amazon EKS User Guide. |
| `nodeRoleArn` | string | no |  | The ARN of the IAM Role EKS will assign to EC2 Managed Instances in your EKS Auto Mode cluster. This value cannot be changed after the compute capability of EKS Auto Mode is enabled. For more information, see the IAM Reference in the Amazon EKS User Guide. |

### ComputeConfigResponse

- Kind: structure
- Indicates the status of the request to update the compute capability of your EKS Auto Mode cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | no |  | Indicates if the compute capability is enabled on your EKS Auto Mode cluster. If the compute capability is enabled, EKS Auto Mode will create and delete EC2 Managed Instances in your Amazon Web Services account. |
| `nodePools` | list<string> | no |  | Indicates the current configuration of node pools in your EKS Auto Mode cluster. For more information, see EKS Auto Mode Node Pools in the Amazon EKS User Guide. |
| `nodeRoleArn` | string | no |  | The ARN of the IAM Role EKS will assign to EC2 Managed Instances in your EKS Auto Mode cluster. |

### ConnectorConfigProvider

- Kind: enum

| Value | Description |
|---|---|
| `EKS_ANYWHERE` |  |
| `ANTHOS` |  |
| `GKE` |  |
| `AKS` |  |
| `OPENSHIFT` |  |
| `TANZU` |  |
| `RANCHER` |  |
| `EC2` |  |
| `OTHER` |  |

### ConnectorConfigRequest

- Kind: structure
- The configuration sent to a cluster for configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `roleArn` | string | yes |  | The Amazon Resource Name (ARN) of the role that is authorized to request the connector configuration. |
| `provider` | [ConnectorConfigProvider](shapes-1.md#connectorconfigprovider) | yes |  | The cloud provider for the target cluster to connect. |

### ConnectorConfigResponse

- Kind: structure
- The full description of your connected cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `activationId` | string | no |  | A unique ID associated with the cluster for registration purposes. |
| `activationCode` | string | no |  | A unique code associated with the cluster for registration purposes. |
| `activationExpiry` | timestamp | no |  | The expiration time of the connected cluster. The cluster's YAML file must be applied through the native provider. |
| `provider` | string | no |  | The cluster's cloud service provider. |
| `roleArn` | string | no |  | The Amazon Resource Name (ARN) of the role to communicate with services from the connected Kubernetes cluster. |

### ControlPlaneEgressModeType

- Kind: enum

| Value | Description |
|---|---|
| `AWS_MANAGED` |  |
| `CUSTOMER_ROUTED` |  |
| `CUSTOMER_ISOLATED` |  |

### CrdManagementConfiguration

- Kind: structure
- Indicates the current configuration of Gateway API custom resource definition (CRD) management on your EKS Auto Mode cluster. For example, if CRD management is enabled or disabled. For more information, see EKS Auto Mode load balancing capability in the Amazon EKS User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `managed` | boolean | no |  | Indicates if Gateway API CRD management is enabled on your EKS Auto Mode cluster. If CRD management is enabled, EKS Auto Mode will create and update the Gateway API CRDs in your EKS Auto Mode cluster. |

### CreateAccessConfigRequest

- Kind: structure
- The access configuration information for the cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bootstrapClusterCreatorAdminPermissions` | boolean | no |  | Specifies whether or not the cluster creator IAM principal was set as a cluster admin access entry during cluster creation time. The default value is `true`. |
| `authenticationMode` | [AuthenticationMode](shapes-1.md#authenticationmode) | no |  | The desired authentication mode for the cluster. If you create a cluster by using the EKS API, Amazon Web Services SDKs, or CloudFormation, the default is `CONFIG_MAP`. If you create the cluster by using the Amazon Web Services Management Console, the default value is `API_AND_CONFIG_MAP`. |

### DeprecationDetail

- Kind: structure
- The summary information about deprecated resource usage for an insight check in the `UPGRADE_READINESS` category.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `usage` | string | no |  | The deprecated version of the resource. |
| `replacedWith` | string | no |  | The newer version of the resource to migrate to if applicable. |
| `stopServingVersion` | string | no |  | The version of the software where the deprecated resource version will stop being served. |
| `startServingReplacementVersion` | string | no |  | The version of the software where the newer resource version became available to migrate to if applicable. |
| `clientStats` | list<[ClientStat](shapes-1.md#clientstat)> | no |  | Details about Kubernetes clients using the deprecated resources. |

### DurationConstraints

- Kind: structure
- Constraints for a duration parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `min` | string | no |  | The minimum allowed duration value. |
| `max` | string | no |  | The maximum allowed duration value. |

### DurationParameterConfig

- Kind: structure
- A duration parameter configuration with default value and constraints.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `defaultValue` | string | no |  | The default value for the duration parameter. |
| `constraints` | [DurationConstraints](shapes-1.md#durationconstraints) | no |  | The constraints for the duration parameter. |

### EksAnywhereSubscription

- Kind: structure
- An EKS Anywhere subscription authorizing the customer to support for licensed clusters and access to EKS Anywhere Curated Packages.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no |  | UUID identifying a subscription. |
| `arn` | string | no |  | The Amazon Resource Name (ARN) for the subscription. |
| `createdAt` | timestamp | no |  | The Unix timestamp in seconds for when the subscription was created. |
| `effectiveDate` | timestamp | no |  | The Unix timestamp in seconds for when the subscription is effective. |
| `expirationDate` | timestamp | no |  | The Unix timestamp in seconds for when the subscription will expire or auto renew, depending on the auto renew configuration of the subscription object. |
| `licenseQuantity` | integer | no | model default `0` | The number of licenses included in a subscription. Valid values are between 1 and 100. |
| `licenseType` | [EksAnywhereSubscriptionLicenseType](shapes-1.md#eksanywheresubscriptionlicensetype) | no |  | The type of licenses included in the subscription. Valid value is CLUSTER. With the CLUSTER license type, each license covers support for a single EKS Anywhere cluster. |
| `term` | [EksAnywhereSubscriptionTerm](shapes-1.md#eksanywheresubscriptionterm) | no |  | An EksAnywhereSubscriptionTerm object. |
| `status` | string | no |  | The status of a subscription. |
| `autoRenew` | boolean | no | model default `false` | A boolean indicating whether or not a subscription will auto renew when it expires. |
| `licenseArns` | list<string> | no |  | Amazon Web Services License Manager ARN associated with the subscription. |
| `licenses` | list<[License](shapes-1.md#license)> | no |  | Includes all of the claims in the license token necessary to validate the license for extended support. |
| `tags` | map<string, string> | no | length 1..50 | The metadata for a subscription to assist with categorization and organization. Each tag consists of a key and an optional value. Subscription tags do not propagate to any other resources associated with the subscription. |

### EksAnywhereSubscriptionLicenseType

- Kind: enum

| Value | Description |
|---|---|
| `Cluster` |  |

### EksAnywhereSubscriptionStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `UPDATING` |  |
| `EXPIRING` |  |
| `EXPIRED` |  |
| `DELETING` |  |

### EksAnywhereSubscriptionTerm

- Kind: structure
- An object representing the term duration and term unit type of your subscription. This determines the term length of your subscription. Valid values are MONTHS for term unit and 12 or 36 for term duration, indicating a 12 month or 36 month subscription.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `duration` | integer | no | model default `0` | The duration of the subscription term. Valid values are 12 and 36, indicating a 12 month or 36 month subscription. |
| `unit` | [EksAnywhereSubscriptionTermUnit](shapes-1.md#eksanywheresubscriptiontermunit) | no |  | The term unit of the subscription. Valid value is `MONTHS`. |

### EksAnywhereSubscriptionTermUnit

- Kind: enum

| Value | Description |
|---|---|
| `MONTHS` |  |

### ElasticLoadBalancing

- Kind: structure
- Indicates the current configuration of the load balancing capability on your EKS Auto Mode cluster. For example, if the capability is enabled or disabled. For more information, see EKS Auto Mode load balancing capability in the Amazon EKS User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | no |  | Indicates if the load balancing capability is enabled on your EKS Auto Mode cluster. If the load balancing capability is enabled, EKS Auto Mode will create and delete load balancers in your Amazon Web Services account. |
| `gatewayApi` | [GatewayApiConfiguration](shapes-1.md#gatewayapiconfiguration) | no |  | Indicates the current configuration of the Kubernetes Gateway API for the load balancing capability on your EKS Auto Mode cluster. For more information, see EKS Auto Mode load balancing capability in the Amazon EKS User Guide. |

### ErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `SubnetNotFound` |  |
| `SecurityGroupNotFound` |  |
| `EniLimitReached` |  |
| `IpNotAvailable` |  |
| `AccessDenied` |  |
| `OperationNotPermitted` |  |
| `VpcIdNotFound` |  |
| `Unknown` |  |
| `NodeCreationFailure` |  |
| `PodEvictionFailure` |  |
| `InsufficientFreeAddresses` |  |
| `ClusterUnreachable` |  |
| `InsufficientNumberOfReplicas` |  |
| `ConfigurationConflict` |  |
| `AdmissionRequestDenied` |  |
| `UnsupportedAddonModification` |  |
| `K8sResourceNotFound` |  |

### ErrorDetail

- Kind: structure
- An object representing an error when an asynchronous operation fails.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `errorCode` | [ErrorCode](shapes-1.md#errorcode) | no |  | A brief description of the error.<br>- SubnetNotFound: We couldn't find one of the subnets associated with the cluster.<br>- SecurityGroupNotFound: We couldn't find one of the security groups associated with the cluster.<br>- EniLimitReached: You have reached the elastic network interface limit for your account.<br>- IpNotAvailable: A subnet associated with the cluster doesn't have any available IP addresses.<br>- AccessDenied: You don't have permissions to perform the specified operation.<br>- OperationNotPermitted: The service role associated with the cluster doesn't have the required access permissions for Amazon EKS.<br>- VpcIdNotFound: We couldn't find the VPC associated with the cluster. |
| `errorMessage` | string | no |  | A more complete description of the error. |
| `resourceIds` | list<string> | no |  | An optional field that contains the resource IDs associated with the error. |

### FargateProfile

- Kind: structure
- An object representing an Fargate profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fargateProfileName` | string | no |  | The name of the Fargate profile. |
| `fargateProfileArn` | string | no |  | The full Amazon Resource Name (ARN) of the Fargate profile. |
| `clusterName` | string | no |  | The name of your cluster. |
| `createdAt` | timestamp | no |  | The Unix epoch timestamp at object creation. |
| `podExecutionRoleArn` | string | no |  | The Amazon Resource Name (ARN) of the `Pod` execution role to use for any `Pod` that matches the selectors in the Fargate profile. For more information, see [`Pod` execution role](https://docs.aws.amazon.com/eks/latest/userguide/pod-execution-role.html) in the Amazon EKS User Guide. |
| `subnets` | list<string> | no |  | The IDs of subnets to launch a `Pod` into. |
| `selectors` | list<[FargateProfileSelector](shapes-1.md#fargateprofileselector)> | no |  | The selectors to match for a `Pod` to use this Fargate profile. |
| `status` | [FargateProfileStatus](shapes-1.md#fargateprofilestatus) | no |  | The current status of the Fargate profile. |
| `tags` | map<string, string> | no | length 1..50 | Metadata that assists with categorization and organization. Each tag consists of a key and an optional value. You define both. Tags don't propagate to any other cluster or Amazon Web Services resources. |
| `health` | [FargateProfileHealth](shapes-1.md#fargateprofilehealth) | no |  | The health status of the Fargate profile. If there are issues with your Fargate profile's health, they are listed here. |

### FargateProfileHealth

- Kind: structure
- The health status of the Fargate profile. If there are issues with your Fargate profile's health, they are listed here.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `issues` | list<[FargateProfileIssue](shapes-1.md#fargateprofileissue)> | no |  | Any issues that are associated with the Fargate profile. |

### FargateProfileIssue

- Kind: structure
- An issue that is associated with the Fargate profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | [FargateProfileIssueCode](shapes-1.md#fargateprofileissuecode) | no |  | A brief description of the error. |
| `message` | string | no |  | The error message associated with the issue. |
| `resourceIds` | list<string> | no |  | The Amazon Web Services resources that are affected by this issue. |

### FargateProfileIssueCode

- Kind: enum

| Value | Description |
|---|---|
| `PodExecutionRoleAlreadyInUse` |  |
| `AccessDenied` |  |
| `ClusterUnreachable` |  |
| `InternalFailure` |  |

### FargateProfileSelector

- Kind: structure
- An object representing an Fargate profile selector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `namespace` | string | no |  | The Kubernetes `namespace` that the selector should match. |
| `labels` | map<string, string> | no |  | The Kubernetes labels that the selector should match. A pod must contain all of the labels that are specified in the selector for it to be considered a match. |

### FargateProfileStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `DELETING` |  |
| `CREATE_FAILED` |  |
| `DELETE_FAILED` |  |

### GatewayApiConfiguration

- Kind: structure
- Indicates the current configuration of the Kubernetes Gateway API for the load balancing capability on your EKS Auto Mode cluster. For more information, see EKS Auto Mode load balancing capability in the Amazon EKS User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `crds` | [CrdManagementConfiguration](shapes-1.md#crdmanagementconfiguration) | no |  | Indicates the current configuration of Gateway API custom resource definition (CRD) management on your EKS Auto Mode cluster. For example, if CRD management is enabled or disabled. |

### HorizontalPodAutoscalerControllerConfigRequest

- Kind: structure
- The horizontal pod autoscaler controller configuration for the Kubernetes controller manager.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `horizontalPodAutoscalerSyncPeriod` | string | no |  | The interval between each sync of the horizontal pod autoscaler. Valid values are single-unit durations such as `15s` or `1m`. |

### HorizontalPodAutoscalerControllerConfigResponse

- Kind: structure
- The horizontal pod autoscaler controller configuration for the Kubernetes controller manager.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `horizontalPodAutoscalerSyncPeriod` | string | no |  | The interval between each sync of the horizontal pod autoscaler. |

### HorizontalPodAutoscalerControllerVersionConfig

- Kind: structure
- The horizontal pod autoscaler controller version configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `horizontalPodAutoscalerSyncPeriod` | [DurationParameterConfig](shapes-1.md#durationparameterconfig) | no |  | The HPA sync period configuration with default value and constraints. |

### IdentityProviderConfig

- Kind: structure
- An object representing an identity provider configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | yes |  | The type of the identity provider configuration. The only type available is `oidc`. |
| `name` | string | yes |  | The name of the identity provider configuration. |

### Insight

- Kind: structure
- A check that provides recommendations to remedy potential upgrade-impacting issues.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no |  | The ID of the insight. |
| `name` | string | no |  | The name of the insight. |
| `category` | [Category](shapes-1.md#category) | no |  | The category of the insight. |
| `kubernetesVersion` | string | no |  | The Kubernetes minor version associated with an insight if applicable. |
| `lastRefreshTime` | timestamp | no |  | The time Amazon EKS last successfully completed a refresh of this insight check on the cluster. |
| `lastTransitionTime` | timestamp | no |  | The time the status of the insight last changed. |
| `description` | string | no |  | The description of the insight which includes alert criteria, remediation recommendation, and additional resources (contains Markdown). |
| `insightStatus` | [InsightStatus](shapes-1.md#insightstatus) | no |  | An object containing more detail on the status of the insight resource. |
| `recommendation` | string | no |  | A summary of how to remediate the finding of this insight if applicable. |
| `additionalInfo` | map<string, string> | no |  | Links to sources that provide additional context on the insight. |
| `resources` | list<[InsightResourceDetail](shapes-1.md#insightresourcedetail)> | no |  | The details about each resource listed in the insight check result. |
| `categorySpecificSummary` | [InsightCategorySpecificSummary](shapes-1.md#insightcategoryspecificsummary) | no |  | Summary information that relates to the category of the insight. Currently only returned with certain insights having category `UPGRADE_READINESS`. |

### InsightCategorySpecificSummary

- Kind: structure
- Summary information that relates to the category of the insight. Currently only returned with certain insights having category `UPGRADE_READINESS`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deprecationDetails` | list<[DeprecationDetail](shapes-1.md#deprecationdetail)> | no |  | The summary information about deprecated resource usage for an insight check in the `UPGRADE_READINESS` category. |
| `addonCompatibilityDetails` | list<[AddonCompatibilityDetail](shapes-1.md#addoncompatibilitydetail)> | no |  | A list of `AddonCompatibilityDetail` objects for Amazon EKS add-ons. |

### InsightResourceDetail

- Kind: structure
- Returns information about the resource being evaluated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `insightStatus` | [InsightStatus](shapes-1.md#insightstatus) | no |  | An object containing more detail on the status of the insight resource. |
| `kubernetesResourceUri` | string | no |  | The Kubernetes resource URI if applicable. |
| `arn` | string | no |  | The Amazon Resource Name (ARN) if applicable. |

### InsightStatus

- Kind: structure
- The status of the insight.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [InsightStatusValue](shapes-1.md#insightstatusvalue) | no |  | The status of the resource. |
| `reason` | string | no |  | Explanation on the reasoning for the status of the resource. |

### InsightStatusValue

- Kind: enum

| Value | Description |
|---|---|
| `PASSING` |  |
| `WARNING` |  |
| `ERROR` |  |
| `UNKNOWN` |  |

### InsightSummary

- Kind: structure
- The summarized description of the insight.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no |  | The ID of the insight. |
| `name` | string | no |  | The name of the insight. |
| `category` | [Category](shapes-1.md#category) | no |  | The category of the insight. |
| `kubernetesVersion` | string | no |  | The Kubernetes minor version associated with an insight if applicable. |
| `lastRefreshTime` | timestamp | no |  | The time Amazon EKS last successfully completed a refresh of this insight check on the cluster. |
| `lastTransitionTime` | timestamp | no |  | The time the status of the insight last changed. |
| `description` | string | no |  | The description of the insight which includes alert criteria, remediation recommendation, and additional resources (contains Markdown). |
| `insightStatus` | [InsightStatus](shapes-1.md#insightstatus) | no |  | An object containing more detail on the status of the insight. |

### InsightsFilter

- Kind: structure
- The criteria to use for the insights.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `categories` | list<[Category](shapes-1.md#category)> | no |  | The categories to use to filter insights. The following lists the available categories:<br>- `UPGRADE_READINESS`: Amazon EKS identifies issues that could impact your ability to upgrade to new versions of Kubernetes. These are called upgrade insights.<br>- `MISCONFIGURATION`: Amazon EKS identifies misconfiguration in your EKS Hybrid Nodes setup that could impair functionality of your cluster or workloads. These are called configuration insights.<br>- `CA_ROTATION`: Amazon EKS identifies issues that could impact your ability to complete a cluster certificate authority (CA) rotation. These are called CA rotation insights. |
| `kubernetesVersions` | list<string> | no |  | The Kubernetes versions to use to filter the insights. |
| `statuses` | list<[InsightStatusValue](shapes-1.md#insightstatusvalue)> | no |  | The statuses to use to filter the insights. |

### InsightsRefreshStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `FAILED` |  |
| `COMPLETED` |  |

### IntegerConstraints

- Kind: structure
- Constraints for an integer parameter specifying allowed range.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `min` | integer | no |  | The minimum allowed value. |
| `max` | integer | no |  | The maximum allowed value. |

### IntegerParameterConfig

- Kind: structure
- An integer parameter configuration with default value and constraints.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `defaultValue` | integer | no |  | The default value for the integer parameter. |
| `constraints` | [IntegerConstraints](shapes-1.md#integerconstraints) | no |  | The constraints for the integer parameter. |

### IntegerRangeConstraint

- Kind: structure
- An integer range constraint specifying minimum and maximum allowed values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `min` | integer | no |  | The minimum allowed value. |
| `max` | integer | no |  | The maximum allowed value. |

### InvalidParameterException

- Kind: structure (error, client, HTTP 400)
- The specified parameter is invalid. Review the available parameters for the API request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterName` | string | no |  | The Amazon EKS cluster associated with the exception. |
| `nodegroupName` | string | no |  | The Amazon EKS managed node group associated with the exception. |
| `fargateProfileName` | string | no |  | The Fargate profile associated with the exception. |
| `addonName` | string | no |  | The specified parameter for the add-on name is invalid. Review the available parameters for the API request |
| `subscriptionId` | string | no |  | The Amazon EKS subscription ID with the exception. |
| `message` | string | no |  | The specified parameter is invalid. Review the available parameters for the API request. |

### InvalidRequestException

- Kind: structure (error, client, HTTP 400)
- The request is invalid given the state of the cluster. Check the state of the cluster and the associated operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterName` | string | no |  | The Amazon EKS cluster associated with the exception. |
| `nodegroupName` | string | no |  | The Amazon EKS managed node group associated with the exception. |
| `addonName` | string | no |  | The request is invalid given the state of the add-on name. Check the state of the cluster and the associated operations. |
| `subscriptionId` | string | no |  | The Amazon EKS subscription ID with the exception. |
| `message` | string | no |  | The Amazon EKS add-on name associated with the exception. |

### InvalidStateException

- Kind: structure (error, client, HTTP 400)
- Amazon EKS detected upgrade readiness issues. Call the [`ListInsights`](https://docs.aws.amazon.com/eks/latest/APIReference/API_ListInsights.html) API to view detected upgrade blocking issues. Pass the [`force`](https://docs.aws.amazon.com/eks/latest/APIReference/API_UpdateClusterVersion.html#API_UpdateClusterVersion_RequestBody) flag when updating to override upgrade readiness errors.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterName` | string | no |  | The Amazon EKS cluster associated with the exception. |
| `message` | string | no |  |  |

### IpFamily

- Kind: enum

| Value | Description |
|---|---|
| `ipv4` |  |
| `ipv6` |  |

### Issue

- Kind: structure
- An object representing an issue with an Amazon EKS resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | [NodegroupIssueCode](shapes-1.md#nodegroupissuecode) | no |  | A brief description of the error.<br>- AccessDenied: Amazon EKS or one or more of your managed nodes is failing to authenticate or authorize with your Kubernetes cluster API server.<br>- AsgInstanceLaunchFailures: Your Auto Scaling group is experiencing failures while attempting to launch instances.<br>- AutoScalingGroupNotFound: We couldn't find the Auto Scaling group associated with the managed node group. You may be able to recreate an Auto Scaling group with the same settings to recover.<br>- ClusterUnreachable: Amazon EKS or one or more of your managed nodes is unable to to communicate with your Kubernetes cluster API server. This can happen if there are network disruptions or if API servers are timing out processing requests.<br>- Ec2InstanceTypeDoesNotExist: One or more of the supplied Amazon EC2 instance types do not exist. Amazon EKS checked for the instance types that you provided in this Amazon Web Services Region, and one or more aren't available.<br>- Ec2LaunchTemplateNotFound: We couldn't find the Amazon EC2 launch template for your managed node group. You may be able to recreate a launch template with the same settings to recover.<br>- Ec2LaunchTemplateVersionMismatch: The Amazon EC2 launch template version for your managed node group does not match the version that Amazon EKS created. You may be able to revert to the version that Amazon EKS created to recover.<br>- Ec2SecurityGroupDeletionFailure: We could not delete the remote access security group for your managed node group. Remove any dependencies from the security group.<br>- Ec2SecurityGroupNotFound: We couldn't find the cluster security group for the cluster. You must recreate your cluster.<br>- Ec2SubnetInvalidConfiguration: One or more Amazon EC2 subnets specified for a node group do not automatically assign public IP addresses to instances launched into it. If you want your instances to be assigned a public IP address, then you need to enable the `auto-assign public IP address` setting for the subnet. See [Modifying the public `IPv4` addressing attribute for your subnet](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-ip-addressing.html#subnet-public-ip) in the Amazon VPC User Guide.<br>- IamInstanceProfileNotFound: We couldn't find the IAM instance profile for your managed node group. You may be able to recreate an instance profile with the same settings to recover.<br>- IamNodeRoleNotFound: We couldn't find the IAM role for your managed node group. You may be able to recreate an IAM role with the same settings to recover.<br>- InstanceLimitExceeded: Your Amazon Web Services account is unable to launch any more instances of the specified instance type. You may be able to request an Amazon EC2 instance limit increase to recover.<br>- InsufficientFreeAddresses: One or more of the subnets associated with your managed node group does not have enough available IP addresses for new nodes.<br>- InternalFailure: These errors are usually caused by an Amazon EKS server-side issue.<br>- NodeCreationFailure: Your launched instances are unable to register with your Amazon EKS cluster. Common causes of this failure are insufficient [node IAM role](https://docs.aws.amazon.com/eks/latest/userguide/create-node-role.html) permissions or lack of outbound internet access for the nodes. |
| `message` | string | no |  | The error message associated with the issue. |
| `resourceIds` | list<string> | no |  | The Amazon Web Services resources that are afflicted by this issue. |

### KubernetesNetworkConfigRequest

- Kind: structure
- The Kubernetes network configuration for the cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceIpv4Cidr` | string | no |  | Don't specify a value if you select `ipv6` for ipFamily. The CIDR block to assign Kubernetes service IP addresses from. If you don't specify a block, Kubernetes assigns addresses from either the `10.100.0.0/16` or `172.20.0.0/16` CIDR blocks. We recommend that you specify a block that does not overlap with resources in other networks that are peered or connected to your VPC. The block must meet the following requirements:<br>- Within one of the following private IP address blocks: `10.0.0.0/8`, `172.16.0.0/12`, or `192.168.0.0/16`.<br>- Doesn't overlap with any CIDR block assigned to the VPC that you selected for VPC.<br>- Between `/24` and `/12`.<br>Important:<br>You can only specify a custom CIDR block when you create a cluster. You can't change this value after the cluster is created. |
| `ipFamily` | [IpFamily](shapes-1.md#ipfamily) | no |  | Specify which IP family is used to assign Kubernetes pod and service IP addresses. If you don't specify a value, `ipv4` is used by default. You can only specify an IP family when you create a cluster and can't change this value once the cluster is created. If you specify `ipv6`, the VPC and subnets that you specify for cluster creation must have both `IPv4` and `IPv6` CIDR blocks assigned to them. You can't specify `ipv6` for clusters in China Regions.<br>You can only specify `ipv6` for `1.21` and later clusters that use version `1.10.1` or later of the Amazon VPC CNI add-on. If you specify `ipv6`, then ensure that your VPC meets the requirements listed in the considerations listed in [Assigning IPv6 addresses to pods and services](https://docs.aws.amazon.com/eks/latest/userguide/cni-ipv6.html) in the Amazon EKS User Guide. Kubernetes assigns services `IPv6` addresses from the unique local address range `(fc00::/7)`. You can't specify a custom `IPv6` CIDR block. Pod addresses are assigned from the subnet's `IPv6` CIDR. |
| `elasticLoadBalancing` | [ElasticLoadBalancing](shapes-1.md#elasticloadbalancing) | no |  | Request to enable or disable the load balancing capability on your EKS Auto Mode cluster. For more information, see EKS Auto Mode load balancing capability in the Amazon EKS User Guide. |

### KubernetesNetworkConfigResponse

- Kind: structure
- The Kubernetes network configuration for the cluster. The response contains a value for serviceIpv6Cidr or serviceIpv4Cidr, but not both.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceIpv4Cidr` | string | no |  | The CIDR block that Kubernetes `Pod` and `Service` object IP addresses are assigned from. Kubernetes assigns addresses from an `IPv4` CIDR block assigned to a subnet that the node is in. If you didn't specify a CIDR block when you created the cluster, then Kubernetes assigns addresses from either the `10.100.0.0/16` or `172.20.0.0/16` CIDR blocks. If this was specified, then it was specified when the cluster was created and it can't be changed. |
| `serviceIpv6Cidr` | string | no |  | The CIDR block that Kubernetes pod and service IP addresses are assigned from if you created a 1.21 or later cluster with version 1.10.1 or later of the Amazon VPC CNI add-on and specified `ipv6` for ipFamily when you created the cluster. Kubernetes assigns service addresses from the unique local address range (`fc00::/7`) because you can't specify a custom IPv6 CIDR block when you create the cluster. |
| `ipFamily` | [IpFamily](shapes-1.md#ipfamily) | no |  | The IP family used to assign Kubernetes `Pod` and `Service` objects IP addresses. The IP family is always `ipv4`, unless you have a `1.21` or later cluster running version `1.10.1` or later of the Amazon VPC CNI plugin for Kubernetes and specified `ipv6` when you created the cluster. |
| `elasticLoadBalancing` | [ElasticLoadBalancing](shapes-1.md#elasticloadbalancing) | no |  | Indicates the current configuration of the load balancing capability on your EKS Auto Mode cluster. For example, if the capability is enabled or disabled. |

### LaunchTemplateSpecification

- Kind: structure
- An object representing a node group launch template specification. The launch template can't include [`SubnetId`](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateNetworkInterface.html), [`IamInstanceProfile`](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_IamInstanceProfile.html), [`RequestSpotInstances`](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_RequestSpotInstances.html), [`HibernationOptions`](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_HibernationOptionsRequest.html), or [`TerminateInstances`](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_TerminateInstances.html), or the node group deployment or update will fail. For more information about launch templates, see [`CreateLaunchTemplate`](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateLaunchTemplate.html) in the Amazon EC2 API Reference. For more information about using launch templates with Amazon EKS, see [Customizing managed nodes with launch templates](https://docs.aws.amazon.com/eks/latest/userguide/launch-templates.html) in the Amazon EKS User Guide.<br>You must specify either the launch template ID or the launch template name in the request, but not both.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the launch template.<br>You must specify either the launch template name or the launch template ID in the request, but not both. After node group creation, you cannot use a different name. |
| `version` | string | no |  | The version number of the launch template to use. If no version is specified, then the template's default version is used. You can use a different version for node group updates. |
| `id` | string | no |  | The ID of the launch template.<br>You must specify either the launch template ID or the launch template name in the request, but not both. After node group creation, you cannot use a different ID. |

### License

- Kind: structure
- An EKS Anywhere license associated with a subscription.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no |  | An id associated with an EKS Anywhere subscription license. |
| `token` | string | no |  | An optional license token that can be used for extended support verification. |

### LogSetup

- Kind: structure
- An object representing the enabled or disabled Kubernetes control plane logs for your cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `types` | list<[LogType](shapes-1.md#logtype)> | no |  | The available cluster control plane log types. |
| `enabled` | boolean | no |  | If a log type is enabled, that log type exports its control plane logs to CloudWatch Logs . If a log type isn't enabled, that log type doesn't export its control plane logs. Each individual log type can be enabled or disabled independently. |

### LogType

- Kind: enum

| Value | Description |
|---|---|
| `api` |  |
| `audit` |  |
| `authenticator` |  |
| `controllerManager` |  |
| `scheduler` |  |

### Logging

- Kind: structure
- An object representing the logging configuration for resources in your cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterLogging` | list<[LogSetup](shapes-1.md#logsetup)> | no |  | The cluster control plane logging configuration for your cluster. |

### MarketplaceInformation

- Kind: structure
- Information about an Amazon EKS add-on from the Amazon Web Services Marketplace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `productId` | string | no |  | The product ID from the Amazon Web Services Marketplace. |
| `productUrl` | string | no |  | The product URL from the Amazon Web Services Marketplace. |

### NodegroupHealth

- Kind: structure
- An object representing the health status of the node group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `issues` | list<[Issue](shapes-1.md#issue)> | no |  | Any issues that are associated with the node group. |

### NodegroupIssueCode

- Kind: enum

| Value | Description |
|---|---|
| `AutoScalingGroupNotFound` |  |
| `AutoScalingGroupInvalidConfiguration` |  |
| `Ec2SecurityGroupNotFound` |  |
| `Ec2SecurityGroupDeletionFailure` |  |
| `Ec2LaunchTemplateNotFound` |  |
| `Ec2LaunchTemplateVersionMismatch` |  |
| `Ec2SubnetNotFound` |  |
| `Ec2SubnetInvalidConfiguration` |  |
| `IamInstanceProfileNotFound` |  |
| `Ec2SubnetMissingIpv6Assignment` |  |
| `IamLimitExceeded` |  |
| `IamNodeRoleNotFound` |  |
| `NodeCreationFailure` |  |
| `AsgInstanceLaunchFailures` |  |
| `InstanceLimitExceeded` |  |
| `InsufficientFreeAddresses` |  |
| `AccessDenied` |  |
| `InternalFailure` |  |
| `ClusterUnreachable` |  |
| `AmiIdNotFound` |  |
| `AutoScalingGroupOptInRequired` |  |
| `AutoScalingGroupRateLimitExceeded` |  |
| `Ec2LaunchTemplateDeletionFailure` |  |
| `Ec2LaunchTemplateInvalidConfiguration` |  |
| `Ec2LaunchTemplateMaxLimitExceeded` |  |
| `Ec2SubnetListTooLong` |  |
| `IamThrottling` |  |
| `NodeTerminationFailure` |  |
| `PodEvictionFailure` |  |
| `SourceEc2LaunchTemplateNotFound` |  |
| `LimitExceeded` |  |
| `Unknown` |  |
| `AutoScalingGroupInstanceRefreshActive` |  |
| `KubernetesLabelInvalid` |  |
| `Ec2LaunchTemplateVersionMaxLimitExceeded` |  |
| `Ec2InstanceTypeDoesNotExist` |  |

### NodegroupResources

- Kind: structure
- An object representing the resources associated with the node group, such as Auto Scaling groups and security groups for remote access.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `autoScalingGroups` | list<[AutoScalingGroup](shapes-1.md#autoscalinggroup)> | no |  | The Auto Scaling groups associated with the node group. |
| `remoteAccessSecurityGroup` | string | no |  | The remote access security group associated with the node group. This security group controls SSH access to the nodes. |

### NodegroupScalingConfig

- Kind: structure
- An object representing the scaling configuration details for the Auto Scaling group that is associated with your node group. When creating a node group, you must specify all or none of the properties. When updating a node group, you can specify any or none of the properties.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `minSize` | integer | no | range 0.. | The minimum number of nodes that the managed node group can scale in to. |
| `maxSize` | integer | no | range 1.. | The maximum number of nodes that the managed node group can scale out to. For information about the maximum number that you can specify, see [Amazon EKS service quotas](https://docs.aws.amazon.com/eks/latest/userguide/service-quotas.html) in the Amazon EKS User Guide. |
| `desiredSize` | integer | no | range 0.. | The current number of nodes that the managed node group should maintain.<br>Important:<br>If you use the Kubernetes [Cluster Autoscaler](https://github.com/kubernetes/autoscaler#kubernetes-autoscaler), you shouldn't change the `desiredSize` value directly, as this can cause the Cluster Autoscaler to suddenly scale up or scale down.<br>Whenever this parameter changes, the number of worker nodes in the node group is updated to the specified size. If this parameter is given a value that is smaller than the current number of running worker nodes, the necessary number of worker nodes are terminated to match the given value. When using CloudFormation, no action occurs if you remove this parameter from your CFN template.<br>This parameter can be different from `minSize` in some cases, such as when starting with extra hosts for testing. This parameter can also be different when you want to start with an estimated number of needed hosts, but let the Cluster Autoscaler reduce the number if there are too many. When the Cluster Autoscaler is used, the `desiredSize` parameter is altered by the Cluster Autoscaler (but can be out-of-date for short periods of time). the Cluster Autoscaler doesn't scale a managed node group lower than `minSize` or higher than `maxSize`. |

### NodegroupStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `UPDATING` |  |
| `DELETING` |  |
| `CREATE_FAILED` |  |
| `DELETE_FAILED` |  |
| `DEGRADED` |  |

### NodegroupUpdateConfig

- Kind: structure
- The node group update configuration. An Amazon EKS managed node group updates by replacing nodes with new nodes of newer AMI versions in parallel. You choose the maximum unavailable and the update strategy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxUnavailable` | integer | no | range 1.. | The maximum number of nodes unavailable at once during a version update. Nodes are updated in parallel. This value or `maxUnavailablePercentage` is required to have a value.The maximum number is 100. |
| `maxUnavailablePercentage` | integer | no | range 1..100 | The maximum percentage of nodes unavailable during a version update. This percentage of nodes are updated in parallel, up to 100 nodes at once. This value or `maxUnavailable` is required to have a value. |
| `updateStrategy` | [NodegroupUpdateStrategies](shapes-1.md#nodegroupupdatestrategies) | no |  | The configuration for the behavior to follow during a node group version update of this managed node group. You choose between two possible strategies for replacing nodes during an [`UpdateNodegroupVersion`](https://docs.aws.amazon.com/eks/latest/APIReference/API_UpdateNodegroupVersion.html) action.<br>An Amazon EKS managed node group updates by replacing nodes with new nodes of newer AMI versions in parallel. The update strategy changes the managed node update behavior of the managed node group for each quantity. The default strategy has guardrails to protect you from misconfiguration and launches the new instances first, before terminating the old instances. The minimal strategy removes the guardrails and terminates the old instances before launching the new instances. This minimal strategy is useful in scenarios where you are constrained to resources or costs (for example, with hardware accelerators such as GPUs). |

### NodegroupUpdateStrategies

- Kind: enum

| Value | Description |
|---|---|
| `DEFAULT` |  |
| `MINIMAL` |  |

### NotFoundException

- Kind: structure (error, client, HTTP 404)
- A service resource associated with the request could not be found. Clients should not retry such requests.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A service resource associated with the request could not be found. Clients should not retry such requests. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/eks/service/2017-11-01/eks-2017-11-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Mentions deprecation: the model description of the data type `ClientStat` says "Details about clients using the deprecated resources." (no `smithy.api#deprecated` trait; the text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: members of the data type `ClientStat`: the model description of `userAgent` says "The user agent of the Kubernetes client using the deprecated resource." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: members of the data type `DeprecationDetail`: the model description of `usage` says "The deprecated version of the resource."; the model description of `stopServingVersion` says "The version of the software where the deprecated resource version will stop being served."; the model description of `clientStats` says "Details about Kubernetes clients using the deprecated resources." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).

## Related

- [README](README.md)
