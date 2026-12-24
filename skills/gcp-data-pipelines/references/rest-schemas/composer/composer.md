---
source:
  - https://composer.googleapis.com/$discovery/rest?version=v1
  - https://composer.googleapis.com/$discovery/rest?version=v1beta1
---

# Cloud Composer API message schemas (composer)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/composer/`.

### `AirflowMetadataRetentionPolicyConfig`

- The policy for airflow metadata database retention.
- Version: v1 (same fields in v1beta1)

### `AirflowRbacBinding`

- A binding for identities to a specific Airflow role.
- Version: v1 (same fields in v1beta1)

### `AirflowRbacConfig`

- Declarative configuration for Airflow RBAC. The following example: { "bindings": \[ { "role":"Admin", "members": \["group:example-group@example.com"\] }, { "role":"Viewer", "members": \["user:example-user@example.com", "group:example-group@example.com"\] } \] } would define an Airflow RBAC configuration with 2 bindings.
- Version: v1 (same fields in v1beta1)

### `AllowedIpRange`

- Allowed IP range with user-provided description.
- Version: v1 (same fields in v1beta1)

### `CheckUpgradeRequest`

- Request to check whether image upgrade will succeed.
- Version: v1 (same fields in v1beta1)

### `CheckUpgradeResponse`

- Message containing information about the result of an upgrade check operation.
- Version: v1 (same fields in v1beta1)

### `CidrBlock`

- CIDR block with an optional name.
- Version: v1 (same fields in v1beta1)

### `CloudDataLineageIntegration`

- Configuration for Cloud Data Lineage integration.
- Version: v1 (same fields in v1beta1)

### `ComposerWorkload`

- Information about a single workload.
- Version: v1 (same fields in v1beta1)

### `ComposerWorkloadStatus`

- Workload status.
- Version: v1

### `ComposerWorkloadStatus` (v1beta1)

- Workload status.
- Version: v1beta1

### `ConfigConflict`

- Environment configuration conflict.
- Version: v1 (same fields in v1beta1)

### `DagProcessorResource`

- Configuration for resources used by Airflow DAG processors. This field is supported for Cloud Composer environments in versions composer-3-airflow-\*.\*.\*-build.\* and newer.
- Version: v1 (same fields in v1beta1)

### `DataRetentionConfig`

- The configuration setting for Airflow database data retention mechanism.
- Version: v1

### `DataRetentionConfig` (v1beta1)

- The configuration setting for Airflow database data retention mechanism.
- Version: v1beta1

### `DatabaseConfig`

- The configuration of Cloud SQL instance that is used by the Apache Airflow software.
- Version: v1 (same fields in v1beta1)

### `DatabaseFailoverRequest`

