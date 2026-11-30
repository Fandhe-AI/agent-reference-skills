---
source:
  - https://vmmigration.googleapis.com/$discovery/rest?version=v1
  - https://vmmigration.googleapis.com/$discovery/rest?version=v1alpha1
---

# VM Migration API message schemas (vmmigration) (part 2/2)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/vmmigration/`.

### `VmUtilizationMetrics`

- Utilization metrics values for a single VM.
- Version: v1

### `VmUtilizationMetrics` (v1alpha1)

- Utilization metrics values for a single VM.
- Version: v1alpha1

### `VmwareDiskDetails`

- The details of a Vmware VM disk.
- Version: v1 (same fields in v1alpha1)

### `VmwareSourceDetails`

- VmwareSourceDetails message describes a specific source details for the vmware source type.
- Version: v1 (same fields in v1alpha1)

### `VmwareSourceVmDetails`

- Represent the source Vmware VM details.
- Version: v1 (same fields in v1alpha1)

### `VmwareVmDetails`

- VmwareVmDetails describes a VM in vCenter.
- Version: v1

### `VmwareVmDetails` (v1alpha1)

- VmwareVmDetails describes a VM in vCenter.
- Version: v1alpha1

### `VmwareVmsDetails`

- VmwareVmsDetails describes VMs in vCenter.
- Version: v1 (same fields in v1alpha1)

### Shape of `VmUtilizationMetrics`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "cpuAveragePercent": "integer (int32)",
  "cpuMaxPercent": "integer (int32)",
  "diskIoRateAverageKbps": "string (int64)",
  "diskIoRateMaxKbps": "string (int64)",
  "memoryAveragePercent": "integer (int32)",
  "memoryMaxPercent": "integer (int32)",
  "networkThroughputAverageKbps": "string (int64)",
  "networkThroughputMaxKbps": "string (int64)"
}
```

### Example `VmUtilizationMetrics` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "cpuAveragePercent": 0,
  "cpuMaxPercent": 0,
  "diskIoRateAverageKbps": "0",
  "diskIoRateMaxKbps": "0",
  "memoryAveragePercent": 0,
  "memoryMaxPercent": 0,
  "networkThroughputAverageKbps": "0",
  "networkThroughputMaxKbps": "0"
}
```

## Options / Props

### `VmUtilizationMetrics` fields

| Field | Type | Description |
|---|---|---|
| `cpuAveragePercent` | integer (int32) | Average CPU usage, percent. |
| `cpuMaxPercent` | integer (int32) | Max CPU usage, percent. |
| `diskIoRateAverageKbps` | string (int64) | Average disk IO rate, in kilobytes per second. |
| `diskIoRateMaxKbps` | string (int64) | Max disk IO rate, in kilobytes per second. |
| `memoryAveragePercent` | integer (int32) | Average memory usage, percent. |
| `memoryMaxPercent` | integer (int32) | Max memory usage, percent. |
| `networkThroughputAverageKbps` | string (int64) | Average network throughput (combined transmit-rates and receive-rates), in kilobytes per second. |
| `networkThroughputMaxKbps` | string (int64) | Max network throughput (combined transmit-rates and receive-rates), in kilobytes per second. |

### `VmUtilizationMetrics` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `cpuAverage` | integer (int32) | Average CPU usage, percent. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `cpuAveragePercent` | integer (int32) | Average CPU usage, percent. |
| `cpuMax` | integer (int32) | Max CPU usage, percent. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `cpuMaxPercent` | integer (int32) | Max CPU usage, percent. |
| `diskIoRateAverage` | string (int64) | Average disk IO rate, in kilobytes per second. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `diskIoRateAverageKbps` | string (int64) | Average disk IO rate, in kilobytes per second. |
| `diskIoRateMax` | string (int64) | Max disk IO rate, in kilobytes per second. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `diskIoRateMaxKbps` | string (int64) | Max disk IO rate, in kilobytes per second. |
| `memoryAverage` | integer (int32) | Average memory usage, percent. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `memoryAveragePercent` | integer (int32) | Average memory usage, percent. |
| `memoryMax` | integer (int32) | Max memory usage, percent. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `memoryMaxPercent` | integer (int32) | Max memory usage, percent. |
| `networkThroughputAverage` | string (int64) | Average network throughput (combined transmit-rates and receive-rates), in kilobytes per second. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `networkThroughputAverageKbps` | string (int64) | Average network throughput (combined transmit-rates and receive-rates), in kilobytes per second. |
| `networkThroughputMax` | string (int64) | Max network throughput (combined transmit-rates and receive-rates), in kilobytes per second. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `networkThroughputMaxKbps` | string (int64) | Max network throughput (combined transmit-rates and receive-rates), in kilobytes per second. |

### `VmwareDiskDetails` fields

| Field | Type | Description |
|---|---|---|
| `diskNumber` | integer (int32) | Output only. The ordinal number of the disk. |
| `label` | string | Output only. The disk label. |
| `sizeGb` | string (int64) | Output only. Size in GB. |

### `VmwareSourceDetails` fields

| Field | Type | Description |
|---|---|---|
| `password` | string | Input only. The credentials password. This is write only and can not be read in a GET operation. |
| `resolvedVcenterHost` | string | The hostname of the vcenter. |
| `thumbprint` | string | The thumbprint representing the certificate for the vcenter. |
| `username` | string | The credentials username. |
| `vcenterIp` | string | The ip address of the vcenter this Source represents. |

### `VmwareSourceVmDetails` fields

