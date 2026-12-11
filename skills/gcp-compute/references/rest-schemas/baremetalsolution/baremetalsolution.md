---
source: https://baremetalsolution.googleapis.com/$discovery/rest?version=v2
---

# Bare Metal Solution API message schemas (baremetalsolution)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/baremetalsolution/`.

### `AllowedClient`

- Represents an 'access point' for the share.
- Version: v2

### `DetachLunRequest`

- Message for detach specific LUN from an Instance.
- Version: v2

### `DisableHyperthreadingRequest`

- Message requesting to perform disable hyperthreading operation on a server.
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `DisableInteractiveSerialConsoleRequest`

- Message for disabling the interactive serial console on an instance.
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `DisableInteractiveSerialConsoleResponse`

- Message for response of DisableInteractiveSerialConsole.
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Empty`

- A generic empty message that you can re-use to avoid defining duplicated empty messages in your APIs. A typical example is to use it as the request or the response type of an API method. For instance: service Foo { rpc Bar(google.protobuf.Empty) returns (google.protobuf.Empty); }
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `EnableHyperthreadingRequest`

- Message requesting to perform enable hyperthreading operation on a server.
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `EnableInteractiveSerialConsoleRequest`

- Message for enabling the interactive serial console on an instance.
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `EnableInteractiveSerialConsoleResponse`

- Message for response of EnableInteractiveSerialConsole.
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `EvictLunRequest`

- Request for skip lun cooloff and delete it.
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `EvictVolumeRequest`

- Request for skip volume cooloff and delete it.
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudBaremetalsolutionV2LogicalInterface`

- Each logical interface represents a logical abstraction of the underlying physical interface (for eg. bond, nic) of the instance. Each logical interface can effectively map to multiple network-IP pairs and still be mapped to one underlying physical interface.
- Version: v2

### `GoogleCloudBaremetalsolutionV2ServerNetworkTemplateLogicalInterface`

- Logical interface.
- Version: v2

### `Instance`

- A server.
- Version: v2

### `InstanceConfig`

- Configuration parameters for a new instance.
- Version: v2

### `InstanceQuota`

- A resource budget.
- Version: v2

### `IntakeVlanAttachment`

- A GCP vlan attachment.
- Version: v2

### `ListInstancesResponse`

- Response message for the list of servers.
- Version: v2

### `ListLocationsResponse`

- The response message for Locations.ListLocations.
- Version: v2

### `ListLunsResponse`

- Response message containing the list of storage volume luns.
- Version: v2

### `ListNetworkUsageResponse`

- Response with Networks with IPs
- Version: v2

### `ListNetworksResponse`

- Response message containing the list of networks.
- Version: v2

### `ListNfsSharesResponse`

- Response message containing the list of NFS shares.
- Version: v2

### `ListOSImagesResponse`

- Request for getting all available OS images.
- Version: v2

### `ListProvisioningQuotasResponse`

- Response message for the list of provisioning quotas.
- Version: v2

### `ListSSHKeysResponse`

- Message for response of ListSSHKeys.
- Version: v2

### `ListVolumeSnapshotsResponse`

- Response message containing the list of volume snapshots.
- Version: v2

### `ListVolumesResponse`

- Response message containing the list of storage volumes.
- Version: v2

### `LoadInstanceAuthInfoResponse`

- Response for LoadInstanceAuthInfo.
- Version: v2

### `Location`

- A resource that represents a Google Cloud location.
- Version: v2

### `LogicalNetworkInterface`

- Each logical network interface is effectively a network and IP pair.
- Version: v2

### `Lun`

- A storage volume logical unit number (LUN).
- Version: v2

### `LunRange`

- A LUN(Logical Unit Number) range.
- Version: v2

### `Network`

- A Network.
- Version: v2

### `NetworkAddress`

- A network.
- Version: v2

### `NetworkAddressReservation`

- A reservation of one or more addresses in a network.
- Version: v2

### `NetworkConfig`

- Configuration parameters for a new network.
- Version: v2

### `NetworkMountPoint`

- Mount point for a network.
- Version: v2

### `NetworkUsage`

- Network with all used IP addresses.
- Version: v2

### `NfsExport`

- A NFS export entry.
- Version: v2

### `NfsShare`

- An NFS share.
- Version: v2

### `OSImage`

- Operation System image.
- Version: v2

### `Operation`

- This resource represents a long-running operation that is the result of a network API call.
- Version: v2

### `ProvisioningConfig`

- A provisioning configuration.
- Version: v2

### `ProvisioningQuota`

- A provisioning quota for a given project.
- Version: v2

### `QosPolicy`

- QOS policy parameters.
- Version: v2

### `ReimageInstanceRequest`

- Message requesting to perform reimage operation on a server.
- Version: v2

### `RenameInstanceRequest`

- Message requesting rename of a server.
- Version: v2

### `RenameNetworkRequest`

- Message requesting rename of a server.
- Version: v2

### `RenameNfsShareRequest`

- Message requesting rename of a server.
- Version: v2

### `RenameVolumeRequest`

- Message requesting rename of a server.
- Version: v2

### `ResetInstanceRequest`

- Message requesting to reset a server.
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `ResetInstanceResponse`

- Response message from resetting a server.
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `ResizeVolumeRequest`

- Request for emergency resize Volume.
- Version: v2

### `RestoreVolumeSnapshotRequest`

- Message for restoring a volume snapshot.
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `SSHKey`