- Request to trigger database failover (only for highly resilient environments).
- Version: v1 (same fields in v1beta1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `DatabaseFailoverResponse`

- Response for DatabaseFailoverRequest.
- Version: v1 (same fields in v1beta1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Date`

- Represents a whole or partial calendar date, such as a birthday. The time of day and time zone are either specified elsewhere or are insignificant. The date is relative to the Gregorian Calendar. This can represent one of the following: \* A full date, with non-zero year, month, and day values. \* A month and day, with a zero year (for example, an anniversary). \* A year on its own, with a zero month and a zero day. \* A year and month, with a zero day (for example, a credit card expiration date). Related types: \* google.type.TimeOfDay \* google.type.DateTime \* google.protobuf.Timestamp
- Version: v1 (same fields in v1beta1)

### `Empty`

- A generic empty message that you can re-use to avoid defining duplicated empty messages in your APIs. A typical example is to use it as the request or the response type of an API method. For instance: service Foo { rpc Bar(google.protobuf.Empty) returns (google.protobuf.Empty); }
- Version: v1 (same fields in v1beta1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `EncryptionConfig`

- The encryption options for the Cloud Composer environment and its dependencies.Supported for Cloud Composer environments in versions composer-1.\*.\*-airflow-\*.\*.\*.
- Version: v1 (same fields in v1beta1)

### `Environment`

- An environment for running orchestration tasks.
- Version: v1 (same fields in v1beta1)

### `EnvironmentConfig`

- Configuration information for an environment.
- Version: v1

### `EnvironmentConfig` (v1beta1)

- Configuration information for an environment.
- Version: v1beta1

### `ExecuteAirflowCommandRequest`

- Execute Airflow Command request.
- Version: v1 (same fields in v1beta1)

### `ExecuteAirflowCommandResponse`

- Response to ExecuteAirflowCommandRequest.
- Version: v1 (same fields in v1beta1)

### `ExitInfo`

- Information about how a command ended.
- Version: v1 (same fields in v1beta1)

### `FetchDatabasePropertiesResponse`

- Response for FetchDatabasePropertiesRequest.
- Version: v1 (same fields in v1beta1)

### `HibernateEnvironmentRequest`

- Request to hibernate a Composer environment.
- Version: v1 (same fields in v1beta1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `IPAllocationPolicy`

- Configuration for controlling how IPs are allocated in the GKE cluster running the Apache Airflow software.
- Version: v1 (same fields in v1beta1)

### `ImageVersion`

- ImageVersion information
- Version: v1 (same fields in v1beta1)

### `ImageVersionRollbackTarget`

- The image version an environment can be rolled back to.
- Version: v1 (same fields in v1beta1)

### `Line`

- Contains information about a single line from logs.
- Version: v1 (same fields in v1beta1)

### `ListEnvironmentsResponse`

- The environments in a project and location.
- Version: v1 (same fields in v1beta1)

### `ListImageVersionsResponse`

- The ImageVersions in a project and location.
- Version: v1 (same fields in v1beta1)

### `ListOperationsResponse`

- The response message for Operations.ListOperations.
- Version: v1 (same fields in v1beta1)

### `ListUserWorkloadsConfigMapsResponse`

- The user workloads ConfigMaps for a given environment.
- Version: v1 (same fields in v1beta1)

### `ListUserWorkloadsSecretsResponse`

- The user workloads Secrets for a given environment.
- Version: v1 (same fields in v1beta1)

### `ListWorkloadsResponse`

- Response to ListWorkloadsRequest.
- Version: v1 (same fields in v1beta1)

### `LoadSnapshotRequest`

- Request to load a snapshot into a Cloud Composer environment.
- Version: v1 (same fields in v1beta1)

### `LoadSnapshotResponse`

- Response to LoadSnapshotRequest.
- Version: v1 (same fields in v1beta1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `MaintenanceWindow`

- The configuration settings for Cloud Composer maintenance window. The following example: { "startTime":"2019-08-01T01:00:00Z" "endTime":"2019-08-01T07:00:00Z" "recurrence":"FREQ=WEEKLY;BYDAY=TU,WE" } would define a maintenance window between 01 and 07 hours UTC during each Tuesday and Wednesday.
- Version: v1 (same fields in v1beta1)

### `MasterAuthorizedNetworksConfig`

- Configuration options for the master authorized networks feature. Enabled master authorized networks will disallow all external traffic to access Kubernetes master through HTTPS except traffic from the given CIDR blocks, Google Compute Engine Public IPs and Google Prod IPs.
- Version: v1 (same fields in v1beta1)

### `NetworkingConfig`

- Configuration options for networking connections in the Composer 2 environment.
- Version: v1 (same fields in v1beta1)

### `NodeConfig`

- The configuration information for the Kubernetes Engine nodes running the Apache Airflow software.
- Version: v1

### `NodeConfig` (v1beta1)

- The configuration information for the Kubernetes Engine nodes running the Apache Airflow software.
- Version: v1beta1

### `Operation`

- This resource represents a long-running operation that is the result of a network API call.
- Version: v1 (same fields in v1beta1)

### `OperationMetadata`

- Metadata describing an operation.
- Version: v1

### `OperationMetadata` (v1beta1)

- Metadata describing an operation.
- Version: v1beta1

### `PollAirflowCommandRequest`

- Poll Airflow Command request.
- Version: v1 (same fields in v1beta1)

### `PollAirflowCommandResponse`

- Response to PollAirflowCommandRequest.
- Version: v1 (same fields in v1beta1)

### `PrivateClusterConfig`

- Configuration options for the private GKE cluster in a Cloud Composer environment.
- Version: v1 (same fields in v1beta1)

### `PrivateEnvironmentConfig`

- The configuration information for configuring a Private IP Cloud Composer environment.
- Version: v1 (same fields in v1beta1)

### `RecoveryConfig`

- The Recovery settings of an environment.
- Version: v1 (same fields in v1beta1)

### `RestartWebServerRequest`

- Restart Airflow web server.
- Version: v1 (same fields in v1beta1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `ResumeEnvironmentRequest`

- Request to resume a Composer environment.
- Version: v1 (same fields in v1beta1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `SaveSnapshotRequest`

- Request to create a snapshot of a Cloud Composer environment.
- Version: v1 (same fields in v1beta1)

### `SaveSnapshotResponse`

- Response to SaveSnapshotRequest.
- Version: v1 (same fields in v1beta1)

### `ScheduledHibernationConfig`

- The configuration for hibernating and resuming the environment on a schedule. Supported for environments in the development mode.
- Version: v1beta1

### `ScheduledSnapshotsConfig`

- The configuration for scheduled snapshot creation mechanism.
- Version: v1 (same fields in v1beta1)

### `SchedulerResource`

- Configuration for resources used by Airflow schedulers.
- Version: v1 (same fields in v1beta1)

### `SoftwareConfig`

- Specifies the selection and configuration of software inside the environment.
- Version: v1 (same fields in v1beta1)

### `Status`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v1 (same fields in v1beta1)

### `StopAirflowCommandRequest`

- Stop Airflow Command request.
- Version: v1 (same fields in v1beta1)

### `StopAirflowCommandResponse`

- Response to StopAirflowCommandRequest.
- Version: v1 (same fields in v1beta1)

### `StorageConfig`

- The configuration for data storage in the environment.
- Version: v1 (same fields in v1beta1)

### `TaskLogsRetentionConfig`

- The configuration setting for Task Logs.
- Version: v1 (same fields in v1beta1)

### `TrafficRoutingConfig`

- Configuration for network traffic routing from the Cloud Composer environment to other services.
- Version: v1beta1

### `TriggererResource`

- Configuration for resources used by Airflow triggerers.
- Version: v1 (same fields in v1beta1)

### `UserWorkloadsConfigMap`

- User workloads ConfigMap used by Airflow tasks that run with Kubernetes executor or KubernetesPodOperator.
- Version: v1 (same fields in v1beta1)

### `UserWorkloadsSecret`

- User workloads Secret used by Airflow tasks that run with Kubernetes executor or KubernetesPodOperator.
- Version: v1

### `UserWorkloadsSecret` (v1beta1)

- User workloads Secret used by Airflow tasks that run with Kubernetes executor or KubernetesPodOperator.
- Version: v1beta1

### `WebServerConfig`

- The configuration settings for the Airflow web server App Engine instance. Supported for Cloud Composer environments in versions composer-1.\*.\*-airflow-\*.\*.\*
- Version: v1 (same fields in v1beta1)

### `WebServerNetworkAccessControl`

- Network-level access control policy for the Airflow web server.
- Version: v1 (same fields in v1beta1)

### `WebServerResource`

- Configuration for resources used by Airflow web server.
- Version: v1 (same fields in v1beta1)

### `WorkerResource`

- Configuration for resources used by Airflow workers.
- Version: v1 (same fields in v1beta1)

### `WorkloadsConfig`

- The Kubernetes workloads configuration for GKE cluster associated with the Cloud Composer environment. Supported for Cloud Composer environments in versions composer-2.\*.\*-airflow-\*.\*.\* and newer.
- Version: v1 (same fields in v1beta1)

### Shape of `AirflowMetadataRetentionPolicyConfig`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "retentionDays": "integer (int32)",
  "retentionMode": "string enum"
}
```

### Example `AirflowMetadataRetentionPolicyConfig` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "retentionDays": 0,
  "retentionMode": "RETENTION_MODE_ENABLED"
}
```

## Options / Props

### `AirflowMetadataRetentionPolicyConfig` fields

| Field | Type | Description |
|---|---|---|
| `retentionDays` | integer (int32) | Optional. How many days data should be retained for. |
| `retentionMode` | string enum | Optional. Retention can be either enabled or disabled. Values: `RETENTION_MODE_UNSPECIFIED`, `RETENTION_MODE_ENABLED`, `RETENTION_MODE_DISABLED`. |

### `AirflowRbacBinding` fields

| Field | Type | Description |
|---|---|---|
| `members` | `array<string>` | Required. Specifies the identities to which the role is granted. Each identity has one of the following forms: \* `user:{email}`: the email address of a user account. For example, `user:alice@example.com`. \* `group:{email}`: the email address of a group. For example, `group:admins@example.com`. \* `serviceAccount:{email}`: the email address of a service account. For example, `serviceAccount:my-sa@my-project.iam.gserviceaccount.com`. \* `principal://iam.googleapis.com/locations/global/workforcePools/{pool_id}/subject/{subject_attribute_value}`: a single identity in a workforce identity pool. Each `user:`, `group:`, or `serviceAccount:` identity must exist when it is added, and its prefix must match its type. All bindings together can list at most 1000 members, counting repetitions, and at most 50 distinct groups. |
| `role` | string | Required. Specifies the name of the Airflow role. |

### `AirflowRbacConfig` fields

| Field | Type | Description |
|---|---|---|
| `bindings` | `array<AirflowRbacBinding>` | Required. Binds the identities (users, groups, service accounts, and workforce identity pool principals) to the Airflow roles. Must contain at least one binding. |

### `AllowedIpRange` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Optional. User-provided description. It must contain at most 300 characters. |
| `value` | string | IP address or range, defined using CIDR notation, of requests that this rule applies to. Examples: `192.168.1.1` or `192.168.0.0/16` or `2001:db8::/32` or `2001:0db8:0000:0042:0000:8a2e:0370:7334`. IP range prefixes should be properly truncated. For example, `1.2.3.4/24` should be truncated to `1.2.3.0/24`. Similarly, for IPv6, `2001:db8::1/32` should be truncated to `2001:db8::/32`. |

### `CheckUpgradeRequest` fields

| Field | Type | Description |
|---|---|---|
| `imageVersion` | string | Optional. The version of the software running in the environment. This encapsulates both the version of Cloud Composer functionality and the version of Apache Airflow. It must match the regular expression `composer-([0-9]+(\.[0-9]+\.[0-9]+(-preview\.[0-9]+)?)?\|latest)-airflow-([0-9]+(\.[0-9]+(\.[0-9]+)?)?)`. When used as input, the server also checks if the provided version is supported and denies the request for an unsupported version. The Cloud Composer portion of the image version is a full semantic version (https://semver.org), or an alias in the form of major version number or `latest`. When an alias is provided, the server replaces it with the current Cloud Composer version that satisfies the alias. The Apache Airflow portion of the image version is a full semantic version that points to one of the supported Apache Airflow versions, or an alias in the form of only major or major.minor versions specified. When an alias is provided, the server replaces it with the latest Apache Airflow version that satisfies the alias and is supported in the given Cloud Composer version. In all cases, the resolved image version is stored in the same field. See also version list and versioning overview. |

### `CheckUpgradeResponse` fields

| Field | Type | Description |
|---|---|---|
| `buildLogUri` | string | Output only. Url for a docker build log of an upgraded image. |
| `configConflicts` | `array<ConfigConflict>` | Output only. Contains information about environment configuration that is incompatible with the new image version, except for pypi modules conflicts. |
| `containsPypiModulesConflict` | string enum | Output only. Whether build has succeeded or failed on modules conflicts. Values: `CONFLICT_RESULT_UNSPECIFIED`, `CONFLICT`, `NO_CONFLICT`. |
| `imageVersion` | string | Composer image for which the build was happening. |
| `pypiConflictBuildLogExtract` | string | Output only. Extract from a docker image build log containing information about pypi modules conflicts. |
| `pypiDependencies` | `map<string, string>` | Pypi dependencies specified in the environment configuration, at the time when the build was triggered. |

### `CidrBlock` fields

| Field | Type | Description |
|---|---|---|
| `cidrBlock` | string | CIDR block that must be specified in CIDR notation. |
| `displayName` | string | User-defined name that identifies the CIDR block. |

### `CloudDataLineageIntegration` fields

| Field | Type | Description |
|---|---|---|
| `enabled` | boolean | Optional. Whether or not Cloud Data Lineage integration is enabled. |

### `ComposerWorkload` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Name of a workload. |
| `status` | ComposerWorkloadStatus (definitions by version: [`ComposerWorkloadStatus` (v1)](#composerworkloadstatus), [`ComposerWorkloadStatus` (v1beta1)](#composerworkloadstatus-v1beta1)) | Output only. Status of a workload. |
| `type` | string enum | Type of a workload. Values: `COMPOSER_WORKLOAD_TYPE_UNSPECIFIED`, `CELERY_WORKER`, `KUBERNETES_WORKER`, `KUBERNETES_OPERATOR_POD`, `SCHEDULER`, `DAG_PROCESSOR`, `TRIGGERER`, `WEB_SERVER`, `REDIS`. |

### `ComposerWorkloadStatus` fields

| Field | Type | Description |
|---|---|---|
| `detailedStatusMessage` | string | Output only. Detailed message of the status. |
| `state` | string enum | Output only. Workload state. Values: `COMPOSER_WORKLOAD_STATE_UNSPECIFIED`, `PENDING`, `OK`, `WARNING`, `ERROR`, `SUCCEEDED`, `FAILED`. |
| `statusMessage` | string | Output only. Text to provide more descriptive status. |

### `ComposerWorkloadStatus` (v1beta1) fields

| Field | Type | Description |
|---|---|---|
| `detailedStatusMessage` | string | Output only. Detailed message of the status. |
| `state` | string enum | Output only. Workload state. Values: `COMPOSER_WORKLOAD_STATE_UNSPECIFIED`, `PENDING`, `OK`, `WARNING`, `ERROR`, `SUCCEEDED`, `FAILED`, `RETIRING`. |
| `statusMessage` | string | Output only. Text to provide more descriptive status. |

### `ConfigConflict` fields

| Field | Type | Description |
|---|---|---|
| `message` | string | Conflict message. |
| `type` | string enum | Conflict type. It can be blocking or non-blocking. Values: `CONFLICT_TYPE_UNSPECIFIED`, `BLOCKING`, `NON_BLOCKING`. |

### `DagProcessorResource` fields

| Field | Type | Description |
|---|---|---|
| `count` | integer (int32) | Optional. The number of DAG processors. If not provided or set to 0, a single DAG processor instance will be created. |
| `cpu` | number (float) | Optional. CPU request and limit for a single Airflow DAG processor replica. |
| `memoryGb` | number (float) | Optional. Memory (GB) request and limit for a single Airflow DAG processor replica. |
| `storageGb` | number (float) | Optional. Storage (GB) request and limit for a single Airflow DAG processor replica. |

### `DataRetentionConfig` fields

| Field | Type | Description |
|---|---|---|
| `airflowMetadataRetentionConfig` | AirflowMetadataRetentionPolicyConfig | Optional. The retention policy for airflow metadata database. |
| `taskLogsRetentionConfig` | TaskLogsRetentionConfig | Optional. The configuration settings for task logs retention |

### `DataRetentionConfig` (v1beta1) fields

| Field | Type | Description |
|---|---|---|
| `airflowDatabaseRetentionDays` | integer (int32) | Optional. The number of days describing for how long to store event-based records in airflow database. If the retention mechanism is enabled this value must be a positive integer otherwise, value should be set to 0. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `airflowMetadataRetentionConfig` | AirflowMetadataRetentionPolicyConfig | Optional. The retention policy for airflow metadata database. |
| `taskLogsRetentionConfig` | TaskLogsRetentionConfig | Optional. The configuration settings for task logs retention |

### `DatabaseConfig` fields

| Field | Type | Description |
|---|---|---|
| `machineType` | string | Optional. Cloud SQL machine type used by Airflow database. It has to be one of: db-n1-standard-2, db-n1-standard-4, db-n1-standard-8 or db-n1-standard-16. If not specified, db-n1-standard-2 will be used. Supported for Cloud Composer environments in versions composer-1.\*.\*-airflow-\*.\*.\*. |
| `zone` | string | Optional. The Compute Engine zone where the Airflow database is created. If zone is provided, it must be in the region selected for the environment. If zone is not provided, a zone is automatically selected. The zone can only be set during environment creation. Supported for Cloud Composer environments in versions composer-2.\*.\*-airflow-\*.\*.\*. |

### `Date` fields

| Field | Type | Description |
|---|---|---|
| `day` | integer (int32) | Day of a month. Must be from 1 to 31 and valid for the year and month, or 0 to specify a year by itself or a year and month where the day isn't significant. |
| `month` | integer (int32) | Month of a year. Must be from 1 to 12, or 0 to specify a year without a month and day. |
| `year` | integer (int32) | Year of the date. Must be from 1 to 9999, or 0 to specify a date without a year. |

### `EncryptionConfig` fields

| Field | Type | Description |
|---|---|---|
| `kmsKeyName` | string | Optional. Customer-managed Encryption Key available through Google's Key Management Service. Cannot be updated. If not specified, Google-managed key will be used. |

### `Environment` fields

| Field | Type | Description |
|---|---|---|
| `config` | EnvironmentConfig (definitions by version: [`EnvironmentConfig` (v1)](#environmentconfig), [`EnvironmentConfig` (v1beta1)](#environmentconfig-v1beta1)) | Optional. Configuration parameters for this environment. |
| `createTime` | string (google-datetime) | Output only. The time at which this environment was created. |
| `labels` | `map<string, string>` | Optional. User-defined labels for this environment. The labels map can contain no more than 64 entries. Entries of the labels map are UTF8 strings that comply with the following restrictions: \* Keys must conform to regexp: \[\p{Ll}\p{Lo}\]\[\p{Ll}\p{Lo}\p{N}\_-\]{0,62} (restored from the source proto; see Notes) \* Values must conform to regexp: \[\p{Ll}\p{Lo}\p{N}\_-\]{0,63} \* Both keys and values are additionally constrained to be <= 128 bytes in size. |
| `mode` | string enum | Optional. Selects the environment mode that determines what settings are customizable and what features are available in the environment. Values: `MODE_UNSPECIFIED`, `DEVELOPMENT`. |
| `name` | string | Identifier. The resource name of the environment, in the form: "projects/{projectId}/locations/{locationId}/environments/{environmentId}" EnvironmentId must start with a lowercase letter followed by up to 63 lowercase letters, numbers, or hyphens, and cannot end with a hyphen. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `state` | string enum | The current state of the environment. Values: `STATE_UNSPECIFIED`, `CREATING`, `RUNNING`, `UPDATING`, `HIBERNATED`, `DELETING`, `ERROR`. |
| `storageConfig` | StorageConfig | Optional. Storage configuration for this environment. |
| `updateTime` | string (google-datetime) | Output only. The time at which this environment was last modified. |
| `uuid` | string | Output only. The UUID (Universally Unique IDentifier) associated with this environment. This value is generated when the environment is created. |

### `EnvironmentConfig` fields

| Field | Type | Description |
|---|---|---|
| `airflowByoidUri` | string | Output only. The 'bring your own identity' variant of the URI of the Apache Airflow Web UI hosted within this environment, to be accessed with external identities using workforce identity federation (see Access environments with workforce identity federation). |
| `airflowUri` | string | Output only. The URI of the Apache Airflow Web UI hosted within this environment (see Airflow web interface). |
| `dagGcsPrefix` | string | Output only. The Cloud Storage prefix of the DAGs for this environment. Although Cloud Storage objects reside in a flat namespace, a hierarchical file tree can be simulated using "/"-delimited object name prefixes. DAG objects for this environment reside in a simulated directory with the given prefix. |
| `dataRetentionConfig` | DataRetentionConfig (definition for this version: [`DataRetentionConfig` (v1)](#dataretentionconfig)) | Optional. The configuration setting for Airflow database data retention mechanism. |
| `databaseConfig` | DatabaseConfig | Optional. The configuration settings for Cloud SQL instance used internally by Apache Airflow software. |
| `encryptionConfig` | EncryptionConfig | Optional. The encryption options for the Cloud Composer environment and its dependencies. Cannot be updated. |
| `environmentSize` | string enum | Optional. The size of the Cloud Composer environment. This field is supported for Cloud Composer environments in versions composer-2.\*.\*-airflow-\*.\*.\* and newer. Values: `ENVIRONMENT_SIZE_UNSPECIFIED`, `ENVIRONMENT_SIZE_SMALL`, `ENVIRONMENT_SIZE_MEDIUM`, `ENVIRONMENT_SIZE_LARGE`, `ENVIRONMENT_SIZE_EXTRA_LARGE`, `ENVIRONMENT_SIZE_X_EXTRA_LARGE`. |
| `gkeCluster` | string | Output only. The Kubernetes Engine cluster used to run this environment. |
| `maintenanceWindow` | MaintenanceWindow | Optional. The maintenance window is the period when Cloud Composer components may undergo maintenance. It is defined so that maintenance is not executed during peak hours or critical time periods. The system will not be under maintenance for every occurrence of this window, but when maintenance is planned, it will be scheduled during the window. The maintenance window period must encompass at least 12 hours per week. This may be split into multiple chunks, each with a size of at least 4 hours. If this value is omitted, the default value for maintenance window is applied. By default, maintenance windows are from 00:00:00 to 04:00:00 (GMT) on Friday, Saturday, and Sunday every week. |
| `masterAuthorizedNetworksConfig` | MasterAuthorizedNetworksConfig | Optional. The configuration options for GKE cluster master authorized networks. By default master authorized networks feature is: - in case of private environment: enabled with no external networks allowlisted. - in case of public environment: disabled. |
| `nodeConfig` | NodeConfig (definition for this version: [`NodeConfig` (v1)](#nodeconfig)) | Optional. The configuration used for the Kubernetes Engine cluster. |
| `nodeCount` | integer (int32) | The number of nodes in the Kubernetes Engine cluster that will be used to run this environment. This field is supported for Cloud Composer environments in versions composer-1.\*.\*-airflow-\*.\*.\*. |
| `privateEnvironmentConfig` | PrivateEnvironmentConfig | Optional. The configuration used for the Private IP Cloud Composer environment. |
| `recoveryConfig` | RecoveryConfig | Optional. The Recovery settings configuration of an environment. This field is supported for Cloud Composer environments in versions composer-2.\*.\*-airflow-\*.\*.\* and newer. |
| `resilienceMode` | string enum | Optional. Resilience mode of the Cloud Composer Environment. This field is supported for Cloud Composer environments in versions composer-2.2.0-airflow-\*.\*.\* and newer. Values: `RESILIENCE_MODE_UNSPECIFIED`, `HIGH_RESILIENCE`. |
| `softwareConfig` | SoftwareConfig | Optional. The configuration settings for software inside the environment. |
| `webServerConfig` | WebServerConfig | Optional. The configuration settings for the Airflow web server App Engine instance. |
| `webServerNetworkAccessControl` | WebServerNetworkAccessControl | Optional. The network-level access control policy for the Airflow web server. If unspecified, no network-level access restrictions will be applied. |
| `workloadsConfig` | WorkloadsConfig | Optional. The workloads configuration settings for the GKE cluster associated with the Cloud Composer environment. The GKE cluster runs Airflow scheduler, web server and workers workloads. This field is supported for Cloud Composer environments in versions composer-2.\*.\*-airflow-\*.\*.\* and newer. |

### `EnvironmentConfig` (v1beta1) fields

| Field | Type | Description |
|---|---|---|
| `airflowByoidUri` | string | Output only. The 'bring your own identity' variant of the URI of the Apache Airflow Web UI hosted within this environment, to be accessed with external identities using workforce identity federation (see Access environments with workforce identity federation). |
| `airflowUri` | string | Output only. The URI of the Apache Airflow Web UI hosted within this environment (see Airflow web interface). |
| `dagGcsPrefix` | string | Output only. The Cloud Storage prefix of the DAGs for this environment. Although Cloud Storage objects reside in a flat namespace, a hierarchical file tree can be simulated using "/"-delimited object name prefixes. DAG objects for this environment reside in a simulated directory with the given prefix. |
| `dataRetentionConfig` | DataRetentionConfig (definition for this version: [`DataRetentionConfig` (v1beta1)](#dataretentionconfig-v1beta1)) | Optional. The configuration setting for Airflow database data retention mechanism. |
| `databaseConfig` | DatabaseConfig | Optional. The configuration settings for Cloud SQL instance used internally by Apache Airflow software. |
| `encryptionConfig` | EncryptionConfig | Optional. The encryption options for the Cloud Composer environment and its dependencies. Cannot be updated. |
| `environmentSize` | string enum | Optional. The size of the Cloud Composer environment. This field is supported for Cloud Composer environments in versions composer-2.\*.\*-airflow-\*.\*.\* and newer. Values: `ENVIRONMENT_SIZE_UNSPECIFIED`, `ENVIRONMENT_SIZE_SMALL`, `ENVIRONMENT_SIZE_MEDIUM`, `ENVIRONMENT_SIZE_LARGE`, `ENVIRONMENT_SIZE_EXTRA_LARGE`, `ENVIRONMENT_SIZE_X_EXTRA_LARGE`. |
| `gkeCluster` | string | Output only. The Kubernetes Engine cluster used to run this environment. |
| `maintenanceWindow` | MaintenanceWindow | Optional. The maintenance window is the period when Cloud Composer components may undergo maintenance. It is defined so that maintenance is not executed during peak hours or critical time periods. The system will not be under maintenance for every occurrence of this window, but when maintenance is planned, it will be scheduled during the window. The maintenance window period must encompass at least 12 hours per week. This may be split into multiple chunks, each with a size of at least 4 hours. If this value is omitted, the default value for maintenance window is applied. By default, maintenance windows are from 00:00:00 to 04:00:00 (GMT) on Friday, Saturday, and Sunday every week. |
| `masterAuthorizedNetworksConfig` | MasterAuthorizedNetworksConfig | Optional. The configuration options for GKE cluster master authorized networks. By default master authorized networks feature is: - in case of private environment: enabled with no external networks allowlisted. - in case of public environment: disabled. |
| `nodeConfig` | NodeConfig (definition for this version: [`NodeConfig` (v1beta1)](#nodeconfig-v1beta1)) | Optional. The configuration used for the Kubernetes Engine cluster. |
| `nodeCount` | integer (int32) | The number of nodes in the Kubernetes Engine cluster that will be used to run this environment. This field is supported for Cloud Composer environments in versions composer-1.\*.\*-airflow-\*.\*.\*. |
| `privateEnvironmentConfig` | PrivateEnvironmentConfig | Optional. The configuration used for the Private IP Cloud Composer environment. |
| `recoveryConfig` | RecoveryConfig | Optional. The Recovery settings configuration of an environment. This field is supported for Cloud Composer environments in versions composer-2.\*.\*-airflow-\*.\*.\* and newer. |
| `resilienceMode` | string enum | Optional. Resilience mode of the Cloud Composer Environment. This field is supported for Cloud Composer environments in versions composer-2.2.0-airflow-\*.\*.\* and newer. Values: `RESILIENCE_MODE_UNSPECIFIED`, `HIGH_RESILIENCE`. |
| `scheduledHibernationConfig` | ScheduledHibernationConfig | Optional. The configuration for hibernating and resuming the environment on a schedule. Supported for environments that have `mode` set to `DEVELOPMENT`. |
| `softwareConfig` | SoftwareConfig | Optional. The configuration settings for software inside the environment. |
| `webServerConfig` | WebServerConfig | Optional. The configuration settings for the Airflow web server App Engine instance. This field is supported for Cloud Composer environments in versions composer-1.\*.\*-airflow-\*.\*.\*. |
| `webServerNetworkAccessControl` | WebServerNetworkAccessControl | Optional. The network-level access control policy for the Airflow web server. If unspecified, no network-level access restrictions will be applied. |
| `workloadsConfig` | WorkloadsConfig | Optional. The workloads configuration settings for the GKE cluster associated with the Cloud Composer environment. The GKE cluster runs Airflow scheduler, web server and workers workloads. This field is supported for Cloud Composer environments in versions composer-2.\*.\*-airflow-\*.\*.\* and newer. |

### `ExecuteAirflowCommandRequest` fields

| Field | Type | Description |
|---|---|---|
| `command` | string | Airflow command. |
| `parameters` | `array<string>` | Parameters for the Airflow command/subcommand as an array of arguments. It may contain positional arguments like `["my-dag-id"]`, key-value parameters like `["--foo=bar"]` or `["--foo","bar"]`, or other flags like `["-f"]`. |
| `subcommand` | string | Airflow subcommand. |

### `ExecuteAirflowCommandResponse` fields

| Field | Type | Description |
|---|---|---|
| `error` | string | Error message. Empty if there was no error. |
| `executionId` | string | The unique ID of the command execution for polling. |
| `pod` | string | The name of the pod where the command is executed. |
| `podNamespace` | string | The namespace of the pod where the command is executed. |

### `ExitInfo` fields

| Field | Type | Description |
|---|---|---|
| `error` | string | Error message. Empty if there was no error. |
| `exitCode` | integer (int32) | The exit code from the command execution. |

### `FetchDatabasePropertiesResponse` fields

| Field | Type | Description |
|---|---|---|
| `isFailoverReplicaAvailable` | boolean | The availability status of the failover replica. A false status indicates that the failover replica is out of sync. The primary instance can only fail over to the failover replica when the status is true. |
| `primaryGceZone` | string | The Compute Engine zone that the instance is currently serving from. |
| `secondaryGceZone` | string | The Compute Engine zone that the failover instance is currently serving from for a regional Cloud SQL instance. |

### `IPAllocationPolicy` fields

| Field | Type | Description |
|---|---|---|
| `clusterIpv4CidrBlock` | string | Optional. The IP address range used to allocate IP addresses to pods in the GKE cluster. For Cloud Composer environments in versions composer-1.\*.\*-airflow-\*.\*.\*, this field is applicable only when `use_ip_aliases` is true. Set to blank to have GKE choose a range with the default size. Set to /netmask (e.g. `/14`) to have GKE choose a range with a specific netmask. Set to a CIDR (https://en.wikipedia.org/wiki/Classless_Inter-Domain_Routing) notation (e.g. `10.96.0.0/14`) from the RFC-1918 private networks (e.g. `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`) to pick a specific range to use. |
| `clusterSecondaryRangeName` | string | Optional. The name of the GKE cluster's secondary range used to allocate IP addresses to pods. For Cloud Composer environments in versions composer-1.\*.\*-airflow-\*.\*.\*, this field is applicable only when `use_ip_aliases` is true. |
| `servicesIpv4CidrBlock` | string | Optional. The IP address range of the services IP addresses in this GKE cluster. For Cloud Composer environments in versions composer-1.\*.\*-airflow-\*.\*.\*, this field is applicable only when `use_ip_aliases` is true. Set to blank to have GKE choose a range with the default size. Set to /netmask (e.g. `/14`) to have GKE choose a range with a specific netmask. Set to a CIDR (https://en.wikipedia.org/wiki/Classless_Inter-Domain_Routing) notation (e.g. `10.96.0.0/14`) from the RFC-1918 private networks (e.g. `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`) to pick a specific range to use. |
| `servicesSecondaryRangeName` | string | Optional. The name of the services' secondary range used to allocate IP addresses to the GKE cluster. For Cloud Composer environments in versions composer-1.\*.\*-airflow-\*.\*.\*, this field is applicable only when `use_ip_aliases` is true. |
| `useIpAliases` | boolean | Optional. Whether or not to enable Alias IPs in the GKE cluster. If `true`, a VPC-native cluster is created. This field is only supported for Cloud Composer environments in versions composer-1.\*.\*-airflow-\*.\*.\*. Environments in newer versions always use VPC-native GKE clusters. |

### `ImageVersion` fields

| Field | Type | Description |
|---|---|---|
| `creationDisabled` | boolean | Whether it is impossible to create an environment with the image version. |
| `devModeSupported` | boolean | Whether it is possible to create an environment in the `DEVELOPMENT` mode with the image version. |
| `imageVersionId` | string | The string identifier of the ImageVersion, in the form: "composer-x.y.z-airflow-a.b.c" |
| `isDefault` | boolean | Whether this is the default ImageVersion used by Composer during environment creation if no input ImageVersion is specified. |
| `releaseDate` | Date | The date of the version release. |
| `supportedPythonVersions` | `array<string>` | supported python versions |
| `upgradeDisabled` | boolean | Whether it is impossible to upgrade an environment running with the image version. |

### `ImageVersionRollbackTarget` fields

| Field | Type | Description |
|---|---|---|
| `imageVersion` | string | Output only. The image version the environment can be rolled back to. |
| `lastActiveTime` | string (google-datetime) | Output only. The last time when the environment was running this image version. |

### `Line` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | Text content of the log line. |
| `lineNumber` | integer (int32) | Number of the line. |

### `ListEnvironmentsResponse` fields

| Field | Type | Description |
|---|---|---|
| `environments` | `array<Environment>` | The list of environments returned by a ListEnvironmentsRequest. |
| `nextPageToken` | string | The page token used to query for the next page if one exists. |

### `ListImageVersionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `imageVersions` | `array<ImageVersion>` | The list of supported ImageVersions in a location. |
| `nextPageToken` | string | The page token used to query for the next page if one exists. |

### `ListOperationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | The standard List next-page token. |
| `operations` | `array<Operation>` | A list of operations that matches the specified filter in the request. |
| `unreachable` | `array<string>` | Unordered list. Unreachable resources. Populated when the request sets `ListOperationsRequest.return_partial_success` and reads across collections. For example, when attempting to list all resources across all supported locations. |

### `ListUserWorkloadsConfigMapsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | The page token used to query for the next page if one exists. |
| `userWorkloadsConfigMaps` | `array<UserWorkloadsConfigMap>` | The list of ConfigMaps returned by a ListUserWorkloadsConfigMapsRequest. |

### `ListUserWorkloadsSecretsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | The page token used to query for the next page if one exists. |
| `userWorkloadsSecrets` | `array<UserWorkloadsSecret>` (definitions by version: [`UserWorkloadsSecret` (v1)](#userworkloadssecret), [`UserWorkloadsSecret` (v1beta1)](#userworkloadssecret-v1beta1)) | The list of Secrets returned by a ListUserWorkloadsSecretsRequest. |

### `ListWorkloadsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | The page token used to query for the next page if one exists. |
| `workloads` | `array<ComposerWorkload>` | The list of environment workloads. |

### `LoadSnapshotRequest` fields

| Field | Type | Description |
|---|---|---|
| `skipAirflowOverridesSetting` | boolean | Whether or not to skip setting Airflow overrides when loading the environment's state. |
| `skipAirflowRbacConfigSetting` | boolean | Optional. Whether or not to skip setting Airflow RBAC configuration when loading the environment's state. |
| `skipEnvironmentVariablesSetting` | boolean | Whether or not to skip setting environment variables when loading the environment's state. |
| `skipGcsDataCopying` | boolean | Whether or not to skip copying Cloud Storage data when loading the environment's state. |
| `skipPypiPackagesInstallation` | boolean | Whether or not to skip installing Pypi packages when loading the environment's state. |
| `snapshotPath` | string | A Cloud Storage path to a snapshot to load, e.g.: "gs://my-bucket/snapshots/project_location_environment_timestamp". |

### `MaintenanceWindow` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | Required. Maintenance window end time. It is used only to calculate the duration of the maintenance window. The value for end-time must be in the future, relative to `start_time`. |
| `recurrence` | string | Required. Maintenance window recurrence. Format is a subset of RFC-5545 (https://tools.ietf.org/html/rfc5545) `RRULE`. The only allowed values for `FREQ` field are `FREQ=DAILY` and `FREQ=WEEKLY;BYDAY=...` Example values: `FREQ=WEEKLY;BYDAY=TU,WE`, `FREQ=DAILY`. |
| `startTime` | string (google-datetime) | Required. Start time of the first recurrence of the maintenance window. |

### `MasterAuthorizedNetworksConfig` fields

| Field | Type | Description |
|---|---|---|
| `cidrBlocks` | `array<CidrBlock>` | Up to 50 external networks that could access Kubernetes master through HTTPS. |
| `enabled` | boolean | Optional. Whether or not master authorized networks feature is enabled. |

### `NetworkingConfig` fields

| Field | Type | Description |
|---|---|---|
| `connectionType` | string enum | Optional. Indicates the user requested specific connection type between Tenant and Customer projects. You cannot set networking connection type in public IP environment. Values: `CONNECTION_TYPE_UNSPECIFIED`, `VPC_PEERING`, `PRIVATE_SERVICE_CONNECT`. |

### `NodeConfig` fields

| Field | Type | Description |
|---|---|---|
| `composerInternalIpv4CidrBlock` | string | Optional. The IP range in CIDR notation to use internally by Cloud Composer. IP addresses are not reserved - and the same range can be used by multiple Cloud Composer environments. In case of overlap, IPs from this range will not be accessible in the user's VPC network. Cannot be updated. If not specified, the default value of '100.64.128.0/20' is used. This field is supported for Cloud Composer environments in versions composer-3-airflow-\*.\*.\*-build.\* and newer. |
| `composerNetworkAttachment` | string | Optional. Network Attachment that Cloud Composer environment is connected to, which provides connectivity with a user's VPC network. Takes precedence over network and subnetwork settings. If not provided, but network and subnetwork are defined during environment, it will be provisioned. If not provided and network and subnetwork are also empty, then connectivity to user's VPC network is disabled. Network attachment must be provided in format projects/{project}/regions/{region}/networkAttachments/{networkAttachment}. This field is supported for Cloud Composer environments in versions composer-3-airflow-\*.\*.\*-build.\* and newer. |
| `diskSizeGb` | integer (int32) | Optional. The disk size in GB used for node VMs. Minimum size is 30GB. If unspecified, defaults to 100GB. Cannot be updated. This field is supported for Cloud Composer environments in versions composer-1.\*.\*-airflow-\*.\*.\*. |
| `enableIpMasqAgent` | boolean | Optional. Deploys 'ip-masq-agent' daemon set in the GKE cluster and defines nonMasqueradeCIDRs equals to pod IP range so IP masquerading is used for all destination addresses, except between pods traffic. See: https://cloud.google.com/kubernetes-engine/docs/how-to/ip-masquerade-agent |
| `ipAllocationPolicy` | IPAllocationPolicy | Optional. The configuration for controlling how IPs are allocated in the GKE cluster. |
| `location` | string | Optional. The Compute Engine zone in which to deploy the VMs used to run the Apache Airflow software, specified as a relative resource name. For example: "projects/{projectId}/zones/{zoneId}". This `location` must belong to the enclosing environment's project and location. If both this field and `nodeConfig.machineType` are specified, `nodeConfig.machineType` must belong to this `location`; if both are unspecified, the service will pick a zone in the Compute Engine region corresponding to the Cloud Composer location, and propagate that choice to both fields. If only one field (`location` or `nodeConfig.machineType`) is specified, the location information from the specified field will be propagated to the unspecified field. This field is supported for Cloud Composer environments in versions composer-1.\*.\*-airflow-\*.\*.\*. |
| `machineType` | string | Optional. The Compute Engine machine type used for cluster instances, specified as a relative resource name. For example: "projects/{projectId}/zones/{zoneId}/machineTypes/{machineTypeId}". The `machineType` must belong to the enclosing environment's project and location. If both this field and `nodeConfig.location` are specified, this `machineType` must belong to the `nodeConfig.location`; if both are unspecified, the service will pick a zone in the Compute Engine region corresponding to the Cloud Composer location, and propagate that choice to both fields. If exactly one of this field and `nodeConfig.location` is specified, the location information from the specified field will be propagated to the unspecified field. The `machineTypeId` must not be a shared-core machine type. If this field is unspecified, the `machineTypeId` defaults to "n1-standard-1". This field is supported for Cloud Composer environments in versions composer-1.\*.\*-airflow-\*.\*.\*. |
| `network` | string | Optional. The Compute Engine network to be used for machine communications, specified as a relative resource name. For example: "projects/{projectId}/global/networks/{networkId}". If unspecified, the "default" network ID in the environment's project is used. If a Custom Subnet Network is provided, `nodeConfig.subnetwork` must also be provided. For Shared VPC subnetwork requirements, see `nodeConfig.subnetwork`. |
| `oauthScopes` | `array<string>` | Optional. The set of Google API scopes to be made available on all node VMs. If `oauth_scopes` is empty, defaults to \["https://www.googleapis.com/auth/cloud-platform"\]. Cannot be updated. This field is supported for Cloud Composer environments in versions composer-1.\*.\*-airflow-\*.\*.\*. |
| `serviceAccount` | string | Optional. The Google Cloud Platform Service Account to be used by the node VMs. If a service account is not specified, the "default" Compute Engine service account is used. Cannot be updated. |
| `subnetwork` | string | Optional. The Compute Engine subnetwork to be used for machine communications, specified as a relative resource name. For example: "projects/{projectId}/regions/{regionId}/subnetworks/{subnetworkId}" If a subnetwork is provided, `nodeConfig.network` must also be provided, and the subnetwork must belong to the enclosing environment's project and location. |
| `tags` | `array<string>` | Optional. The list of instance tags applied to all node VMs. Tags are used to identify valid sources or targets for network firewalls. Each tag within the list must comply with RFC1035 (https://www.ietf.org/rfc/rfc1035.txt). Cannot be updated. |

### `NodeConfig` (v1beta1) fields

| Field | Type | Description |
|---|---|---|
| `composerInternalIpv4CidrBlock` | string | Optional. The IP range in CIDR notation to use internally by Cloud Composer. IP addresses are not reserved - and the same range can be used by multiple Cloud Composer environments. In case of overlap, IPs from this range will not be accessible in the user's VPC network. Cannot be updated. If not specified, the default value of '100.64.128.0/20' is used. This field is supported for Cloud Composer environments in versions composer-3-airflow-\*.\*.\*-build.\* and newer. |
| `composerNetworkAttachment` | string | Optional. Network Attachment that Cloud Composer environment is connected to, which provides connectivity with a user's VPC network. Takes precedence over network and subnetwork settings. If not provided, but network and subnetwork are defined during environment, it will be provisioned. If not provided and network and subnetwork are also empty, then connectivity to user's VPC network is disabled. Network attachment must be provided in format projects/{project}/regions/{region}/networkAttachments/{networkAttachment}. This field is supported for Cloud Composer environments in versions composer-3-airflow-\*.\*.\*-build.\* and newer. |
| `diskSizeGb` | integer (int32) | Optional. The disk size in GB used for node VMs. Minimum size is 30GB. If unspecified, defaults to 100GB. Cannot be updated. This field is supported for Cloud Composer environments in versions composer-1.\*.\*-airflow-\*.\*.\*. |
| `enableIpMasqAgent` | boolean | Optional. Deploys 'ip-masq-agent' daemon set in the GKE cluster and defines nonMasqueradeCIDRs equals to pod IP range so IP masquerading is used for all destination addresses, except between pods traffic. See: https://cloud.google.com/kubernetes-engine/docs/how-to/ip-masquerade-agent |
| `ipAllocationPolicy` | IPAllocationPolicy | Optional. The IPAllocationPolicy fields for the GKE cluster. |
| `location` | string | Optional. The Compute Engine zone in which to deploy the VMs used to run the Apache Airflow software, specified as a relative resource name. For example: "projects/{projectId}/zones/{zoneId}". This `location` must belong to the enclosing environment's project and location. If both this field and `nodeConfig.machineType` are specified, `nodeConfig.machineType` must belong to this `location`; if both are unspecified, the service will pick a zone in the Compute Engine region corresponding to the Cloud Composer location, and propagate that choice to both fields. If only one field (`location` or `nodeConfig.machineType`) is specified, the location information from the specified field will be propagated to the unspecified field. This field is supported for Cloud Composer environments in versions composer-1.\*.\*-airflow-\*.\*.\*. |
| `machineType` | string | Optional. The Compute Engine machine type used for cluster instances, specified as a relative resource name. For example: "projects/{projectId}/zones/{zoneId}/machineTypes/{machineTypeId}". The `machineType` must belong to the enclosing environment's project and location. If both this field and `nodeConfig.location` are specified, this `machineType` must belong to the `nodeConfig.location`; if both are unspecified, the service will pick a zone in the Compute Engine region corresponding to the Cloud Composer location, and propagate that choice to both fields. If exactly one of this field and `nodeConfig.location` is specified, the location information from the specified field will be propagated to the unspecified field. The `machineTypeId` must not be a shared-core machine type. If this field is unspecified, the `machineTypeId` defaults to "n1-standard-1". This field is supported for Cloud Composer environments in versions composer-1.\*.\*-airflow-\*.\*.\*. |
| `maxPodsPerNode` | integer (int32) | Optional. The maximum number of pods per node in the Cloud Composer GKE cluster. The value must be between 8 and 110 and it can be set only if the environment is VPC-native. The default value is 32. Values of this field will be propagated both to the `default-pool` node pool of the newly created GKE cluster, and to the default "Maximum Pods per Node" value which is used for newly created node pools if their value is not explicitly set during node pool creation. For more information, see Optimizing IP address allocation (https://cloud.google.com/kubernetes-engine/docs/how-to/flexible-pod-cidr). Cannot be updated. This field is supported for Cloud Composer environments in versions composer-1.\*.\*-airflow-\*.\*.\*. |
| `network` | string | Optional. The Compute Engine network to be used for machine communications, specified as a relative resource name. For example: "projects/{projectId}/global/networks/{networkId}". If unspecified, the default network in the environment's project is used. If a Custom Subnet Network is provided, `nodeConfig.subnetwork` must also be provided. For Shared VPC subnetwork requirements, see `nodeConfig.subnetwork`. |
| `oauthScopes` | `array<string>` | Optional. The set of Google API scopes to be made available on all node VMs. If `oauth_scopes` is empty, defaults to \["https://www.googleapis.com/auth/cloud-platform"\]. Cannot be updated. This field is supported for Cloud Composer environments in versions composer-1.\*.\*-airflow-\*.\*.\*. |
| `serviceAccount` | string | Optional. The Google Cloud Platform Service Account to be used by the workloads. If a service account is not specified, the "default" Compute Engine service account is used. Cannot be updated. |
| `subnetwork` | string | Optional. The Compute Engine subnetwork to be used for machine communications, specified as a relative resource name. For example: "projects/{projectId}/regions/{regionId}/subnetworks/{subnetworkId}" If a subnetwork is provided, `nodeConfig.network` must also be provided, and the subnetwork must belong to the enclosing environment's project and location. |
| `tags` | `array<string>` | Optional. The list of instance tags applied to all node VMs. Tags are used to identify valid sources or targets for network firewalls. Each tag within the list must comply with RFC1035 (https://www.ietf.org/rfc/rfc1035.txt). Cannot be updated. |
| `trafficRoutingConfig` | TrafficRoutingConfig | Optional. Configures how the environment routes traffic to other services. This field is supported for Cloud Composer environments in versions composer-3-airflow-\*.\*.\*-build.\* and newer. |

### `Operation` fields

| Field | Type | Description |
|---|---|---|
| `done` | boolean | If the value is `false`, it means the operation is still in progress. If `true`, the operation is completed, and either `error` or `response` is available. |
| `error` | Status | The error result of the operation in case of failure or cancellation. |
| `metadata` | `map<string, any>` | Service-specific metadata associated with the operation. It typically contains progress information and common metadata such as create time. Some services might not provide such metadata. Any method that returns a long-running operation should document the metadata type, if any. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | The server-assigned name, which is only unique within the same service that originally returns it. If you use the default HTTP mapping, the `name` should be a resource name ending with `operations/{unique_id}`. |
| `response` | `map<string, any>` | The normal, successful response of the operation. If the original method returns no data on success, such as `Delete`, the response is `google.protobuf.Empty`. If the original method is standard `Get`/`Create`/`Update`, the response should be the resource. For other methods, the response should have the type `XxxResponse`, where `Xxx` is the original method name. For example, if the original method name is `TakeSnapshot()`, the inferred response type is `TakeSnapshotResponse`. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |

### `OperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the operation was submitted to the server. |
| `endTime` | string (google-datetime) | Output only. The time when the operation terminated, regardless of its success. This field is unset if the operation is still ongoing. |
| `operationType` | string enum | Output only. The type of operation being performed. Values: `TYPE_UNSPECIFIED`, `CREATE`, `DELETE`, `UPDATE`, `CHECK`, `SAVE_SNAPSHOT`, `LOAD_SNAPSHOT`, `DATABASE_FAILOVER`, `MIGRATE`, `HIBERNATE`, `RESUME`. |
| `resource` | string | Output only. The resource being operated on, as a \[relative resource name\]( /apis/design/resource_names#relative_resource_name). |
| `resourceUuid` | string | Output only. The UUID of the resource being operated on. |
| `state` | string enum | Output only. The current operation state. Values: `STATE_UNSPECIFIED`, `PENDING`, `RUNNING`, `SUCCEEDED`, `SUCCESSFUL`, `FAILED`. |

### `OperationMetadata` (v1beta1) fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the operation was submitted to the server. |
| `endTime` | string (google-datetime) | Output only. The time when the operation terminated, regardless of its success. This field is unset if the operation is still ongoing. |
| `operationType` | string enum | Output only. The type of operation being performed. Values: `TYPE_UNSPECIFIED`, `CREATE`, `DELETE`, `UPDATE`, `CHECK`, `SAVE_SNAPSHOT`, `LOAD_SNAPSHOT`, `DATABASE_FAILOVER`, `MIGRATE`, `HIBERNATE`, `RESUME`. |
| `resource` | string | Output only. The resource being operated on, as a \[relative resource name\]( /apis/design/resource_names#relative_resource_name). |
| `resourceUuid` | string | Output only. The UUID of the resource being operated on. |
| `state` | string enum | Output only. The current operation state. Values: `STATE_UNSPECIFIED`, `PENDING`, `RUNNING`, `SUCCESSFUL`, `FAILED`. |

### `PollAirflowCommandRequest` fields

| Field | Type | Description |
|---|---|---|
| `executionId` | string | The unique ID of the command execution. |
| `nextLineNumber` | integer (int32) | Line number from which new logs should be fetched. |
| `pod` | string | The name of the pod where the command is executed. |
| `podNamespace` | string | The namespace of the pod where the command is executed. |

### `PollAirflowCommandResponse` fields

| Field | Type | Description |
|---|---|---|
| `exitInfo` | ExitInfo | The result exit status of the command. |
| `output` | `array<Line>` | Output from the command execution. It may not contain the full output and the caller may need to poll for more lines. |
| `outputEnd` | boolean | Whether the command execution has finished and there is no more output. |

### `PrivateClusterConfig` fields

| Field | Type | Description |
|---|---|---|
| `enablePrivateEndpoint` | boolean | Optional. If `true`, access to the public endpoint of the GKE cluster is denied. |
| `masterIpv4CidrBlock` | string | Optional. The CIDR block from which IPv4 range for GKE master will be reserved. If left blank, the default value of '172.16.0.0/23' is used. |
| `masterIpv4ReservedRange` | string | Output only. The IP range in CIDR notation to use for the hosted master network. This range is used for assigning internal IP addresses to the GKE cluster master or set of masters and to the internal load balancer virtual IP. This range must not overlap with any other ranges in use within the cluster's network. |

### `PrivateEnvironmentConfig` fields

| Field | Type | Description |
|---|---|---|
| `cloudComposerConnectionSubnetwork` | string | Optional. When specified, the environment will use Private Service Connect instead of VPC peerings to connect to Cloud SQL in the Tenant Project, and the PSC endpoint in the Customer Project will use an IP address from this subnetwork. |
| `cloudComposerNetworkIpv4CidrBlock` | string | Optional. The CIDR block from which IP range for Cloud Composer Network in tenant project will be reserved. Needs to be disjoint from private_cluster_config.master_ipv4_cidr_block and cloud_sql_ipv4_cidr_block. This field is supported for Cloud Composer environments in versions composer-2.\*.\*-airflow-\*.\*.\* and newer. |
| `cloudComposerNetworkIpv4ReservedRange` | string | Output only. The IP range reserved for the tenant project's Cloud Composer network. This field is supported for Cloud Composer environments in versions composer-2.\*.\*-airflow-\*.\*.\* and newer. |
| `cloudSqlIpv4CidrBlock` | string | Optional. The CIDR block from which IP range in tenant project will be reserved for Cloud SQL. Needs to be disjoint from `web_server_ipv4_cidr_block`. |
| `enablePrivateBuildsOnly` | boolean | Optional. If `true`, builds performed during operations that install Python packages have only private connectivity to Google services (including Artifact Registry) and VPC network (if either `NodeConfig.network` and `NodeConfig.subnetwork` fields or `NodeConfig.composer_network_attachment` field are specified). If `false`, the builds also have access to the internet. This field is supported for Cloud Composer environments in versions composer-3-airflow-\*.\*.\*-build.\* and newer. |
| `enablePrivateEnvironment` | boolean | Optional. If `true`, a Private IP Cloud Composer environment is created. If this field is set to true, `IPAllocationPolicy.use_ip_aliases` must be set to true for Cloud Composer environments in versions composer-1.\*.\*-airflow-\*.\*.\*. This field is going to be deprecated. Use `networking_type` instead. |
| `enablePrivatelyUsedPublicIps` | boolean | Optional. When enabled, IPs from public (non-RFC1918) ranges can be used for `IPAllocationPolicy.cluster_ipv4_cidr_block` and `IPAllocationPolicy.service_ipv4_cidr_block`. |
| `networkingConfig` | NetworkingConfig | Optional. Configuration for the network connections configuration in the environment. |
| `networkingType` | string enum | Optional. Networking type for the environment, either private or public. Values: `NETWORKING_TYPE_UNSPECIFIED`, `PRIVATE`, `PUBLIC`. |
| `privateClusterConfig` | PrivateClusterConfig | Optional. Configuration for the private GKE cluster for a Private IP Cloud Composer environment. |
| `webServerIpv4CidrBlock` | string | Optional. The CIDR block from which IP range for web server will be reserved. Needs to be disjoint from `private_cluster_config.master_ipv4_cidr_block` and `cloud_sql_ipv4_cidr_block`. This field is supported for Cloud Composer environments in versions composer-1.\*.\*-airflow-\*.\*.\*. |
| `webServerIpv4ReservedRange` | string | Output only. The IP range reserved for the tenant project's App Engine VMs. This field is supported for Cloud Composer environments in versions composer-1.\*.\*-airflow-\*.\*.\*. |

### `RecoveryConfig` fields

| Field | Type | Description |
|---|---|---|
| `scheduledSnapshotsConfig` | ScheduledSnapshotsConfig | Optional. The configuration for scheduled snapshot creation mechanism. |

### `SaveSnapshotRequest` fields

| Field | Type | Description |
|---|---|---|
| `snapshotLocation` | string | Location in a Cloud Storage where the snapshot is going to be stored, e.g.: "gs://my-bucket/snapshots". |

### `SaveSnapshotResponse` fields

| Field | Type | Description |
|---|---|---|
| `snapshotPath` | string | The fully-resolved Cloud Storage path of the created snapshot, e.g.: "gs://my-bucket/snapshots/project_location_environment_timestamp". This field is populated only if the snapshot creation was successful. |

### `ScheduledHibernationConfig` fields

| Field | Type | Description |
|---|---|---|
| `enabled` | boolean | Optional. Whether hibernating and resuming the environment on a schedule is enabled. |
| `hibernationSchedules` | `array<string>` | Optional. The cron expressions representing the times when the environment will automatically hibernate, entering the HIBERNATED state. |
| `resumptionSchedules` | `array<string>` | Optional. The cron expressions representing the times when the environment will automatically resume, entering the RUNNING state. |
| `timeZone` | string | Optional. Time zone that sets the context to interpret the schedule expressions. Expected format is "UTC+05", "UTC-03", etc. |

### `ScheduledSnapshotsConfig` fields

| Field | Type | Description |
|---|---|---|
| `enabled` | boolean | Optional. Whether scheduled snapshots creation is enabled. |
| `snapshotCreationSchedule` | string | Optional. The cron expression representing the time when snapshots creation mechanism runs. This field is subject to additional validation around frequency of execution. |
| `snapshotLocation` | string | Optional. The Cloud Storage location for storing automatically created snapshots. |
| `timeZone` | string | Optional. Time zone that sets the context to interpret snapshot_creation_schedule. |

### `SchedulerResource` fields

| Field | Type | Description |
|---|---|---|
| `count` | integer (int32) | Optional. The number of schedulers. |
| `cpu` | number (float) | Optional. CPU request and limit for a single Airflow scheduler replica. |
| `memoryGb` | number (float) | Optional. Memory (GB) request and limit for a single Airflow scheduler replica. |
| `storageGb` | number (float) | Optional. Storage (GB) request and limit for a single Airflow scheduler replica. |

### `SoftwareConfig` fields

| Field | Type | Description |
|---|---|---|
| `airflowConfigOverrides` | `map<string, string>` | Optional. Apache Airflow configuration properties to override. Property keys contain the section and property names, separated by a hyphen, for example "core-dags_are_paused_at_creation". Section names must not contain hyphens ("-"), opening square brackets ("\["), or closing square brackets ("\]"). The property name must not be empty and must not contain an equals sign ("=") or semicolon (";"). Section and property names must not contain a period ("."). Apache Airflow configuration property names must be written in snake_case (https://en.wikipedia.org/wiki/Snake_case). Property values can contain any character, and can be written in any lower/upper case format. Certain Apache Airflow configuration property values are blocked, and cannot be overridden. |
| `airflowRbacConfig` | AirflowRbacConfig | Optional. The Airflow Role-Based Access Control (RBAC) configuration. |
| `auditLogsReplicationMode` | string enum | Optional. The selected mode of audit logs replication. This field is supported for Cloud Composer environments in versions composer-3-airflow-\*.\*.\*-build.\* and newer. Values: `AUDIT_LOGS_REPLICATION_MODE_UNSPECIFIED`, `AUDIT_LOGS_REPLICATION_DISABLED`, `AUDIT_LOGS_REPLICATION_ENABLED`. |
| `cloudDataLineageIntegration` | CloudDataLineageIntegration | Optional. The configuration for Cloud Data Lineage integration. |
| `envVariables` | `map<string, string>` | Optional. Additional environment variables to provide to the Apache Airflow scheduler, worker, and webserver processes. Environment variable names must match the regular expression `[a-zA-Z_][a-zA-Z0-9_]*` (restored from the source proto; see Notes). They cannot specify Apache Airflow software configuration overrides (they cannot match the regular expression `AIRFLOW__[A-Z0-9_]+__[A-Z0-9_]+`), and they cannot match any of the following reserved names: \* `AIRFLOW_HOME` \* `C_FORCE_ROOT` \* `CONTAINER_NAME` \* `DAGS_FOLDER` \* `GCP_PROJECT` \* `GCS_BUCKET` \* `GKE_CLUSTER_NAME` \* `SQL_DATABASE` \* `SQL_INSTANCE` \* `SQL_PASSWORD` \* `SQL_PROJECT` \* `SQL_REGION` \* `SQL_USER` |
| `imageVersion` | string | Optional. The version of the software running in the environment. This encapsulates both the version of Cloud Composer functionality and the version of Apache Airflow. It must match the regular expression `composer-([0-9]+(\.[0-9]+\.[0-9]+(-preview\.[0-9]+)?)?\|latest)-airflow-([0-9]+(\.[0-9]+(\.[0-9]+)?)?)`. When used as input, the server also checks if the provided version is supported and denies the request for an unsupported version. The Cloud Composer portion of the image version is a full semantic version (https://semver.org), or an alias in the form of major version number or `latest`. When an alias is provided, the server replaces it with the current Cloud Composer version that satisfies the alias. The Apache Airflow portion of the image version is a full semantic version that points to one of the supported Apache Airflow versions, or an alias in the form of only major or major.minor versions specified. When an alias is provided, the server replaces it with the latest Apache Airflow version that satisfies the alias and is supported in the given Cloud Composer version. In all cases, the resolved image version is stored in the same field. See also version list and versioning overview. |
| `imageVersionRollbackTargets` | `array<ImageVersionRollbackTarget>` | Output only. The list of image versions the environment can be rolled back to, sorted by last_active_time in descending order (most recent first). This field is supported for Cloud Composer environments in versions composer-3-airflow-\*.\*.\*-build.\* and newer. |
| `pypiPackages` | `map<string, string>` | Optional. Custom Python Package Index (PyPI) packages to be installed in the environment. Keys refer to the lowercase package name such as "numpy" and values are the lowercase extras and version specifier such as "==1.12.0", "\[devel,gcp_api\]", or "\[devel\]>=1.8.2, <1.9.2". To specify a package without pinning it to a version specifier, use the empty string as the value. |
| `pythonVersion` | string | Optional. The major version of Python used to run the Apache Airflow scheduler, worker, and webserver processes. Can be set to '2' or '3'. If not specified, the default is '3'. Cannot be updated. This field is only supported for Cloud Composer environments in versions composer-1.\*.\*-airflow-\*.\*.\*. Environments in newer versions always use Python major version 3. |
| `schedulerCount` | integer (int32) | Optional. The number of schedulers for Airflow. This field is supported for Cloud Composer environments in versions composer-1.\*.\*-airflow-2.\*.\*. |
| `webServerPluginsMode` | string enum | Optional. Whether or not the web server uses custom plugins. If unspecified, the field defaults to `PLUGINS_ENABLED`. This field is supported for Cloud Composer environments in versions composer-3-airflow-\*.\*.\*-build.\* and newer. Values: `WEB_SERVER_PLUGINS_MODE_UNSPECIFIED`, `PLUGINS_DISABLED`, `PLUGINS_ENABLED`. |

### `Status` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

### `StopAirflowCommandRequest` fields

| Field | Type | Description |
|---|---|---|
| `executionId` | string | The unique ID of the command execution. |
| `force` | boolean | If true, the execution is terminated forcefully (SIGKILL). If false, the execution is stopped gracefully, giving it time for cleanup. |
| `pod` | string | The name of the pod where the command is executed. |
| `podNamespace` | string | The namespace of the pod where the command is executed. |

### `StopAirflowCommandResponse` fields

| Field | Type | Description |
|---|---|---|
| `isDone` | boolean | Whether the execution is still running. |
| `output` | `array<string>` | Output message from stopping execution request. |

### `StorageConfig` fields

| Field | Type | Description |
|---|---|---|
| `bucket` | string | Optional. The name of the Cloud Storage bucket used by the environment. No `gs://` prefix. |

### `TaskLogsRetentionConfig` fields

| Field | Type | Description |
|---|---|---|
| `storageMode` | string enum | Optional. The mode of storage for Airflow workers task logs. Values: `TASK_LOGS_STORAGE_MODE_UNSPECIFIED`, `CLOUD_LOGGING_AND_CLOUD_STORAGE`, `CLOUD_LOGGING_ONLY`. |

### `TrafficRoutingConfig` fields

| Field | Type | Description |
|---|---|---|
| `cloudRunFunctionsRouting` | string enum | Optional. Controls how network traffic to Cloud Run functions is routed. Values: `ROUTING_MODE_UNSPECIFIED`, `DIRECT`, `VIA_NETWORK_ATTACHMENT`. |

### `TriggererResource` fields

| Field | Type | Description |
|---|---|---|
| `count` | integer (int32) | Optional. The number of triggerers. |
| `cpu` | number (float) | Optional. CPU request and limit for a single Airflow triggerer replica. |
| `memoryGb` | number (float) | Optional. Memory (GB) request and limit for a single Airflow triggerer replica. |

### `UserWorkloadsConfigMap` fields

| Field | Type | Description |
|---|---|---|
| `data` | `map<string, string>` | Optional. The "data" field of Kubernetes ConfigMap, organized in key-value pairs. For details see: https://kubernetes.io/docs/concepts/configuration/configmap/ Example: { "example_key": "example_value", "another_key": "another_value" } |
| `name` | string | Identifier. The resource name of the ConfigMap, in the form: "projects/{projectId}/locations/{locationId}/environments/{environmentId}/userWorkloadsConfigMaps/{userWorkloadsConfigMapId}" |

### `UserWorkloadsSecret` fields

| Field | Type | Description |
|---|---|---|
| `data` | `map<string, string>` | Optional. The "data" field of Kubernetes Secret, organized in key-value pairs, which can contain sensitive values such as a password, a token, or a key. The values for all keys have to be base64-encoded strings. For details see: https://kubernetes.io/docs/concepts/configuration/secret/ Example: { "example": "ZXhhbXBsZV92YWx1ZQ==", "another-example": "YW5vdGhlcl9leGFtcGxlX3ZhbHVl" } |
| `name` | string | Identifier. The resource name of the Secret, in the form: "projects/{projectId}/locations/{locationId}/environments/{environmentId}/userWorkloadsSecrets/{userWorkloadsSecretId}" |

### `UserWorkloadsSecret` (v1beta1) fields

| Field | Type | Description |
|---|---|---|
| `data` | `map<string, string>` | Optional. The "data" field of Kubernetes Secret, organized in key-value pairs, which can contain sensitive values such as a password, a token, or a key. The values for all keys have to be base64-encoded strings. For details see: https://kubernetes.io/docs/concepts/configuration/secret/ Example: { "example": "ZXhhbXBsZV92YWx1ZQ==", "another-example": "YW5vdGhlcl9leGFtcGxlX3ZhbHVl" } |
| `name` | string | Identifier. The resource name of the Secret, in the form: "projects/{projectId}/locations/{locationId}/environments/{environmentId}/userWorkloadsSecrets/{userWorkloadsSecretId}" |
| `type` | string | Optional. The "type" field of Kubernetes Secret. For details see: https://kubernetes.io/docs/concepts/configuration/secret/#secret-types |

### `WebServerConfig` fields

| Field | Type | Description |
|---|---|---|
| `machineType` | string | Optional. Machine type on which Airflow web server is running. It has to be one of: composer-n1-webserver-2, composer-n1-webserver-4 or composer-n1-webserver-8. If not specified, composer-n1-webserver-2 will be used. Value custom is returned only in response, if Airflow web server parameters were manually changed to a non-standard values. |

### `WebServerNetworkAccessControl` fields

| Field | Type | Description |
|---|---|---|
| `allowedIpRanges` | `array<AllowedIpRange>` | A collection of allowed IP ranges with descriptions. |

### `WebServerResource` fields

| Field | Type | Description |
|---|---|---|
| `cpu` | number (float) | Optional. CPU request and limit for Airflow web server. |
| `memoryGb` | number (float) | Optional. Memory (GB) request and limit for Airflow web server. |
| `storageGb` | number (float) | Optional. Storage (GB) request and limit for Airflow web server. |

### `WorkerResource` fields

| Field | Type | Description |
|---|---|---|
| `cpu` | number (float) | Optional. CPU request and limit for a single Airflow worker replica. |
| `maxCount` | integer (int32) | Optional. Maximum number of workers for autoscaling. |
| `memoryGb` | number (float) | Optional. Memory (GB) request and limit for a single Airflow worker replica. |
| `minCount` | integer (int32) | Optional. Minimum number of workers for autoscaling. |
| `storageGb` | number (float) | Optional. Storage (GB) request and limit for a single Airflow worker replica. |

### `WorkloadsConfig` fields

| Field | Type | Description |
|---|---|---|
| `dagProcessor` | DagProcessorResource | Optional. Resources used by Airflow DAG processors. This field is supported for Cloud Composer environments in versions composer-3-airflow-\*.\*.\*-build.\* and newer. |
| `scheduler` | SchedulerResource | Optional. Resources used by Airflow schedulers. |
| `triggerer` | TriggererResource | Optional. Resources used by Airflow triggerers. |
| `webServer` | WebServerResource | Optional. Resources used by Airflow web server. |
| `worker` | WorkerResource | Optional. Resources used by Airflow workers. |

## Notes

- Generated from the Discovery document(s) v1, v1beta1 of `composer` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/composer.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261129) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/composer.v1.json, v1beta1 (revision 20261129) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/composer.v1beta1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Lifecycle (Managed Airflow (Legacy Gen 1) environments and Managed Airflow (Gen 2) 2.0.x environments only, not the whole service): the Managed Service for Apache Airflow documentation says "On September 15, 2026 , all Managed Airflow (Legacy Gen 1) environments will reach their planned end of life, and you won't be able to use them." and "On September 15, 2026 , versions 2.0.x of Managed Airflow (Gen 2) will reach their planned end of life, and you won't be able to use them. Versions 2.1.x and later aren't affected by this change." (https://docs.cloud.google.com/composer/docs/composer-versioning-overview (retrieved 2026-11-28); the page still uses the future tense after that date, and no later statement was found). Managed Airflow (Gen 3) and Managed Airflow (Gen 2) 2.1.x and later are not affected; the successor is Managed Airflow (Gen 3) (formerly Cloud Composer 3), or a later Managed Airflow (Gen 2) version.
- Corrected from the source proto: the label key regular expression of `Environment.labels` lost its bracket expressions in the Discovery document (shown as `\p{Ll}\p{Lo}{0,62}`); the v1 proto comment reads "Keys must conform to regexp: `[\p{Ll}\p{Lo}][\p{Ll}\p{Lo}\p{N}_-]{0,62}`" (backticks added) (`google/cloud/orchestration/airflow/service/v1/environments.proto`, https://github.com/googleapis/googleapis/blob/97f6460c3558c1435d7fd001a9251f8df058ae2f/google/cloud/orchestration/airflow/service/v1/environments.proto, commit `97f6460`, retrieved 2026-11-28; the v1beta1 Discovery document has the same text, and the v1beta1 proto was not checked).
- Corrected from the source proto: the environment variable name regular expression of `SoftwareConfig.envVariables` lost its bracket expressions in the Discovery document (shown as `a-zA-Z_*`); the v1 proto comment reads "Environment variable names must match the regular expression `[a-zA-Z_][a-zA-Z0-9_]*`." (`google/cloud/orchestration/airflow/service/v1/environments.proto`, https://github.com/googleapis/googleapis/blob/97f6460c3558c1435d7fd001a9251f8df058ae2f/google/cloud/orchestration/airflow/service/v1/environments.proto, commit `97f6460`, retrieved 2026-11-28; the v1beta1 Discovery document has the same text, and the v1beta1 proto was not checked).
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- Descriptions not marked as corrected are verbatim from Discovery, which drops angle-bracket placeholders of the source comments (on this page: `EnvironmentConfig.dagGcsPrefix`): a format such as `projects//locations/global` stands for `projects/{project}/locations/global` (likewise `"@.iam.gserviceaccount.com"` lost the account ID before `@`, and a name format ending in a collection such as `projects/*/locations/*/registrations/` lost its last ID), and an expression such as `... && in labels` lost its left operand (for example `'label_value' in labels`). Check the method or field in the product's REST reference before relying on such a format.
- Deprecated: `DataRetentionConfig.airflowDatabaseRetentionDays` (v1beta1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Source: https://composer.googleapis.com/$discovery/rest?version=v1, https://composer.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
