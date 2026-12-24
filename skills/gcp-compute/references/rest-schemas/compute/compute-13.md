---
source:
  - https://compute.googleapis.com/$discovery/rest?version=v1
  - https://compute.googleapis.com/$discovery/rest?version=preview
  - https://compute.googleapis.com/$discovery/rest?version=beta
  - https://compute.googleapis.com/$discovery/rest?version=alpha
---

# Compute Engine API message schemas (compute) (part 13/15)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/compute/`.

### `ShareSettingsFolderConfig`

- Config for each folder in the share settings.
- Version: beta (same fields in alpha)

### `ShareSettingsProjectConfig`

- Config for each project in the share settings.
- Version: v1 (same fields in preview, beta, alpha)

### `ShieldedInstanceConfig`

- A set of Shielded Instance options.
- Version: v1 (same fields in preview, beta, alpha)

### `ShieldedInstanceIdentity`

- A Shielded Instance Identity.
- Version: v1 (same fields in preview, beta, alpha)

### `ShieldedInstanceIdentityEntry`

- A Shielded Instance Identity Entry.
- Version: v1 (same fields in preview, beta, alpha)

### `ShieldedInstanceIntegrityPolicy`

- The policy describes the baseline against which Instance boot integrity is measured.
- Version: v1 (same fields in preview, beta, alpha)

### `ShieldedVmConfig`

- A set of Shielded VM options.
- Version: beta (same fields in alpha)

### `ShieldedVmIdentity`

- A Shielded VM Identity.
- Version: beta (same fields in alpha)

### `ShieldedVmIdentityEntry`

- A Shielded Instance Identity Entry.
- Version: beta (same fields in alpha)

### `ShieldedVmIntegrityPolicy`

- The policy describes the baseline against which VM instance boot integrity is measured.
- Version: beta (same fields in alpha)

### `SignedUrlKey`

- Represents a customer-supplied Signing Key used by Cloud CDN Signed URLs
- Version: v1 (same fields in preview, beta, alpha)

### `Snapshot`

- Represents a Persistent Disk Snapshot resource. You can use snapshots to back up data on a regular interval. For more information, read Creating persistent disk snapshots.
- Version: v1 (same fields in preview, beta)

### `Snapshot` (alpha)

- Represents a Persistent Disk Snapshot resource. You can use snapshots to back up data on a regular interval. For more information, read Creating persistent disk snapshots.
- Version: alpha

### `SnapshotAggregatedList`

- Version: beta (same fields in alpha)

### `SnapshotGroup`

- Represents a SnapshotGroup resource. A snapshot group is a set of snapshots that represents a point in time state of a consistency group.
- Version: beta (same fields in alpha)

### `SnapshotGroupParameters`

- Version: v1 (same fields in preview, beta, alpha)

### `SnapshotGroupSourceInfo`

- Version: beta (same fields in alpha)

### `SnapshotGroupSourceInstantSnapshotGroupInfo`

- Version: beta (same fields in alpha)

### `SnapshotList`

- Contains a list of Snapshot resources.
- Version: v1 (same fields in preview, beta, alpha)

### `SnapshotParams`

- Additional snapshot params.
- Version: v1 (same fields in preview, beta, alpha)

### `SnapshotRecycleBinPolicy`

- Represents the singleton resource Snapshot Recycle Bin Policy that configures the retention duration for snapshots in the recycle bin. You can configure the retention duration for snapshots in the recycle bin at the project or organization level. If you configure the policy at the organization level, all projects in that organization will share the same policy. If you configure the policy at the project level it will be merged with org level policy (if any) and the snapshots in that project will use that policy.
- Version: beta (same fields in alpha)

### `SnapshotRecycleBinPolicyRule`

- A rule that defines the retention policy for snapshots in the recycle bin.
- Version: beta (same fields in alpha)

### `SnapshotRecycleBinPolicyRuleRuleConfig`

- The rule config for snapshots in the recycle bin.
- Version: beta (same fields in alpha)

### `SnapshotResourceStatus`

- Version: alpha

### `SnapshotSettings`

- Version: v1 (same fields in preview, beta, alpha)

### `SnapshotSettingsAccessLocation`

- Version: v1 (same fields in preview, beta, alpha)

### `SnapshotSettingsAccessLocationAccessLocationPreference`

- A structure for specifying an allowed target region.
- Version: v1 (same fields in preview, beta, alpha)

### `SnapshotSettingsStorageLocationSettings`

- Version: v1 (same fields in preview, beta, alpha)

### `SnapshotSettingsStorageLocationSettingsStorageLocationPreference`

- A structure for specifying storage locations.
- Version: v1 (same fields in preview, beta, alpha)

### `SnapshotUpdateKmsKeyRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `SnapshotsGetEffectiveRecycleBinRuleResponse`

- Version: beta (same fields in alpha)

### `SnapshotsScopedList`

- Version: beta (same fields in alpha)

### `SourceDiskEncryptionKey`

- Version: v1 (same fields in preview, beta, alpha)

### `SourceInstanceParams`

- A specification of the parameters to use when creating the instance template from a source instance.
- Version: v1 (same fields in preview, beta, alpha)

### `SourceInstanceProperties`

- DEPRECATED: Please use compute#instanceProperties instead. New properties will not be added to this field.
- Version: v1 (same fields in preview, beta, alpha)

### `SslCertificate`

- Represents an SSL certificate resource. Google Compute Engine has two SSL certificate resources: \* Global \* Regional The global SSL certificates (sslCertificates) are used by: - Global external Application Load Balancers - Classic Application Load Balancers - Proxy Network Load Balancers (with target SSL proxies) The regional SSL certificates (regionSslCertificates) are used by: - Regional external Application Load Balancers - Regional internal Application Load Balancers Optionally, certificate file contents that you upload can contain a set of up to five PEM-encoded certificates. The API call creates an object (sslCertificate) that holds this data. You can use SSL keys and certificates to secure connections to a load balancer. For more information, read Creating and using SSL certificates,SSL certificates quotas and limits, and Troubleshooting SSL certificates.
- Version: v1 (same fields in preview, beta)

### `SslCertificate` (alpha)

- Represents an SSL certificate resource. Google Compute Engine has two SSL certificate resources: \* Global \* Regional The global SSL certificates (sslCertificates) are used by: - Global external Application Load Balancers - Classic Application Load Balancers - Proxy Network Load Balancers (with target SSL proxies) The regional SSL certificates (regionSslCertificates) are used by: - Regional external Application Load Balancers - Regional internal Application Load Balancers Optionally, certificate file contents that you upload can contain a set of up to five PEM-encoded certificates. The API call creates an object (sslCertificate) that holds this data. You can use SSL keys and certificates to secure connections to a load balancer. For more information, read Creating and using SSL certificates,SSL certificates quotas and limits, and Troubleshooting SSL certificates.
- Version: alpha

### `SslCertificateAggregatedList`

- Version: v1 (same fields in preview, beta, alpha)

### `SslCertificateList`

- Contains a list of SslCertificate resources.
- Version: v1 (same fields in preview, beta, alpha)

### `SslCertificateManagedSslCertificate`

- Configuration and status of a managed SSL certificate.
- Version: v1 (same fields in preview, beta, alpha)

### `SslCertificateSelfManagedSslCertificate`

- Configuration and status of a self-managed SSL certificate.
- Version: v1 (same fields in beta, alpha)

### `SslCertificateSelfManagedSslCertificate` (preview)

- Configuration and status of a self-managed SSL certificate.
- Version: preview

### `SslCertificatesFetchEncryptionKeyResponse`

- Response for `SslCertificatesService.FetchEncryptionKey` and `RegionSslCertificatesService.FetchEncryptionKey` methods.
- Version: preview

### `SslCertificatesScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `SslPoliciesAggregatedList`

- Version: v1 (same fields in preview, beta, alpha)

### `SslPoliciesList`

- Version: v1 (same fields in preview, beta, alpha)

### `SslPoliciesListAvailableFeaturesResponse`

- Version: v1 (same fields in preview, beta, alpha)

### `SslPoliciesScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `SslPolicy`

- Represents an SSL Policy resource. Use SSL policies to control SSL features, such as versions and cipher suites, that are offered by Application Load Balancers and proxy Network Load Balancers. For more information, read SSL policies overview.
- Version: v1 (same fields in beta)

### `SslPolicy` (alpha)

- Represents an SSL Policy resource. Use SSL policies to control SSL features, such as versions and cipher suites, that are offered by Application Load Balancers and proxy Network Load Balancers. For more information, read SSL policies overview.
- Version: alpha

### `SslPolicy` (preview)

- Represents an SSL Policy resource. Use SSL policies to control SSL features, such as versions and cipher suites, that are offered by Application Load Balancers and proxy Network Load Balancers. For more information, read SSL policies overview.
- Version: preview

### `SslPolicyReference`

- Version: v1 (same fields in preview, beta, alpha)

### `StatefulPolicy`

- Version: v1 (same fields in preview, beta, alpha)

### `StatefulPolicyPreservedState`

- Configuration of preserved resources.
- Version: v1 (same fields in preview, beta, alpha)

### `StatefulPolicyPreservedStateDiskDevice`

- Version: v1 (same fields in preview, beta, alpha)

### `StatefulPolicyPreservedStateNetworkIp`

- Version: v1 (same fields in preview, beta, alpha)

### `Status`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v1 (same fields in preview, beta, alpha)

### `StoragePool`

- Represents a zonal storage pool resource.
- Version: v1 (same fields in preview, beta)

### `StoragePool` (alpha)

- Represents a zonal storage pool resource.
- Version: alpha

### `StoragePoolAggregatedList`

- Version: v1 (same fields in preview, beta, alpha)

### `StoragePoolDisk`

- Version: v1 (same fields in preview, beta, alpha)

### `StoragePoolExapoolProvisionedCapacityGb`

- Exapool provisioned capacities for each SKU type
- Version: v1 (same fields in preview, beta, alpha)

### `StoragePoolList`

- A list of StoragePool resources.
- Version: v1 (same fields in preview, beta, alpha)

### `StoragePoolListDisks`

- Version: v1 (same fields in preview, beta, alpha)

### `StoragePoolParams`

- Additional storage pool params.
- Version: v1 (same fields in preview, beta, alpha)

### `StoragePoolResourceStatus`

- \[Output Only\] Contains output only fields.
- Version: v1 (same fields in preview, beta)

### `StoragePoolResourceStatus` (alpha)

- \[Output Only\] Contains output only fields.
- Version: alpha

### `StoragePoolShareSettings`

- Share settings for the storage pool.
- Version: v1 (same fields in preview, beta, alpha)

### `StoragePoolShareSettingsProjectConfig`

- Config for each project in the share settings.
- Version: v1 (same fields in preview, beta, alpha)

### `StoragePoolType`

- Version: v1 (same fields in preview, beta, alpha)

### `StoragePoolTypeAggregatedList`

- Version: v1 (same fields in preview, beta, alpha)

### `StoragePoolTypeList`

- Contains a list of storage pool types.
- Version: v1 (same fields in preview, beta, alpha)

### `StoragePoolTypesScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `StoragePoolsScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `StructuredEntries`

- Version: beta (same fields in alpha)

### `Subnetwork`

- Represents a Subnetwork resource. A subnetwork (also known as a subnet) is a logical partition of a Virtual Private Cloud network with one primary IP range and zero or more secondary IP ranges. For more information, read Virtual Private Cloud (VPC) Network.
- Version: v1 (same fields in preview)

### `Subnetwork` (alpha)

- Represents a Subnetwork resource. A subnetwork (also known as a subnet) is a logical partition of a Virtual Private Cloud network with one primary IP range and zero or more secondary IP ranges. For more information, read Virtual Private Cloud (VPC) Network.
- Version: alpha

### `Subnetwork` (beta)

- Represents a Subnetwork resource. A subnetwork (also known as a subnet) is a logical partition of a Virtual Private Cloud network with one primary IP range and zero or more secondary IP ranges. For more information, read Virtual Private Cloud (VPC) Network.
- Version: beta

### `SubnetworkAggregatedList`

- Version: v1 (same fields in preview, beta, alpha)

### `SubnetworkList`

- Contains a list of Subnetwork resources.
- Version: v1 (same fields in preview, beta, alpha)

### `SubnetworkLogConfig`

- The available logging options for this subnetwork.
- Version: v1 (same fields in preview, beta, alpha)

### `SubnetworkParams`

- Additional subnetwork parameters.
- Version: v1 (same fields in preview, beta, alpha)

### `SubnetworkSecondaryRange`

- Represents a secondary IP range of a subnetwork.
- Version: v1 (same fields in preview, beta, alpha)

### `SubnetworkUtilizationDetails`

- The current IP utilization of all subnetwork ranges. Contains the total number of allocated and free IPs in each range.
- Version: v1 (same fields in preview, beta, alpha)

### `SubnetworkUtilizationDetailsIPV4Utilization`

- The IPV4 utilization of a single IP range.
- Version: v1 (same fields in preview, beta, alpha)

### `SubnetworkUtilizationDetailsIPV6Utilization`

- The IPV6 utilization of a single IP range.
- Version: v1 (same fields in preview, beta, alpha)

### `SubnetworksExpandIpCidrRangeRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `SubnetworksScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `SubnetworksScopedWarning`

- Version: v1 (same fields in preview, beta, alpha)

### `SubnetworksSetPrivateIpGoogleAccessRequest`

- Version: v1 (same fields in preview, beta, alpha)

### `Subsetting`

- Subsetting configuration for this BackendService. Currently this is applicable only for Internal TCP/UDP load balancing, Internal HTTP(S) load balancing and Traffic Director.
- Version: v1 (same fields in preview)

### `Subsetting` (beta)

- Subsetting configuration for this BackendService. Currently this is applicable only for Internal TCP/UDP load balancing, Internal HTTP(S) load balancing and Traffic Director.
- Version: beta (same fields in alpha)

### `TCPHealthCheck`

- Version: v1 (same fields in preview, beta, alpha)

### `Tags`

- A set of instance tags.
- Version: v1 (same fields in preview, beta, alpha)

### `TargetGrpcProxy`

- Represents a Target gRPC Proxy resource. A target gRPC proxy is a component of load balancers intended for load balancing gRPC traffic. Only global forwarding rules with load balancing scheme INTERNAL_SELF_MANAGED can reference a target gRPC proxy. The target gRPC Proxy references a URL map that specifies how traffic is routed to gRPC backend services.
- Version: v1 (same fields in preview, beta, alpha)

### `TargetGrpcProxyList`

- Version: v1 (same fields in preview, beta, alpha)

### `TargetHttpProxiesScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `TargetHttpProxy`

- Represents a Target HTTP Proxy resource. Google Compute Engine has two Target HTTP Proxy resources: \* Global \* Regional A target HTTP proxy is a component of Google Cloud HTTP load balancers. \* targetHttpProxies are used by global external Application Load Balancers, classic Application Load Balancers, cross-region internal Application Load Balancers, and Traffic Director. \* regionTargetHttpProxies are used by regional internal Application Load Balancers and regional external Application Load Balancers. Forwarding rules reference a target HTTP proxy, and the target proxy then references a URL map. For more information, readUsing Target Proxies and Forwarding rule concepts.
- Version: v1 (same fields in preview)

### `TargetHttpProxy` (alpha)

- Represents a Target HTTP Proxy resource. Google Compute Engine has two Target HTTP Proxy resources: \* Global \* Regional A target HTTP proxy is a component of Google Cloud HTTP load balancers. \* targetHttpProxies are used by global external Application Load Balancers, classic Application Load Balancers, cross-region internal Application Load Balancers, and Traffic Director. \* regionTargetHttpProxies are used by regional internal Application Load Balancers and regional external Application Load Balancers. Forwarding rules reference a target HTTP proxy, and the target proxy then references a URL map. For more information, readUsing Target Proxies and Forwarding rule concepts.
- Version: alpha

### `TargetHttpProxy` (beta)

- Represents a Target HTTP Proxy resource. Google Compute Engine has two Target HTTP Proxy resources: \* Global \* Regional A target HTTP proxy is a component of Google Cloud HTTP load balancers. \* targetHttpProxies are used by global external Application Load Balancers, classic Application Load Balancers, cross-region internal Application Load Balancers, and Traffic Director. \* regionTargetHttpProxies are used by regional internal Application Load Balancers and regional external Application Load Balancers. Forwarding rules reference a target HTTP proxy, and the target proxy then references a URL map. For more information, readUsing Target Proxies and Forwarding rule concepts.
- Version: beta

### `TargetHttpProxyAggregatedList`

- Version: v1 (same fields in preview)

### `TargetHttpProxyAggregatedList` (beta)

- Version: beta (same fields in alpha)

### `TargetHttpProxyList`

- A list of TargetHttpProxy resources.
- Version: v1 (same fields in preview, beta, alpha)

### `TargetHttpsProxiesScopedList`

- Version: v1 (same fields in preview, beta, alpha)

### `TargetHttpsProxiesSetCertificateMapRequest`

- Version: v1 (same fields in preview, beta, alpha)

### Shape of `ShareSettingsFolderConfig`

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "folderId": "string"
}
```

### Example `ShareSettingsFolderConfig` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "folderId": ""
}
```

