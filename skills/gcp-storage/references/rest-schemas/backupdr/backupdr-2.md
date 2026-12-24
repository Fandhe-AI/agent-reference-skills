---
source:
  - https://backupdr.googleapis.com/$discovery/rest?version=v1
  - https://backupdr.googleapis.com/$discovery/rest?version=v1beta
---

# Backup and DR Service API message schemas (backupdr) (part 2/2)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/backupdr/`.

### `Location`

- A resource that represents a Google Cloud location.
- Version: v1 (same fields in v1beta)

### `LocationMetadata`

- Version: v1 (same fields in v1beta)

### `ManagementServer`

- ManagementServer describes a single BackupDR ManagementServer instance.
- Version: v1 (same fields in v1beta)

### `ManagementURI`

- ManagementURI for the Management Server resource.
- Version: v1 (same fields in v1beta)

### `MatchingCondition`

- MatchingCondition specifies a set of conditions for matching resources.
- Version: v1 (same fields in v1beta)

### `Metadata`

- A metadata key/value entry.
- Version: v1 (same fields in v1beta)

### `NetAppVolumeBackupPlanAssociationProperties`

- NetAppVolumeBackupPlanAssociationProperties represents NetApp Volume backup plan association properties in BackupPlanAssociation. .
- Version: v1 (same fields in v1beta)

### `NetAppVolumeBackupProperties`

- NetAppVolumeBackupProperties represents NetApp Volume backup properties in Backup. .
- Version: v1 (same fields in v1beta)

### `NetAppVolumeDataSourceProperties`

- NetAppVolumeDataSourceProperties represents NetApp Volume properties stored in DataSource. .
- Version: v1 (same fields in v1beta)

### `NetAppVolumeDataSourceReferenceProperties`

- NetAppVolumeDataSourceReferenceProperties represents NetApp Volume properties stored in DataSourceReference. .
- Version: v1 (same fields in v1beta)

### `NetworkConfig`

- Network configuration for ManagementServer instance.
- Version: v1 (same fields in v1beta)

### `NetworkInterface`

- A network interface resource attached to an instance. s
- Version: v1 (same fields in v1beta)

### `NetworkPerformanceConfig`

- Network performance configuration.
- Version: v1 (same fields in v1beta)

### `NodeAffinity`

- Node Affinity: the configuration of desired nodes onto which this Instance could be scheduled.
- Version: v1 (same fields in v1beta)

### `Operation`

- This resource represents a long-running operation that is the result of a network API call.
- Version: v1 (same fields in v1beta)

### `PitrSettings`

- Point in time recovery settings of the backup configuration resource.
- Version: v1 (same fields in v1beta)

### `Policy`

