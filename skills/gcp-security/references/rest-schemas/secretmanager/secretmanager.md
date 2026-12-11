---
source:
  - https://secretmanager.googleapis.com/$discovery/rest?version=v1
  - https://secretmanager.googleapis.com/$discovery/rest?version=v1beta2
  - https://secretmanager.googleapis.com/$discovery/rest?version=v1beta1
---

# Secret Manager API message schemas (secretmanager)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/secretmanager/`.

### `AccessSecretVersionResponse`

- Response message for SecretManagerService.AccessSecretVersion.
- Version: v1 (same fields in v1beta2, v1beta1)

### `AddSecretVersionRequest`

- Request message for SecretManagerService.AddSecretVersion.
- Version: v1 (same fields in v1beta2, v1beta1)

### `AuditConfig`

- Specifies the audit configuration for a service. The configuration determines which permission types are logged, and what identities, if any, are exempted from logging. An AuditConfig must have one or more AuditLogConfigs. If there are AuditConfigs for both `allServices` and a specific service, the union of the two AuditConfigs is used for that service: the log_types specified in each AuditConfig are enabled, and the exempted_members in each AuditLogConfig are exempted. The `Policy` example of this description is shown below with the REST JSON field names. For sampleservice, this policy enables DATA_READ, DATA_WRITE and ADMIN_READ logging. It also exempts `jose@example.com` from DATA_READ logging, and `aliya@example.com` from DATA_WRITE logging.
- Version: v1 (same fields in v1beta2, v1beta1)

Adapted (not in the official docs): the `Policy` example of the Discovery `AuditConfig` description, with the proto field names `audit_configs`, `audit_log_configs`, `log_type` and `exempted_members` written as the REST JSON names `auditConfigs`, `auditLogConfigs`, `logType` and `exemptedMembers` (see Notes).

```json
{
  "auditConfigs": [
    {
      "service": "allServices",
      "auditLogConfigs": [
        {
          "logType": "DATA_READ",
          "exemptedMembers": [
            "user:jose@example.com"
          ]
        },
        {
          "logType": "DATA_WRITE"
        },
        {
          "logType": "ADMIN_READ"
        }
      ]
    },
    {
      "service": "sampleservice.googleapis.com",
      "auditLogConfigs": [
        {
          "logType": "DATA_READ"
        },
        {
          "logType": "DATA_WRITE",
          "exemptedMembers": [
            "user:aliya@example.com"
          ]
        }
      ]
    }
  ]
}
```

### `AuditLogConfig`

- Provides the configuration for logging a type of permissions. Example (two `AuditLogConfig` values, the elements of `auditLogConfigs` in an `AuditConfig`, with REST JSON field names; example corrected, see Notes): `{ "logType": "DATA_READ", "exemptedMembers": [ "user:jose@example.com" ] }` and `{ "logType": "DATA_WRITE" }`. This enables 'DATA_READ' and 'DATA_WRITE' logging, while exempting jose@example.com from DATA_READ logging.
- Version: v1 (same fields in v1beta2, v1beta1)

### `Automatic`

- A replication policy that replicates the Secret payload without any restrictions.
- Version: v1 (same fields in v1beta2)

### `Automatic` (v1beta1)

- A replication policy that replicates the Secret payload without any restrictions.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `AutomaticStatus`

- The replication status of a SecretVersion using automatic replication. Only populated if the parent Secret has an automatic replication policy.
- Version: v1 (same fields in v1beta2)

### `Binding`

- Associates `members`, or principals, with a `role`.
- Version: v1 (same fields in v1beta2, v1beta1)

### `CloudSqlSingleUserCredentials`

- These are the credentials required for Cloud SQL DB for Single user Managed Rotation.
- Version: v1

### `CustomerManagedEncryption`

- Configuration for encrypting secret payloads using customer-managed encryption keys (CMEK).
- Version: v1 (same fields in v1beta2)

### `CustomerManagedEncryptionStatus`

- Describes the status of customer-managed encryption.
- Version: v1 (same fields in v1beta2)

### `DestroySecretVersionRequest`

- Request message for SecretManagerService.DestroySecretVersion.
- Version: v1 (same fields in v1beta2)

### `DestroySecretVersionRequest` (v1beta1)

- Request message for SecretManagerService.DestroySecretVersion.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `DisableSecretVersionRequest`

- Request message for SecretManagerService.DisableSecretVersion.
- Version: v1 (same fields in v1beta2)

### `DisableSecretVersionRequest` (v1beta1)

- Request message for SecretManagerService.DisableSecretVersion.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Empty`

- A generic empty message that you can re-use to avoid defining duplicated empty messages in your APIs. A typical example is to use it as the request or the response type of an API method. For instance: service Foo { rpc Bar(google.protobuf.Empty) returns (google.protobuf.Empty); }
- Version: v1 (same fields in v1beta2, v1beta1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `EnableManagedRotationRequest`

- Request message for SecretManagerService.EnableManagedRotation.
- Version: v1

### `EnableSecretVersionRequest`

- Request message for SecretManagerService.EnableSecretVersion.
- Version: v1 (same fields in v1beta2)

### `EnableSecretVersionRequest` (v1beta1)

- Request message for SecretManagerService.EnableSecretVersion.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Expr`

- Represents a textual expression in the Common Expression Language (CEL) syntax. CEL is a C-like expression language. The syntax and semantics of CEL are documented at https://github.com/google/cel-spec. Example (Comparison): title: "Summary size limit" description: "Determines if a summary is less than 100 chars" expression: "document.summary.size() < 100" Example (Equality): title: "Requestor is owner" description: "Determines if requestor is the document owner" expression: "document.owner == request.auth.claims.email" Example (Logic): title: "Public documents" description: "Determine whether the document should be publicly visible" expression: "document.type != 'private' && document.type != 'internal'" Example (Data Manipulation): title: "Notification string" description: "Create a notification string with a timestamp." expression: "'New message received at ' + string(document.create_time)" The exact variables and functions that may be referenced within an expression are determined by the service that evaluates it. See the service documentation for additional information.
- Version: v1 (same fields in v1beta2, v1beta1)

