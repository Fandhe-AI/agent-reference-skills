---
source: https://storage.googleapis.com/$discovery/rest?version=v1
---

# Cloud Storage JSON API message schemas (storage)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/storage/`.

### `AdvanceRelocateBucketOperationRequest`

- An AdvanceRelocateBucketOperation request.
- Version: v1

### `AnywhereCache`

- An Anywhere Cache instance.
- Version: v1

### `AnywhereCaches`

- A list of Anywhere Caches.
- Version: v1

### `Bucket`

- A bucket.
- Version: v1

### `BucketAccessControl`

- An access-control entry.
- Version: v1

### `BucketAccessControls`

- An access-control list.
- Version: v1

### `BucketStorageLayout`

- The storage layout configuration of a bucket.
- Version: v1

### `Buckets`

- A list of buckets.
- Version: v1

### `BulkRestoreObjectsRequest`

- A bulk restore objects request.
- Version: v1

### `ComposeRequest`

- A Compose request.
- Version: v1

### `Expr`

- Represents an expression text. Example: title: "User account presence" description: "Determines whether the request has a user account" expression: "size(request.user) > 0"
- Version: v1

### `Folder`

- A folder. Only available in buckets with hierarchical namespace enabled.
- Version: v1

### `Folders`

- A list of folders.
- Version: v1

### `GoogleLongrunningListOperationsResponse`

- The response message for storage.buckets.operations.list.
- Version: v1

### `GoogleLongrunningOperation`

- This resource represents a long-running operation that is the result of a network API call.
- Version: v1

### `GoogleRpcStatus`

- The "Status" type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each "Status" message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v1

### `HmacKey`

- JSON template to produce a JSON-style HMAC Key resource for Create responses.
- Version: v1

### `HmacKeyMetadata`

- JSON template to produce a JSON-style HMAC Key metadata resource.
- Version: v1

### `HmacKeysMetadata`

- A list of hmacKeys.
- Version: v1

### `ManagedFolder`

- A managed folder.
- Version: v1

### `ManagedFolders`

- A list of managed folders.
- Version: v1

### `Notification`

- A subscription to receive Google PubSub notifications.
- Version: v1

### `Notifications`

- A list of notification subscriptions.
- Version: v1

### `Object`

- An object.
- Version: v1

### `ObjectAccessControl`

- An access-control entry.
- Version: v1

### `ObjectAccessControls`

- An access-control list.
- Version: v1

### `ObjectCustomContextPayload`

- The payload of a single user-defined object context.
- Version: v1

### `ObjectFullContext`

- A full representation of an object context.
- Version: v1

### `Objects`

- A list of objects.
- Version: v1

### `Policy`

- A bucket/object/managedFolder IAM policy.
- Version: v1

### `RapidCache`

- A Rapid Cache instance.
- Version: v1

### `RapidCacheConfig`

- Configuration options for the rapid cache of a managed folder.
- Version: v1

### `RapidCachePolicy`

- The rapid cache policy configuration for a managed folder.
- Version: v1

### `RapidCaches`

- A list of Rapid Caches.
- Version: v1

### `RelocateBucketRequest`

- A Relocate Bucket request.
- Version: v1

### `RewriteResponse`

- A rewrite response.
- Version: v1

### `ServiceAccount`

- A subscription to receive Google PubSub notifications.
- Version: v1

### `TestIamPermissionsResponse`

- A storage.(buckets|objects|managedFolders).testIamPermissions response.
- Version: v1

### Shape of `AdvanceRelocateBucketOperationRequest`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "expireTime": "string (date-time)",
  "ttl": "string (google-duration)"
}
```

### Example `AdvanceRelocateBucketOperationRequest` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "expireTime": "2026-01-01T00:00:00Z",
  "ttl": "0s"
}
```

## Options / Props

### `AdvanceRelocateBucketOperationRequest` fields

| Field | Type | Description |
|---|---|---|
| `expireTime` | string (date-time) | Specifies the time when the relocation will revert to the sync stage if the relocation hasn't succeeded. |
| `ttl` | string (google-duration) | Specifies the duration after which the relocation will revert to the sync stage if the relocation hasn't succeeded. Optional, if not supplied, a default value of 12h will be used. |

### `AnywhereCache` fields

| Field | Type | Description |
|---|---|---|
| `admissionPolicy` | string | The cache-level entry admission policy. |
| `anywhereCacheId` | string | The ID of the Anywhere cache instance. |
| `bucket` | string | The name of the bucket containing this cache instance. |
| `createTime` | string (date-time) | The creation time of the cache instance in RFC 3339 format. |
| `id` | string | The ID of the resource, including the bucket name and Anywhere Cache ID, in the format {bucket}/{anywhereCacheId}. For example, example-bucket/us-east1-b. |
| `ingestOnWrite` | boolean | Specifies whether objects are ingested into the cache upon write. |
| `kind` | string | The kind of item this is. For Anywhere Cache, this is always storage#anywhereCache. |
| `pendingUpdate` | boolean | True if the cache instance has an active Update long-running operation. |
| `selfLink` | string | The link to this cache instance. |
| `state` | string | The current state of the cache instance. |
| `ttl` | string (google-duration) | The TTL of all cache entries in whole seconds. e.g., "7200s". |
| `updateTime` | string (date-time) | The modification time of the cache instance metadata in RFC 3339 format. |
| `zone` | string | The zone in which the cache instance is running. For example, us-central1-a. |

### `AnywhereCaches` fields

| Field | Type | Description |
|---|---|---|
| `items` | `array<AnywhereCache>` | The list of items. |
| `kind` | string | The kind of item this is. For lists of Anywhere Caches, this is always storage#anywhereCaches. |
| `nextPageToken` | string | The continuation token, used to page through large result sets. Provide this value in a subsequent request to return the next page of results. |

### `Bucket` fields

