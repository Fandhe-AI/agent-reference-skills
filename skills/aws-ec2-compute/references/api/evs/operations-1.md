---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/evs/service/2023-07-27/evs-2023-07-27.json
---

# Amazon Elastic VMware Service operations (evs)

## Signature / Usage

Operations of `evs` (sdkId `evs`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AssociateEipToVlan`, built from the `awsJson1_0` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AmazonElasticVMwareService.AssociateEipToVlan
```

## Options / Props

### `AssociateEipToVlan`

- Associates an Elastic IP address with a public HCX VLAN. This operation is only allowed for public HCX VLANs at this time.
- HTTP: `POST /` with `X-Amz-Target: AmazonElasticVMwareService.AssociateEipToVlan`
- CLI: `aws evs associate-eip-to-vlan`
- boto3: `associate_eip_to_vlan` (client `evs`)
- IAM actions: `evs:AssociateEipToVlan`
- Idempotent

Request (`AssociateEipToVlanRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientToken` | string | no | length 1..100; pattern `^[!-~]+$` | Note:<br>This parameter is not used in Amazon EVS currently. If you supply input for this parameter, it will have no effect.<br>A unique, case-sensitive identifier that you provide to ensure the idempotency of the environment creation request. If you do not specify a client token, a randomly generated token is used for the request to ensure idempotency. |
| `environmentId` | string | yes | pattern `^(env-[a-zA-Z0-9]{10})$` | A unique ID for the environment containing the VLAN that the Elastic IP address associates with. |
| `vlanName` | string | yes | length 1..200 | The name of the VLAN. `hcx` is the only accepted VLAN name at this time. |
| `allocationId` | string | yes | length 9..26; pattern `^eipalloc-[a-zA-Z0-9_-]+$` | The Elastic IP address allocation ID. |

Response (`AssociateEipToVlanResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `vlan` | [Vlan](shapes-1.md#vlan) |  |  |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateEntitlement`

- Creates a Windows Server License entitlement for virtual machines in an Amazon EVS environment using the provided vCenter Server connector. This is an asynchronous operation. Amazon EVS validates the specified virtual machines before starting usage tracking.
- HTTP: `POST /` with `X-Amz-Target: AmazonElasticVMwareService.CreateEntitlement`
- CLI: `aws evs create-entitlement`
- boto3: `create_entitlement` (client `evs`)
- IAM actions: `evs:CreateEntitlement`
- Idempotent

Request (`CreateEntitlementRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientToken` | string | no | length 1..100; pattern `^[!-~]+$` | Note:<br>This parameter is not used in Amazon EVS currently. If you supply input for this parameter, it will have no effect.<br>A unique, case-sensitive identifier that you provide to ensure the idempotency of the entitlement creation request. If you do not specify a client token, a randomly generated token is used for the request to ensure idempotency. |
| `environmentId` | string | yes | pattern `^(env-[a-zA-Z0-9]{10})$` | A unique ID for the environment to create the entitlement in. |
| `connectorId` | string | yes | pattern `^(cnctr-[a-zA-Z0-9]{10})$` | A unique ID for the connector associated with the entitlement. |
| `entitlementType` | [EntitlementType](shapes-1.md#entitlementtype) | yes |  | The type of entitlement to create. |
| `vmIds` | list<string> | yes | length 1..100 | The list of VMware vSphere virtual machine managed object IDs to create entitlements for. |

Response (`CreateEntitlementResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `entitlements` | list<[VmEntitlement](shapes-1.md#vmentitlement)> |  | A list of the created entitlements. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateEnvironment`

- Creates an Amazon EVS environment that runs VCF software, such as SDDC Manager, NSX Manager, and vCenter Server.<br>Note:<br>When you specify `SELF_DEPLOYED` for `vcfVersion`, Amazon EVS provisions only the VLAN subnets; no hosts are added and no VCF installation is performed. After the environment is created, you can add hosts with `CreateEnvironmentHost` and install VCF yourself. The `licenseInfo`, `hosts`, `vcfHostnames`, `siteId`, and `connectivityInfo` parameters are not supported in this mode.<br>When you specify any other VCF version, Amazon EVS installs and configures VCF for you. For more information, see [Self-deployed mode](https://docs.aws.amazon.com/evs/latest/userguide/getting-started-self-deployed.html) in the Amazon EVS User Guide.<br>Important:<br>When Amazon EVS installs VCF, the default ESX version for the selected VCF version will be used. After a host is added with a specific ESX version, it can only be upgraded using vCenter Lifecycle Manager.<br>Note:<br>You cannot use the `dedicatedHostId` and `placementGroupId` parameters together in the same `CreateEnvironment` action. This results in a `ValidationException` response.
- HTTP: `POST /` with `X-Amz-Target: AmazonElasticVMwareService.CreateEnvironment`
- CLI: `aws evs create-environment`
- boto3: `create_environment` (client `evs`)
- IAM actions: `evs:CreateEnvironment`, `evs:TagResource`
- Idempotent

Request (`CreateEnvironmentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientToken` | string | no | length 1..100; pattern `^[!-~]+$` | Note:<br>This parameter is not used in Amazon EVS currently. If you supply input for this parameter, it will have no effect.<br>A unique, case-sensitive identifier that you provide to ensure the idempotency of the environment creation request. If you do not specify a client token, a randomly generated token is used for the request to ensure idempotency. |
| `environmentName` | string | no | length 1..100; pattern `^[a-zA-Z0-9_-]+$` | The name to give to your environment. The name can contain only alphanumeric characters (case-sensitive), hyphens, and underscores. It must start with an alphanumeric character, and can't be longer than 100 characters. The name must be unique within the Amazon Web Services Region and Amazon Web Services account that you're creating the environment in. |
| `kmsKeyId` | string | no |  | A unique ID for the customer-managed KMS key that is used to encrypt the VCF credential pairs for SDDC Manager, NSX Manager, and vCenter appliances. These credentials are stored in Amazon Web Services Secrets Manager. |
| `tags` | map<string, string> | no | length 1..200 | Metadata that assists with categorization and organization. Each tag consists of a key and an optional value. You define both. Tags don't propagate to any other cluster or Amazon Web Services resources. |
| `serviceAccessSecurityGroups` | [ServiceAccessSecurityGroups](shapes-1.md#serviceaccesssecuritygroups) | no |  | The security group that controls communication between the Amazon EVS control plane and VPC. The default security group is used if a custom security group isn't specified.<br>The security group should allow access to the following.<br>- TCP/UDP access to the DNS servers<br>- HTTPS/SSH access to the host management VLAN subnet<br>- HTTPS/SSH access to the Management VM VLAN subnet<br>You should avoid modifying the security group rules after deployment, as this can break the persistent connection between the Amazon EVS control plane and VPC. This can cause future environment actions like adding or removing hosts to fail. |
| `vpcId` | string | yes | length 12..21; pattern `^vpc-[a-f0-9]{8}([a-f0-9]{9})?$` | A unique ID for the VPC that the environment is deployed inside.<br>Amazon EVS requires that all VPC subnets exist in a single Availability Zone in a Region where the service is available.<br>The VPC that you specify must have a valid DHCP option set with domain name, at least two DNS servers, and an NTP server. These settings are used to configure your VCF appliances and hosts. The VPC cannot be used with any other deployed Amazon EVS environment. Amazon EVS does not provide multi-VPC support for environments at this time.<br>Amazon EVS does not support the following Amazon Web Services networking options for NSX overlay connectivity: cross-Region VPC peering, Amazon S3 gateway endpoints, or Amazon Web Services Direct Connect virtual private gateway associations.<br>Note:<br>Ensure that you specify a VPC that is adequately sized to accommodate the Amazon EVS subnets. |
| `serviceAccessSubnetId` | string | yes | length 15..24; pattern `^subnet-[a-f0-9]{8}([a-f0-9]{9})?$` | The subnet that is used to establish connectivity between the Amazon EVS control plane and VPC. The Amazon EVS control plane uses this subnet to interface with your environment. This includes validating DNS records and enabling Amazon EVS Connectors. |
| `vcfVersion` | [VcfVersion](shapes-1.md#vcfversion) | yes |  | The VCF version to use for the environment.<br>- `SELF_DEPLOYED`: You install VCF yourself. The `licenseInfo`, `hosts`, `vcfHostnames`, `siteId`, and `connectivityInfo` parameters are not supported.<br>- Any other valid value: Amazon EVS installs and configures VCF for you in the version you specify. |
| `termsAccepted` | boolean | yes |  | Confirmation that the customer has purchased and will continue to maintain the required number of VCF software licenses to cover all physical processor cores in the Amazon EVS environment. Information about your VCF software in Amazon EVS will be shared with Broadcom to verify license compliance. Amazon EVS does not validate license keys. To validate license keys, visit the Broadcom support portal. |
| `initialVlans` | [InitialVlans](shapes-1.md#initialvlans) | yes |  | The initial VLAN subnets for the Amazon EVS environment.<br>Note:<br>For each Amazon EVS VLAN subnet, you must specify a non-overlapping CIDR block. Amazon EVS VLAN subnets have a minimum CIDR block size of /28 and a maximum size of /24. |
| `connectivityInfo` | [ConnectivityInfo](shapes-1.md#connectivityinfo) | no |  | The connectivity configuration for the environment. Amazon EVS requires that you specify two route server peer IDs. During environment creation, the route server endpoints peer with the NSX edges over the NSX uplink subnet, providing BGP-based dynamic routing for overlay networks.<br>Note:<br>Not supported when `vcfVersion` is `SELF_DEPLOYED`. |
| `licenseInfo` | list<[LicenseInfo](shapes-1.md#licenseinfo)> | no | length 1..1 | The license information that Amazon EVS requires to create an environment. Amazon EVS requires two license keys: a VCF solution key and a vSAN license key. The VCF solution key must meet minimum core requirements, and the vSAN license key must meet minimum capacity requirements for your selected instance type.<br>For information about minimum license requirements, see [the VCF subscriptions section](https://docs.aws.amazon.com/evs/latest/userguide/vcf-license-mgmt.html) in the Amazon EVS User Guide.<br>VCF licenses can be used for only one Amazon EVS environment. Amazon EVS does not support reuse of VCF licenses for multiple environments.<br>VCF license information can be retrieved from the Broadcom portal.<br>Note:<br>Not supported when `vcfVersion` is `SELF_DEPLOYED`. |
| `hosts` | list<[HostInfoForCreate](shapes-1.md#hostinfoforcreate)> | no | length 4..4 | The ESX hosts to add to the environment. For each host, provide the desired hostname, EC2 SSH keypair name, and EC2 instance type. Optionally, provide a partition or cluster placement group, or use Amazon EC2 Dedicated Hosts.<br>Note:<br>Not supported when `vcfVersion` is `SELF_DEPLOYED`. In that case, you can add hosts using `CreateEnvironmentHost` after the environment is created. |
| `vcfHostnames` | [VcfHostnames](shapes-1.md#vcfhostnames) | no |  | The DNS hostnames for the virtual machines that host the VCF management appliances. Provide hostnames for vCenter, NSX Manager, SDDC Manager, and Cloud Builder.<br>Note:<br>Not supported when `vcfVersion` is `SELF_DEPLOYED`. |
| `siteId` | string | no |  | The Broadcom Site ID that is allocated to you as part of your electronic software delivery. This ID allows customer access to the Broadcom portal, and is provided to you by Broadcom at the close of your software contract or contract renewal. Amazon EVS uses the Broadcom Site ID that you provide to meet Broadcom VCF license usage reporting requirements for Amazon EVS.<br>Note:<br>Not supported when `vcfVersion` is `SELF_DEPLOYED`. |

Response (`CreateEnvironmentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `environment` | [Environment](shapes-1.md#environment) |  | A description of the created environment. |

Errors: [`ValidationException`](shapes-1.md#validationexception)

### `CreateEnvironmentConnector`

- Creates a connector for an Amazon EVS environment. A connector allows the Amazon EVS control plane to interface with VCF appliances using a fully qualified domain name.<br>You can create only one connector of each type per environment. For environments where Amazon EVS installs VCF, the `SDDC_MANAGER` connector is created automatically.<br>Note:<br>Amazon EVS requires an active connector to SDDC Manager or VCF Operations Manager to monitor environment health and license compliance.
- HTTP: `POST /` with `X-Amz-Target: AmazonElasticVMwareService.CreateEnvironmentConnector`
- CLI: `aws evs create-environment-connector`
- boto3: `create_environment_connector` (client `evs`)
- IAM actions: `evs:CreateEnvironmentConnector`
- Idempotent

Request (`CreateEnvironmentConnectorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientToken` | string | no | length 1..100; pattern `^[!-~]+$` | Note:<br>This parameter is not used in Amazon EVS currently. If you supply input for this parameter, it will have no effect.<br>A unique, case-sensitive identifier that you provide to ensure the idempotency of the connector creation request. If you do not specify a client token, a randomly generated token is used for the request to ensure idempotency. |
| `environmentId` | string | yes | pattern `^(env-[a-zA-Z0-9]{10})$` | A unique ID for the environment to create the connector in. |
| `type` | [ConnectorType](shapes-1.md#connectortype) | yes |  | The type of connector to create.<br>- `OPERATIONS_MANAGER`: Connector to an Operations Manager appliance. Required for VCF 9x environments.<br>- `SDDC_MANAGER`: Connector to an SDDC Manager appliance. Required for VCF 5.x environments.<br>- `VCENTER`: Connector to a vCenter Server appliance. Required for features that depend on vCenter, such as Windows Server license-included. |
| `applianceFqdn` | string | yes | length 1..253; pattern `^[a-zA-Z0-9]([a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?(\.[a-zA-Z0-9]([a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?)*$` | The fully qualified domain name (FQDN) of the VCF appliance that the connector targets. |
| `secretIdentifier` | string | yes | length 1..2048; pattern `^(arn:aws:secretsmanager:[a-z0-9-]+:[0-9]{12}:secret:[a-zA-Z0-9/_+=.@!-]+\|[a-zA-Z0-9/_+=.@!-]+)$` | The ARN or name of the Amazon Web Services Secrets Manager secret that stores the credentials for the VCF appliance. `SDDC_MANAGER` requires an `apiKey` field; `OPERATIONS_MANAGER` and `VCENTER` require `username` and `password` fields.<br>Important:<br>Do not use credentials with Administrator privileges. We recommend using a service account with read-only permissions. |

Response (`CreateEnvironmentConnectorResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `connector` | [Connector](shapes-1.md#connector) |  | A description of the created connector. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateEnvironmentHost`

- Creates an ESX host and adds it to an Amazon EVS environment.<br>This action can only be used after the Amazon EVS environment is deployed.<br>You can use the `dedicatedHostId` parameter to specify an Amazon EC2 Dedicated Host for ESX host creation.<br>You can use the `placementGroupId` parameter to specify a cluster or partition placement group to launch EC2 instances into.<br>Note:<br>If you don't specify an ESX version when adding hosts using `CreateEnvironmentHost` action, Amazon EVS automatically uses the default ESX version for your environment's VCF version. To find the available ESX versions for a particular VCF version, use the `GetVersions` action.<br>You cannot use the `dedicatedHostId` and `placementGroupId` parameters together in the same `CreateEnvironmentHost` action. This results in a `ValidationException` response.
- HTTP: `POST /` with `X-Amz-Target: AmazonElasticVMwareService.CreateEnvironmentHost`
- CLI: `aws evs create-environment-host`
- boto3: `create_environment_host` (client `evs`)
- IAM actions: `evs:CreateEnvironmentHost`
- Idempotent

Request (`CreateEnvironmentHostRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientToken` | string | no | length 1..100; pattern `^[!-~]+$` | Note:<br>This parameter is not used in Amazon EVS currently. If you supply input for this parameter, it will have no effect.<br>A unique, case-sensitive identifier that you provide to ensure the idempotency of the host creation request. If you do not specify a client token, a randomly generated token is used for the request to ensure idempotency. |
| `environmentId` | string | yes | pattern `^(env-[a-zA-Z0-9]{10})$` | A unique ID for the environment that the host is added to. |
| `host` | [HostInfoForCreate](shapes-1.md#hostinfoforcreate) | yes |  | The host that is created and added to the environment. |
| `esxVersion` | string | no | length ..128 | The ESX version to use for the host. |

Response (`CreateEnvironmentHostResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `environmentSummary` | [EnvironmentSummary](shapes-1.md#environmentsummary) |  | A summary of the environment that the host is created in. |
| `host` | [Host](shapes-1.md#host) |  | A description of the created host. |

Errors: [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteEntitlement`

- Deletes a Windows Server License entitlement for virtual machines in an Amazon EVS environment. Deleting an entitlement stops usage tracking for the specified virtual machines.
- HTTP: `POST /` with `X-Amz-Target: AmazonElasticVMwareService.DeleteEntitlement`
- CLI: `aws evs delete-entitlement`
- boto3: `delete_entitlement` (client `evs`)
- IAM actions: `evs:DeleteEntitlement`
- Idempotent

Request (`DeleteEntitlementRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientToken` | string | no | length 1..100; pattern `^[!-~]+$` | Note:<br>This parameter is not used in Amazon EVS currently. If you supply input for this parameter, it will have no effect.<br>A unique, case-sensitive identifier that you provide to ensure the idempotency of the entitlement deletion request. If you do not specify a client token, a randomly generated token is used for the request to ensure idempotency. |
| `environmentId` | string | yes | pattern `^(env-[a-zA-Z0-9]{10})$` | A unique ID for the environment that the entitlement belongs to. |
| `connectorId` | string | yes | pattern `^(cnctr-[a-zA-Z0-9]{10})$` | A unique ID for the connector associated with the entitlement. |
| `entitlementType` | [EntitlementType](shapes-1.md#entitlementtype) | yes |  | The type of entitlement to delete. |
| `vmIds` | list<string> | yes | length 1..100 | The list of VMware vSphere virtual machine managed object IDs to delete entitlements for. |

Response (`DeleteEntitlementResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `entitlements` | list<[VmEntitlement](shapes-1.md#vmentitlement)> |  | A list of the deleted entitlements. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteEnvironment`

- Deletes an Amazon EVS environment.<br>Amazon EVS environments will only be enabled for deletion once the hosts are deleted. You can delete hosts using the `DeleteEnvironmentHost` action.<br>Environment deletion also deletes the associated Amazon EVS VLAN subnets and Amazon Web Services Secrets Manager secrets that Amazon EVS created. Amazon Web Services resources that you create are not deleted. These resources may continue to incur costs.
- HTTP: `POST /` with `X-Amz-Target: AmazonElasticVMwareService.DeleteEnvironment`
- CLI: `aws evs delete-environment`
- boto3: `delete_environment` (client `evs`)
- IAM actions: `evs:DeleteEnvironment`
- Idempotent

Request (`DeleteEnvironmentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientToken` | string | no | length 1..100; pattern `^[!-~]+$` | Note:<br>This parameter is not used in Amazon EVS currently. If you supply input for this parameter, it will have no effect.<br>A unique, case-sensitive identifier that you provide to ensure the idempotency of the environment deletion request. If you do not specify a client token, a randomly generated token is used for the request to ensure idempotency. |
| `environmentId` | string | yes | pattern `^(env-[a-zA-Z0-9]{10})$` | A unique ID associated with the environment to be deleted. |

Response (`DeleteEnvironmentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `environment` | [Environment](shapes-1.md#environment) |  | A description of the deleted environment. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteEnvironmentConnector`

- Deletes a connector from an Amazon EVS environment.<br>Note:<br>Before deleting a connector, you must remove all entitlements that are associated with the same vCenter.
- HTTP: `POST /` with `X-Amz-Target: AmazonElasticVMwareService.DeleteEnvironmentConnector`
- CLI: `aws evs delete-environment-connector`
- boto3: `delete_environment_connector` (client `evs`)
- IAM actions: `evs:DeleteEnvironmentConnector`
- Idempotent

Request (`DeleteEnvironmentConnectorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientToken` | string | no | length 1..100; pattern `^[!-~]+$` | Note:<br>This parameter is not used in Amazon EVS currently. If you supply input for this parameter, it will have no effect.<br>A unique, case-sensitive identifier that you provide to ensure the idempotency of the connector deletion request. If you do not specify a client token, a randomly generated token is used for the request to ensure idempotency. |
| `environmentId` | string | yes | pattern `^(env-[a-zA-Z0-9]{10})$` | A unique ID for the environment that the connector belongs to. |
| `connectorId` | string | yes | pattern `^(cnctr-[a-zA-Z0-9]{10})$` | A unique ID for the connector to be deleted. |

Response (`DeleteEnvironmentConnectorResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `connector` | [Connector](shapes-1.md#connector) |  | A description of the deleted connector. |
| `environmentSummary` | [EnvironmentSummary](shapes-1.md#environmentsummary) |  | A summary of the environment that the connector was deleted from. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteEnvironmentHost`

- Deletes a host from an Amazon EVS environment.<br>Note:<br>Before deleting a host, you must unassign and decommission the host from within the SDDC Manager user interface. Not doing so could impact the availability of your virtual machines or result in data loss.
- HTTP: `POST /` with `X-Amz-Target: AmazonElasticVMwareService.DeleteEnvironmentHost`
- CLI: `aws evs delete-environment-host`
- boto3: `delete_environment_host` (client `evs`)
- IAM actions: `evs:DeleteEnvironmentHost`
- Idempotent

Request (`DeleteEnvironmentHostRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientToken` | string | no | length 1..100; pattern `^[!-~]+$` | Note:<br>This parameter is not used in Amazon EVS currently. If you supply input for this parameter, it will have no effect.<br>A unique, case-sensitive identifier that you provide to ensure the idempotency of the host deletion request. If you do not specify a client token, a randomly generated token is used for the request to ensure idempotency. |
| `environmentId` | string | yes | pattern `^(env-[a-zA-Z0-9]{10})$` | A unique ID for the host's environment. |
| `hostName` | string | yes | pattern `^([a-zA-Z0-9\-]*)$` | The DNS hostname associated with the host to be deleted. |

Response (`DeleteEnvironmentHostResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `environmentSummary` | [EnvironmentSummary](shapes-1.md#environmentsummary) |  | A summary of the environment that the host was deleted from. |
| `host` | [Host](shapes-1.md#host) |  | A description of the deleted host. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DisassociateEipFromVlan`

- Disassociates an Elastic IP address from a public HCX VLAN. This operation is only allowed for public HCX VLANs at this time.
- HTTP: `POST /` with `X-Amz-Target: AmazonElasticVMwareService.DisassociateEipFromVlan`
- CLI: `aws evs disassociate-eip-from-vlan`
- boto3: `disassociate_eip_from_vlan` (client `evs`)
- IAM actions: `evs:DisassociateEipFromVlan`
- Idempotent

Request (`DisassociateEipFromVlanRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientToken` | string | no | length 1..100; pattern `^[!-~]+$` | Note:<br>This parameter is not used in Amazon EVS currently. If you supply input for this parameter, it will have no effect.<br>A unique, case-sensitive identifier that you provide to ensure the idempotency of the environment creation request. If you do not specify a client token, a randomly generated token is used for the request to ensure idempotency. |
| `environmentId` | string | yes | pattern `^(env-[a-zA-Z0-9]{10})$` | A unique ID for the environment containing the VLAN that the Elastic IP address disassociates from. |
| `vlanName` | string | yes | length 1..200 | The name of the VLAN. `hcx` is the only accepted VLAN name at this time. |
| `associationId` | string | yes | length 9..26; pattern `^eipassoc-[a-zA-Z0-9_-]+$` | A unique ID for the Elastic IP address association. |

Response (`DisassociateEipFromVlanResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `vlan` | [Vlan](shapes-1.md#vlan) |  |  |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetAccountSettings`

- Returns the configured EVS settings for your Amazon Web Services account in the specified Amazon Web Services Region. If no settings have been set, an empty list is returned.
- HTTP: `POST /` with `X-Amz-Target: AmazonElasticVMwareService.GetAccountSettings`
- CLI: `aws evs get-account-settings`
- boto3: `get_account_settings` (client `evs`)
- IAM actions: `evs:GetAccountSettings`
- Read-only

Request (`GetAccountSettingsRequest`):

(no members)

Response (`GetAccountSettingsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `settings` | list<[AccountSetting](shapes-1.md#accountsetting)> | length 0..100 | A list of regional account-level EVS settings for the account. EVS settings that have never been explicitly set are omitted from the response. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetDepotUrl`

- Returns a URL and authentication token for accessing the Amazon EVS Custom Addon depot. Configure the depot URL as a download source in vSphere Lifecycle Manager (vLCM) to sync and install the Amazon EVS Custom Addon.<br>The depot URL remains active until you rotate the authentication token by calling this action with `rotate` set to `true`.
- HTTP: `POST /` with `X-Amz-Target: AmazonElasticVMwareService.GetDepotUrl`
- CLI: `aws evs get-depot-url`
- boto3: `get_depot_url` (client `evs`)
- IAM actions: `evs:GetDepotUrl`
- Read-only

Request (`GetDepotUrlRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `environmentId` | string | yes | pattern `^(env-[a-zA-Z0-9]{10})$` | The unique ID of the Amazon EVS environment to get the depot URL for. |
| `rotate` | boolean | no |  | Revokes the current authentication token and returns a new depot URL with a new token. Previously issued depot URLs will stop working within 5 minutes of rotation. |

Response (`GetDepotUrlResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `depotUrl` | string |  | The URL for accessing the Amazon EVS Custom Addon depot. This URL includes the authentication token as a path component. |
| `token` | string |  | The authentication token for depot access. This token is included in the depot URL and is used to authenticate requests. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetEnvironment`

- Returns a description of the specified environment.
- HTTP: `POST /` with `X-Amz-Target: AmazonElasticVMwareService.GetEnvironment`
- CLI: `aws evs get-environment`
- boto3: `get_environment` (client `evs`)
- IAM actions: `evs:GetEnvironment`
- Read-only

Request (`GetEnvironmentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `environmentId` | string | yes | pattern `^(env-[a-zA-Z0-9]{10})$` | A unique ID for the environment. |

Response (`GetEnvironmentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `environment` | [Environment](shapes-1.md#environment) |  | A description of the requested environment. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetVersions`

- Returns information about VCF versions, ESX versions and EC2 instance types provided by Amazon EVS. For each VCF version, the response also includes the default ESX version and provided EC2 instance types.
- HTTP: `POST /` with `X-Amz-Target: AmazonElasticVMwareService.GetVersions`
- CLI: `aws evs get-versions`
- boto3: `get_versions` (client `evs`)
- IAM actions: `evs:GetVersions`
- Read-only

Request (`GetVersionsRequest`):

(no members)

Response (`GetVersionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `vcfVersions` | list<[VcfVersionInfo](shapes-1.md#vcfversioninfo)> |  | A list of VCF versions with their availability status, default ESX version, and instance types. |
| `instanceTypeEsxVersions` | list<[InstanceTypeEsxVersionsInfo](shapes-1.md#instancetypeesxversionsinfo)> |  | A list of EC2 instance types and their available ESX versions. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ListEnvironmentConnectors`

- Lists the connectors within an environment. Returns the status of each connector and its applicable checks, among other connector details.
- HTTP: `POST /` with `X-Amz-Target: AmazonElasticVMwareService.ListEnvironmentConnectors`
- CLI: `aws evs list-environment-connectors`
- boto3: `list_environment_connectors` (client `evs`)
- IAM actions: `evs:ListEnvironmentConnectors`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `connectors`
- Read-only

Request (`ListEnvironmentConnectorsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no |  | A unique pagination token for each page. If `nextToken` is returned, there are more results available. Make the call again using the returned token with all other arguments unchanged to retrieve the next page. Each pagination token expires after 24 hours. Using an expired pagination token will return an HTTP 400 InvalidToken error. |
| `maxResults` | integer | no | range 1..100 | The maximum number of results to return. If you specify `MaxResults` in the request, the response includes information up to the limit specified. |
| `environmentId` | string | yes | pattern `^(env-[a-zA-Z0-9]{10})$` | A unique ID for the environment. |

Response (`ListEnvironmentConnectorsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string |  | A unique pagination token for next page results. Make the call again using this token to retrieve the next page. |
| `connectors` | list<[Connector](shapes-1.md#connector)> |  | A list of connectors in the environment. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListEnvironmentHosts`

- List the hosts within an environment.
- HTTP: `POST /` with `X-Amz-Target: AmazonElasticVMwareService.ListEnvironmentHosts`
- CLI: `aws evs list-environment-hosts`
- boto3: `list_environment_hosts` (client `evs`)
- IAM actions: `evs:ListEnvironmentHosts`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `environmentHosts`
- Read-only

Request (`ListEnvironmentHostsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no |  | A unique pagination token for each page. If `nextToken` is returned, there are more results available. Make the call again using the returned token with all other arguments unchanged to retrieve the next page. Each pagination token expires after 24 hours. Using an expired pagination token will return an HTTP 400 InvalidToken error. |
| `maxResults` | integer | no | range 1..100 | The maximum number of results to return. If you specify `MaxResults` in the request, the response includes information up to the limit specified. |
| `environmentId` | string | yes | pattern `^(env-[a-zA-Z0-9]{10})$` | A unique ID for the environment. |

Response (`ListEnvironmentHostsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string |  | A unique pagination token for next page results. Make the call again using this token to retrieve the next page. |
| `environmentHosts` | list<[Host](shapes-1.md#host)> |  | A list of hosts in the environment. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListEnvironmentVlans`

- Lists environment VLANs that are associated with the specified environment.
- HTTP: `POST /` with `X-Amz-Target: AmazonElasticVMwareService.ListEnvironmentVlans`
- CLI: `aws evs list-environment-vlans`
- boto3: `list_environment_vlans` (client `evs`)
- IAM actions: `evs:ListEnvironmentVlans`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `environmentVlans`
- Read-only

Request (`ListEnvironmentVlansRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no |  | A unique pagination token for each page. If `nextToken` is returned, there are more results available. Make the call again using the returned token with all other arguments unchanged to retrieve the next page. Each pagination token expires after 24 hours. Using an expired pagination token will return an HTTP 400 InvalidToken error. |
| `maxResults` | integer | no | range 1..100 | The maximum number of results to return. If you specify `MaxResults` in the request, the response includes information up to the limit specified. |
| `environmentId` | string | yes | pattern `^(env-[a-zA-Z0-9]{10})$` | A unique ID for the environment. |

Response (`ListEnvironmentVlansResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string |  | A unique pagination token for next page results. Make the call again using this token to retrieve the next page. |
| `environmentVlans` | list<[Vlan](shapes-1.md#vlan)> |  | A list of VLANs that are associated with the specified environment. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListEnvironments`

- Lists the Amazon EVS environments in your Amazon Web Services account in the specified Amazon Web Services Region.
- HTTP: `POST /` with `X-Amz-Target: AmazonElasticVMwareService.ListEnvironments`
- CLI: `aws evs list-environments`
- boto3: `list_environments` (client `evs`)
- IAM actions: `evs:ListEnvironments`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `environmentSummaries`
- Read-only

Request (`ListEnvironmentsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no |  | A unique pagination token for each page. If `nextToken` is returned, there are more results available. Make the call again using the returned token with all other arguments unchanged to retrieve the next page. Each pagination token expires after 24 hours. Using an expired pagination token will return an HTTP 400 InvalidToken error. |
| `maxResults` | integer | no | range 1..100 | The maximum number of results to return. If you specify `MaxResults` in the request, the response includes information up to the limit specified. |
| `state` | list<[EnvironmentState](shapes-1.md#environmentstate)> | no |  | The state of an environment. Used to filter response results to return only environments with the specified `environmentState`. |

Response (`ListEnvironmentsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string |  | A unique pagination token for next page results. Make the call again using this token to retrieve the next page. |
| `environmentSummaries` | list<[EnvironmentSummary](shapes-1.md#environmentsummary)> |  | A list of environments with summarized environment details. |

Errors: [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Lists the tags for an Amazon EVS resource.
- HTTP: `POST /` with `X-Amz-Target: AmazonElasticVMwareService.ListTagsForResource`
- CLI: `aws evs list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `evs`)
- IAM actions: `evs:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 1..1011; pattern `^arn:aws:evs:[a-z]{2}-[a-z]+-[0-9]:[0-9]{12}:environment/[a-zA-Z0-9_-]+$` | The Amazon Resource Name (ARN) that identifies the resource to list tags for. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `tags` | map<string, string> |  | The tags for the resource. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListVmEntitlements`

- Lists the Windows Server License entitlements for virtual machines in an Amazon EVS environment. Returns existing entitlements for virtual machines associated with the specified environment and connector.
- HTTP: `POST /` with `X-Amz-Target: AmazonElasticVMwareService.ListVmEntitlements`
- CLI: `aws evs list-vm-entitlements`
- boto3: `list_vm_entitlements` (client `evs`)
- IAM actions: `evs:ListVmEntitlements`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `entitlements`
- Read-only

Request (`ListVmEntitlementsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no |  | A unique pagination token for each page. If `nextToken` is returned, there are more results available. Make the call again using the returned token with all other arguments unchanged to retrieve the next page. Each pagination token expires after 24 hours. Using an expired pagination token will return an HTTP 400 InvalidToken error. |
| `maxResults` | integer | no | range 1..100 | The maximum number of results to return. If you specify `MaxResults` in the request, the response includes information up to the limit specified. |
| `environmentId` | string | yes | pattern `^(env-[a-zA-Z0-9]{10})$` | A unique ID for the environment. |
| `connectorId` | string | yes | pattern `^(cnctr-[a-zA-Z0-9]{10})$` | A unique ID for the connector. |
| `entitlementType` | [EntitlementType](shapes-1.md#entitlementtype) | yes |  | The type of entitlement to list. |

Response (`ListVmEntitlementsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `nextToken` | string |  | A unique pagination token for next page results. Make the call again using this token to retrieve the next page. |
| `entitlements` | list<[VmEntitlement](shapes-1.md#vmentitlement)> |  | A list of entitlements for virtual machines in the environment. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutAccountSettings`

- Creates or updates account-level EVS settings for your Amazon Web Services account in the specified Amazon Web Services Region.<br>EVS settings included in the request are created or overwritten. Settings omitted from the request retain their current values.
- HTTP: `POST /` with `X-Amz-Target: AmazonElasticVMwareService.PutAccountSettings`
- CLI: `aws evs put-account-settings`
- boto3: `put_account_settings` (client `evs`)
- IAM actions: `evs:PutAccountSettings`
- Idempotent

Request (`PutAccountSettingsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `settings` | list<[AccountSetting](shapes-1.md#accountsetting)> | yes | length 0..100 | A list of regional account-level EVS settings to create or update. Only the settings included in this list are modified. |

Response (`PutAccountSettingsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `settings` | list<[AccountSetting](shapes-1.md#accountsetting)> | length 0..100 | A list of regional account-level EVS settings, and their values, that were modified in this request. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Associates the specified tags to an Amazon EVS resource with the specified `resourceArn`. If existing tags on a resource are not specified in the request parameters, they aren't changed. When a resource is deleted, the tags associated with that resource are also deleted. Tags that you create for Amazon EVS resources don't propagate to any other resources associated with the environment. For example, if you tag an environment with this operation, that tag doesn't automatically propagate to the VLAN subnets and hosts associated with the environment.
- HTTP: `POST /` with `X-Amz-Target: AmazonElasticVMwareService.TagResource`
- CLI: `aws evs tag-resource`
- boto3: `tag_resource` (client `evs`)
- IAM actions: `evs:TagResource`
- Idempotent

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 1..1011; pattern `^arn:aws:evs:[a-z]{2}-[a-z]+-[0-9]:[0-9]{12}:environment/[a-zA-Z0-9_-]+$` | The Amazon Resource Name (ARN) of the resource to add tags to. |
| `tags` | map<string, string> | yes | length 1..200 | Metadata that assists with categorization and organization. Each tag consists of a key and an optional value. You define both. Tags don't propagate to any other environment or Amazon Web Services resources. |

Response (`TagResourceResponse`):

(no members)

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`TagPolicyException`](shapes-1.md#tagpolicyexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

### `UntagResource`

- Deletes specified tags from an Amazon EVS resource.
- HTTP: `POST /` with `X-Amz-Target: AmazonElasticVMwareService.UntagResource`
- CLI: `aws evs untag-resource`
- boto3: `untag_resource` (client `evs`)
- IAM actions: `evs:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 1..1011; pattern `^arn:aws:evs:[a-z]{2}-[a-z]+-[0-9]:[0-9]{12}:environment/[a-zA-Z0-9_-]+$` | The Amazon Resource Name (ARN) of the resource to delete tags from. |
| `tagKeys` | list<string> | yes | length 1..200 | The keys of the tags to delete. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TagPolicyException`](shapes-1.md#tagpolicyexception)

### `UpdateEnvironmentConnector`

- Updates a connector for an Amazon EVS environment. You can update the Amazon Web Services Secrets Manager secret ARN or the appliance FQDN to reconfigure the connector metadata.<br>Note:<br>You cannot update both the secret and the FQDN in the same request.
- HTTP: `POST /` with `X-Amz-Target: AmazonElasticVMwareService.UpdateEnvironmentConnector`
- CLI: `aws evs update-environment-connector`
- boto3: `update_environment_connector` (client `evs`)
- IAM actions: `evs:UpdateEnvironmentConnector`
- Idempotent

Request (`UpdateEnvironmentConnectorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clientToken` | string | no | length 1..100; pattern `^[!-~]+$` | Note:<br>This parameter is not used in Amazon EVS currently. If you supply input for this parameter, it will have no effect.<br>A unique, case-sensitive identifier that you provide to ensure the idempotency of the connector update request. If you do not specify a client token, a randomly generated token is used for the request to ensure idempotency. |
| `environmentId` | string | yes | pattern `^(env-[a-zA-Z0-9]{10})$` | A unique ID for the environment that the connector belongs to. |
| `connectorId` | string | yes | pattern `^(cnctr-[a-zA-Z0-9]{10})$` | A unique ID for the connector to update. |
| `applianceFqdn` | string | no | length 1..253; pattern `^[a-zA-Z0-9]([a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?(\.[a-zA-Z0-9]([a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?)*$` | The new fully qualified domain name (FQDN) of the VCF appliance that the connector connects to. |
| `secretIdentifier` | string | no | length 1..2048; pattern `^(arn:aws:secretsmanager:[a-z0-9-]+:[0-9]{12}:secret:[a-zA-Z0-9/_+=.@!-]+\|[a-zA-Z0-9/_+=.@!-]+)$` | The new ARN or name of the Amazon Web Services Secrets Manager secret that stores the credentials for the VCF appliance. |

Response (`UpdateEnvironmentConnectorResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `connector` | [Connector](shapes-1.md#connector) |  | A description of the updated connector. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/evs/service/2023-07-27/evs-2023-07-27.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_evs.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/evs/2023-07-27/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/evs/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