### `ListLocationsResponse`

- The response message for Locations.ListLocations.
- Version: v1 (same fields in v1beta2, v1beta1)

### `ListSecretVersionsResponse`

- Response message for SecretManagerService.ListSecretVersions.
- Version: v1 (same fields in v1beta2, v1beta1)

### `ListSecretsResponse`

- Response message for SecretManagerService.ListSecrets.
- Version: v1 (same fields in v1beta2, v1beta1)

### `Location`

- A resource that represents a Google Cloud location.
- Version: v1 (same fields in v1beta2, v1beta1)

### `ManagedRotationStatus`

- Represents the status of a managed rotation. This is applicable only to Typed Secrets. It indicates whether the rotation is active and any errors that may have occurred during the asynchronous managed rotation.
- Version: v1

### `Operation`

- This resource represents a long-running operation that is the result of a network API call.
- Version: v1 (same fields in v1beta2, v1beta1)

### `OperationMetadata`

- Represents the metadata of the long-running operation.
- Version: v1 (same fields in v1beta2, v1beta1)

### `Policy`

- An Identity and Access Management (IAM) policy, which specifies access controls for Google Cloud resources. A `Policy` is a collection of `bindings`. A `binding` binds one or more `members`, or principals, to a single `role`. Principals can be user accounts, service accounts, Google groups, and domains (such as G Suite). A `role` is a named list of permissions; each `role` can be an IAM predefined role or a user-created custom role. For some types of Google Cloud resources, a `binding` can also specify a `condition`, which is a logical expression that allows access to a resource only if the expression evaluates to `true`. A condition can add constraints based on attributes of the request, the resource, or both. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). The JSON and YAML examples of this description are shown below. For a description of IAM and its features, see the IAM documentation (https://cloud.google.com/iam/docs/).
- Version: v1 (same fields in v1beta2, v1beta1)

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

### `Progress`

- Represents progress information for operations involving multiple secret versions.
- Version: v1 (same fields in v1beta2, v1beta1)

### `Replica`

- Represents a Replica for this Secret.
- Version: v1 (same fields in v1beta2)

### `Replica` (v1beta1)

- Represents a Replica for this Secret.
- Version: v1beta1

### `ReplicaStatus`

- Describes the status of a user-managed replica for the SecretVersion.
- Version: v1 (same fields in v1beta2)

### `Replication`

- A policy that defines the replication and encryption configuration of data.
- Version: v1 (same fields in v1beta2, v1beta1)

### `ReplicationStatus`

- The replication status of a SecretVersion.
- Version: v1 (same fields in v1beta2)

### `ResourcePolicyMember`

- Output-only policy member strings of a Google Cloud resource's built-in identity.
- Version: v1 (same fields in v1beta2, v1beta1)

### `RotateSecretRequest`

- Request message for SecretManagerService.RotateSecret.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Rotation`

- The rotation time and period for a Secret. At next_rotation_time, Secret Manager will send a Pub/Sub notification to the topics configured on the Secret. Secret.topics must be set to configure rotation.
- Version: v1

### `Rotation` (v1beta2)

- The rotation time and period for a Secret. At next_rotation_time, Secret Manager will send a Pub/Sub notification to the topics configured on the Secret. Secret.topics must be set to configure rotation.
- Version: v1beta2

### `Secret`

- A Secret is a logical secret whose value and versions can be accessed. A Secret is made up of zero or more SecretVersions that represent the secret data.
- Version: v1

### `Secret` (v1beta1)

- A Secret is a logical secret whose value and versions can be accessed. A Secret is made up of zero or more SecretVersions that represent the secret data.
- Version: v1beta1

### `Secret` (v1beta2)

- A Secret is a logical secret whose value and versions can be accessed. A Secret is made up of zero or more SecretVersions that represent the secret data.
- Version: v1beta2

### `SecretPayload`

- A secret payload resource in the Secret Manager API. This contains the sensitive secret payload that is associated with a SecretVersion.
- Version: v1 (same fields in v1beta2)

### `SecretPayload` (v1beta1)

- A secret payload resource in the Secret Manager API. This contains the sensitive secret data that is associated with a SecretVersion.
- Version: v1beta1

### `SecretVersion`

- A secret version resource in the Secret Manager API.
- Version: v1 (same fields in v1beta2)

### `SecretVersion` (v1beta1)

- A secret version resource in the Secret Manager API.
- Version: v1beta1

### `SetIamPolicyRequest`

- Request message for `SetIamPolicy` method.
- Version: v1 (same fields in v1beta2, v1beta1)

### `Status`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v1 (same fields in v1beta2, v1beta1)

### `TestIamPermissionsRequest`

- Request message for `TestIamPermissions` method.
- Version: v1 (same fields in v1beta2, v1beta1)

### `TestIamPermissionsResponse`

- Response message for `TestIamPermissions` method.
- Version: v1 (same fields in v1beta2, v1beta1)

### `Topic`

- A Pub/Sub topic which Secret Manager will publish to when control plane events occur on this secret.
- Version: v1 (same fields in v1beta2)

### `UserManaged`

- A replication policy that replicates the Secret payload into the locations specified in Replication.UserManaged.replicas
- Version: v1 (same fields in v1beta2, v1beta1)

### `UserManagedStatus`

- The replication status of a SecretVersion using user-managed replication. Only populated if the parent Secret has a user-managed replication policy.
- Version: v1 (same fields in v1beta2)

### Shape of `AccessSecretVersionResponse`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "name": "string",
  "payload": "SecretPayload"
}
```

### Example `AccessSecretVersionResponse` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "name": "",
  "payload": {}
}
```

## Options / Props

### `AccessSecretVersionResponse` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | The resource name of the SecretVersion in the format `projects/*/secrets/*/versions/*` or `projects/*/locations/*/secrets/*/versions/*`. |
| `payload` | SecretPayload (definitions by version: [`SecretPayload` (v1, v1beta2)](#secretpayload), [`SecretPayload` (v1beta1)](#secretpayload-v1beta1)) | Secret payload |

### `AddSecretVersionRequest` fields

| Field | Type | Description |
|---|---|---|
| `payload` | SecretPayload (definitions by version: [`SecretPayload` (v1, v1beta2)](#secretpayload), [`SecretPayload` (v1beta1)](#secretpayload-v1beta1)) | Required. The secret payload of the SecretVersion. |

### `AuditConfig` fields

| Field | Type | Description |
|---|---|---|
| `auditLogConfigs` | `array<AuditLogConfig>` | The configuration for logging of each type of permission. |
| `service` | string | Specifies a service that will be enabled for audit logging. For example, `storage.googleapis.com`, `cloudsql.googleapis.com`. `allServices` is a special value that covers all services. |

### `AuditLogConfig` fields

| Field | Type | Description |
|---|---|---|
| `exemptedMembers` | `array<string>` | Specifies the identities that do not cause logging for this type of permission. Follows the same format of Binding.members. |
| `logType` | string enum | The log type that this config enables. Values: `LOG_TYPE_UNSPECIFIED`, `ADMIN_READ`, `DATA_WRITE`, `DATA_READ`. |

### `Automatic` fields

| Field | Type | Description |
|---|---|---|
| `customerManagedEncryption` | CustomerManagedEncryption | Optional. The customer-managed encryption configuration of the Secret. If no configuration is provided, Google-managed default encryption is used. Updates to the Secret encryption configuration only apply to SecretVersions added afterwards. They do not apply retroactively to existing SecretVersions. |

### `AutomaticStatus` fields

| Field | Type | Description |
|---|---|---|
| `customerManagedEncryption` | CustomerManagedEncryptionStatus | Output only. The customer-managed encryption status of the SecretVersion. Only populated if customer-managed encryption is used. |

### `Binding` fields

| Field | Type | Description |
|---|---|---|
| `condition` | Expr | The condition that is associated with this binding. If the condition evaluates to `true`, then this binding applies to the current request. If the condition evaluates to `false`, then this binding does not apply to the current request. However, a different role binding might grant the same role to one or more of the principals in this binding. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |
| `members` | `array<string>` | Specifies the principals requesting access for a Google Cloud resource. `members` can have the following values: \* `allUsers`: A special identifier that represents anyone who is on the internet; with or without a Google account. \* `allAuthenticatedUsers`: A special identifier that represents anyone who is authenticated with a Google account or a service account. Does not include identities that come from external identity providers (IdPs) through identity federation. \* `user:{emailid}`: An email address that represents a specific Google account. For example, `alice@example.com` . \* `serviceAccount:{emailid}`: An email address that represents a Google service account. For example, `my-other-app@appspot.gserviceaccount.com`. \* `serviceAccount:{projectid}.svc.id.goog[{namespace}/{kubernetes-sa}]`: An identifier for a Kubernetes service account (https://cloud.google.com/kubernetes-engine/docs/how-to/kubernetes-service-accounts). For example, `my-project.svc.id.goog[my-namespace/my-kubernetes-sa]`. \* `group:{emailid}`: An email address that represents a Google group. For example, `admins@example.com`. \* `domain:{domain}`: The G Suite domain (primary) that represents all the users of that domain. For example, `google.com` or `example.com`. \* `principal://iam.googleapis.com/locations/global/workforcePools/{pool_id}/subject/{subject_attribute_value}`: A single identity in a workforce identity pool. \* `principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/group/{group_id}`: All workforce identities in a group. \* `principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/attribute.{attribute_name}/{attribute_value}`: All workforce identities with a specific attribute value. \* `principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/*`: All identities in a workforce identity pool. \* `principal://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/subject/{subject_attribute_value}`: A single identity in a workload identity pool. \* `principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/group/{group_id}`: A workload identity pool group. \* `principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/attribute.{attribute_name}/{attribute_value}`: All identities in a workload identity pool with a certain attribute. \* `principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/*`: All identities in a workload identity pool. \* `deleted:user:{emailid}?uid={uniqueid}`: An email address (plus unique identifier) representing a user that has been recently deleted. For example, `alice@example.com?uid=123456789012345678901`. If the user is recovered, this value reverts to `user:{emailid}` and the recovered user retains the role in the binding. \* `deleted:serviceAccount:{emailid}?uid={uniqueid}`: An email address (plus unique identifier) representing a service account that has been recently deleted. For example, `my-other-app@appspot.gserviceaccount.com?uid=123456789012345678901`. If the service account is undeleted, this value reverts to `serviceAccount:{emailid}` and the undeleted service account retains the role in the binding. \* `deleted:group:{emailid}?uid={uniqueid}`: An email address (plus unique identifier) representing a Google group that has been recently deleted. For example, `admins@example.com?uid=123456789012345678901`. If the group is recovered, this value reverts to `group:{emailid}` and the recovered group retains the role in the binding. \* `deleted:principal://iam.googleapis.com/locations/global/workforcePools/{pool_id}/subject/{subject_attribute_value}`: Deleted single identity in a workforce identity pool. For example, `deleted:principal://iam.googleapis.com/locations/global/workforcePools/my-pool-id/subject/my-subject-attribute-value`. |
| `role` | string | Role that is assigned to the list of `members`, or principals. For example, `roles/viewer`, `roles/editor`, or `roles/owner`. For an overview of the IAM roles and permissions, see the IAM documentation (https://cloud.google.com/iam/docs/roles-overview). For a list of the available pre-defined roles, see here (https://cloud.google.com/iam/docs/understanding-roles). |

### `CloudSqlSingleUserCredentials` fields

| Field | Type | Description |
|---|---|---|
| `instanceId` | string | Required. Instance ID of the Cloud SQL instance. |
| `password` | string | Optional. Password of the Cloud SQL instance. If this is not provided, a random password will be generated. |
| `username` | string | Required. Username of the Cloud SQL instance. |

### `CustomerManagedEncryption` fields

| Field | Type | Description |
|---|---|---|
| `kmsKeyName` | string | Required. The resource name of the Cloud KMS CryptoKey used to encrypt secret payloads. For secrets using the UserManaged replication policy type, Cloud KMS CryptoKeys must reside in the same location as the replica location. For secrets using the Automatic replication policy type, Cloud KMS CryptoKeys must reside in `global`. The expected format is `projects/*/locations/*/keyRings/*/cryptoKeys/*`. |

### `CustomerManagedEncryptionStatus` fields

| Field | Type | Description |
|---|---|---|
| `kmsKeyVersionName` | string | Required. The resource name of the Cloud KMS CryptoKeyVersion used to encrypt the secret payload, in the following format: `projects/*/locations/*/keyRings/*/cryptoKeys/*/versions/*`. |

### `DestroySecretVersionRequest` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | Optional. Etag of the SecretVersion. The request succeeds if it matches the etag of the currently stored secret version object. If the etag is omitted, the request succeeds. |

### `DisableSecretVersionRequest` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | Optional. Etag of the SecretVersion. The request succeeds if it matches the etag of the currently stored secret version object. If the etag is omitted, the request succeeds. |

### `EnableManagedRotationRequest` fields

| Field | Type | Description |
|---|---|---|
| `cloudSqlSingleUserCredentials` | CloudSqlSingleUserCredentials | Credentials required for Cloud SQL DB for Single user Managed Rotation. |

### `EnableSecretVersionRequest` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | Optional. Etag of the SecretVersion. The request succeeds if it matches the etag of the currently stored secret version object. If the etag is omitted, the request succeeds. |

### `Expr` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Optional. Description of the expression. This is a longer text which describes the expression, e.g. when hovered over it in a UI. |
| `expression` | string | Textual representation of an expression in Common Expression Language syntax. |
| `location` | string | Optional. String indicating the location of the expression for error reporting, e.g. a file name and a position in the file. |
| `title` | string | Optional. Title for the expression, i.e. a short string describing its purpose. This can be used e.g. in UIs which allow to enter the expression. |

### `ListLocationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `locations` | `array<Location>` | A list of locations that matches the specified filter in the request. |
| `nextPageToken` | string | The standard List next-page token. |

### `ListSecretVersionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token to retrieve the next page of results. Pass this value in ListSecretVersionsRequest.page_token to retrieve the next page. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `totalSize` | integer (int32) | The total number of SecretVersions but 0 when the ListSecretsRequest.filter field is set. |
| `versions` | `array<SecretVersion>` (definitions by version: [`SecretVersion` (v1, v1beta2)](#secretversion), [`SecretVersion` (v1beta1)](#secretversion-v1beta1)) | The list of SecretVersions sorted in reverse by create_time (newest first). |

### `ListSecretsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token to retrieve the next page of results. Pass this value in ListSecretsRequest.page_token to retrieve the next page. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `secrets` | `array<Secret>` (definitions by version: [`Secret` (v1)](#secret), [`Secret` (v1beta2)](#secret-v1beta2), [`Secret` (v1beta1)](#secret-v1beta1)) | The list of Secrets sorted in reverse by create_time (newest first). |
| `totalSize` | integer (int32) | The total number of Secrets but 0 when the ListSecretsRequest.filter field is set. |

### `Location` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | The friendly name for this location, typically a nearby city name. For example, "Tokyo". |
| `labels` | `map<string, string>` | Cross-service attributes for the location. For example {"cloud.googleapis.com/region": "us-east1"} |
| `locationId` | string | The canonical id for this location. For example: `"us-east1"`. |
| `metadata` | `map<string, any>` | Service-specific metadata. For example the available capacity at the given location. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | Resource name for the location, which may vary between implementations. For example: `"projects/example-project/locations/us-east1"` |

### `ManagedRotationStatus` fields

| Field | Type | Description |
|---|---|---|
| `error` | Status | Output only. Displays customer-facing issues that occurred during an asynchronous managed rotation. For example, if there are some permission errors. |
| `state` | string enum | Output only. Indicates whether the Managed Rotation is active or not. Values: `STATE_UNSPECIFIED`, `ACTIVE`, `INACTIVE`. |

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
| `apiVersion` | string | Output only. API version used to start the operation. |
| `createTime` | string (google-datetime) | Output only. Time the operation was created. |
| `endTime` | string (google-datetime) | Output only. Time the operation finished running. |
| `progress` | Progress | Output only. Represents the progress of the operation. This field is populated for operations that involve processing multiple secret versions. |
| `requestedCancellation` | boolean | Output only. Identifies whether the user has requested cancellation of the operation. Operations that have been cancelled successfully have google.longrunning.Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`. |
| `statusMessage` | string | Output only. Human-readable status of the operation, if any. |
| `target` | string | Output only. Server-defined resource path for the target of the operation. |
| `verb` | string | Output only. Name of the verb executed by the operation. |

### `Policy` fields

| Field | Type | Description |
|---|---|---|
| `auditConfigs` | `array<AuditConfig>` | Specifies cloud audit logging configuration for this policy. |
| `bindings` | `array<Binding>` | Associates a list of `members`, or principals, with a `role`. Optionally, may specify a `condition` that determines how and when the `bindings` are applied. Each of the `bindings` must contain at least one principal. The `bindings` in a `Policy` can refer to up to 1,500 principals; up to 250 of these principals can be Google groups. Each occurrence of a principal counts towards these limits. For example, if the `bindings` grant 50 different roles to `user:alice@example.com`, and not to any other principal, then you can add another 1,450 principals to the `bindings` in the `Policy`. |
| `etag` | string (byte) | `etag` is used for optimistic concurrency control as a way to help prevent simultaneous updates of a policy from overwriting each other. It is strongly suggested that systems make use of the `etag` in the read-modify-write cycle to perform policy updates in order to avoid race conditions: An `etag` is returned in the response to `getIamPolicy`, and systems are expected to put that etag in the request to `setIamPolicy` to ensure that their change will be applied to the same version of the policy. \*\*Important:\*\* If you use IAM Conditions, you must include the `etag` field whenever you call `setIamPolicy`. If you omit this field, then IAM allows you to overwrite a version `3` policy with a version `1` policy, and all of the conditions in the version `3` policy are lost. |
| `version` | integer (int32) | Specifies the format of the policy. Valid values are `0`, `1`, and `3`. Requests that specify an invalid value are rejected. Any operation that affects conditional role bindings must specify version `3`. This requirement applies to the following operations: \* Getting a policy that includes a conditional role binding \* Adding a conditional role binding to a policy \* Changing a conditional role binding in a policy \* Removing any role binding, with or without a condition, from a policy that includes conditions \*\*Important:\*\* If you use IAM Conditions, you must include the `etag` field whenever you call `setIamPolicy`. If you omit this field, then IAM allows you to overwrite a version `3` policy with a version `1` policy, and all of the conditions in the version `3` policy are lost. If a policy does not include any conditions, operations on that policy may specify any valid version or leave the field unset. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `Progress` fields

| Field | Type | Description |
|---|---|---|
| `completedVersionCount` | integer (int32) | Output only. Number of secret versions that have been successfully processed so far. |
| `failedVersionCount` | integer (int32) | Output only. Number of secret versions that failed to process. |
| `totalVersionCount` | integer (int32) | Output only. Provides the total number of secret versions to be processed by the operation. |

### `Replica` fields

| Field | Type | Description |
|---|---|---|
| `customerManagedEncryption` | CustomerManagedEncryption | Optional. The customer-managed encryption configuration of the User-Managed Replica. If no configuration is provided, Google-managed default encryption is used. Updates to the Secret encryption configuration only apply to SecretVersions added afterwards. They do not apply retroactively to existing SecretVersions. |
| `location` | string | The canonical IDs of the location to replicate data. For example: `"us-east1"`. |

### `Replica` (v1beta1) fields

| Field | Type | Description |
|---|---|---|
| `location` | string | The canonical IDs of the location to replicate data. For example: `"us-east1"`. |

### `ReplicaStatus` fields

| Field | Type | Description |
|---|---|---|
| `customerManagedEncryption` | CustomerManagedEncryptionStatus | Output only. The customer-managed encryption status of the SecretVersion. Only populated if customer-managed encryption is used. |
| `location` | string | Output only. The canonical ID of the replica location. For example: `"us-east1"`. |

### `Replication` fields

| Field | Type | Description |
|---|---|---|
| `automatic` | Automatic (definitions by version: [`Automatic` (v1, v1beta2)](#automatic), [`Automatic` (v1beta1)](#automatic-v1beta1)) | The Secret will automatically be replicated without any restrictions. |
| `userManaged` | UserManaged | The Secret will only be replicated into the locations specified. |

### `ReplicationStatus` fields

| Field | Type | Description |
|---|---|---|
| `automatic` | AutomaticStatus | Describes the replication status of a SecretVersion with automatic replication. Only populated if the parent Secret has an automatic replication policy. |
| `userManaged` | UserManagedStatus | Describes the replication status of a SecretVersion with user-managed replication. Only populated if the parent Secret has a user-managed replication policy. |

### `ResourcePolicyMember` fields

| Field | Type | Description |
|---|---|---|
| `iamPolicyNamePrincipal` | string | Output only. IAM policy binding member referring to a Google Cloud resource by user-assigned name (https://google.aip.dev/122). If a resource is deleted and recreated with the same name, the binding will be applicable to the new resource. Example: `principal://parametermanager.googleapis.com/projects/12345/name/locations/us-central1-a/parameters/my-parameter` |
| `iamPolicyUidPrincipal` | string | Output only. IAM policy binding member referring to a Google Cloud resource by system-assigned unique identifier (https://google.aip.dev/148#uid). If a resource is deleted and recreated with the same name, the binding will not be applicable to the new resource Example: `principal://parametermanager.googleapis.com/projects/12345/uid/locations/us-central1-a/parameters/a918fed5` |

### `Rotation` fields

| Field | Type | Description |
|---|---|---|
| `managedRotationStatus` | ManagedRotationStatus | Output only. The current status of the managed rotation. This field is only applicable to Typed Secrets. This field is set by the service and cannot be set by the user. |
| `nextRotationTime` | string (google-datetime) | Optional. Timestamp in UTC at which the Secret is scheduled to rotate. Cannot be set to less than 300s (5 min) in the future and at most 3153600000s (100 years). next_rotation_time MUST be set if rotation_period is set. |
| `rotationPeriod` | string (google-duration) | Input only. The Duration between rotation notifications. Must be in seconds and at least 3600s (1h) and at most 3153600000s (100 years). If rotation_period is set, next_rotation_time must be set. next_rotation_time will be advanced by this period when the service automatically sends rotation notifications. |

### `Rotation` (v1beta2) fields

| Field | Type | Description |
|---|---|---|
| `nextRotationTime` | string (google-datetime) | Optional. Timestamp in UTC at which the Secret is scheduled to rotate. Cannot be set to less than 300s (5 min) in the future and at most 3153600000s (100 years). next_rotation_time MUST be set if rotation_period is set. |
| `rotationPeriod` | string (google-duration) | Input only. The Duration between rotation notifications. Must be in seconds and at least 3600s (1h) and at most 3153600000s (100 years). If rotation_period is set, next_rotation_time must be set. next_rotation_time will be advanced by this period when the service automatically sends rotation notifications. |

### `Secret` fields

| Field | Type | Description |
|---|---|---|
| `annotations` | `map<string, string>` | Optional. Custom metadata about the secret. Annotations are distinct from various forms of labels. Annotations exist to allow client tools to store their own state information without requiring a database. Annotation keys must be between 1 and 63 characters long, have a UTF-8 encoding of maximum 128 bytes, begin and end with an alphanumeric character (\[a-z0-9A-Z\]), and may have dashes (-), underscores (\_), dots (.), and alphanumerics in between these symbols. The total size of annotation keys and values must be less than 16KiB. |
| `createTime` | string (google-datetime) | Output only. The time at which the Secret was created. |
| `customerManagedEncryption` | CustomerManagedEncryption | Optional. The customer-managed encryption configuration of the regionalized secrets. If no configuration is provided, Google-managed default encryption is used. Updates to the Secret encryption configuration only apply to SecretVersions added afterwards. They do not apply retroactively to existing SecretVersions. |
| `etag` | string | Optional. Etag of the currently stored Secret. |
| `expireTime` | string (google-datetime) | Optional. Timestamp in UTC when the Secret is scheduled to expire. This is always provided on output, regardless of what was sent on input. |
| `labels` | `map<string, string>` | The labels assigned to this Secret. Label keys must be between 1 and 63 characters long, have a UTF-8 encoding of maximum 128 bytes, and must conform to the following PCRE regular expression: `\p{Ll}\p{Lo}{0,62}` Label values must be between 0 and 63 characters long, have a UTF-8 encoding of maximum 128 bytes, and must conform to the following PCRE regular expression: `[\p{Ll}\p{Lo}\p{N}_-]{0,63}` No more than 64 labels can be assigned to a given resource. |
| `name` | string | Output only. The resource name of the Secret in the format `projects/*/secrets/*`. |
| `policyMember` | ResourcePolicyMember | Output only. Defines the policy member for the secret. This will be used to check if the caller has the permission to perform certain operations on the typed secret. |
| `replication` | Replication | Optional. Immutable. The replication policy of the secret data attached to the Secret. The replication policy cannot be changed after the Secret has been created. |
| `rotation` | Rotation (definition for this version: [`Rotation` (v1)](#rotation)) | Optional. Rotation policy attached to the Secret. May be excluded if there is no rotation policy. |
| `secretType` | string enum | Optional. Immutable. This defines the type of the secret. Enforces certain structural requirements on the SecretVersions. For secret of type UNSPECIFIED, the SecretVersions can be of any type. Values: `SECRET_TYPE_UNSPECIFIED`, `CLOUD_SQL_DB_CREDENTIALS`, `ACCESS_KEY`, `CERTIFICATE`, `OTHER_DB_CREDENTIALS`, `OTHER`. |
| `tags` | `map<string, string>` | Optional. Input only. Immutable. Mapping of Tag keys/values directly bound to this resource. For example: "123/environment": "production", "123/costCenter": "marketing" Tags are used to organize and group resources. Tags can be used to control policy evaluation for the resource. |
| `topics` | `array<Topic>` | Optional. A list of up to 10 Pub/Sub topics to which messages are published when control plane operations are called on the secret or its versions. |
| `ttl` | string (google-duration) | Input only. The TTL for the Secret. |
| `versionAliases` | `map<string, string (int64)>` | Optional. Mapping from version alias to version name. A version alias is a string with a maximum length of 63 characters and can contain uppercase and lowercase letters, numerals, and the hyphen (`-`) and underscore ('\_') characters. An alias string must start with a letter and cannot be the string 'latest' or 'NEW'. No more than 50 aliases can be assigned to a given secret. Version-Alias pairs will be viewable via GetSecret and modifiable via UpdateSecret. Access by alias is only be supported on GetSecretVersion and AccessSecretVersion. |
| `versionDestroyTtl` | string (google-duration) | Optional. Secret Version TTL after destruction request This is a part of the Delayed secret version destroy feature. For secret with TTL>0, version destruction doesn't happen immediately on calling destroy instead the version goes to a disabled state and destruction happens after the TTL expires. |

### `Secret` (v1beta1) fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time at which the Secret was created. |
| `labels` | `map<string, string>` | The labels assigned to this Secret. Label keys must be between 1 and 63 characters long, have a UTF-8 encoding of maximum 128 bytes, and must conform to the following PCRE regular expression: `\p{Ll}\p{Lo}{0,62}` Label values must be between 0 and 63 characters long, have a UTF-8 encoding of maximum 128 bytes, and must conform to the following PCRE regular expression: `[\p{Ll}\p{Lo}\p{N}_-]{0,63}` No more than 64 labels can be assigned to a given resource. |
| `name` | string | Output only. The resource name of the Secret in the format `projects/*/secrets/*`. |
| `replication` | Replication | Required. Immutable. The replication policy of the secret data attached to the Secret. The replication policy cannot be changed after the Secret has been created. |
| `tags` | `map<string, string>` | Optional. Input only. Immutable. Mapping of Tag keys/values directly bound to this resource. For example: "123/environment": "production", "123/costCenter": "marketing" Tags are used to organize and group resources. Tags can be used to control policy evaluation for the resource. |

### `Secret` (v1beta2) fields

| Field | Type | Description |
|---|---|---|
| `annotations` | `map<string, string>` | Optional. Custom metadata about the secret. Annotations are distinct from various forms of labels. Annotations exist to allow client tools to store their own state information without requiring a database. Annotation keys must be between 1 and 63 characters long, have a UTF-8 encoding of maximum 128 bytes, begin and end with an alphanumeric character (\[a-z0-9A-Z\]), and may have dashes (-), underscores (\_), dots (.), and alphanumerics in between these symbols. The total size of annotation keys and values must be less than 16KiB. |
| `createTime` | string (google-datetime) | Output only. The time at which the Secret was created. |
| `customerManagedEncryption` | CustomerManagedEncryption | Optional. The customer-managed encryption configuration of the Regionalised Secrets. If no configuration is provided, Google-managed default encryption is used. Updates to the Secret encryption configuration only apply to SecretVersions added afterwards. They do not apply retroactively to existing SecretVersions. |
| `etag` | string | Optional. Etag of the currently stored Secret. |
| `expireTime` | string (google-datetime) | Optional. Timestamp in UTC when the Secret is scheduled to expire. This is always provided on output, regardless of what was sent on input. |
| `labels` | `map<string, string>` | The labels assigned to this Secret. Label keys must be between 1 and 63 characters long, have a UTF-8 encoding of maximum 128 bytes, and must conform to the following PCRE regular expression: `\p{Ll}\p{Lo}{0,62}` Label values must be between 0 and 63 characters long, have a UTF-8 encoding of maximum 128 bytes, and must conform to the following PCRE regular expression: `[\p{Ll}\p{Lo}\p{N}_-]{0,63}` No more than 64 labels can be assigned to a given resource. |
| `name` | string | Output only. The resource name of the Secret in the format `projects/*/secrets/*`. |
| `replication` | Replication | Optional. Immutable. The replication policy of the secret data attached to the Secret. The replication policy cannot be changed after the Secret has been created. |
| `rotation` | Rotation (definition for this version: [`Rotation` (v1beta2)](#rotation-v1beta2)) | Optional. Rotation policy attached to the Secret. May be excluded if there is no rotation policy. |
| `tags` | `map<string, string>` | Optional. Input only. Immutable. Mapping of Tag keys/values directly bound to this resource. For example: "123/environment": "production", "123/costCenter": "marketing" Tags are used to organize and group resources. Tags can be used to control policy evaluation for the resource. |
| `topics` | `array<Topic>` | Optional. A list of up to 10 Pub/Sub topics to which messages are published when control plane operations are called on the secret or its versions. |
| `ttl` | string (google-duration) | Input only. The TTL for the Secret. |
| `versionAliases` | `map<string, string (int64)>` | Optional. Mapping from version alias to version name. A version alias is a string with a maximum length of 63 characters and can contain uppercase and lowercase letters, numerals, and the hyphen (`-`) and underscore ('\_') characters. An alias string must start with a letter and cannot be the string 'latest' or 'NEW'. No more than 50 aliases can be assigned to a given secret. Version-Alias pairs will be viewable via GetSecret and modifiable via UpdateSecret. Access by alias is only supported for GetSecretVersion and AccessSecretVersion. |
| `versionDestroyTtl` | string (google-duration) | Optional. Secret Version TTL after destruction request This is a part of the Delayed secret version destroy feature. For secret with TTL>0, version destruction doesn't happen immediately on calling destroy instead the version goes to a disabled state and destruction happens after the TTL expires. |

### `SecretPayload` fields

| Field | Type | Description |
|---|---|---|
| `data` | string (byte) | The secret data. Must be no larger than 64KiB. |
| `dataCrc32c` | string (int64) | Optional. If specified, SecretManagerService will verify the integrity of the received data on SecretManagerService.AddSecretVersion calls using the crc32c checksum and store it to include in future SecretManagerService.AccessSecretVersion responses. If a checksum is not provided in the SecretManagerService.AddSecretVersion request, the SecretManagerService will generate and store one for you. The CRC32C value is encoded as a Int64 for compatibility, and can be safely downconverted to uint32 in languages that support this type. https://cloud.google.com/apis/design/design_patterns#integer_types |

### `SecretPayload` (v1beta1) fields

| Field | Type | Description |
|---|---|---|
| `data` | string (byte) | The secret data. Must be no larger than 64KiB. |

### `SecretVersion` fields

| Field | Type | Description |
|---|---|---|
| `clientSpecifiedPayloadChecksum` | boolean | Output only. True if payload checksum specified in SecretPayload object has been received by SecretManagerService on SecretManagerService.AddSecretVersion. |
| `createTime` | string (google-datetime) | Output only. The time at which the SecretVersion was created. |
| `customerManagedEncryption` | CustomerManagedEncryptionStatus | Output only. The customer-managed encryption status of the SecretVersion. Only populated if customer-managed encryption is used and Secret is a regionalized secret. |
| `destroyTime` | string (google-datetime) | Output only. The time this SecretVersion was destroyed. Only present if state is DESTROYED. |
| `etag` | string | Output only. Etag of the currently stored SecretVersion. |
| `name` | string | Output only. The resource name of the SecretVersion in the format `projects/*/secrets/*/versions/*`. SecretVersion IDs in a Secret start at 1 and are incremented for each subsequent version of the secret. |
| `replicationStatus` | ReplicationStatus | The replication status of the SecretVersion. |
| `scheduledDestroyTime` | string (google-datetime) | Optional. Output only. Scheduled destroy time for secret version. This is a part of the Delayed secret version destroy feature. For a Secret with a valid version destroy TTL, when a secert version is destroyed, version is moved to disabled state and it is scheduled for destruction Version is destroyed only after the scheduled_destroy_time. |
| `state` | string enum | Output only. The current state of the SecretVersion. Values: `STATE_UNSPECIFIED`, `ENABLED`, `DISABLED`, `DESTROYED`. |

### `SecretVersion` (v1beta1) fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time at which the SecretVersion was created. |
| `destroyTime` | string (google-datetime) | Output only. The time this SecretVersion was destroyed. Only present if state is DESTROYED. |
| `name` | string | Output only. The resource name of the SecretVersion in the format `projects/*/secrets/*/versions/*`. SecretVersion IDs in a Secret start at 1 and are incremented for each subsequent version of the secret. |
| `state` | string enum | Output only. The current state of the SecretVersion. Values: `STATE_UNSPECIFIED`, `ENABLED`, `DISABLED`, `DESTROYED`. |

### `SetIamPolicyRequest` fields

| Field | Type | Description |
|---|---|---|
| `policy` | Policy | REQUIRED: The complete policy to be applied to the `resource`. The size of the policy is limited to a few 10s of KB. An empty policy is a valid policy but certain Google Cloud services (such as Projects) might reject them. |
| `updateMask` | string (google-fieldmask) | OPTIONAL: A FieldMask specifying which fields of the policy to modify. Only the fields in the mask will be modified. If no mask is provided, the following default mask is used: `paths: "bindings, etag"` |

### `Status` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

### `TestIamPermissionsRequest` fields

| Field | Type | Description |
|---|---|---|
| `permissions` | `array<string>` | The set of permissions to check for the `resource`. Permissions with wildcards (such as `*` or `storage.*`) are not allowed. For more information see IAM Overview (https://cloud.google.com/iam/docs/overview#permissions). |

### `TestIamPermissionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `permissions` | `array<string>` | A subset of `TestIamPermissionsRequest.permissions` that the caller is allowed (request type name corrected; see Notes). |

### `Topic` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Identifier. The resource name of the Pub/Sub topic that will be published to, in the following format: `projects/*/topics/*`. For publication to succeed, the Secret Manager service agent must have the `pubsub.topic.publish` permission on the topic. The Pub/Sub Publisher role (`roles/pubsub.publisher`) includes this permission. |

### `UserManaged` fields

| Field | Type | Description |
|---|---|---|
| `replicas` | `array<Replica>` (definitions by version: [`Replica` (v1, v1beta2)](#replica), [`Replica` (v1beta1)](#replica-v1beta1)) | Required. The list of Replicas for this Secret. Cannot be empty. |

### `UserManagedStatus` fields

| Field | Type | Description |
|---|---|---|
| `replicas` | `array<ReplicaStatus>` | Output only. The list of replica statuses for the SecretVersion. |

## Notes

- Generated from the Discovery document(s) v1, v1beta2, v1beta1 of `secretmanager` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/secretmanager.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261021) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/secretmanager.v1.json, v1beta2 (revision 20260814) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/secretmanager.v1beta2.json, v1beta1 (revision 20260814) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/secretmanager.v1beta1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Adapted from the Discovery document: the JSON and YAML examples of the `Policy` description grant `roles/resourcemanager.organizationAdmin` to `domain:google.com`, a real domain; this page writes that member as `domain:example.com`, a domain reserved for examples (RFC 2606). The examples show the policy format only: do not apply them as they are, and grant each principal only the narrowest role it needs on the target resource.
- Adapted from the Discovery document: the `AuditConfig` description embeds an "Example Policy with multiple AuditConfigs" in one line with the proto field names (`audit_configs`, `audit_log_configs`, `log_type`, `exempted_members`); this page shows it as a JSON block of a `Policy` with the REST JSON (camelCase) field names; the values are unchanged.
- Corrected from the Discovery document: the JSON example in the `Policy` description (the `google.iam.v1` text shared by the IAM methods) has a trailing comma after the `condition.expression` value (`"expression": "request.time < timestamp('2020-10-01T00:00:00.000Z')", } }`), which is not valid JSON; the same comma is in the proto comment. This page shows the example as a JSON block without that comma. The Discovery text of the YAML example has lost its line breaks and indentation, so the YAML block is taken from the proto comment (`google/iam/v1/policy.proto`, https://github.com/googleapis/googleapis/blob/5ce024537af135bb2a0d3228072dd660047956aa/google/iam/v1/policy.proto, commit `5ce0245`, retrieved 2026-11-21).
- Corrected from the Discovery document: the `AuditLogConfig` description gives the example `{ "audit_log_configs": [ { "log_type": "DATA_READ", "exempted_members": [ "user:jose@example.com" ] }, { "log_type": "DATA_WRITE" } ] }`, which is the `auditLogConfigs` array of the parent `AuditConfig` written with proto field names, not an `AuditLogConfig` value; the `AuditLogConfig` example above shows the two array elements as `AuditLogConfig` values with the REST JSON (camelCase) field names `logType` and `exemptedMembers` (a whole `AuditConfig` with the same values in REST JSON: `{ "service": "allServices", "auditLogConfigs": [ { "logType": "DATA_READ", "exemptedMembers": [ "user:jose@example.com" ] }, { "logType": "DATA_WRITE" } ] }`).
- Corrected from the Discovery document: the `TestIamPermissionsResponse.permissions` description reads "A subset of `TestPermissionsRequest.permissions` that the caller is allowed."; the same text is in the `google.iam.v1` proto, where the request message of `TestIamPermissions` is `TestIamPermissionsRequest` (`google/iam/v1/iam_policy.proto`, https://github.com/googleapis/googleapis/blob/5ce024537af135bb2a0d3228072dd660047956aa/google/iam/v1/iam_policy.proto, commit `5ce0245`, retrieved 2026-11-21).
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Source: https://secretmanager.googleapis.com/$discovery/rest?version=v1, https://secretmanager.googleapis.com/$discovery/rest?version=v1beta2, https://secretmanager.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