- An SSH key, used for authorizing with the interactive serial console feature.
- Version: v2

### `ServerNetworkTemplate`

- Network template.
- Version: v2

### `SnapshotReservationDetail`

- Details about snapshot space reservation and usage on the storage volume.
- Version: v2

### `StartInstanceRequest`

- Message requesting to start a server.
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `StartInstanceResponse`

- Response message from starting a server.
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Status`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v2

### `StopInstanceRequest`

- Message requesting to stop a server.
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `StopInstanceResponse`

- Response message from stopping a server.
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `SubmitProvisioningConfigRequest`

- Request for SubmitProvisioningConfig.
- Version: v2

### `SubmitProvisioningConfigResponse`

- Response for SubmitProvisioningConfig.
- Version: v2

### `UserAccount`

- User account provisioned for the customer.
- Version: v2

### `VRF`

- A network VRF.
- Version: v2

### `VlanAttachment`

- VLAN attachment details.
- Version: v2

### `Volume`

- A storage volume.
- Version: v2

### `VolumeConfig`

- Configuration parameters for a new volume.
- Version: v2

### `VolumeSnapshot`

- A snapshot of a volume. Only boot volumes can have snapshots.
- Version: v2

### Shape of `AllowedClient`

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "allowDev": "boolean",
  "allowSuid": "boolean",
  "allowedClientsCidr": "string",
  "mountPermissions": "string enum",
  "network": "string",
  "nfsPath": "string",
  "noRootSquash": "boolean",
  "shareIp": "string"
}
```

