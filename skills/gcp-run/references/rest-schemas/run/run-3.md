---
source:
  - https://run.googleapis.com/$discovery/rest?version=v2
  - https://run.googleapis.com/$discovery/rest?version=v1
---

# Cloud Run Admin API message schemas (run) (part 3/3)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/run/`.

### `ServiceSpec`

- ServiceSpec holds the desired state of the Route (from the client), which is used to manipulate the underlying Route and Configuration(s).
- Version: v1

### `ServiceStatus`

- The current state of the Service. Output only.
- Version: v1

### `SetIamPolicyRequest`

- Request message for `SetIamPolicy` method.
- Version: v1

### `StartInstanceRequest`

- Request message for starting a stopped Instance.
- Version: v1

### `Status`

- Status is a return value for calls that don't return other objects.
- Version: v1

### `StatusCause`

- StatusCause provides more information about an api.Status failure, including cases when multiple errors are encountered.
- Version: v1

### `StatusDetails`

- StatusDetails is a set of additional properties that MAY be set by the server to provide additional information about a response. The Reason field of a Status object defines what attributes will be set. Clients must ignore fields that do not match the defined type of each attribute, and should assume that any attribute may be empty, invalid, or under defined.
- Version: v1

### `StopInstanceRequest`

- Request message for stopping a running Instance.
- Version: v1

### `TCPSocketAction`

- TCPSocketAction describes an action based on opening a socket
- Version: v1

### `Task`

- Task represents a single run of a container to completion.
- Version: v1

### `TaskAttemptResult`

- Result of a task attempt.
- Version: v1

### `TaskSpec`

- TaskSpec is a description of a task.
- Version: v1

### `TaskStatus`

- TaskStatus represents the status of a task.
- Version: v1

### `TaskTemplateSpec`

- TaskTemplateSpec describes the data a task should have when created from a template.
- Version: v1

### `TestIamPermissionsRequest`

- Request message for `TestIamPermissions` method.
- Version: v1

### `TestIamPermissionsResponse`

- Response message for `TestIamPermissions` method.
- Version: v1

### `TrafficTarget`

- TrafficTarget holds a single entry of the routing table for a Route.
- Version: v1

### `UtilStatusProto`

- Wire-format for a Status object
- Version: v2

### `Volume`

- Volume represents a named volume in a container.
- Version: v1

### `VolumeMount`

- VolumeMount describes a mounting of a Volume within a container.
- Version: v1

### `WorkerPool`

- WorkerPool acts as a top-level container that manages a set instance splits among a set of Revisions and a template for creating new Revisions.
- Version: v1

### `WorkerPoolSpec`

- WorkerPoolSpec holds the desired state of the WorkerPool's template and instance splits.
- Version: v1

### `WorkerPoolStatus`

- The current state of the WorkerPool. Output only.
- Version: v1

### Shape of `ServiceSpec`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "template": "RevisionTemplate",
  "traffic": "array<TrafficTarget>"
}
```

### Example `ServiceSpec` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "template": {},
  "traffic": []
}
```

## Options / Props

### `ServiceSpec` fields

| Field | Type | Description |
|---|---|---|
| `template` | RevisionTemplate | Holds the latest specification for the Revision to be stamped out. |
| `traffic` | `array<TrafficTarget>` | Specifies how to distribute traffic over a collection of Knative Revisions and Configurations to the Service's main URL. |

### `ServiceStatus` fields

| Field | Type | Description |
|---|---|---|
| `address` | Addressable | Similar to url, information on where the service is available on HTTP. |
| `conditions` | `array<GoogleCloudRunV1Condition>` | Conditions communicate information about ongoing/complete reconciliation processes that bring the `spec` inline with the observed state of the world. Service-specific conditions include: \* `ConfigurationsReady`: `True` when the underlying Configuration is ready. \* `RoutesReady`: `True` when the underlying Route is ready. \* `Ready`: `True` when all underlying resources are ready. |
| `latestCreatedRevisionName` | string | Name of the last revision that was created from this Service's Configuration. It might not be ready yet, for that use LatestReadyRevisionName. |
| `latestReadyRevisionName` | string | Name of the latest Revision from this Service's Configuration that has had its `Ready` condition become `True`. |
| `observedGeneration` | integer (int32) | Returns the generation last seen by the system. Clients polling for completed reconciliation should poll until observedGeneration = metadata.generation and the Ready condition's status is True or False. |
| `traffic` | `array<TrafficTarget>` | Holds the configured traffic distribution. These entries will always contain RevisionName references. When ConfigurationName appears in the spec, this will hold the LatestReadyRevisionName that we last observed. |
| `url` | string | URL that will distribute traffic over the provided traffic targets. It generally has the form `https://{route-hash}-{project-hash}-{cluster-level-suffix}.a.run.app` |