## Options / Props

### `ShareSettingsFolderConfig` fields

| Field | Type | Description |
|---|---|---|
| `folderId` | string | The folder ID, should be same as the key of this folder config in the parent map. Folder id should be a string of number, and without "folders/" prefix. |

### `ShareSettingsProjectConfig` fields

| Field | Type | Description |
|---|---|---|
| `projectId` | string | The project ID, should be same as the key of this project config in the parent map. |

### `ShieldedInstanceConfig` fields

| Field | Type | Description |
|---|---|---|
| `enableIntegrityMonitoring` | boolean | Defines whether the instance has integrity monitoring enabled.Enabled by default. |
| `enableSecureBoot` | boolean | Defines whether the instance has Secure Boot enabled.Disabled by default. |
| `enableVtpm` | boolean | Defines whether the instance has the vTPM enabled.Enabled by default. |

### `ShieldedInstanceIdentity` fields

| Field | Type | Description |
|---|---|---|
| `eccP256EncryptionKey` | ShieldedInstanceIdentityEntry | An Endorsement Key (EK) made by the ECC P256 algorithm issued to the Shielded Instance's vTPM. |
| `eccP256SigningKey` | ShieldedInstanceIdentityEntry | An Attestation Key (AK) made by the ECC P256 algorithm issued to the Shielded Instance's vTPM. |
| `encryptionKey` | ShieldedInstanceIdentityEntry | An Endorsement Key (EK) made by the RSA 2048 algorithm issued to the Shielded Instance's vTPM. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#shieldedInstanceIdentity for shielded Instance identity entry. |
| `signingKey` | ShieldedInstanceIdentityEntry | An Attestation Key (AK) made by the RSA 2048 algorithm issued to the Shielded Instance's vTPM. |

### `ShieldedInstanceIdentityEntry` fields

| Field | Type | Description |
|---|---|---|
| `ekCert` | string | A PEM-encoded X.509 certificate. This field can be empty. |
| `ekPub` | string | A PEM-encoded public key. |

### `ShieldedInstanceIntegrityPolicy` fields

| Field | Type | Description |
|---|---|---|
| `updateAutoLearnPolicy` | boolean | Updates the integrity policy baseline using the measurements from the VM instance's most recent boot. |

### `ShieldedVmConfig` fields

| Field | Type | Description |
|---|---|---|
| `enableIntegrityMonitoring` | boolean | Defines whether the instance has integrity monitoring enabled. |
| `enableSecureBoot` | boolean | Defines whether the instance has Secure Boot enabled. |
| `enableVtpm` | boolean | Defines whether the instance has the vTPM enabled. |

### `ShieldedVmIdentity` fields

| Field | Type | Description |
|---|---|---|
| `encryptionKey` | ShieldedVmIdentityEntry | An Endorsement Key (EK) issued to the Shielded VM's vTPM. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#shieldedVmIdentity for shielded VM identity entry. |
| `signingKey` | ShieldedVmIdentityEntry | An Attestation Key (AK) issued to the Shielded VM's vTPM. |

### `ShieldedVmIdentityEntry` fields

| Field | Type | Description |
|---|---|---|
| `ekCert` | string | A PEM-encoded X.509 certificate. This field can be empty. |
| `ekPub` | string | A PEM-encoded public key. |

### `ShieldedVmIntegrityPolicy` fields

| Field | Type | Description |
|---|---|---|
| `updateAutoLearnPolicy` | boolean | Updates the integrity policy baseline using the measurements from the VM instance's most recent boot. |

### `SignedUrlKey` fields

| Field | Type | Description |
|---|---|---|
| `keyName` | string | Name of the key. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `keyValue` | string | 128-bit key value used for signing the URL. The key value must be a validRFC 4648 Section 5 base64url encoded string. |

### `Snapshot` fields

| Field | Type | Description |
|---|---|---|
| `architecture` | string enum | Output only. \[Output Only\] The architecture of the snapshot. Valid values are ARM64 or X86_64. Values: `ARCHITECTURE_UNSPECIFIED`, `ARM64`, `X86_64`. |
| `autoCreated` | boolean | Output only. \[Output Only\] Set to true if snapshots are automatically created by applying resource policy on the target disk. |
| `chainName` | string | Creates the new snapshot in the snapshot chain labeled with the specified name. The chain name must be 1-63 characters long and comply with RFC1035. This is an uncommon option only for advanced service owners who needs to create separate snapshot chains, for example, for chargeback tracking. When you describe your snapshot resource, this field is visible only if it has a non-empty value. |
| `creationSizeBytes` | string (int64) | Output only. \[Output Only\] Size in bytes of the snapshot at creation time. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `diskSizeGb` | string (int64) | Output only. \[Output Only\] Size of the source disk, specified in GB. |
| `downloadBytes` | string (int64) | Output only. \[Output Only\] Number of bytes downloaded to restore a snapshot to a disk. |
| `enableConfidentialCompute` | boolean | Output only. Whether this snapshot is created from a confidential compute mode disk. \[Output Only\]: This field is not set by user, but from source disk. |
| `guestFlush` | boolean | \[Input Only\] Whether to attempt an application consistent snapshot by informing the OS to prepare for the snapshot process. |
| `guestOsFeatures` | `array<GuestOsFeature>` | Output only. \[Output Only\] A list of features to enable on the guest operating system. Applicable only for bootable images. Read Enabling guest operating system features to see a list of available options. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always compute#snapshot for Snapshot resources. |
| `labelFingerprint` | string (byte) | A fingerprint for the labels being applied to this snapshot, which is essentially a hash of the labels set used for optimistic locking. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update labels. You must always provide an up-to-date fingerprint hash in order to update or change labels, otherwise the request will fail with error412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve a snapshot. |
| `labels` | `map<string, string>` | Labels to apply to this snapshot. These can be later modified by the setLabels method. Label values may be empty. |
| `licenseCodes` | `array<string (int64)>` | Output only. \[Output Only\] Integer license codes indicating which licenses are attached to this snapshot. |
| `licenses` | `array<string>` | Output only. \[Output Only\] A list of public visible licenses that apply to this snapshot. This can be because the original image had licenses attached (such as a Windows image). |
| `locationHint` | string | An opaque location hint used to place the snapshot close to other resources. This field is for use by internal tools that use the public API. |
| `name` | string | Name of the resource; provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `params` | SnapshotParams | Input only. \[Input Only\] Additional params passed with the request, but not persisted as part of resource payload. |
| `region` | string | Output only. \[Output Only\] URL of the region where the snapshot resides. Only applicable for regional snapshots. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. \[Output Only\] Reserved for future use. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `snapshotEncryptionKey` | CustomerEncryptionKey | Encrypts the snapshot using acustomer-supplied encryption key. After you encrypt a snapshot using a customer-supplied key, you must provide the same key if you use the snapshot later. For example, you must provide the encryption key when you create a disk from the encrypted snapshot in a future request. Customer-supplied encryption keys do not protect access to metadata of the snapshot. If you do not provide an encryption key when creating the snapshot, then the snapshot will be encrypted using an automatically generated key and you do not need to provide a key to use the snapshot later. |
| `snapshotGroupId` | string | Output only. \[Output Only\] The unique ID of the snapshot group that this snapshot belongs to. The usage of snapshot group feature is restricted. |
| `snapshotGroupName` | string | Output only. \[Output only\] The snapshot group that this snapshot belongs to. The usage of snapshot group feature is restricted. |
| `snapshotType` | string enum | Indicates the type of the snapshot. Valid values are ARCHIVE or STANDARD. The default is STANDARD. Values: `ARCHIVE`, `STANDARD`. |
| `sourceDisk` | string | The source disk used to create this snapshot. |
| `sourceDiskEncryptionKey` | CustomerEncryptionKey | The customer-supplied encryption key of the source disk. Required if the source disk is protected by a customer-supplied encryption key. |
| `sourceDiskForRecoveryCheckpoint` | string | The source disk whose recovery checkpoint will be used to create this snapshot. |
| `sourceDiskId` | string | Output only. \[Output Only\] The ID value of the disk used to create this snapshot. This value may be used to determine whether the snapshot was taken from the current or a previous instance of a given disk name. |
| `sourceInstantSnapshot` | string | The source instant snapshot used to create this snapshot. You can provide this as a partial or full URL to the resource. For example, the following are valid values: - https://www.googleapis.com/compute/v1/projects/project/zones/zone/instantSnapshots/instantSnapshot - projects/project/zones/zone/instantSnapshots/instantSnapshot - zones/zone/instantSnapshots/instantSnapshot |
| `sourceInstantSnapshotEncryptionKey` | CustomerEncryptionKey | Customer provided encryption key when creating Snapshot from Instant Snapshot. |
| `sourceInstantSnapshotId` | string | Output only. \[Output Only\] The unique ID of the instant snapshot used to create this snapshot. This value identifies the exact instant snapshot that was used to create this snapshot. For example, if you created the snapshot from an instant snapshot that was later deleted and recreated under the same name, the source instant snapshot ID would identify the exact instant snapshot that was used. |
| `sourceSnapshotSchedulePolicy` | string | Output only. \[Output Only\] URL of the resource policy which created this scheduled snapshot. |
| `sourceSnapshotSchedulePolicyId` | string | Output only. \[Output Only\] ID of the resource policy which created this scheduled snapshot. |
| `status` | string enum | Output only. \[Output Only\] The status of the snapshot. This can beCREATING, DELETING, FAILED,READY, or UPLOADING. Values: `CREATING`, `DELETING`, `FAILED`, `READY`, `UPLOADING`. |
| `storageBytes` | string (int64) | Output only. \[Output Only\] A size of the storage used by the snapshot. As snapshots share storage, this number is expected to change with snapshot creation/deletion. |
| `storageBytesStatus` | string enum | Output only. \[Deprecated\] Instead, check the storageBytes field. After snapshot creation, the storageBytesStatus field is alwaysUP_TO_DATE. \[Output Only\] An indicator whether storageBytes is in a stable state or it is being adjusted as a result of shared storage reallocation. This status can either be unset, meaning the snapshot is being created, or UP_TO_DATE, meaning the size of the snapshot is up-to-date. Values: `UPDATING`, `UP_TO_DATE`. |
| `storageLocations` | `array<string>` | Cloud Storage bucket storage location of the snapshot (regional or multi-regional). |

### `Snapshot` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `architecture` | string enum | Output only. \[Output Only\] The architecture of the snapshot. Valid values are ARM64 or X86_64. Values: `ARCHITECTURE_UNSPECIFIED`, `ARM64`, `X86_64`. |
| `autoCreated` | boolean | Output only. \[Output Only\] Set to true if snapshots are automatically created by applying resource policy on the target disk. |
| `chainName` | string | Creates the new snapshot in the snapshot chain labeled with the specified name. The chain name must be 1-63 characters long and comply with RFC1035. This is an uncommon option only for advanced service owners who needs to create separate snapshot chains, for example, for chargeback tracking. When you describe your snapshot resource, this field is visible only if it has a non-empty value. |
| `creationSizeBytes` | string (int64) | Output only. \[Output Only\] Size in bytes of the snapshot at creation time. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `diskSizeGb` | string (int64) | Output only. \[Output Only\] Size of the source disk, specified in GB. |
| `downloadBytes` | string (int64) | Output only. \[Output Only\] Number of bytes downloaded to restore a snapshot to a disk. |
| `enableConfidentialCompute` | boolean | Output only. Whether this snapshot is created from a confidential compute mode disk. \[Output Only\]: This field is not set by user, but from source disk. |
| `guestFlush` | boolean | \[Input Only\] Whether to attempt an application consistent snapshot by informing the OS to prepare for the snapshot process. |
| `guestOsFeatures` | `array<GuestOsFeature>` | Output only. \[Output Only\] A list of features to enable on the guest operating system. Applicable only for bootable images. Read Enabling guest operating system features to see a list of available options. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always compute#snapshot for Snapshot resources. |
| `labelFingerprint` | string (byte) | A fingerprint for the labels being applied to this snapshot, which is essentially a hash of the labels set used for optimistic locking. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update labels. You must always provide an up-to-date fingerprint hash in order to update or change labels, otherwise the request will fail with error412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve a snapshot. |
| `labels` | `map<string, string>` | Labels to apply to this snapshot. These can be later modified by the setLabels method. Label values may be empty. |
| `licenseCodes` | `array<string (int64)>` | Output only. \[Output Only\] Integer license codes indicating which licenses are attached to this snapshot. |
| `licenses` | `array<string>` | Output only. \[Output Only\] A list of public visible licenses that apply to this snapshot. This can be because the original image had licenses attached (such as a Windows image). |
| `locationHint` | string | An opaque location hint used to place the snapshot close to other resources. This field is for use by internal tools that use the public API. |
| `maxRetentionDays` | integer (int32) | Number of days the snapshot should be retained before being deleted automatically. |
| `name` | string | Name of the resource; provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `params` | SnapshotParams | Input only. \[Input Only\] Additional params passed with the request, but not persisted as part of resource payload. |
| `region` | string | Output only. \[Output Only\] URL of the region where the snapshot resides. Only applicable for regional snapshots. |
| `resourceStatus` | SnapshotResourceStatus | Output only. \[Output only\] ResourceStatus of the Snapshot resource |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. \[Output Only\] Reserved for future use. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource's resource id. |
| `snapshotEncryptionKey` | CustomerEncryptionKey | Encrypts the snapshot using acustomer-supplied encryption key. After you encrypt a snapshot using a customer-supplied key, you must provide the same key if you use the snapshot later. For example, you must provide the encryption key when you create a disk from the encrypted snapshot in a future request. Customer-supplied encryption keys do not protect access to metadata of the snapshot. If you do not provide an encryption key when creating the snapshot, then the snapshot will be encrypted using an automatically generated key and you do not need to provide a key to use the snapshot later. |
| `snapshotGroupId` | string | Output only. \[Output Only\] The unique ID of the snapshot group that this snapshot belongs to. The usage of snapshot group feature is restricted. |
| `snapshotGroupName` | string | Output only. \[Output only\] The snapshot group that this snapshot belongs to. The usage of snapshot group feature is restricted. |
| `snapshotType` | string enum | Indicates the type of the snapshot. Valid values are ARCHIVE or STANDARD. The default is STANDARD. Values: `ARCHIVE`, `STANDARD`. |
| `sourceDisk` | string | The source disk used to create this snapshot. |
| `sourceDiskEncryptionKey` | CustomerEncryptionKey | The customer-supplied encryption key of the source disk. Required if the source disk is protected by a customer-supplied encryption key. |
| `sourceDiskForRecoveryCheckpoint` | string | The source disk whose recovery checkpoint will be used to create this snapshot. |
| `sourceDiskId` | string | Output only. \[Output Only\] The ID value of the disk used to create this snapshot. This value may be used to determine whether the snapshot was taken from the current or a previous instance of a given disk name. |
| `sourceInstantSnapshot` | string | The source instant snapshot used to create this snapshot. You can provide this as a partial or full URL to the resource. For example, the following are valid values: - https://www.googleapis.com/compute/v1/projects/project/zones/zone/instantSnapshots/instantSnapshot - projects/project/zones/zone/instantSnapshots/instantSnapshot - zones/zone/instantSnapshots/instantSnapshot |
| `sourceInstantSnapshotEncryptionKey` | CustomerEncryptionKey | Customer provided encryption key when creating Snapshot from Instant Snapshot. |
| `sourceInstantSnapshotId` | string | Output only. \[Output Only\] The unique ID of the instant snapshot used to create this snapshot. This value identifies the exact instant snapshot that was used to create this snapshot. For example, if you created the snapshot from an instant snapshot that was later deleted and recreated under the same name, the source instant snapshot ID would identify the exact instant snapshot that was used. |
| `sourceSnapshotSchedulePolicy` | string | Output only. \[Output Only\] URL of the resource policy which created this scheduled snapshot. |
| `sourceSnapshotSchedulePolicyId` | string | Output only. \[Output Only\] ID of the resource policy which created this scheduled snapshot. |
| `status` | string enum | Output only. \[Output Only\] The status of the snapshot. This can beCREATING, DELETING, FAILED,READY, or UPLOADING. Values: `CREATING`, `DELETING`, `FAILED`, `READY`, `UPLOADING`. |
| `storageBytes` | string (int64) | Output only. \[Output Only\] A size of the storage used by the snapshot. As snapshots share storage, this number is expected to change with snapshot creation/deletion. |
| `storageBytesStatus` | string enum | Output only. \[Deprecated\] Instead, check the storageBytes field. After snapshot creation, the storageBytesStatus field is alwaysUP_TO_DATE. \[Output Only\] An indicator whether storageBytes is in a stable state or it is being adjusted as a result of shared storage reallocation. This status can either be unset, meaning the snapshot is being created, or UP_TO_DATE, meaning the size of the snapshot is up-to-date. Values: `UPDATING`, `UP_TO_DATE`. |
| `storageLocations` | `array<string>` | Cloud Storage bucket storage location of the snapshot (regional or multi-regional). |