### Example `AllowedClient` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "allowDev": false,
  "allowSuid": false,
  "allowedClientsCidr": "",
  "mountPermissions": "MOUNT_PERMISSIONS_UNSPECIFIED",
  "network": "",
  "nfsPath": "",
  "noRootSquash": false,
  "shareIp": ""
}
```

## Options / Props

### `AllowedClient` fields

| Field | Type | Description |
|---|---|---|
| `allowDev` | boolean | Allow dev flag. Which controls whether to allow creation of devices. |
| `allowSuid` | boolean | Allow the setuid flag. |
| `allowedClientsCidr` | string | The subnet of IP addresses permitted to access the share. |
| `mountPermissions` | string enum | Mount permissions. Values: `MOUNT_PERMISSIONS_UNSPECIFIED`, `READ`, `READ_WRITE`. |
| `network` | string | The network the access point sits on. |
| `nfsPath` | string | Output only. The path to access NFS, in format shareIP:/InstanceID InstanceID is the generated ID instead of customer provided name. example like "10.0.0.0:/g123456789-nfs001" |
| `noRootSquash` | boolean | Disable root squashing, which is a feature of NFS. Root squash is a special mapping of the remote superuser (root) identity when using identity authentication. |
| `shareIp` | string | Output only. The IP address of the share on this network. Assigned automatically during provisioning based on the network's services_cidr. |

### `DetachLunRequest` fields

| Field | Type | Description |
|---|---|---|
| `lun` | string | Required. Name of the Lun to detach. |
| `skipReboot` | boolean | If true, performs lun unmapping without instance reboot. |

### `GoogleCloudBaremetalsolutionV2LogicalInterface` fields

| Field | Type | Description |
|---|---|---|
| `interfaceIndex` | integer (int32) | The index of the logical interface mapping to the index of the hardware bond or nic on the chosen network template. This field is deprecated. |
| `logicalNetworkInterfaces` | `array<LogicalNetworkInterface>` | List of logical network interfaces within a logical interface. |
| `name` | string | Interface name. This is of syntax or and forms part of the network template name. |

### `GoogleCloudBaremetalsolutionV2ServerNetworkTemplateLogicalInterface` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Interface name. This is not a globally unique identifier. Name is unique only inside the ServerNetworkTemplate. This is of syntax or and forms part of the network template name. |
| `required` | boolean | If true, interface must have network connected. |
| `type` | string enum | Interface type. Values: `INTERFACE_TYPE_UNSPECIFIED`, `BOND`, `NIC`. |

### `Instance` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Create a time stamp. |
| `firmwareVersion` | string | Output only. The firmware version for the instance. |
| `hyperthreadingEnabled` | boolean | True if you enable hyperthreading for the server, otherwise false. The default value is false. |
| `id` | string | Output only. An identifier for the `Instance`, generated by the backend. |
| `interactiveSerialConsoleEnabled` | boolean | Output only. True if the interactive serial console feature is enabled for the instance, false otherwise. The default value is false. |
| `kmsKeyVersion` | string | Optional. Name of the KMS crypto key version used to encrypt the initial passwords. The key has to have ASYMMETRIC_DECRYPT purpose. Format is `projects/{project}/locations/{location}/keyRings/{keyring}/cryptoKeys/{key}/cryptoKeyVersions/{version}`. |
| `labels` | `map<string, string>` | Labels as key value pairs. |
| `logicalInterfaces` | `array<GoogleCloudBaremetalsolutionV2LogicalInterface>` | List of logical interfaces for the instance. The number of logical interfaces will be the same as number of hardware bond/nic on the chosen network template. For the non-multivlan configurations (for eg, existing servers) that use existing default network template (bondaa-bondaa), both the Instance.networks field and the Instance.logical_interfaces fields will be filled to ensure backward compatibility. For the others, only Instance.logical_interfaces will be filled. |
| `loginInfo` | string | Output only. Text field about info for logging in. |
| `luns` | `array<Lun>` | Immutable. List of LUNs associated with this server. |
| `machineType` | string | Immutable. The server type. Available server types (https://cloud.google.com/bare-metal/docs/bms-planning#server_configurations) |
| `name` | string | Immutable. The resource name of this `Instance`. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. Format: `projects/{project}/locations/{location}/instances/{instance}` |
| `networkTemplate` | string | Instance network template name. For eg, bondaa-bondaa, bondab-nic, etc. Generally, the template name follows the syntax of "bond" or "nic". |
| `networks` | `array<Network>` | Output only. List of networks associated with this server. |
| `osImage` | string | The OS image currently installed on the server. |
| `pod` | string | Immutable. Pod name. Pod is an independent part of infrastructure. Instance can only be connected to the assets (networks, volumes) allocated in the same pod. |
| `sshKeys` | `array<string>` | Optional. List of SSH Keys used during instance provisioning. |
| `state` | string enum | Output only. The state of the server. Values: `STATE_UNSPECIFIED`, `PROVISIONING`, `RUNNING`, `DELETED`, `UPDATING`, `STARTING`, `STOPPING`, `SHUTDOWN`. |
| `updateTime` | string (google-datetime) | Output only. Update a time stamp. |
| `volumes` | `array<Volume>` | Input only. List of Volumes to attach to this Instance on creation. This field won't be populated in Get/List responses. |
| `workloadProfile` | string enum | The workload profile for the instance. Values: `WORKLOAD_PROFILE_UNSPECIFIED`, `WORKLOAD_PROFILE_GENERIC`, `WORKLOAD_PROFILE_HANA`. |

### `InstanceConfig` fields

| Field | Type | Description |
|---|---|---|
| `accountNetworksEnabled` | boolean | If true networks can be from different projects of the same vendor account. |
| `clientNetwork` | NetworkAddress | Client network address. Filled if InstanceConfig.multivlan_config is false. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `hyperthreading` | boolean | Whether the instance should be provisioned with Hyperthreading enabled. |
| `id` | string | A transient unique identifier to identify an instance within an ProvisioningConfig request. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `instanceType` | string | Instance type. Available types (https://cloud.google.com/bare-metal/docs/bms-planning#server_configurations) |
| `kmsKeyVersion` | string | Name of the KMS crypto key version used to encrypt the initial passwords. The key has to have ASYMMETRIC_DECRYPT purpose. |
| `logicalInterfaces` | `array<GoogleCloudBaremetalsolutionV2LogicalInterface>` | List of logical interfaces for the instance. The number of logical interfaces will be the same as number of hardware bond/nic on the chosen network template. Filled if InstanceConfig.multivlan_config is true. |
| `name` | string | The name of the instance config. |
| `networkConfig` | string enum | The type of network configuration on the instance. Values: `NETWORKCONFIG_UNSPECIFIED`, `SINGLE_VLAN`, `MULTI_VLAN`. |
| `networkTemplate` | string | Server network template name. Filled if InstanceConfig.multivlan_config is true. |
| `osImage` | string | OS image to initialize the instance. Available images (https://cloud.google.com/bare-metal/docs/bms-planning#server_configurations) |
| `privateNetwork` | NetworkAddress | Private network address, if any. Filled if InstanceConfig.multivlan_config is false. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `sshKeyNames` | `array<string>` | Optional. List of names of ssh keys used to provision the instance. |
| `userNote` | string | User note field, it can be used by customers to add additional information for the BMS Ops team . |

### `InstanceQuota` fields

| Field | Type | Description |
|---|---|---|
| `availableMachineCount` | integer (int32) | Number of machines than can be created for the given location and instance_type. |
| `gcpService` | string | The gcp service of the provisioning quota. |
| `instanceType` | string | Instance type. Deprecated: use gcp_service. REST JSON field name of the replacement (a separate field with its own type; see its row): `gcpService` (`gcp_service` in the description). |
| `location` | string | Location where the quota applies. |
| `name` | string | Output only. The name of the instance quota. |

### `IntakeVlanAttachment` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Identifier of the VLAN attachment. |
| `pairingKey` | string | Attachment pairing key. |

### `ListInstancesResponse` fields

| Field | Type | Description |
|---|---|---|
| `instances` | `array<Instance>` | The list of servers. |
| `nextPageToken` | string | A token identifying a page of results from the server. |
| `unreachable` | `array<string>` | Locations that could not be reached. |

### `ListLocationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `locations` | `array<Location>` | A list of locations that matches the specified filter in the request. |
| `nextPageToken` | string | The standard List next-page token. |

### `ListLunsResponse` fields

| Field | Type | Description |
|---|---|---|
| `luns` | `array<Lun>` | The list of luns. |
| `nextPageToken` | string | A token identifying a page of results from the server. |
| `unreachable` | `array<string>` | Locations that could not be reached. |

### `ListNetworkUsageResponse` fields

| Field | Type | Description |
|---|---|---|
| `networks` | `array<NetworkUsage>` | Networks with IPs. |

### `ListNetworksResponse` fields

| Field | Type | Description |
|---|---|---|
| `networks` | `array<Network>` | The list of networks. |
| `nextPageToken` | string | A token identifying a page of results from the server. |
| `unreachable` | `array<string>` | Locations that could not be reached. |