| Field | Type | Description |
|---|---|---|
| `acl` | `array<BucketAccessControl>` | Access controls on the bucket. |
| `autoclass` | object | The bucket's Autoclass configuration. |
| `autoclass.enabled` | boolean | Whether or not Autoclass is enabled on this bucket |
| `autoclass.terminalStorageClass` | string | The storage class that objects in the bucket eventually transition to if they are not read for a certain length of time. Valid values are NEARLINE and ARCHIVE. |
| `autoclass.terminalStorageClassUpdateTime` | string (date-time) | A date and time in RFC 3339 format representing the time of the most recent update to "terminalStorageClass". |
| `autoclass.toggleTime` | string (date-time) | A date and time in RFC 3339 format representing the instant at which "enabled" was last toggled. |
| `billing` | object | The bucket's billing configuration. |
| `billing.requesterPays` | boolean | When set to true, Requester Pays is enabled for this bucket. |
| `cors` | `array<object>` | The bucket's Cross-Origin Resource Sharing (CORS) configuration. |
| `cors[].maxAgeSeconds` | integer (int32) | The value, in seconds, to return in the Access-Control-Max-Age header used in preflight responses. |
| `cors[].method` | `array<string>` | The list of HTTP methods on which to include CORS response headers, (GET, OPTIONS, POST, etc) Note: "\*" is permitted in the list of methods, and means "any method". |
| `cors[].origin` | `array<string>` | The list of Origins eligible to receive CORS response headers. Note: "\*" is permitted in the list of origins, and means "any Origin". |
| `cors[].responseHeader` | `array<string>` | The list of HTTP headers other than the simple response headers to give permission for the user-agent to share across domains. |
| `customPlacementConfig` | object | The bucket's custom placement configuration for Custom Dual Regions. |
| `customPlacementConfig.dataLocations` | `array<string>` | The list of regional locations in which data is placed. |
| `defaultEventBasedHold` | boolean | The default value for event-based hold on newly created objects in this bucket. Event-based hold is a way to retain objects indefinitely until an event occurs, signified by the hold's release. After being released, such objects will be subject to bucket-level retention (if any). One sample use case of this flag is for banks to hold loan documents for at least 3 years after loan is paid in full. Here, bucket-level retention is 3 years and the event is loan being paid in full. In this example, these objects will be held intact for any number of years until the event has occurred (event-based hold on the object is released) and then 3 more years after that. That means retention duration of the objects begins from the moment event-based hold transitioned from true to false. Objects under event-based hold cannot be deleted, overwritten or archived until the hold is removed. |
| `defaultObjectAcl` | `array<ObjectAccessControl>` | Default access controls to apply to new objects when no ACL is provided. |
| `encryption` | object | Encryption configuration for a bucket. |
| `encryption.customerManagedEncryptionEnforcementConfig` | object | If set, the new objects created in this bucket must comply with this enforcement config. Changing this has no effect on existing objects; it applies to new objects only. If omitted, the new objects are allowed to be encrypted with Customer Managed Encryption type by default. |
| `encryption.customerManagedEncryptionEnforcementConfig.effectiveTime` | string (date-time) | Server-determined value that indicates the time from which configuration was enforced and effective. This value is in RFC 3339 format. |
| `encryption.customerManagedEncryptionEnforcementConfig.restrictionMode` | string enum | Restriction mode for Customer-Managed Encryption Keys. Defaults to NotRestricted. Values: `NotRestricted`, `FullyRestricted`. |
| `encryption.customerSuppliedEncryptionEnforcementConfig` | object | If set, the new objects created in this bucket must comply with this enforcement config. Changing this has no effect on existing objects; it applies to new objects only. If omitted, the new objects are allowed to be encrypted with Customer Supplied Encryption type by default. |
| `encryption.customerSuppliedEncryptionEnforcementConfig.effectiveTime` | string (date-time) | Server-determined value that indicates the time from which configuration was enforced and effective. This value is in RFC 3339 format. |
| `encryption.customerSuppliedEncryptionEnforcementConfig.restrictionMode` | string enum | Restriction mode for Customer-Supplied Encryption Keys. Defaults to NotRestricted. Values: `NotRestricted`, `FullyRestricted`. |
| `encryption.defaultKmsKeyName` | string | A Cloud KMS key that will be used to encrypt objects inserted into this bucket, if no encryption method is specified. |
| `encryption.googleManagedEncryptionEnforcementConfig` | object | If set, the new objects created in this bucket must comply with this enforcement config. Changing this has no effect on existing objects; it applies to new objects only. If omitted, the new objects are allowed to be encrypted with Google Managed Encryption type by default. |
| `encryption.googleManagedEncryptionEnforcementConfig.effectiveTime` | string (date-time) | Server-determined value that indicates the time from which configuration was enforced and effective. This value is in RFC 3339 format. |
| `encryption.googleManagedEncryptionEnforcementConfig.restrictionMode` | string enum | Restriction mode for Google-Managed Encryption Keys. Defaults to NotRestricted. Values: `NotRestricted`, `FullyRestricted`. |
| `etag` | string | HTTP 1.1 Entity tag for the bucket. |
| `generation` | string (int64) | The generation of this bucket. |
| `hardDeleteTime` | string (date-time) | The hard delete time of the bucket in RFC 3339 format. |
| `hierarchicalNamespace` | object | The bucket's hierarchical namespace configuration. |
| `hierarchicalNamespace.enabled` | boolean | When set to true, hierarchical namespace is enabled for this bucket. |
| `iamConfiguration` | object | The bucket's IAM configuration. |
| `iamConfiguration.bucketPolicyOnly` | object | The bucket's uniform bucket-level access configuration. The feature was formerly known as Bucket Policy Only. For backward compatibility, this field will be populated with identical information as the uniformBucketLevelAccess field. We recommend using the uniformBucketLevelAccess field to enable and disable the feature. |
| `iamConfiguration.bucketPolicyOnly.enabled` | boolean | If set, access is controlled only by bucket-level or above IAM policies. |
| `iamConfiguration.bucketPolicyOnly.lockedTime` | string (date-time) | The deadline for changing iamConfiguration.bucketPolicyOnly.enabled from true to false in RFC 3339 format. iamConfiguration.bucketPolicyOnly.enabled may be changed from true to false until the locked time, after which the field is immutable. |
| `iamConfiguration.publicAccessPrevention` | string | The bucket's Public Access Prevention configuration. Currently, 'inherited' and 'enforced' are supported. |
| `iamConfiguration.uniformBucketLevelAccess` | object | The bucket's uniform bucket-level access configuration. |
| `iamConfiguration.uniformBucketLevelAccess.enabled` | boolean | If set, access is controlled only by bucket-level or above IAM policies. |
| `iamConfiguration.uniformBucketLevelAccess.lockedTime` | string (date-time) | The deadline for changing iamConfiguration.uniformBucketLevelAccess.enabled from true to false in RFC 3339 format. iamConfiguration.uniformBucketLevelAccess.enabled may be changed from true to false until the locked time, after which the field is immutable. |
| `id` | string | The ID of the bucket. For buckets, the id and name properties are the same. |
| `ipFilter` | object | The bucket's IP filter configuration. Specifies the network sources that are allowed to access the operations on the bucket, as well as its underlying objects. Only enforced when the mode is set to 'Enabled'. |
| `ipFilter.allowAllServiceAgentAccess` | boolean | Whether to allow all service agents to access the bucket regardless of the IP filter configuration. |
| `ipFilter.allowCrossOrgVpcs` | boolean | Whether to allow cross-org VPCs in the bucket's IP filter configuration. |
| `ipFilter.mode` | string | The mode of the IP filter. Valid values are 'Enabled' and 'Disabled'. |
| `ipFilter.publicNetworkSource` | object | The public network source of the bucket's IP filter. |
| `ipFilter.publicNetworkSource.allowedIpCidrRanges` | `array<string>` | The list of public IPv4, IPv6 cidr ranges that are allowed to access the bucket. |
| `ipFilter.vpcNetworkSources` | `array<object>` | The list of VPC network (https://cloud.google.com/vpc/docs/vpc) sources of the bucket's IP filter. |
| `ipFilter.vpcNetworkSources[].allowedIpCidrRanges` | `array<string>` | The list of IPv4, IPv6 cidr ranges subnetworks that are allowed to access the bucket. |
| `ipFilter.vpcNetworkSources[].network` | string | Name of the network. Format: projects/{PROJECT_ID}/global/networks/{NETWORK_NAME} |
| `kind` | string | The kind of item this is. For buckets, this is always storage#bucket. |
| `labels` | `map<string, string>` | User-provided labels, in key/value pairs. |
| `lifecycle` | object | The bucket's lifecycle configuration. See Lifecycle Management (https://cloud.google.com/storage/docs/lifecycle) for more information. |
| `lifecycle.rule` | `array<object>` | A lifecycle management rule, which is made of an action to take and the condition(s) under which the action will be taken. |
| `lifecycle.rule[].action` | object | The action to take. |
| `lifecycle.rule[].action.storageClass` | string | Target storage class. Required iff the type of the action is SetStorageClass. |
| `lifecycle.rule[].action.type` | string | Type of the action. Currently, only Delete, SetStorageClass, and AbortIncompleteMultipartUpload are supported. |
| `lifecycle.rule[].condition` | object | The condition(s) under which the action will be taken. |
| `lifecycle.rule[].condition.age` | integer (int32) | Age of an object (in days). This condition is satisfied when an object reaches the specified age. |
| `lifecycle.rule[].condition.createdBefore` | string (date) | A date in RFC 3339 format with only the date part (for instance, "2013-01-15"). This condition is satisfied when an object is created before midnight of the specified date in UTC. |
| `lifecycle.rule[].condition.customTimeBefore` | string (date) | A date in RFC 3339 format with only the date part (for instance, "2013-01-15"). This condition is satisfied when the custom time on an object is before this date in UTC. |
| `lifecycle.rule[].condition.daysSinceCustomTime` | integer (int32) | Number of days elapsed since the user-specified timestamp set on an object. The condition is satisfied if the days elapsed is at least this number. If no custom timestamp is specified on an object, the condition does not apply. |
| `lifecycle.rule[].condition.daysSinceNoncurrentTime` | integer (int32) | Number of days elapsed since the noncurrent timestamp of an object. The condition is satisfied if the days elapsed is at least this number. This condition is relevant only for versioned objects. The value of the field must be a nonnegative integer. If it's zero, the object version will become eligible for Lifecycle action as soon as it becomes noncurrent. |
| `lifecycle.rule[].condition.isLive` | boolean | Relevant only for versioned objects. If the value is true, this condition matches live objects; if the value is false, it matches archived objects. |
| `lifecycle.rule[].condition.matchesPattern` | string | A regular expression that satisfies the RE2 syntax. This condition is satisfied when the name of the object matches the RE2 pattern. Note: This feature is currently in the "Early Access" launch stage and is only available to a whitelisted set of users; that means that this feature may be changed in backward-incompatible ways and that it is not guaranteed to be released. |
| `lifecycle.rule[].condition.matchesPrefix` | `array<string>` | List of object name prefixes. This condition will be satisfied when at least one of the prefixes exactly matches the beginning of the object name. |
| `lifecycle.rule[].condition.matchesStorageClass` | `array<string>` | Objects having any of the storage classes specified by this condition will be matched. Values include MULTI_REGIONAL, REGIONAL, NEARLINE, COLDLINE, ARCHIVE, STANDARD, and DURABLE_REDUCED_AVAILABILITY. |
| `lifecycle.rule[].condition.matchesSuffix` | `array<string>` | List of object name suffixes. This condition will be satisfied when at least one of the suffixes exactly matches the end of the object name. |
| `lifecycle.rule[].condition.noncurrentTimeBefore` | string (date) | A date in RFC 3339 format with only the date part (for instance, "2013-01-15"). This condition is satisfied when the noncurrent time on an object is before this date in UTC. This condition is relevant only for versioned objects. |
| `lifecycle.rule[].condition.numNewerVersions` | integer (int32) | Relevant only for versioned objects. If the value is N, this condition is satisfied when there are at least N versions (including the live version) newer than this version of the object. |
| `lifecycle.rule[].condition.sizeAboveBytes` | string (int64) | Objects having a size greater than this value in bytes will be matched. |
| `lifecycle.rule[].condition.sizeBelowBytes` | string (int64) | Objects having a size less than this value in bytes will be matched. |
| `location` | string | The location of the bucket. Object data for objects in the bucket resides in physical storage within this region. Defaults to US. See the Developer's Guide (https://cloud.google.com/storage/docs/locations) for the authoritative list. |
| `locationType` | string | The type of the bucket location. |
| `logging` | object | The bucket's logging configuration, which defines the destination bucket and optional name prefix for the current bucket's logs. |
| `logging.logBucket` | string | The destination bucket where the current bucket's logs should be placed. |
| `logging.logObjectPrefix` | string | A prefix for log object names. |
| `metageneration` | string (int64) | The metadata generation of this bucket. |
| `name` | string | The name of the bucket. |
| `objectRetention` | object | The bucket's object retention config. |
| `objectRetention.mode` | string | The bucket's object retention mode. Can be Enabled. |
| `owner` | object | The owner of the bucket. This is always the project team's owner group. |
| `owner.entity` | string | The entity, in the form project-owner-projectId. |
| `owner.entityId` | string | The ID for the entity. |
| `projectNumber` | string (uint64) | The project number of the project the bucket belongs to. |
| `retentionPolicy` | object | The bucket's retention policy. The retention policy enforces a minimum retention time for all objects contained in the bucket, based on their creation time. Any attempt to overwrite or delete objects younger than the retention period will result in a PERMISSION_DENIED error. An unlocked retention policy can be modified or removed from the bucket via a storage.buckets.update operation. A locked retention policy cannot be removed or shortened in duration for the lifetime of the bucket. Attempting to remove or decrease period of a locked retention policy will result in a PERMISSION_DENIED error. |
| `retentionPolicy.effectiveTime` | string (date-time) | Server-determined value that indicates the time from which policy was enforced and effective. This value is in RFC 3339 format. |
| `retentionPolicy.isLocked` | boolean | Once locked, an object retention policy cannot be modified. |
| `retentionPolicy.retentionPeriod` | string (int64) | The duration in seconds that objects need to be retained. Retention duration must be greater than zero and less than 100 years. Note that enforcement of retention periods less than a day is not guaranteed. Such periods should only be used for testing purposes. |
| `rpo` | string | The Recovery Point Objective (RPO) of this bucket. Set to ASYNC_TURBO to turn on Turbo Replication on a bucket. |
| `satisfiesPZI` | boolean | Reserved for future use. |
| `satisfiesPZS` | boolean | Reserved for future use. |
| `selfLink` | string | The URI of this bucket. |
| `softDeletePolicy` | object | The bucket's soft delete policy, which defines the period of time that soft-deleted objects will be retained, and cannot be permanently deleted. |
| `softDeletePolicy.effectiveTime` | string (date-time) | Server-determined value that indicates the time from which the policy, or one with a greater retention, was effective. This value is in RFC 3339 format. |
| `softDeletePolicy.hardDeletePause` | object | The bucket's hard delete pause configuration. If set, soft-deleted objects in the bucket will not be permanently deleted until the hard delete pause is disabled. |
| `softDeletePolicy.hardDeletePause.effectiveTime` | string (date-time) | Server-determined value that indicates the time from which the hard delete pause became effective. This value is in RFC 3339 format. |
| `softDeletePolicy.hardDeletePause.enabled` | boolean | Whether hard deletions are paused. |
| `softDeletePolicy.retentionDurationSeconds` | string (int64) | The duration in seconds that soft-deleted objects in the bucket will be retained and cannot be permanently deleted. |
| `softDeleteTime` | string (date-time) | The soft delete time of the bucket in RFC 3339 format. |
| `storageClass` | string | The bucket's default storage class, used whenever no storageClass is specified for a newly-created object. This defines how objects in the bucket are stored and determines the SLA and the cost of storage. Values include MULTI_REGIONAL, REGIONAL, STANDARD, NEARLINE, COLDLINE, ARCHIVE, and DURABLE_REDUCED_AVAILABILITY. If this value is not specified when the bucket is created, it will default to STANDARD. For more information, see Storage Classes (https://cloud.google.com/storage/docs/storage-classes). |
| `timeCreated` | string (date-time) | The creation time of the bucket in RFC 3339 format. |
| `updated` | string (date-time) | The modification time of the bucket in RFC 3339 format. |
| `versioning` | object | The bucket's versioning configuration. |
| `versioning.enabled` | boolean | While set to true, versioning is fully enabled for this bucket. |
| `website` | object | The bucket's website configuration, controlling how the service behaves when accessing bucket contents as a web site. See the Static Website Examples (https://cloud.google.com/storage/docs/static-website) for more information. |
| `website.mainPageSuffix` | string | If the requested object path is missing, the service will ensure the path has a trailing '/', append this suffix, and attempt to retrieve the resulting object. This allows the creation of index.html objects to represent directory pages. |
| `website.notFoundPage` | string | If the requested object path is missing, and any mainPageSuffix object is missing, if applicable, the service will return the named object from this bucket as the content for a 404 Not Found result. |

### `BucketAccessControl` fields

| Field | Type | Description |
|---|---|---|
| `bucket` | string | The name of the bucket. |
| `domain` | string | The domain associated with the entity, if any. |
| `email` | string | The email address associated with the entity, if any. |
| `entity` | string | The entity holding the permission, in one of the following forms: - user-userId - user-email - group-groupId - group-email - domain-domain - project-team-projectId - allUsers - allAuthenticatedUsers Examples: - The user liz@example.com would be user-liz@example.com. - The group example@googlegroups.com would be group-example@googlegroups.com. - To refer to all members of the Google Apps for Business domain example.com, the entity would be domain-example.com. |
| `entityId` | string | The ID for the entity, if any. |
| `etag` | string | HTTP 1.1 Entity tag for the access-control entry. |
| `id` | string | The ID of the access-control entry. |
| `kind` | string | The kind of item this is. For bucket access control entries, this is always storage#bucketAccessControl. |
| `projectTeam` | object | The project team associated with the entity, if any. |
| `projectTeam.projectNumber` | string | The project number. |
| `projectTeam.team` | string | The team. |
| `role` | string | The access permission for the entity. |
| `selfLink` | string | The link to this access-control entry. |

### `BucketAccessControls` fields

| Field | Type | Description |
|---|---|---|
| `items` | `array<BucketAccessControl>` | The list of items. |
| `kind` | string | The kind of item this is. For lists of bucket access control entries, this is always storage#bucketAccessControls. |

### `BucketStorageLayout` fields

| Field | Type | Description |
|---|---|---|
| `bucket` | string | The name of the bucket. |
| `customPlacementConfig` | object | The bucket's custom placement configuration for Custom Dual Regions. |
| `customPlacementConfig.dataLocations` | `array<string>` | The list of regional locations in which data is placed. |
| `hierarchicalNamespace` | object | The bucket's hierarchical namespace configuration. |
| `hierarchicalNamespace.enabled` | boolean | When set to true, hierarchical namespace is enabled for this bucket. |
| `kind` | string | The kind of item this is. For storage layout, this is always storage#storageLayout. |
| `location` | string | The location of the bucket. |
| `locationType` | string | The type of the bucket location. |
| `rapidCacheInfo` | object | The Rapid Cache configuration for the bucket. |
| `rapidCacheInfo.cacheType` | string | The type of cache in the bucket. Set to `rapid-cache` or `rapid-cache-ultra`, only if there is a cache present. |

### `Buckets` fields

| Field | Type | Description |
|---|---|---|
| `items` | `array<Bucket>` | The list of items. |
| `kind` | string | The kind of item this is. For lists of buckets, this is always storage#buckets. |
| `nextPageToken` | string | The continuation token, used to page through large result sets. Provide this value in a subsequent request to return the next page of results. |
| `unreachable` | `array<string>` | The list of bucket resource names that could not be reached during the listing operation. |

### `BulkRestoreObjectsRequest` fields

| Field | Type | Description |
|---|---|---|
| `allowOverwrite` | boolean | If false (default), the restore will not overwrite live objects with the same name at the destination. This means some deleted objects may be skipped. If true, live objects will be overwritten resulting in a noncurrent object (if versioning is enabled). If versioning is not enabled, overwriting the object will result in a soft-deleted object. In either case, if a noncurrent object already exists with the same name, a live version can be written without issue. |
| `copySourceAcl` | boolean | If true, copies the source object's ACL; otherwise, uses the bucket's default object ACL. The default is false. |
| `createdAfterTime` | string (date-time) | Restores only the objects that were created after this time. |
| `createdBeforeTime` | string (date-time) | Restores only the objects that were created before this time. |
| `matchGlobs` | `array<string>` | Restores only the objects matching any of the specified glob(s). If this parameter is not specified, all objects will be restored within the specified time range. |
| `softDeletedAfterTime` | string (date-time) | Restores only the objects that were soft-deleted after this time. |
| `softDeletedBeforeTime` | string (date-time) | Restores only the objects that were soft-deleted before this time. |

### `ComposeRequest` fields

| Field | Type | Description |
|---|---|---|
| `deleteSourceObjects` | boolean | If true, the source objects will be deleted. |
| `destination` | Object | Properties of the resulting object. |
| `kind` | string | The kind of item this is. |
| `sourceObjects` | `array<object>` | The list of source objects that will be concatenated into a single object. |
| `sourceObjects[].generation` | string (int64) | The generation of this object to use as the source. |
| `sourceObjects[].name` | string | The source object's name. All source objects must reside in the same bucket. |
| `sourceObjects[].objectPreconditions` | object | Conditions that must be met for this operation to execute. |
| `sourceObjects[].objectPreconditions.ifGenerationMatch` | string (int64) | Only perform the composition if the generation of the source object that would be used matches this value. If this value and a generation are both specified, they must be the same value or the call will fail. |

### `Expr` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | An optional description of the expression. This is a longer text which describes the expression, e.g. when hovered over it in a UI. |
| `expression` | string | Textual representation of an expression in Common Expression Language syntax. The application context of the containing message determines which well-known feature set of CEL is supported. |
| `location` | string | An optional string indicating the location of the expression for error reporting, e.g. a file name and a position in the file. |
| `title` | string | An optional title for the expression, i.e. a short string describing its purpose. This can be used e.g. in UIs which allow to enter the expression. |

### `Folder` fields

| Field | Type | Description |
|---|---|---|
| `bucket` | string | The name of the bucket containing this folder. |
| `createTime` | string (date-time) | The creation time of the folder in RFC 3339 format. |
| `id` | string | The ID of the folder, including the bucket name, folder name. |
| `kind` | string | The kind of item this is. For folders, this is always storage#folder. |
| `metageneration` | string (int64) | The version of the metadata for this folder. Used for preconditions and for detecting changes in metadata. |
| `name` | string | The name of the folder. Required if not specified by URL parameter. |
| `pendingRenameInfo` | object | Only present if the folder is part of an ongoing rename folder operation. Contains information which can be used to query the operation status. |
| `pendingRenameInfo.operationId` | string | The ID of the rename folder operation. |
| `selfLink` | string | The link to this folder. |
| `updateTime` | string (date-time) | The modification time of the folder metadata in RFC 3339 format. |

### `Folders` fields

| Field | Type | Description |
|---|---|---|
| `items` | `array<Folder>` | The list of items. |
| `kind` | string | The kind of item this is. For lists of folders, this is always storage#folders. |
| `nextPageToken` | string | The continuation token, used to page through large result sets. Provide this value in a subsequent request to return the next page of results. |

### `GoogleLongrunningListOperationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `kind` | string | The kind of item this is. For lists of operations, this is always storage#operations. |
| `nextPageToken` | string | The continuation token, used to page through large result sets. Provide this value in a subsequent request to return the next page of results. |
| `operations` | `array<GoogleLongrunningOperation>` | A list of operations that matches the specified filter in the request. |

### `GoogleLongrunningOperation` fields

| Field | Type | Description |
|---|---|---|
| `done` | boolean | If the value is "false", it means the operation is still in progress. If "true", the operation is completed, and either "error" or "response" is available. |
| `error` | GoogleRpcStatus | The error result of the operation in case of failure or cancellation. |
| `kind` | string | The kind of item this is. For operations, this is always storage#operation. |
| `metadata` | `map<string, any>` | Service-specific metadata associated with the operation. It typically contains progress information and common metadata such as create time. Some services might not provide such metadata. Any method that returns a long-running operation should document the metadata type, if any. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | The server-assigned name, which is only unique within the same service that originally returns it. If you use the default HTTP mapping, the "name" should be a resource name ending with "operations/{operationId}". |
| `response` | `map<string, any>` | The normal response of the operation in case of success. If the original method returns no data on success, such as "Delete", the response is google.protobuf.Empty. If the original method is standard Get/Create/Update, the response should be the resource. For other methods, the response should have the type "XxxResponse", where "Xxx" is the original method name. For example, if the original method name is "TakeSnapshot()", the inferred response type is "TakeSnapshotResponse". `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `selfLink` | string | The link to this long running operation. |

### `GoogleRpcStatus` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. |

### `HmacKey` fields

| Field | Type | Description |
|---|---|---|
| `kind` | string | The kind of item this is. For HMAC keys, this is always storage#hmacKey. |
| `metadata` | HmacKeyMetadata | Key metadata. |
| `secret` | string | HMAC secret key material. |

### `HmacKeyMetadata` fields

| Field | Type | Description |
|---|---|---|
| `accessId` | string | The ID of the HMAC Key. |
| `etag` | string | HTTP 1.1 Entity tag for the HMAC key. |
| `id` | string | The ID of the HMAC key, including the Project ID and the Access ID. |
| `kind` | string | The kind of item this is. For HMAC Key metadata, this is always storage#hmacKeyMetadata. |
| `projectId` | string | Project ID owning the service account to which the key authenticates. |
| `selfLink` | string | The link to this resource. |
| `serviceAccountEmail` | string | The email address of the key's associated service account. |
| `state` | string | The state of the key. Can be one of ACTIVE, INACTIVE, or DELETED. |
| `timeCreated` | string (date-time) | The creation time of the HMAC key in RFC 3339 format. |
| `updated` | string (date-time) | The last modification time of the HMAC key metadata in RFC 3339 format. |

### `HmacKeysMetadata` fields

| Field | Type | Description |
|---|---|---|
| `items` | `array<HmacKeyMetadata>` | The list of items. |
| `kind` | string | The kind of item this is. For lists of hmacKeys, this is always storage#hmacKeysMetadata. |
| `nextPageToken` | string | The continuation token, used to page through large result sets. Provide this value in a subsequent request to return the next page of results. |

### `ManagedFolder` fields

| Field | Type | Description |
|---|---|---|
| `bucket` | string | The name of the bucket containing this managed folder. |
| `createTime` | string (date-time) | The creation time of the managed folder in RFC 3339 format. |
| `id` | string | The ID of the managed folder, including the bucket name and managed folder name. |
| `kind` | string | The kind of item this is. For managed folders, this is always storage#managedFolder. |
| `metageneration` | string (int64) | The version of the metadata for this managed folder. Used for preconditions and for detecting changes in metadata. |
| `name` | string | The name of the managed folder. Required if not specified by URL parameter. |
| `rapidCacheConfig` | RapidCacheConfig | The rapid cache configuration for the managed folder. |
| `selfLink` | string | The link to this managed folder. |
| `updateTime` | string (date-time) | The last update time of the managed folder metadata in RFC 3339 format. |

### `ManagedFolders` fields

| Field | Type | Description |
|---|---|---|
| `items` | `array<ManagedFolder>` | The list of items. |
| `kind` | string | The kind of item this is. For lists of managed folders, this is always storage#managedFolders. |
| `nextPageToken` | string | The continuation token, used to page through large result sets. Provide this value in a subsequent request to return the next page of results. |

### `Notification` fields

| Field | Type | Description |
|---|---|---|
| `custom_attributes` | `map<string, string>` | An optional list of additional attributes to attach to each Cloud PubSub message published for this notification subscription. |
| `etag` | string | HTTP 1.1 Entity tag for this subscription notification. |
| `event_types` | `array<string>` | If present, only send notifications about listed event types. If empty, sent notifications for all event types. |
| `id` | string | The ID of the notification. |
| `kind` | string | The kind of item this is. For notifications, this is always storage#notification. |
| `object_name_prefix` | string | If present, only apply this notification configuration to object names that begin with this prefix. |
| `payload_format` | string | The desired content of the Payload. |
| `selfLink` | string | The canonical URL of this notification. |
| `topic` | string | The Cloud PubSub topic to which this subscription publishes. Formatted as: '//pubsub.googleapis.com/projects/{project-identifier}/topics/{my-topic}' |

### `Notifications` fields

| Field | Type | Description |
|---|---|---|
| `items` | `array<Notification>` | The list of items. |
| `kind` | string | The kind of item this is. For lists of notifications, this is always storage#notifications. |

### `Object` fields

| Field | Type | Description |
|---|---|---|
| `acl` | `array<ObjectAccessControl>` | Access controls on the object. |
| `bucket` | string | The name of the bucket containing this object. |
| `cacheControl` | string | Cache-Control directive for the object data. If omitted, and the object is accessible to all anonymous users, the default will be public, max-age=3600. |
| `componentCount` | integer (int32) | Number of underlying components that make up this object. Components are accumulated by compose operations. |
| `contentDisposition` | string | Content-Disposition of the object data. |
| `contentEncoding` | string | Content-Encoding of the object data. |
| `contentLanguage` | string | Content-Language of the object data. |
| `contentType` | string | Content-Type of the object data. If an object is stored without a Content-Type, it is served as application/octet-stream. |
| `contexts` | object | User-defined or system-defined object contexts. Each object context is a key-payload pair, where the key provides the identification and the payload holds the associated value and additional metadata. |
| `contexts.custom` | `map<string, ObjectCustomContextPayload>` | User-defined object contexts. |
| `crc32c` | string | CRC32c checksum, as described in RFC 4960, Appendix B; encoded using base64 in big-endian byte order. For more information about using the CRC32c checksum, see Data Validation and Change Detection (https://cloud.google.com/storage/docs/data-validation). |
| `customTime` | string (date-time) | A timestamp in RFC 3339 format specified by the user for an object. |
| `customerEncryption` | object | Metadata of customer-supplied encryption key, if the object is encrypted by such a key. |
| `customerEncryption.encryptionAlgorithm` | string | The encryption algorithm. |
| `customerEncryption.keySha256` | string | SHA256 hash value of the encryption key. |
| `etag` | string | HTTP 1.1 Entity tag for the object. |
| `eventBasedHold` | boolean | Whether an object is under event-based hold. Event-based hold is a way to retain objects until an event occurs, which is signified by the hold's release (i.e. this value is set to false). After being released (set to false), such objects will be subject to bucket-level retention (if any). One sample use case of this flag is for banks to hold loan documents for at least 3 years after loan is paid in full. Here, bucket-level retention is 3 years and the event is the loan being paid in full. In this example, these objects will be held intact for any number of years until the event has occurred (event-based hold on the object is released) and then 3 more years after that. That means retention duration of the objects begins from the moment event-based hold transitioned from true to false. |
| `generation` | string (int64) | The content generation of this object. Used for object versioning. |
| `hardDeleteTime` | string (date-time) | This is the time (in the future) when the soft-deleted object will no longer be restorable. It is equal to the soft delete time plus the current soft delete retention duration of the bucket. |
| `id` | string | The ID of the object, including the bucket name, object name, and generation number. |
| `kind` | string | The kind of item this is. For objects, this is always storage#object. |
| `kmsKeyName` | string | Not currently supported. Specifying the parameter causes the request to fail with status code 400 - Bad Request. |
| `md5Hash` | string | MD5 hash of the data; encoded using base64. For more information about using the MD5 hash, see Data Validation and Change Detection (https://cloud.google.com/storage/docs/data-validation). |
| `mediaLink` | string | Media download link. |
| `metadata` | `map<string, string>` | User-provided metadata, in key/value pairs. |
| `metageneration` | string (int64) | The version of the metadata for this object at this generation. Used for preconditions and for detecting changes in metadata. A metageneration number is only meaningful in the context of a particular generation of a particular object. |
| `name` | string | The name of the object. Required if not specified by URL parameter. |
| `owner` | object | The owner of the object. This will always be the uploader of the object. |
| `owner.entity` | string | The entity, in the form user-userId. |
| `owner.entityId` | string | The ID for the entity. |
| `restoreToken` | string | Restore token used to differentiate deleted objects with the same name and generation. This field is only returned for deleted objects in hierarchical namespace buckets. |
| `retention` | object | A collection of object level retention parameters. |
| `retention.mode` | string | The bucket's object retention mode, can only be Unlocked or Locked. |
| `retention.retainUntilTime` | string (date-time) | A time in RFC 3339 format until which object retention protects this object. |
| `retentionExpirationTime` | string (date-time) | A server-determined value that specifies the earliest time that the object's retention period expires. This value is in RFC 3339 format. Note 1: This field is not provided for objects with an active event-based hold, since retention expiration is unknown until the hold is removed. Note 2: This value can be provided even when temporary hold is set (so that the user can reason about policy without having to first unset the temporary hold). |
| `selfLink` | string | The link to this object. |
| `size` | string (uint64) | Content-Length of the data in bytes. |
| `softDeleteTime` | string (date-time) | The time at which the object became soft-deleted in RFC 3339 format. |
| `storageClass` | string | Storage class of the object. |
| `temporaryHold` | boolean | Whether an object is under temporary hold. While this flag is set to true, the object is protected against deletion and overwrites. A common use case of this flag is regulatory investigations where objects need to be retained while the investigation is ongoing. Note that unlike event-based hold, temporary hold does not impact retention expiration time of an object. |
| `timeCreated` | string (date-time) | The creation time of the object in RFC 3339 format. |
| `timeDeleted` | string (date-time) | The time at which the object became noncurrent in RFC 3339 format. Will be returned if and only if this version of the object has been deleted. |
| `timeFinalized` | string (date-time) | The time when the object was finalized. |
| `timeStorageClassUpdated` | string (date-time) | The time at which the object's storage class was last changed. When the object is initially created, it will be set to timeCreated. |
| `updated` | string (date-time) | The modification time of the object metadata in RFC 3339 format. Set initially to object creation time and then updated whenever any metadata of the object changes. This includes changes made by a requester, such as modifying custom metadata, as well as changes made by Cloud Storage on behalf of a requester, such as changing the storage class based on an Object Lifecycle Configuration. |
| `zonalAvailabilityInfo` | object | Information about the object's availability in Rapid Cache Ultra (RCU) zonal caches. This field will only populate once the object is loaded into the cache. |
| `zonalAvailabilityInfo.availableZones` | `array<string>` | A list of zones where the object has a zonal copy. The zone names are expected to be in lower-dash case format (e.g., 'us-central1-a'). |

### `ObjectAccessControl` fields

| Field | Type | Description |
|---|---|---|
| `bucket` | string | The name of the bucket. |
| `domain` | string | The domain associated with the entity, if any. |
| `email` | string | The email address associated with the entity, if any. |
| `entity` | string | The entity holding the permission, in one of the following forms: - user-userId - user-email - group-groupId - group-email - domain-domain - project-team-projectId - allUsers - allAuthenticatedUsers Examples: - The user liz@example.com would be user-liz@example.com. - The group example@googlegroups.com would be group-example@googlegroups.com. - To refer to all members of the Google Apps for Business domain example.com, the entity would be domain-example.com. |
| `entityId` | string | The ID for the entity, if any. |
| `etag` | string | HTTP 1.1 Entity tag for the access-control entry. |
| `generation` | string (int64) | The content generation of the object, if applied to an object. |
| `id` | string | The ID of the access-control entry. |
| `kind` | string | The kind of item this is. For object access control entries, this is always storage#objectAccessControl. |
| `object` | string | The name of the object, if applied to an object. |
| `projectTeam` | object | The project team associated with the entity, if any. |
| `projectTeam.projectNumber` | string | The project number. |
| `projectTeam.team` | string | The team. |
| `role` | string | The access permission for the entity. |
| `selfLink` | string | The link to this access-control entry. |

### `ObjectAccessControls` fields

| Field | Type | Description |
|---|---|---|
| `items` | `array<ObjectAccessControl>` | The list of items. |
| `kind` | string | The kind of item this is. For lists of object access control entries, this is always storage#objectAccessControls. |

### `ObjectCustomContextPayload` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (date-time) | The time at which the object context was created in RFC 3339 format. |
| `extendedDataTypeUrl` | string | The type URL of the object context's extended data. |
| `updateTime` | string (date-time) | The time at which the object context was last updated in RFC 3339 format. |
| `value` | string | The value of the object context. |

### `ObjectFullContext` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (date-time) | The time at which the object context was created. This value is in RFC 3339 format. |
| `extendedData` | `map<string, any>` | The extended data of the object context. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `key` | string | The key of the object context. |
| `kind` | string | The kind of item this is. For ObjectFullContext, this is always storage#objectFullContext. |
| `type` | string enum | The type of the object context. Values: `CUSTOM`. |
| `updateTime` | string (date-time) | The time at which the object context was last updated. This value is in RFC 3339 format. |
| `value` | string | The value of the object context. |

### `Objects` fields

| Field | Type | Description |
|---|---|---|
| `items` | `array<Object>` | The list of items. |
| `kind` | string | The kind of item this is. For lists of objects, this is always storage#objects. |
| `nextPageToken` | string | The continuation token, used to page through large result sets. Provide this value in a subsequent request to return the next page of results. |
| `prefixes` | `array<string>` | The list of prefixes of objects matching-but-not-listed up to and including the requested delimiter. |

### `Policy` fields

| Field | Type | Description |
|---|---|---|
| `bindings` | `array<object>` | An association between a role, which comes with a set of permissions, and members who may assume that role. |
| `bindings[].condition` | Expr | The condition that is associated with this binding. NOTE: an unsatisfied condition will not allow user access via current binding. Different bindings, including their conditions, are examined independently. |
| `bindings[].members` | `array<string>` | A collection of identifiers for members who may assume the provided role. Recognized identifiers are as follows: - allUsers - A special identifier that represents anyone on the internet; with or without a Google account. - allAuthenticatedUsers - A special identifier that represents anyone who is authenticated with a Google account or a service account. - user:emailid - An email address that represents a specific account. For example, user:alice@gmail.com or user:joe@example.com. - serviceAccount:emailid - An email address that represents a service account. For example, serviceAccount:my-other-app@appspot.gserviceaccount.com . - group:emailid - An email address that represents a Google group. For example, group:admins@example.com. - domain:domain - A Google Apps domain name that represents all the users of that domain. For example, domain:google.com or domain:example.com. - projectOwner:projectid - Owners of the given project. For example, projectOwner:my-example-project - projectEditor:projectid - Editors of the given project. For example, projectEditor:my-example-project - projectViewer:projectid - Viewers of the given project. For example, projectViewer:my-example-project |
| `bindings[].role` | string | The role to which members belong. Two types of roles are supported: new IAM roles, which grant permissions that do not map directly to those provided by ACLs, and legacy IAM roles, which do map directly to ACL permissions. All roles are of the format roles/storage.specificRole. The new IAM roles are: - roles/storage.admin - Full control of Google Cloud Storage resources. - roles/storage.objectViewer - Read-Only access to Google Cloud Storage objects. - roles/storage.objectCreator - Access to create objects in Google Cloud Storage. - roles/storage.objectAdmin - Full control of Google Cloud Storage objects. The legacy IAM roles are: - roles/storage.legacyObjectReader - Read-only access to objects without listing. Equivalent to an ACL entry on an object with the READER role. - roles/storage.legacyObjectOwner - Read/write access to existing objects without listing. Equivalent to an ACL entry on an object with the OWNER role. - roles/storage.legacyBucketReader - Read access to buckets with object listing. Equivalent to an ACL entry on a bucket with the READER role. - roles/storage.legacyBucketWriter - Read access to buckets with object listing/creation/deletion. Equivalent to an ACL entry on a bucket with the WRITER role. - roles/storage.legacyBucketOwner - Read and write access to existing buckets with object listing/creation/deletion. Equivalent to an ACL entry on a bucket with the OWNER role. |
| `etag` | string (byte) | HTTP 1.1 Entity tag for the policy. |
| `kind` | string | The kind of item this is. For policies, this is always storage#policy. This field is ignored on input. |
| `resourceId` | string | The ID of the resource to which this policy belongs. Will be of the form projects/\_/buckets/bucket for buckets, projects/\_/buckets/bucket/objects/object for objects, and projects/\_/buckets/bucket/managedFolders/managedFolder. A specific generation may be specified by appending #generationNumber to the end of the object name, e.g. projects/\_/buckets/my-bucket/objects/data.txt#17. The current generation can be denoted with #0. This field is ignored on input. |
| `version` | integer (int32) | The IAM policy format version. |

### `RapidCache` fields

| Field | Type | Description |
|---|---|---|
| `admissionPolicy` | string | The cache-level entry admission policy. |
| `bucket` | string | The name of the bucket containing this cache instance. |
| `cacheType` | string | The type of Rapid Cache this represents. Valid values include: "rapid-cache" and "rapid-cache-ultra". |
| `createTime` | string (date-time) | The creation time of the cache instance in RFC 3339 format. |
| `id` | string | The ID of the resource, including the bucket name and Rapid Cache ID, in the format {bucket}/{rapidCacheId}. For example, example-bucket/us-east1-b. |
| `ingestOnWrite` | boolean | Specifies whether objects are ingested into the cache upon write. |
| `kind` | string | The kind of item this is. For Rapid Cache, this is always storage#rapidCache. |
| `pendingUpdate` | boolean | True if the cache instance has an active Update long-running operation. |
| `rapidCacheId` | string | The ID of the Rapid cache instance. |
| `selfLink` | string | The link to this cache instance. |
| `state` | string | The current state of the cache instance. |
| `ttl` | string (google-duration) | The TTL of all cache entries in whole seconds. e.g., "7200s". |
| `updateTime` | string (date-time) | The modification time of the cache instance metadata in RFC 3339 format. |
| `zone` | string | The zone in which the cache instance is running. For example, us-central1-a. |

### `RapidCacheConfig` fields

| Field | Type | Description |
|---|---|---|
| `policies` | `map<string, RapidCachePolicy>` | A map of rapid cache IDs to the corresponding `RapidCachePolicy` configurations for a managed folder. |

### `RapidCachePolicy` fields

| Field | Type | Description |
|---|---|---|
| `ingestOnWrite` | string enum | The ingest-on-write policy for objects in the managed folder. When set to `enabled`, objects are automatically ingested into the cache when they are written to the managed folder. Values: `enabled`, `unspecified`. |
| `rapidCacheId` | string | The unique identifier of the rapid cache. |

### `RapidCaches` fields

| Field | Type | Description |
|---|---|---|
| `items` | `array<RapidCache>` | The list of items. |
| `kind` | string | The kind of item this is. For lists of Rapid Caches, this is always storage#rapidCaches. |
| `nextPageToken` | string | The continuation token, used to page through large result sets. Provide this value in a subsequent request to return the next page of results. |

### `RelocateBucketRequest` fields

| Field | Type | Description |
|---|---|---|
| `destinationCustomPlacementConfig` | object | The bucket's new custom placement configuration if relocating to a Custom Dual Region. |
| `destinationCustomPlacementConfig.dataLocations` | `array<string>` | The list of regional locations in which data is placed. |
| `destinationKmsKeyName` | string | Resource name of a Cloud KMS key, of the form projects/my-project/locations/global/keyRings/my-kr/cryptoKeys/my-key. If set, is used to encrypt all objects in the destination bucket. |
| `destinationLocation` | string | The new location the bucket will be relocated to. |
| `validateOnly` | boolean | If true, validate the operation, but do not actually relocate the bucket. |

### `RewriteResponse` fields

| Field | Type | Description |
|---|---|---|
| `done` | boolean | true if the copy is finished; otherwise, false if the copy is in progress. This property is always present in the response. |
| `kind` | string | The kind of item this is. |
| `objectSize` | string (int64) | The total size of the object being copied in bytes. This property is always present in the response. |
| `resource` | Object | A resource containing the metadata for the copied-to object. This property is present in the response only when copying completes. |
| `rewriteToken` | string | A token to use in subsequent requests to continue copying data. This token is present in the response only when there is more data to copy. |
| `totalBytesRewritten` | string (int64) | The total bytes written so far, which can be used to provide a waiting user with a progress indicator. This property is always present in the response. |

### `ServiceAccount` fields

| Field | Type | Description |
|---|---|---|
| `email_address` | string | The ID of the notification. |
| `kind` | string | The kind of item this is. For notifications, this is always storage#notification. |

### `TestIamPermissionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `kind` | string | The kind of item this is. |
| `permissions` | `array<string>` | The permissions held by the caller. Permissions are always of the format storage.resource.capability, where resource is one of buckets, objects, or managedFolders. The supported permissions are as follows: - storage.buckets.delete - Delete bucket. - storage.buckets.get - Read bucket metadata. - storage.buckets.getIamPolicy - Read bucket IAM policy. - storage.buckets.create - Create bucket. - storage.buckets.list - List buckets. - storage.buckets.setIamPolicy - Update bucket IAM policy. - storage.buckets.update - Update bucket metadata. - storage.objects.delete - Delete object. - storage.objects.get - Read object data and metadata. - storage.objects.getIamPolicy - Read object IAM policy. - storage.objects.create - Create object. - storage.objects.list - List objects. - storage.objects.setIamPolicy - Update object IAM policy. - storage.objects.update - Update object metadata. - storage.managedFolders.delete - Delete managed folder. - storage.managedFolders.get - Read managed folder metadata. - storage.managedFolders.getIamPolicy - Read managed folder IAM policy. - storage.managedFolders.create - Create managed folder. - storage.managedFolders.list - List managed folders. - storage.managedFolders.setIamPolicy - Update managed folder IAM policy. |

## Notes

- Generated from the Discovery document(s) v1 of `storage` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/storage.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261117) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/storage.v1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Fields of an inline object (a field whose Discovery definition has its own `properties`) are listed as `parent.child` rows below the parent row; `[]` marks the elements of an array, for example `access[].role`.
- Corrected from the official docs (the Discovery text above is verbatim): the `ServiceAccount` type is described as "A subscription to receive Google PubSub notifications", its `email_address` as "The ID of the notification" and its `kind` as `storage#notification`; these texts are copied from `Notification`. `ServiceAccount` is the response of `storage.projects.serviceAccount.get` ("Get the email address of this project's Google Cloud Storage service account"): `email_address` is that service account's email address, and `kind` is `storage#serviceAccount` (the field default in Discovery).
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Source: https://storage.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