### `SnapshotAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | — |
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, SnapshotsScopedList>` | A list of SnapshotsScopedList resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#snapshotAggregatedList for aggregated lists of snapshots. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `SnapshotGroup` fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | Optional. An optional description of this resource. Provide this property when you create the resource. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#snapshotGroup for SnapshotGroup resources. |
| `name` | string | Identifier. Name of the resource; provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource's resource id. |
| `sourceInfo` | SnapshotGroupSourceInfo | Output only. \[Output Only\] |
| `sourceInstantSnapshotGroup` | string | Input field for the source instant snapshot group. |
| `sourceInstantSnapshotGroupInfo` | SnapshotGroupSourceInstantSnapshotGroupInfo | Output only. \[Output Only\] |
| `status` | string enum | Output only. \[Output Only\] Values: `CREATING`, `DELETING`, `FAILED`, `INVALID`, `READY`, `UNKNOWN`, `UPLOADING`. |

### `SnapshotGroupParameters` fields

| Field | Type | Description |
|---|---|---|
| `replicaZones` | `array<string>` | URLs of the zones where disks should be replicated to. Only applicable for regional resources. |
| `sourceSnapshotGroup` | string | The source snapshot group used to create disks. You can provide this as a partial or full URL to the resource. For example, the following are valid values: - https://www.googleapis.com/compute/v1/projects/project/global/snapshotGroups/snapshotGroup - projects/project/global/snapshotGroups/snapshotGroup - global/snapshotGroups/snapshotGroup |
| `type` | string | URL of the disk type resource describing which disk type to use to create disks. Provide this when creating the disk. For example:projects/project/zones/zone/diskTypes/pd-ssd. See Persistent disk types. |

### `SnapshotGroupSourceInfo` fields

| Field | Type | Description |
|---|---|---|
| `consistencyGroup` | string | Output only. |
| `consistencyGroupId` | string | Output only. |

### `SnapshotGroupSourceInstantSnapshotGroupInfo` fields

| Field | Type | Description |
|---|---|---|
| `instantSnapshotGroup` | string | Output only. |
| `instantSnapshotGroupId` | string | Output only. |

### `SnapshotList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<Snapshot>` (definitions by version: [`Snapshot` (v1, preview, beta)](#snapshot), [`Snapshot` (alpha)](#snapshot-alpha)) | A list of Snapshot resources. |
| `kind` | string | Output only. Type of resource. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `SnapshotParams` fields

| Field | Type | Description |
|---|---|---|
| `resourceManagerTags` | `map<string, string>` | Input only. Resource manager tags to be bound to the snapshot. Tag keys and values have the same definition as resource manager tags. Keys and values can be either in numeric format, such as `tagKeys/{tag_key_id}` and `tagValues/{tag_value_id}` or in namespaced format such as `{org_id\|project_id}/{tag_key_short_name}` and `{tag_value_short_name}`. The field is ignored (both PUT & PATCH) when empty. |

### `SnapshotRecycleBinPolicy` fields

| Field | Type | Description |
|---|---|---|
| `rules` | `map<string, SnapshotRecycleBinPolicyRule>` | The rules for the snapshot recycle bin policy. The key is either 'default' or namespacedName of the TagValue which can be in the format: `{organization_id}/{tag_key_short_name}/{tag_value_short_name}` or `{project_id}/{tag_key_short_name}/{tag_value_short_name}` or `{project_number}/{tag_key_short_name}/{tag_value_short_name}`. The default rule is applied if snapshots do not have any of these tags. The value is the rule for the key. |
| `systemRules` | `map<string, SnapshotRecycleBinPolicyRule>` | Output only. The system rules for snapshot recycle bin policy. Defines the default rule that applies if no customer-defined rule matches. |

### `SnapshotRecycleBinPolicyRule` fields

| Field | Type | Description |
|---|---|---|
| `standardSnapshots` | SnapshotRecycleBinPolicyRuleRuleConfig | The rule config for standard snapshots. |

### `SnapshotRecycleBinPolicyRuleRuleConfig` fields

| Field | Type | Description |
|---|---|---|
| `retentionDurationDays` | string (int64) | The retention duration for snapshots in the recycle bin after which the snapshots are automatically deleted from recycle bin. |

### `SnapshotResourceStatus` fields

| Field | Type | Description |
|---|---|---|
| `scheduledDeletionTime` | string (google-datetime) | Output only. \[Output only\] Scheduled deletion time of the snapshot. The snapshot will be deleted by the at any point within one hour after the deletion time. |

### `SnapshotSettings` fields

| Field | Type | Description |
|---|---|---|
| `accessLocation` | SnapshotSettingsAccessLocation | (Regional snapshots use only)Policy of which location is allowed to access snapshot. |
| `storageLocation` | SnapshotSettingsStorageLocationSettings | Policy of which storage location is going to be resolved, and additional data that particularizes how the policy is going to be carried out. |

### `SnapshotSettingsAccessLocation` fields

| Field | Type | Description |
|---|---|---|
| `locations` | `map<string, SnapshotSettingsAccessLocationAccessLocationPreference>` | List of regions that can restore a regional snapshot from the current region |
| `policy` | string enum | Policy of which location is allowed to access snapshot. Values: `ALL_REGIONS`, `POLICY_UNSPECIFIED`, `SPECIFIC_REGIONS`. |

### `SnapshotSettingsAccessLocationAccessLocationPreference` fields

| Field | Type | Description |
|---|---|---|
| `region` | string | Accessible region name |

### `SnapshotSettingsStorageLocationSettings` fields

| Field | Type | Description |
|---|---|---|
| `locations` | `map<string, SnapshotSettingsStorageLocationSettingsStorageLocationPreference>` | When the policy is SPECIFIC_LOCATIONS, snapshots will be stored in the locations listed in this field. Keys are Cloud Storage bucket locations. Only one location can be specified. |
| `policy` | string enum | The chosen location policy. Values: `LOCAL_REGION`, `NEAREST_MULTI_REGION`, `SPECIFIC_LOCATIONS`, `STORAGE_LOCATION_POLICY_UNSPECIFIED`. |

### `SnapshotSettingsStorageLocationSettingsStorageLocationPreference` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Name of the location. It should be one of the Cloud Storage buckets. Only one location can be specified. |

### `SnapshotUpdateKmsKeyRequest` fields

| Field | Type | Description |
|---|---|---|
| `kmsKeyName` | string | Optional. The new KMS key to replace the current one on the snapshot. If empty, the snapshot will be re-encrypted using the primary version of the snapshot's current KMS key. The KMS key can be provided in the following formats: - projects/project_id/locations/region/keyRings/key_ring/cryptoKeys/key |

### `SnapshotsGetEffectiveRecycleBinRuleResponse` fields

| Field | Type | Description |
|---|---|---|
| `retentionDurationDays` | string (int64) | The retention duration of the snapshot in recycle bin. |

### `SnapshotsScopedList` fields

| Field | Type | Description |
|---|---|---|
| `snapshots` | `array<Snapshot>` (definitions by version: [`Snapshot` (v1, preview, beta)](#snapshot), [`Snapshot` (alpha)](#snapshot-alpha)) | \[Output Only\] A list of snapshots contained in this scope. |
| `warning` | object | \[Output Only\] Informational warning which replaces the list of snapshots when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `SourceDiskEncryptionKey` fields

| Field | Type | Description |
|---|---|---|
| `diskEncryptionKey` | CustomerEncryptionKey | Thecustomer-supplied encryption key of the source disk. Required if the source disk is protected by a customer-supplied encryption key. |
| `sourceDisk` | string | URL of the disk attached to the source instance. This can be a full or valid partial URL. For example, the following are valid values: - https://www.googleapis.com/compute/v1/projects/project/zones/zone/disks/disk - projects/project/zones/zone/disks/disk - zones/zone/disks/disk |

### `SourceInstanceParams` fields

| Field | Type | Description |
|---|---|---|
| `diskConfigs` | `array<DiskInstantiationConfig>` | Attached disks configuration. If not provided, defaults are applied: For boot disk and any other R/W disks, the source images for each disk will be used. For read-only disks, they will be attached in read-only mode. Local SSD disks will be created as blank volumes. |

### `SourceInstanceProperties` fields

| Field | Type | Description |
|---|---|---|
| `canIpForward` | boolean | Enables instances created based on this machine image to send packets with source IP addresses other than their own and receive packets with destination IP addresses other than their own. If these instances will be used as an IP gateway or it will be set as the next-hop in a Route resource, specify true. If unsure, leave this set tofalse. See theEnable IP forwarding documentation for more information. |
| `deletionProtection` | boolean | Whether the instance created from this machine image should be protected against deletion. |
| `description` | string | An optional text description for the instances that are created from this machine image. |
| `disks` | `array<SavedAttachedDisk>` (definitions by version: [`SavedAttachedDisk` (v1, preview, beta)](./compute-12.md#savedattacheddisk), [`SavedAttachedDisk` (alpha)](./compute-12.md#savedattacheddisk-alpha)) | An array of disks that are associated with the instances that are created from this machine image. |
| `guestAccelerators` | `array<AcceleratorConfig>` | A list of guest accelerator cards' type and count to use for instances created from this machine image. |
| `keyRevocationActionType` | string enum | KeyRevocationActionType of the instance. Supported options are "STOP" and "NONE". The default value is "NONE" if it is not specified. Values: `KEY_REVOCATION_ACTION_TYPE_UNSPECIFIED`, `NONE`, `STOP`. |
| `labels` | `map<string, string>` | Labels to apply to instances that are created from this machine image. |
| `machineType` | string | The machine type to use for instances that are created from this machine image. |
| `metadata` | Metadata | The metadata key/value pairs to assign to instances that are created from this machine image. These pairs can consist of custom metadata or predefined keys. SeeProject and instance metadata for more information. |
| `minCpuPlatform` | string | Minimum cpu/platform to be used by instances created from this machine image. The instance may be scheduled on the specified or newer cpu/platform. Applicable values are the friendly names of CPU platforms, such as minCpuPlatform: "Intel Haswell" orminCpuPlatform: "Intel Sandy Bridge". For more information, read Specifying a Minimum CPU Platform. |
| `networkInterfaces` | `array<NetworkInterface>` (definitions by version: [`NetworkInterface` (v1, preview)](./compute-8.md#networkinterface), [`NetworkInterface` (beta)](./compute-8.md#networkinterface-beta), [`NetworkInterface` (alpha)](./compute-8.md#networkinterface-alpha)) | An array of network access configurations for this interface. |
| `postKeyRevocationActionType` | string enum | PostKeyRevocationActionType of the instance. Values: `NOOP`, `POST_KEY_REVOCATION_ACTION_TYPE_UNSPECIFIED`, `SHUTDOWN`. |
| `scheduling` | Scheduling (definitions by version: [`Scheduling` (v1, preview)](./compute-12.md#scheduling), [`Scheduling` (beta)](./compute-12.md#scheduling-beta), [`Scheduling` (alpha)](./compute-12.md#scheduling-alpha)) | Specifies the scheduling options for the instances that are created from this machine image. |
| `serviceAccounts` | `array<ServiceAccount>` | A list of service accounts with specified scopes. Access tokens for these service accounts are available to the instances that are created from this machine image. Use metadata queries to obtain the access tokens for these instances. |
| `tags` | Tags | A list of tags to apply to the instances that are created from this machine image. The tags identify valid sources or targets for network firewalls. The setTags method can modify this list of tags. Each tag within the list must comply withRFC1035. |

### `SslCertificate` fields

| Field | Type | Description |
|---|---|---|
| `certificate` | string | A value read into memory from a certificate file. The certificate file must be in PEM format. The certificate chain must be no greater than 5 certs long. The chain must include at least one intermediate cert. |
| `creationTimestamp` | string | \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `expireTime` | string | Output only. \[Output Only\] Expire time of the certificate. RFC3339 |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#sslCertificate for SSL certificates. |
| `managed` | SslCertificateManagedSslCertificate | Configuration and status of a managed SSL certificate. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `privateKey` | string | A value read into memory from a write-only private key file. The private key file must be in PEM format. For security, only insert requests include this field. |
| `region` | string | Output only. \[Output Only\] URL of the region where the regional SSL Certificate resides. This field is not applicable to global SSL Certificate. |
| `selfLink` | string | \[Output only\] Server-defined URL for the resource. |
| `selfManaged` | SslCertificateSelfManagedSslCertificate (definitions by version: [`SslCertificateSelfManagedSslCertificate` (v1, beta, alpha)](#sslcertificateselfmanagedsslcertificate), [`SslCertificateSelfManagedSslCertificate` (preview)](#sslcertificateselfmanagedsslcertificate-preview)) | Configuration and status of a self-managed SSL certificate. |
| `subjectAlternativeNames` | `array<string>` | Output only. \[Output Only\] Domains associated with the certificate via Subject Alternative Name. |
| `type` | string enum | (Optional) Specifies the type of SSL certificate, either "SELF_MANAGED" or "MANAGED". If not specified, the certificate is self-managed and the fieldscertificate and private_key are used. Values: `MANAGED`, `SELF_MANAGED`, `TYPE_UNSPECIFIED`. |

### `SslCertificate` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `certificate` | string | A value read into memory from a certificate file. The certificate file must be in PEM format. The certificate chain must be no greater than 5 certs long. The chain must include at least one intermediate cert. |
| `creationTimestamp` | string | \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `expireTime` | string | Output only. \[Output Only\] Expire time of the certificate. RFC3339 |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#sslCertificate for SSL certificates. |
| `managed` | SslCertificateManagedSslCertificate | Configuration and status of a managed SSL certificate. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `privateKey` | string | A value read into memory from a write-only private key file. The private key file must be in PEM format. For security, only insert requests include this field. |
| `region` | string | Output only. \[Output Only\] URL of the region where the regional SSL Certificate resides. This field is not applicable to global SSL Certificate. |
| `selfLink` | string | \[Output only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `selfManaged` | SslCertificateSelfManagedSslCertificate (definition for this version: [`SslCertificateSelfManagedSslCertificate` (v1, beta, alpha)](#sslcertificateselfmanagedsslcertificate)) | Configuration and status of a self-managed SSL certificate. |
| `subjectAlternativeNames` | `array<string>` | Output only. \[Output Only\] Domains associated with the certificate via Subject Alternative Name. |
| `type` | string enum | (Optional) Specifies the type of SSL certificate, either "SELF_MANAGED" or "MANAGED". If not specified, the certificate is self-managed and the fieldscertificate and private_key are used. Values: `MANAGED`, `SELF_MANAGED`, `TYPE_UNSPECIFIED`. |

### `SslCertificateAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, SslCertificatesScopedList>` | A list of SslCertificatesScopedList resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#sslCertificateAggregatedList for lists of SSL Certificates. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `SslCertificateList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<SslCertificate>` (definitions by version: [`SslCertificate` (v1, preview, beta)](#sslcertificate), [`SslCertificate` (alpha)](#sslcertificate-alpha)) | A list of SslCertificate resources. |
| `kind` | string | Output only. Type of resource. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `SslCertificateManagedSslCertificate` fields

| Field | Type | Description |
|---|---|---|
| `domainStatus` | `map<string, string enum>` | Output only. \[Output only\] Detailed statuses of the domains specified for managed certificate resource. |
| `domains` | `array<string>` | The domains for which a managed SSL certificate will be generated. Each Google-managed SSL certificate supports up to the maximum number of domains per Google-managed SSL certificate. |
| `status` | string enum | Output only. \[Output only\] Status of the managed certificate resource. Values: `ACTIVE`, `MANAGED_CERTIFICATE_STATUS_UNSPECIFIED`, `PROVISIONING`, `PROVISIONING_FAILED`, `PROVISIONING_FAILED_PERMANENTLY`, `RENEWAL_FAILED`. |

### `SslCertificateSelfManagedSslCertificate` fields

| Field | Type | Description |
|---|---|---|
| `certificate` | string | A local certificate file. The certificate must be in PEM format. The certificate chain must be no greater than 5 certs long. The chain must include at least one intermediate cert. |
| `privateKey` | string | A write-only private key in PEM format. Only insert requests will include this field. |

### `SslCertificateSelfManagedSslCertificate` (preview) fields

| Field | Type | Description |
|---|---|---|
| `certificate` | string | A local certificate file. The certificate must be in PEM format. The certificate chain must be no greater than 5 certs long. The chain must include at least one intermediate cert. |
| `encryptedPemPrivateKey` | string (byte) | A value read into memory from a write-only private key file whose contents have been encrypted using the appropriate HPKE key distributed by Google. The underlying plaintext MUST be a PEM format private key. For security, only insert requests include this field. Exactly one of privateKey or encryptedPemPrivateKey MUST be specified when creating a self-managed certificate. |
| `privateKey` | string | A write-only private key in PEM format. Only insert requests will include this field. |

### `SslCertificatesFetchEncryptionKeyResponse` fields

| Field | Type | Description |
|---|---|---|
| `publicKeyset` | string | The Tink public keyset serialized in JSON format. |

### `SslCertificatesScopedList` fields

| Field | Type | Description |
|---|---|---|
| `sslCertificates` | `array<SslCertificate>` (definitions by version: [`SslCertificate` (v1, preview, beta)](#sslcertificate), [`SslCertificate` (alpha)](#sslcertificate-alpha)) | List of SslCertificates contained in this scope. |
| `warning` | object | Informational warning which replaces the list of backend services when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `SslPoliciesAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | — |
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, SslPoliciesScopedList>` | A list of SslPoliciesScopedList resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#sslPolicyAggregatedList for lists of SSL Policies. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `SslPoliciesList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Output only. \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<SslPolicy>` (definitions by version: [`SslPolicy` (v1, beta)](#sslpolicy), [`SslPolicy` (preview)](#sslpolicy-preview), [`SslPolicy` (alpha)](#sslpolicy-alpha)) | Output only. A list of SslPolicy resources. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#sslPoliciesList for lists of sslPolicies. |
| `nextPageToken` | string | Output only. \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `SslPoliciesListAvailableFeaturesResponse` fields

| Field | Type | Description |
|---|---|---|
| `features` | `array<string>` | — |

### `SslPoliciesScopedList` fields

| Field | Type | Description |
|---|---|---|
| `sslPolicies` | `array<SslPolicy>` (definitions by version: [`SslPolicy` (v1, beta)](#sslpolicy), [`SslPolicy` (preview)](#sslpolicy-preview), [`SslPolicy` (alpha)](#sslpolicy-alpha)) | A list of SslPolicies contained in this scope. |
| `warning` | object | Informational warning which replaces the list of SSL policies when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `SslPolicy` fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `customFeatures` | `array<string>` | A list of features enabled when the selected profile is CUSTOM. The method returns the set of features that can be specified in this list. This field must be empty if the profile is notCUSTOM. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `enabledFeatures` | `array<string>` | Output only. \[Output Only\] The list of features enabled in the SSL policy. |
| `fingerprint` | string (byte) | Fingerprint of this resource. A hash of the contents stored in this object. This field is used in optimistic locking. This field will be ignored when inserting a SslPolicy. An up-to-date fingerprint must be provided in order to update the SslPolicy, otherwise the request will fail with error 412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve an SslPolicy. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output only\] Type of the resource. Alwayscompute#sslPolicyfor SSL policies. |
| `minTlsVersion` | string enum | The minimum version of SSL protocol that can be used by the clients to establish a connection with the load balancer. This can be one ofTLS_1_0, TLS_1_1, TLS_1_2,TLS_1_3. When set to TLS_1_3, the profile field must be set to RESTRICTED. Values: `TLS_1_0`, `TLS_1_1`, `TLS_1_2`, `TLS_1_3`. |
| `name` | string | Name of the resource. The name must be 1-63 characters long, and comply with RFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `postQuantumKeyExchange` | string enum | One of DEFAULT, ENABLED, orDEFERRED. Controls whether the load balancer negotiates X25519MLKEM768 key exchange when clients advertise support for it. When set to DEFAULT, or if no SSL Policy is attached to the target proxy, the load balancer disallows X25519MLKEM768 key exchange before October 2026, and allows it afterward. When set to ENABLED, the load balancer allows X25519MLKEM768 key exchange. When set toDEFERRED, the load balancer disallows X25519MLKEM768 key exchange until October 2027, and allows it afterward. Values: `DEFAULT`, `DEFERRED`, `ENABLED`. |
| `profile` | string enum | Profile specifies the set of SSL features that can be used by the load balancer when negotiating SSL with clients. This can be one ofCOMPATIBLE, MODERN, RESTRICTED,FIPS_202205, or CUSTOM. If usingCUSTOM, the set of SSL features to enable must be specified in the customFeatures field. If using FIPS_202205, the min_tls_version field must be set to TLS_1_2. Values: `COMPATIBLE`, `CUSTOM`, `FIPS_202205`, `MODERN`, `RESTRICTED`. The preview schema also lists `CNSA1_2026` and `CNSA2_2026` (preview only). |
| `region` | string | Output only. \[Output Only\] URL of the region where the regional SSL policy resides. This field is not applicable to global SSL policies. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `warnings` | `array<object>` | Output only. \[Output Only\] If potential misconfigurations are detected for this SSL policy, this field will be populated with warning messages. |
| `warnings[].code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warnings[].data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warnings[].data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warnings[].data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warnings[].message` | string | \[Output Only\] A human-readable description of the warning code. |

### `SslPolicy` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `customFeatures` | `array<string>` | A list of features enabled when the selected profile is CUSTOM. The method returns the set of features that can be specified in this list. This field must be empty if the profile is notCUSTOM. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `enabledFeatures` | `array<string>` | Output only. \[Output Only\] The list of features enabled in the SSL policy. |
| `fingerprint` | string (byte) | Fingerprint of this resource. A hash of the contents stored in this object. This field is used in optimistic locking. This field will be ignored when inserting a SslPolicy. An up-to-date fingerprint must be provided in order to update the SslPolicy, otherwise the request will fail with error 412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve an SslPolicy. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output only\] Type of the resource. Alwayscompute#sslPolicyfor SSL policies. |
| `minTlsVersion` | string enum | The minimum version of SSL protocol that can be used by the clients to establish a connection with the load balancer. This can be one ofTLS_1_0, TLS_1_1, TLS_1_2,TLS_1_3. When set to TLS_1_3, the profile field must be set to RESTRICTED. Values: `TLS_1_0`, `TLS_1_1`, `TLS_1_2`, `TLS_1_3`. |
| `name` | string | Name of the resource. The name must be 1-63 characters long, and comply with RFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `postQuantumKeyExchange` | string enum | One of DEFAULT, ENABLED, orDEFERRED. Controls whether the load balancer negotiates X25519MLKEM768 key exchange when clients advertise support for it. When set to DEFAULT, or if no SSL Policy is attached to the target proxy, the load balancer disallows X25519MLKEM768 key exchange before October 2026, and allows it afterward. When set to ENABLED, the load balancer allows X25519MLKEM768 key exchange. When set toDEFERRED, the load balancer disallows X25519MLKEM768 key exchange until October 2027, and allows it afterward. Values: `DEFAULT`, `DEFERRED`, `ENABLED`. |
| `profile` | string enum | Profile specifies the set of SSL features that can be used by the load balancer when negotiating SSL with clients. This can be one ofCOMPATIBLE, MODERN, RESTRICTED,FIPS_202205, or CUSTOM. If usingCUSTOM, the set of SSL features to enable must be specified in the customFeatures field. If using FIPS_202205, the min_tls_version field must be set to TLS_1_2. Values: `COMPATIBLE`, `CUSTOM`, `FIPS_202205`, `MODERN`, `RESTRICTED`. |
| `region` | string | Output only. \[Output Only\] URL of the region where the regional SSL policy resides. This field is not applicable to global SSL policies. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `tlsSettings` | ServerTlsSettings | Security settings for the proxy. This field is only applicable to a global backend service with the loadBalancingScheme set toINTERNAL_SELF_MANAGED. |
| `warnings` | `array<object>` | Output only. \[Output Only\] If potential misconfigurations are detected for this SSL policy, this field will be populated with warning messages. |
| `warnings[].code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warnings[].data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warnings[].data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warnings[].data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warnings[].message` | string | \[Output Only\] A human-readable description of the warning code. |

### `SslPolicy` (preview) fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `customFeatures` | `array<string>` | A list of features enabled when the selected profile is CUSTOM. The method returns the set of features that can be specified in this list. This field must be empty if the profile is notCUSTOM. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `enabledFeatures` | `array<string>` | Output only. \[Output Only\] The list of features enabled in the SSL policy. |
| `fingerprint` | string (byte) | Fingerprint of this resource. A hash of the contents stored in this object. This field is used in optimistic locking. This field will be ignored when inserting a SslPolicy. An up-to-date fingerprint must be provided in order to update the SslPolicy, otherwise the request will fail with error 412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve an SslPolicy. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output only\] Type of the resource. Alwayscompute#sslPolicyfor SSL policies. |
| `minTlsVersion` | string enum | The minimum version of SSL protocol that can be used by the clients to establish a connection with the load balancer. This can be one ofTLS_1_0, TLS_1_1, TLS_1_2,TLS_1_3. When set to TLS_1_3, the profile field must be set to RESTRICTED. Values: `TLS_1_0`, `TLS_1_1`, `TLS_1_2`, `TLS_1_3`. |
| `name` | string | Name of the resource. The name must be 1-63 characters long, and comply with RFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `postQuantumKeyExchange` | string enum | One of DEFAULT, ENABLED, orDEFERRED. Controls whether the load balancer negotiates X25519MLKEM768 key exchange when clients advertise support for it. When set to DEFAULT, or if no SSL Policy is attached to the target proxy, the load balancer disallows X25519MLKEM768 key exchange before October 2026, and allows it afterward. When set to ENABLED, the load balancer allows X25519MLKEM768 key exchange. When set toDEFERRED, the load balancer disallows X25519MLKEM768 key exchange until October 2027, and allows it afterward. Values: `DEFAULT`, `DEFERRED`, `ENABLED`. |
| `profile` | string enum | Profile specifies the set of SSL features that can be used by the load balancer when negotiating SSL with clients. This can be one ofCOMPATIBLE, MODERN, RESTRICTED,FIPS_202205, or CUSTOM. If usingCUSTOM, the set of SSL features to enable must be specified in the customFeatures field. If using FIPS_202205, the min_tls_version field must be set to TLS_1_2. Values: `CNSA1_2026`, `CNSA2_2026`, `COMPATIBLE`, `CUSTOM`, `FIPS_202205`, `MODERN`, `RESTRICTED`. |
| `region` | string | Output only. \[Output Only\] URL of the region where the regional SSL policy resides. This field is not applicable to global SSL policies. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `warnings` | `array<object>` | Output only. \[Output Only\] If potential misconfigurations are detected for this SSL policy, this field will be populated with warning messages. |
| `warnings[].code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warnings[].data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warnings[].data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warnings[].data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warnings[].message` | string | \[Output Only\] A human-readable description of the warning code. |

### `SslPolicyReference` fields

| Field | Type | Description |
|---|---|---|
| `sslPolicy` | string | — |

### `StatefulPolicy` fields

| Field | Type | Description |
|---|---|---|
| `preservedState` | StatefulPolicyPreservedState | — |

### `StatefulPolicyPreservedState` fields

| Field | Type | Description |
|---|---|---|
| `disks` | `map<string, StatefulPolicyPreservedStateDiskDevice>` | Disks created on the instances that will be preserved on instance delete, update, etc. This map is keyed with the device names of the disks. |
| `externalIPs` | `map<string, StatefulPolicyPreservedStateNetworkIp>` | External network IPs assigned to the instances that will be preserved on instance delete, update, etc. This map is keyed with the network interface name. |
| `internalIPs` | `map<string, StatefulPolicyPreservedStateNetworkIp>` | Internal network IPs assigned to the instances that will be preserved on instance delete, update, etc. This map is keyed with the network interface name. |

### `StatefulPolicyPreservedStateDiskDevice` fields

| Field | Type | Description |
|---|---|---|
| `autoDelete` | string enum | These stateful disks will never be deleted during autohealing, update or VM instance recreate operations. This flag is used to configure if the disk should be deleted after it is no longer used by the group, e.g. when the given instance or the whole group is deleted. Note: disks attached inREAD_ONLY mode cannot be auto-deleted. Values: `NEVER`, `ON_PERMANENT_INSTANCE_DELETION`. |

### `StatefulPolicyPreservedStateNetworkIp` fields

| Field | Type | Description |
|---|---|---|
| `autoDelete` | string enum | These stateful IPs will never be released during autohealing, update or VM instance recreate operations. This flag is used to configure if the IP reservation should be deleted after it is no longer used by the group, e.g. when the given instance or the whole group is deleted. Values: `NEVER`, `ON_PERMANENT_INSTANCE_DELETION`. |

### `Status` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

### `StoragePool` fields

| Field | Type | Description |
|---|---|---|
| `capacityProvisioningType` | string enum | Provisioning type of the byte capacity of the pool. Values: `ADVANCED`, `STANDARD`, `UNSPECIFIED`. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `exapoolProvisionedCapacityGb` | StoragePoolExapoolProvisionedCapacityGb | Provisioned capacities for each SKU for this Exapool in GiB |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always compute#storagePool for storage pools. |
| `labelFingerprint` | string (byte) | A fingerprint for the labels being applied to this storage pool, which is essentially a hash of the labels set used for optimistic locking. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update labels. You must always provide an up-to-date fingerprint hash in order to update or change labels, otherwise the request will fail with error412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve a storage pool. |
| `labels` | `map<string, string>` | Labels to apply to this storage pool. These can be later modified by the setLabels method. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `params` | StoragePoolParams | Input only. Additional params passed with the request, but not persisted as part of resource payload. |
| `performanceProvisioningType` | string enum | Provisioning type of the performance-related parameters of the pool, such as throughput and IOPS. Values: `ADVANCED`, `STANDARD`, `UNSPECIFIED`. |
| `poolProvisionedCapacityGb` | string (int64) | Size of the storage pool in GiB. For more information about the size limits, see https://cloud.google.com/compute/docs/disks/storage-pools. |
| `poolProvisionedIops` | string (int64) | Provisioned IOPS of the storage pool. Only relevant if the storage pool type is hyperdisk-balanced. |
| `poolProvisionedThroughput` | string (int64) | Provisioned throughput of the storage pool in MiB/s. Only relevant if the storage pool type is hyperdisk-balanced or hyperdisk-throughput. |
| `resourceStatus` | StoragePoolResourceStatus (definition for this version: [`StoragePoolResourceStatus` (v1, preview, beta)](#storagepoolresourcestatus)) | Output only. \[Output Only\] Status information for the storage pool resource. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined fully-qualified URL for this resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource's resource id. |
| `shareSettings` | StoragePoolShareSettings | Share settings for the storage pool. |
| `state` | string enum | Output only. \[Output Only\] The status of storage pool creation. - CREATING: Storage pool is provisioning. storagePool. - FAILED: Storage pool creation failed. - READY: Storage pool is ready for use. - DELETING: Storage pool is deleting. Values: `CREATING`, `DELETING`, `FAILED`, `READY`. |
| `status` | StoragePoolResourceStatus (definition for this version: [`StoragePoolResourceStatus` (v1, preview, beta)](#storagepoolresourcestatus)) | Output only. \[Output Only\] Status information for the storage pool resource. |
| `storagePoolType` | string | Type of the storage pool. |
| `zone` | string | Output only. \[Output Only\] URL of the zone where the storage pool resides. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |

### `StoragePool` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `capacityProvisioningType` | string enum | Provisioning type of the byte capacity of the pool. Values: `ADVANCED`, `STANDARD`, `UNSPECIFIED`. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `exapoolProvisionedCapacityGb` | StoragePoolExapoolProvisionedCapacityGb | Provisioned capacities for each SKU for this Exapool in GiB |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always compute#storagePool for storage pools. |
| `labelFingerprint` | string (byte) | A fingerprint for the labels being applied to this storage pool, which is essentially a hash of the labels set used for optimistic locking. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update labels. You must always provide an up-to-date fingerprint hash in order to update or change labels, otherwise the request will fail with error412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve a storage pool. |
| `labels` | `map<string, string>` | Labels to apply to this storage pool. These can be later modified by the setLabels method. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `params` | StoragePoolParams | Input only. Additional params passed with the request, but not persisted as part of resource payload. |
| `performanceProvisioningType` | string enum | Provisioning type of the performance-related parameters of the pool, such as throughput and IOPS. Values: `ADVANCED`, `STANDARD`, `UNSPECIFIED`. |
| `poolProvisionedCapacityGb` | string (int64) | Size of the storage pool in GiB. For more information about the size limits, see https://cloud.google.com/compute/docs/disks/storage-pools. |
| `poolProvisionedIops` | string (int64) | Provisioned IOPS of the storage pool. Only relevant if the storage pool type is hyperdisk-balanced. |
| `poolProvisionedThroughput` | string (int64) | Provisioned throughput of the storage pool in MiB/s. Only relevant if the storage pool type is hyperdisk-balanced or hyperdisk-throughput. |
| `provisionedIops` | string (int64) | DEPRECATED -- use "pool provisioned IOPS". |
| `provisionedThroughput` | string (int64) | DEPRECATED -- use "pool provisioned throughput". |
| `resourceStatus` | StoragePoolResourceStatus (definition for this version: [`StoragePoolResourceStatus` (alpha)](#storagepoolresourcestatus-alpha)) | Output only. \[Output Only\] Status information for the storage pool resource. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined fully-qualified URL for this resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource's resource id. |
| `shareSettings` | StoragePoolShareSettings | Share settings for the storage pool. |
| `sizeGb` | string (int64) | DEPRECATED -- use "pool provisioned capacity gb". |
| `state` | string enum | Output only. \[Output Only\] The status of storage pool creation. - CREATING: Storage pool is provisioning. storagePool. - FAILED: Storage pool creation failed. - READY: Storage pool is ready for use. - DELETING: Storage pool is deleting. Values: `CREATING`, `DELETING`, `FAILED`, `READY`. |
| `status` | StoragePoolResourceStatus (definition for this version: [`StoragePoolResourceStatus` (alpha)](#storagepoolresourcestatus-alpha)) | Output only. \[Output Only\] Status information for the storage pool resource. |
| `storagePoolType` | string | Type of the storage pool. |
| `zone` | string | Output only. \[Output Only\] URL of the zone where the storage pool resides. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |

### `StoragePoolAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | — |
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, StoragePoolsScopedList>` | A list of StoragePoolsScopedList resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#storagePoolAggregatedList for aggregated lists of storage pools. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `StoragePoolDisk` fields

| Field | Type | Description |
|---|---|---|
| `attachedInstances` | `array<string>` | Output only. \[Output Only\] Instances this disk is attached to. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `disk` | string | Output only. \[Output Only\] The URL of the disk. |
| `name` | string | Output only. \[Output Only\] The name of the disk. |
| `provisionedIops` | string (int64) | Output only. \[Output Only\] The number of IOPS provisioned for the disk. |
| `provisionedThroughput` | string (int64) | Output only. \[Output Only\] The throughput provisioned for the disk. |
| `resourcePolicies` | `array<string>` | Output only. \[Output Only\] Resource policies applied to disk for automatic snapshot creations. |
| `sizeGb` | string (int64) | Output only. \[Output Only\] The disk size, in GB. |
| `status` | string enum | Output only. \[Output Only\] The disk status. Values: `CREATING`, `DELETING`, `FAILED`, `READY`, `RESTORING`, `UNAVAILABLE`. |
| `type` | string | Output only. \[Output Only\] The disk type. |
| `usedBytes` | string (int64) | Output only. \[Output Only\] Amount of disk space used. |

### `StoragePoolExapoolProvisionedCapacityGb` fields

| Field | Type | Description |
|---|---|---|
| `capacityOptimized` | string (int64) | Size, in GiB, of provisioned capacity-optimized capacity for this Exapool |
| `readOptimized` | string (int64) | Size, in GiB, of provisioned read-optimized capacity for this Exapool |
| `writeOptimized` | string (int64) | Size, in GiB, of provisioned write-optimized capacity for this Exapool |

### `StoragePoolList` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | — |
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<StoragePool>` (definitions by version: [`StoragePool` (v1, preview, beta)](#storagepool), [`StoragePool` (alpha)](#storagepool-alpha)) | A list of StoragePool resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Always compute#storagePoolList for lists of storagePools. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `StoragePoolListDisks` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | — |
| `id` | string | Output only. \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<StoragePoolDisk>` | A list of StoragePoolDisk resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#storagePoolListDisks for lists of disks in a storagePool. |
| `nextPageToken` | string | Output only. \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | Output only. \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `StoragePoolParams` fields

| Field | Type | Description |
|---|---|---|
| `resourceManagerTags` | `map<string, string>` | Input only. Resource manager tags to be bound to the storage pool. Tag keys and values have the same definition as resource manager tags. Keys and values can be either in numeric format, such as `tagKeys/{tag_key_id}` and `tagValues/{tag_value_id}` or in namespaced format such as `{org_id\|project_id}/{tag_key_short_name}` and `{tag_value_short_name}`. The field is ignored (both PUT & PATCH) when empty. |

### `StoragePoolResourceStatus` fields

| Field | Type | Description |
|---|---|---|
| `diskCount` | string (int64) | \[Output Only\] Number of disks used. |
| `exapoolMaxReadIops` | string (int64) | Output only. \[Output Only\] Maximum allowed read IOPS for this Exapool. |
| `exapoolMaxReadThroughput` | string (int64) | Output only. \[Output Only\] Maximum allowed read throughput in MiB/s for this Exapool. |
| `exapoolMaxWriteIops` | string (int64) | Output only. \[Output Only\] Maximum allowed write IOPS for this Exapool. |
| `exapoolMaxWriteThroughput` | string (int64) | Output only. \[Output Only\] Maximum allowed write throughput in MiB/s for this Exapool. |
| `lastResizeTimestamp` | string | Output only. \[Output Only\] Timestamp of the last successful resize inRFC3339 text format. |
| `maxTotalProvisionedDiskCapacityGb` | string (int64) | \[Output Only\] Maximum allowed aggregate disk size in GiB. |
| `poolUsedCapacityBytes` | string (int64) | \[Output Only\] Space used by data stored in disks within the storage pool (in bytes). This will reflect the total number of bytes written to the disks in the pool, in contrast to the capacity of those disks. |
| `poolUsedIops` | string (int64) | \[Output Only\] Sum of all the disks' provisioned IOPS, minus some amount that is allowed per disk that is not counted towards pool's IOPS capacity. For more information, see https://cloud.google.com/compute/docs/disks/storage-pools. |
| `poolUsedThroughput` | string (int64) | \[Output Only\] Sum of all the disks' provisioned throughput in MiB/s. |
| `poolUserWrittenBytes` | string (int64) | \[Output Only\] Amount of data written into the pool, before it is compacted. |
| `totalProvisionedDiskCapacityGb` | string (int64) | \[Output Only\] Sum of all the disks' provisioned capacity (in GiB) in this storage pool. A disk's provisioned capacity is the same as its total capacity. |
| `totalProvisionedDiskIops` | string (int64) | \[Output Only\] Sum of all the disks' provisioned IOPS. |
| `totalProvisionedDiskThroughput` | string (int64) | \[Output Only\] Sum of all the disks' provisioned throughput in MiB/s, minus some amount that is allowed per disk that is not counted towards pool's throughput capacity. |

### `StoragePoolResourceStatus` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `aggregateDiskProvisionedIops` | string (int64) | DEPRECATED -- use "total_provisioned_disk_iops". REST JSON field name of the replacement (a separate field with its own type; see its row): `totalProvisionedDiskIops` (`total_provisioned_disk_iops` in the description). |
| `aggregateDiskSizeGb` | string (int64) | DEPRECATED -- use "total provisioned disk size gb". |
| `diskCount` | string (int64) | \[Output Only\] Number of disks used. |
| `exapoolMaxReadIops` | string (int64) | Output only. \[Output Only\] Maximum allowed read IOPS for this Exapool. |
| `exapoolMaxReadThroughput` | string (int64) | Output only. \[Output Only\] Maximum allowed read throughput in MiB/s for this Exapool. |
| `exapoolMaxWriteIops` | string (int64) | Output only. \[Output Only\] Maximum allowed write IOPS for this Exapool. |
| `exapoolMaxWriteThroughput` | string (int64) | Output only. \[Output Only\] Maximum allowed write throughput in MiB/s for this Exapool. |
| `lastResizeTimestamp` | string | Output only. \[Output Only\] Timestamp of the last successful resize inRFC3339 text format. |
| `maxAggregateDiskSizeGb` | string (int64) | DEPRECATED -- use "max provisioned disk size gb" |
| `maxTotalProvisionedDiskCapacityGb` | string (int64) | \[Output Only\] Maximum allowed aggregate disk size in GiB. |
| `numberOfDisks` | string (int64) | DEPRECATED -- use "disk count". |
| `poolUsedCapacityBytes` | string (int64) | \[Output Only\] Space used by data stored in disks within the storage pool (in bytes). This will reflect the total number of bytes written to the disks in the pool, in contrast to the capacity of those disks. |
| `poolUsedIops` | string (int64) | \[Output Only\] Sum of all the disks' provisioned IOPS, minus some amount that is allowed per disk that is not counted towards pool's IOPS capacity. For more information, see https://cloud.google.com/compute/docs/disks/storage-pools. |
| `poolUsedThroughput` | string (int64) | \[Output Only\] Sum of all the disks' provisioned throughput in MiB/s. |
| `poolUserWrittenBytes` | string (int64) | \[Output Only\] Amount of data written into the pool, before it is compacted. |
| `totalProvisionedDiskCapacityGb` | string (int64) | \[Output Only\] Sum of all the disks' provisioned capacity (in GiB) in this storage pool. A disk's provisioned capacity is the same as its total capacity. |
| `totalProvisionedDiskIops` | string (int64) | \[Output Only\] Sum of all the disks' provisioned IOPS. |
| `totalProvisionedDiskThroughput` | string (int64) | \[Output Only\] Sum of all the disks' provisioned throughput in MiB/s, minus some amount that is allowed per disk that is not counted towards pool's throughput capacity. |
| `usedBytes` | string (int64) | DEPRECATED -- use "pool used capacity". |
| `usedReducedBytes` | string (int64) | DEPRECATED -- do not use, will be removed. |
| `usedThroughput` | string (int64) | DEPRECATED -- use "pool used throughput". |

### `StoragePoolShareSettings` fields

| Field | Type | Description |
|---|---|---|
| `projectMap` | `map<string, StoragePoolShareSettingsProjectConfig>` | A map of project id and project config. |

### `StoragePoolShareSettingsProjectConfig` fields

| Field | Type | Description |
|---|---|---|
| `projectId` | string | The project ID, should be same as the key of this project config in the parent map. |

### `StoragePoolType` fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | \[Output Only\] Creation timestamp inRFC3339 text format. |
| `deprecated` | DeprecationStatus (definitions by version: [`DeprecationStatus` (v1, preview)](./compute-3.md#deprecationstatus), [`DeprecationStatus` (beta, alpha)](./compute-3.md#deprecationstatus-beta)) | \[Output Only\] The deprecation status associated with this storage pool type. |
| `description` | string | \[Output Only\] An optional description of this resource. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#storagePoolType for storage pool types. |
| `maxPoolProvisionedCapacityGb` | string (int64) | \[Output Only\] Maximum storage pool size in GB. |
| `maxPoolProvisionedIops` | string (int64) | \[Output Only\] Maximum provisioned IOPS. |
| `maxPoolProvisionedThroughput` | string (int64) | \[Output Only\] Maximum provisioned throughput. |
| `minPoolProvisionedCapacityGb` | string (int64) | \[Output Only\] Minimum storage pool size in GB. |
| `minPoolProvisionedIops` | string (int64) | \[Output Only\] Minimum provisioned IOPS. |
| `minPoolProvisionedThroughput` | string (int64) | \[Output Only\] Minimum provisioned throughput. |
| `minSizeGb` | string (int64) | \[Deprecated\] This field is deprecated. Use minPoolProvisionedCapacityGb instead. |
| `name` | string | \[Output Only\] Name of the resource. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `supportedDiskTypes` | `array<string>` | \[Output Only\] The list of disk types supported in this storage pool type. |
| `zone` | string | \[Output Only\] URL of the zone where the storage pool type resides. You must specify this field as part of the HTTP request URL. It is not settable as a field in the request body. |

### `StoragePoolTypeAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, StoragePoolTypesScopedList>` | A list of StoragePoolTypesScopedList resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#storagePoolTypeAggregatedList. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `StoragePoolTypeList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<StoragePoolType>` | A list of StoragePoolType resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#storagePoolTypeList for storage pool types. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `StoragePoolTypesScopedList` fields

| Field | Type | Description |
|---|---|---|
| `storagePoolTypes` | `array<StoragePoolType>` | \[Output Only\] A list of storage pool types contained in this scope. |
| `warning` | object | \[Output Only\] Informational warning which replaces the list of storage pool types when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `StoragePoolsScopedList` fields

| Field | Type | Description |
|---|---|---|
| `storagePools` | `array<StoragePool>` (definitions by version: [`StoragePool` (v1, preview, beta)](./compute-13.md#storagepool), [`StoragePool` (alpha)](./compute-13.md#storagepool-alpha)) | \[Output Only\] A list of storage pool contained in this scope. |
| `warning` | object | \[Output Only\] Informational warning which replaces the list of storage pool when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `StructuredEntries` fields

| Field | Type | Description |
|---|---|---|
| `entries` | `map<string, any (google.protobuf.Value)>` | Map of a partner metadata that belong to the same subdomain. It accepts any value including google.protobuf.Struct. |

### `Subnetwork` fields

| Field | Type | Description |
|---|---|---|
| `allowSubnetCidrRoutesOverlap` | boolean | Whether this subnetwork's ranges can conflict with existing custom routes. Setting this to true allows this subnetwork's primary and secondary ranges to overlap with (and contain) custom routes that have already been configured on the corresponding network. For example if a static route has range 10.1.0.0/16, a subnet range 10.0.0.0/8 could only be created if allow_conflicting_routes=true. Overlapping is only allowed on subnetwork operations; routes whose ranges conflict with this subnetwork's ranges won't be allowed unless route.allow_conflicting_subnetworks is set to true. Typically packets destined to IPs within the subnetwork (which may contain private/sensitive data) are prevented from leaving the virtual network. Setting this field to true will disable this feature. The default value is false and applies to all existing subnetworks and automatically created subnetworks. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. This field can be set only at resource creation time. |
| `enableFlowLogs` | boolean | Whether to enable flow logging for this subnetwork. If this field is not explicitly set, it will not appear in get listings. If not set the default behavior is determined by the org policy, if there is no org policy specified, then it will default to disabled. This field isn't supported if the subnet purpose field is set toREGIONAL_MANAGED_PROXY. It is recommended to uselogConfig.enable field instead. |
| `externalIpv6Prefix` | string | The external IPv6 address range that is owned by this subnetwork. |
| `fingerprint` | string (byte) | Fingerprint of this resource. A hash of the contents stored in this object. This field is used in optimistic locking. This field will be ignored when inserting a Subnetwork. An up-to-date fingerprint must be provided in order to update the Subnetwork, otherwise the request will fail with error 412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve a Subnetwork. |
| `gatewayAddress` | string | Output only. \[Output Only\] The gateway address for default routes to reach destination addresses outside this subnetwork. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `internalIpv6Prefix` | string | The internal IPv6 address range that is owned by this subnetwork. |
| `ipCidrRange` | string | The range of internal addresses that are owned by this subnetwork. Provide this property when you create the subnetwork. For example,10.0.0.0/8 or 100.64.0.0/10. Ranges must be unique and non-overlapping within a network. Only IPv4 is supported. This field is set at resource creation time. The range can be any range listed in theValid ranges list. The range can be expanded after creation usingexpandIpCidrRange. |
| `ipCollection` | string | Reference to the source of IP, like a PublicDelegatedPrefix (PDP) for BYOIP. The PDP must be a sub-PDP in EXTERNAL_IPV6_SUBNETWORK_CREATION or INTERNAL_IPV6_SUBNETWORK_CREATION mode. Use one of the following formats to specify a sub-PDP when creating a dual stack or IPv6-only subnetwork with external access using BYOIP: - Full resource URL, as inhttps://www.googleapis.com/compute/v1/projects/projectId/regions/region/publicDelegatedPrefixes/sub-pdp-name - Partial URL, as in - projects/projectId/regions/region/publicDelegatedPrefixes/sub-pdp-name - regions/region/publicDelegatedPrefixes/sub-pdp-name |
| `ipv6AccessType` | string enum | The access type of IPv6 address this subnet holds. It's immutable and can only be specified during creation or the first time the subnet is updated into IPV4_IPV6 dual stack. Values: `EXTERNAL`, `INTERNAL`. |
| `ipv6CidrRange` | string | Output only. \[Output Only\] This field is for internal use. |
| `ipv6GceEndpoint` | string enum | Output only. \[Output Only\] Possible endpoints of this subnetwork. It can be one of the following: - VM_ONLY: The subnetwork can be used for creating instances and IPv6 addresses with VM endpoint type. Such a subnetwork gets external IPv6 ranges from a public delegated prefix and cannot be used to create NetLb. - VM_AND_FR: The subnetwork can be used for creating both VM instances and Forwarding Rules. It can also be used to reserve IPv6 addresses with both VM and FR endpoint types. Such a subnetwork gets its IPv6 range from Google IP Pool directly. Values: `VM_AND_FR`, `VM_ONLY`. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always compute#subnetwork for Subnetwork resources. |
| `logConfig` | SubnetworkLogConfig | This field denotes the VPC flow logging options for this subnetwork. If logging is enabled, logs are exported to Cloud Logging. |
| `name` | string | The name of the resource, provided by the client when initially creating the resource. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `network` | string | The URL of the network to which this subnetwork belongs, provided by the client when initially creating the subnetwork. This field can be set only at resource creation time. |
| `params` | SubnetworkParams | Input only. \[Input Only\] Additional params passed with the request, but not persisted as part of resource payload. |
| `privateIpGoogleAccess` | boolean | Whether the VMs in this subnet can access Google services without assigned external IP addresses. This field can be both set at resource creation time and updated using setPrivateIpGoogleAccess. |
| `privateIpv6GoogleAccess` | string enum | This field is for internal use. This field can be both set at resource creation time and updated usingpatch. Values: `DISABLE_GOOGLE_ACCESS`, `ENABLE_BIDIRECTIONAL_ACCESS_TO_GOOGLE`, `ENABLE_OUTBOUND_VM_ACCESS_TO_GOOGLE`. |
| `purpose` | string enum | — Values: `GLOBAL_MANAGED_PROXY`, `INTERNAL_HTTPS_LOAD_BALANCER`, `PEER_MIGRATION`, `PRIVATE`, `PRIVATE_NAT`, `PRIVATE_RFC_1918`, `PRIVATE_SERVICE_CONNECT`, `REGIONAL_MANAGED_PROXY`. |
| `region` | string | URL of the region where the Subnetwork resides. This field can be set only at resource creation time. |
| `reservedInternalRange` | string | The URL of the reserved internal range. |
| `resolveSubnetMask` | string enum | Configures subnet mask resolution for this subnetwork. Values: `ARP_ALL_RANGES`, `ARP_BROADCAST_PRIMARY_RANGE`, `ARP_BROADCAST_PRIMARY_RANGE_WITH_LEARNING`, `ARP_PRIMARY_RANGE`. |
| `role` | string enum | The role of subnetwork. Currently, this field is only used when purpose is set to GLOBAL_MANAGED_PROXY orREGIONAL_MANAGED_PROXY. The value can be set toACTIVE or BACKUP. An ACTIVE subnetwork is one that is currently being used for Envoy-based load balancers in a region. A BACKUP subnetwork is one that is ready to be promoted to ACTIVE or is currently draining. This field can be updated with a patch request. Values: `ACTIVE`, `BACKUP`. |
| `secondaryIpRanges` | `array<SubnetworkSecondaryRange>` | An array of configurations for secondary IP ranges for VM instances contained in this subnetwork. The primary IP of such VM must belong to the primary ipCidrRange of the subnetwork. The alias IPs may belong to either primary or secondary ranges. This field can be updated with apatch request. Supports both IPv4 and IPv6 ranges. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `stackType` | string enum | The stack type for the subnet. If set to IPV4_ONLY, new VMs in the subnet are assigned IPv4 addresses only. If set toIPV4_IPV6, new VMs in the subnet can be assigned both IPv4 and IPv6 addresses. If not specified, IPV4_ONLY is used. This field can be both set at resource creation time and updated usingpatch. Values: `IPV4_IPV6`, `IPV4_ONLY`, `IPV6_ONLY`. |
| `state` | string enum | Output only. \[Output Only\] The state of the subnetwork, which can be one of the following values:READY: Subnetwork is created and ready to useDRAINING: only applicable to subnetworks that have the purpose set to INTERNAL_HTTPS_LOAD_BALANCER and indicates that connections to the load balancer are being drained. A subnetwork that is draining cannot be used or modified until it reaches a status ofREADY Values: `DRAINING`, `READY`. |
| `systemReservedExternalIpv6Ranges` | `array<string>` | Output only. \[Output Only\] The array of external IPv6 network ranges reserved from the subnetwork's external IPv6 range for system use. |
| `systemReservedInternalIpv6Ranges` | `array<string>` | Output only. \[Output Only\] The array of internal IPv6 network ranges reserved from the subnetwork's internal IPv6 range for system use. |
| `utilizationDetails` | SubnetworkUtilizationDetails | Output only. \[Output Only\] The current IP utilization of all subnetwork ranges. Contains the total number of allocated and free IPs in each range. |

### `Subnetwork` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `aggregationInterval` | string enum | Can only be specified if VPC flow logging for this subnetwork is enabled. Sets the aggregation interval for collecting flow logs. Increasing the interval time reduces the amount of generated flow logs for long-lasting connections. Default is an interval of 5 seconds per connection. Valid values: INTERVAL_5_SEC, INTERVAL_30_SEC,INTERVAL_1_MIN, INTERVAL_5_MIN,INTERVAL_10_MIN, INTERVAL_15_MIN. Values: `INTERVAL_10_MIN`, `INTERVAL_15_MIN`, `INTERVAL_1_MIN`, `INTERVAL_30_SEC`, `INTERVAL_5_MIN`, `INTERVAL_5_SEC`. |
| `allowSubnetCidrRoutesOverlap` | boolean | Whether this subnetwork's ranges can conflict with existing custom routes. Setting this to true allows this subnetwork's primary and secondary ranges to overlap with (and contain) custom routes that have already been configured on the corresponding network. For example if a static route has range 10.1.0.0/16, a subnet range 10.0.0.0/8 could only be created if allow_conflicting_routes=true. Overlapping is only allowed on subnetwork operations; routes whose ranges conflict with this subnetwork's ranges won't be allowed unless route.allow_conflicting_subnetworks is set to true. Typically packets destined to IPs within the subnetwork (which may contain private/sensitive data) are prevented from leaving the virtual network. Setting this field to true will disable this feature. The default value is false and applies to all existing subnetworks and automatically created subnetworks. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. This field can be set only at resource creation time. |
| `enableFlowLogs` | boolean | Whether to enable flow logging for this subnetwork. If this field is not explicitly set, it will not appear in get listings. If not set the default behavior is determined by the org policy, if there is no org policy specified, then it will default to disabled. This field isn't supported if the subnet purpose field is set toREGIONAL_MANAGED_PROXY. It is recommended to uselogConfig.enable field instead. |
| `enableL2` | boolean | Enables Layer2 communication on the subnetwork. |
| `enablePrivateV6Access` | boolean | Deprecated in favor of enable in PrivateIpv6GoogleAccess. Whether the VMs in this subnet can directly access Google services via internal IPv6 addresses. This field can be both set at resource creation time and updated using patch. |
| `externalIpv6Prefix` | string | The external IPv6 address range that is owned by this subnetwork. |
| `fingerprint` | string (byte) | Fingerprint of this resource. A hash of the contents stored in this object. This field is used in optimistic locking. This field will be ignored when inserting a Subnetwork. An up-to-date fingerprint must be provided in order to update the Subnetwork, otherwise the request will fail with error 412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve a Subnetwork. |
| `flowSampling` | number (float) | Can only be specified if VPC flow logging for this subnetwork is enabled. The value of the field must be in \[0, 1\]. Set the sampling rate of VPC flow logs within the subnetwork where 1.0 means all collected logs are reported and 0.0 means no logs are reported. Default is0.5 unless otherwise specified by the org policy, which means half of all collected logs are reported. |
| `gatewayAddress` | string | Output only. \[Output Only\] The gateway address for default routes to reach destination addresses outside this subnetwork. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `internalIpv6Prefix` | string | The internal IPv6 address range that is owned by this subnetwork. |
| `ipCidrRange` | string | The range of internal addresses that are owned by this subnetwork. Provide this property when you create the subnetwork. For example,10.0.0.0/8 or 100.64.0.0/10. Ranges must be unique and non-overlapping within a network. Only IPv4 is supported. This field is set at resource creation time. The range can be any range listed in theValid ranges list. The range can be expanded after creation usingexpandIpCidrRange. |
| `ipCollection` | string | Reference to the source of IP, like a PublicDelegatedPrefix (PDP) for BYOIP. The PDP must be a sub-PDP in EXTERNAL_IPV6_SUBNETWORK_CREATION or INTERNAL_IPV6_SUBNETWORK_CREATION mode. Use one of the following formats to specify a sub-PDP when creating a dual stack or IPv6-only subnetwork with external access using BYOIP: - Full resource URL, as inhttps://www.googleapis.com/compute/v1/projects/projectId/regions/region/publicDelegatedPrefixes/sub-pdp-name - Partial URL, as in - projects/projectId/regions/region/publicDelegatedPrefixes/sub-pdp-name - regions/region/publicDelegatedPrefixes/sub-pdp-name |
| `ipv6AccessType` | string enum | The access type of IPv6 address this subnet holds. It's immutable and can only be specified during creation or the first time the subnet is updated into IPV4_IPV6 dual stack. Values: `EXTERNAL`, `INTERNAL`. |
| `ipv6CidrRange` | string | Output only. \[Output Only\] This field is for internal use. |
| `ipv6GceEndpoint` | string enum | Output only. \[Output Only\] Possible endpoints of this subnetwork. It can be one of the following: - VM_ONLY: The subnetwork can be used for creating instances and IPv6 addresses with VM endpoint type. Such a subnetwork gets external IPv6 ranges from a public delegated prefix and cannot be used to create NetLb. - VM_AND_FR: The subnetwork can be used for creating both VM instances and Forwarding Rules. It can also be used to reserve IPv6 addresses with both VM and FR endpoint types. Such a subnetwork gets its IPv6 range from Google IP Pool directly. Values: `VM_AND_FR`, `VM_ONLY`. |
| `ipv6NetworkTier` | string enum | Specifies the network tier for EXTERNAL IPv6. Can only be set when ipv6_access_type is EXTERNAL. Defaults to project defaultNetworkTier if not specified during the creation of the subnetwork. This field is IMMUTABLE once set with EXTERNAL IPv6. Values: `FIXED_STANDARD`, `PREMIUM`, `SELECT`, `STANDARD`, `STANDARD_OVERRIDES_FIXED_STANDARD`. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always compute#subnetwork for Subnetwork resources. |
| `logConfig` | SubnetworkLogConfig | This field denotes the VPC flow logging options for this subnetwork. If logging is enabled, logs are exported to Cloud Logging. |
| `metadata` | string enum | Can only be specified if VPC flow logging for this subnetwork is enabled. Configures whether metadata fields should be added to the reported VPC flow logs. Options are INCLUDE_ALL_METADATA,EXCLUDE_ALL_METADATA, and CUSTOM_METADATA. Default is EXCLUDE_ALL_METADATA. Values: `EXCLUDE_ALL_METADATA`, `INCLUDE_ALL_METADATA`. |
| `name` | string | The name of the resource, provided by the client when initially creating the resource. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `network` | string | The URL of the network to which this subnetwork belongs, provided by the client when initially creating the subnetwork. This field can be set only at resource creation time. |
| `params` | SubnetworkParams | Input only. \[Input Only\] Additional params passed with the request, but not persisted as part of resource payload. |
| `privateIpGoogleAccess` | boolean | Whether the VMs in this subnet can access Google services without assigned external IP addresses. This field can be both set at resource creation time and updated using setPrivateIpGoogleAccess. |
| `privateIpv6GoogleAccess` | string enum | This field is for internal use. This field can be both set at resource creation time and updated usingpatch. Values: `DISABLE_GOOGLE_ACCESS`, `ENABLE_BIDIRECTIONAL_ACCESS_TO_GOOGLE`, `ENABLE_OUTBOUND_VM_ACCESS_TO_GOOGLE`. |
| `purpose` | string enum | — Values: `AGGREGATE`, `CLOUD_EXTENSION`, `CUSTOM_HARDWARE_LINK`, `GLOBAL_MANAGED_PROXY`, `INTERNAL_HTTPS_LOAD_BALANCER`, `PEER_MIGRATION`, `PRIVATE`, `PRIVATE_NAT`, `PRIVATE_RFC_1918`, `PRIVATE_SERVICE_CONNECT`, `REGIONAL_MANAGED_PROXY`. |
| `region` | string | URL of the region where the Subnetwork resides. This field can be set only at resource creation time. |
| `reservedInternalRange` | string | The URL of the reserved internal range. |
| `resolveSubnetMask` | string enum | Configures subnet mask resolution for this subnetwork. Values: `ARP_ALL_RANGES`, `ARP_BROADCAST_PRIMARY_RANGE`, `ARP_BROADCAST_PRIMARY_RANGE_WITH_LEARNING`, `ARP_PRIMARY_RANGE`. |
| `role` | string enum | The role of subnetwork. Currently, this field is only used when purpose is set to GLOBAL_MANAGED_PROXY orREGIONAL_MANAGED_PROXY. The value can be set toACTIVE or BACKUP. An ACTIVE subnetwork is one that is currently being used for Envoy-based load balancers in a region. A BACKUP subnetwork is one that is ready to be promoted to ACTIVE or is currently draining. This field can be updated with a patch request. Values: `ACTIVE`, `BACKUP`. |
| `secondaryIpRanges` | `array<SubnetworkSecondaryRange>` | An array of configurations for secondary IP ranges for VM instances contained in this subnetwork. The primary IP of such VM must belong to the primary ipCidrRange of the subnetwork. The alias IPs may belong to either primary or secondary ranges. This field can be updated with apatch request. Supports both IPv4 and IPv6 ranges. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `stackType` | string enum | The stack type for the subnet. If set to IPV4_ONLY, new VMs in the subnet are assigned IPv4 addresses only. If set toIPV4_IPV6, new VMs in the subnet can be assigned both IPv4 and IPv6 addresses. If not specified, IPV4_ONLY is used. This field can be both set at resource creation time and updated usingpatch. Values: `IPV4_IPV6`, `IPV4_ONLY`, `IPV6_ONLY`. |
| `state` | string enum | Output only. \[Output Only\] The state of the subnetwork, which can be one of the following values:READY: Subnetwork is created and ready to useDRAINING: only applicable to subnetworks that have the purpose set to INTERNAL_HTTPS_LOAD_BALANCER and indicates that connections to the load balancer are being drained. A subnetwork that is draining cannot be used or modified until it reaches a status ofREADY Values: `DRAINING`, `READY`. |
| `systemReservedExternalIpv6Ranges` | `array<string>` | Output only. \[Output Only\] The array of external IPv6 network ranges reserved from the subnetwork's external IPv6 range for system use. |
| `systemReservedInternalIpv6Ranges` | `array<string>` | Output only. \[Output Only\] The array of internal IPv6 network ranges reserved from the subnetwork's internal IPv6 range for system use. |
| `utilizationDetails` | SubnetworkUtilizationDetails | Output only. \[Output Only\] The current IP utilization of all subnetwork ranges. Contains the total number of allocated and free IPs in each range. |
| `vlans` | `array<integer (int32)>` | A repeated field indicating the VLAN IDs supported on this subnetwork. During Subnet creation, specifying vlan is valid only if enable_l2 is true. During Subnet Update, specifying vlan is allowed only for l2 enabled subnets. Restricted to only one VLAN. |
| `zoneRestriction` | string | Immutable. URL of the zone to which the Subnetwork is restricted. This field can be set only at resource creation time and only when purpose is set toCUSTOM_HARDWARE_LINK. Use one of the following formats to specify the zone: Full resource URL, as in https://www.googleapis.com/compute/v1/projects/projectId/zones/zone Partial URL: Two options are available: projects/projectId/zones/zone zones/zone |

### `Subnetwork` (beta) fields

| Field | Type | Description |
|---|---|---|
| `allowSubnetCidrRoutesOverlap` | boolean | Whether this subnetwork's ranges can conflict with existing custom routes. Setting this to true allows this subnetwork's primary and secondary ranges to overlap with (and contain) custom routes that have already been configured on the corresponding network. For example if a static route has range 10.1.0.0/16, a subnet range 10.0.0.0/8 could only be created if allow_conflicting_routes=true. Overlapping is only allowed on subnetwork operations; routes whose ranges conflict with this subnetwork's ranges won't be allowed unless route.allow_conflicting_subnetworks is set to true. Typically packets destined to IPs within the subnetwork (which may contain private/sensitive data) are prevented from leaving the virtual network. Setting this field to true will disable this feature. The default value is false and applies to all existing subnetworks and automatically created subnetworks. |
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. This field can be set only at resource creation time. |
| `enableFlowLogs` | boolean | Whether to enable flow logging for this subnetwork. If this field is not explicitly set, it will not appear in get listings. If not set the default behavior is determined by the org policy, if there is no org policy specified, then it will default to disabled. This field isn't supported if the subnet purpose field is set toREGIONAL_MANAGED_PROXY. It is recommended to uselogConfig.enable field instead. |
| `externalIpv6Prefix` | string | The external IPv6 address range that is owned by this subnetwork. |
| `fingerprint` | string (byte) | Fingerprint of this resource. A hash of the contents stored in this object. This field is used in optimistic locking. This field will be ignored when inserting a Subnetwork. An up-to-date fingerprint must be provided in order to update the Subnetwork, otherwise the request will fail with error 412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve a Subnetwork. |
| `gatewayAddress` | string | Output only. \[Output Only\] The gateway address for default routes to reach destination addresses outside this subnetwork. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `internalIpv6Prefix` | string | The internal IPv6 address range that is owned by this subnetwork. |
| `ipCidrRange` | string | The range of internal addresses that are owned by this subnetwork. Provide this property when you create the subnetwork. For example,10.0.0.0/8 or 100.64.0.0/10. Ranges must be unique and non-overlapping within a network. Only IPv4 is supported. This field is set at resource creation time. The range can be any range listed in theValid ranges list. The range can be expanded after creation usingexpandIpCidrRange. |
| `ipCollection` | string | Reference to the source of IP, like a PublicDelegatedPrefix (PDP) for BYOIP. The PDP must be a sub-PDP in EXTERNAL_IPV6_SUBNETWORK_CREATION or INTERNAL_IPV6_SUBNETWORK_CREATION mode. Use one of the following formats to specify a sub-PDP when creating a dual stack or IPv6-only subnetwork with external access using BYOIP: - Full resource URL, as inhttps://www.googleapis.com/compute/v1/projects/projectId/regions/region/publicDelegatedPrefixes/sub-pdp-name - Partial URL, as in - projects/projectId/regions/region/publicDelegatedPrefixes/sub-pdp-name - regions/region/publicDelegatedPrefixes/sub-pdp-name |
| `ipv6AccessType` | string enum | The access type of IPv6 address this subnet holds. It's immutable and can only be specified during creation or the first time the subnet is updated into IPV4_IPV6 dual stack. Values: `EXTERNAL`, `INTERNAL`. |
| `ipv6CidrRange` | string | Output only. \[Output Only\] This field is for internal use. |
| `ipv6GceEndpoint` | string enum | Output only. \[Output Only\] Possible endpoints of this subnetwork. It can be one of the following: - VM_ONLY: The subnetwork can be used for creating instances and IPv6 addresses with VM endpoint type. Such a subnetwork gets external IPv6 ranges from a public delegated prefix and cannot be used to create NetLb. - VM_AND_FR: The subnetwork can be used for creating both VM instances and Forwarding Rules. It can also be used to reserve IPv6 addresses with both VM and FR endpoint types. Such a subnetwork gets its IPv6 range from Google IP Pool directly. Values: `VM_AND_FR`, `VM_ONLY`. |
| `ipv6NetworkTier` | string enum | Specifies the network tier for EXTERNAL IPv6. Can only be set when ipv6_access_type is EXTERNAL. Defaults to project defaultNetworkTier if not specified during the creation of the subnetwork. This field is IMMUTABLE once set with EXTERNAL IPv6. Values: `FIXED_STANDARD`, `PREMIUM`, `STANDARD`, `STANDARD_OVERRIDES_FIXED_STANDARD`. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Always compute#subnetwork for Subnetwork resources. |
| `logConfig` | SubnetworkLogConfig | This field denotes the VPC flow logging options for this subnetwork. If logging is enabled, logs are exported to Cloud Logging. |
| `name` | string | The name of the resource, provided by the client when initially creating the resource. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `network` | string | The URL of the network to which this subnetwork belongs, provided by the client when initially creating the subnetwork. This field can be set only at resource creation time. |
| `params` | SubnetworkParams | Input only. \[Input Only\] Additional params passed with the request, but not persisted as part of resource payload. |
| `privateIpGoogleAccess` | boolean | Whether the VMs in this subnet can access Google services without assigned external IP addresses. This field can be both set at resource creation time and updated using setPrivateIpGoogleAccess. |
| `privateIpv6GoogleAccess` | string enum | This field is for internal use. This field can be both set at resource creation time and updated usingpatch. Values: `DISABLE_GOOGLE_ACCESS`, `ENABLE_BIDIRECTIONAL_ACCESS_TO_GOOGLE`, `ENABLE_OUTBOUND_VM_ACCESS_TO_GOOGLE`. |
| `purpose` | string enum | — Values: `CUSTOM_HARDWARE_LINK`, `GLOBAL_MANAGED_PROXY`, `INTERNAL_HTTPS_LOAD_BALANCER`, `PEER_MIGRATION`, `PRIVATE`, `PRIVATE_NAT`, `PRIVATE_RFC_1918`, `PRIVATE_SERVICE_CONNECT`, `REGIONAL_MANAGED_PROXY`. |
| `region` | string | URL of the region where the Subnetwork resides. This field can be set only at resource creation time. |
| `reservedInternalRange` | string | The URL of the reserved internal range. |
| `resolveSubnetMask` | string enum | Configures subnet mask resolution for this subnetwork. Values: `ARP_ALL_RANGES`, `ARP_BROADCAST_PRIMARY_RANGE`, `ARP_BROADCAST_PRIMARY_RANGE_WITH_LEARNING`, `ARP_PRIMARY_RANGE`. |
| `role` | string enum | The role of subnetwork. Currently, this field is only used when purpose is set to GLOBAL_MANAGED_PROXY orREGIONAL_MANAGED_PROXY. The value can be set toACTIVE or BACKUP. An ACTIVE subnetwork is one that is currently being used for Envoy-based load balancers in a region. A BACKUP subnetwork is one that is ready to be promoted to ACTIVE or is currently draining. This field can be updated with a patch request. Values: `ACTIVE`, `BACKUP`. |
| `secondaryIpRanges` | `array<SubnetworkSecondaryRange>` | An array of configurations for secondary IP ranges for VM instances contained in this subnetwork. The primary IP of such VM must belong to the primary ipCidrRange of the subnetwork. The alias IPs may belong to either primary or secondary ranges. This field can be updated with apatch request. Supports both IPv4 and IPv6 ranges. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `stackType` | string enum | The stack type for the subnet. If set to IPV4_ONLY, new VMs in the subnet are assigned IPv4 addresses only. If set toIPV4_IPV6, new VMs in the subnet can be assigned both IPv4 and IPv6 addresses. If not specified, IPV4_ONLY is used. This field can be both set at resource creation time and updated usingpatch. Values: `IPV4_IPV6`, `IPV4_ONLY`, `IPV6_ONLY`. |
| `state` | string enum | Output only. \[Output Only\] The state of the subnetwork, which can be one of the following values:READY: Subnetwork is created and ready to useDRAINING: only applicable to subnetworks that have the purpose set to INTERNAL_HTTPS_LOAD_BALANCER and indicates that connections to the load balancer are being drained. A subnetwork that is draining cannot be used or modified until it reaches a status ofREADY Values: `DRAINING`, `READY`. |
| `systemReservedExternalIpv6Ranges` | `array<string>` | Output only. \[Output Only\] The array of external IPv6 network ranges reserved from the subnetwork's external IPv6 range for system use. |
| `systemReservedInternalIpv6Ranges` | `array<string>` | Output only. \[Output Only\] The array of internal IPv6 network ranges reserved from the subnetwork's internal IPv6 range for system use. |
| `utilizationDetails` | SubnetworkUtilizationDetails | Output only. \[Output Only\] The current IP utilization of all subnetwork ranges. Contains the total number of allocated and free IPs in each range. |
| `zoneRestriction` | string | Immutable. URL of the zone to which the Subnetwork is restricted. This field can be set only at resource creation time and only when purpose is set toCUSTOM_HARDWARE_LINK. Use one of the following formats to specify the zone: Full resource URL, as in https://www.googleapis.com/compute/v1/projects/projectId/zones/zone Partial URL: Two options are available: projects/projectId/zones/zone zones/zone |

### `SubnetworkAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, SubnetworksScopedList>` | A list of SubnetworksScopedList resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#subnetworkAggregatedList for aggregated lists of subnetworks. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `SubnetworkList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<Subnetwork>` (definitions by version: [`Subnetwork` (v1, preview)](#subnetwork), [`Subnetwork` (beta)](#subnetwork-beta), [`Subnetwork` (alpha)](#subnetwork-alpha)) | A list of Subnetwork resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Always compute#subnetworkList for lists of subnetworks. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `SubnetworkLogConfig` fields

| Field | Type | Description |
|---|---|---|
| `aggregationInterval` | string enum | Can only be specified if VPC flow logging for this subnetwork is enabled. Toggles the aggregation interval for collecting flow logs. Increasing the interval time will reduce the amount of generated flow logs for long lasting connections. Default is an interval of 5 seconds per connection. Values: `INTERVAL_10_MIN`, `INTERVAL_15_MIN`, `INTERVAL_1_MIN`, `INTERVAL_30_SEC`, `INTERVAL_5_MIN`, `INTERVAL_5_SEC`. |
| `enable` | boolean | Whether to enable flow logging for this subnetwork. If this field is not explicitly set, it will not appear in get listings. If not set the default behavior is determined by the org policy, if there is no org policy specified, then it will default to disabled. Flow logging isn't supported if the subnet purpose field is set to REGIONAL_MANAGED_PROXY. |
| `filterExpr` | string | Can only be specified if VPC flow logs for this subnetwork is enabled. The filter expression is used to define which VPC flow logs should be exported to Cloud Logging. |
| `flowSampling` | number (float) | Can only be specified if VPC flow logging for this subnetwork is enabled. The value of the field must be in \[0, 1\]. Set the sampling rate of VPC flow logs within the subnetwork where 1.0 means all collected logs are reported and 0.0 means no logs are reported. Default is 0.5 unless otherwise specified by the org policy, which means half of all collected logs are reported. |
| `metadata` | string enum | Can only be specified if VPC flow logs for this subnetwork is enabled. Configures whether all, none or a subset of metadata fields should be added to the reported VPC flow logs. Default isEXCLUDE_ALL_METADATA. Values: `CUSTOM_METADATA`, `EXCLUDE_ALL_METADATA`, `INCLUDE_ALL_METADATA`. |
| `metadataFields` | `array<string>` | Can only be specified if VPC flow logs for this subnetwork is enabled and "metadata" was set to CUSTOM_METADATA. |

### `SubnetworkParams` fields

| Field | Type | Description |
|---|---|---|
| `resourceManagerTags` | `map<string, string>` | Tag keys/values directly bound to this resource. Tag keys and values have the same definition as resource manager tags. The field is allowed for INSERT only. The keys/values to set on the resource should be specified in either ID { : } or Namespaced format { : }. For example the following are valid inputs: \* {"tagKeys/333" : "tagValues/444", "tagKeys/123" : "tagValues/456"} \* {"123/environment" : "production", "345/abc" : "xyz"} Note: \* Invalid combinations of ID & namespaced format is not supported. For instance: {"123/environment" : "tagValues/444"} is invalid. |

### `SubnetworkSecondaryRange` fields

| Field | Type | Description |
|---|---|---|
| `ipCidrRange` | string | The range of IP addresses belonging to this subnetwork secondary range. Provide this property when you create the subnetwork. Ranges must be unique and non-overlapping with all primary and secondary IP ranges within a network. Both IPv4 and IPv6 ranges are supported. For IPv4, the range can be any range listed in theValid ranges list. For IPv6: The range must have a /64 prefix length. The range must be omitted, for auto-allocation from Google-defined ULA IPv6 range. For BYOGUA internal IPv6 secondary range, the range may be specified along with the `ipCollection` field. If an `ipCollection` is specified, the requested ip_cidr_range must lie within the range of the PDP referenced by the `ipCollection` field for allocation. If `ipCollection` field is specified, but ip_cidr_range is not, the range is auto-allocated from the PDP referenced by the `ipCollection` field. |
| `ipCollection` | string | Reference to a Public Delegated Prefix (PDP) for BYOIP. This field should be specified for configuring BYOGUA internal IPv6 secondary range. When specified along with the ip_cidr_range, the ip_cidr_range must lie within the PDP referenced by the `ipCollection` field. When specified without the ip_cidr_range, the range is auto-allocated from the PDP referenced by the `ipCollection` field. |
| `ipVersion` | string enum | — Values: `IPV4`, `IPV6`, `IP_VERSION_UNSPECIFIED`. |
| `rangeName` | string | The name associated with this subnetwork secondary range, used when adding an alias IP/IPv6 range to a VM instance. The name must be 1-63 characters long, and comply withRFC1035. The name must be unique within the subnetwork. |
| `reservedInternalRange` | string | The URL of the reserved internal range. Only IPv4 is supported. |

### `SubnetworkUtilizationDetails` fields

| Field | Type | Description |
|---|---|---|
| `externalIpv6InstanceUtilization` | SubnetworkUtilizationDetailsIPV6Utilization | Utilizations of external IPV6 IP range. |
| `externalIpv6LbUtilization` | SubnetworkUtilizationDetailsIPV6Utilization | Utilizations of external IPV6 IP range for NetLB. |
| `internalIpv6Utilization` | SubnetworkUtilizationDetailsIPV6Utilization | Utilizations of internal IPV6 IP range. |
| `ipv4Utilizations` | `array<SubnetworkUtilizationDetailsIPV4Utilization>` | Utilizations of all IPV4 IP ranges. For primary ranges, the range name will be empty. |

### `SubnetworkUtilizationDetailsIPV4Utilization` fields

| Field | Type | Description |
|---|---|---|
| `rangeName` | string | Will be set for secondary range. Empty for primary IPv4 range. |
| `totalAllocatedIp` | string (int64) | — |
| `totalFreeIp` | string (int64) | — |

### `SubnetworkUtilizationDetailsIPV6Utilization` fields

| Field | Type | Description |
|---|---|---|
| `totalAllocatedIp` | Uint128 | — |
| `totalFreeIp` | Uint128 | — |

### `SubnetworksExpandIpCidrRangeRequest` fields

| Field | Type | Description |
|---|---|---|
| `ipCidrRange` | string | The IP (in CIDR format or netmask) of internal addresses that are legal on this Subnetwork. This range should be disjoint from other subnetworks within this network. This range can only be larger than (i.e. a superset of) the range previously defined before the update. |

### `SubnetworksScopedList` fields

| Field | Type | Description |
|---|---|---|
| `subnetworks` | `array<Subnetwork>` (definitions by version: [`Subnetwork` (v1, preview)](#subnetwork), [`Subnetwork` (beta)](#subnetwork-beta), [`Subnetwork` (alpha)](#subnetwork-alpha)) | A list of subnetworks contained in this scope. |
| `warning` | object | An informational warning that appears when the list of addresses is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `SubnetworksScopedWarning` fields

| Field | Type | Description |
|---|---|---|
| `scopeName` | string | Name of the scope containing this set of Subnetworks. |
| `warning` | object | An informational warning about unreachable scope |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `SubnetworksSetPrivateIpGoogleAccessRequest` fields

| Field | Type | Description |
|---|---|---|
| `privateIpGoogleAccess` | boolean | — |

### `Subsetting` fields

| Field | Type | Description |
|---|---|---|
| `policy` | string enum | — Values: `CONSISTENT_HASH_SUBSETTING`, `NONE`. |

### `Subsetting` (beta) fields

| Field | Type | Description |
|---|---|---|
| `policy` | string enum | — Values: `CONSISTENT_HASH_SUBSETTING`, `NONE`. |
| `subsetSize` | integer (int32) | The number of backends per backend group assigned to each proxy instance or each service mesh client. An input parameter to the `CONSISTENT_HASH_SUBSETTING` algorithm. Can only be set if `policy` is set to `CONSISTENT_HASH_SUBSETTING`. Can only be set if load balancing scheme is `INTERNAL_MANAGED` or `INTERNAL_SELF_MANAGED`. `subset_size` is optional for Internal HTTP(S) load balancing and required for Traffic Director. If you do not provide this value, Cloud Load Balancing will calculate it dynamically to optimize the number of proxies/clients visible to each backend and vice versa. Must be greater than 0. If `subset_size` is larger than the number of backends/endpoints, then subsetting is disabled. |

### `TCPHealthCheck` fields

| Field | Type | Description |
|---|---|---|
| `port` | integer (int32) | The TCP port number to which the health check prober sends packets. The default value is 80. Valid values are 1 through65535. |
| `portName` | string | Not supported. |
| `portSpecification` | string enum | Specifies how a port is selected for health checking. Can be one of the following values: USE_FIXED_PORT: Specifies a port number explicitly using theport field in the health check. Supported by backend services for passthrough load balancers and backend services for proxy load balancers. Not supported by target pools. The health check supports all backends supported by the backend service provided the backend can be health checked. For example, GCE_VM_IP network endpoint groups, GCE_VM_IP_PORT network endpoint groups, and instance group backends. USE_NAMED_PORT: Not supported. USE_SERVING_PORT: Provides an indirect method of specifying the health check port by referring to the backend service. Only supported by backend services for proxy load balancers. Not supported by target pools. Not supported by backend services for passthrough load balancers. Supports all backends that can be health checked; for example,GCE_VM_IP_PORT network endpoint groups and instance group backends. For GCE_VM_IP_PORT network endpoint group backends, the health check uses the port number specified for each endpoint in the network endpoint group. For instance group backends, the health check uses the port number determined by looking up the backend service's named port in the instance group's list of named ports. Values: `USE_FIXED_PORT`, `USE_NAMED_PORT`, `USE_SERVING_PORT`. |
| `proxyHeader` | string enum | Specifies the type of proxy header to append before sending data to the backend, either NONE or PROXY_V1. The default is NONE. Values: `NONE`, `PROXY_V1`. |
| `request` | string | Instructs the health check prober to send this exact ASCII string, up to 1024 bytes in length, after establishing the TCP connection. |
| `response` | string | Creates a content-based TCP health check. In addition to establishing a TCP connection, you can configure the health check to pass only when the backend sends this exact response ASCII string, up to 1024 bytes in length. For details, see: https://cloud.google.com/load-balancing/docs/health-check-concepts#criteria-protocol-ssl-tcp |

### `Tags` fields

| Field | Type | Description |
|---|---|---|
| `fingerprint` | string (byte) | Specifies a fingerprint for this request, which is essentially a hash of the tags' contents and used for optimistic locking. The fingerprint is initially generated by Compute Engine and changes after every request to modify or update tags. You must always provide an up-to-date fingerprint hash in order to update or change tags. To see the latest fingerprint, make get() request to the instance. |
| `items` | `array<string>` | An array of tags. Each tag must be 1-63 characters long, and comply with RFC1035. |

### `TargetGrpcProxy` fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `fingerprint` | string (byte) | Fingerprint of this resource. A hash of the contents stored in this object. This field is used in optimistic locking. This field will be ignored when inserting a TargetGrpcProxy. An up-to-date fingerprint must be provided in order to patch/update the TargetGrpcProxy; otherwise, the request will fail with error 412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve the TargetGrpcProxy. |
| `id` | string (uint64) | Output only. \[Output Only\] The unique identifier for the resource type. The server generates this identifier. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#targetGrpcProxy for target grpc proxies. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL with id for the resource. |
| `urlMap` | string | URL to the UrlMap resource that defines the mapping from URL to the BackendService. The protocol field in the BackendService must be set to GRPC. |
| `validateForProxyless` | boolean | If true, indicates that the BackendServices referenced by the urlMap may be accessed by gRPC applications without using a sidecar proxy. This will enable configuration checks on urlMap and its referenced BackendServices to not allow unsupported features. A gRPC application must use "xds:///" scheme in the target URI of the service it is connecting to. If false, indicates that the BackendServices referenced by the urlMap will be accessed by gRPC applications via a sidecar proxy. In this case, a gRPC application must not use "xds:///" scheme in the target URI of the service it is connecting to |

### `TargetGrpcProxyList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<TargetGrpcProxy>` | A list of TargetGrpcProxy resources. |
| `kind` | string | Output only. \[Output Only\] Type of the resource. Alwayscompute#targetGrpcProxy for target grpc proxies. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `TargetHttpProxiesScopedList` fields

| Field | Type | Description |
|---|---|---|
| `targetHttpProxies` | `array<TargetHttpProxy>` (definitions by version: [`TargetHttpProxy` (v1, preview)](#targethttpproxy), [`TargetHttpProxy` (beta)](#targethttpproxy-beta), [`TargetHttpProxy` (alpha)](#targethttpproxy-alpha)) | A list of TargetHttpProxies contained in this scope. |
| `warning` | object | Informational warning which replaces the list of backend services when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `TargetHttpProxy` fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `fingerprint` | string (byte) | Fingerprint of this resource. A hash of the contents stored in this object. This field is used in optimistic locking. This field will be ignored when inserting a TargetHttpProxy. An up-to-date fingerprint must be provided in order to patch/update the TargetHttpProxy; otherwise, the request will fail with error 412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve the TargetHttpProxy. |
| `httpKeepAliveTimeoutSec` | integer (int32) | Specifies how long to keep a connection open, after completing a response, while there is no matching traffic (in seconds). If an HTTP keep-alive is not specified, a default value (610 seconds) will be used. For global external Application Load Balancers, the minimum allowed value is 5 seconds and the maximum allowed value is 1200 seconds. For classic Application Load Balancers, this option is not supported. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Always compute#targetHttpProxy for target HTTP proxies. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `proxyBind` | boolean | This field only applies when the forwarding rule that references this target proxy has a loadBalancingScheme set toINTERNAL_SELF_MANAGED. When this field is set to true, Envoy proxies set up inbound traffic interception and bind to the IP address and port specified in the forwarding rule. This is generally useful when using Traffic Director to configure Envoy as a gateway or middle proxy (in other words, not a sidecar proxy). The Envoy proxy listens for inbound requests and handles requests when it receives them. The default is false. |
| `region` | string | Output only. \[Output Only\] URL of the region where the regional Target HTTP Proxy resides. This field is not applicable to global Target HTTP Proxies. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `urlMap` | string | URL to the UrlMap resource that defines the mapping from URL to the BackendService. |

### `TargetHttpProxy` (alpha) fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `fingerprint` | string (byte) | Fingerprint of this resource. A hash of the contents stored in this object. This field is used in optimistic locking. This field will be ignored when inserting a TargetHttpProxy. An up-to-date fingerprint must be provided in order to patch/update the TargetHttpProxy; otherwise, the request will fail with error 412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve the TargetHttpProxy. |
| `httpFilters` | `array<string>` | URLs to networkservices.HttpFilter resources enabled for xDS clients using this configuration. For example,https://networkservices.googleapis.com/v1alpha1/projects/project/locations/locationhttpFilters/httpFilter Only filters that handle outbound connection and stream events may be specified. These filters work in conjunction with a default set of HTTP filters that may already be configured by Traffic Director. Traffic Director will determine the final location of these filters within xDS configuration based on the name of the HTTP filter. If Traffic Director positions multiple filters at the same location, those filters will be in the same order as specified in this list. httpFilters only applies for loadbalancers withloadBalancingScheme set to INTERNAL_SELF_MANAGED. See ForwardingRule for more details. |
| `httpKeepAliveTimeoutSec` | integer (int32) | Specifies how long to keep a connection open, after completing a response, while there is no matching traffic (in seconds). If an HTTP keep-alive is not specified, a default value (610 seconds) will be used. For global external Application Load Balancers, the minimum allowed value is 5 seconds and the maximum allowed value is 1200 seconds. For classic Application Load Balancers, this option is not supported. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Always compute#targetHttpProxy for target HTTP proxies. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `proxyBind` | boolean | This field only applies when the forwarding rule that references this target proxy has a loadBalancingScheme set toINTERNAL_SELF_MANAGED. When this field is set to true, Envoy proxies set up inbound traffic interception and bind to the IP address and port specified in the forwarding rule. This is generally useful when using Traffic Director to configure Envoy as a gateway or middle proxy (in other words, not a sidecar proxy). The Envoy proxy listens for inbound requests and handles requests when it receives them. The default is false. |
| `region` | string | Output only. \[Output Only\] URL of the region where the regional Target HTTP Proxy resides. This field is not applicable to global Target HTTP Proxies. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `selfLinkWithId` | string | Output only. \[Output Only\] Server-defined URL for this resource with the resource id. |
| `urlMap` | string | URL to the UrlMap resource that defines the mapping from URL to the BackendService. |

### `TargetHttpProxy` (beta) fields

| Field | Type | Description |
|---|---|---|
| `creationTimestamp` | string | Output only. \[Output Only\] Creation timestamp inRFC3339 text format. |
| `description` | string | An optional description of this resource. Provide this property when you create the resource. |
| `fingerprint` | string (byte) | Fingerprint of this resource. A hash of the contents stored in this object. This field is used in optimistic locking. This field will be ignored when inserting a TargetHttpProxy. An up-to-date fingerprint must be provided in order to patch/update the TargetHttpProxy; otherwise, the request will fail with error 412 conditionNotMet. To see the latest fingerprint, make a get() request to retrieve the TargetHttpProxy. |
| `httpFilters` | `array<string>` | URLs to networkservices.HttpFilter resources enabled for xDS clients using this configuration. For example,https://networkservices.googleapis.com/v1alpha1/projects/project/locations/locationhttpFilters/httpFilter Only filters that handle outbound connection and stream events may be specified. These filters work in conjunction with a default set of HTTP filters that may already be configured by Traffic Director. Traffic Director will determine the final location of these filters within xDS configuration based on the name of the HTTP filter. If Traffic Director positions multiple filters at the same location, those filters will be in the same order as specified in this list. httpFilters only applies for loadbalancers withloadBalancingScheme set to INTERNAL_SELF_MANAGED. See ForwardingRule for more details. |
| `httpKeepAliveTimeoutSec` | integer (int32) | Specifies how long to keep a connection open, after completing a response, while there is no matching traffic (in seconds). If an HTTP keep-alive is not specified, a default value (610 seconds) will be used. For global external Application Load Balancers, the minimum allowed value is 5 seconds and the maximum allowed value is 1200 seconds. For classic Application Load Balancers, this option is not supported. |
| `id` | string (uint64) | \[Output Only\] The unique identifier for the resource. This identifier is defined by the server. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Always compute#targetHttpProxy for target HTTP proxies. |
| `name` | string | Name of the resource. Provided by the client when the resource is created. The name must be 1-63 characters long, and comply withRFC1035. Specifically, the name must be 1-63 characters long and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` which means the first character must be a lowercase letter, and all following characters must be a dash, lowercase letter, or digit, except the last character, which cannot be a dash. |
| `proxyBind` | boolean | This field only applies when the forwarding rule that references this target proxy has a loadBalancingScheme set toINTERNAL_SELF_MANAGED. When this field is set to true, Envoy proxies set up inbound traffic interception and bind to the IP address and port specified in the forwarding rule. This is generally useful when using Traffic Director to configure Envoy as a gateway or middle proxy (in other words, not a sidecar proxy). The Envoy proxy listens for inbound requests and handles requests when it receives them. The default is false. |
| `region` | string | Output only. \[Output Only\] URL of the region where the regional Target HTTP Proxy resides. This field is not applicable to global Target HTTP Proxies. |
| `selfLink` | string | \[Output Only\] Server-defined URL for the resource. |
| `urlMap` | string | URL to the UrlMap resource that defines the mapping from URL to the BackendService. |

### `TargetHttpProxyAggregatedList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, TargetHttpProxiesScopedList>` | A list of TargetHttpProxiesScopedList resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#targetHttpProxyAggregatedList for lists of Target HTTP Proxies. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |

### `TargetHttpProxyAggregatedList` (beta) fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `map<string, TargetHttpProxiesScopedList>` | A list of TargetHttpProxiesScopedList resources. |
| `kind` | string | Output only. \[Output Only\] Type of resource. Alwayscompute#targetHttpProxyAggregatedList for lists of Target HTTP Proxies. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `unreachables` | `array<string>` | Output only. \[Output Only\] Unreachable resources. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `TargetHttpProxyList` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | \[Output Only\] Unique identifier for the resource; defined by the server. |
| `items` | `array<TargetHttpProxy>` (definitions by version: [`TargetHttpProxy` (v1, preview)](#targethttpproxy), [`TargetHttpProxy` (beta)](#targethttpproxy-beta), [`TargetHttpProxy` (alpha)](#targethttpproxy-alpha)) | A list of TargetHttpProxy resources. |
| `kind` | string | Output only. Type of resource. Always compute#targetHttpProxyList for lists of target HTTP proxies. |
| `nextPageToken` | string | \[Output Only\] This token allows you to get the next page of results for list requests. If the number of results is larger thanmaxResults, use the nextPageToken as a value for the query parameter pageToken in the next list request. Subsequent list requests will have their own nextPageToken to continue paging through the results. |
| `selfLink` | string | Output only. \[Output Only\] Server-defined URL for this resource. |
| `warning` | object | \[Output Only\] Informational warning message. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `TargetHttpsProxiesScopedList` fields

| Field | Type | Description |
|---|---|---|
| `targetHttpsProxies` | `array<TargetHttpsProxy>` (definitions by version: [`TargetHttpsProxy` (v1, preview)](./compute-14.md#targethttpsproxy), [`TargetHttpsProxy` (beta)](./compute-14.md#targethttpsproxy-beta), [`TargetHttpsProxy` (alpha)](./compute-14.md#targethttpsproxy-alpha)) | A list of TargetHttpsProxies contained in this scope. |
| `warning` | object | Informational warning which replaces the list of backend services when the list is empty. |
| `warning.code` | string enum | \[Output Only\] A warning code, if applicable. For example, Compute Engine returns NO_RESULTS_ON_PAGE if there are no results in the response. Values: `CLEANUP_FAILED`, `DEPRECATED_RESOURCE_USED`, `DEPRECATED_TYPE_USED`, `DISK_SIZE_LARGER_THAN_IMAGE_SIZE`, `EXPERIMENTAL_TYPE_USED`, `EXTERNAL_API_WARNING`, `FIELD_VALUE_OVERRIDEN` (deprecated, see Notes), `INJECTED_KERNELS_DEPRECATED`, `INVALID_HEALTH_CHECK_FOR_DYNAMIC_WIEGHTED_LB`, `LARGE_DEPLOYMENT_WARNING`, `LIST_OVERHEAD_QUOTA_EXCEED`, `MISSING_TYPE_DEPENDENCY`, `NEXT_HOP_ADDRESS_NOT_ASSIGNED`, `NEXT_HOP_CANNOT_IP_FORWARD`, `NEXT_HOP_INSTANCE_HAS_NO_IPV6_INTERFACE`, `NEXT_HOP_INSTANCE_NOT_FOUND`, `NEXT_HOP_INSTANCE_NOT_ON_NETWORK`, `NEXT_HOP_NOT_RUNNING`, `NOT_CRITICAL_ERROR`, `NO_RESULTS_ON_PAGE`, `PARTIAL_SUCCESS`, `QUOTA_INFO_UNAVAILABLE`, `REQUIRED_TOS_AGREEMENT`, `RESOURCE_IN_USE_BY_OTHER_RESOURCE_WARNING`, `RESOURCE_NOT_DELETED`, `SCHEMA_VALIDATION_IGNORED`, `SINGLE_INSTANCE_PROPERTY_TEMPLATE`, `UNDECLARED_PROPERTIES`, `UNREACHABLE`. |
| `warning.data` | `array<object>` | \[Output Only\] Metadata about this warning in key: value format. For example: "data": \[ { "key": "scope", "value": "zones/us-east1-d" }\] |
| `warning.data[].key` | string | \[Output Only\] A key that provides more detail on the warning being returned. For example, for warnings where there are no results in a list request for a particular zone, this key might be scope and the key value might be the zone name. Other examples might be a key indicating a deprecated resource and a suggested replacement, or a warning about invalid network settings (for example, if an instance attempts to perform IP forwarding but is not enabled for IP forwarding). |
| `warning.data[].value` | string | \[Output Only\] A warning data value corresponding to the key. |
| `warning.message` | string | \[Output Only\] A human-readable description of the warning code. |

### `TargetHttpsProxiesSetCertificateMapRequest` fields

| Field | Type | Description |
|---|---|---|
| `certificateMap` | string | URL of the Certificate Map to associate with this TargetHttpsProxy. Accepted format is//certificatemanager.googleapis.com/projects/{project}/locations/{location}/certificateMaps/{resourceName}. |

## Notes

- Generated from the Discovery document(s) v1, preview, beta, alpha of `compute` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/compute.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.v1.json, preview (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.preview.json, beta (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.beta.json, alpha (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/compute.alpha.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Fields of an inline object (a field whose Discovery definition has its own `properties`) are listed as `parent.child` rows below the parent row; `[]` marks the elements of an array, for example `access[].role`.
- Deprecated enum values: a value marked "(deprecated)" in a Values list is marked deprecated in the Discovery document (its `enumDeprecated` entry, or an `enumDescriptions` entry that begins with "Deprecated"); where that entry reads "Deprecated: Use `X` instead.", the mark names `X`. Use the named replacement, or a value that is not deprecated, in new requests.
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- Descriptions not marked as corrected are verbatim from Discovery, which drops angle-bracket placeholders of the source comments (on this page: `TargetHttpsProxiesSetCertificateMapRequest.certificateMap`): a format such as `projects//locations/global` stands for `projects/{project}/locations/global` (likewise `"@.iam.gserviceaccount.com"` lost the account ID before `@`, and a name format ending in a collection such as `projects/*/locations/*/registrations/` lost its last ID), and an expression such as `... && in labels` lost its left operand (for example `'label_value' in labels`). Check the method or field in the product's REST reference before relying on such a format.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `Snapshot.storageBytesStatus` (v1, preview, beta) (its Discovery description). Replacement or status stated in the description: "\[Deprecated\] Instead, check the storageBytes field."
- Deprecated: `Snapshot.storageBytesStatus` (alpha) (its Discovery description). Replacement or status stated in the description: "\[Deprecated\] Instead, check the storageBytes field."
- Deprecated: `SourceInstanceProperties` (v1, preview, beta, alpha) (the schema; its Discovery description). Replacement or status stated in the description: "DEPRECATED: Please use compute#instanceProperties instead."
- Deprecated: `StoragePool.provisionedIops` (alpha) (its Discovery description). Replacement or status stated in the description: "DEPRECATED -- use "pool provisioned IOPS"."
- Deprecated: `StoragePool.provisionedThroughput` (alpha) (its Discovery description). Replacement or status stated in the description: "DEPRECATED -- use "pool provisioned throughput"."
- Deprecated: `StoragePool.sizeGb` (alpha) (its Discovery description). Replacement or status stated in the description: "DEPRECATED -- use "pool provisioned capacity gb"."
- Deprecated: `StoragePoolResourceStatus.aggregateDiskProvisionedIops` (alpha) (its Discovery description). Replacement or status stated in the description: "DEPRECATED -- use "total_provisioned_disk_iops"." REST JSON field name of the replacement (a separate field with its own type; see its row): `totalProvisionedDiskIops` (`total_provisioned_disk_iops` in the description).
- Deprecated: `StoragePoolResourceStatus.aggregateDiskSizeGb` (alpha) (its Discovery description). Replacement or status stated in the description: "DEPRECATED -- use "total provisioned disk size gb"."
- Deprecated: `StoragePoolResourceStatus.maxAggregateDiskSizeGb` (alpha) (its Discovery description). Replacement or status stated in the description: "DEPRECATED -- use "max provisioned disk size gb""
- Deprecated: `StoragePoolResourceStatus.numberOfDisks` (alpha) (its Discovery description). Replacement or status stated in the description: "DEPRECATED -- use "disk count"."
- Deprecated: `StoragePoolResourceStatus.usedBytes` (alpha) (its Discovery description). Replacement or status stated in the description: "DEPRECATED -- use "pool used capacity"."
- Deprecated: `StoragePoolResourceStatus.usedReducedBytes` (alpha) (its Discovery description). Replacement or status stated in the description: "DEPRECATED -- do not use, will be removed."
- Deprecated: `StoragePoolResourceStatus.usedThroughput` (alpha) (its Discovery description). Replacement or status stated in the description: "DEPRECATED -- use "pool used throughput"."
- Deprecated: `StoragePoolType.minSizeGb` (v1, preview, beta, alpha) (its Discovery description). Replacement or status stated in the description: "Use minPoolProvisionedCapacityGb instead."
- Deprecated: `Subnetwork.enablePrivateV6Access` (alpha) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated in favor of enable in PrivateIpv6GoogleAccess."
- Source: https://compute.googleapis.com/$discovery/rest?version=v1, https://compute.googleapis.com/$discovery/rest?version=preview, https://compute.googleapis.com/$discovery/rest?version=beta, https://compute.googleapis.com/$discovery/rest?version=alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