### `SetIamPolicyRequest` fields

| Field | Type | Description |
|---|---|---|
| `policy` | Policy | REQUIRED: The complete policy to be applied to the `resource`. The size of the policy is limited to a few 10s of KB. An empty policy is a valid policy but certain Google Cloud services (such as Projects) might reject them. |
| `updateMask` | string (google-fieldmask) | OPTIONAL: A FieldMask specifying which fields of the policy to modify. Only the fields in the mask will be modified. If no mask is provided, the following default mask is used: `paths: "bindings, etag"` |

### `StartInstanceRequest` fields

| Field | Type | Description |
|---|---|---|
| `dryRun` | string | Optional. Indicates that the server should validate the request and populate default values without persisting the request. Supported values: `all` |

### `Status` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | Suggested HTTP return code for this status, 0 if not set. |
| `details` | StatusDetails | Extended data associated with the reason. Each reason may define its own extended details. This field is optional and the data returned is not guaranteed to conform to any schema except that defined by the reason type. |
| `message` | string | A human-readable description of the status of this operation. |
| `metadata` | ListMeta | Standard list metadata. |
| `reason` | string | A machine-readable description of why this operation is in the "Failure" status. If this value is empty there is no information available. A Reason clarifies an HTTP status code but does not override it. |
| `status` | string | Status of the operation. One of: "Success" or "Failure". |

### `StatusCause` fields

| Field | Type | Description |
|---|---|---|
| `field` | string | The field of the resource that has caused this error, as named by its JSON serialization. May include dot and postfix notation for nested attributes. Arrays are zero-indexed. Fields may appear more than once in an array of causes due to fields having multiple errors. Examples: "name" - the field "name" on the current resource "items\[0\].name" - the field "name" on the first array entry in "items" |
| `message` | string | A human-readable description of the cause of the error. This field may be presented as-is to a reader. |
| `reason` | string | A machine-readable description of the cause of the error. If this value is empty there is no information available. |

### `StatusDetails` fields

| Field | Type | Description |
|---|---|---|
| `causes` | `array<StatusCause>` | The Causes array includes more details associated with the StatusReason failure. Not all StatusReasons may provide detailed causes. |
| `group` | string | The group attribute of the resource associated with the status StatusReason. |
| `kind` | string | The kind attribute of the resource associated with the status StatusReason. On some operations may differ from the requested resource Kind. |
| `name` | string | The name attribute of the resource associated with the status StatusReason (when there is a single name which can be described). |
| `retryAfterSeconds` | integer (int32) | If specified, the time in seconds before the operation should be retried. Some errors may indicate the client must take an alternate action - for those errors this field may indicate how long to wait before taking the alternate action. |
| `uid` | string | UID of the resource. (when there is a single resource which can be described). |

### `StopInstanceRequest` fields

| Field | Type | Description |
|---|---|---|
| `dryRun` | string | Optional. Indicates that the server should validate the request and populate default values without persisting the request. Supported values: `all` |

### `TCPSocketAction` fields

| Field | Type | Description |
|---|---|---|
| `host` | string | Not supported by Cloud Run. |
| `port` | integer (int32) | Port number to access on the container. Number must be in the range 1 to 65535. |

### `Task` fields

| Field | Type | Description |
|---|---|---|
| `apiVersion` | string | Optional. APIVersion defines the versioned schema of this representation of an object. Servers should convert recognized schemas to the latest internal value, and may reject unrecognized values. |
| `kind` | string | Optional. Kind is a string value representing the REST resource this object represents. Servers may infer this from the endpoint the client submits requests to. Cannot be updated. In CamelCase. |
| `metadata` | ObjectMeta | Optional. Standard object's metadata. |
| `spec` | TaskSpec | Optional. Specification of the desired behavior of a task. |
| `status` | TaskStatus | Output only. Current status of a task. |

### `TaskAttemptResult` fields

| Field | Type | Description |
|---|---|---|
| `exitCode` | integer (int32) | Optional. The exit code of this attempt. This may be unset if the container was unable to exit cleanly with a code due to some other failure. See status field for possible failure details. At most one of exit_code or term_signal will be set. |
| `status` | GoogleRpcStatus | Optional. The status of this attempt. If the status code is OK, then the attempt succeeded. |
| `termSignal` | integer (int32) | Optional. Termination signal of the container. This is set to non-zero if the container is terminated by the system. At most one of exit_code or term_signal will be set. |

### `TaskSpec` fields