- An Identity and Access Management (IAM) policy, which specifies access controls for Google Cloud resources. A `Policy` is a collection of `bindings`. A `binding` binds one or more `members`, or principals, to a single `role`. Principals can be user accounts, service accounts, Google groups, and domains (such as G Suite). A `role` is a named list of permissions; each `role` can be an IAM predefined role or a user-created custom role. For some types of Google Cloud resources, a `binding` can also specify a `condition`, which is a logical expression that allows access to a resource only if the expression evaluates to `true`. A condition can add constraints based on attributes of the request, the resource, or both. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). The JSON and YAML examples of this description are shown below. For a description of IAM and its features, see the IAM documentation (https://cloud.google.com/iam/docs/).
- Version: v1 (same fields in v1beta)

Adapted (not in the official docs): the JSON example of the Discovery `Policy` description, quoted as a JSON block; only the trailing comma after the `condition.expression` value is removed, so that the block is valid JSON, and the `domain:google.com` member is written as `domain:example.com` (see Notes).

```json
{
  "bindings": [
    {
      "role": "roles/resourcemanager.organizationAdmin",
      "members": [
        "user:mike@example.com",
        "group:admins@example.com",
        "domain:example.com",
        "serviceAccount:my-project-id@appspot.gserviceaccount.com"
      ]
    },
    {
      "role": "roles/resourcemanager.organizationViewer",
      "members": [
        "user:eve@example.com"
      ],
      "condition": {
        "title": "expirable access",
        "description": "Does not grant access after Sep 2020",
        "expression": "request.time < timestamp('2020-10-01T00:00:00.000Z')"
      }
    }
  ],
  "etag": "BwWWja0YfJA=",
  "version": 3
}
```

Adapted (not in the official docs): the YAML example of the description, with line breaks and indentation restored from the source proto and the `domain:google.com` member written as `domain:example.com` (see Notes).

```yaml
bindings:
- members:
  - user:mike@example.com
  - group:admins@example.com
  - domain:example.com
  - serviceAccount:my-project-id@appspot.gserviceaccount.com
  role: roles/resourcemanager.organizationAdmin
- members:
  - user:eve@example.com
  role: roles/resourcemanager.organizationViewer
  condition:
    title: expirable access
    description: Does not grant access after Sep 2020
    expression: request.time < timestamp('2020-10-01T00:00:00.000Z')
etag: BwWWja0YfJA=
version: 3
```

### `PolicyEvaluationSummary`

- PolicyEvaluationSummary contains the summary of the last run of job that applies policy to matching resources.
- Version: v1 (same fields in v1beta)

### `PostRestoreConfig`

- Configuration for Post-Restore.
- Version: v1 (same fields in v1beta)

### `PostRestorePhaseInfo`

- Info for Post-Restore phase execution.
- Version: v1 (same fields in v1beta)

### `PreRestoreConfig`

- Configuration for Pre-Restore.
- Version: v1 (same fields in v1beta)

### `PreRestorePhaseInfo`

- Info for Pre-Restore phase execution.
- Version: v1 (same fields in v1beta)

### `PreparePhaseInfo`

- Info for Prepare phase execution.
- Version: v1 (same fields in v1beta)

### `ReconciliationOperationMetadata`

- Operation metadata returned by the CLH during resource state reconciliation.
- Version: v1beta

### `RegionDiskTargetEnvironment`

- RegionDiskTargetEnvironment represents the target environment for the disk.
- Version: v1 (same fields in v1beta)

### `RemoveDataSourceRequest`

- Message for deleting a DataSource.
- Version: v1 (same fields in v1beta)

### `ResourceBackupConfig`

- ResourceBackupConfig represents a resource along with its backup configurations.
- Version: v1 (same fields in v1beta)

### `RestoreBackupRequest`

- Request message for restoring from a Backup.
- Version: v1 (same fields in v1beta)

### `RestoreBackupResponse`

- Response message for restoring from a Backup.
- Version: v1

### `RestoreDiskFromInstanceOptions`

- Options for creating a disk from a source Compute Instance backup.
- Version: v1 (same fields in v1beta)

### `RestorePhaseInfo`

- Info for Restore phase execution.
- Version: v1 (same fields in v1beta)

### `RestoreTemplate`

- A `RestoreTemplate` encapsulates DR readiness configurations for validating backups.
- Version: v1 (same fields in v1beta)

### `RestoreTemplateExecution`

- A `RestoreTemplateExecution` represents a single historical or active execution run.
- Version: v1 (same fields in v1beta)

### `RestoreVerificationCleanupRule`

- Defines the specific cleanup action.
- Version: v1 (same fields in v1beta)

### `RestoreVerificationPlan`

- A `RestoreVerificationPlan` specifies the scheduling and clean-up template for automated restore verification. It contains a `schedule` to dictate when the verifications should run, and a `RestoreVerificationCleanupRule` for post-verification resource deletion.
- Version: v1 (same fields in v1beta)

### `RestoreVerificationPlanAssociation`

- A `RestoreVerificationPlanAssociation` binds a specific workload to a `RestoreVerificationPlan`.
- Version: v1 (same fields in v1beta)

### `RuleConfigInfo`

- Message for rules config info.
- Version: v1

### `RuleConfigInfo` (v1beta)

- Message for rules config info.
- Version: v1beta

### `RunRestoreTemplateRequest`

- Request message for running a RestoreTemplate.
- Version: v1 (same fields in v1beta)

### `Scheduling`

- Sets the scheduling options for an Instance.
- Version: v1 (same fields in v1beta)

### `SchedulingDuration`

- A SchedulingDuration represents a fixed-length span of time represented as a count of seconds and fractions of seconds at nanosecond resolution. It is independent of any calendar and concepts like "day" or "month". Range is approximately 10,000 years.
- Version: v1 (same fields in v1beta)

### `ServiceAccount`

- A service account.
- Version: v1 (same fields in v1beta)

### `ServiceLockInfo`

- ServiceLockInfo represents the details of a lock taken by the service on a Backup resource.
- Version: v1 (same fields in v1beta)

### `SetIamPolicyRequest`

- Request message for `SetIamPolicy` method.
- Version: v1 (same fields in v1beta)

### `SetInternalStatusRequest`

- Request message for SetStatusInternal method.
- Version: v1 (same fields in v1beta)

### `SetInternalStatusResponse`

- Response message from SetStatusInternal method.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `StandardSchedule`

- `StandardSchedule` defines a schedule that run within the confines of a defined window of days. We can define recurrence type for schedule as HOURLY, DAILY, WEEKLY, MONTHLY or YEARLY.
- Version: v1 (same fields in v1beta)

### `Status`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v1 (same fields in v1beta)

### `SubscribeTrialRequest`

- Request message for subscribing to a trial.
- Version: v1 (same fields in v1beta)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Tags`

- A set of instance tags.
- Version: v1 (same fields in v1beta)

### `TargetResource`

- Details of the target resource created/modified as part of restore.
- Version: v1

### `TestIamPermissionsRequest`

- Request message for `TestIamPermissions` method.
- Version: v1 (same fields in v1beta)

### `TestIamPermissionsResponse`

- Response message for `TestIamPermissions` method.
- Version: v1 (same fields in v1beta)

### `Trial`

- Represents a Trial for a project.
- Version: v1 (same fields in v1beta)

### `TriggerBackupRequest`

- Request message for triggering a backup.
- Version: v1 (same fields in v1beta)

### `TriggerRestoreCleanupRequest`

- Request message for triggering a restore cleanup.
- Version: v1 (same fields in v1beta)

### `TriggerRestoreVerificationRequest`

- Request message for TriggerRestoreVerification.
- Version: v1 (same fields in v1beta)

### `TriggerSummary`

- `TriggerSummary` contains the results of the most recent automated restore initiation and the next scheduled execution time.
- Version: v1 (same fields in v1beta)

### `VerificationConfig`

- Configuration for Verification.
- Version: v1 (same fields in v1beta)

### `VerificationPhaseInfo`

- Info for Verification phase execution.
- Version: v1 (same fields in v1beta)

### `VerificationSummary`

- VerificationSummary contains the status and timestamp of the latest Automated Verification test.
- Version: v1 (same fields in v1beta)

### `WeekDayOfMonth`

- `WeekDayOfMonth` defines the week day of the month on which the backups will run. The message combines a `WeekOfMonth` and `DayOfWeek` to produce values like `FIRST`/`MONDAY` or `LAST`/`FRIDAY`.
- Version: v1 (same fields in v1beta)

### `WorkforceIdentityBasedManagementURI`

- ManagementURI depending on the Workforce Identity i.e. either 1p or 3p.
- Version: v1 (same fields in v1beta)

### `WorkforceIdentityBasedOAuth2ClientID`

- OAuth Client ID depending on the Workforce Identity i.e. either 1p or 3p,
- Version: v1 (same fields in v1beta)

### Shape of `Location`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "displayName": "string",
  "labels": "map<string, string>",
  "locationId": "string",
  "metadata": "map<string, any>",
  "name": "string"
}
```

### Example `Location` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "displayName": "",
  "labels": {},
  "locationId": "",
  "metadata": {},
  "name": ""
}
```

## Options / Props

### `Location` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | The friendly name for this location, typically a nearby city name. For example, "Tokyo". |
| `labels` | `map<string, string>` | Cross-service attributes for the location. For example {"cloud.googleapis.com/region": "us-east1"} |
| `locationId` | string | The canonical id for this location. For example: `"us-east1"`. |
| `metadata` | `map<string, any>` | Service-specific metadata. For example the available capacity at the given location. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | Resource name for the location, which may vary between implementations. For example: `"projects/example-project/locations/us-east1"` |

### `LocationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `unsupportedFeatures` | `array<string enum>` | List of features that are not supported in the location. Values: `FEATURE_UNSPECIFIED`, `MANAGEMENT_SERVER`, `COMPUTE_INSTANCE`, `PROTECTION_SUMMARY`, `DISK`, `CLOUD_SQL`, `ALLOY_DB`, `FILESTORE`, `BV_AF`, `GOOGLE_CLOUD_NETAPP_VOLUME`, `CEP_MONITORING_COMPUTE_INSTANCE`, `CEP_MONITORING_DISK`, `BV_CUSTOM_PROBERS`, `FT_CUSTOM_PROBERS`. |

### `ManagementServer` fields

