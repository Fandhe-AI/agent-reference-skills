---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/eks/service/2017-11-01/eks-2017-11-01.json
---

# Amazon Elastic Kubernetes Service operations (eks) (part 1/2)

## Signature / Usage

Operations of `eks` (sdkId `EKS`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `ActivateCertificateAuthority`

- Activates a successor certificate authority (CA) as the signing certificate authority for your cluster, completing a CA rotation.<br>When you activate a successor CA, Amazon EKS promotes it to be the cluster's signer (its `signingStatus` becomes `IN_USE`) and the outgoing CA is retired (`NOT_USED`). The outgoing CA remains in the cluster's trust bundle but no longer signs certificates. The successor CA you activate must already be present on the cluster and fully distributed (its `distributionStatus` must be `COMPLETE`). This is an asynchronous operation that returns an `update` object you can track with [`DescribeUpdate`](https://docs.aws.amazon.com/eks/latest/APIReference/API_DescribeUpdate.html).<br>Before you activate the successor CA, make sure the worker nodes you manage and your external clients have been updated to trust it, so they maintain connectivity to the API server after activation. For a limited period after activation, CA rollback is available to revert to the outgoing CA if needed. If you don't activate the successor CA yourself, Amazon EKS activates it automatically as the expiration deadline approaches. For more information, see [Rotate the Amazon EKS cluster certificate authority](https://docs.aws.amazon.com/eks/latest/userguide/certificate-authority-rotation.html) in the Amazon EKS User Guide.
- HTTP: `POST /clusters/{clusterName}/certificate-authorities/{certificateAuthorityId}/activate` (success 200)
- CLI: `aws eks activate-certificate-authority`
- boto3: `activate_certificate_authority` (client `eks`)
- IAM actions: `eks:ActivateCertificateAuthority`

Request (`ActivateCertificateAuthorityRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | uri | yes |  | The name of your cluster. |
| `certificateAuthorityId` | string | uri | yes |  | The ID of the certificate authority to activate as the cluster's signing certificate authority. This certificate authority must already exist on the cluster and have a `distributionStatus` of `COMPLETE`. |
| `clientRequestToken` | string | body | no |  | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`ActivateCertificateAuthorityResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `update` | [Update](shapes-2.md#update) | body |  | An object representing the asynchronous update that promotes the certificate authority to be the cluster's signer. |
| `certificateAuthority` | [CertificateAuthoritySummary](shapes-1.md#certificateauthoritysummary) | body |  | Summary information about the certificate authority that is being activated. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `AssociateAccessPolicy`

- Associates an access policy and its scope to an access entry. For more information about associating access policies, see [Associating and disassociating access policies to and from access entries](https://docs.aws.amazon.com/eks/latest/userguide/access-policies.html) in the Amazon EKS User Guide.
- HTTP: `POST /clusters/{clusterName}/access-entries/{principalArn}/access-policies` (success 200)
- CLI: `aws eks associate-access-policy`
- boto3: `associate_access_policy` (client `eks`)
- IAM actions: `eks:AssociateAccessPolicy`

Request (`AssociateAccessPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | uri | yes |  | The name of your cluster. |
| `principalArn` | string | uri | yes |  | The Amazon Resource Name (ARN) of the IAM user or role for the `AccessEntry` that you're associating the access policy to. |
| `policyArn` | string | body | yes |  | The ARN of the `AccessPolicy` that you're associating. For a list of ARNs, use `ListAccessPolicies`. |
| `accessScope` | [AccessScope](shapes-1.md#accessscope) | body | yes |  | The scope for the `AccessPolicy`. You can scope access policies to an entire cluster or to specific Kubernetes namespaces. |

Response (`AssociateAccessPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `clusterName` | string | body |  | The name of your cluster. |
| `principalArn` | string | body |  | The ARN of the IAM principal for the `AccessEntry`. |
| `associatedAccessPolicy` | [AssociatedAccessPolicy](shapes-1.md#associatedaccesspolicy) | body |  | The `AccessPolicy` and scope associated to the `AccessEntry`. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception)

### `AssociateEncryptionConfig`

- Associates an encryption configuration to an existing cluster.<br>Use this API to enable encryption on existing clusters that don't already have encryption enabled. This allows you to implement a defense-in-depth security strategy without migrating applications to new Amazon EKS clusters.
- HTTP: `POST /clusters/{clusterName}/encryption-config/associate` (success 200)
- CLI: `aws eks associate-encryption-config`
- boto3: `associate_encryption_config` (client `eks`)
- IAM actions: `eks:AssociateEncryptionConfig`

Request (`AssociateEncryptionConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | uri | yes |  | The name of your cluster. |
| `encryptionConfig` | list<[EncryptionConfig](shapes-2.md#encryptionconfig)> | body | yes | length 0..1 | The configuration you are using for encryption. |
| `clientRequestToken` | string | body | no |  | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`AssociateEncryptionConfigResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `update` | [Update](shapes-2.md#update) | body |  |  |

Errors: [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `AssociateIdentityProviderConfig`

- Associates an identity provider configuration to a cluster.<br>If you want to authenticate identities using an identity provider, you can create an identity provider configuration and associate it to your cluster. After configuring authentication to your cluster you can create Kubernetes `Role` and `ClusterRole` objects, assign permissions to them, and then bind them to the identities using Kubernetes `RoleBinding` and `ClusterRoleBinding` objects. For more information see [Using RBAC Authorization](https://kubernetes.io/docs/reference/access-authn-authz/rbac/) in the Kubernetes documentation.
- HTTP: `POST /clusters/{clusterName}/identity-provider-configs/associate` (success 200)
- CLI: `aws eks associate-identity-provider-config`
- boto3: `associate_identity_provider_config` (client `eks`)
- IAM actions: `eks:AssociateIdentityProviderConfig`, `eks:TagResource`

Request (`AssociateIdentityProviderConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | uri | yes |  | The name of your cluster. |
| `oidc` | [OidcIdentityProviderConfigRequest](shapes-2.md#oidcidentityproviderconfigrequest) | body | yes |  | An object representing an OpenID Connect (OIDC) identity provider configuration. |
| `tags` | map<string, string> | body | no | length 1..50 | Metadata that assists with categorization and organization. Each tag consists of a key and an optional value. You define both. Tags don't propagate to any other cluster or Amazon Web Services resources. |
| `clientRequestToken` | string | body | no |  | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`AssociateIdentityProviderConfigResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `update` | [Update](shapes-2.md#update) | body |  |  |
| `tags` | map<string, string> | body | length 1..50 | The tags for the resource. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `CancelUpdate`

- Cancels an in-progress update to an Amazon EKS cluster on a best-effort basis. Cancellation is only performed if the update can be cancelled. Currently, this is supported for `VersionRollback` update types on EKS Auto Mode clusters when nodes are rolling back.<br>A successful cancellation stops the node rollback. After cancellation, nodes converge to the current cluster version honoring configured disruption controls. If the control plane rollback has already begun, the cancellation request fails.
- HTTP: `POST /clusters/{name}/updates/{updateId}/cancel-update` (success 200)
- CLI: `aws eks cancel-update`
- boto3: `cancel_update` (client `eks`)
- IAM actions: `eks:CancelUpdate`

Request (`CancelUpdateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | uri | yes |  | The name of the Amazon EKS cluster associated with the update. |
| `updateId` | string | uri | yes |  | The ID of the update to cancel. |
| `clientRequestToken` | string | body | no |  | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`CancelUpdateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `update` | [Update](shapes-2.md#update) | body |  | The full description of the specified update. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `CreateAccessEntry`

- Creates an access entry.<br>An access entry allows an IAM principal to access your cluster. Access entries can replace the need to maintain entries in the `aws-auth` `ConfigMap` for authentication. You have the following options for authorizing an IAM principal to access Kubernetes objects on your cluster: Kubernetes role-based access control (RBAC), Amazon EKS, or both. Kubernetes RBAC authorization requires you to create and manage Kubernetes `Role`, `ClusterRole`, `RoleBinding`, and `ClusterRoleBinding` objects, in addition to managing access entries. If you use Amazon EKS authorization exclusively, you don't need to create and manage Kubernetes `Role`, `ClusterRole`, `RoleBinding`, and `ClusterRoleBinding` objects.<br>For more information about access entries, see [Access entries](https://docs.aws.amazon.com/eks/latest/userguide/access-entries.html) in the Amazon EKS User Guide.
- HTTP: `POST /clusters/{clusterName}/access-entries` (success 200)
- CLI: `aws eks create-access-entry`
- boto3: `create_access_entry` (client `eks`)
- IAM actions: `eks:CreateAccessEntry`, `eks:TagResource`, `iam:PassRole`

Request (`CreateAccessEntryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | uri | yes |  | The name of your cluster. |
| `principalArn` | string | body | yes |  | The ARN of the IAM principal for the `AccessEntry`. You can specify one ARN for each access entry. You can't specify the same ARN in more than one access entry. This value can't be changed after access entry creation.<br>The valid principals differ depending on the type of the access entry in the `type` field. For `STANDARD` access entries, you can use every IAM principal type. For nodes (`EC2`, `EC2_LINUX`, `EC2_WINDOWS`, `FARGATE_LINUX`, and `HYBRID_LINUX`), the only valid ARN is IAM roles. You can't use the STS session principal type with access entries because this is a temporary principal for each session and not a permanent identity that can be assigned permissions.<br>[IAM best practices](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html#bp-users-federation-idp) recommend using IAM roles with temporary credentials, rather than IAM users with long-term credentials. |
| `kubernetesGroups` | list<string> | body | no |  | The value for `name` that you've specified for `kind: Group` as a `subject` in a Kubernetes `RoleBinding` or `ClusterRoleBinding` object. Amazon EKS doesn't confirm that the value for `name` exists in any bindings on your cluster. You can specify one or more names.<br>Kubernetes authorizes the `principalArn` of the access entry to access any cluster objects that you've specified in a Kubernetes `Role` or `ClusterRole` object that is also specified in a binding's `roleRef`. For more information about creating Kubernetes `RoleBinding`, `ClusterRoleBinding`, `Role`, or `ClusterRole` objects, see [Using RBAC Authorization in the Kubernetes documentation](https://kubernetes.io/docs/reference/access-authn-authz/rbac/).<br>If you want Amazon EKS to authorize the `principalArn` (instead of, or in addition to Kubernetes authorizing the `principalArn`), you can associate one or more access policies to the access entry using `AssociateAccessPolicy`. If you associate any access policies, the `principalARN` has all permissions assigned in the associated access policies and all permissions in any Kubernetes `Role` or `ClusterRole` objects that the group names are bound to. |
| `tags` | map<string, string> | body | no | length 1..50 | Metadata that assists with categorization and organization. Each tag consists of a key and an optional value. You define both. Tags don't propagate to any other cluster or Amazon Web Services resources. |
| `clientRequestToken` | string | body | no |  | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `username` | string | body | no |  | The username to authenticate to Kubernetes with. We recommend not specifying a username and letting Amazon EKS specify it for you. For more information about the value Amazon EKS specifies for you, or constraints before specifying your own username, see [Creating access entries](https://docs.aws.amazon.com/eks/latest/userguide/access-entries.html#creating-access-entries) in the Amazon EKS User Guide. |
| `type` | string | body | no |  | The type of the new access entry. Valid values are `STANDARD`, `FARGATE_LINUX`, `EC2_LINUX`, `EC2_WINDOWS`, `EC2`, `HYBRID_LINUX`, and `HYPERPOD_LINUX`.<br>If the `principalArn` is for an IAM role that's used for self-managed Amazon EC2 nodes, specify `EC2_LINUX` or `EC2_WINDOWS`. Amazon EKS grants the necessary permissions to the node for you. If the `principalArn` is for any other purpose, specify `STANDARD`. If you don't specify a value, Amazon EKS sets the value to `STANDARD`. If you have the access mode of the cluster set to `API_AND_CONFIG_MAP`, it's unnecessary to create access entries for IAM roles used with Fargate profiles or managed Amazon EC2 nodes, because Amazon EKS creates entries in the `aws-auth` `ConfigMap` for the roles. You can't change this value once you've created the access entry.<br>If you set the value to `EC2_LINUX` or `EC2_WINDOWS`, you can't specify values for `kubernetesGroups`, or associate an `AccessPolicy` to the access entry. |

Response (`CreateAccessEntryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `accessEntry` | [AccessEntry](shapes-1.md#accessentry) | body |  |  |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceLimitExceededException`](shapes-2.md#resourcelimitexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception)

### `CreateAddon`

- Creates an Amazon EKS add-on.<br>Amazon EKS add-ons help to automate the provisioning and lifecycle management of common operational software for Amazon EKS clusters. For more information, see [Amazon EKS add-ons](https://docs.aws.amazon.com/eks/latest/userguide/eks-add-ons.html) in the Amazon EKS User Guide.
- HTTP: `POST /clusters/{clusterName}/addons` (success 200)
- CLI: `aws eks create-addon`
- boto3: `create_addon` (client `eks`)
- IAM actions: `eks:CreateAddon`, `eks:TagResource`, `iam:PassRole`

Request (`CreateAddonRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | uri | yes | length 1..100; pattern `^[0-9A-Za-z][A-Za-z0-9\-_]*$` | The name of your cluster. |
| `addonName` | string | body | yes |  | The name of the add-on. The name must match one of the names returned by `DescribeAddonVersions`. |
| `addonVersion` | string | body | no |  | The version of the add-on. The version must match one of the versions returned by [`DescribeAddonVersions`](https://docs.aws.amazon.com/eks/latest/APIReference/API_DescribeAddonVersions.html). |
| `serviceAccountRoleArn` | string | body | no | length 1..255 | The Amazon Resource Name (ARN) of an existing IAM role to bind to the add-on's service account. The role must be assigned the IAM permissions required by the add-on. If you don't specify an existing IAM role, then the add-on uses the permissions assigned to the node IAM role. For more information, see [Amazon EKS node IAM role](https://docs.aws.amazon.com/eks/latest/userguide/create-node-role.html) in the Amazon EKS User Guide.<br>Note:<br>To specify an existing IAM role, you must have an IAM OpenID Connect (OIDC) provider created for your cluster. For more information, see [Enabling IAM roles for service accounts on your cluster](https://docs.aws.amazon.com/eks/latest/userguide/enable-iam-roles-for-service-accounts.html) in the Amazon EKS User Guide. |
| `resolveConflicts` | [ResolveConflicts](shapes-2.md#resolveconflicts) | body | no |  | How to resolve field value conflicts for an Amazon EKS add-on. Conflicts are handled based on the value you choose:<br>- None – If the self-managed version of the add-on is installed on your cluster, Amazon EKS doesn't change the value. Creation of the add-on might fail.<br>- Overwrite – If the self-managed version of the add-on is installed on your cluster and the Amazon EKS default value is different than the existing value, Amazon EKS changes the value to the Amazon EKS default value.<br>- Preserve – This is similar to the NONE option. If the self-managed version of the add-on is installed on your cluster Amazon EKS doesn't change the add-on resource properties. Creation of the add-on might fail if conflicts are detected. This option works differently during the update operation. For more information, see [`UpdateAddon`](https://docs.aws.amazon.com/eks/latest/APIReference/API_UpdateAddon.html).<br>If you don't currently have the self-managed version of the add-on installed on your cluster, the Amazon EKS add-on is installed. Amazon EKS sets all values to default values, regardless of the option that you specify. |
| `clientRequestToken` | string | body | no |  | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `tags` | map<string, string> | body | no | length 1..50 | Metadata that assists with categorization and organization. Each tag consists of a key and an optional value. You define both. Tags don't propagate to any other cluster or Amazon Web Services resources. |
| `configurationValues` | string | body | no |  | The set of configuration values for the add-on that's created. The values that you provide are validated against the schema returned by `DescribeAddonConfiguration`. |
| `podIdentityAssociations` | list<[AddonPodIdentityAssociations](shapes-1.md#addonpodidentityassociations)> | body | no |  | An array of EKS Pod Identity associations to be created. Each association maps a Kubernetes service account to an IAM role.<br>For more information, see [Attach an IAM Role to an Amazon EKS add-on using EKS Pod Identity](https://docs.aws.amazon.com/eks/latest/userguide/add-ons-iam.html) in the Amazon EKS User Guide. |
| `namespaceConfig` | [AddonNamespaceConfigRequest](shapes-1.md#addonnamespaceconfigrequest) | body | no |  | The namespace configuration for the addon. If specified, this will override the default namespace for the addon. |

Response (`CreateAddonResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `addon` | [Addon](shapes-1.md#addon) | body |  |  |

Errors: [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception)

### `CreateCapability`

- Creates a managed capability resource for an Amazon EKS cluster.<br>Capabilities provide fully managed capabilities to build and scale with Kubernetes. When you create a capability, Amazon EKSprovisions and manages the infrastructure required to run the capability outside of your cluster. This approach reduces operational overhead and preserves cluster resources.<br>You can only create one Capability of each type on a given Amazon EKS cluster. Valid types are Argo CD for declarative GitOps deployment, Amazon Web Services Controllers for Kubernetes (ACK) for resource management, and Kube Resource Orchestrator (KRO) for Kubernetes custom resource orchestration.<br>For more information, see [EKS Capabilities](https://docs.aws.amazon.com/eks/latest/userguide/capabilities.html) in the Amazon EKS User Guide.
- HTTP: `POST /clusters/{clusterName}/capabilities` (success 200)
- CLI: `aws eks create-capability`
- boto3: `create_capability` (client `eks`)
- IAM actions: `eks:CreateCapability`, `eks:TagResource`, `iam:PassRole`

Request (`CreateCapabilityRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `capabilityName` | string | body | yes |  | A unique name for the capability. The name must be unique within your cluster and can contain alphanumeric characters, hyphens, and underscores. |
| `clusterName` | string | uri | yes |  | The name of the Amazon EKS cluster where you want to create the capability. |
| `clientRequestToken` | string | body | no |  | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. This token is valid for 24 hours after creation. If you retry a request with the same client request token and the same parameters after the original request has completed successfully, the result of the original request is returned. |
| `type` | [CapabilityType](shapes-1.md#capabilitytype) | body | yes |  | The type of capability to create. Valid values are:<br>- `ACK` – Amazon Web Services Controllers for Kubernetes (ACK), which lets you manage resources directly from Kubernetes.<br>- `ARGOCD` – Argo CD for GitOps-based continuous delivery.<br>- `KRO` – Kube Resource Orchestrator (KRO) for composing and managing custom Kubernetes resources. |
| `roleArn` | string | body | yes |  | The Amazon Resource Name (ARN) of the IAM role that the capability uses to interact with Amazon Web Services services. This role must have a trust policy that allows the EKS service principal to assume it, and it must have the necessary permissions for the capability type you're creating.<br>For ACK capabilities, the role needs permissions to manage the resources you want to control through Kubernetes. For Argo CD capabilities, the role needs permissions to access Git repositories and Secrets Manager. For KRO capabilities, the role needs permissions based on the resources you'll be orchestrating. |
| `configuration` | [CapabilityConfigurationRequest](shapes-2.md#capabilityconfigurationrequest) | body | no |  | The configuration settings for the capability. The structure of this object varies depending on the capability type. For Argo CD capabilities, you can configure IAM Identity CenterIAM; Identity Center integration, RBAC role mappings, and network access settings. |
| `tags` | map<string, string> | body | no | length 1..50 |  |
| `deletePropagationPolicy` | [CapabilityDeletePropagationPolicy](shapes-1.md#capabilitydeletepropagationpolicy) | body | yes |  | Specifies how Kubernetes resources managed by the capability should be handled when the capability is deleted. Currently, the only supported value is `RETAIN` which retains all Kubernetes resources managed by the capability when the capability is deleted.<br>Because resources are retained, all Kubernetes resources created by the capability should be deleted from the cluster before deleting the capability itself. After the capability is deleted, these resources become difficult to manage because the controller is no longer available. |

Response (`CreateCapabilityResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `capability` | [Capability](shapes-2.md#capability) | body |  | An object containing information about the newly created capability, including its name, ARN, status, and configuration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceLimitExceededException`](shapes-2.md#resourcelimitexceededexception), [`ServerException`](shapes-2.md#serverexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `CreateCertificateAuthority`

- Appends a successor certificate authority (CA) to your cluster, beginning the CA rotation process.<br>A cluster certificate authority is the root of trust for your cluster's control plane. It signs the certificates that secure communication between the Kubernetes API server and its clients, and its public certificate is distributed to your cluster's trust bundle so that worker nodes and clients can verify the API server's identity. Each cluster can have at most two certificate authorities at a time: the outgoing CA that's currently signing (its `signingStatus` is `IN_USE`) and one successor CA (`signingStatus` of `NOT_USED`) that you can later activate to complete the rotation.<br>Appending a successor CA adds its public certificate to the cluster's trust bundle so that the cluster trusts both CAs simultaneously (the dual trust period), but it doesn't begin signing certificates. Amazon EKS then distributes the successor CA to the Amazon Web Services managed components in your cluster; you can track this through the CA's `distributionStatus`. The successor CA can't be activated until its `distributionStatus` is `COMPLETE`. To activate it as the cluster's signer, use [`ActivateCertificateAuthority`](https://docs.aws.amazon.com/eks/latest/APIReference/API_ActivateCertificateAuthority.html). This is an asynchronous operation that returns an `update` object. If you don't append a successor CA yourself, Amazon EKS appends one automatically before the outgoing CA approaches expiration.<br>For more information, see [Rotate the Amazon EKS cluster certificate authority](https://docs.aws.amazon.com/eks/latest/userguide/certificate-authority-rotation.html) in the Amazon EKS User Guide.
- HTTP: `POST /clusters/{clusterName}/certificate-authorities` (success 200)
- CLI: `aws eks create-certificate-authority`
- boto3: `create_certificate_authority` (client `eks`)
- IAM actions: `eks:CreateCertificateAuthority`

Request (`CreateCertificateAuthorityRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | uri | yes |  | The name of your cluster. |
| `clientRequestToken` | string | body | no |  | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`CreateCertificateAuthorityResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `update` | [Update](shapes-2.md#update) | body |  | An object representing the asynchronous update that adds the certificate authority to the cluster's trust bundle. |
| `certificateAuthority` | [CertificateAuthoritySummary](shapes-1.md#certificateauthoritysummary) | body |  | Summary information about the certificate authority that was created, including its ID and initial signing and distribution status. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceLimitExceededException`](shapes-2.md#resourcelimitexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `CreateCluster`

- Creates an Amazon EKS control plane.<br>The Amazon EKS control plane consists of control plane instances that run the Kubernetes software, such as `etcd` and the API server. The control plane runs in an account managed by Amazon Web Services, and the Kubernetes API is exposed by the Amazon EKS API server endpoint. Each Amazon EKS cluster control plane is single tenant and unique. It runs on its own set of Amazon EC2 instances.<br>The cluster control plane is provisioned across multiple Availability Zones and fronted by an Elastic Load Balancing Network Load Balancer. Amazon EKS also provisions elastic network interfaces in your VPC subnets to provide connectivity from the control plane instances to the nodes (for example, to support `kubectl exec`, `logs`, and `proxy` data flows).<br>Amazon EKS nodes run in your Amazon Web Services account and connect to your cluster's control plane over the Kubernetes API server endpoint and a certificate file that is created for your cluster.<br>You can use the `endpointPublicAccess` and `endpointPrivateAccess` parameters to enable or disable public and private access to your cluster's Kubernetes API server endpoint. By default, public access is enabled, and private access is disabled. The endpoint domain name and IP address family depends on the value of the `ipFamily` for the cluster. For more information, see [Amazon EKS Cluster Endpoint Access Control](https://docs.aws.amazon.com/eks/latest/userguide/cluster-endpoint.html) in the Amazon EKS User Guide .<br>You can use the `logging` parameter to enable or disable exporting the Kubernetes control plane logs for your cluster to CloudWatch Logs. By default, cluster control plane logs aren't exported to CloudWatch Logs. For more information, see [Amazon EKS Cluster Control Plane Logs](https://docs.aws.amazon.com/eks/latest/userguide/control-plane-logs.html) in the Amazon EKS User Guide .<br>Note:<br>CloudWatch Logs ingestion, archive storage, and data scanning rates apply to exported control plane logs. For more information, see [CloudWatch Pricing](http://aws.amazon.com/cloudwatch/pricing/).<br>In most cases, it takes several minutes to create a cluster. After you create an Amazon EKS cluster, you must configure your Kubernetes tooling to communicate with the API server and launch nodes into your cluster. For more information, see [Allowing users to access your cluster](https://docs.aws.amazon.com/eks/latest/userguide/cluster-auth.html) and [Launching Amazon EKS nodes](https://docs.aws.amazon.com/eks/latest/userguide/launch-workers.html) in the Amazon EKS User Guide.
- HTTP: `POST /clusters` (success 200)
- CLI: `aws eks create-cluster`
- boto3: `create_cluster` (client `eks`)
- IAM actions: `eks:CreateAccessEntry`, `eks:CreateCluster`, `eks:TagResource`, `iam:PassRole`

Request (`CreateClusterRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..100; pattern `^[0-9A-Za-z][A-Za-z0-9\-_]*$` | The unique name to give to your cluster. The name can contain only alphanumeric characters (case-sensitive), hyphens, and underscores. It must start with an alphanumeric character and can't be longer than 100 characters. The name must be unique within the Amazon Web Services Region and Amazon Web Services account that you're creating the cluster in. |
| `version` | string | body | no |  | The desired Kubernetes version for your cluster. If you don't specify a value here, the default version available in Amazon EKS is used.<br>Note:<br>The default version might not be the latest version available. |
| `roleArn` | string | body | yes |  | The Amazon Resource Name (ARN) of the IAM role that provides permissions for the Kubernetes control plane to make calls to Amazon Web Services API operations on your behalf. For more information, see [Amazon EKS Service IAM Role](https://docs.aws.amazon.com/eks/latest/userguide/service_IAM_role.html) in the Amazon EKS User Guide . |
| `resourcesVpcConfig` | [VpcConfigRequest](shapes-2.md#vpcconfigrequest) | body | yes |  | The VPC configuration that's used by the cluster control plane. Amazon EKS VPC resources have specific requirements to work properly with Kubernetes. For more information, see [Cluster VPC Considerations](https://docs.aws.amazon.com/eks/latest/userguide/network_reqs.html) and [Cluster Security Group Considerations](https://docs.aws.amazon.com/eks/latest/userguide/sec-group-reqs.html) in the Amazon EKS User Guide. You must specify at least two subnets. You can specify up to five security groups. However, we recommend that you use a dedicated security group for your cluster control plane. |
| `kubernetesNetworkConfig` | [KubernetesNetworkConfigRequest](shapes-1.md#kubernetesnetworkconfigrequest) | body | no |  | The Kubernetes network configuration for the cluster. |
| `logging` | [Logging](shapes-1.md#logging) | body | no |  | Enable or disable exporting the Kubernetes control plane logs for your cluster to CloudWatch Logs . By default, cluster control plane logs aren't exported to CloudWatch Logs . For more information, see [Amazon EKS Cluster control plane logs](https://docs.aws.amazon.com/eks/latest/userguide/control-plane-logs.html) in the Amazon EKS User Guide .<br>Note:<br>CloudWatch Logs ingestion, archive storage, and data scanning rates apply to exported control plane logs. For more information, see [CloudWatch Pricing](http://aws.amazon.com/cloudwatch/pricing/). |
| `clientRequestToken` | string | body | no |  | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `tags` | map<string, string> | body | no | length 1..50 | Metadata that assists with categorization and organization. Each tag consists of a key and an optional value. You define both. Tags don't propagate to any other cluster or Amazon Web Services resources. |
| `encryptionConfig` | list<[EncryptionConfig](shapes-2.md#encryptionconfig)> | body | no | length 0..1 | The encryption configuration for the cluster. |
| `outpostConfig` | [OutpostConfigRequest](shapes-2.md#outpostconfigrequest) | body | no |  | An object representing the configuration of your local Amazon EKS cluster on an Amazon Web Services Outpost. Before creating a local cluster on an Outpost, review [Local clusters for Amazon EKS on Amazon Web Services Outposts](https://docs.aws.amazon.com/eks/latest/userguide/eks-outposts-local-cluster-overview.html) in the Amazon EKS User Guide. This object isn't available for creating Amazon EKS clusters on the Amazon Web Services cloud. |
| `accessConfig` | [CreateAccessConfigRequest](shapes-1.md#createaccessconfigrequest) | body | no |  | The access configuration for the cluster. |
| `bootstrapSelfManagedAddons` | boolean | body | no |  | If you set this value to `False` when creating a cluster, the default networking add-ons will not be installed.<br>The default networking add-ons include `vpc-cni`, `coredns`, and `kube-proxy`.<br>Use this option when you plan to install third-party alternative add-ons or self-manage the default networking add-ons. |
| `upgradePolicy` | [UpgradePolicyRequest](shapes-2.md#upgradepolicyrequest) | body | no |  | New clusters, by default, have extended support enabled. You can disable extended support when creating a cluster by setting this value to `STANDARD`. |
| `zonalShiftConfig` | [ZonalShiftConfigRequest](shapes-2.md#zonalshiftconfigrequest) | body | no |  | Enable or disable ARC zonal shift for the cluster. If zonal shift is enabled, Amazon Web Services configures zonal autoshift for the cluster.<br>Zonal shift is a feature of Amazon Application Recovery Controller (ARC). ARC zonal shift is designed to be a temporary measure that allows you to move traffic for a resource away from an impaired AZ until the zonal shift expires or you cancel it. You can extend the zonal shift if necessary.<br>You can start a zonal shift for an Amazon EKS cluster, or you can allow Amazon Web Services to do it for you by enabling zonal autoshift. This shift updates the flow of east-to-west network traffic in your cluster to only consider network endpoints for Pods running on worker nodes in healthy AZs. Additionally, any ALB or NLB handling ingress traffic for applications in your Amazon EKS cluster will automatically route traffic to targets in the healthy AZs. For more information about zonal shift in EKS, see [Learn about Amazon Application Recovery Controller (ARC) Zonal Shift in Amazon EKS](https://docs.aws.amazon.com/eks/latest/userguide/zone-shift.html) in the Amazon EKS User Guide . |
| `remoteNetworkConfig` | [RemoteNetworkConfigRequest](shapes-2.md#remotenetworkconfigrequest) | body | no |  | The configuration in the cluster for EKS Hybrid Nodes. You can add, change, or remove this configuration after the cluster is created. |
| `computeConfig` | [ComputeConfigRequest](shapes-1.md#computeconfigrequest) | body | no |  | Enable or disable the compute capability of EKS Auto Mode when creating your EKS Auto Mode cluster. If the compute capability is enabled, EKS Auto Mode will create and delete EC2 Managed Instances in your Amazon Web Services account |
| `storageConfig` | [StorageConfigRequest](shapes-2.md#storageconfigrequest) | body | no |  | Enable or disable the block storage capability of EKS Auto Mode when creating your EKS Auto Mode cluster. If the block storage capability is enabled, EKS Auto Mode will create and delete EBS volumes in your Amazon Web Services account. |
| `deletionProtection` | boolean | body | no |  | Indicates whether to enable deletion protection for the cluster. When enabled, the cluster cannot be deleted unless deletion protection is first disabled. This helps prevent accidental cluster deletion. Default value is `false`. |
| `controlPlaneScalingConfig` | [ControlPlaneScalingConfig](shapes-2.md#controlplanescalingconfig) | body | no |  | The control plane scaling tier configuration. For more information, see EKS Provisioned Control Plane in the Amazon EKS User Guide. |
| `kubeApiServerConfig` | [KubeApiServerConfigRequest](shapes-2.md#kubeapiserverconfigrequest) | body | no |  | The Kubernetes API server configuration for the new cluster. |
| `kubeSchedulerConfig` | [KubeSchedulerConfigRequest](shapes-2.md#kubeschedulerconfigrequest) | body | no |  | The Kubernetes scheduler configuration for the new cluster. |
| `kubeControllerManagerConfig` | [KubeControllerManagerConfigRequest](shapes-2.md#kubecontrollermanagerconfigrequest) | body | no |  | The Kubernetes controller manager configuration for the new cluster. |

Response (`CreateClusterResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `cluster` | [Cluster](shapes-2.md#cluster) | body |  | The full description of your new cluster. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceLimitExceededException`](shapes-2.md#resourcelimitexceededexception), [`ServerException`](shapes-2.md#serverexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`UnsupportedAvailabilityZoneException`](shapes-2.md#unsupportedavailabilityzoneexception)

### `CreateEksAnywhereSubscription`

- Creates an EKS Anywhere subscription. When a subscription is created, it is a contract agreement for the length of the term specified in the request. Licenses that are used to validate support are provisioned in Amazon Web Services License Manager and the caller account is granted access to EKS Anywhere Curated Packages.
- HTTP: `POST /eks-anywhere-subscriptions` (success 200)
- CLI: `aws eks create-eks-anywhere-subscription`
- boto3: `create_eks_anywhere_subscription` (client `eks`)
- IAM actions: `eks:CreateEksAnywhereSubscription`, `eks:TagResource`

Request (`CreateEksAnywhereSubscriptionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..100; pattern `^[0-9A-Za-z][A-Za-z0-9\-_]*$` | The unique name for your subscription. It must be unique in your Amazon Web Services account in the Amazon Web Services Region you're creating the subscription in. The name can contain only alphanumeric characters (case-sensitive), hyphens, and underscores. It must start with an alphabetic character and can't be longer than 100 characters. |
| `term` | [EksAnywhereSubscriptionTerm](shapes-1.md#eksanywheresubscriptionterm) | body | yes |  | An object representing the term duration and term unit type of your subscription. This determines the term length of your subscription. Valid values are MONTHS for term unit and 12 or 36 for term duration, indicating a 12 month or 36 month subscription. This value cannot be changed after creating the subscription. |
| `licenseQuantity` | integer | body | no | model default `0` | The number of licenses to purchase with the subscription. Valid values are between 1 and 100. This value can't be changed after creating the subscription. |
| `licenseType` | [EksAnywhereSubscriptionLicenseType](shapes-1.md#eksanywheresubscriptionlicensetype) | body | no |  | The license type for all licenses in the subscription. Valid value is CLUSTER. With the CLUSTER license type, each license covers support for a single EKS Anywhere cluster. |
| `autoRenew` | boolean | body | no | model default `false` | A boolean indicating whether the subscription auto renews at the end of the term. |
| `clientRequestToken` | string | body | no |  | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `tags` | map<string, string> | body | no | length 1..50 | The metadata for a subscription to assist with categorization and organization. Each tag consists of a key and an optional value. Subscription tags don't propagate to any other resources associated with the subscription. |

Response (`CreateEksAnywhereSubscriptionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `subscription` | [EksAnywhereSubscription](shapes-1.md#eksanywheresubscription) | body |  | The full description of the subscription. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceLimitExceededException`](shapes-2.md#resourcelimitexceededexception), [`ServerException`](shapes-2.md#serverexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `CreateFargateProfile`

- Creates an Fargate profile for your Amazon EKS cluster. You must have at least one Fargate profile in a cluster to be able to run pods on Fargate.<br>The Fargate profile allows an administrator to declare which pods run on Fargate and specify which pods run on which Fargate profile. This declaration is done through the profile's selectors. Each profile can have up to five selectors that contain a namespace and labels. A namespace is required for every selector. The label field consists of multiple optional key-value pairs. Pods that match the selectors are scheduled on Fargate. If a to-be-scheduled pod matches any of the selectors in the Fargate profile, then that pod is run on Fargate.<br>When you create a Fargate profile, you must specify a pod execution role to use with the pods that are scheduled with the profile. This role is added to the cluster's Kubernetes [Role Based Access Control](https://kubernetes.io/docs/reference/access-authn-authz/rbac/) (RBAC) for authorization so that the `kubelet` that is running on the Fargate infrastructure can register with your Amazon EKS cluster so that it can appear in your cluster as a node. The pod execution role also provides IAM permissions to the Fargate infrastructure to allow read access to Amazon ECR image repositories. For more information, see [Pod Execution Role](https://docs.aws.amazon.com/eks/latest/userguide/pod-execution-role.html) in the Amazon EKS User Guide.<br>Fargate profiles are immutable. However, you can create a new updated profile to replace an existing profile and then delete the original after the updated profile has finished creating.<br>If any Fargate profiles in a cluster are in the `DELETING` status, you must wait for that Fargate profile to finish deleting before you can create any other profiles in that cluster.<br>For more information, see [Fargate profile](https://docs.aws.amazon.com/eks/latest/userguide/fargate-profile.html) in the Amazon EKS User Guide.
- HTTP: `POST /clusters/{clusterName}/fargate-profiles` (success 200)
- CLI: `aws eks create-fargate-profile`
- boto3: `create_fargate_profile` (client `eks`)
- IAM actions: `eks:CreateFargateProfile`, `eks:TagResource`, `iam:PassRole`

Request (`CreateFargateProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `fargateProfileName` | string | body | yes |  | The name of the Fargate profile. |
| `clusterName` | string | uri | yes |  | The name of your cluster. |
| `podExecutionRoleArn` | string | body | yes |  | The Amazon Resource Name (ARN) of the `Pod` execution role to use for a `Pod` that matches the selectors in the Fargate profile. The `Pod` execution role allows Fargate infrastructure to register with your cluster as a node, and it provides read access to Amazon ECR image repositories. For more information, see [`Pod` execution role](https://docs.aws.amazon.com/eks/latest/userguide/pod-execution-role.html) in the Amazon EKS User Guide. |
| `subnets` | list<string> | body | no |  | The IDs of subnets to launch a `Pod` into. A `Pod` running on Fargate isn't assigned a public IP address, so only private subnets (with no direct route to an Internet Gateway) are accepted for this parameter. |
| `selectors` | list<[FargateProfileSelector](shapes-1.md#fargateprofileselector)> | body | no |  | The selectors to match for a `Pod` to use this Fargate profile. Each selector must have an associated Kubernetes `namespace`. Optionally, you can also specify `labels` for a `namespace`. You may specify up to five selectors in a Fargate profile. |
| `clientRequestToken` | string | body | no |  | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `tags` | map<string, string> | body | no | length 1..50 | Metadata that assists with categorization and organization. Each tag consists of a key and an optional value. You define both. Tags don't propagate to any other cluster or Amazon Web Services resources. |

Response (`CreateFargateProfileResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `fargateProfile` | [FargateProfile](shapes-1.md#fargateprofile) | body |  | The full description of your new Fargate profile. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceLimitExceededException`](shapes-2.md#resourcelimitexceededexception), [`ServerException`](shapes-2.md#serverexception), [`UnsupportedAvailabilityZoneException`](shapes-2.md#unsupportedavailabilityzoneexception)

### `CreateNodegroup`

- Creates a managed node group for an Amazon EKS cluster.<br>You can only create a node group for your cluster that is equal to the current Kubernetes version for the cluster. All node groups are created with the latest AMI release version for the respective minor Kubernetes version of the cluster, unless you deploy a custom AMI using a launch template.<br>For later updates, you will only be able to update a node group using a launch template only if it was originally deployed with a launch template. Additionally, the launch template ID or name must match what was used when the node group was created. You can update the launch template version with necessary changes. For more information about using launch templates, see [Customizing managed nodes with launch templates](https://docs.aws.amazon.com/eks/latest/userguide/launch-templates.html).<br>An Amazon EKS managed node group is an Amazon EC2 Auto Scaling group and associated Amazon EC2 instances that are managed by Amazon Web Services for an Amazon EKS cluster. For more information, see [Managed node groups](https://docs.aws.amazon.com/eks/latest/userguide/managed-node-groups.html) in the Amazon EKS User Guide.<br>Note:<br>Windows AMI types are only supported for commercial Amazon Web Services Regions that support Windows on Amazon EKS.
- HTTP: `POST /clusters/{clusterName}/node-groups` (success 200)
- CLI: `aws eks create-nodegroup`
- boto3: `create_nodegroup` (client `eks`)
- IAM actions: `eks:CreateNodegroup`, `eks:TagResource`, `iam:PassRole`

Request (`CreateNodegroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | uri | yes |  | The name of your cluster. |
| `nodegroupName` | string | body | yes |  | The unique name to give your node group. |
| `scalingConfig` | [NodegroupScalingConfig](shapes-1.md#nodegroupscalingconfig) | body | no |  | The scaling configuration details for the Auto Scaling group that is created for your node group. |
| `diskSize` | integer | body | no |  | The root device disk size (in GiB) for your node group instances. The default disk size is 20 GiB for Linux and Bottlerocket. The default disk size is 50 GiB for Windows. If you specify `launchTemplate`, then don't specify `diskSize`, or the node group deployment will fail. For more information about using launch templates with Amazon EKS, see [Customizing managed nodes with launch templates](https://docs.aws.amazon.com/eks/latest/userguide/launch-templates.html) in the Amazon EKS User Guide. |
| `subnets` | list<string> | body | yes |  | The subnets to use for the Auto Scaling group that is created for your node group. If you specify `launchTemplate`, then don't specify `[SubnetId](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateNetworkInterface.html)` in your launch template, or the node group deployment will fail. For more information about using launch templates with Amazon EKS, see [Customizing managed nodes with launch templates](https://docs.aws.amazon.com/eks/latest/userguide/launch-templates.html) in the Amazon EKS User Guide. |
| `instanceTypes` | list<string> | body | no |  | Specify the instance types for a node group. If you specify a GPU instance type, make sure to also specify an applicable GPU AMI type with the `amiType` parameter. If you specify `launchTemplate`, then you can specify zero or one instance type in your launch template or you can specify 0-20 instance types for `instanceTypes`. If however, you specify an instance type in your launch template and specify any `instanceTypes`, the node group deployment will fail. If you don't specify an instance type in a launch template or for `instanceTypes`, then `t3.medium` is used, by default. If you specify `Spot` for `capacityType`, then we recommend specifying multiple values for `instanceTypes`. For more information, see [Managed node group capacity types](https://docs.aws.amazon.com/eks/latest/userguide/managed-node-groups.html#managed-node-group-capacity-types) and [Customizing managed nodes with launch templates](https://docs.aws.amazon.com/eks/latest/userguide/launch-templates.html) in the Amazon EKS User Guide. |
| `amiType` | [AMITypes](shapes-1.md#amitypes) | body | no |  | The AMI type for your node group. If you specify `launchTemplate`, and your launch template uses a custom AMI, then don't specify `amiType`, or the node group deployment will fail. If your launch template uses a Windows custom AMI, then add `eks:kube-proxy-windows` to your Windows nodes `rolearn` in the `aws-auth` `ConfigMap`. For more information about using launch templates with Amazon EKS, see [Customizing managed nodes with launch templates](https://docs.aws.amazon.com/eks/latest/userguide/launch-templates.html) in the Amazon EKS User Guide. |
| `remoteAccess` | [RemoteAccessConfig](shapes-2.md#remoteaccessconfig) | body | no |  | The remote access configuration to use with your node group. For Linux, the protocol is SSH. For Windows, the protocol is RDP. If you specify `launchTemplate`, then don't specify `remoteAccess`, or the node group deployment will fail. For more information about using launch templates with Amazon EKS, see [Customizing managed nodes with launch templates](https://docs.aws.amazon.com/eks/latest/userguide/launch-templates.html) in the Amazon EKS User Guide. |
| `nodeRole` | string | body | yes |  | The Amazon Resource Name (ARN) of the IAM role to associate with your node group. The Amazon EKS worker node `kubelet` daemon makes calls to Amazon Web Services APIs on your behalf. Nodes receive permissions for these API calls through an IAM instance profile and associated policies. Before you can launch nodes and register them into a cluster, you must create an IAM role for those nodes to use when they are launched. For more information, see [Amazon EKS node IAM role](https://docs.aws.amazon.com/eks/latest/userguide/create-node-role.html) in the Amazon EKS User Guide . If you specify `launchTemplate`, then don't specify `[IamInstanceProfile](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_IamInstanceProfile.html)` in your launch template, or the node group deployment will fail. For more information about using launch templates with Amazon EKS, see [Customizing managed nodes with launch templates](https://docs.aws.amazon.com/eks/latest/userguide/launch-templates.html) in the Amazon EKS User Guide. |
| `labels` | map<string, string> | body | no |  | The Kubernetes `labels` to apply to the nodes in the node group when they are created. |
| `taints` | list<[Taint](shapes-2.md#taint)> | body | no |  | The Kubernetes taints to be applied to the nodes in the node group. For more information, see [Node taints on managed node groups](https://docs.aws.amazon.com/eks/latest/userguide/node-taints-managed-node-groups.html). |
| `tags` | map<string, string> | body | no | length 1..50 | Metadata that assists with categorization and organization. Each tag consists of a key and an optional value. You define both. Tags don't propagate to any other cluster or Amazon Web Services resources. |
| `clientRequestToken` | string | body | no |  | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `launchTemplate` | [LaunchTemplateSpecification](shapes-1.md#launchtemplatespecification) | body | no |  | An object representing a node group's launch template specification. When using this object, don't directly specify `instanceTypes`, `diskSize`, or `remoteAccess`. You cannot later specify a different launch template ID or name than what was used to create the node group.<br>Make sure that the launch template meets the requirements in `launchTemplateSpecification`. Also refer to [Customizing managed nodes with launch templates](https://docs.aws.amazon.com/eks/latest/userguide/launch-templates.html) in the Amazon EKS User Guide. |
| `updateConfig` | [NodegroupUpdateConfig](shapes-1.md#nodegroupupdateconfig) | body | no |  | The node group update configuration. |
| `nodeRepairConfig` | [NodeRepairConfig](shapes-2.md#noderepairconfig) | body | no |  | The node auto repair configuration for the node group. |
| `capacityType` | [CapacityTypes](shapes-1.md#capacitytypes) | body | no |  | The capacity type for your node group. |
| `version` | string | body | no |  | The Kubernetes version to use for your managed nodes. By default, the Kubernetes version of the cluster is used, and this is the only accepted specified value. If you specify `launchTemplate`, and your launch template uses a custom AMI, then don't specify `version`, or the node group deployment will fail. For more information about using launch templates with Amazon EKS, see [Customizing managed nodes with launch templates](https://docs.aws.amazon.com/eks/latest/userguide/launch-templates.html) in the Amazon EKS User Guide. |
| `releaseVersion` | string | body | no |  | The AMI version of the Amazon EKS optimized AMI to use with your node group. By default, the latest available AMI version for the node group's current Kubernetes version is used. For information about Linux versions, see [Amazon EKS optimized Amazon Linux AMI versions](https://docs.aws.amazon.com/eks/latest/userguide/eks-linux-ami-versions.html) in the Amazon EKS User Guide. Amazon EKS managed node groups support the November 2022 and later releases of the Windows AMIs. For information about Windows versions, see [Amazon EKS optimized Windows AMI versions](https://docs.aws.amazon.com/eks/latest/userguide/eks-ami-versions-windows.html) in the Amazon EKS User Guide.<br>If you specify `launchTemplate`, and your launch template uses a custom AMI, then don't specify `releaseVersion`, or the node group deployment will fail. For more information about using launch templates with Amazon EKS, see [Customizing managed nodes with launch templates](https://docs.aws.amazon.com/eks/latest/userguide/launch-templates.html) in the Amazon EKS User Guide. |
| `warmPoolConfig` | [WarmPoolConfig](shapes-2.md#warmpoolconfig) | body | no |  | The warm pool configuration for the node group. Warm pools maintain pre-initialized EC2 instances that can quickly join your cluster during scale-out events, improving application scaling performance and reducing costs. |

Response (`CreateNodegroupResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nodegroup` | [Nodegroup](shapes-2.md#nodegroup) | body |  | The full description of your new node group. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceLimitExceededException`](shapes-2.md#resourcelimitexceededexception), [`ServerException`](shapes-2.md#serverexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `CreatePodIdentityAssociation`

- Creates an EKS Pod Identity association between a service account in an Amazon EKS cluster and an IAM role with EKS Pod Identity. Use EKS Pod Identity to give temporary IAM credentials to Pods and the credentials are rotated automatically.<br>Amazon EKS Pod Identity associations provide the ability to manage credentials for your applications, similar to the way that Amazon EC2 instance profiles provide credentials to Amazon EC2 instances.<br>If a Pod uses a service account that has an association, Amazon EKS sets environment variables in the containers of the Pod. The environment variables configure the Amazon Web Services SDKs, including the Command Line Interface, to use the EKS Pod Identity credentials.<br>EKS Pod Identity is a simpler method than IAM roles for service accounts, as this method doesn't use OIDC identity providers. Additionally, you can configure a role for EKS Pod Identity once, and reuse it across clusters.<br>Similar to Amazon Web Services IAM behavior, EKS Pod Identity associations are eventually consistent, and may take several seconds to be effective after the initial API call returns successfully. You must design your applications to account for these potential delays. We recommend that you don’t include association create/updates in the critical, high-availability code paths of your application. Instead, make changes in a separate initialization or setup routine that you run less frequently.<br>You can set a target IAM role in the same or a different account for advanced scenarios. With a target role, EKS Pod Identity automatically performs two role assumptions in sequence: first assuming the role in the association that is in this account, then using those credentials to assume the target IAM role. This process provides your Pod with temporary credentials that have the permissions defined in the target role, allowing secure access to resources in another Amazon Web Services account.
- HTTP: `POST /clusters/{clusterName}/pod-identity-associations` (success 200)
- CLI: `aws eks create-pod-identity-association`
- boto3: `create_pod_identity_association` (client `eks`)
- IAM actions: `eks:CreatePodIdentityAssociation`, `eks:TagResource`, `iam:PassRole`, `iam:PassWorkloadIdentityTemplate`

Request (`CreatePodIdentityAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | uri | yes |  | The name of the cluster to create the EKS Pod Identity association in. |
| `namespace` | string | body | yes |  | The name of the Kubernetes namespace inside the cluster to create the EKS Pod Identity association in. The service account and the Pods that use the service account must be in this namespace. |
| `serviceAccount` | string | body | yes |  | The name of the Kubernetes service account inside the cluster to associate the IAM credentials with. |
| `roleArn` | string | body | yes |  | The Amazon Resource Name (ARN) of the IAM role to associate with the service account. The EKS Pod Identity agent manages credentials to assume this role for applications in the containers in the Pods that use this service account. |
| `clientRequestToken` | string | body | no |  | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `tags` | map<string, string> | body | no | length 1..50 | Metadata that assists with categorization and organization. Each tag consists of a key and an optional value. You define both. Tags don't propagate to any other cluster or Amazon Web Services resources.<br>The following basic restrictions apply to tags:<br>- Maximum number of tags per resource – 50<br>- For each resource, each tag key must be unique, and each tag key can have only one value.<br>- Maximum key length – 128 Unicode characters in UTF-8<br>- Maximum value length – 256 Unicode characters in UTF-8<br>- If your tagging schema is used across multiple services and resources, remember that other services may have restrictions on allowed characters. Generally allowed characters are: letters, numbers, and spaces representable in UTF-8, and the following characters: + - = . \_ : / @.<br>- Tag keys and values are case-sensitive.<br>- Do not use `aws:`, `AWS:`, or any upper or lowercase combination of such as a prefix for either keys or values as it is reserved for Amazon Web Services use. You cannot edit or delete tag keys or values with this prefix. Tags with this prefix do not count against your tags per resource limit. |
| `disableSessionTags` | boolean | body | no |  | Disable the automatic sessions tags that are appended by EKS Pod Identity.<br>EKS Pod Identity adds a pre-defined set of session tags when it assumes the role. You can use these tags to author a single role that can work across resources by allowing access to Amazon Web Services resources based on matching tags. By default, EKS Pod Identity attaches six tags, including tags for cluster name, namespace, and service account name. For the list of tags added by EKS Pod Identity, see [List of session tags added by EKS Pod Identity](https://docs.aws.amazon.com/eks/latest/userguide/pod-id-abac.html#pod-id-abac-tags) in the Amazon EKS User Guide.<br>Amazon Web Services compresses inline session policies, managed policy ARNs, and session tags into a packed binary format that has a separate limit. If you receive a `PackedPolicyTooLarge` error indicating the packed binary format has exceeded the size limit, you can attempt to reduce the size by disabling the session tags added by EKS Pod Identity. |
| `targetRoleArn` | string | body | no |  | The Amazon Resource Name (ARN) of the target IAM role to associate with the service account. This role is assumed by using the EKS Pod Identity association role, then the credentials for this role are injected into the Pod.<br>When you run applications on Amazon EKS, your application might need to access Amazon Web Services resources from a different role that exists in the same or different Amazon Web Services account. For example, your application running in “Account A” might need to access resources, such as Amazon S3 buckets in “Account B” or within “Account A” itself. You can create a association to access Amazon Web Services resources in “Account B” by creating two IAM roles: a role in “Account A” and a role in “Account B” (which can be the same or different account), each with the necessary trust and permission policies. After you provide these roles in the IAM role and Target IAM role fields, EKS will perform role chaining to ensure your application gets the required permissions. This means Role A will assume Role B, allowing your Pods to securely access resources like S3 buckets in the target account. |
| `policy` | string | body | no |  | An optional IAM policy in JSON format (as an escaped string) that applies additional restrictions to this pod identity association beyond the IAM policies attached to the IAM role. This policy is applied as the intersection of the role's policies and this policy, allowing you to reduce the permissions that applications in the pods can use. Use this policy to enforce least privilege access while still leveraging a shared IAM role across multiple applications.<br>Important considerations<br>- Session tags: When using this policy, `disableSessionTags` must be set to `true`.<br>- Target role permissions: If you specify both a `TargetRoleArn` and a policy, the policy restrictions apply only to the target role's permissions, not to the initial role used for assuming the target role. |
| `workloadIdentityConfig` | [WorkloadIdentityConfigRequest](shapes-2.md#workloadidentityconfigrequest) | body | no |  | The workload identity configuration for the association. Workload identity gives each workload a SPIFFE ID in addition to the permissions that the IAM role grants. By default, the SPIFFE ID is carried in the workload's Amazon Web Services credentials, with no additional configuration. It can also be delivered as an X.509 certificate or a JWT. Workload identity applies only to Pods that are created after it's enabled.<br>To enable workload identity, set `enabled` to `true` and provide `templateArn` and `providerArn`. You can't enable workload identity on an association that also sets `targetRoleArn`.<br>You create the workload identity template, its policy, and the IAM Workload Identity Provider before you create the association. EKS Pod Identity doesn't create them for you. The trust policy of the IAM role in `roleArn` must also allow the `sts:SetContext` action in addition to `sts:AssumeRole`. EKS Pod Identity can't add this permission. If it's missing, credential requests from workloads that use this association fail. |

Response (`CreatePodIdentityAssociationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `association` | [PodIdentityAssociation](shapes-2.md#podidentityassociation) | body |  | The full description of your new association.<br>The description includes an ID for the association. Use the ID of the association in further actions to manage the association. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceLimitExceededException`](shapes-2.md#resourcelimitexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception)

### `DeleteAccessEntry`

- Deletes an access entry.<br>Deleting an access entry of a type other than `Standard` can cause your cluster to function improperly. If you delete an access entry in error, you can recreate it.
- HTTP: `DELETE /clusters/{clusterName}/access-entries/{principalArn}` (success 200)
- CLI: `aws eks delete-access-entry`
- boto3: `delete_access_entry` (client `eks`)
- IAM actions: `eks:DeleteAccessEntry`

Request (`DeleteAccessEntryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | uri | yes |  | The name of your cluster. |
| `principalArn` | string | uri | yes |  | The ARN of the IAM principal for the `AccessEntry`. |

Response (`DeleteAccessEntryResponse`):

(no members)

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception)

### `DeleteAddon`

- Deletes an Amazon EKS add-on.<br>When you remove an add-on, it's deleted from the cluster. You can always manually start an add-on on the cluster using the Kubernetes API.
- HTTP: `DELETE /clusters/{clusterName}/addons/{addonName}` (success 200)
- CLI: `aws eks delete-addon`
- boto3: `delete_addon` (client `eks`)
- IAM actions: `eks:DeleteAddon`

Request (`DeleteAddonRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | uri | yes | length 1..100; pattern `^[0-9A-Za-z][A-Za-z0-9\-_]*$` | The name of your cluster. |
| `addonName` | string | uri | yes |  | The name of the add-on. The name must match one of the names returned by [`ListAddons`](https://docs.aws.amazon.com/eks/latest/APIReference/API_ListAddons.html). |
| `preserve` | boolean | query `preserve` | no | model default `false` | Specifying this option preserves the add-on software on your cluster but Amazon EKS stops managing any settings for the add-on. If an IAM account is associated with the add-on, it isn't removed. |

Response (`DeleteAddonResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `addon` | [Addon](shapes-1.md#addon) | body |  |  |

Errors: [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception)

### `DeleteCapability`

- Deletes a managed capability from your Amazon EKS cluster. When you delete a capability, Amazon EKS removes the capability infrastructure but retains all resources that were managed by the capability.<br>Before deleting a capability, you should delete all Kubernetes resources that were created by the capability. After the capability is deleted, these resources become difficult to manage because the controller that managed them is no longer available. To delete resources before removing the capability, use `kubectl delete` or remove them through your GitOps workflow.
- HTTP: `DELETE /clusters/{clusterName}/capabilities/{capabilityName}` (success 200)
- CLI: `aws eks delete-capability`
- boto3: `delete_capability` (client `eks`)
- IAM actions: `eks:DeleteCapability`

Request (`DeleteCapabilityRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | uri | yes |  | The name of the Amazon EKS cluster that contains the capability you want to delete. |
| `capabilityName` | string | uri | yes |  | The name of the capability to delete. |

Response (`DeleteCapabilityResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `capability` | [Capability](shapes-2.md#capability) | body |  | An object containing information about the deleted capability, including its final status and configuration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception)

### `DeleteCertificateAuthority`

- Deletes a certificate authority (CA) from your cluster.<br>Deleting a certificate authority removes its public certificate from the cluster's trust bundle. You can't delete the certificate authority that's currently signing certificates for the cluster (its `signingStatus` is `IN_USE`) — to remove the outgoing CA, first activate the successor CA with [`ActivateCertificateAuthority`](https://docs.aws.amazon.com/eks/latest/APIReference/API_ActivateCertificateAuthority.html). Amazon EKS also protects a successor CA from deletion in certain cases to keep a valid rotation path — for example, a successor that Amazon EKS appended can't be deleted while it's the only successor on the cluster. This is an asynchronous operation that returns an `update` object.
- HTTP: `DELETE /clusters/{clusterName}/certificate-authorities/{certificateAuthorityId}` (success 200)
- CLI: `aws eks delete-certificate-authority`
- boto3: `delete_certificate_authority` (client `eks`)
- IAM actions: `eks:DeleteCertificateAuthority`

Request (`DeleteCertificateAuthorityRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | uri | yes |  | The name of your cluster. |
| `certificateAuthorityId` | string | uri | yes |  | The ID of the certificate authority to delete. You can't delete the certificate authority that's currently signing certificates for the cluster. |
| `clientRequestToken` | string | query `clientRequestToken` | no |  | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`DeleteCertificateAuthorityResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `update` | [Update](shapes-2.md#update) | body |  | An object representing the asynchronous update that removes the certificate authority from the cluster's trust bundle. |
| `certificateAuthority` | [CertificateAuthoritySummary](shapes-1.md#certificateauthoritysummary) | body |  | Summary information about the certificate authority that is being deleted. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `DeleteCluster`

- Deletes an Amazon EKS cluster control plane.<br>If you have active services and ingress resources in your cluster that are associated with a load balancer, you must delete those services before deleting the cluster so that the load balancers are deleted properly. Otherwise, you can have orphaned resources in your VPC that prevent you from being able to delete the VPC. For more information, see [Deleting a cluster](https://docs.aws.amazon.com/eks/latest/userguide/delete-cluster.html) in the Amazon EKS User Guide.<br>If you have managed node groups or Fargate profiles attached to the cluster, you must delete them first. For more information, see `DeleteNodgroup` and `DeleteFargateProfile`.
- HTTP: `DELETE /clusters/{name}` (success 200)
- CLI: `aws eks delete-cluster`
- boto3: `delete_cluster` (client `eks`)
- IAM actions: `eks:DeleteCluster`

Request (`DeleteClusterRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | uri | yes |  | The name of the cluster to delete. |

Response (`DeleteClusterResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `cluster` | [Cluster](shapes-2.md#cluster) | body |  | The full description of the cluster to delete. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `DeleteCluster`, lines 6350-6357 of the model file, verbatim): To delete a cluster

```json
          {
            "title": "To delete a cluster",
            "documentation": "This example command deletes a cluster named `devel` in your default region.",
            "input": {
              "name": "devel"
            },
            "output": {}
          }
```

### `DeleteEksAnywhereSubscription`

- Deletes an expired or inactive subscription. Deleting inactive subscriptions removes them from the Amazon Web Services Management Console view and from list/describe API responses. Subscriptions can only be cancelled within 7 days of creation and are cancelled by creating a ticket in the Amazon Web Services Support Center.
- HTTP: `DELETE /eks-anywhere-subscriptions/{id}` (success 200)
- CLI: `aws eks delete-eks-anywhere-subscription`
- boto3: `delete_eks_anywhere_subscription` (client `eks`)
- IAM actions: `eks:DeleteEksAnywhereSubscription`

Request (`DeleteEksAnywhereSubscriptionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes |  | The ID of the subscription. |

Response (`DeleteEksAnywhereSubscriptionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `subscription` | [EksAnywhereSubscription](shapes-1.md#eksanywheresubscription) | body |  | The full description of the subscription to be deleted. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception)

### `DeleteFargateProfile`

- Deletes an Fargate profile.<br>When you delete a Fargate profile, any `Pod` running on Fargate that was created with the profile is deleted. If the `Pod` matches another Fargate profile, then it is scheduled on Fargate with that profile. If it no longer matches any Fargate profiles, then it's not scheduled on Fargate and may remain in a pending state.<br>Only one Fargate profile in a cluster can be in the `DELETING` status at a time. You must wait for a Fargate profile to finish deleting before you can delete any other profiles in that cluster.
- HTTP: `DELETE /clusters/{clusterName}/fargate-profiles/{fargateProfileName}` (success 200)
- CLI: `aws eks delete-fargate-profile`
- boto3: `delete_fargate_profile` (client `eks`)
- IAM actions: `eks:DeleteFargateProfile`

Request (`DeleteFargateProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | uri | yes |  | The name of your cluster. |
| `fargateProfileName` | string | uri | yes |  | The name of the Fargate profile to delete. |

Response (`DeleteFargateProfileResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `fargateProfile` | [FargateProfile](shapes-1.md#fargateprofile) | body |  | The deleted Fargate profile. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception)

### `DeleteNodegroup`

- Deletes a managed node group.
- HTTP: `DELETE /clusters/{clusterName}/node-groups/{nodegroupName}` (success 200)
- CLI: `aws eks delete-nodegroup`
- boto3: `delete_nodegroup` (client `eks`)
- IAM actions: `eks:DeleteNodegroup`

Request (`DeleteNodegroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | uri | yes |  | The name of your cluster. |
| `nodegroupName` | string | uri | yes |  | The name of the node group to delete. |

Response (`DeleteNodegroupResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nodegroup` | [Nodegroup](shapes-2.md#nodegroup) | body |  | The full description of your deleted node group. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `DeletePodIdentityAssociation`

- Deletes a EKS Pod Identity association.<br>The temporary Amazon Web Services credentials from the previous IAM role session might still be valid until the session expiry. If you need to immediately revoke the temporary session credentials, then go to the role in the IAM console.
- HTTP: `DELETE /clusters/{clusterName}/pod-identity-associations/{associationId}` (success 200)
- CLI: `aws eks delete-pod-identity-association`
- boto3: `delete_pod_identity_association` (client `eks`)
- IAM actions: `eks:DeletePodIdentityAssociation`

Request (`DeletePodIdentityAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | uri | yes |  | The cluster name that |
| `associationId` | string | uri | yes |  | The ID of the association to be deleted. |

Response (`DeletePodIdentityAssociationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `association` | [PodIdentityAssociation](shapes-2.md#podidentityassociation) | body |  | The full description of the EKS Pod Identity association that was deleted. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception)

### `DeregisterCluster`

- Deregisters a connected cluster to remove it from the Amazon EKS control plane.<br>A connected cluster is a Kubernetes cluster that you've connected to your control plane using the [Amazon EKS Connector](https://docs.aws.amazon.com/eks/latest/userguide/eks-connector.html).
- HTTP: `DELETE /cluster-registrations/{name}` (success 200)
- CLI: `aws eks deregister-cluster`
- boto3: `deregister_cluster` (client `eks`)
- IAM actions: `eks:DeregisterCluster`

Request (`DeregisterClusterRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | uri | yes |  | The name of the connected cluster to deregister. |

Response (`DeregisterClusterResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `cluster` | [Cluster](shapes-2.md#cluster) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `DescribeAccessEntry`

- Describes an access entry.
- HTTP: `GET /clusters/{clusterName}/access-entries/{principalArn}` (success 200)
- CLI: `aws eks describe-access-entry`
- boto3: `describe_access_entry` (client `eks`)
- IAM actions: `eks:DescribeAccessEntry`

Request (`DescribeAccessEntryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | uri | yes |  | The name of your cluster. |
| `principalArn` | string | uri | yes |  | The ARN of the IAM principal for the `AccessEntry`. |

Response (`DescribeAccessEntryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `accessEntry` | [AccessEntry](shapes-1.md#accessentry) | body |  | Information about the access entry. |

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception)

### `DescribeAddon`

- Describes an Amazon EKS add-on.
- HTTP: `GET /clusters/{clusterName}/addons/{addonName}` (success 200)
- CLI: `aws eks describe-addon`
- boto3: `describe_addon` (client `eks`)
- IAM actions: `eks:DescribeAddon`

Request (`DescribeAddonRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | uri | yes | length 1..100; pattern `^[0-9A-Za-z][A-Za-z0-9\-_]*$` | The name of your cluster. |
| `addonName` | string | uri | yes |  | The name of the add-on. The name must match one of the names returned by [`ListAddons`](https://docs.aws.amazon.com/eks/latest/APIReference/API_ListAddons.html). |

Response (`DescribeAddonResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `addon` | [Addon](shapes-1.md#addon) | body |  |  |

Errors: [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception)

### `DescribeAddonConfiguration`

- Returns configuration options.
- HTTP: `GET /addons/configuration-schemas` (success 200)
- CLI: `aws eks describe-addon-configuration`
- boto3: `describe_addon_configuration` (client `eks`)
- IAM actions: `eks:DescribeAddonConfiguration`

Request (`DescribeAddonConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `addonName` | string | query `addonName` | yes |  | The name of the add-on. The name must match one of the names returned by `DescribeAddonVersions`. |
| `addonVersion` | string | query `addonVersion` | yes |  | The version of the add-on. The version must match one of the versions returned by [`DescribeAddonVersions`](https://docs.aws.amazon.com/eks/latest/APIReference/API_DescribeAddonVersions.html). |

Response (`DescribeAddonConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `addonName` | string | body |  | The name of the add-on. |
| `addonVersion` | string | body |  | The version of the add-on. The version must match one of the versions returned by [`DescribeAddonVersions`](https://docs.aws.amazon.com/eks/latest/APIReference/API_DescribeAddonVersions.html). |
| `configurationSchema` | string | body |  | A JSON schema that's used to validate the configuration values you provide when an add-on is created or updated. |
| `podIdentityConfiguration` | list<[AddonPodIdentityConfiguration](shapes-1.md#addonpodidentityconfiguration)> | body |  | The Kubernetes service account name used by the add-on, and any suggested IAM policies. Use this information to create an IAM Role for the add-on. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception)

### `DescribeAddonVersions`

- Describes the versions for an add-on.<br>Information such as the Kubernetes versions that you can use the add-on with, the `owner`, `publisher`, and the `type` of the add-on are returned.
- HTTP: `GET /addons/supported-versions` (success 200)
- CLI: `aws eks describe-addon-versions`
- boto3: `describe_addon_versions` (client `eks`)
- IAM actions: `eks:DescribeAddonVersions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `addons`, pageSize `maxResults`

Request (`DescribeAddonVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `kubernetesVersion` | string | query `kubernetesVersion` | no |  | The Kubernetes versions that you can use the add-on with. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results, returned in paginated output. You receive `maxResults` in a single page, along with a `nextToken` response element. You can see the remaining results of the initial request by sending another request with the returned `nextToken` value. This value can be between 1 and 100. If you don't use this parameter, 100 results and a `nextToken` value, if applicable, are returned. |
| `nextToken` | string | query `nextToken` | no |  | The `nextToken` value returned from a previous paginated request, where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. This value is null when there are no more results to return.<br>Note:<br>This token should be treated as an opaque identifier that is used only to retrieve the next items in a list and not for other programmatic purposes. |
| `addonName` | string | query `addonName` | no |  | The name of the add-on. The name must match one of the names returned by [`ListAddons`](https://docs.aws.amazon.com/eks/latest/APIReference/API_ListAddons.html). |
| `types` | list<string> | query `types` | no |  | The type of the add-on. For valid `types`, don't specify a value for this property. |
| `publishers` | list<string> | query `publishers` | no |  | The publisher of the add-on. For valid `publishers`, don't specify a value for this property. |
| `owners` | list<string> | query `owners` | no |  | The owner of the add-on. For valid `owners`, don't specify a value for this property. |

Response (`DescribeAddonVersionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `addons` | list<[AddonInfo](shapes-1.md#addoninfo)> | body |  | The list of available versions with Kubernetes version compatibility and other properties. |
| `nextToken` | string | body |  | The `nextToken` value to include in a future `DescribeAddonVersions` request. When the results of a `DescribeAddonVersions` request exceed `maxResults`, you can use this value to retrieve the next page of results. This value is `null` when there are no more results to return.<br>Note:<br>This token should be treated as an opaque identifier that is used only to retrieve the next items in a list and not for other programmatic purposes. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception)

### `DescribeCapability`

- Returns detailed information about a specific managed capability in your Amazon EKS cluster, including its current status, configuration, health information, and any issues that may be affecting its operation.
- HTTP: `GET /clusters/{clusterName}/capabilities/{capabilityName}` (success 200)
- CLI: `aws eks describe-capability`
- boto3: `describe_capability` (client `eks`)
- IAM actions: `eks:DescribeCapability`

Request (`DescribeCapabilityRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | uri | yes |  | The name of the Amazon EKS cluster that contains the capability you want to describe. |
| `capabilityName` | string | uri | yes |  | The name of the capability to describe. |

Response (`DescribeCapabilityResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `capability` | [Capability](shapes-2.md#capability) | body |  | An object containing detailed information about the capability, including its name, ARN, type, status, version, configuration, health status, and timestamps for when it was created and last modified. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception)

### `DescribeCertificateAuthority`

- Returns detailed information about a certificate authority (CA) in your cluster, including its validity period, signing and distribution status, provenance, scheduled auto-activation events, and public certificate data.
- HTTP: `GET /clusters/{clusterName}/certificate-authorities/{certificateAuthorityId}` (success 200)
- CLI: `aws eks describe-certificate-authority`
- boto3: `describe_certificate_authority` (client `eks`)
- IAM actions: `eks:DescribeCertificateAuthority`

Request (`DescribeCertificateAuthorityRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | uri | yes |  | The name of your cluster. |
| `certificateAuthorityId` | string | uri | yes |  | The ID of the certificate authority to describe. |

Response (`DescribeCertificateAuthorityResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `certificateAuthority` | [CertificateAuthority](shapes-1.md#certificateauthority) | body |  | An object containing detailed information about the certificate authority. |

Errors: [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `DescribeCluster`

- Describes an Amazon EKS cluster.<br>The API server endpoint and certificate authority data returned by this operation are required for `kubelet` and `kubectl` to communicate with your Kubernetes API server. For more information, see [Creating or updating a `kubeconfig` file for an Amazon EKS cluster](https://docs.aws.amazon.com/eks/latest/userguide/create-kubeconfig.html).<br>Note:<br>The API server endpoint and certificate authority data aren't available until the cluster reaches the `ACTIVE` state.
- HTTP: `GET /clusters/{name}` (success 200)
- CLI: `aws eks describe-cluster`
- boto3: `describe_cluster` (client `eks`)
- IAM actions: `eks:DescribeCluster`

Request (`DescribeClusterRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | uri | yes |  | The name of your cluster. |

Response (`DescribeClusterResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `cluster` | [Cluster](shapes-2.md#cluster) | body |  | The full description of your specified cluster. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `DescribeCluster`, lines 7335-7365 of the model file, verbatim): To describe a cluster

```json
          {
            "title": "To describe a cluster",
            "documentation": "This example command provides a description of the specified cluster in your default region.",
            "input": {
              "name": "devel"
            },
            "output": {
              "cluster": {
                "name": "devel",
                "arn": "arn:aws:eks:us-west-2:012345678910:cluster/devel",
                "createdAt": 1527807879.988,
                "version": "1.10",
                "endpoint": "https://A0DCCD80A04F01705DD065655C30CC3D.yl4.us-west-2.eks.amazonaws.com",
                "roleArn": "arn:aws:iam::012345678910:role/eks-service-role-AWSServiceRoleForAmazonEKS-J7ONKE3BQ4PI",
                "resourcesVpcConfig": {
                  "subnetIds": [
                    "subnet-6782e71e",
                    "subnet-e7e761ac"
                  ],
                  "securityGroupIds": [
                    "sg-6979fe18"
                  ],
                  "vpcId": "vpc-950809ec"
                },
                "status": "ACTIVE",
                "certificateAuthority": {
                  "data": "LS0tLS1CRUdJTiBDRVJUSUZJQ0FURS0tLS0tCk1JSUN5RENDQWJDZ0F3SUJBZ0lCQURBTkJna3Foa2lHOXcwQkFRc0ZBREFWTVJNd0VRWURWUVFERXdwcmRXSmwKY201bGRHVnpNQjRYRFRFNE1EVXpNVEl6TVRFek1Wb1hEVEk0TURVeU9ESXpNVEV6TVZvd0ZURVRNQkVHQTFVRQpBeE1LYTNWaVpYSnVaWFJsY3pDQ0FTSXdEUVlKS29aSWh2Y05BUUVCQlFBRGdnRVBBRENDQVFvQ2dnRUJBTTZWCjVUaG4rdFcySm9Xa2hQMzRlVUZMNitaRXJOZGIvWVdrTmtDdWNGS2RaaXl2TjlMVmdvUmV2MjlFVFZlN1ZGbSsKUTJ3ZURyRXJiQyt0dVlibkFuN1ZLYmE3ay9hb1BHekZMdmVnb0t6b0M1N2NUdGVwZzRIazRlK2tIWHNaME10MApyb3NzcjhFM1ROeExETnNJTThGL1cwdjhsTGNCbWRPcjQyV2VuTjFHZXJnaDNSZ2wzR3JIazBnNTU0SjFWenJZCm9hTi8zODFUczlOTFF2QTBXb0xIcjBFRlZpTFdSZEoyZ3lXaC9ybDVyOFNDOHZaQXg1YW1BU0hVd01aTFpWRC8KTDBpOW4wRVM0MkpVdzQyQmxHOEdpd3NhTkJWV3lUTHZKclNhRXlDSHFtVVZaUTFDZkFXUjl0L3JleVVOVXM3TApWV1FqM3BFbk9RMitMSWJrc0RzQ0F3RUFBYU1qTUNFd0RnWURWUjBQQVFIL0JBUURBZ0trTUE4R0ExVWRFd0VCCi93UUZNQU1CQWY4d0RRWUpLb1pJaHZjTkFRRUxCUUFEZ2dFQkFNZ3RsQ1dIQ2U2YzVHMXl2YlFTS0Q4K2hUalkKSm1NSG56L2EvRGt0WG9YUjFVQzIrZUgzT1BZWmVjRVZZZHVaSlZCckNNQ2VWR0ZkeWdBYlNLc1FxWDg0S2RXbAp1MU5QaERDSmEyRHliN2pVMUV6VThTQjFGZUZ5ZFE3a0hNS1E1blpBRVFQOTY4S01hSGUrSm0yQ2x1UFJWbEJVCjF4WlhTS1gzTVZ0K1Q0SU1EV2d6c3JRSjVuQkRjdEtLcUZtM3pKdVVubHo5ZEpVckdscEltMjVJWXJDckxYUFgKWkUwRUtRNWEzMHhkVWNrTHRGQkQrOEtBdFdqSS9yZUZPNzM1YnBMdVoyOTBaNm42QlF3elRrS0p4cnhVc3QvOAppNGsxcnlsaUdWMm5SSjBUYjNORkczNHgrYWdzYTRoSTFPbU90TFM0TmgvRXJxT3lIUXNDc2hEQUtKUT0KLS0tLS1FTkQgQ0VSVElGSUNBVEUtLS0tLQo="
                }
              }
            }
          }
```

### `DescribeClusterVersions`

- Lists available Kubernetes versions for Amazon EKS clusters.
- HTTP: `GET /cluster-versions` (success 200)
- CLI: `aws eks describe-cluster-versions`
- boto3: `describe_cluster_versions` (client `eks`)
- IAM actions: `eks:DescribeClusterVersions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `clusterVersions`, pageSize `maxResults`

Request (`DescribeClusterVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterType` | string | query `clusterType` | no |  | The type of cluster to filter versions by. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | Maximum number of results to return. |
| `nextToken` | string | query `nextToken` | no |  | Pagination token for the next set of results. |
| `defaultOnly` | boolean | query `defaultOnly` | no |  | Filter to show only default versions. |
| `includeAll` | boolean | query `includeAll` | no |  | Include all available versions in the response. |
| `clusterVersions` | list<string> | query `clusterVersions` | no |  | List of specific cluster versions to describe. |
| `status` | [ClusterVersionStatus](shapes-1.md#clusterversionstatus) | query `status` | no | deprecated: status has been replaced by versionStatus | Important:<br>This field is deprecated. Use `versionStatus` instead, as that field matches for input and output of this action.<br>Filter versions by their current status. |
| `versionStatus` | [VersionStatus](shapes-2.md#versionstatus) | query `versionStatus` | no |  | Filter versions by their current status. |

Response (`DescribeClusterVersionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | Pagination token for the next set of results. |
| `clusterVersions` | list<[ClusterVersionInformation](shapes-2.md#clusterversioninformation)> | body |  | List of cluster version information objects. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ServerException`](shapes-2.md#serverexception)

### `DescribeEksAnywhereSubscription`

- Returns descriptive information about a subscription.
- HTTP: `GET /eks-anywhere-subscriptions/{id}` (success 200)
- CLI: `aws eks describe-eks-anywhere-subscription`
- boto3: `describe_eks_anywhere_subscription` (client `eks`)
- IAM actions: `eks:DescribeEksAnywhereSubscription`

Request (`DescribeEksAnywhereSubscriptionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes |  | The ID of the subscription. |

Response (`DescribeEksAnywhereSubscriptionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `subscription` | [EksAnywhereSubscription](shapes-1.md#eksanywheresubscription) | body |  | The full description of the subscription. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `DescribeFargateProfile`

- Describes an Fargate profile.
- HTTP: `GET /clusters/{clusterName}/fargate-profiles/{fargateProfileName}` (success 200)
- CLI: `aws eks describe-fargate-profile`
- boto3: `describe_fargate_profile` (client `eks`)
- IAM actions: `eks:DescribeFargateProfile`

Request (`DescribeFargateProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | uri | yes |  | The name of your cluster. |
| `fargateProfileName` | string | uri | yes |  | The name of the Fargate profile to describe. |

Response (`DescribeFargateProfileResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `fargateProfile` | [FargateProfile](shapes-1.md#fargateprofile) | body |  | The full description of your Fargate profile. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception)

### `DescribeIdentityProviderConfig`

- Describes an identity provider configuration.
- HTTP: `POST /clusters/{clusterName}/identity-provider-configs/describe` (success 200)
- CLI: `aws eks describe-identity-provider-config`
- boto3: `describe_identity_provider_config` (client `eks`)
- IAM actions: `eks:DescribeIdentityProviderConfig`

Request (`DescribeIdentityProviderConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | uri | yes |  | The name of your cluster. |
| `identityProviderConfig` | [IdentityProviderConfig](shapes-1.md#identityproviderconfig) | body | yes |  | An object representing an identity provider configuration. |

Response (`DescribeIdentityProviderConfigResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `identityProviderConfig` | [IdentityProviderConfigResponse](shapes-2.md#identityproviderconfigresponse) | body |  | The object that represents an OpenID Connect (OIDC) identity provider configuration. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `DescribeInsight`

- Returns details about an insight that you specify using its ID.
- HTTP: `GET /clusters/{clusterName}/insights/{id}` (success 200)
- CLI: `aws eks describe-insight`
- boto3: `describe_insight` (client `eks`)
- IAM actions: `eks:DescribeInsight`

Request (`DescribeInsightRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | uri | yes |  | The name of the cluster to describe the insight for. |
| `id` | string | uri | yes |  | The identity of the insight to describe. |

Response (`DescribeInsightResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `insight` | [Insight](shapes-1.md#insight) | body |  | The full description of the insight. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception)

### `DescribeInsightsRefresh`

- Returns the status of the latest on-demand cluster insights refresh operation.
- HTTP: `GET /clusters/{clusterName}/insights-refresh` (success 200)
- CLI: `aws eks describe-insights-refresh`
- boto3: `describe_insights_refresh` (client `eks`)
- IAM actions: `eks:DescribeInsightsRefresh`

Request (`DescribeInsightsRefreshRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | uri | yes |  | The name of the cluster associated with the insights refresh operation. |

Response (`DescribeInsightsRefreshResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `message` | string | body |  | The message associated with the insights refresh operation. |
| `status` | [InsightsRefreshStatus](shapes-1.md#insightsrefreshstatus) | body |  | The current status of the insights refresh operation. |
| `startedAt` | timestamp | body |  | The date and time when the insights refresh operation started. |
| `endedAt` | timestamp | body |  | The date and time when the insights refresh operation ended. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception)

### `DescribeNodegroup`

- Describes a managed node group.
- HTTP: `GET /clusters/{clusterName}/node-groups/{nodegroupName}` (success 200)
- CLI: `aws eks describe-nodegroup`
- boto3: `describe_nodegroup` (client `eks`)
- IAM actions: `eks:DescribeNodegroup`

Request (`DescribeNodegroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | uri | yes |  | The name of your cluster. |
| `nodegroupName` | string | uri | yes |  | The name of the node group to describe. |

Response (`DescribeNodegroupResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nodegroup` | [Nodegroup](shapes-2.md#nodegroup) | body |  | The full description of your node group. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `DescribePodIdentityAssociation`

- Returns descriptive information about an EKS Pod Identity association.<br>This action requires the ID of the association. You can get the ID from the response to the `CreatePodIdentityAssocation` for newly created associations. Or, you can list the IDs for associations with `ListPodIdentityAssociations` and filter the list by namespace or service account.
- HTTP: `GET /clusters/{clusterName}/pod-identity-associations/{associationId}` (success 200)
- CLI: `aws eks describe-pod-identity-association`
- boto3: `describe_pod_identity_association` (client `eks`)
- IAM actions: `eks:DescribePodIdentityAssociation`

Request (`DescribePodIdentityAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | uri | yes |  | The name of the cluster that the association is in. |
| `associationId` | string | uri | yes |  | The ID of the association that you want the description of. |

Response (`DescribePodIdentityAssociationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `association` | [PodIdentityAssociation](shapes-2.md#podidentityassociation) | body |  | The full description of the EKS Pod Identity association. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception)

### `DescribeUpdate`

- Describes an update to an Amazon EKS resource.<br>When the status of the update is `Successful`, the update is complete. If an update fails, the status is `Failed`, and an error detail explains the reason for the failure.
- HTTP: `GET /clusters/{name}/updates/{updateId}` (success 200)
- CLI: `aws eks describe-update`
- boto3: `describe_update` (client `eks`)
- IAM actions: `eks:DescribeUpdate`

Request (`DescribeUpdateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | uri | yes |  | The name of the Amazon EKS cluster associated with the update. |
| `updateId` | string | uri | yes |  | The ID of the update to describe. |
| `nodegroupName` | string | query `nodegroupName` | no |  | The name of the Amazon EKS node group associated with the update. This parameter is required if the update is a node group update. |
| `addonName` | string | query `addonName` | no |  | The name of the add-on. The name must match one of the names returned by [`ListAddons`](https://docs.aws.amazon.com/eks/latest/APIReference/API_ListAddons.html). This parameter is required if the update is an add-on update. |
| `capabilityName` | string | query `capabilityName` | no |  | The name of the capability for which you want to describe updates. |

Response (`DescribeUpdateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `update` | [Update](shapes-2.md#update) | body |  | The full description of the specified update. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception)

### `DisassociateAccessPolicy`

- Disassociates an access policy from an access entry.
- HTTP: `DELETE /clusters/{clusterName}/access-entries/{principalArn}/access-policies/{policyArn}` (success 200)
- CLI: `aws eks disassociate-access-policy`
- boto3: `disassociate_access_policy` (client `eks`)
- IAM actions: `eks:DisassociateAccessPolicy`

Request (`DisassociateAccessPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | uri | yes |  | The name of your cluster. |
| `principalArn` | string | uri | yes |  | The ARN of the IAM principal for the `AccessEntry`. |
| `policyArn` | string | uri | yes |  | The ARN of the policy to disassociate from the access entry. For a list of associated policies ARNs, use `ListAssociatedAccessPolicies`. |

Response (`DisassociateAccessPolicyResponse`):

(no members)

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception)

### `DisassociateIdentityProviderConfig`

- Disassociates an identity provider configuration from a cluster.<br>If you disassociate an identity provider from your cluster, users included in the provider can no longer access the cluster. However, you can still access the cluster with IAM principals.
- HTTP: `POST /clusters/{clusterName}/identity-provider-configs/disassociate` (success 200)
- CLI: `aws eks disassociate-identity-provider-config`
- boto3: `disassociate_identity_provider_config` (client `eks`)
- IAM actions: `eks:DisassociateIdentityProviderConfig`

Request (`DisassociateIdentityProviderConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | uri | yes |  | The name of your cluster. |
| `identityProviderConfig` | [IdentityProviderConfig](shapes-1.md#identityproviderconfig) | body | yes |  | An object representing an identity provider configuration. |
| `clientRequestToken` | string | body | no |  | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`DisassociateIdentityProviderConfigResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `update` | [Update](shapes-2.md#update) | body |  |  |

Errors: [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `ListAccessEntries`

- Lists the access entries for your cluster.
- HTTP: `GET /clusters/{clusterName}/access-entries` (success 200)
- CLI: `aws eks list-access-entries`
- boto3: `list_access_entries` (client `eks`)
- IAM actions: `eks:ListAccessEntries`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `accessEntries`, pageSize `maxResults`

Request (`ListAccessEntriesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | uri | yes |  | The name of your cluster. |
| `associatedPolicyArn` | string | query `associatedPolicyArn` | no |  | The ARN of an `AccessPolicy`. When you specify an access policy ARN, only the access entries associated to that access policy are returned. For a list of available policy ARNs, use `ListAccessPolicies`. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results, returned in paginated output. You receive `maxResults` in a single page, along with a `nextToken` response element. You can see the remaining results of the initial request by sending another request with the returned `nextToken` value. This value can be between 1 and 100. If you don't use this parameter, 100 results and a `nextToken` value, if applicable, are returned. |
| `nextToken` | string | query `nextToken` | no |  | The `nextToken` value returned from a previous paginated request, where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. This value is null when there are no more results to return.<br>Note:<br>This token should be treated as an opaque identifier that is used only to retrieve the next items in a list and not for other programmatic purposes. |

Response (`ListAccessEntriesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `accessEntries` | list<string> | body |  | The list of access entries that exist for the cluster. |
| `nextToken` | string | body |  | The `nextToken` value returned from a previous paginated request, where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. This value is null when there are no more results to return.<br>Note:<br>This token should be treated as an opaque identifier that is used only to retrieve the next items in a list and not for other programmatic purposes. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception)

### `ListAccessPolicies`

- Lists the available access policies.
- HTTP: `GET /access-policies` (success 200)
- CLI: `aws eks list-access-policies`
- boto3: `list_access_policies` (client `eks`)
- IAM actions: `eks:ListAccessPolicies`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `accessPolicies`, pageSize `maxResults`

Request (`ListAccessPoliciesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results, returned in paginated output. You receive `maxResults` in a single page, along with a `nextToken` response element. You can see the remaining results of the initial request by sending another request with the returned `nextToken` value. This value can be between 1 and 100. If you don't use this parameter, 100 results and a `nextToken` value, if applicable, are returned. |
| `nextToken` | string | query `nextToken` | no |  | The `nextToken` value returned from a previous paginated request, where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. This value is null when there are no more results to return.<br>Note:<br>This token should be treated as an opaque identifier that is used only to retrieve the next items in a list and not for other programmatic purposes. |

Response (`ListAccessPoliciesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `accessPolicies` | list<[AccessPolicy](shapes-1.md#accesspolicy)> | body |  | The list of available access policies. You can't view the contents of an access policy using the API. To view the contents, see [Access policy permissions](https://docs.aws.amazon.com/eks/latest/userguide/access-policies.html#access-policy-permissions) in the Amazon EKS User Guide. |
| `nextToken` | string | body |  | The `nextToken` value returned from a previous paginated request, where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. This value is null when there are no more results to return.<br>Note:<br>This token should be treated as an opaque identifier that is used only to retrieve the next items in a list and not for other programmatic purposes. |

Errors: [`ServerException`](shapes-2.md#serverexception)

### `ListAddons`

- Lists the installed add-ons.
- HTTP: `GET /clusters/{clusterName}/addons` (success 200)
- CLI: `aws eks list-addons`
- boto3: `list_addons` (client `eks`)
- IAM actions: `eks:ListAddons`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `addons`, pageSize `maxResults`

Request (`ListAddonsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | uri | yes | length 1..100; pattern `^[0-9A-Za-z][A-Za-z0-9\-_]*$` | The name of your cluster. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results, returned in paginated output. You receive `maxResults` in a single page, along with a `nextToken` response element. You can see the remaining results of the initial request by sending another request with the returned `nextToken` value. This value can be between 1 and 100. If you don't use this parameter, 100 results and a `nextToken` value, if applicable, are returned. |
| `nextToken` | string | query `nextToken` | no |  | The `nextToken` value returned from a previous paginated request, where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. This value is null when there are no more results to return.<br>Note:<br>This token should be treated as an opaque identifier that is used only to retrieve the next items in a list and not for other programmatic purposes. |

Response (`ListAddonsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `addons` | list<string> | body |  | A list of installed add-ons. |
| `nextToken` | string | body |  | The `nextToken` value to include in a future `ListAddons` request. When the results of a `ListAddons` request exceed `maxResults`, you can use this value to retrieve the next page of results. This value is `null` when there are no more results to return.<br>Note:<br>This token should be treated as an opaque identifier that is used only to retrieve the next items in a list and not for other programmatic purposes. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception)

### `ListAssociatedAccessPolicies`

- Lists the access policies associated with an access entry.
- HTTP: `GET /clusters/{clusterName}/access-entries/{principalArn}/access-policies` (success 200)
- CLI: `aws eks list-associated-access-policies`
- boto3: `list_associated_access_policies` (client `eks`)
- IAM actions: `eks:ListAssociatedAccessPolicies`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `associatedAccessPolicies`, pageSize `maxResults`

Request (`ListAssociatedAccessPoliciesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | uri | yes |  | The name of your cluster. |
| `principalArn` | string | uri | yes |  | The ARN of the IAM principal for the `AccessEntry`. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results, returned in paginated output. You receive `maxResults` in a single page, along with a `nextToken` response element. You can see the remaining results of the initial request by sending another request with the returned `nextToken` value. This value can be between 1 and 100. If you don't use this parameter, 100 results and a `nextToken` value, if applicable, are returned. |
| `nextToken` | string | query `nextToken` | no |  | The `nextToken` value returned from a previous paginated request, where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. This value is null when there are no more results to return.<br>Note:<br>This token should be treated as an opaque identifier that is used only to retrieve the next items in a list and not for other programmatic purposes. |

Response (`ListAssociatedAccessPoliciesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `clusterName` | string | body |  | The name of your cluster. |
| `principalArn` | string | body |  | The ARN of the IAM principal for the `AccessEntry`. |
| `nextToken` | string | body |  | The `nextToken` value returned from a previous paginated request, where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. This value is null when there are no more results to return.<br>Note:<br>This token should be treated as an opaque identifier that is used only to retrieve the next items in a list and not for other programmatic purposes. |
| `associatedAccessPolicies` | list<[AssociatedAccessPolicy](shapes-1.md#associatedaccesspolicy)> | body |  | The list of access policies associated with the access entry. |

Errors: [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception)

### `ListCapabilities`

- Lists all managed capabilities in your Amazon EKS cluster. You can use this operation to get an overview of all capabilities and their current status.
- HTTP: `GET /clusters/{clusterName}/capabilities` (success 200)
- CLI: `aws eks list-capabilities`
- boto3: `list_capabilities` (client `eks`)
- IAM actions: `eks:ListCapabilities`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `capabilities`, pageSize `maxResults`

Request (`ListCapabilitiesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | uri | yes |  | The name of the Amazon EKS cluster for which you want to list capabilities. |
| `nextToken` | string | query `nextToken` | no |  | The `nextToken` value returned from a previous paginated request, where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. This value is null when there are no more results to return. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. If you don't specify a value, the default is 100 results. |

Response (`ListCapabilitiesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `capabilities` | list<[CapabilitySummary](shapes-1.md#capabilitysummary)> | body |  | A list of capability summary objects, each containing basic information about a capability including its name, ARN, type, status, version, and timestamps. |
| `nextToken` | string | body |  | The `nextToken` value to include in a future `ListCapabilities` request. When the results of a `ListCapabilities` request exceed `maxResults`, you can use this value to retrieve the next page of results. This value is null when there are no more results to return. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServerException`](shapes-2.md#serverexception)

### `ListCertificateAuthorities`

- Lists the certificate authorities (CAs) for your cluster. A cluster has at most two certificate authorities: the outgoing CA that's currently signing and, during a rotation, one successor CA.
- HTTP: `GET /clusters/{clusterName}/certificate-authorities` (success 200)
- CLI: `aws eks list-certificate-authorities`
- boto3: `list_certificate_authorities` (client `eks`)
- IAM actions: `eks:ListCertificateAuthorities`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `certificateAuthorities`, pageSize `maxResults`

Request (`ListCertificateAuthoritiesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | uri | yes |  | The name of your cluster. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. If you don't specify a value, the default is 100 results. |
| `nextToken` | string | query `nextToken` | no |  | The `nextToken` value returned from a previous paginated request, where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. This value is null when there are no more results to return.<br>Note:<br>This token should be treated as an opaque identifier that is used only to retrieve the next items in a list and not for other programmatic purposes. |

Response (`ListCertificateAuthoritiesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `certificateAuthorities` | list<[CertificateAuthoritySummary](shapes-1.md#certificateauthoritysummary)> | body |  | A list of certificate authority summary objects, each containing basic information about a certificate authority, including its ID, signing status, and distribution status. |
| `nextToken` | string | body |  | The `nextToken` value to include in a future `ListCertificateAuthorities` request. When the results of a `ListCertificateAuthorities` request exceed `maxResults`, you can use this value to retrieve the next page of results. This value is null when there are no more results to return.<br>Note:<br>This token should be treated as an opaque identifier that is used only to retrieve the next items in a list and not for other programmatic purposes. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `ListClusters`

- Lists the Amazon EKS clusters in your Amazon Web Services account in the specified Amazon Web Services Region.
- HTTP: `GET /clusters` (success 200)
- CLI: `aws eks list-clusters`
- boto3: `list_clusters` (client `eks`)
- IAM actions: `eks:ListClusters`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `clusters`, pageSize `maxResults`

Request (`ListClustersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results, returned in paginated output. You receive `maxResults` in a single page, along with a `nextToken` response element. You can see the remaining results of the initial request by sending another request with the returned `nextToken` value. This value can be between 1 and 100. If you don't use this parameter, 100 results and a `nextToken` value, if applicable, are returned. |
| `nextToken` | string | query `nextToken` | no |  | The `nextToken` value returned from a previous paginated request, where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. This value is null when there are no more results to return.<br>Note:<br>This token should be treated as an opaque identifier that is used only to retrieve the next items in a list and not for other programmatic purposes. |
| `include` | list<string> | query `include` | no |  | Indicates whether external clusters are included in the returned list. Use '`all`' to return [https://docs.aws.amazon.com/eks/latest/userguide/eks-connector.html](https://docs.aws.amazon.com/eks/latest/userguide/eks-connector.html)connected clusters, or blank to return only Amazon EKS clusters. '`all`' must be in lowercase otherwise an error occurs. |

Response (`ListClustersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `clusters` | list<string> | body |  | A list of all of the clusters for your account in the specified Amazon Web Services Region . |
| `nextToken` | string | body |  | The `nextToken` value returned from a previous paginated request, where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. This value is null when there are no more results to return.<br>Note:<br>This token should be treated as an opaque identifier that is used only to retrieve the next items in a list and not for other programmatic purposes. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServerException`](shapes-2.md#serverexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

Example from the model (`smithy.api#examples` of `ListClusters`, lines 10658-10667 of the model file, verbatim): To list your available clusters

```json
          {
            "title": "To list your available clusters",
            "documentation": "This example command lists all of your available clusters in your default region.",
            "output": {
              "clusters": [
                "devel",
                "prod"
              ]
            }
          }
```

### `ListEksAnywhereSubscriptions`

- Displays the full description of the subscription.
- HTTP: `GET /eks-anywhere-subscriptions` (success 200)
- CLI: `aws eks list-eks-anywhere-subscriptions`
- boto3: `list_eks_anywhere_subscriptions` (client `eks`)
- IAM actions: `eks:ListEksAnywhereSubscriptions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `subscriptions`, pageSize `maxResults`

Request (`ListEksAnywhereSubscriptionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of cluster results returned by ListEksAnywhereSubscriptions in paginated output. When you use this parameter, ListEksAnywhereSubscriptions returns only maxResults results in a single page along with a nextToken response element. You can see the remaining results of the initial request by sending another ListEksAnywhereSubscriptions request with the returned nextToken value. This value can be between 1 and 100. If you don't use this parameter, ListEksAnywhereSubscriptions returns up to 10 results and a nextToken value if applicable. |
| `nextToken` | string | query `nextToken` | no |  | The `nextToken` value returned from a previous paginated `ListEksAnywhereSubscriptions` request where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. |
| `includeStatus` | list<[EksAnywhereSubscriptionStatus](shapes-1.md#eksanywheresubscriptionstatus)> | query `includeStatus` | no |  | An array of subscription statuses to filter on. |

Response (`ListEksAnywhereSubscriptionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `subscriptions` | list<[EksAnywhereSubscription](shapes-1.md#eksanywheresubscription)> | body |  | A list of all subscription objects in the region, filtered by includeStatus and paginated by nextToken and maxResults. |
| `nextToken` | string | body |  | The nextToken value to include in a future ListEksAnywhereSubscriptions request. When the results of a ListEksAnywhereSubscriptions request exceed maxResults, you can use this value to retrieve the next page of results. This value is null when there are no more results to return. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServerException`](shapes-2.md#serverexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `ListFargateProfiles`

- Lists the Fargate profiles associated with the specified cluster in your Amazon Web Services account in the specified Amazon Web Services Region.
- HTTP: `GET /clusters/{clusterName}/fargate-profiles` (success 200)
- CLI: `aws eks list-fargate-profiles`
- boto3: `list_fargate_profiles` (client `eks`)
- IAM actions: `eks:ListFargateProfiles`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `fargateProfileNames`, pageSize `maxResults`

Request (`ListFargateProfilesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | uri | yes |  | The name of your cluster. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results, returned in paginated output. You receive `maxResults` in a single page, along with a `nextToken` response element. You can see the remaining results of the initial request by sending another request with the returned `nextToken` value. This value can be between 1 and 100. If you don't use this parameter, 100 results and a `nextToken` value, if applicable, are returned. |
| `nextToken` | string | query `nextToken` | no |  | The `nextToken` value returned from a previous paginated request, where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. This value is null when there are no more results to return.<br>Note:<br>This token should be treated as an opaque identifier that is used only to retrieve the next items in a list and not for other programmatic purposes. |

Response (`ListFargateProfilesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `fargateProfileNames` | list<string> | body |  | A list of all of the Fargate profiles associated with the specified cluster. |
| `nextToken` | string | body |  | The `nextToken` value returned from a previous paginated request, where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. This value is null when there are no more results to return.<br>Note:<br>This token should be treated as an opaque identifier that is used only to retrieve the next items in a list and not for other programmatic purposes. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception)

### `ListIdentityProviderConfigs`

- Lists the identity provider configurations for your cluster.
- HTTP: `GET /clusters/{clusterName}/identity-provider-configs` (success 200)
- CLI: `aws eks list-identity-provider-configs`
- boto3: `list_identity_provider_configs` (client `eks`)
- IAM actions: `eks:ListIdentityProviderConfigs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `identityProviderConfigs`, pageSize `maxResults`

Request (`ListIdentityProviderConfigsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | uri | yes |  | The name of your cluster. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results, returned in paginated output. You receive `maxResults` in a single page, along with a `nextToken` response element. You can see the remaining results of the initial request by sending another request with the returned `nextToken` value. This value can be between 1 and 100. If you don't use this parameter, 100 results and a `nextToken` value, if applicable, are returned. |
| `nextToken` | string | query `nextToken` | no |  | The `nextToken` value returned from a previous paginated request, where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. This value is null when there are no more results to return.<br>Note:<br>This token should be treated as an opaque identifier that is used only to retrieve the next items in a list and not for other programmatic purposes. |

Response (`ListIdentityProviderConfigsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `identityProviderConfigs` | list<[IdentityProviderConfig](shapes-1.md#identityproviderconfig)> | body |  | The identity provider configurations for the cluster. |
| `nextToken` | string | body |  | The `nextToken` value to include in a future `ListIdentityProviderConfigsResponse` request. When the results of a `ListIdentityProviderConfigsResponse` request exceed `maxResults`, you can use this value to retrieve the next page of results. This value is `null` when there are no more results to return.<br>Note:<br>This token should be treated as an opaque identifier that is used only to retrieve the next items in a list and not for other programmatic purposes. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

### `ListInsights`

- Returns a list of all insights checked for against the specified cluster. You can filter which insights are returned by category, associated Kubernetes version, and status. The default filter lists all categories and every status.<br>The following lists the available categories:<br>- `UPGRADE_READINESS`: Amazon EKS identifies issues that could impact your ability to upgrade to new versions of Kubernetes. These are called upgrade insights.<br>- `MISCONFIGURATION`: Amazon EKS identifies misconfiguration in your EKS Hybrid Nodes setup that could impair functionality of your cluster or workloads. These are called configuration insights.<br>- `CA_ROTATION`: Amazon EKS identifies issues that could impact your ability to complete a cluster certificate authority (CA) rotation. These are called CA rotation insights.
- HTTP: `POST /clusters/{clusterName}/insights` (success 200)
- CLI: `aws eks list-insights`
- boto3: `list_insights` (client `eks`)
- IAM actions: `eks:ListInsights`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `insights`, pageSize `maxResults`

Request (`ListInsightsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | uri | yes |  | The name of the Amazon EKS cluster associated with the insights. |
| `filter` | [InsightsFilter](shapes-1.md#insightsfilter) | body | no |  | The criteria to filter your list of insights for your cluster. You can filter which insights are returned by category, associated Kubernetes version, and status. |
| `maxResults` | integer | body | no | range 1..100 | The maximum number of identity provider configurations returned by `ListInsights` in paginated output. When you use this parameter, `ListInsights` returns only `maxResults` results in a single page along with a `nextToken` response element. You can see the remaining results of the initial request by sending another `ListInsights` request with the returned `nextToken` value. This value can be between 1 and 100. If you don't use this parameter, `ListInsights` returns up to 100 results and a `nextToken` value, if applicable. |
| `nextToken` | string | body | no |  | The `nextToken` value returned from a previous paginated `ListInsights` request. When the results of a `ListInsights` request exceed `maxResults`, you can use this value to retrieve the next page of results. This value is `null` when there are no more results to return. |

Response (`ListInsightsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `insights` | list<[InsightSummary](shapes-1.md#insightsummary)> | body |  | The returned list of insights. |
| `nextToken` | string | body |  | The `nextToken` value to include in a future `ListInsights` request. When the results of a `ListInsights` request exceed `maxResults`, you can use this value to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception)

### `ListNodegroups`

- Lists the managed node groups associated with the specified cluster in your Amazon Web Services account in the specified Amazon Web Services Region. Self-managed node groups aren't listed.
- HTTP: `GET /clusters/{clusterName}/node-groups` (success 200)
- CLI: `aws eks list-nodegroups`
- boto3: `list_nodegroups` (client `eks`)
- IAM actions: `eks:ListNodegroups`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `nodegroups`, pageSize `maxResults`

Request (`ListNodegroupsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clusterName` | string | uri | yes |  | The name of your cluster. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results, returned in paginated output. You receive `maxResults` in a single page, along with a `nextToken` response element. You can see the remaining results of the initial request by sending another request with the returned `nextToken` value. This value can be between 1 and 100. If you don't use this parameter, 100 results and a `nextToken` value, if applicable, are returned. |
| `nextToken` | string | query `nextToken` | no |  | The `nextToken` value returned from a previous paginated request, where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. This value is null when there are no more results to return.<br>Note:<br>This token should be treated as an opaque identifier that is used only to retrieve the next items in a list and not for other programmatic purposes. |

Response (`ListNodegroupsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nodegroups` | list<string> | body |  | A list of all of the node groups associated with the specified cluster. |
| `nextToken` | string | body |  | The `nextToken` value returned from a previous paginated request, where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value. This value is null when there are no more results to return.<br>Note:<br>This token should be treated as an opaque identifier that is used only to retrieve the next items in a list and not for other programmatic purposes. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServerException`](shapes-2.md#serverexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/eks/service/2017-11-01/eks-2017-11-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: input members of the operation `DescribeClusterVersions`: `status` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "status has been replaced by versionStatus", since "2025-02-15").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_eks.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/eks/2017-11-01/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 1 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/eks/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