| Field | Type | Description |
|---|---|---|
| `containers` | `array<Container>` | Optional. List of containers belonging to the task. We disallow a number of fields on this Container. |
| `maxRetries` | integer (int32) | Optional. Number of retries allowed per task, before marking this job failed. Defaults to 3. |
| `nodeSelector` | `map<string, string>` | Optional. The Node Selector configuration. Map of selector key to a value which matches a node. |
| `sandboxes` | SandboxConfiguration | Optional. Sandbox configuration that can be launched through the `sandbox` CLI. |
| `serviceAccountName` | string | Optional. Email address of the IAM service account associated with the task of a job execution. The service account represents the identity of the running task, and determines what permissions the task has. If not provided, the task will use the project's default service account. |
| `timeoutSeconds` | string (int64) | Optional. Duration in seconds the task may be active before the system will actively try to mark it failed and kill associated containers. This applies per attempt of a task, meaning each retry can run for the full timeout. Defaults to 600 seconds. |
| `volumes` | `array<Volume>` | Optional. List of volumes that can be mounted by containers belonging to the task. |

### `TaskStatus` fields

| Field | Type | Description |
|---|---|---|
| `completionTime` | string (google-datetime) | Optional. Represents time when the task was completed. It is not guaranteed to be set in happens-before order across separate operations. It is represented in RFC3339 form and is in UTC. |
| `conditions` | `array<GoogleCloudRunV1Condition>` | Optional. Conditions communicate information about ongoing/complete reconciliation processes that bring the "spec" inline with the observed state of the world. Task-specific conditions include: \* `Started`: `True` when the task has started to execute. \* `Completed`: `True` when the task has succeeded. `False` when the task has failed. |
| `index` | integer (int32) | Required. Index of the task, unique per execution, and beginning at 0. |
| `lastAttemptResult` | TaskAttemptResult | Optional. Result of the last attempt of this task. |
| `logUri` | string | Optional. URI where logs for this task can be found in Cloud Console. |
| `observedGeneration` | integer (int32) | Optional. The 'generation' of the task that was last processed by the controller. |
| `retried` | integer (int32) | Optional. The number of times this task was retried. Instances are retried when they fail up to the maxRetries limit. |
| `startTime` | string (google-datetime) | Optional. Represents time when the task started to run. It is not guaranteed to be set in happens-before order across separate operations. It is represented in RFC3339 form and is in UTC. |

### `TaskTemplateSpec` fields

| Field | Type | Description |
|---|---|---|
| `spec` | TaskSpec | Optional. Specification of the desired behavior of the task. |

### `TestIamPermissionsRequest` fields

