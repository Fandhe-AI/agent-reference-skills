---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/evs/service/2023-07-27/evs-2023-07-27.json
---

# Amazon Elastic VMware Service data types (evs)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `evs`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/evs/service/2023-07-27/evs-2023-07-27.json#L2215-L2225 (shape `EntitlementType`, lines 2215-2225 of the model file, verbatim):

```json
    "com.amazonaws.evs#EntitlementType": {
      "type": "enum",
      "members": {
        "WINDOWS_SERVER": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "WINDOWS_SERVER"
          }
        }
      }
    },
```

## Options / Props

### AccountSetting

- Kind: structure
- A regional account-level EVS setting, represented as a name and value pair.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..128; pattern `^[a-zA-Z0-9]+$` | The name of the EVS setting. Valid values are:<br>- `vcfPortedCoreCount` (type: numeric string) - The total number of VCF license cores ported to Amazon EVS for the account in that Region. The maximum value is 1,000,000 cores. This setting value is shared with Broadcom for record-keeping. |
| `value` | string | yes | length 1..128; pattern `^[a-zA-Z0-9]+$` | The value of the EVS setting. |

### Check

- Kind: structure
- A check on the environment to identify environment health and validate VMware VCF licensing compliance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [CheckType](shapes-1.md#checktype) | no |  | The check type. Amazon EVS performs the following checks:<br>- `KEY_REUSE`: Verifies that the VCF license key is not used by another Amazon EVS environment.<br>- `KEY_COVERAGE`: Verifies that the VCF license key allocates sufficient vCPU cores for all deployed hosts.<br>- `REACHABILITY`: Verifies that the Amazon EVS control plane has a persistent connection to SDDC Manager.<br>- `HOST_COUNT`: Verifies that the environment meets the minimum host count.<br>- `VCENTER_REACHABILITY`: Verifies vCenter Server reachability through the vCenter connector.<br>- `VCENTER_VM_SYNC`: Verifies that the vCenter connector can synchronize VM inventory from vCenter Server.<br>- `VCENTER_VM_EVENT`: Verifies that the vCenter connector can receive VM lifecycle events from vCenter Server.<br>- `OPERATIONS_MANAGER_REACHABILITY`: Verifies Operations Manager reachability through the Operations Manager connector.<br>- `SDDC_MANAGER_REACHABILITY`: Verifies SDDC Manager reachability through the SDDC Manager connector.<br>- `SDDC_MANAGER_HOST_COUNT`: Verifies that the host count reported by SDDC Manager meets Amazon EVS minimum requirements.<br>- `SDDC_MANAGER_KEY_COVERAGE`: Verifies that the VCF license key configured in SDDC Manager covers all deployed hosts.<br>- `SDDC_MANAGER_KEY_REUSE`: Verifies that the VCF license key configured in SDDC Manager is not used by another Amazon EVS environment.<br>- `CONNECTOR_HEALTH`: Aggregate health across all connectors in the environment. |
| `id` | string | no |  | A unique ID for the check. |
| `result` | [CheckResult](shapes-1.md#checkresult) | no |  | The check result. |
| `impairedSince` | timestamp | no |  | The time when environment health began to be impaired. |

### CheckResult

- Kind: enum

| Value | Description |
|---|---|
| `PASSED` |  |
| `FAILED` |  |
| `UNKNOWN` |  |

### CheckType

- Kind: enum

| Value | Description |
|---|---|
| `KEY_REUSE` |  |
| `KEY_COVERAGE` |  |
| `REACHABILITY` |  |
| `HOST_COUNT` |  |
| `VCENTER_REACHABILITY` |  |
| `VCENTER_VM_SYNC` |  |
| `VCENTER_VM_EVENT` |  |
| `OPERATIONS_MANAGER_REACHABILITY` |  |
| `SDDC_MANAGER_REACHABILITY` |  |
| `SDDC_MANAGER_HOST_COUNT` |  |
| `SDDC_MANAGER_KEY_COVERAGE` |  |
| `SDDC_MANAGER_KEY_REUSE` |  |
| `CONNECTOR_HEALTH` |  |

### ConnectivityInfo

- Kind: structure
- The connectivity configuration for the environment. Amazon EVS requires that you specify two route server peer IDs. During environment creation, the route server endpoints peer with the NSX uplink VLAN for connectivity to the NSX overlay network.<br>Note:<br>Not supported when `vcfVersion` is `SELF_DEPLOYED`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `privateRouteServerPeerings` | list<string> | yes | length 2..2 | The unique IDs for private route server peers. |

### Connector

- Kind: structure
- An object that represents a connector for an Amazon EVS environment. A connector establishes a connection to the given appliance type using the credentials stored in Amazon Web Services Secrets Manager.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `environmentId` | string | no | pattern `^(env-[a-zA-Z0-9]{10})$` | The unique ID of the environment that the connector belongs to. |
| `connectorId` | string | no | pattern `^(cnctr-[a-zA-Z0-9]{10})$` | The unique ID of the connector. |
| `type` | [ConnectorType](shapes-1.md#connectortype) | no |  | The type of the connector. |
| `applianceFqdn` | string | no | length 1..253; pattern `^[a-zA-Z0-9]([a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?(\.[a-zA-Z0-9]([a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?)*$` | The fully qualified domain name (FQDN) of the VCF appliance that the connector connects to. |
| `secretArn` | string | no | length 1..2048; pattern `^(arn:aws:secretsmanager:[a-z0-9-]+:[0-9]{12}:secret:[a-zA-Z0-9/_+=.@!-]+\|[a-zA-Z0-9/_+=.@!-]+)$` | The Amazon Resource Name (ARN) of the Amazon Web Services Secrets Manager secret that stores the credentials for the VCF appliance. |
| `state` | [ConnectorState](shapes-1.md#connectorstate) | no |  | The state of the connector. |
| `stateDetails` | string | no |  | A detailed description of the connector state. |
| `status` | [CheckResult](shapes-1.md#checkresult) | no |  | The status of the connector. |
| `checks` | list<[ConnectorCheck](shapes-1.md#connectorcheck)> | no |  | A list of checks that are run on the connector. |
| `createdAt` | timestamp | no |  | The date and time that the connector was created. |
| `modifiedAt` | timestamp | no |  | The date and time that the connector was modified. |

### ConnectorCheck

- Kind: structure
- A check on a connector to identify connectivity health.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [CheckType](shapes-1.md#checktype) | no |  | The check type. |
| `result` | [CheckResult](shapes-1.md#checkresult) | no |  | The check result. |
| `lastCheckAttempt` | timestamp | no |  | The date and time of the last check attempt. |
| `impairedSince` | timestamp | no |  | The time when connector health began to be impaired. |

### ConnectorState

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `CREATE_FAILED` |  |
| `ACTIVE` |  |
| `UPDATING` |  |
| `UPDATE_FAILED` |  |
| `DELETING` |  |
| `DELETED` |  |

### ConnectorType

- Kind: enum

| Value | Description |
|---|---|
| `OPERATIONS_MANAGER` |  |
| `SDDC_MANAGER` |  |
| `VCENTER` |  |

### EipAssociation

- Kind: structure
- An Elastic IP address association with the elastic network interface in the VLAN subnet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `associationId` | string | no | length 9..26; pattern `^eipassoc-[a-zA-Z0-9_-]+$` | A unique ID for the elastic IP address association with the VLAN subnet. |
| `allocationId` | string | no | length 9..26; pattern `^eipalloc-[a-zA-Z0-9_-]+$` | The Elastic IP address allocation ID. |
| `ipAddress` | string | no | pattern `^(\d{1,3}\.){3}\d{1,3}$` | The Elastic IP address. |

### EntitlementStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `CREATED` |  |
| `DELETED` |  |
| `AT_RISK` |  |
| `ENTITLEMENT_REMOVED` |  |
| `CREATE_FAILED` |  |

### EntitlementType

- Kind: enum

| Value | Description |
|---|---|
| `WINDOWS_SERVER` |  |

### Environment

- Kind: structure
- An object that represents an Amazon EVS environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `environmentId` | string | no | pattern `^(env-[a-zA-Z0-9]{10})$` | The unique ID for the environment. |
| `environmentState` | [EnvironmentState](shapes-1.md#environmentstate) | no |  | The state of an environment. |
| `stateDetails` | string | no |  | A detailed description of the `environmentState` of an environment. |
| `createdAt` | timestamp | no |  | The date and time that the environment was created. |
| `modifiedAt` | timestamp | no |  | The date and time that the environment was modified. |
| `environmentArn` | string | no | length 1..1011; pattern `^arn:aws:evs:[a-z]{2}-[a-z]+-[0-9]:[0-9]{12}:environment/[a-zA-Z0-9_-]+$` | The Amazon Resource Name (ARN) that is associated with the environment. |
| `environmentName` | string | no | length 1..100; pattern `^[a-zA-Z0-9_-]+$` | The name of the environment. |
| `vpcId` | string | no | length 12..21; pattern `^vpc-[a-f0-9]{8}([a-f0-9]{9})?$` | The VPC associated with the environment. |
| `serviceAccessSubnetId` | string | no | length 15..24; pattern `^subnet-[a-f0-9]{8}([a-f0-9]{9})?$` | The subnet that is used to establish connectivity between the Amazon EVS control plane and VPC. Amazon EVS uses this subnet to perform validations and create the environment. |
| `vcfVersion` | [VcfVersion](shapes-1.md#vcfversion) | no |  | The VCF version of the environment. |
| `termsAccepted` | boolean | no |  | Customer confirmation that the customer has purchased and will continue to maintain the required number of VCF software licenses to cover all physical processor cores in the Amazon EVS environment. Information about your VCF software in Amazon EVS will be shared with Broadcom to verify license compliance. Amazon EVS does not validate license keys. To validate license keys, visit the Broadcom support portal. |
| `licenseInfo` | list<[LicenseInfo](shapes-1.md#licenseinfo)> | no | length 1..1 | The license information that Amazon EVS requires to create an environment. Amazon EVS requires two license keys: a VCF solution key and a vSAN license key. The VCF solution key must meet minimum core requirements, and the vSAN license key must meet minimum capacity requirements for your selected instance type.<br>For information about minimum license requirements, see [the VCF subscriptions section](https://docs.aws.amazon.com/evs/latest/userguide/vcf-license-mgmt.html) in the Amazon EVS User Guide. |
| `siteId` | string | no |  | The Broadcom Site ID that is associated with your Amazon EVS environment. Amazon EVS uses the Broadcom Site ID that you provide to meet Broadcom VCF license usage reporting requirements for Amazon EVS. |
| `environmentStatus` | [CheckResult](shapes-1.md#checkresult) | no |  | Reports impaired functionality that stems from issues internal to the environment, such as impaired reachability. |
| `checks` | list<[Check](shapes-1.md#check)> | no |  | A check on the environment to identify connector health. |
| `connectivityInfo` | [ConnectivityInfo](shapes-1.md#connectivityinfo) | no |  | The connectivity configuration for the environment. Amazon EVS requires that you specify two route server peer IDs. During environment creation, the route server endpoints peer with the NSX uplink VLAN for connectivity to the NSX overlay network. |
| `vcfHostnames` | [VcfHostnames](shapes-1.md#vcfhostnames) | no |  | The DNS hostnames to be used by the VCF management appliances in your environment.<br>For environment creation to be successful, each hostname entry must resolve to a domain name that you've registered in your DNS service of choice and configured in the DHCP option set of your VPC. DNS hostnames cannot be changed after environment creation has started. |
| `kmsKeyId` | string | no |  | The Amazon Web Services KMS key ID that Amazon Web Services Secrets Manager uses to encrypt secrets that are associated with the environment. These secrets contain the VCF credentials that are needed to install vCenter Server, NSX, and SDDC Manager.<br>By default, Amazon EVS use the Amazon Web Services Secrets Manager managed key `aws/secretsmanager`. You can also specify a customer managed key. |
| `serviceAccessSecurityGroups` | [ServiceAccessSecurityGroups](shapes-1.md#serviceaccesssecuritygroups) | no |  | The security groups that allow traffic between the Amazon EVS control plane and your VPC for service access. If a security group is not specified, Amazon EVS uses the default security group in your account for service access. |
| `credentials` | list<[Secret](shapes-1.md#secret)> | no |  | The VCF credentials that are stored as Amazon EVS managed secrets in Amazon Web Services Secrets Manager.<br>Amazon EVS stores credentials that are needed to install vCenter Server, NSX, and SDDC Manager. |

### EnvironmentState

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `CREATED` |  |
| `DELETING` |  |
| `DELETED` |  |
| `CREATE_FAILED` |  |

### EnvironmentSummary

- Kind: structure
- A list of environments with summarized environment details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `environmentId` | string | no | pattern `^(env-[a-zA-Z0-9]{10})$` | A unique ID for the environment. |
| `environmentName` | string | no | length 1..100; pattern `^[a-zA-Z0-9_-]+$` | The name of the environment. |
| `vcfVersion` | [VcfVersion](shapes-1.md#vcfversion) | no |  | The VCF version of the environment. |
| `environmentStatus` | [CheckResult](shapes-1.md#checkresult) | no |  | Reports impaired functionality that stems from issues internal to the environment, such as impaired reachability. |
| `environmentState` | [EnvironmentState](shapes-1.md#environmentstate) | no |  | The state of an environment. |
| `createdAt` | timestamp | no |  | The date and time that the environment was created. |
| `modifiedAt` | timestamp | no |  | The date and time that the environment was modified. |
| `environmentArn` | string | no | length 1..1011; pattern `^arn:aws:evs:[a-z]{2}-[a-z]+-[0-9]:[0-9]{12}:environment/[a-zA-Z0-9_-]+$` | The Amazon Resource Name (ARN) that is associated with the environment. |

### ErrorDetail

- Kind: structure
- An object that contains error details for an entitlement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `errorCode` | string | yes |  | The error code. |
| `errorMessage` | string | yes |  | The error message. |

### Host

- Kind: structure
- An ESX host that runs on an Amazon EC2 bare metal instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `hostName` | string | no | pattern `^([a-zA-Z0-9\-]*)$` | The DNS hostname of the host. DNS hostnames for hosts must be unique across Amazon EVS environments and within VCF. |
| `ipAddress` | string | no | pattern `^(\d{1,3}\.){3}\d{1,3}$` | The IP address of the host. |
| `keyName` | string | no | length 1..255; pattern `^[a-zA-Z0-9_-]+$` | The name of the SSH key that is used to access the host. |
| `instanceType` | [InstanceType](shapes-1.md#instancetype) | no |  | The EC2 instance type of the host.<br>Note:<br>EC2 instances created through Amazon EVS do not support associating an IAM instance profile. |
| `placementGroupId` | string | no | length 1..25; pattern `^pg-[a-f0-9]{8}([a-f0-9]{9})?$` | The unique ID of the placement group where the host is placed. |
| `dedicatedHostId` | string | no | length 1..25; pattern `^h-[a-f0-9]{8}([a-f0-9]{9})?$` | The unique ID of the Amazon EC2 Dedicated Host. |
| `createdAt` | timestamp | no |  | The date and time that the host was created. |
| `modifiedAt` | timestamp | no |  | The date and time that the host was modified. |
| `hostState` | [HostState](shapes-1.md#hoststate) | no |  | The state of the host. |
| `stateDetails` | string | no |  | A detailed description of the `hostState` of a host. |
| `ec2InstanceId` | string | no |  | The unique ID of the EC2 instance that represents the host. |
| `networkInterfaces` | list<[NetworkInterface](shapes-1.md#networkinterface)> | no | length ..2 | The elastic network interfaces that are attached to the host. |

### HostInfoForCreate

- Kind: structure
- An object that represents a host.<br>Note:<br>You cannot use `dedicatedHostId` and `placementGroupId` together in the same `HostInfoForCreate`object. This results in a `ValidationException` response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `hostName` | string | yes | pattern `^([a-zA-Z0-9\-]*)$` | The DNS hostname of the host. DNS hostnames for hosts must be unique across Amazon EVS environments and within VCF. |
| `keyName` | string | yes | length 1..255; pattern `^[a-zA-Z0-9_-]+$` | The name of the SSH key that is used to access the host. |
| `instanceType` | [InstanceType](shapes-1.md#instancetype) | yes |  | The EC2 instance type that represents the host.<br>Note:<br>With VCF 5.2.x, you can use only the `i4i.metal`, `i7i.metal-24xl`, and `i7i.metal-48xl` instance types. All of these instance types are supported with `vcfVersion` set to `SELF_DEPLOYED`. |
| `placementGroupId` | string | no | length 1..25; pattern `^pg-[a-f0-9]{8}([a-f0-9]{9})?$` | The unique ID of the placement group where the host is placed. |
| `dedicatedHostId` | string | no | length 1..25; pattern `^h-[a-f0-9]{8}([a-f0-9]{9})?$` | The unique ID of the Amazon EC2 Dedicated Host. |

### HostState

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `CREATED` |  |
| `UPDATING` |  |
| `DELETING` |  |
| `DELETED` |  |
| `CREATE_FAILED` |  |
| `UPDATE_FAILED` |  |

### InitialVlanInfo

- Kind: structure
- An object that represents an initial VLAN subnet for the Amazon EVS environment. Amazon EVS creates initial VLAN subnets when you first create the environment. Amazon EVS creates the following 10 VLAN subnets: host management VLAN, vMotion VLAN, vSAN VLAN, VTEP VLAN, Edge VTEP VLAN, Management VM VLAN, HCX uplink VLAN, NSX uplink VLAN, expansion VLAN 1, expansion VLAN 2.<br>Note:<br>For each Amazon EVS VLAN subnet, you must specify a non-overlapping CIDR block. Amazon EVS VLAN subnets have a minimum CIDR block size of /28 and a maximum size of /24.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cidr` | string | yes | pattern `^((25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?)\.){3}(25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?)/(3[0-2]\|[1-2][0-9]\|[0-9])$` | The CIDR block that you provide to create an Amazon EVS VLAN subnet. Amazon EVS VLAN subnets have a minimum CIDR block size of /28 and a maximum size of /24. Amazon EVS VLAN subnet CIDR blocks must not overlap with other subnets in the VPC. |

### InitialVlans

- Kind: structure
- The initial VLAN subnets for the environment. Amazon EVS VLAN subnets have a minimum CIDR block size of /28 and a maximum size of /24. Amazon EVS VLAN subnet CIDR blocks must not overlap with other subnets in the VPC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vmkManagement` | [InitialVlanInfo](shapes-1.md#initialvlaninfo) | yes |  | The host VMkernel management VLAN subnet. This VLAN subnet carries traffic for managing ESX hosts and communicating with VMware vCenter Server. |
| `vmManagement` | [InitialVlanInfo](shapes-1.md#initialvlaninfo) | yes |  | The VM management VLAN subnet. This VLAN subnet carries traffic for vSphere virtual machines. |
| `vMotion` | [InitialVlanInfo](shapes-1.md#initialvlaninfo) | yes |  | The vMotion VLAN subnet. This VLAN subnet carries traffic for vSphere vMotion. |
| `vSan` | [InitialVlanInfo](shapes-1.md#initialvlaninfo) | yes |  | The vSAN VLAN subnet. This VLAN subnet carries the communication between ESX hosts to implement a vSAN shared storage pool. |
| `vTep` | [InitialVlanInfo](shapes-1.md#initialvlaninfo) | yes |  | The VTEP VLAN subnet. This VLAN subnet handles internal network traffic between virtual machines within a VCF instance. |
| `edgeVTep` | [InitialVlanInfo](shapes-1.md#initialvlaninfo) | yes |  | The edge VTEP VLAN subnet. This VLAN subnet manages traffic flowing between the internal network and external networks, including internet access and other site connections. |
| `nsxUplink` | [InitialVlanInfo](shapes-1.md#initialvlaninfo) | yes |  | The NSX uplink VLAN subnet. This VLAN subnet allows connectivity to the NSX overlay network. |
| `hcx` | [InitialVlanInfo](shapes-1.md#initialvlaninfo) | yes |  | The HCX VLAN subnet. This VLAN subnet allows the HCX Interconnnect (IX) and HCX Network Extension (NE) to reach their peers and enable HCX Service Mesh creation.<br>If you plan to use a public HCX VLAN subnet, the following requirements must be met:<br>- Must have a /28 netmask and be allocated from the IPAM public pool. Required for HCX internet access configuration.<br>- The HCX public VLAN CIDR block must be added to the VPC as a secondary CIDR block.<br>- Must have at least two Elastic IP addresses to be allocated from the public IPAM pool for HCX components. |
| `expansionVlan1` | [InitialVlanInfo](shapes-1.md#initialvlaninfo) | yes |  | An additional VLAN subnet that can be used to extend VCF capabilities once configured. For example, you can configure an expansion VLAN subnet to use NSX Federation for centralized management and synchronization of multiple NSX deployments across different locations. |
| `expansionVlan2` | [InitialVlanInfo](shapes-1.md#initialvlaninfo) | yes |  | An additional VLAN subnet that can be used to extend VCF capabilities once configured. For example, you can configure an expansion VLAN subnet to use NSX Federation for centralized management and synchronization of multiple NSX deployments across different locations. |
| `isHcxPublic` | boolean | no | model default `false` | Determines if the HCX VLAN that Amazon EVS provisions is public or private. |
| `hcxNetworkAclId` | string | no | length 4..21; pattern `^acl-[a-zA-Z0-9_-]+$` | A unique ID for a network access control list that the HCX VLAN uses. Required when `isHcxPublic` is set to `true`. |

### InstanceType

- Kind: enum

| Value | Description |
|---|---|
| `i4i.metal` |  |
| `i7i.metal-24xl` |  |
| `i7i.metal-48xl` |  |
| `r7i.metal-24xl` |  |
| `r7i.metal-48xl` |  |
| `i7ie.metal-24xl` |  |

### InstanceTypeEsxVersionsInfo

- Kind: structure
- Information about ESX versions offered for each EC2 instance type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceType` | [InstanceType](shapes-1.md#instancetype) | yes |  | The EC2 instance type. |
| `esxVersions` | list<string> | yes |  | The list of ESX versions offered for this instance type. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An internal server error occurred. Retry your request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Describes the error encountered. |

### LicenseInfo

- Kind: structure
- The license information that Amazon EVS requires to create an environment. Amazon EVS requires two license keys: a VCF solution key and a vSAN license key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `solutionKey` | string | yes | pattern `^[a-zA-Z0-9]{5}-[a-zA-Z0-9]{5}-[a-zA-Z0-9]{5}-[a-zA-Z0-9]{5}-[a-zA-Z0-9]{5}$`; sensitive | The VCF solution key. This license unlocks VMware VCF product features, including vSphere, NSX, SDDC Manager, and vCenter Server. The VCF solution key must meet the instance-type-specific minimum core requirements. |
| `vsanKey` | string | yes | pattern `^[a-zA-Z0-9]{5}-[a-zA-Z0-9]{5}-[a-zA-Z0-9]{5}-[a-zA-Z0-9]{5}-[a-zA-Z0-9]{5}$`; sensitive | The VSAN license key. This license unlocks vSAN features. The vSAN license key must meet the instance-type-specific minimum capacity requirements. |

### NetworkInterface

- Kind: structure
- An elastic network interface (ENI) that connects hosts to the VLAN subnets. Amazon EVS provisions two identically configured ENIs in the VMkernel management subnet during host creation. One ENI is active, and the other is in standby mode for automatic switchover during a failure scenario.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `networkInterfaceId` | string | no | length 1..100 | The unique ID of the elastic network interface. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- A service resource associated with the request could not be found. The resource might not be specified correctly, or it may have a `state` of `DELETED`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Describes the error encountered. |
| `resourceId` | string | yes |  | The ID of the resource that could not be found. |
| `resourceType` | string | yes |  | The type of the resource that is associated with the error. |

### Secret

- Kind: structure
- A managed secret that contains the credentials for installing vCenter Server, NSX, and SDDC Manager. During environment creation, the Amazon EVS control plane uses Amazon Web Services Secrets Manager to create, encrypt, validate, and store secrets. If you choose to delete your environment, Amazon EVS also deletes the secrets that are associated with your environment. Amazon EVS does not provide managed rotation of secrets. We recommend that you rotate secrets regularly to ensure that secrets are not long-lived.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `secretArn` | string | no |  | The Amazon Resource Name (ARN) of the secret. |

### ServiceAccessSecurityGroups

- Kind: structure
- The security groups that allow traffic between the Amazon EVS control plane and your VPC for Amazon EVS service access. If a security group is not specified, Amazon EVS uses the default security group in your account for service access.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `securityGroups` | list<string> | no | length ..2 | The security groups that allow service access. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The number of one or more Amazon EVS resources exceeds the maximum allowed. For a list of Amazon EVS quotas, see [Amazon EVS endpoints and quotas](https://docs.aws.amazon.com/evs/latest/userguide/service-quotas-evs.html) in the Amazon EVS User Guide. Delete some resources or request an increase in your service quota. To request an increase, see [Amazon Web Services Service Quotas](https://docs.aws.amazon.com/general/latest/gr/aws_service_limits.html) in the Amazon Web Services General Reference Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Describes the error encountered. |

### TagPolicyException

- Kind: structure (error, client, HTTP 400)
- Note:<br>`TagPolicyException` is deprecated. See [`ValidationException`](https://docs.aws.amazon.com/evs/latest/APIReference/API_ValidationException.html) instead.<br>The request doesn't comply with IAM tag policy. Correct your request and then retry it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Describes the error encountered |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The operation could not be performed because the service is throttling requests. This exception is thrown when the service endpoint receives too many concurrent requests.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Describes the error encountered. |
| `retryAfterSeconds` | integer | no |  | The seconds to wait to retry. |

### TooManyTagsException

- Kind: structure (error, client, HTTP 400)
- Note:<br>`TooManyTagsException` is deprecated. See [`ServiceQuotaExceededException`](https://docs.aws.amazon.com/evs/latest/APIReference/API_ServiceQuotaExceededException.html) instead.<br>A service resource associated with the request has more than 200 tags.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Describes the error encountered. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input fails to satisfy the specified constraints. You will see this exception if invalid inputs are provided for any of the Amazon EVS environment operations, or if a list operation is performed on an environment resource that is still initializing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Describes the error encountered. |
| `reason` | [ValidationExceptionReason](shapes-1.md#validationexceptionreason) | yes |  | The reason for the exception. |
| `fieldList` | list<[ValidationExceptionField](shapes-1.md#validationexceptionfield)> | no |  | A list of fields that didn't validate. |

### ValidationExceptionField

- Kind: structure
- Stores information about a field passed inside a request that resulted in an exception.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The field name. |
| `message` | string | yes |  | A message describing why the field failed validation. |

### ValidationExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `unknownOperation` |  |
| `cannotParse` |  |
| `fieldValidationFailed` |  |
| `other` |  |

### VcfHostnames

- Kind: structure
- The DNS hostnames that Amazon EVS uses to install VMware vCenter Server, NSX, SDDC Manager, and Cloud Builder. Each hostname must be unique, and resolve to a domain name that you've registered in your DNS service of choice. Hostnames cannot be changed.<br>VMware VCF requires the deployment of two NSX Edge nodes, and three NSX Manager virtual machines.<br>Note:<br>Not supported when `vcfVersion` is `SELF_DEPLOYED`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vCenter` | string | yes | pattern `^([a-zA-Z0-9\-]*)$` | The VMware vCenter hostname. |
| `nsx` | string | yes | pattern `^([a-zA-Z0-9\-]*)$` | The VMware NSX Virtual IP (VIP) hostname. |
| `nsxManager1` | string | yes | pattern `^([a-zA-Z0-9\-]*)$` | The hostname for the first VMware NSX Manager virtual machine (VM). |
| `nsxManager2` | string | yes | pattern `^([a-zA-Z0-9\-]*)$` | The hostname for the second VMware NSX Manager virtual machine (VM). |
| `nsxManager3` | string | yes | pattern `^([a-zA-Z0-9\-]*)$` | The hostname for the third VMware NSX Manager virtual machine (VM). |
| `nsxEdge1` | string | yes | pattern `^([a-zA-Z0-9\-]*)$` | The hostname for the first NSX Edge node. |
| `nsxEdge2` | string | yes | pattern `^([a-zA-Z0-9\-]*)$` | The hostname for the second NSX Edge node. |
| `sddcManager` | string | yes | pattern `^([a-zA-Z0-9\-]*)$` | The hostname for SDDC Manager. |
| `cloudBuilder` | string | yes | pattern `^([a-zA-Z0-9\-]*)$` | The hostname for VMware Cloud Builder. |

### VcfVersion

- Kind: enum

| Value | Description |
|---|---|
| `VCF-5.2.1` |  |
| `VCF-5.2.2` |  |
| `SELF_DEPLOYED` |  |

### VcfVersionInfo

- Kind: structure
- Information about a VCF versions provided by Amazon EVS, including its status, default ESX version, and EC2 instance types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vcfVersion` | [VcfVersion](shapes-1.md#vcfversion) | yes |  | The VCF version number. |
| `status` | string | yes |  | The status for this VCF version. Valid values are:<br>- `AVAILABLE` - This VCF version is available to you.<br>- `RESTRICTED` - This VCF version has limited availability.<br>Note:<br>If the version you need shows RESTRICTED, and you require, check out [VCF versions and EC2 instance types provided by Amazon EVS](https://docs.aws.amazon.com/evs/latest/userguide/versions-provided.html) for more information. |
| `defaultEsxVersion` | string | yes |  | The default ESX version for this VCF version. It is based on Broadcom's Bill Of Materials (BOM). |
| `instanceTypes` | list<[InstanceType](shapes-1.md#instancetype)> | yes |  | EC2 instance types provided by Amazon EVS for this VCF version for creating environments. |

### Vlan

- Kind: structure
- The VLANs that Amazon EVS creates during environment creation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vlanId` | integer | no |  | The unique ID of the VLAN. |
| `cidr` | string | no | pattern `^((25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?)\.){3}(25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?)/(3[0-2]\|[1-2][0-9]\|[0-9])$` | The CIDR block of the VLAN. Amazon EVS VLAN subnets have a minimum CIDR block size of /28 and a maximum size of /24. |
| `availabilityZone` | string | no |  | The availability zone of the VLAN. |
| `functionName` | string | no |  | The VMware VCF traffic type that is carried over the VLAN. For example, a VLAN with a `functionName` of `hcx` is being used to carry VMware HCX traffic. |
| `subnetId` | string | no | length 15..24; pattern `^subnet-[a-f0-9]{8}([a-f0-9]{9})?$` | The unique ID of the VLAN subnet. |
| `createdAt` | timestamp | no |  | The date and time that the VLAN was created. |
| `modifiedAt` | timestamp | no |  | The date and time that the VLAN was modified. |
| `vlanState` | [VlanState](shapes-1.md#vlanstate) | no |  | The state of the VLAN. |
| `stateDetails` | string | no |  | The state details of the VLAN. |
| `eipAssociations` | list<[EipAssociation](shapes-1.md#eipassociation)> | no |  | An array of Elastic IP address associations. |
| `isPublic` | boolean | no |  | Determines if the VLAN that Amazon EVS provisions is public or private. |
| `networkAclId` | string | no | length 4..21; pattern `^acl-[a-zA-Z0-9_-]+$` | A unique ID for a network access control list. |

### VlanState

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `CREATED` |  |
| `DELETING` |  |
| `DELETED` |  |
| `CREATE_FAILED` |  |

### VmEntitlement

- Kind: structure
- An object that represents a Windows Server License entitlement for a virtual machine in an Amazon EVS environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vmId` | string | no | length 4..1024; pattern `^vm-[0-9]+$` | The unique ID of the virtual machine. |
| `environmentId` | string | no | pattern `^(env-[a-zA-Z0-9]{10})$` | The unique ID of the environment. |
| `connectorId` | string | no | pattern `^(cnctr-[a-zA-Z0-9]{10})$` | The unique ID of the connector associated with the entitlement. |
| `vmName` | string | no | length 1..1024 | The name of the virtual machine. |
| `type` | [EntitlementType](shapes-1.md#entitlementtype) | no |  | The type of entitlement. |
| `status` | [EntitlementStatus](shapes-1.md#entitlementstatus) | no |  | The status of the entitlement. |
| `lastSyncedAt` | timestamp | no |  | The date and time that the entitlement was last synced. |
| `startedAt` | timestamp | no |  | The date and time that the entitlement started. |
| `stoppedAt` | timestamp | no |  | The date and time that the entitlement stopped. |
| `errorDetail` | [ErrorDetail](shapes-1.md#errordetail) | no |  | The error details associated with the entitlement, if applicable. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/evs/service/2023-07-27/evs-2023-07-27.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Deprecated: the model description of the data type `TagPolicyException` says "TagPolicyException is deprecated. See ValidationException instead.".
- Deprecated: the model description of the data type `TooManyTagsException` says "TooManyTagsException is deprecated. See ServiceQuotaExceededException instead.".

## Related

- [README](README.md)