### `ListNfsSharesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token identifying a page of results from the server. |
| `nfsShares` | `array<NfsShare>` | The list of NFS shares. |
| `unreachable` | `array<string>` | Locations that could not be reached. |

### `ListOSImagesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Token to retrieve the next page of results, or empty if there are no more results in the list. |
| `osImages` | `array<OSImage>` | The OS images available. |

### `ListProvisioningQuotasResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Token to retrieve the next page of results, or empty if there are no more results in the list. |
| `provisioningQuotas` | `array<ProvisioningQuota>` | The provisioning quotas registered in this project. |

### `ListSSHKeysResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Token to retrieve the next page of results, or empty if there are no more results in the list. |
| `sshKeys` | `array<SSHKey>` | The SSH keys registered in the project. |

### `ListVolumeSnapshotsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token identifying a page of results from the server. |
| `unreachable` | `array<string>` | Locations that could not be reached. |
| `volumeSnapshots` | `array<VolumeSnapshot>` | The list of snapshots. |

### `ListVolumesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token identifying a page of results from the server. |
| `unreachable` | `array<string>` | Locations that could not be reached. |
| `volumes` | `array<Volume>` | The list of storage volumes. |

### `LoadInstanceAuthInfoResponse` fields

| Field | Type | Description |
|---|---|---|
| `sshKeys` | `array<SSHKey>` | List of ssh keys. |
| `userAccounts` | `map<string, UserAccount>` | Map of username to the user account info. |

### `Location` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | The friendly name for this location, typically a nearby city name. For example, "Tokyo". |
| `labels` | `map<string, string>` | Cross-service attributes for the location. For example {"cloud.googleapis.com/region": "us-east1"} |
| `locationId` | string | The canonical id for this location. For example: `"us-east1"`. |
| `metadata` | `map<string, any>` | Service-specific metadata. For example the available capacity at the given location. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | Resource name for the location, which may vary between implementations. For example: `"projects/example-project/locations/us-east1"` |

### `LogicalNetworkInterface` fields

| Field | Type | Description |
|---|---|---|
| `defaultGateway` | boolean | Whether this interface is the default gateway for the instance. Only one interface can be the default gateway for the instance. |
| `id` | string | An identifier for the `Network`, generated by the backend. |
| `ipAddress` | string | IP address in the network |
| `network` | string | Name of the network |
| `networkType` | string enum | Type of network. Values: `TYPE_UNSPECIFIED`, `CLIENT`, `PRIVATE`. |

### `Lun` fields

| Field | Type | Description |
|---|---|---|
| `bootLun` | boolean | Display if this LUN is a boot LUN. |
| `expireTime` | string (google-datetime) | Output only. Time after which LUN will be fully deleted. It is filled only for LUNs in COOL_OFF state. |
| `id` | string | An identifier for the LUN, generated by the backend. |
| `instances` | `array<string>` | Output only. Instances this Lun is attached to. |
| `multiprotocolType` | string enum | The LUN multiprotocol type ensures the characteristics of the LUN are optimized for each operating system. Values: `MULTIPROTOCOL_TYPE_UNSPECIFIED`, `LINUX`. |
| `name` | string | Output only. The name of the LUN. |
| `shareable` | boolean | Display if this LUN can be shared between multiple physical servers. |
| `sizeGb` | string (int64) | The size of this LUN, in GiB. |
| `state` | string enum | The state of this storage volume. Values: `STATE_UNSPECIFIED`, `CREATING`, `UPDATING`, `READY`, `DELETING`, `COOL_OFF`. |
| `storageType` | string enum | The storage type for this LUN. Values: `STORAGE_TYPE_UNSPECIFIED`, `SSD`, `HDD`. |
| `storageVolume` | string | Display the storage volume for this LUN. |
| `wwid` | string | The WWID for this LUN. |

### `LunRange` fields

| Field | Type | Description |
|---|---|---|
| `quantity` | integer (int32) | Number of LUNs to create. |
| `sizeGb` | integer (int32) | The requested size of each LUN, in GB. |

### `Network` fields

| Field | Type | Description |
|---|---|---|
| `cidr` | string | The cidr of the Network. |
| `gatewayIp` | string | Output only. Gateway ip address. |
| `id` | string | An identifier for the `Network`, generated by the backend. |
| `ipAddress` | string | IP address configured. |
| `jumboFramesEnabled` | boolean | Whether network uses standard frames or jumbo ones. |
| `labels` | `map<string, string>` | Labels as key value pairs. |
| `macAddress` | `array<string>` | List of physical interfaces. |
| `mountPoints` | `array<NetworkMountPoint>` | Input only. List of mount points to attach the network to. |
| `name` | string | Output only. The resource name of this `Network`. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. Format: `projects/{project}/locations/{location}/networks/{network}` |
| `pod` | string | Immutable. Pod name. Pod is an independent part of infrastructure. Network can only be connected to the assets (instances, nfsshares) allocated in the same pod. |
| `reservations` | `array<NetworkAddressReservation>` | List of IP address reservations in this network. When updating this field, an error will be generated if a reservation conflicts with an IP address already allocated to a physical server. |
| `servicesCidr` | string | IP range for reserved for services (e.g. NFS). |
| `state` | string enum | The Network state. Values: `STATE_UNSPECIFIED`, `PROVISIONING`, `PROVISIONED`, `DEPROVISIONING`, `UPDATING`. |
| `type` | string enum | The type of this network. Values: `TYPE_UNSPECIFIED`, `CLIENT`, `PRIVATE`. |
| `vlanId` | string | The vlan id of the Network. |
| `vrf` | VRF | The Vrf for the Network. Use this only if a new Vrf needs to be created. |
| `vrfAttachment` | string | Optional. The name of a pre-existing Vrf that the network should be attached to. Format is `vrfs/{vrf}`. |