| Field | Type | Description |
|---|---|---|
| `permissions` | `array<string>` | The set of permissions to check for the `resource`. Permissions with wildcards (such as `*` or `storage.*`) are not allowed. For more information see IAM Overview (https://cloud.google.com/iam/docs/overview#permissions). |

### `TestIamPermissionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `permissions` | `array<string>` | A subset of `TestIamPermissionsRequest.permissions` that the caller is allowed (request type name corrected; see Notes). |

### `TrafficTarget` fields

| Field | Type | Description |
|---|---|---|
| `configurationName` | string | \[Deprecated\] Not supported in Cloud Run. It must be empty. |
| `latestRevision` | boolean | Uses the "status.latestReadyRevisionName" of the Service to determine the traffic target. When it changes, traffic will automatically migrate from the prior "latest ready" revision to the new one. This field must be false if RevisionName is set. This field defaults to true otherwise. If the field is set to true on Status, this means that the Revision was resolved from the Service's latest ready revision. |
| `percent` | integer (int32) | Percent specifies percent of the traffic to this Revision or Configuration. This defaults to zero if unspecified. |
| `revisionName` | string | Points this traffic target to a specific Revision. This field is mutually exclusive with latest_revision. |
| `tag` | string | Tag is used to expose a dedicated url for referencing this target exclusively. |
| `url` | string | Output only. URL displays the URL for accessing tagged traffic targets. URL is displayed in status, and is disallowed on spec. URL must contain a scheme (e.g. https://) and a hostname, but may not contain anything else (e.g. basic auth, url path, etc.) |

### `UtilStatusProto` fields

| Field | Type | Description |
|---|---|---|
| `canonicalCode` | integer (int32) | copybara:strip_begin((internal link)) copybara:strip_end_and_replace optional int32 canonical_code = 6; |
| `code` | integer (int32) | Numeric code drawn from the space specified below. Often, this is the canonical error space, and code is drawn from (internal link) copybara:strip_begin((internal link)) copybara:strip_end_and_replace optional int32 code = 1; |
| `message` | string | Detail message copybara:strip_begin((internal link)) copybara:strip_end_and_replace optional string message = 3; |
| `messageSet` | Proto2BridgeMessageSet | message_set associates an arbitrary proto message with the status. copybara:strip_begin((internal link)) copybara:strip_end_and_replace optional proto2.bridge.MessageSet message_set = 5; |
| `space` | string | copybara:strip_begin((internal link)) Space to which this status belongs copybara:strip_end_and_replace optional string space = 2; // Space to which this status belongs |

### `Volume` fields

| Field | Type | Description |
|---|---|---|
| `configMap` | ConfigMapVolumeSource | Not supported in Cloud Run. |
| `csi` | CSIVolumeSource | Volume specified by the Container Storage Interface driver |
| `emptyDir` | EmptyDirVolumeSource | Ephemeral storage used as a shared volume. |
| `filestore` | FilestoreVolumeSource | Represents a volume backed by a Filestore instance. |
| `name` | string | Volume's name. In Cloud Run Fully Managed, the name 'cloudsql' is reserved. |
| `nfs` | NFSVolumeSource | — |
| `secret` | SecretVolumeSource | The secret's value will be presented as the content of a file whose name is defined in the item path. If no items are defined, the name of the file is the secretName. |

### `VolumeMount` fields

| Field | Type | Description |
|---|---|---|
| `mountPath` | string | Required. Path within the container at which the volume should be mounted. Must not contain ':'. |
| `name` | string | Required. The name of the volume. There must be a corresponding Volume with the same name. |
| `readOnly` | boolean | Sets the mount to be read-only or read-write. Not used by Cloud Run. |
| `subPath` | string | Path within the volume from which the container's volume should be mounted. Defaults to "" (volume's root). This field is currently rejected in Secret volume mounts. |

### `WorkerPool` fields

| Field | Type | Description |
|---|---|---|
| `apiVersion` | string | The API version for this call. It must be "run.googleapis.com/v1". |
| `kind` | string | The kind of resource. It must be "WorkerPool". |
| `metadata` | ObjectMeta | Metadata associated with this WorkerPool, including name, namespace, labels, and annotations. In Cloud Run, annotations with 'run.googleapis.com/' and 'autoscaling.knative.dev' are restricted, and the accepted annotations will be different depending on the resource type. The following Cloud Run-specific annotations are accepted in WorkerPool.metadata.annotations. \* `run.googleapis.com/binary-authorization-breakglass` \* `run.googleapis.com/binary-authorization` \* `run.googleapis.com/client-name` \* `run.googleapis.com/description` |
| `spec` | WorkerPoolSpec | Holds the desired state of the WorkerPool (from the client). |
| `status` | WorkerPoolStatus | Communicates the system-controlled state of the WorkerPool. |

### `WorkerPoolSpec` fields

| Field | Type | Description |
|---|---|---|
| `instanceSplits` | `array<InstanceSplit>` | Specifies how to distribute instances over a collection of Revisions. |
| `template` | RevisionTemplate | Holds the latest specification for the Revision to be stamped out. |

### `WorkerPoolStatus` fields

| Field | Type | Description |
|---|---|---|
| `conditions` | `array<GoogleCloudRunV1Condition>` | Conditions communicate information about ongoing/complete reconciliation processes that bring the `spec` inline with the observed state of the world. \* `Ready`: `True` when all underlying resources are ready. |
| `instanceSplits` | `array<InstanceSplit>` | Holds the configured workload distribution. These entries will always contain RevisionName references. When ConfigurationName appears in the spec, this will hold the LatestReadyRevisionName that we last observed. |
| `latestCreatedRevisionName` | string | Name of the last revision that was created from this WorkerPool's template. It might not be ready yet, for that use LatestReadyRevisionName. |
| `latestReadyRevisionName` | string | Name of the latest Revision from this WorkerPool's template that has had its `Ready` condition become `True`. |
| `observedGeneration` | integer (int32) | Returns the generation last seen by the system. Clients polling for completed reconciliation should poll until observedGeneration = metadata.generation and the Ready condition's status is True or False. |

## Notes

- Generated from the Discovery document(s) v2, v1 of `run` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/run.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v2 (revision 20261031) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/run.v2.json, v1 (revision 20261031) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/run.v1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Corrected from the Discovery document: the `TestIamPermissionsResponse.permissions` description reads "A subset of `TestPermissionsRequest.permissions` that the caller is allowed."; the same text is in the `google.iam.v1` proto, where the request message of `TestIamPermissions` is `TestIamPermissionsRequest` (`google/iam/v1/iam_policy.proto`, https://github.com/googleapis/googleapis/blob/5ce024537af135bb2a0d3228072dd660047956aa/google/iam/v1/iam_policy.proto, commit `5ce0245`, retrieved 2026-11-21).
- Google-internal links in the Discovery descriptions (short links `go/`, `b/`, `cs/`, `google3/` and `yaqs/`, their `http://` forms such as `http://go/...`, and links to Google-internal hosts such as `*.corp.google.com` and `*.googleplex.com`, with or without a scheme) are replaced with `(internal link)`; they are not reachable outside Google.
- Deprecated: `TrafficTarget.configurationName` (v1) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Source: https://run.googleapis.com/$discovery/rest?version=v2, https://run.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