| Field | Type | Description |
|---|---|---|
| `baProxyUri` | `array<string>` | Output only. The hostname or ip address of the exposed AGM endpoints, used by BAs to connect to BA proxy. |
| `createTime` | string (google-datetime) | Output only. The time when the instance was created. |
| `description` | string | Optional. The description of the ManagementServer instance (2048 characters or less). |
| `etag` | string | Optional. Server specified ETag for the ManagementServer resource to prevent simultaneous updates from overwiting each other. |
| `labels` | `map<string, string>` | Optional. Resource labels to represent user provided metadata. Labels currently defined: 1. migrate_from_go= If set to true, the MS is created in migration ready mode. |
| `managementUri` | ManagementURI | Output only. The hostname or ip address of the exposed AGM endpoints, used by clients to connect to AGM/RD graphical user interface and APIs. |
| `name` | string | Output only. Identifier. The resource name. |
| `networks` | `array<NetworkConfig>` | Optional. VPC networks to which the ManagementServer instance is connected. For this version, only a single network is supported. This field is optional if MS is created without PSA |
| `oauth2ClientId` | string | Output only. The OAuth 2.0 client id is required to make API calls to the Backup and DR instance API of this ManagementServer. This is the value that should be provided in the 'aud' field of the OIDC ID Token (see openid specification https://openid.net/specs/openid-connect-core-1_0.html#IDToken). |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `state` | string enum | Output only. The ManagementServer state. Values: `INSTANCE_STATE_UNSPECIFIED`, `CREATING`, `READY`, `UPDATING`, `DELETING`, `REPAIRING`, `MAINTENANCE`, `ERROR`. |
| `type` | string enum | Optional. The type of the ManagementServer resource. Values: `INSTANCE_TYPE_UNSPECIFIED`, `BACKUP_RESTORE`. |
| `updateTime` | string (google-datetime) | Output only. The time when the instance was updated. |
| `workforceIdentityBasedManagementUri` | WorkforceIdentityBasedManagementURI | Output only. The hostnames of the exposed AGM endpoints for both types of user i.e. 1p and 3p, used to connect AGM/RM UI. |
| `workforceIdentityBasedOauth2ClientId` | WorkforceIdentityBasedOAuth2ClientID | Output only. The OAuth client IDs for both types of user i.e. 1p and 3p. |

### `ManagementURI` fields

| Field | Type | Description |
|---|---|---|
| `api` | string | Output only. The ManagementServer AGM/RD API URL. |
| `webUi` | string | Output only. The ManagementServer AGM/RD WebUI URL. |

### `MatchingCondition` fields

| Field | Type | Description |
|---|---|---|
| `labelCondition` | KeyValuePair | Optional. A condition that matches resources based on their labels. For MVP, this is limited to a single label match. |

### `Metadata` fields

| Field | Type | Description |
|---|---|---|
| `items` | `array<Entry>` | Optional. Array of key/value pairs. The total size of all keys and values must be less than 512 KB. |

### `NetAppVolumeBackupPlanAssociationProperties` fields

| Field | Type | Description |
|---|---|---|
| `sourceResourceCreateTime` | string (google-datetime) | Output only. The creation timestamp of the source resource. |

### `NetAppVolumeBackupProperties` fields

| Field | Type | Description |
|---|---|---|
| `sourceResource` | string | Output only. The source volume of the Backup. |

### `NetAppVolumeDataSourceProperties` fields

| Field | Type | Description |
|---|---|---|
| `sourceResource` | string | Output only. The source volume represented by this DataSource. |
| `sourceResourceCreateTime` | string (google-datetime) | Output only. The volume creation timestamp. |

### `NetAppVolumeDataSourceReferenceProperties` fields

| Field | Type | Description |
|---|---|---|
| `sourceResource` | string | Output only. The source volume represented by this DataSourceReference. |
| `sourceResourceCreateTime` | string (google-datetime) | Output only. The volume creation timestamp. |

### `NetworkConfig` fields

| Field | Type | Description |
|---|---|---|
| `network` | string | Optional. The resource name of the Google Compute Engine VPC network to which the ManagementServer instance is connected. |
| `peeringMode` | string enum | Optional. The network connect mode of the ManagementServer instance. For this version, only PRIVATE_SERVICE_ACCESS is supported. Values: `PEERING_MODE_UNSPECIFIED`, `PRIVATE_SERVICE_ACCESS`. |

### `NetworkInterface` fields

| Field | Type | Description |
|---|---|---|
| `accessConfigs` | `array<AccessConfig>` | Optional. An array of configurations for this interface. Currently, only one access config,ONE_TO_ONE_NAT is supported. If there are no accessConfigs specified, then this instance will have no external internet access. |
| `aliasIpRanges` | `array<AliasIpRange>` | Optional. An array of alias IP ranges for this network interface. You can only specify this field for network interfaces in VPC networks. |
| `internalIpv6PrefixLength` | integer (int32) | Optional. The prefix length of the primary internal IPv6 range. |
| `ipv6AccessConfigs` | `array<AccessConfig>` | Optional. An array of IPv6 access configurations for this interface. Currently, only one IPv6 access config, DIRECT_IPV6, is supported. If there is no ipv6AccessConfig specified, then this instance will have no external IPv6 Internet access. |
| `ipv6AccessType` | string enum | Optional. \[Output Only\] One of EXTERNAL, INTERNAL to indicate whether the IP can be accessed from the Internet. This field is always inherited from its subnetwork. Values: `UNSPECIFIED_IPV6_ACCESS_TYPE`, `INTERNAL`, `EXTERNAL`. |
| `ipv6Address` | string | Optional. An IPv6 internal network address for this network interface. To use a static internal IP address, it must be unused and in the same region as the instance's zone. If not specified, Google Cloud will automatically assign an internal IPv6 address from the instance's subnetwork. |
| `name` | string | Output only. \[Output Only\] The name of the network interface, which is generated by the server. |
| `network` | string | Optional. URL of the VPC network resource for this instance. |
| `networkAttachment` | string | Optional. The URL of the network attachment that this interface should connect to in the following format: projects/{project_number}/regions/{region_name}/networkAttachments/{network_attachment_name}. |
| `networkIP` | string | Optional. An IPv4 internal IP address to assign to the instance for this network interface. If not specified by the user, an unused internal IP is assigned by the system. |
| `nicType` | string enum | Optional. The type of vNIC to be used on this interface. This may be gVNIC or VirtioNet. Values: `NIC_TYPE_UNSPECIFIED`, `VIRTIO_NET`, `GVNIC`. |
| `queueCount` | integer (int32) | Optional. The networking queue count that's specified by users for the network interface. Both Rx and Tx queues will be set to this number. It'll be empty if not specified by the users. |
| `stackType` | string enum | The stack type for this network interface. Values: `STACK_TYPE_UNSPECIFIED`, `IPV4_ONLY`, `IPV4_IPV6`. |
| `subnetwork` | string | Optional. The URL of the Subnetwork resource for this instance. |

### `NetworkPerformanceConfig` fields

| Field | Type | Description |
|---|---|---|
| `totalEgressBandwidthTier` | string enum | Optional. The tier of the total egress bandwidth. Values: `TIER_UNSPECIFIED`, `DEFAULT`, `TIER_1`. |

### `NodeAffinity` fields

| Field | Type | Description |
|---|---|---|
| `key` | string | Optional. Corresponds to the label key of Node resource. |
| `operator` | string enum | Optional. Defines the operation of node selection. Values: `OPERATOR_UNSPECIFIED`, `IN`, `NOT_IN`. |
| `values` | `array<string>` | Optional. Corresponds to the label values of Node resource. |

### `Operation` fields

| Field | Type | Description |
|---|---|---|
| `done` | boolean | If the value is `false`, it means the operation is still in progress. If `true`, the operation is completed, and either `error` or `response` is available. |
| `error` | Status | The error result of the operation in case of failure or cancellation. |
| `metadata` | `map<string, any>` | Service-specific metadata associated with the operation. It typically contains progress information and common metadata such as create time. Some services might not provide such metadata. Any method that returns a long-running operation should document the metadata type, if any. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | The server-assigned name, which is only unique within the same service that originally returns it. If you use the default HTTP mapping, the `name` should be a resource name ending with `operations/{unique_id}`. |
| `response` | `map<string, any>` | The normal, successful response of the operation. If the original method returns no data on success, such as `Delete`, the response is `google.protobuf.Empty`. If the original method is standard `Get`/`Create`/`Update`, the response should be the resource. For other methods, the response should have the type `XxxResponse`, where `Xxx` is the original method name. For example, if the original method name is `TakeSnapshot()`, the inferred response type is `TakeSnapshotResponse`. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |

### `PitrSettings` fields

| Field | Type | Description |
|---|---|---|
| `retentionDays` | integer (int32) | Output only. Number of days to retain the backup. |

### `Policy` fields

| Field | Type | Description |
|---|---|---|
| `auditConfigs` | `array<AuditConfig>` | Specifies cloud audit logging configuration for this policy. |
| `bindings` | `array<Binding>` | Associates a list of `members`, or principals, with a `role`. Optionally, may specify a `condition` that determines how and when the `bindings` are applied. Each of the `bindings` must contain at least one principal. The `bindings` in a `Policy` can refer to up to 1,500 principals; up to 250 of these principals can be Google groups. Each occurrence of a principal counts towards these limits. For example, if the `bindings` grant 50 different roles to `user:alice@example.com`, and not to any other principal, then you can add another 1,450 principals to the `bindings` in the `Policy`. |
| `etag` | string (byte) | `etag` is used for optimistic concurrency control as a way to help prevent simultaneous updates of a policy from overwriting each other. It is strongly suggested that systems make use of the `etag` in the read-modify-write cycle to perform policy updates in order to avoid race conditions: An `etag` is returned in the response to `getIamPolicy`, and systems are expected to put that etag in the request to `setIamPolicy` to ensure that their change will be applied to the same version of the policy. \*\*Important:\*\* If you use IAM Conditions, you must include the `etag` field whenever you call `setIamPolicy`. If you omit this field, then IAM allows you to overwrite a version `3` policy with a version `1` policy, and all of the conditions in the version `3` policy are lost. |
| `version` | integer (int32) | Specifies the format of the policy. Valid values are `0`, `1`, and `3`. Requests that specify an invalid value are rejected. Any operation that affects conditional role bindings must specify version `3`. This requirement applies to the following operations: \* Getting a policy that includes a conditional role binding \* Adding a conditional role binding to a policy \* Changing a conditional role binding in a policy \* Removing any role binding, with or without a condition, from a policy that includes conditions \*\*Important:\*\* If you use IAM Conditions, you must include the `etag` field whenever you call `setIamPolicy`. If you omit this field, then IAM allows you to overwrite a version `3` policy with a version `1` policy, and all of the conditions in the version `3` policy are lost. If a policy does not include any conditions, operations on that policy may specify any valid version or leave the field unset. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `PolicyEvaluationSummary` fields

| Field | Type | Description |
|---|---|---|
| `failedResourceCount` | string (int64) | Output only. The number of matching resources whose protection failed during job run. |
| `matchingResourceCount` | string (int64) | Output only. The number of resources that currently match the policy's criteria. |
| `protectedResourceCount` | string (int64) | Output only. The number of matching resources that are successfully protected. |

### `PostRestoreConfig` fields

| Field | Type | Description |
|---|---|---|
| `cloudRunJob` | string | Cloud Run job action to execute. Format: `projects/{project}/locations/{location}/jobs/{job}` |
| `timeout` | string (google-duration) | Optional. The `timeout` for this phase. If set, the `timeout` must be positive and less than or equal to 24 hours (86400s). |

### `PostRestorePhaseInfo` fields

| Field | Type | Description |
|---|---|---|
| `cloudRunExecution` | string | Output only. The fully qualified URI of the Cloud Run Execution triggered for post-restore actions. |
| `endTime` | string (google-datetime) | Output only. End time of the phase. |
| `error` | Status | Output only. Error details if the phase failed. |
| `phaseState` | string enum | Output only. The state of this phase. Values: `PHASE_STATE_UNSPECIFIED`, `PENDING`, `RUNNING`, `SUCCEEDED`, `FAILED`, `TIMED_OUT`, `SKIPPED`, `WAITING`. |
| `postRestoreConfig` | PostRestoreConfig | Output only. Snapshot of config that will be executed after successful restore operation. |
| `startTime` | string (google-datetime) | Output only. Start time of the phase. |

### `PreRestoreConfig` fields

| Field | Type | Description |
|---|---|---|
| `cloudRunJob` | string | Cloud Run job action to execute. Format: `projects/{project}/locations/{location}/jobs/{job}` |
| `timeout` | string (google-duration) | Optional. The `timeout` for this phase. If set, the `timeout` must be positive and less than or equal to 24 hours (86400s). |

### `PreRestorePhaseInfo` fields

| Field | Type | Description |
|---|---|---|
| `cloudRunExecution` | string | Output only. The fully qualified URI of the Cloud Run Execution triggered for pre-restore actions. |
| `endTime` | string (google-datetime) | Output only. End time of the phase. |
| `error` | Status | Output only. Error details if the phase failed. |
| `phaseState` | string enum | Output only. The state of this phase. Values: `PHASE_STATE_UNSPECIFIED`, `PENDING`, `RUNNING`, `SUCCEEDED`, `FAILED`, `TIMED_OUT`, `SKIPPED`, `WAITING`. |
| `preRestoreConfig` | PreRestoreConfig | Output only. Snapshot of config that will be executed before restore operation. |
| `startTime` | string (google-datetime) | Output only. Start time of the phase. |

### `PreparePhaseInfo` fields

| Field | Type | Description |
|---|---|---|
| `backup` | string | Output only. The source backup used for the restore. The fully qualified URI of the backupdr backup. |
| `backupSelectionConfig` | BackupSelectionConfig | Output only. Snapshot of config used in this execution. |
| `endTime` | string (google-datetime) | Output only. End time of the phase. |
| `error` | Status | Output only. Error details if the phase failed. |
| `isBackupExplicitlyPassed` | boolean | Output only. Indicates whether the backup was explicitly passed in the request. |
| `phaseState` | string enum | Output only. The state of this phase. Values: `PHASE_STATE_UNSPECIFIED`, `PENDING`, `RUNNING`, `SUCCEEDED`, `FAILED`, `TIMED_OUT`, `SKIPPED`, `WAITING`. |
| `restoreVerificationPlanAssociation` | string | Output only. The restore verification plan association associated with the execution. |
| `startTime` | string (google-datetime) | Output only. Start time of the phase. |

### `ReconciliationOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `deleteResource` | boolean | DEPRECATED. Use exclusive_action instead. REST JSON field name of the replacement (a separate field with its own type; see its row): `exclusiveAction` (`exclusive_action` in the description). |
| `exclusiveAction` | string enum | Excluisive action returned by the CLH. Values: `UNKNOWN_REPAIR_ACTION`, `DELETE` (deprecated, see Notes), `RETRY`. |

### `RegionDiskTargetEnvironment` fields

| Field | Type | Description |
|---|---|---|
| `project` | string | Required. Target project for the disk. |
| `region` | string | Required. Target region for the disk. |
| `replicaZones` | `array<string>` | Required. Target URLs of the replica zones for the disk. |
| `useProjectServiceAccount` | boolean | Optional. Whether to use the project service account for the disk restore. |

### `RemoveDataSourceRequest` fields

| Field | Type | Description |
|---|---|---|
| `requestId` | string | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `ResourceBackupConfig` fields

| Field | Type | Description |
|---|---|---|
| `backupConfigsDetails` | `array<BackupConfigDetails>` | Backup configurations applying to the target resource, including those targeting its related/child resources. For example, backup configuration applicable to Compute Engine disks will be populated in this field for a Compute Engine VM which has the disk associated. |
| `backupConfigured` | boolean | Output only. Whether the target resource is configured for backup. This is true if the backup_configs_details is not empty. |
| `name` | string | Identifier. The resource name of the ResourceBackupConfig. Format: projects/{project}/locations/{location}/resourceBackupConfigs/{uid} |
| `targetResource` | string | Output only. The full resource name (https://cloud.google.com/asset-inventory/docs/resource-name-format) of the cloud resource that this configuration applies to. Supported resource types are ResourceBackupConfig.ResourceType. |
| `targetResourceDisplayName` | string | Output only. The human friendly name of the target resource. |
| `targetResourceLabels` | `map<string, string>` | Labels associated with the target resource. |
| `targetResourceType` | string enum | Output only. The type of the target resource. Values: `RESOURCE_TYPE_UNSPECIFIED`, `CLOUD_SQL_INSTANCE`, `COMPUTE_ENGINE_VM`, `COMPUTE_ENGINE_DISK`, `COMPUTE_ENGINE_REGIONAL_DISK`, `FILESTORE_INSTANCE`. |
| `uid` | string | Output only. The unique identifier of the resource backup config. |
| `vaulted` | boolean | Output only. Whether the target resource is protected by a backup vault. This is true if the backup_configs_details is not empty and any of the ResourceBackupConfig.backup_configs_details has a backup configuration with BackupConfigDetails.backup_vault set. |

### `RestoreBackupRequest` fields

| Field | Type | Description |
|---|---|---|
| `clearOverridesFieldMask` | string (google-fieldmask) | Optional. A field mask used to clear server-side default values for fields within the `instance_properties` oneof. When a field in this mask is cleared, the server will not apply its default logic (like inheriting a value from the source) for that field. The most common current use case is clearing default encryption keys. Examples of field mask paths: - Compute Instance Disks: `compute_instance_restore_properties.disks.*.disk_encryption_key` - Single Disk: `disk_restore_properties.disk_encryption_key` |
| `computeInstanceRestoreProperties` | ComputeInstanceRestoreProperties | Compute Engine instance properties to be overridden during restore. |
| `computeInstanceTargetEnvironment` | ComputeInstanceTargetEnvironment | Compute Engine target environment to be used during restore. |
| `diskRestoreProperties` | DiskRestoreProperties | Disk properties to be overridden during restore. |
| `diskTargetEnvironment` | DiskTargetEnvironment | Disk target environment to be used during restore. |
| `regionDiskTargetEnvironment` | RegionDiskTargetEnvironment | Region disk target environment to be used during restore. |
| `requestId` | string | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `RestoreBackupResponse` fields

| Field | Type | Description |
|---|---|---|
| `targetResource` | TargetResource | Details of the target resource created/modified as part of restore. |

### `RestoreDiskFromInstanceOptions` fields

| Field | Type | Description |
|---|---|---|
| `bootDisk` | boolean | Specifies that the boot disk should be restored from the instance backup. This field should only be set to `true` if selected. |
| `sourceDeviceName` | string | The device name of the disk to restore from the VM backup. |

### `RestorePhaseInfo` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | Output only. End time of the phase. |
| `error` | Status | Output only. Error details if the phase failed. |
| `phaseState` | string enum | Output only. The state of this phase. Values: `PHASE_STATE_UNSPECIFIED`, `PENDING`, `RUNNING`, `SUCCEEDED`, `FAILED`, `TIMED_OUT`, `SKIPPED`, `WAITING`. |
| `restoreDuration` | string (google-duration) | Output only. Time taken to restore the resource. |
| `restoreProperties` | `map<string, any>` | Output only. Snapshot of environment config used during restore of this RestoreTemplateExecution. |
| `restoreResource` | string | Output only. The resource created or restored by this execution. |
| `startTime` | string (google-datetime) | Output only. Start time of the phase. |

### `RestoreTemplate` fields

| Field | Type | Description |
|---|---|---|
| `backupSelectionConfig` | BackupSelectionConfig | Required. Backup selection configuration. |
| `createTime` | string (google-datetime) | Output only. The time when the restore template was created. |
| `description` | string | Optional. User-provided description of the restore template. |
| `etag` | string | Optional. Etag for concurrency control. |
| `executionSummary` | ExecutionSummary | Output only. Summary of the last execution. |
| `labels` | `map<string, string>` | Optional. User-defined labels. |
| `name` | string | Identifier. The resource name of the RestoreTemplate. |
| `postRestoreConfig` | PostRestoreConfig | Optional. Post-restore configuration. |
| `preRestoreConfig` | PreRestoreConfig | Optional. Pre-restore configuration. |
| `resourceType` | string | Required. Immutable. The specific type of the workload being restored. The format is "{service_name}/{resource_kind}", for example, "compute.googleapis.com/Instance". |
| `restoreProperties` | `map<string, any>` | Required. Defines target environments where the resource will be restored. The target resource name in `restore_properties` supports the `{EXECUTION_ID}` token to dynamically generate unique resource names for each execution. During restore execution, every occurrence of `{EXECUTION_ID}` in the target resource name is replaced with the 8-character `RestoreTemplateExecution` ID (for example, `"restored-resource-{EXECUTION_ID}"` or `"restored-{EXECUTION_ID}-resource"` resolves to `"restored-resource-5d437b06"` or `"restored-5d437b06-resource"`). |
| `state` | string enum | Output only. The state of the restore template. Values: `STATE_UNSPECIFIED`, `CREATING`, `ACTIVE`, `UPDATING`, `DELETING`. |
| `updateTime` | string (google-datetime) | Output only. The time when the restore template was last updated. |
| `verificationConfig` | VerificationConfig | Optional. Verification configuration. |

### `RestoreTemplateExecution` fields

| Field | Type | Description |
|---|---|---|
| `cleanupPhaseInfo` | CleanupPhaseInfo | Output only. Info for the cleanup phase. |
| `createTime` | string (google-datetime) | Output only. Create time of the execution. |
| `name` | string | Identifier. Resource name of the execution. |
| `phase` | string enum | Output only. The current active phase. Values: `EXECUTION_PHASE_UNSPECIFIED`, `PREPARING`, `EXECUTING_PRE_RESTORE_ACTION`, `RESTORING`, `EXECUTING_POST_RESTORE_ACTION`, `VERIFYING`, `CLEANING_UP`, `COMPLETED`. |
| `postRestorePhaseInfo` | PostRestorePhaseInfo | Output only. Info for the post-restore phase. |
| `preRestorePhaseInfo` | PreRestorePhaseInfo | Output only. Info for the pre-restore phase. |
| `preparePhaseInfo` | PreparePhaseInfo | Output only. Info for the prepare phase. |
| `resourceType` | string | Output only. The workload resource type being restored. The format is "{service_name}/{resource_kind}", for example, "compute.googleapis.com/Instance". |
| `restorePhaseInfo` | RestorePhaseInfo | Output only. Info for the restore phase. |
| `state` | string enum | Output only. State of the execution. Values: `EXECUTION_STATE_UNSPECIFIED`, `RUNNING`, `SUCCEEDED`, `FAILED`, `DELETING`. |
| `type` | string enum | Output only. The type of the execution. Values: `EXECUTION_TYPE_UNSPECIFIED`, `SCHEDULED`, `ON_DEMAND`. |
| `updateTime` | string (google-datetime) | Output only. Update time of the execution. |
| `verificationPhaseInfo` | VerificationPhaseInfo | Output only. Info for the verification phase. |

### `RestoreVerificationCleanupRule` fields

| Field | Type | Description |
|---|---|---|
| `cleanupDelay` | string (google-duration) | Optional. Duration after restore finishes when cleanup triggers. Delay must be non-negative and at most 30 days (2592000 seconds). |
| `skipCleanup` | boolean | Optional. If set to true, the restored resource will not be cleaned up. |

### `RestoreVerificationPlan` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. When the `RestoreVerificationPlan` was created. |
| `description` | string | Optional. The description of the `RestoreVerificationPlan` resource. The description allows for additional details about `RestoreVerificationPlan` and its use cases to be provided. An example description is the following: "This is a restore verification plan that performs a daily verification and cleans up the resources immediately after." The description must be at most 2048 characters. |
| `failureCleanupRule` | RestoreVerificationCleanupRule | Optional. The cleanup rule to apply if the restore verification fails. |
| `labels` | `map<string, string>` | Optional. User-defined labels. |
| `name` | string | Output only. Identifier. The resource name of the `RestoreVerificationPlan`. Format: `projects/{project}/locations/{location}/restoreVerificationPlans/{restoreVerificationPlan}` |
| `schedule` | string | Required. Describes the schedule on which the restore verification will be executed. The schedule is specified as a Crontab (https://en.wikipedia.org/wiki/Cron#Overview) string. |
| `state` | string enum | Output only. The `State` for the `RestoreVerificationPlan`. Values: `STATE_UNSPECIFIED`, `CREATING`, `ACTIVE`, `DELETING`, `INACTIVE`, `UPDATING`, `ERROR`. |
| `successCleanupRule` | RestoreVerificationCleanupRule | Optional. The cleanup rule to apply if the restore verification succeeds. |
| `timeZone` | string | Optional. Specifies the time zone to be used in interpreting schedule. The value of this field must be a time zone name from the tz database (https://en.wikipedia.org/wiki/Tz_database), like "America/New_York" or "UTC". Defaults to `UTC` if not specified. |
| `updateTime` | string (google-datetime) | Output only. When the `RestoreVerificationPlan` was last updated. |

### `RestoreVerificationPlanAssociation` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time when the association was created. |
| `description` | string | Optional. The description of the `RestoreVerificationPlanAssociation` resource. |
| `labels` | `map<string, string>` | Optional. User-defined labels. |
| `name` | string | Output only. Identifier. The resource name of the `RestoreVerificationPlanAssociation`. Format: `projects/{project}/locations/{location}/restoreVerificationPlans/{restore_verification_plan}/associations/{association}` |
| `resourceType` | string | Required. Immutable. The type of the Google Cloud resource (e.g., `compute.googleapis.com/Instance`, `sqladmin.googleapis.com/Instance`). |
| `restoreTemplate` | string | Required. Immutable. The canonical name of the RestoreTemplate to trigger. |
| `state` | string enum | Output only. The `State` for the `RestoreVerificationPlanAssociation`. Values: `STATE_UNSPECIFIED`, `CREATING`, `ACTIVE`, `DELETING`, `INACTIVE`, `UPDATING`, `ERROR`. |
| `triggerSummary` | TriggerSummary | Output only. Results of the most recent automated restore initiation and the next scheduled execution time. |
| `updateTime` | string (google-datetime) | Output only. The time when the association was updated. |

### `RuleConfigInfo` fields

| Field | Type | Description |
|---|---|---|
| `lastBackupError` | Status | Output only. google.rpc.Status object to store the last backup error. |
| `lastBackupState` | string enum | Output only. The last backup state for rule. Values: `LAST_BACKUP_STATE_UNSPECIFIED`, `FIRST_BACKUP_PENDING`, `PERMISSION_DENIED`, `SUCCEEDED`, `FAILED`. |
| `lastSuccessfulBackupConsistencyTime` | string (google-datetime) | Output only. The point in time when the last successful backup was captured from the source. |
| `ruleId` | string | Output only. Backup Rule id fetched from backup plan. |

### `RuleConfigInfo` (v1beta) fields

| Field | Type | Description |
|---|---|---|
| `dataSource` | string | Output only. The DataSource in the vault targeted by this rule. Format: projects/{project}/locations/{location}/backupVaults/{backup_vault}/dataSources/{data_source} |
| `lastBackupError` | Status | Output only. google.rpc.Status object to store the last backup error. |
| `lastBackupState` | string enum | Output only. The last backup state for rule. Values: `LAST_BACKUP_STATE_UNSPECIFIED`, `FIRST_BACKUP_PENDING`, `PERMISSION_DENIED`, `SUCCEEDED`, `FAILED`. |
| `lastSuccessfulBackupConsistencyTime` | string (google-datetime) | Output only. The point in time when the last successful backup was captured from the source. |
| `ruleId` | string | Output only. Backup Rule id fetched from backup plan. |

### `RunRestoreTemplateRequest` fields

| Field | Type | Description |
|---|---|---|
| `backup` | string | Optional. The resource name of the Backup to restore from. If not specified, the latest backup matching the backup selection configuration in the RestoreTemplate will be used. Format: 'projects/{project}/locations/{location}/backupVaults/{backup_vault}/dataSources/{data_source}/backups/{backup}' |
| `requestId` | string | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `Scheduling` fields

| Field | Type | Description |
|---|---|---|
| `automaticRestart` | boolean | Optional. Specifies whether the instance should be automatically restarted if it is terminated by Compute Engine (not terminated by a user). |
| `instanceTerminationAction` | string enum | Optional. Specifies the termination action for the instance. Values: `INSTANCE_TERMINATION_ACTION_UNSPECIFIED`, `DELETE`, `STOP`. |
| `localSsdRecoveryTimeout` | SchedulingDuration | Optional. Specifies the maximum amount of time a Local Ssd Vm should wait while recovery of the Local Ssd state is attempted. Its value should be in between 0 and 168 hours with hour granularity and the default value being 1 hour. |
| `minNodeCpus` | integer (int32) | Optional. The minimum number of virtual CPUs this instance will consume when running on a sole-tenant node. |
| `nodeAffinities` | `array<NodeAffinity>` | Optional. A set of node affinity and anti-affinity configurations. Overrides reservationAffinity. |
| `onHostMaintenance` | string enum | Optional. Defines the maintenance behavior for this instance. Values: `ON_HOST_MAINTENANCE_UNSPECIFIED`, `TERMINATE`, `MIGRATE`. |
| `preemptible` | boolean | Optional. Defines whether the instance is preemptible. |
| `provisioningModel` | string enum | Optional. Specifies the provisioning model of the instance. Values: `PROVISIONING_MODEL_UNSPECIFIED`, `STANDARD`, `SPOT`. |

### `SchedulingDuration` fields

| Field | Type | Description |
|---|---|---|
| `nanos` | integer (int32) | Optional. Span of time that's a fraction of a second at nanosecond resolution. |
| `seconds` | string (int64) | Optional. Span of time at a resolution of a second. |

### `ServiceAccount` fields

| Field | Type | Description |
|---|---|---|
| `email` | string | Optional. Email address of the service account. |
| `scopes` | `array<string>` | Optional. The list of scopes to be made available for this service account. |

### `ServiceLockInfo` fields

| Field | Type | Description |
|---|---|---|
| `operation` | string | Output only. The name of the operation that created this lock. The lock will automatically be released when the operation completes. |

### `SetIamPolicyRequest` fields

| Field | Type | Description |
|---|---|---|
| `policy` | Policy | REQUIRED: The complete policy to be applied to the `resource`. The size of the policy is limited to a few 10s of KB. An empty policy is a valid policy but certain Google Cloud services (such as Projects) might reject them. |
| `updateMask` | string (google-fieldmask) | OPTIONAL: A FieldMask specifying which fields of the policy to modify. Only the fields in the mask will be modified. If no mask is provided, the following default mask is used: `paths: "bindings, etag"` |

### `SetInternalStatusRequest` fields

| Field | Type | Description |
|---|---|---|
| `backupConfigState` | string enum | Required. Output only. The new BackupConfigState to set for the DataSource. Values: `BACKUP_CONFIG_STATE_UNSPECIFIED`, `ACTIVE`, `PASSIVE`, `PAUSED`. |
| `requestId` | string | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `value` | string (byte) | Required. The value required for this method to work. This field must be the 32-byte SHA256 hash of the DataSourceID. The DataSourceID used here is only the final piece of the fully qualified resource path for this DataSource (i.e. the part after '.../dataSources/'). This field exists to make this method difficult to call since it is intended for use only by Backup Appliances. |

### `StandardSchedule` fields

| Field | Type | Description |
|---|---|---|
| `backupWindow` | BackupWindow | Required. A BackupWindow defines the window of day during which backup jobs will run. Jobs are queued at the beginning of the window and will be marked as `NOT_RUN` if they do not start by the end of the window. Note: running jobs will not be cancelled at the end of the window. |
| `daysOfMonth` | `array<integer (int32)>` | Optional. Specifies days of months like 1, 5, or 14 on which jobs will run. Values for `days_of_month` are only applicable for `recurrence_type`, `MONTHLY` and `YEARLY`. A validation error will occur if other values are supplied. |
| `daysOfWeek` | `array<string enum>` | Optional. Specifies days of week like, MONDAY or TUESDAY, on which jobs will run. This is required for `recurrence_type`, `WEEKLY` and is not applicable otherwise. A validation error will occur if a value is supplied and `recurrence_type` is not `WEEKLY`. Values: `DAY_OF_WEEK_UNSPECIFIED`, `MONDAY`, `TUESDAY`, `WEDNESDAY`, `THURSDAY`, `FRIDAY`, `SATURDAY`, `SUNDAY`. |
| `hourlyFrequency` | integer (int32) | Optional. Specifies frequency for hourly backups. A hourly frequency of 1 means jobs will run every 1 hour from start time till end time defined. This is required for `recurrence_type`, `HOURLY` and is not applicable otherwise. A validation error will occur if a value is supplied and `recurrence_type` is not `HOURLY`. The supported values for each resource type are as follows: \* `compute.googleapis.com/Instance`: 1-23 \* `compute.googleapis.com/Disk`: 1-23 \* `sqladmin.googleapis.com/Instance`: 6-23 \* `alloydb.googleapis.com/Cluster`: 1-23 \* `file.googleapis.com/Instance`: 1-23 Refer to link https://cloud.google.com/backup-disaster-recovery/docs/concepts/cloud_best_practices for more details. |
| `months` | `array<string enum>` | Optional. Specifies the months of year, like `FEBRUARY` and/or `MAY`, on which jobs will run. This field is only applicable when `recurrence_type` is `YEARLY`. A validation error will occur if other values are supplied. Values: `MONTH_UNSPECIFIED`, `JANUARY`, `FEBRUARY`, `MARCH`, `APRIL`, `MAY`, `JUNE`, `JULY`, `AUGUST`, `SEPTEMBER`, `OCTOBER`, `NOVEMBER`, `DECEMBER`. |
| `recurrenceType` | string enum | Required. Specifies the `RecurrenceType` for the schedule. Values: `RECURRENCE_TYPE_UNSPECIFIED`, `HOURLY`, `DAILY`, `WEEKLY`, `MONTHLY`, `YEARLY`. |
| `timeZone` | string | Required. The time zone to be used when interpreting the schedule. The value of this field must be a time zone name from the IANA tz database. See https://en.wikipedia.org/wiki/List_of_tz_database_time_zones for the list of valid timezone names. For example, Europe/Paris. |
| `weekDayOfMonth` | WeekDayOfMonth | Optional. Specifies a week day of the month like, FIRST SUNDAY or LAST MONDAY, on which jobs will run. This will be specified by two fields in `WeekDayOfMonth`, one for the day, e.g. `MONDAY`, and one for the week, e.g. `LAST`. This field is only applicable for `recurrence_type`, `MONTHLY` and `YEARLY`. A validation error will occur if other values are supplied. |

### `Status` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

### `Tags` fields

| Field | Type | Description |
|---|---|---|
| `items` | `array<string>` | Optional. An array of tags. Each tag must be 1-63 characters long, and comply with RFC1035. |

### `TargetResource` fields

| Field | Type | Description |
|---|---|---|
| `gcpResource` | GcpResource | Details of the native Google Cloud resource created as part of restore. |

### `TestIamPermissionsRequest` fields

| Field | Type | Description |
|---|---|---|
| `permissions` | `array<string>` | The set of permissions to check for the `resource`. Permissions with wildcards (such as `*` or `storage.*`) are not allowed. For more information see IAM Overview (https://cloud.google.com/iam/docs/overview#permissions). |

### `TestIamPermissionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `permissions` | `array<string>` | A subset of `TestIamPermissionsRequest.permissions` that the caller is allowed (request type name corrected; see Notes). |

### `Trial` fields

| Field | Type | Description |
|---|---|---|
| `endReason` | string enum | Output only. The reason for ending the trial. Values: `END_REASON_UNSPECIFIED`, `MOVE_TO_PAID`, `DISCONTINUED`. |
| `endTime` | string (google-datetime) | Output only. The time when the trial will expire. |
| `name` | string | Identifier. The resource name of the trial. Format: projects/{project}/locations/{location}/trial |
| `startTime` | string (google-datetime) | Output only. The time when the trial was subscribed. |
| `state` | string enum | Output only. The state of the trial. Values: `STATE_UNSPECIFIED`, `SUBSCRIBED`, `UNSUBSCRIBED`, `EXPIRED`, `ELIGIBLE`, `NOT_ELIGIBLE`. |

### `TriggerBackupRequest` fields

| Field | Type | Description |
|---|---|---|
| `customRetentionDays` | integer (int32) | Optional. The duration for which backup data will be kept, while taking an on-demand backup with custom retention. It is defined in "days". It is mutually exclusive with rule_id. This field is required if rule_id is not provided. |
| `labels` | `map<string, string>` | Optional. Labels to be applied on the backup. |
| `requestId` | string | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `ruleId` | string | Optional. backup rule_id for which a backup needs to be triggered. If not specified, on-demand backup with custom retention will be triggered. |

### `TriggerRestoreCleanupRequest` fields

| Field | Type | Description |
|---|---|---|
| `requestId` | string | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `TriggerRestoreVerificationRequest` fields

| Field | Type | Description |
|---|---|---|
| `requestId` | string | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know that the server has already received the duplicate request and can avoid responding with an error. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `TriggerSummary` fields

| Field | Type | Description |
|---|---|---|
| `lastTriggerError` | Status | Output only. The error status of the most recent failed trigger. |
| `lastTriggerTime` | string (google-datetime) | Output only. The time of the most recent trigger initiation. |
| `lastVerificationExecution` | string | Output only. The resource name of the most recent initiated RestoreTemplateExecution. Format: `projects/{project}/locations/{location}/restoreTemplates/{restore_template}/executions/{execution}` |
| `nextTriggerTime` | string (google-datetime) | Output only. The scheduled time of the next trigger initiation. |

### `VerificationConfig` fields

| Field | Type | Description |
|---|---|---|
| `cloudRunJob` | string | Cloud Run job action to execute. Format: `projects/{project}/locations/{location}/jobs/{job}` |
| `timeout` | string (google-duration) | Optional. The `timeout` for this phase. If set, the `timeout` must be positive and less than or equal to 24 hours (86400s). |

### `VerificationPhaseInfo` fields

| Field | Type | Description |
|---|---|---|
| `cloudRunExecution` | string | Output only. The fully qualified URI of the Cloud Run Execution triggered for verification. |
| `endTime` | string (google-datetime) | Output only. End time of the phase. |
| `error` | Status | Output only. Error details if the phase failed. |
| `phaseState` | string enum | Output only. The state of this phase. Values: `PHASE_STATE_UNSPECIFIED`, `PENDING`, `RUNNING`, `SUCCEEDED`, `FAILED`, `TIMED_OUT`, `SKIPPED`, `WAITING`. |
| `startTime` | string (google-datetime) | Output only. Start time of the phase. |
| `verificationConfig` | VerificationConfig | Output only. Snapshot of config that will be executed after successful post restore validation. |

### `VerificationSummary` fields

| Field | Type | Description |
|---|---|---|
| `lastVerificationExecution` | string | Output only. The last verification execution. |
| `lastVerificationState` | string enum | Output only. The state of the last verification. Values: `STATE_UNSPECIFIED`, `SUCCEEDED`, `FAILED`. |
| `lastVerificationTime` | string (google-datetime) | Output only. The time when the backup was last verified. |

### `WeekDayOfMonth` fields

| Field | Type | Description |
|---|---|---|
| `dayOfWeek` | string enum | Required. Specifies the day of the week. Values: `DAY_OF_WEEK_UNSPECIFIED`, `MONDAY`, `TUESDAY`, `WEDNESDAY`, `THURSDAY`, `FRIDAY`, `SATURDAY`, `SUNDAY`. |
| `weekOfMonth` | string enum | Required. Specifies the week of the month. Values: `WEEK_OF_MONTH_UNSPECIFIED`, `FIRST`, `SECOND`, `THIRD`, `FOURTH`, `LAST`. |

### `WorkforceIdentityBasedManagementURI` fields

| Field | Type | Description |
|---|---|---|
| `firstPartyManagementUri` | string | Output only. First party Management URI for Google Identities. |
| `thirdPartyManagementUri` | string | Output only. Third party Management URI for External Identity Providers. |

### `WorkforceIdentityBasedOAuth2ClientID` fields

| Field | Type | Description |
|---|---|---|
| `firstPartyOauth2ClientId` | string | Output only. First party OAuth Client ID for Google Identities. |
| `thirdPartyOauth2ClientId` | string | Output only. Third party OAuth Client ID for External Identity Providers. |

## Notes

- Generated from the Discovery document(s) v1, v1beta of `backupdr` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/backupdr.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261111) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/backupdr.v1.json, v1beta (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/backupdr.v1beta.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Adapted from the Discovery document: the JSON and YAML examples of the `Policy` description grant `roles/resourcemanager.organizationAdmin` to `domain:google.com`, a real domain; this page writes that member as `domain:example.com`, a domain reserved for examples (RFC 2606). The examples show the policy format only: do not apply them as they are, and grant each principal only the narrowest role it needs on the target resource.
- Deprecated enum values: a value marked "(deprecated)" in a Values list is marked deprecated in the Discovery document (its `enumDeprecated` entry, or an `enumDescriptions` entry that begins with "Deprecated"); where that entry reads "Deprecated: Use `X` instead.", the mark names `X`. Use the named replacement, or a value that is not deprecated, in new requests.
- Corrected from the Discovery document: the JSON example in the `Policy` description (the `google.iam.v1` text shared by the IAM methods) has a trailing comma after the `condition.expression` value (`"expression": "request.time < timestamp('2020-10-01T00:00:00.000Z')", } }`), which is not valid JSON; the same comma is in the proto comment. This page shows the example as a JSON block without that comma. The Discovery text of the YAML example has lost its line breaks and indentation, so the YAML block is taken from the proto comment (`google/iam/v1/policy.proto`, https://github.com/googleapis/googleapis/blob/5ce024537af135bb2a0d3228072dd660047956aa/google/iam/v1/policy.proto, commit `5ce0245`, retrieved 2026-11-21).
- Corrected from the Discovery document: the `TestIamPermissionsResponse.permissions` description reads "A subset of `TestPermissionsRequest.permissions` that the caller is allowed."; the same text is in the `google.iam.v1` proto, where the request message of `TestIamPermissions` is `TestIamPermissionsRequest` (`google/iam/v1/iam_policy.proto`, https://github.com/googleapis/googleapis/blob/5ce024537af135bb2a0d3228072dd660047956aa/google/iam/v1/iam_policy.proto, commit `5ce0245`, retrieved 2026-11-21).
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `ReconciliationOperationMetadata.deleteResource` (v1beta) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Use exclusive_action instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `exclusiveAction` (`exclusive_action` in the description).
- Source: https://backupdr.googleapis.com/$discovery/rest?version=v1, https://backupdr.googleapis.com/$discovery/rest?version=v1beta (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