### `NetworkAddress` fields

| Field | Type | Description |
|---|---|---|
| `address` | string | IPv4 address to be assigned to the server. |
| `existingNetworkId` | string | Name of the existing network to use. |
| `networkId` | string | Id of the network to use, within the same ProvisioningConfig request. |

### `NetworkAddressReservation` fields

| Field | Type | Description |
|---|---|---|
| `endAddress` | string | The last address of this reservation block, inclusive. I.e., for cases when reservations are only single addresses, end_address and start_address will be the same. Must be specified as a single IPv4 address, e.g. 10.1.2.2. |
| `note` | string | A note about this reservation, intended for human consumption. |
| `startAddress` | string | The first address of this reservation block. Must be specified as a single IPv4 address, e.g. 10.1.2.2. |

### `NetworkConfig` fields

| Field | Type | Description |
|---|---|---|
| `bandwidth` | string enum | Interconnect bandwidth. Set only when type is CLIENT. Values: `BANDWIDTH_UNSPECIFIED`, `BW_1_GBPS`, `BW_2_GBPS`, `BW_5_GBPS`, `BW_10_GBPS`. |
| `cidr` | string | CIDR range of the network. |
| `gcpService` | string | The GCP service of the network. Available gcp_service are in https://cloud.google.com/bare-metal/docs/bms-planning. |
| `id` | string | A transient unique identifier to identify a volume within an ProvisioningConfig request. |
| `jumboFramesEnabled` | boolean | The JumboFramesEnabled option for customer to set. |
| `name` | string | Output only. The name of the network config. |
| `serviceCidr` | string enum | Service CIDR, if any. Values: `SERVICE_CIDR_UNSPECIFIED`, `DISABLED`, `HIGH_26`, `HIGH_27`, `HIGH_28`. |
| `type` | string enum | The type of this network, either Client or Private. Values: `TYPE_UNSPECIFIED`, `CLIENT`, `PRIVATE`. |
| `userNote` | string | User note field, it can be used by customers to add additional information for the BMS Ops team . |
| `vlanAttachments` | `array<IntakeVlanAttachment>` | List of VLAN attachments. As of now there are always 2 attachments, but it is going to change in the future (multi vlan). Use only one of vlan_attachments or vrf |
| `vlanSameProject` | boolean | Whether the VLAN attachment pair is located in the same project. |
| `vrf` | string | Optional. The name of a pre-existing Vrf that the network should be attached to. Format is `vrfs/{vrf}`. If vrf is specified, vlan_attachments must be empty. |

### `NetworkMountPoint` fields

| Field | Type | Description |
|---|---|---|
| `defaultGateway` | boolean | Network should be a default gateway. |
| `instance` | string | Instance to attach network to. |
| `ipAddress` | string | Ip address of the server. |
| `logicalInterface` | string | Logical interface to detach from. |

### `NetworkUsage` fields

| Field | Type | Description |
|---|---|---|
| `network` | Network | Network. |
| `usedIps` | `array<string>` | All used IP addresses in this network. |

### `NfsExport` fields

| Field | Type | Description |
|---|---|---|
| `allowDev` | boolean | Allow dev flag in NfsShare AllowedClientsRequest. |
| `allowSuid` | boolean | Allow the setuid flag. |
| `cidr` | string | A CIDR range. |
| `machineId` | string | Either a single machine, identified by an ID, or a comma-separated list of machine IDs. |
| `networkId` | string | Network to use to publish the export. |
| `noRootSquash` | boolean | Disable root squashing, which is a feature of NFS. Root squash is a special mapping of the remote superuser (root) identity when using identity authentication. |
| `permissions` | string enum | Export permissions. Values: `PERMISSIONS_UNSPECIFIED`, `READ_ONLY`, `READ_WRITE`. |

### `NfsShare` fields

| Field | Type | Description |
|---|---|---|
| `allowedClients` | `array<AllowedClient>` | List of allowed access points. |
| `id` | string | Output only. An identifier for the NFS share, generated by the backend. This is the same value as nfs_share_id and will replace it in the future. |
| `labels` | `map<string, string>` | Labels as key value pairs. |
| `name` | string | Immutable. The name of the NFS share. |
| `nfsShareId` | string | Output only. An identifier for the NFS share, generated by the backend. This field will be deprecated in the future, use `id` instead. |
| `pod` | string | Immutable. Pod name. Pod is an independent part of infrastructure. NFSShare can only be connected to the assets (networks, instances) allocated in the same pod. |
| `requestedSizeGib` | string (int64) | The requested size, in GiB. |
| `state` | string enum | Output only. The state of the NFS share. Values: `STATE_UNSPECIFIED`, `PROVISIONED`, `CREATING`, `UPDATING`, `DELETING`. |
| `storageType` | string enum | Immutable. The storage type of the underlying volume. Values: `STORAGE_TYPE_UNSPECIFIED`, `SSD`, `HDD`. |
| `volume` | string | Output only. The underlying volume of the share. Created automatically during provisioning. |

### `OSImage` fields