| Field | Type | Description |
|---|---|---|
| `architecture` | string enum | Output only. The VM architecture. Values: `VM_ARCHITECTURE_UNSPECIFIED`, `VM_ARCHITECTURE_X86_FAMILY`, `VM_ARCHITECTURE_ARM64`. |
| `committedStorageBytes` | string (int64) | Output only. The total size of the disks being migrated in bytes. |
| `disks` | `array<VmwareDiskDetails>` | Output only. The disks attached to the source VM. |
| `firmware` | string enum | Output only. The firmware type of the source VM. Values: `FIRMWARE_UNSPECIFIED`, `EFI`, `BIOS`. |
| `vmCapabilitiesInfo` | VmCapabilities | Output only. Information about VM capabilities needed for some Compute Engine features. |

### `VmwareVmDetails` fields

| Field | Type | Description |
|---|---|---|
| `architecture` | string enum | Output only. The CPU architecture. Values: `VM_ARCHITECTURE_UNSPECIFIED`, `VM_ARCHITECTURE_X86_FAMILY`, `VM_ARCHITECTURE_ARM64`. |
| `bootOption` | string enum | Output only. The VM Boot Option. Values: `BOOT_OPTION_UNSPECIFIED`, `EFI`, `BIOS`. |
| `committedStorageMb` | string (int64) | The total size of the storage allocated to the VM in MB. |
| `cpuCount` | integer (int32) | The number of cpus in the VM. |
| `datacenterDescription` | string | The descriptive name of the vCenter's datacenter this VM is contained in. |
| `datacenterId` | string | The id of the vCenter's datacenter this VM is contained in. |
| `diskCount` | integer (int32) | The number of disks the VM has. |
| `displayName` | string | The display name of the VM. Note that this is not necessarily unique. |
| `guestDescription` | string | The VM's OS. See for example https://vdc-repo.vmware.com/vmwb-repository/dcr-public/da47f910-60ac-438b-8b9b-6122f4d14524/16b7274a-bf8b-4b4c-a05e-746f2aa93c8c/doc/vim.vm.GuestOsDescriptor.GuestOsIdentifier.html for types of strings this might hold. |
| `memoryMb` | integer (int32) | The size of the memory of the VM in MB. |
| `powerState` | string enum | The power state of the VM at the moment list was taken. Values: `POWER_STATE_UNSPECIFIED`, `ON`, `OFF`, `SUSPENDED`. |
| `uuid` | string | The unique identifier of the VM in vCenter. |
| `vmId` | string | The VM's id in the source (note that this is not the MigratingVm's id). This is the moref id of the VM. |

### `VmwareVmDetails` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `architecture` | string enum | Output only. The CPU architecture. Values: `VM_ARCHITECTURE_UNSPECIFIED`, `VM_ARCHITECTURE_X86_FAMILY`, `VM_ARCHITECTURE_ARM64`. |
| `bootOption` | string enum | Output only. The VM Boot Option. Values: `BOOT_OPTION_UNSPECIFIED`, `EFI`, `BIOS`. |
| `committedStorage` | string (int64) | The total size of the storage allocated to the VM in MB. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `committedStorageMb` | string (int64) | The total size of the storage allocated to the VM in MB. |
| `cpuCount` | integer (int32) | The number of cpus in the VM. |
| `datacenterDescription` | string | The descriptive name of the vCenter's datacenter this VM is contained in. |
| `datacenterId` | string | The id of the vCenter's datacenter this VM is contained in. |
| `diskCount` | integer (int32) | The number of disks the VM has. |
| `displayName` | string | The display name of the VM. Note that this is not necessarily unique. |
| `guestDescription` | string | The VM's OS. See for example https://vdc-repo.vmware.com/vmwb-repository/dcr-public/da47f910-60ac-438b-8b9b-6122f4d14524/16b7274a-bf8b-4b4c-a05e-746f2aa93c8c/doc/vim.vm.GuestOsDescriptor.GuestOsIdentifier.html for types of strings this might hold. |
| `memoryMb` | integer (int32) | The size of the memory of the VM in MB. |
| `powerState` | string enum | The power state of the VM at the moment list was taken. Values: `POWER_STATE_UNSPECIFIED`, `ON`, `OFF`, `SUSPENDED`. |
| `uuid` | string | The unique identifier of the VM in vCenter. |
| `vmId` | string | The VM's id in the source (note that this is not the MigratingVm's id). This is the moref id of the VM. |

### `VmwareVmsDetails` fields

| Field | Type | Description |
|---|---|---|
| `details` | `array<VmwareVmDetails>` (definitions by version: [`VmwareVmDetails` (v1)](#vmwarevmdetails), [`VmwareVmDetails` (v1alpha1)](#vmwarevmdetails-v1alpha1)) | The details of the vmware VMs. |

## Notes

- Generated from the Discovery document(s) v1, v1alpha1 of `vmmigration` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/vmmigration.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260521) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/vmmigration.v1.json, v1alpha1 (revision 20260521) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/vmmigration.v1alpha1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Deprecated: `VmUtilizationMetrics.cpuAverage` (v1alpha1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `VmUtilizationMetrics.cpuMax` (v1alpha1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `VmUtilizationMetrics.diskIoRateAverage` (v1alpha1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `VmUtilizationMetrics.diskIoRateMax` (v1alpha1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `VmUtilizationMetrics.memoryAverage` (v1alpha1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `VmUtilizationMetrics.memoryMax` (v1alpha1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `VmUtilizationMetrics.networkThroughputAverage` (v1alpha1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `VmUtilizationMetrics.networkThroughputMax` (v1alpha1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `VmwareVmDetails.committedStorage` (v1alpha1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Source: https://vmmigration.googleapis.com/$discovery/rest?version=v1, https://vmmigration.googleapis.com/$discovery/rest?version=v1alpha1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