| Field | Type | Description |
|---|---|---|
| `applicableInstanceTypes` | `array<string>` | Instance types this image is applicable to. Available types (https://cloud.google.com/bare-metal/docs/bms-planning#server_configurations) |
| `code` | string | OS Image code. |
| `description` | string | OS Image description. |
| `name` | string | Output only. OS Image's unique name. |
| `supportedNetworkTemplates` | `array<string>` | Network templates that can be used with this OS Image. |

### `Operation` fields

| Field | Type | Description |
|---|---|---|
| `done` | boolean | If the value is `false`, it means the operation is still in progress. If `true`, the operation is completed, and either `error` or `response` is available. |
| `error` | Status | The error result of the operation in case of failure or cancellation. |
| `metadata` | `map<string, any>` | Service-specific metadata associated with the operation. It typically contains progress information and common metadata such as create time. Some services might not provide such metadata. Any method that returns a long-running operation should document the metadata type, if any. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | The server-assigned name, which is only unique within the same service that originally returns it. If you use the default HTTP mapping, the `name` should be a resource name ending with `operations/{unique_id}`. |
| `response` | `map<string, any>` | The normal, successful response of the operation. If the original method returns no data on success, such as `Delete`, the response is `google.protobuf.Empty`. If the original method is standard `Get`/`Create`/`Update`, the response should be the resource. For other methods, the response should have the type `XxxResponse`, where `Xxx` is the original method name. For example, if the original method name is `TakeSnapshot()`, the inferred response type is `TakeSnapshotResponse`. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |

### `ProvisioningConfig` fields

| Field | Type | Description |
|---|---|---|
| `cloudConsoleUri` | string | Output only. URI to Cloud Console UI view of this provisioning config. |
| `customId` | string | Optional. The user-defined identifier of the provisioning config. |
| `email` | string | Email provided to send a confirmation with provisioning config to. Deprecated in favour of email field in request messages. |
| `handoverServiceAccount` | string | A service account to enable customers to access instance credentials upon handover. |
| `instances` | `array<InstanceConfig>` | Instances to be created. |
| `location` | string | Optional. Location name of this ProvisioningConfig. It is optional only for Intake UI transition period. |
| `name` | string | Output only. The system-generated name of the provisioning config. This follows the UUID format. |
| `networks` | `array<NetworkConfig>` | Networks to be created. |
| `pod` | string | Optional. Pod name. Pod is an independent part of infrastructure. Instance can be connected to the assets (networks, volumes, nfsshares) allocated in the same pod only. |
| `state` | string enum | Output only. State of ProvisioningConfig. Values: `STATE_UNSPECIFIED`, `DRAFT`, `SUBMITTED`, `PROVISIONING`, `PROVISIONED`, `VALIDATED`, `CANCELLED`, `FAILED`. |
| `statusMessage` | string | Optional status messages associated with the FAILED state. |
| `ticketId` | string | A generated ticket id to track provisioning request. |
| `updateTime` | string (google-datetime) | Output only. Last update timestamp. |
| `volumes` | `array<VolumeConfig>` | Volumes to be created. |
| `vpcScEnabled` | boolean | If true, VPC SC is enabled for the cluster. |

### `ProvisioningQuota` fields

| Field | Type | Description |
|---|---|---|
| `assetType` | string enum | The asset type of this provisioning quota. Values: `ASSET_TYPE_UNSPECIFIED`, `ASSET_TYPE_SERVER`, `ASSET_TYPE_STORAGE`, `ASSET_TYPE_NETWORK`. |
| `availableCount` | integer (int32) | The available count of the provisioning quota. |
| `gcpService` | string | The gcp service of the provisioning quota. |
| `instanceQuota` | InstanceQuota | Instance quota. |
| `location` | string | The specific location of the provisioining quota. |
| `name` | string | Output only. The name of the provisioning quota. |
| `networkBandwidth` | string (int64) | Network bandwidth, Gbps |
| `serverCount` | string (int64) | Server count. |
| `storageGib` | string (int64) | Storage size (GB). |

### `QosPolicy` fields

| Field | Type | Description |
|---|---|---|
| `bandwidthGbps` | number (double) | The bandwidth permitted by the QOS policy, in gbps. |

### `ReimageInstanceRequest` fields

| Field | Type | Description |
|---|---|---|
| `kmsKeyVersion` | string | Optional. Name of the KMS crypto key version used to encrypt the initial passwords. The key has to have ASYMMETRIC_DECRYPT purpose. Format is `projects/{project}/locations/{location}/keyRings/{keyring}/cryptoKeys/{key}/cryptoKeyVersions/{version}`. |
| `osImage` | string | Required. The OS image code of the image which will be used in the reimage operation. |
| `sshKeys` | `array<string>` | Optional. List of SSH Keys used during reimaging an instance. |

### `RenameInstanceRequest` fields

| Field | Type | Description |
|---|---|---|
| `newInstanceId` | string | Required. The new `id` of the instance. |

### `RenameNetworkRequest` fields

| Field | Type | Description |
|---|---|---|
| `newNetworkId` | string | Required. The new `id` of the network. |

### `RenameNfsShareRequest` fields

| Field | Type | Description |
|---|---|---|
| `newNfsshareId` | string | Required. The new `id` of the nfsshare. |

### `RenameVolumeRequest` fields

| Field | Type | Description |
|---|---|---|
| `newVolumeId` | string | Required. The new `id` of the volume. |

### `ResizeVolumeRequest` fields

| Field | Type | Description |
|---|---|---|
| `sizeGib` | string (int64) | New Volume size, in GiB. |

### `SSHKey` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Output only. The name of this SSH key. Currently, the only valid value for the location is "global". |
| `publicKey` | string | The public SSH key. This must be in OpenSSH .authorized_keys format. |

### `ServerNetworkTemplate` fields

| Field | Type | Description |
|---|---|---|
| `applicableInstanceTypes` | `array<string>` | Instance types this template is applicable to. |
| `logicalInterfaces` | `array<GoogleCloudBaremetalsolutionV2ServerNetworkTemplateLogicalInterface>` | Logical interfaces. |
| `name` | string | Output only. Template's unique name. The full resource name follows the pattern: `projects/{project}/locations/{location}/serverNetworkTemplate/{server_network_template}` Generally, the {server_network_template} follows the syntax of "bond" or "nic". |

### `SnapshotReservationDetail` fields

| Field | Type | Description |
|---|---|---|
| `reservedSpaceGib` | string (int64) | The space on this storage volume reserved for snapshots, shown in GiB. |
| `reservedSpacePercent` | integer (int32) | Percent of the total Volume size reserved for snapshot copies. Enabling snapshots requires reserving 20% or more of the storage volume space for snapshots. Maximum reserved space for snapshots is 40%. Setting this field will effectively set snapshot_enabled to true. |
| `reservedSpaceRemainingGib` | string (int64) | The amount, in GiB, of available space in this storage volume's reserved snapshot space. |
| `reservedSpaceUsedPercent` | integer (int32) | The percent of snapshot space on this storage volume actually being used by the snapshot copies. This value might be higher than 100% if the snapshot copies have overflowed into the data portion of the storage volume. |

### `Status` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

### `SubmitProvisioningConfigRequest` fields

| Field | Type | Description |
|---|---|---|
| `email` | string | Optional. Email provided to send a confirmation with provisioning config to. |
| `provisioningConfig` | ProvisioningConfig | Required. The ProvisioningConfig to create. |

### `SubmitProvisioningConfigResponse` fields

| Field | Type | Description |
|---|---|---|
| `provisioningConfig` | ProvisioningConfig | The submitted provisioning config. |

### `UserAccount` fields

| Field | Type | Description |
|---|---|---|
| `encryptedPassword` | string | Encrypted initial password value. |
| `kmsKeyVersion` | string | KMS CryptoKey Version used to encrypt the password. |

### `VRF` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | The name of the VRF. |
| `qosPolicy` | QosPolicy | The QOS policy applied to this VRF. The value is only meaningful when all the vlan attachments have the same QoS. This field should not be used for new integrations, use vlan attachment level qos instead. The field is left for backward-compatibility. |
| `state` | string enum | The possible state of VRF. Values: `STATE_UNSPECIFIED`, `PROVISIONING`, `PROVISIONED`. |
| `vlanAttachments` | `array<VlanAttachment>` | The list of VLAN attachments for the VRF. |

### `VlanAttachment` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Immutable. The identifier of the attachment within vrf. |
| `interconnectAttachment` | string | Optional. The name of the vlan attachment within vrf. This is of the form projects/{project_number}/regions/{region}/interconnectAttachments/{interconnect_attachment} |
| `pairingKey` | string | Input only. Pairing key. |
| `peerIp` | string | The peer IP of the attachment. |
| `peerVlanId` | string (int64) | The peer vlan ID of the attachment. |
| `qosPolicy` | QosPolicy | The QOS policy applied to this VLAN attachment. This value should be preferred to using qos at vrf level. |
| `routerIp` | string | The router IP of the attachment. |

### `Volume` fields

| Field | Type | Description |
|---|---|---|
| `attached` | boolean | Output only. Is the Volume attached at at least one instance. This field is a lightweight counterpart of `instances` field. It is filled in List responses as well. |
| `autoGrownSizeGib` | string (int64) | The size, in GiB, that this storage volume has expanded as a result of an auto grow policy. In the absence of auto-grow, the value is 0. |
| `bootVolume` | boolean | Output only. Whether this volume is a boot volume. A boot volume is one which contains a boot LUN. |
| `currentSizeGib` | string (int64) | The current size of this storage volume, in GiB, including space reserved for snapshots. This size might be different than the requested size if the storage volume has been configured with auto grow or auto shrink. |
| `emergencySizeGib` | string (int64) | Additional emergency size that was requested for this Volume, in GiB. current_size_gib includes this value. |
| `expireTime` | string (google-datetime) | Output only. Time after which volume will be fully deleted. It is filled only for volumes in COOLOFF state. |
| `id` | string | An identifier for the `Volume`, generated by the backend. |
| `instances` | `array<string>` | Output only. Instances this Volume is attached to. This field is set only in Get requests. |
| `labels` | `map<string, string>` | Labels as key value pairs. |
| `maxSizeGib` | string (int64) | Maximum size volume can be expanded to in case of evergency, in GiB. |
| `name` | string | Output only. The resource name of this `Volume`. Resource names are schemeless URIs that follow the conventions in https://cloud.google.com/apis/design/resource_names. Format: `projects/{project}/locations/{location}/volumes/{volume}` |
| `notes` | string | Input only. User-specified notes for new Volume. Used to provision Volumes that require manual intervention. |
| `originallyRequestedSizeGib` | string (int64) | Originally requested size, in GiB. |
| `performanceTier` | string enum | Immutable. Performance tier of the Volume. Default is SHARED. Values: `VOLUME_PERFORMANCE_TIER_UNSPECIFIED`, `VOLUME_PERFORMANCE_TIER_SHARED`, `VOLUME_PERFORMANCE_TIER_ASSIGNED`, `VOLUME_PERFORMANCE_TIER_HT`, `VOLUME_PERFORMANCE_TIER_QOS2_PERFORMANCE`. |
| `pod` | string | Immutable. Pod name. Pod is an independent part of infrastructure. Volume can only be connected to the instances allocated in the same pod. |
| `protocol` | string enum | Output only. Storage protocol for the Volume. Values: `PROTOCOL_UNSPECIFIED`, `FIBRE_CHANNEL`, `NFS`. |
| `remainingSpaceGib` | string (int64) | The space remaining in the storage volume for new LUNs, in GiB, excluding space reserved for snapshots. |
| `requestedSizeGib` | string (int64) | The requested size of this storage volume, in GiB. |
| `snapshotAutoDeleteBehavior` | string enum | The behavior to use when snapshot reserved space is full. Values: `SNAPSHOT_AUTO_DELETE_BEHAVIOR_UNSPECIFIED`, `DISABLED`, `OLDEST_FIRST`, `NEWEST_FIRST`. |
| `snapshotEnabled` | boolean | Whether snapshots are enabled. |
| `snapshotReservationDetail` | SnapshotReservationDetail | Details about snapshot space reservation and usage on the storage volume. |
| `state` | string enum | The state of this storage volume. Values: `STATE_UNSPECIFIED`, `CREATING`, `READY`, `DELETING`, `UPDATING`, `COOL_OFF`. |
| `storageType` | string enum | The storage type for this volume. Values: `STORAGE_TYPE_UNSPECIFIED`, `SSD`, `HDD`. |
| `workloadProfile` | string enum | The workload profile for the volume. Values: `WORKLOAD_PROFILE_UNSPECIFIED`, `GENERIC`, `HANA`. |

### `VolumeConfig` fields

| Field | Type | Description |
|---|---|---|
| `gcpService` | string | The GCP service of the storage volume. Available gcp_service are in https://cloud.google.com/bare-metal/docs/bms-planning. |
| `id` | string | A transient unique identifier to identify a volume within an ProvisioningConfig request. |
| `lunRanges` | `array<LunRange>` | LUN ranges to be configured. Set only when protocol is PROTOCOL_FC. |
| `machineIds` | `array<string>` | Machine ids connected to this volume. Set only when protocol is PROTOCOL_FC. |
| `name` | string | Output only. The name of the volume config. |
| `nfsExports` | `array<NfsExport>` | NFS exports. Set only when protocol is PROTOCOL_NFS. |
| `performanceTier` | string enum | Performance tier of the Volume. Default is SHARED. Values: `VOLUME_PERFORMANCE_TIER_UNSPECIFIED`, `VOLUME_PERFORMANCE_TIER_SHARED`, `VOLUME_PERFORMANCE_TIER_ASSIGNED`, `VOLUME_PERFORMANCE_TIER_HT`, `VOLUME_PERFORMANCE_TIER_QOS2_PERFORMANCE`. |
| `protocol` | string enum | Volume protocol. Values: `PROTOCOL_UNSPECIFIED`, `PROTOCOL_FC`, `PROTOCOL_NFS`. |
| `sizeGb` | integer (int32) | The requested size of this volume, in GB. |
| `snapshotsEnabled` | boolean | Whether snapshots should be enabled. |
| `type` | string enum | The type of this Volume. Values: `TYPE_UNSPECIFIED`, `FLASH`, `DISK`. |
| `userNote` | string | User note field, it can be used by customers to add additional information for the BMS Ops team . |

### `VolumeSnapshot` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The creation time of the snapshot. |
| `description` | string | The description of the snapshot. |
| `id` | string | Output only. An identifier for the snapshot, generated by the backend. |
| `name` | string | The name of the snapshot. |
| `storageVolume` | string | Output only. The name of the volume which this snapshot belongs to. |
| `type` | string enum | Output only. The type of the snapshot which indicates whether it was scheduled or manual/ad-hoc. Values: `SNAPSHOT_TYPE_UNSPECIFIED`, `AD_HOC`, `SCHEDULED`. |

## Notes

- Generated from the Discovery document(s) v2 of `baremetalsolution` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/baremetalsolution.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v2 (revision 20260805) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/baremetalsolution.v2.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Corrected from the official docs (the Discovery text above is verbatim): the `ListOSImagesResponse` schema is described as "Request for getting all available OS images.", but it is the response message of `baremetalsolution.projects.locations.osImages.list` (the method's `response` in the Discovery document), not a request.
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- Deprecated: `GoogleCloudBaremetalsolutionV2LogicalInterface.interfaceIndex` (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `InstanceConfig.clientNetwork` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `InstanceConfig.id` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `InstanceConfig.privateNetwork` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `InstanceQuota.instanceType` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: use gcp_service." REST JSON field name of the replacement (a separate field with its own type; see its row): `gcpService` (`gcp_service` in the description).
- Deprecated: `ProvisioningConfig.email` (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Deprecated in favour of email field in request messages."
- Source: https://baremetalsolution.googleapis.com/$discovery/rest?version=v2 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
