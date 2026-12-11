---
source: https://eventarc.googleapis.com/$discovery/rest?version=v1
---

# Eventarc API message schemas (eventarc)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/eventarc/`.

### `AuditConfig`

- Specifies the audit configuration for a service. The configuration determines which permission types are logged, and what identities, if any, are exempted from logging. An AuditConfig must have one or more AuditLogConfigs. If there are AuditConfigs for both `allServices` and a specific service, the union of the two AuditConfigs is used for that service: the log_types specified in each AuditConfig are enabled, and the exempted_members in each AuditLogConfig are exempted. The `Policy` example of this description is shown below with the REST JSON field names. For sampleservice, this policy enables DATA_READ, DATA_WRITE and ADMIN_READ logging. It also exempts `jose@example.com` from DATA_READ logging, and `aliya@example.com` from DATA_WRITE logging.
- Version: v1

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
- Version: v1

### `Binding`

- Associates `members`, or principals, with a `role`.
- Version: v1

### `Channel`

- Represents a subscriber's intent to receive events from an event provider. Published events are delivered using the transport associated with the Channel resource. A channel is associated with exactly one event provider.
- Version: v1

### `ChannelConnection`

- A representation of the ChannelConnection resource. A ChannelConnection is a resource which event providers create during the activation process to establish a connection between the provider and the subscriber channel.
- Version: v1

### `CloudRun`

- Represents a Cloud Run destination.
- Version: v1

### `Destination`

- Represents a target of an invocation over HTTP.
- Version: v1

### `Empty`

- A generic empty message that you can re-use to avoid defining duplicated empty messages in your APIs. A typical example is to use it as the request or the response type of an API method. For instance: service Foo { rpc Bar(google.protobuf.Empty) returns (google.protobuf.Empty); }
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Enrollment`

- An enrollment represents a subscription for messages on a particular message bus. It defines a matching criteria for messages on the bus and the subscriber endpoint where matched messages should be delivered.
- Version: v1

### `EventFilter`

- Filters events based on exact matches on the CloudEvents attributes.
- Version: v1

### `EventType`

- A representation of the event type resource.
- Version: v1

### `Expr`

- Represents a textual expression in the Common Expression Language (CEL) syntax. CEL is a C-like expression language. The syntax and semantics of CEL are documented at https://github.com/google/cel-spec. Example (Comparison): title: "Summary size limit" description: "Determines if a summary is less than 100 chars" expression: "document.summary.size() < 100" Example (Equality): title: "Requestor is owner" description: "Determines if requestor is the document owner" expression: "document.owner == request.auth.claims.email" Example (Logic): title: "Public documents" description: "Determine whether the document should be publicly visible" expression: "document.type != 'private' && document.type != 'internal'" Example (Data Manipulation): title: "Notification string" description: "Create a notification string with a timestamp." expression: "'New message received at ' + string(document.create_time)" The exact variables and functions that may be referenced within an expression are determined by the service that evaluates it. See the service documentation for additional information.
- Version: v1

### `FilteringAttribute`

- A representation of the FilteringAttribute resource. Filtering attributes are per event type.
- Version: v1

### `GKE`

- Represents a GKE destination.
- Version: v1

### `GoogleApiSource`

- Represents a subscription to first-party events for a MessageBus resource. A GoogleApiSource resource lets you configure the delivery of events from Google API sources to a designated bus.
- Version: v1

### `GoogleChannelConfig`

- Can be used to customize security settings for Eventarc first-party triggers in a specific region. Once the GoogleChannelConfig resource is configured, first-party event data is protected using the specified customer-managed encryption key instead of a Google-managed encryption key.
- Version: v1

### `GoogleCloudEventarcV1PipelineDestination`

- Represents a target of an invocation over HTTP.
- Version: v1

### `GoogleCloudEventarcV1PipelineDestinationAuthenticationConfig`

- Represents a config used to authenticate message requests.
- Version: v1

### `GoogleCloudEventarcV1PipelineDestinationAuthenticationConfigOAuthToken`

- Contains information needed for generating an OAuth token (https://developers.google.com/identity/protocols/OAuth2). This type of authorization should generally only be used when calling Google APIs hosted on \*.googleapis.com.
- Version: v1

### `GoogleCloudEventarcV1PipelineDestinationAuthenticationConfigOidcToken`

- Represents a config used to authenticate with a Google OIDC token using a Google Cloud service account. Use this authentication method to invoke your Cloud Run and Cloud Functions destinations or HTTP endpoints that support Google OIDC.
- Version: v1

### `GoogleCloudEventarcV1PipelineDestinationHttpEndpoint`

- Represents a HTTP endpoint destination.
- Version: v1

### `GoogleCloudEventarcV1PipelineDestinationNetworkConfig`

- Represents a network config to be used for destination resolution and connectivity.
- Version: v1

### `GoogleCloudEventarcV1PipelineMediation`

- Mediation defines different ways to modify the Pipeline.
- Version: v1

### `GoogleCloudEventarcV1PipelineMediationTransformation`

- Transformation defines the way to transform an incoming message.
- Version: v1

### `GoogleCloudEventarcV1PipelineMessagePayloadFormat`

- Represents the format of message data.
- Version: v1

### `GoogleCloudEventarcV1PipelineMessagePayloadFormatAvroFormat`

- The format of an AVRO message payload.
- Version: v1

### `GoogleCloudEventarcV1PipelineMessagePayloadFormatJsonFormat`

- The format of a JSON message payload.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudEventarcV1PipelineMessagePayloadFormatProtobufFormat`

- The format of a Protobuf message payload.
- Version: v1

### `GoogleCloudEventarcV1PipelineRetryPolicy`

- The retry policy configuration for the Pipeline. The pipeline exponentially backs off in case the destination is non responsive or returns a retryable error code. The default semantics are as follows: The backoff starts with a 5 second delay and doubles the delay after each failed attempt (10 seconds, 20 seconds, 40 seconds, etc.). The delay is capped at 60 seconds by default. Please note that if you set the min_retry_delay and max_retry_delay fields to the same value this will make the duration between retries constant.
- Version: v1

### `GoogleLongrunningCancelOperationRequest`

- The request message for Operations.CancelOperation.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleLongrunningListOperationsResponse`

- The response message for Operations.ListOperations.
- Version: v1

### `GoogleLongrunningOperation`

- This resource represents a long-running operation that is the result of a network API call.
- Version: v1

### `GoogleRpcStatus`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v1

### `HttpEndpoint`

- Represents a HTTP endpoint destination.
- Version: v1

### `ListChannelConnectionsResponse`

- The response message for the `ListChannelConnections` method.
- Version: v1

### `ListChannelsResponse`

- The response message for the `ListChannels` method.
- Version: v1

### `ListEnrollmentsResponse`

- The response message for the `ListEnrollments` method.
- Version: v1

### `ListGoogleApiSourcesResponse`

- The response message for the `ListGoogleApiSources` method.
- Version: v1

### `ListLocationsResponse`

- The response message for Locations.ListLocations.
- Version: v1

### `ListMessageBusEnrollmentsResponse`

- The response message for the `ListMessageBusEnrollments` method.\`
- Version: v1

### `ListMessageBusesResponse`

- The response message for the `ListMessageBuses` method.
- Version: v1

### `ListPipelinesResponse`

- The response message for the ListPipelines method.
- Version: v1

### `ListProvidersResponse`

- The response message for the `ListProviders` method.
- Version: v1

### `ListTriggersResponse`

- The response message for the `ListTriggers` method.
- Version: v1

### `Location`

- A resource that represents a Google Cloud location.
- Version: v1

### `LoggingConfig`

- The configuration for Platform Telemetry logging for Eventarc Advanced resources.
- Version: v1

### `MessageBus`

- MessageBus for the messages flowing through the system. The admin has visibility and control over the messages being published and consumed and can restrict publishers and subscribers to only a subset of data available in the system by defining authorization policies.
- Version: v1

### `NetworkConfig`

- Network Configuration that can be inherited by other protos.
- Version: v1

### `OperationMetadata`

- Represents the metadata of the long-running operation.
- Version: v1

### `OrganizationSubscription`

- Config to enabled subscribing to events from other projects in the org.
- Version: v1

### `Pipeline`

- A representation of the Pipeline resource.
- Version: v1

### `Policy`

- An Identity and Access Management (IAM) policy, which specifies access controls for Google Cloud resources. A `Policy` is a collection of `bindings`. A `binding` binds one or more `members`, or principals, to a single `role`. Principals can be user accounts, service accounts, Google groups, and domains (such as G Suite). A `role` is a named list of permissions; each `role` can be an IAM predefined role or a user-created custom role. For some types of Google Cloud resources, a `binding` can also specify a `condition`, which is a logical expression that allows access to a resource only if the expression evaluates to `true`. A condition can add constraints based on attributes of the request, the resource, or both. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). The JSON and YAML examples of this description are shown below. For a description of IAM and its features, see the IAM documentation (https://cloud.google.com/iam/docs/).
- Version: v1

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

### `ProjectSubscriptions`

- Config to enable subscribing to all events from a list of projects.
- Version: v1

### `Provider`

- A representation of the Provider resource.
- Version: v1

### `Pubsub`

- Represents a Pub/Sub transport.
- Version: v1

### `RetryPolicy`

- The retry policy configuration for the Trigger. Can only be set with Cloud Run destinations.
- Version: v1

### `SetIamPolicyRequest`

- Request message for `SetIamPolicy` method.
- Version: v1

### `StateCondition`

- A condition that is part of the trigger state computation.
- Version: v1

### `TestIamPermissionsRequest`

- Request message for `TestIamPermissions` method.
- Version: v1

### `TestIamPermissionsResponse`

- Response message for `TestIamPermissions` method.
- Version: v1

### `Transport`

- Represents the transport intermediaries created for the trigger to deliver events.
- Version: v1

### `Trigger`

- A representation of the trigger resource.
- Version: v1

### Shape of `AuditConfig`

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "auditLogConfigs": "array<AuditLogConfig>",
  "service": "string"
}
```

### Example `AuditConfig` value

Adapted (not in the official docs): a JSON value that matches the table, written from the example in the Discovery description (not a request to send as is). The values are taken from the example in the `AuditConfig` description ("An AuditConfig must have one or more AuditLogConfigs"), with the REST JSON (camelCase) field names. The proto (snake_case) names `audit_log_configs`, `log_type` and `exempted_members` are in the original Discovery description; both JSON examples on this page (this one and the `Policy` example under `AuditConfig`) use the REST JSON names.

```json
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
    }
  ]
}
```

## Options / Props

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

### `Binding` fields

| Field | Type | Description |
|---|---|---|
| `condition` | Expr | The condition that is associated with this binding. If the condition evaluates to `true`, then this binding applies to the current request. If the condition evaluates to `false`, then this binding does not apply to the current request. However, a different role binding might grant the same role to one or more of the principals in this binding. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |
| `members` | `array<string>` | Specifies the principals requesting access for a Google Cloud resource. `members` can have the following values: \* `allUsers`: A special identifier that represents anyone who is on the internet; with or without a Google account. \* `allAuthenticatedUsers`: A special identifier that represents anyone who is authenticated with a Google account or a service account. Does not include identities that come from external identity providers (IdPs) through identity federation. \* `user:{emailid}`: An email address that represents a specific Google account. For example, `alice@example.com` . \* `serviceAccount:{emailid}`: An email address that represents a Google service account. For example, `my-other-app@appspot.gserviceaccount.com`. \* `serviceAccount:{projectid}.svc.id.goog[{namespace}/{kubernetes-sa}]`: An identifier for a Kubernetes service account (https://cloud.google.com/kubernetes-engine/docs/how-to/kubernetes-service-accounts). For example, `my-project.svc.id.goog[my-namespace/my-kubernetes-sa]`. \* `group:{emailid}`: An email address that represents a Google group. For example, `admins@example.com`. \* `domain:{domain}`: The G Suite domain (primary) that represents all the users of that domain. For example, `google.com` or `example.com`. \* `principal://iam.googleapis.com/locations/global/workforcePools/{pool_id}/subject/{subject_attribute_value}`: A single identity in a workforce identity pool. \* `principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/group/{group_id}`: All workforce identities in a group. \* `principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/attribute.{attribute_name}/{attribute_value}`: All workforce identities with a specific attribute value. \* `principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/*`: All identities in a workforce identity pool. \* `principal://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/subject/{subject_attribute_value}`: A single identity in a workload identity pool. \* `principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/group/{group_id}`: A workload identity pool group. \* `principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/attribute.{attribute_name}/{attribute_value}`: All identities in a workload identity pool with a certain attribute. \* `principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/*`: All identities in a workload identity pool. \* `deleted:user:{emailid}?uid={uniqueid}`: An email address (plus unique identifier) representing a user that has been recently deleted. For example, `alice@example.com?uid=123456789012345678901`. If the user is recovered, this value reverts to `user:{emailid}` and the recovered user retains the role in the binding. \* `deleted:serviceAccount:{emailid}?uid={uniqueid}`: An email address (plus unique identifier) representing a service account that has been recently deleted. For example, `my-other-app@appspot.gserviceaccount.com?uid=123456789012345678901`. If the service account is undeleted, this value reverts to `serviceAccount:{emailid}` and the undeleted service account retains the role in the binding. \* `deleted:group:{emailid}?uid={uniqueid}`: An email address (plus unique identifier) representing a Google group that has been recently deleted. For example, `admins@example.com?uid=123456789012345678901`. If the group is recovered, this value reverts to `group:{emailid}` and the recovered group retains the role in the binding. \* `deleted:principal://iam.googleapis.com/locations/global/workforcePools/{pool_id}/subject/{subject_attribute_value}`: Deleted single identity in a workforce identity pool. For example, `deleted:principal://iam.googleapis.com/locations/global/workforcePools/my-pool-id/subject/my-subject-attribute-value`. |
| `role` | string | Role that is assigned to the list of `members`, or principals. For example, `roles/viewer`, `roles/editor`, or `roles/owner`. For an overview of the IAM roles and permissions, see the IAM documentation (https://cloud.google.com/iam/docs/roles-overview). For a list of the available pre-defined roles, see here (https://cloud.google.com/iam/docs/understanding-roles). |

### `Channel` fields

| Field | Type | Description |
|---|---|---|
| `activationToken` | string | Output only. The activation token for the channel. The token must be used by the provider to register the channel for publishing. |
| `createTime` | string (google-datetime) | Output only. The creation time. |
| `cryptoKeyName` | string | Optional. Resource name of a KMS crypto key (managed by the user) used to encrypt/decrypt their event data. It must match the pattern `projects/*/locations/*/keyRings/*/cryptoKeys/*`. |
| `labels` | `map<string, string>` | Optional. Resource labels. |
| `name` | string | Required. The resource name of the channel. Must be unique within the location on the project and must be in `projects/{project}/locations/{location}/channels/{channel_id}` format. |
| `provider` | string | The name of the event provider (e.g. Eventarc SaaS partner) associated with the channel. This provider will be granted permissions to publish events to the channel. Format: `projects/{project}/locations/{location}/providers/{provider_id}`. |
| `pubsubTopic` | string | Output only. The name of the Pub/Sub topic created and managed by Eventarc system as a transport for the event delivery. Format: `projects/{project}/topics/{topic_id}`. |
| `satisfiesPzs` | boolean | Output only. Whether or not this Channel satisfies the requirements of physical zone separation |
| `state` | string enum | Output only. The state of a Channel. Values: `STATE_UNSPECIFIED`, `PENDING`, `ACTIVE`, `INACTIVE`. |
| `uid` | string | Output only. Server assigned unique identifier for the channel. The value is a UUID4 string and guaranteed to remain unchanged until the resource is deleted. |
| `updateTime` | string (google-datetime) | Output only. The last-modified time. |

### `ChannelConnection` fields

| Field | Type | Description |
|---|---|---|
| `activationToken` | string | Input only. Activation token for the channel. The token will be used during the creation of ChannelConnection to bind the channel with the provider project. This field will not be stored in the provider resource. |
| `channel` | string | Required. The name of the connected subscriber Channel. This is a weak reference to avoid cross project and cross accounts references. This must be in `projects/{project}/location/{location}/channels/{channel_id}` format. |
| `createTime` | string (google-datetime) | Output only. The creation time. |
| `labels` | `map<string, string>` | Optional. Resource labels. |
| `name` | string | Required. The name of the connection. |
| `uid` | string | Output only. Server assigned ID of the resource. The server guarantees uniqueness and immutability until deleted. |
| `updateTime` | string (google-datetime) | Output only. The last-modified time. |

### `CloudRun` fields

| Field | Type | Description |
|---|---|---|
| `path` | string | Optional. The relative path on the Cloud Run service the events should be sent to. The value must conform to the definition of a URI path segment (section 3.3 of RFC2396). Examples: "/route", "route", "route/subroute". |
| `region` | string | Required. The region the Cloud Run service is deployed in. |
| `service` | string | Required. The name of the Cloud Run service being addressed. See https://cloud.google.com/run/docs/reference/rest/v1/namespaces.services. Only services located in the same project as the trigger object can be addressed. |

### `Destination` fields

| Field | Type | Description |
|---|---|---|
| `cloudFunction` | string | The Cloud Function resource name. Cloud Functions V1 and V2 are supported. Format: `projects/{project}/locations/{location}/functions/{function}` This is a read-only field. Creating Cloud Functions V1/V2 triggers is only supported via the Cloud Functions product. An error will be returned if the user sets this value. |
| `cloudRun` | CloudRun | Cloud Run fully-managed resource that receives the events. The resource should be in the same project as the trigger. |
| `gke` | GKE | A GKE service capable of receiving events. The service should be running in the same project as the trigger. |
| `httpEndpoint` | HttpEndpoint | An HTTP endpoint destination described by an URI. |
| `networkConfig` | NetworkConfig | Optional. Network config is used to configure how Eventarc resolves and connect to a destination. This should only be used with HttpEndpoint destination type. |
| `workflow` | string | The resource name of the Workflow whose Executions are triggered by the events. The Workflow resource should be deployed in the same project as the trigger. Format: `projects/{project}/locations/{location}/workflows/{workflow}` |

### `Enrollment` fields

| Field | Type | Description |
|---|---|---|
| `annotations` | `map<string, string>` | Optional. Resource annotations. |
| `celMatch` | string | Required. A CEL expression identifying which messages this enrollment applies to. |
| `createTime` | string (google-datetime) | Output only. The creation time. |
| `destination` | string | Required. Destination is the Pipeline that the Enrollment is delivering to. It must point to the full resource name of a Pipeline. Format: "projects/{PROJECT_ID}/locations/{region}/pipelines/{PIPELINE_ID)" |
| `displayName` | string | Optional. Resource display name. |
| `etag` | string | Output only. This checksum is computed by the server based on the value of other fields, and might be sent only on update and delete requests to ensure that the client has an up-to-date value before proceeding. |
| `labels` | `map<string, string>` | Optional. Resource labels. |
| `messageBus` | string | Required. Immutable. Resource name of the message bus identifying the source of the messages. It matches the form projects/{project}/locations/{location}/messageBuses/{messageBus}. |
| `name` | string | Identifier. Resource name of the form projects/{project}/locations/{location}/enrollments/{enrollment} |
| `uid` | string | Output only. Server assigned unique identifier for the channel. The value is a UUID4 string and guaranteed to remain unchanged until the resource is deleted. |
| `updateTime` | string (google-datetime) | Output only. The last-modified time. |

### `EventFilter` fields

| Field | Type | Description |
|---|---|---|
| `attribute` | string | Required. The name of a CloudEvents attribute. Currently, only a subset of attributes are supported for filtering. You can retrieve a specific provider's supported event types. All triggers MUST provide a filter for the 'type' attribute. |
| `operator` | string | Optional. The operator used for matching the events with the value of the filter. If not specified, only events that have an exact key-value pair specified in the filter are matched. The allowed values are `path_pattern` and `match-path-pattern`. `path_pattern` is only allowed for GCFv1 triggers. |
| `value` | string | Required. The value for the attribute. |

### `EventType` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Output only. Human friendly description of what the event type is about. For example "Bucket created in Cloud Storage". |
| `eventSchemaUri` | string | Output only. URI for the event schema. For example "https://github.com/googleapis/google-cloudevents/blob/master/proto/google/events/cloud/storage/v1/events.proto" |
| `filteringAttributes` | `array<FilteringAttribute>` | Output only. Filtering attributes for the event type. |
| `type` | string | Output only. The full name of the event type (for example, "google.cloud.storage.object.v1.finalized"). In the form of {provider-specific-prefix}.{resource}.{version}.{verb}. Types MUST be versioned and event schemas are guaranteed to remain backward compatible within one version. Note that event type versions and API versions do not need to match. |

### `Expr` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Optional. Description of the expression. This is a longer text which describes the expression, e.g. when hovered over it in a UI. |
| `expression` | string | Textual representation of an expression in Common Expression Language syntax. |
| `location` | string | Optional. String indicating the location of the expression for error reporting, e.g. a file name and a position in the file. |
| `title` | string | Optional. Title for the expression, i.e. a short string describing its purpose. This can be used e.g. in UIs which allow to enter the expression. |

### `FilteringAttribute` fields

| Field | Type | Description |
|---|---|---|
| `attribute` | string | Output only. Attribute used for filtering the event type. |
| `description` | string | Output only. Description of the purpose of the attribute. |
| `pathPatternSupported` | boolean | Output only. If true, the attribute accepts matching expressions in the Eventarc PathPattern format. |
| `required` | boolean | Output only. If true, the triggers for this provider should always specify a filter on these attributes. Trigger creation will fail otherwise. |

### `GKE` fields

| Field | Type | Description |
|---|---|---|
| `cluster` | string | Required. The name of the cluster the GKE service is running in. The cluster must be running in the same project as the trigger being created. |
| `location` | string | Required. The name of the Google Compute Engine in which the cluster resides, which can either be compute zone (for example, us-central1-a) for the zonal clusters or region (for example, us-central1) for regional clusters. |
| `namespace` | string | Required. The namespace the GKE service is running in. |
| `path` | string | Optional. The relative path on the GKE service the events should be sent to. The value must conform to the definition of a URI path segment (section 3.3 of RFC2396). Examples: "/route", "route", "route/subroute". |
| `service` | string | Required. Name of the GKE service. |

### `GoogleApiSource` fields

| Field | Type | Description |
|---|---|---|
| `annotations` | `map<string, string>` | Optional. Resource annotations. |
| `createTime` | string (google-datetime) | Output only. The creation time. |
| `cryptoKeyName` | string | Optional. Resource name of a KMS crypto key (managed by the user) used to encrypt/decrypt their event data. It must match the pattern `projects/*/locations/*/keyRings/*/cryptoKeys/*`. |
| `destination` | string | Required. Destination is the message bus that the GoogleApiSource is delivering to. It must be point to the full resource name of a MessageBus. Format: "projects/{PROJECT_ID}/locations/{region}/messagesBuses/{MESSAGE_BUS_ID) |
| `displayName` | string | Optional. Resource display name. |
| `etag` | string | Output only. This checksum is computed by the server based on the value of other fields, and might be sent only on update and delete requests to ensure that the client has an up-to-date value before proceeding. |
| `labels` | `map<string, string>` | Optional. Resource labels. |
| `loggingConfig` | LoggingConfig | Optional. Config to control Platform logging for the GoogleApiSource. |
| `name` | string | Identifier. Resource name of the form projects/{project}/locations/{location}/googleApiSources/{google_api_source} |
| `organizationSubscription` | OrganizationSubscription | Optional. Config to enable subscribing to events from all projects in the GoogleApiSource's org. |
| `projectSubscriptions` | ProjectSubscriptions | Optional. Config to enable subscribing to all events from a list of projects. All the projects must be in the same org as the GoogleApiSource. |
| `uid` | string | Output only. Server assigned unique identifier for the channel. The value is a UUID4 string and guaranteed to remain unchanged until the resource is deleted. |
| `updateTime` | string (google-datetime) | Output only. The last-modified time. |

### `GoogleChannelConfig` fields

| Field | Type | Description |
|---|---|---|
| `cryptoKeyName` | string | Optional. Resource name of a KMS crypto key (managed by the user) used to encrypt/decrypt their event data. It must match the pattern `projects/*/locations/*/keyRings/*/cryptoKeys/*`. |
| `labels` | `map<string, string>` | Optional. Resource labels. |
| `name` | string | Required. The resource name of the config. Must be in the format of, `projects/{project}/locations/{location}/googleChannelConfig`. In API responses, the config name always includes the projectID, regardless of whether the projectID or projectNumber was provided. |
| `updateTime` | string (google-datetime) | Output only. The last-modified time. |

### `GoogleCloudEventarcV1PipelineDestination` fields

| Field | Type | Description |
|---|---|---|
| `authenticationConfig` | GoogleCloudEventarcV1PipelineDestinationAuthenticationConfig | Optional. An authentication config used to authenticate message requests, such that destinations can verify the source. For example, this can be used with private Google Cloud destinations that require Google Cloud credentials for access like Cloud Run. This field is optional and should be set only by users interested in authenticated push. |
| `httpEndpoint` | GoogleCloudEventarcV1PipelineDestinationHttpEndpoint | Optional. An HTTP endpoint destination described by an URI. If a DNS FQDN is provided as the endpoint, Pipeline will create a peering zone to the consumer VPC and forward DNS requests to the VPC specified by network config to resolve the service endpoint. See: https://cloud.google.com/dns/docs/zones/zones-overview#peering_zones |
| `messageBus` | string | Optional. The resource name of the Message Bus to which events should be published. The Message Bus resource should exist in the same project as the Pipeline. Format: `projects/{project}/locations/{location}/messageBuses/{message_bus}` |
| `networkConfig` | GoogleCloudEventarcV1PipelineDestinationNetworkConfig | Optional. Network config is used to configure how Pipeline resolves and connects to a destination. |
| `outputPayloadFormat` | GoogleCloudEventarcV1PipelineMessagePayloadFormat | Optional. The message format before it is delivered to the destination. If not set, the message will be delivered in the format it was originally delivered to the Pipeline. This field can only be set if Pipeline.input_payload_format is also set. |
| `topic` | string | Optional. The resource name of the Pub/Sub topic to which events should be published. Format: `projects/{project}/locations/{location}/topics/{topic}` |
| `workflow` | string | Optional. The resource name of the Workflow whose Executions are triggered by the events. The Workflow resource should be deployed in the same project as the Pipeline. Format: `projects/{project}/locations/{location}/workflows/{workflow}` |

### `GoogleCloudEventarcV1PipelineDestinationAuthenticationConfig` fields

| Field | Type | Description |
|---|---|---|
| `googleOidc` | GoogleCloudEventarcV1PipelineDestinationAuthenticationConfigOidcToken | Optional. This authenticate method will apply Google OIDC tokens signed by a Google Cloud service account to the requests. |
| `oauthToken` | GoogleCloudEventarcV1PipelineDestinationAuthenticationConfigOAuthToken | Optional. If specified, an OAuth token (https://developers.google.com/identity/protocols/OAuth2) will be generated and attached as an `Authorization` header in the HTTP request. This type of authorization should generally only be used when calling Google APIs hosted on \*.googleapis.com. |

### `GoogleCloudEventarcV1PipelineDestinationAuthenticationConfigOAuthToken` fields

| Field | Type | Description |
|---|---|---|
| `scope` | string | Optional. OAuth scope to be used for generating OAuth access token. If not specified, "https://www.googleapis.com/auth/cloud-platform" will be used. |
| `serviceAccount` | string | Required. Service account email used to generate the OAuth token (https://developers.google.com/identity/protocols/OAuth2). The principal who calls this API must have iam.serviceAccounts.actAs permission in the service account. See https://cloud.google.com/iam/docs/understanding-service-accounts for more information. Eventarc service agents must have roles/roles/iam.serviceAccountTokenCreator role to allow Pipeline to create OAuth2 tokens for authenticated requests. |

### `GoogleCloudEventarcV1PipelineDestinationAuthenticationConfigOidcToken` fields

| Field | Type | Description |
|---|---|---|
| `audience` | string | Optional. Audience to be used to generate the OIDC Token. The audience claim identifies the recipient that the JWT is intended for. If unspecified, the destination URI will be used. |
| `serviceAccount` | string | Required. Service account email used to generate the OIDC Token. The principal who calls this API must have iam.serviceAccounts.actAs permission in the service account. See https://cloud.google.com/iam/docs/understanding-service-accounts for more information. Eventarc service agents must have roles/roles/iam.serviceAccountTokenCreator role to allow the Pipeline to create OpenID tokens for authenticated requests. |

### `GoogleCloudEventarcV1PipelineDestinationHttpEndpoint` fields

| Field | Type | Description |
|---|---|---|
| `messageBindingTemplate` | string | Optional. The CEL expression used to modify how the destination-bound HTTP request is constructed. If a binding expression is not specified here, the message is treated as a CloudEvent and is mapped to the HTTP request according to the CloudEvent HTTP Protocol Binding Binary Content Mode (https://github.com/cloudevents/spec/blob/main/cloudevents/bindings/http-protocol-binding.md#31-binary-content-mode). In this representation, all fields except the `data` and `datacontenttype` field on the message are mapped to HTTP request headers with a prefix of `ce-`. To construct the HTTP request payload and the value of the content-type HTTP header, the payload format is defined as follows: 1) Use the output_payload_format_type on the Pipeline.Destination if it is set, else: 2) Use the input_payload_format_type on the Pipeline if it is set, else: 3) Treat the payload as opaque binary data. The `data` field of the message is converted to the payload format or left as-is for case 3) and then attached as the payload of the HTTP request. The `content-type` header on the HTTP request is set to the payload format type or left empty for case 3). However, if a mediation has updated the `datacontenttype` field on the message so that it is not the same as the payload format type but it is still a prefix of the payload format type, then the `content-type` header on the HTTP request is set to this `datacontenttype` value. For example, if the `datacontenttype` is "application/json" and the payload format type is "application/json; charset=utf-8", then the `content-type` header on the HTTP request is set to "application/json; charset=utf-8". If a non-empty binding expression is specified then this expression is used to modify the default CloudEvent HTTP Protocol Binding Binary Content representation. The result of the CEL expression must be a map of key/value pairs which is used as follows: - If a map named `headers` exists on the result of the expression, then its key/value pairs are directly mapped to the HTTP request headers. The headers values are constructed from the corresponding value type's canonical representation. If the `headers` field doesn't exist then the resulting HTTP request will be the headers of the CloudEvent HTTP Binding Binary Content Mode representation of the final message. Note: If the specified binding expression, has updated the `datacontenttype` field on the message so that it is not the same as the payload format type but it is still a prefix of the payload format type, then the `content-type` header in the `headers` map is set to this `datacontenttype` value. - If a field named `body` exists on the result of the expression then its value is directly mapped to the body of the request. If the value of the `body` field is of type bytes or string then it is used for the HTTP request body as-is, with no conversion. If the body field is of any other type then it is converted to a JSON string. If the body field does not exist then the resulting payload of the HTTP request will be data value of the CloudEvent HTTP Binding Binary Content Mode representation of the final message as described earlier. - Any other fields in the resulting expression will be ignored. The CEL expression may access the incoming CloudEvent message in its definition, as follows: - The `data` field of the incoming CloudEvent message can be accessed using the `message.data` value. Subfields of `message.data` may also be accessed if an input_payload_format has been specified on the Pipeline. - Each attribute of the incoming CloudEvent message can be accessed using the `message.` value, where is replaced with the name of the attribute. - Existing headers can be accessed in the CEL expression using the `headers` variable. The `headers` variable defines a map of key/value pairs corresponding to the HTTP headers of the CloudEvent HTTP Binding Binary Content Mode representation of the final message as described earlier. For example, the following CEL expression can be used to construct an HTTP request by adding an additional header to the HTTP headers of the CloudEvent HTTP Binding Binary Content Mode representation of the final message and by overwriting the body of the request: { "headers": headers.merge({"new-header-key": "new-header-value"}), "body": "new-body" } - The default binding for the message payload can be accessed using the `body` variable. It conatins a string representation of the message payload in the format specified by the `output_payload_format` field. If the `input_payload_format` field is not set, the `body` variable contains the same message payload bytes that were published. Additionally, the following CEL extension functions are provided for use in this CEL expression: - toBase64Url: map.toBase64Url() -> string - Converts a CelValue to a base64url encoded string - toJsonString: map.toJsonString() -> string - Converts a CelValue to a JSON string - merge: map1.merge(map2) -> map3 - Merges the passed CEL map with the existing CEL map the function is applied to. - If the same key exists in both maps, if the key's value is type map both maps are merged else the value from the passed map is used. - denormalize: map.denormalize() -> map - Denormalizes a CEL map such that every value of type map or key in the map is expanded to return a single level map. - The resulting keys are "." separated indices of the map keys. - For example: { "a": 1, "b": { "c": 2, "d": 3 } "e": \[4, 5\] } .denormalize() -> { "a": 1, "b.c": 2, "b.d": 3, "e.0": 4, "e.1": 5 } - setField: map.setField(key, value) -> message - Sets the field of the message with the given key to the given value. - If the field is not present it will be added. - If the field is present it will be overwritten. - The key can be a dot separated path to set a field in a nested message. - Key must be of type string. - Value may be any valid type. - removeFields: map.removeFields(\[key1, key2, ...\]) -> message - Removes the fields of the map with the given keys. - The keys can be a dot separated path to remove a field in a nested message. - If a key is not found it will be ignored. - Keys must be of type string. - toMap: \[map1, map2, ...\].toMap() -> map - Converts a CEL list of CEL maps to a single CEL map - toCloudEventJsonWithPayloadFormat: message.toCloudEventJsonWithPayloadFormat() -> map - Converts a message to the corresponding structure of JSON format for CloudEvents. - It converts `data` to destination payload format specified in `output_payload_format`. If `output_payload_format` is not set, the data will remain unchanged. - It also sets the corresponding datacontenttype of the CloudEvent, as indicated by `output_payload_format`. If no `output_payload_format` is set it will use the value of the "datacontenttype" attribute on the CloudEvent if present, else remove "datacontenttype" attribute. - This function expects that the content of the message will adhere to the standard CloudEvent format. If it doesn't then this function will fail. - The result is a CEL map that corresponds to the JSON representation of the CloudEvent. To convert that data to a JSON string it can be chained with the toJsonString function. The Pipeline expects that the message it receives adheres to the standard CloudEvent format. If it doesn't then the outgoing message request may fail with a persistent error. |
| `uri` | string | Required. The URI of the HTTP endpoint. The value must be a RFC2396 URI string. Examples: `https://svc.us-central1.p.local:8080/route`. Only the HTTPS protocol is supported. |

### `GoogleCloudEventarcV1PipelineDestinationNetworkConfig` fields

| Field | Type | Description |
|---|---|---|
| `networkAttachment` | string | Required. Name of the NetworkAttachment that allows access to the consumer VPC. Format: `projects/{PROJECT_ID}/regions/{REGION}/networkAttachments/{NETWORK_ATTACHMENT_NAME}` |

### `GoogleCloudEventarcV1PipelineMediation` fields

| Field | Type | Description |
|---|---|---|
| `transformation` | GoogleCloudEventarcV1PipelineMediationTransformation | Optional. How the Pipeline is to transform messages |

### `GoogleCloudEventarcV1PipelineMediationTransformation` fields

| Field | Type | Description |
|---|---|---|
| `transformationTemplate` | string | Optional. The CEL expression template to apply to transform messages. The following CEL extension functions are provided for use in this CEL expression: - merge: map1.merge(map2) -> map3 - Merges the passed CEL map with the existing CEL map the function is applied to. - If the same key exists in both maps, if the key's value is type map both maps are merged else the value from the passed map is used. - denormalize: map.denormalize() -> map - Denormalizes a CEL map such that every value of type map or key in the map is expanded to return a single level map. - The resulting keys are "." separated indices of the map keys. - For example: { "a": 1, "b": { "c": 2, "d": 3 } "e": \[4, 5\] } .denormalize() -> { "a": 1, "b.c": 2, "b.d": 3, "e.0": 4, "e.1": 5 } - setField: map.setField(key, value) -> message - Sets the field of the message with the given key to the given value. - If the field is not present it will be added. - If the field is present it will be overwritten. - The key can be a dot separated path to set a field in a nested message. - Key must be of type string. - Value may be any valid type. - removeFields: map.removeFields(\[key1, key2, ...\]) -> message - Removes the fields of the map with the given keys. - The keys can be a dot separated path to remove a field in a nested message. - If a key is not found it will be ignored. - Keys must be of type string. - toMap: \[map1, map2, ...\].toMap() -> map - Converts a CEL list of CEL maps to a single CEL map - toDestinationPayloadFormat(): message.data.toDestinationPayloadFormat() -> string or bytes - Converts the message data to the destination payload format specified in Pipeline.Destination.output_payload_format - This function is meant to be applied to the message.data field. - If the destination payload format is not set, the function will return the message data unchanged. - toCloudEventJsonWithPayloadFormat: message.toCloudEventJsonWithPayloadFormat() -> map - Converts a message to the corresponding structure of JSON format for CloudEvents - This function applies toDestinationPayloadFormat() to the message data. It also sets the corresponding datacontenttype of the CloudEvent, as indicated by Pipeline.Destination.output_payload_format. If no output_payload_format is set it will use the existing datacontenttype on the CloudEvent if present, else leave datacontenttype absent. - This function expects that the content of the message will adhere to the standard CloudEvent format. If it doesn't then this function will fail. - The result is a CEL map that corresponds to the JSON representation of the CloudEvent. To convert that data to a JSON string it can be chained with the toJsonString function. |

### `GoogleCloudEventarcV1PipelineMessagePayloadFormat` fields

| Field | Type | Description |
|---|---|---|
| `avro` | GoogleCloudEventarcV1PipelineMessagePayloadFormatAvroFormat | Optional. Avro format. |
| `json` | GoogleCloudEventarcV1PipelineMessagePayloadFormatJsonFormat | Optional. JSON format. |
| `protobuf` | GoogleCloudEventarcV1PipelineMessagePayloadFormatProtobufFormat | Optional. Protobuf format. |

### `GoogleCloudEventarcV1PipelineMessagePayloadFormatAvroFormat` fields

| Field | Type | Description |
|---|---|---|
| `schemaDefinition` | string | Optional. The entire schema definition is stored in this field. |

### `GoogleCloudEventarcV1PipelineMessagePayloadFormatProtobufFormat` fields

| Field | Type | Description |
|---|---|---|
| `schemaDefinition` | string | Optional. The entire schema definition is stored in this field. |

### `GoogleCloudEventarcV1PipelineRetryPolicy` fields

| Field | Type | Description |
|---|---|---|
| `maxAttempts` | integer (int32) | Optional. The maximum number of delivery attempts for any message. The value must be between 1 and 100. The default value for this field is 5. |
| `maxRetryDelay` | string (google-duration) | Optional. The maximum amount of seconds to wait between retry attempts. The value must be between 1 and 600. The default value for this field is 60. |
| `minRetryDelay` | string (google-duration) | Optional. The minimum amount of seconds to wait between retry attempts. The value must be between 1 and 600. The default value for this field is 5. |

### `GoogleLongrunningListOperationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | The standard List next-page token. |
| `operations` | `array<GoogleLongrunningOperation>` | A list of operations that matches the specified filter in the request. |
| `unreachable` | `array<string>` | Unordered list. Unreachable resources. Populated when the request sets `ListOperationsRequest.return_partial_success` and reads across collections. For example, when attempting to list all resources across all supported locations. |

### `GoogleLongrunningOperation` fields

| Field | Type | Description |
|---|---|---|
| `done` | boolean | If the value is `false`, it means the operation is still in progress. If `true`, the operation is completed, and either `error` or `response` is available. |
| `error` | GoogleRpcStatus | The error result of the operation in case of failure or cancellation. |
| `metadata` | `map<string, any>` | Service-specific metadata associated with the operation. It typically contains progress information and common metadata such as create time. Some services might not provide such metadata. Any method that returns a long-running operation should document the metadata type, if any. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | The server-assigned name, which is only unique within the same service that originally returns it. If you use the default HTTP mapping, the `name` should be a resource name ending with `operations/{unique_id}`. |
| `response` | `map<string, any>` | The normal, successful response of the operation. If the original method returns no data on success, such as `Delete`, the response is `google.protobuf.Empty`. If the original method is standard `Get`/`Create`/`Update`, the response should be the resource. For other methods, the response should have the type `XxxResponse`, where `Xxx` is the original method name. For example, if the original method name is `TakeSnapshot()`, the inferred response type is `TakeSnapshotResponse`. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |

### `GoogleRpcStatus` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

### `HttpEndpoint` fields

| Field | Type | Description |
|---|---|---|
| `uri` | string | Required. The URI of the HTTP endpoint. The value must be a RFC2396 URI string. Examples: `http://10.10.10.8:80/route`, `http://svc.us-central1.p.local:8080/`. Only HTTP and HTTPS protocols are supported. The host can be either a static IP addressable from the VPC specified by the network config, or an internal DNS hostname of the service resolvable via Cloud DNS. |

### `ListChannelConnectionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `channelConnections` | `array<ChannelConnection>` | The requested channel connections, up to the number specified in `page_size`. |
| `nextPageToken` | string | A page token that can be sent to `ListChannelConnections` to request the next page. If this is empty, then there are no more pages. |
| `unreachable` | `array<string>` | Unreachable resources, if any. |

### `ListChannelsResponse` fields

| Field | Type | Description |
|---|---|---|
| `channels` | `array<Channel>` | The requested channels, up to the number specified in `page_size`. |
| `nextPageToken` | string | A page token that can be sent to `ListChannels` to request the next page. If this is empty, then there are no more pages. |
| `unreachable` | `array<string>` | Unreachable resources, if any. |

### `ListEnrollmentsResponse` fields

| Field | Type | Description |
|---|---|---|
| `enrollments` | `array<Enrollment>` | The requested Enrollments, up to the number specified in `page_size`. |
| `nextPageToken` | string | A page token that can be sent to `ListEnrollments` to request the next page. If this is empty, then there are no more pages. |
| `unreachable` | `array<string>` | Unreachable resources, if any. |

### `ListGoogleApiSourcesResponse` fields

| Field | Type | Description |
|---|---|---|
| `googleApiSources` | `array<GoogleApiSource>` | The requested GoogleApiSources, up to the number specified in `page_size`. |
| `nextPageToken` | string | A page token that can be sent to `ListMessageBusEnrollments` to request the next page. If this is empty, then there are no more pages. |
| `unreachable` | `array<string>` | Unreachable resources, if any. |

### `ListLocationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `locations` | `array<Location>` | A list of locations that matches the specified filter in the request. |
| `nextPageToken` | string | The standard List next-page token. |

### `ListMessageBusEnrollmentsResponse` fields

| Field | Type | Description |
|---|---|---|
| `enrollments` | `array<string>` | The requested enrollments, up to the number specified in `page_size`. |
| `nextPageToken` | string | A page token that can be sent to `ListMessageBusEnrollments` to request the next page. If this is empty, then there are no more pages. |
| `unreachable` | `array<string>` | Unreachable resources, if any. |

### `ListMessageBusesResponse` fields

| Field | Type | Description |
|---|---|---|
| `messageBuses` | `array<MessageBus>` | The requested message buses, up to the number specified in `page_size`. |
| `nextPageToken` | string | A page token that can be sent to `ListMessageBuses` to request the next page. If this is empty, then there are no more pages. |
| `unreachable` | `array<string>` | Unreachable resources, if any. |

### `ListPipelinesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A page token that can be sent to `ListPipelines` to request the next page. If this is empty, then there are no more pages. |
| `pipelines` | `array<Pipeline>` | The requested pipelines, up to the number specified in `page_size`. |
| `unreachable` | `array<string>` | Unreachable resources, if any. |

### `ListProvidersResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A page token that can be sent to `ListProviders` to request the next page. If this is empty, then there are no more pages. |
| `providers` | `array<Provider>` | The requested providers, up to the number specified in `page_size`. |
| `unreachable` | `array<string>` | Unreachable resources, if any. |

### `ListTriggersResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A page token that can be sent to `ListTriggers` to request the next page. If this is empty, then there are no more pages. |
| `triggers` | `array<Trigger>` | The requested triggers, up to the number specified in `page_size`. |
| `unreachable` | `array<string>` | Unreachable resources, if any. |

### `Location` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | The friendly name for this location, typically a nearby city name. For example, "Tokyo". |
| `labels` | `map<string, string>` | Cross-service attributes for the location. For example {"cloud.googleapis.com/region": "us-east1"} |
| `locationId` | string | The canonical id for this location. For example: `"us-east1"`. |
| `metadata` | `map<string, any>` | Service-specific metadata. For example the available capacity at the given location. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | Resource name for the location, which may vary between implementations. For example: `"projects/example-project/locations/us-east1"` |

### `LoggingConfig` fields

| Field | Type | Description |
|---|---|---|
| `logSeverity` | string enum | Optional. The minimum severity of logs that will be sent to Stackdriver/Platform Telemetry. Logs at severitiy ≥ this value will be sent, unless it is NONE. Values: `LOG_SEVERITY_UNSPECIFIED`, `NONE`, `DEBUG`, `INFO`, `NOTICE`, `WARNING`, `ERROR`, `CRITICAL`, `ALERT`, `EMERGENCY`. |

### `MessageBus` fields

| Field | Type | Description |
|---|---|---|
| `annotations` | `map<string, string>` | Optional. Resource annotations. |
| `createTime` | string (google-datetime) | Output only. The creation time. |
| `cryptoKeyName` | string | Optional. Resource name of a KMS crypto key (managed by the user) used to encrypt/decrypt their event data. It must match the pattern `projects/*/locations/*/keyRings/*/cryptoKeys/*`. |
| `displayName` | string | Optional. Resource display name. |
| `etag` | string | Output only. This checksum is computed by the server based on the value of other fields, and might be sent only on update and delete requests to ensure that the client has an up-to-date value before proceeding. |
| `labels` | `map<string, string>` | Optional. Resource labels. |
| `loggingConfig` | LoggingConfig | Optional. Config to control Platform logging for the Message Bus. This log configuration is applied to the Message Bus itself, and all the Enrollments attached to it. |
| `name` | string | Identifier. Resource name of the form projects/{project}/locations/{location}/messageBuses/{message_bus} |
| `uid` | string | Output only. Server assigned unique identifier for the channel. The value is a UUID4 string and guaranteed to remain unchanged until the resource is deleted. |
| `updateTime` | string (google-datetime) | Output only. The last-modified time. |

### `NetworkConfig` fields

| Field | Type | Description |
|---|---|---|
| `networkAttachment` | string | Required. Name of the NetworkAttachment that allows access to the customer's VPC. Format: `projects/{PROJECT_ID}/regions/{REGION}/networkAttachments/{NETWORK_ATTACHMENT_NAME}` |

### `OperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `apiVersion` | string | Output only. API version used to start the operation. |
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `requestedCancellation` | boolean | Output only. Identifies whether the user has requested cancellation of the operation. Operations that have successfully been cancelled have Operation.error value with a google.rpc.Status.code of 1, corresponding to `Code.CANCELLED`. |
| `statusMessage` | string | Output only. Human-readable status of the operation, if any. |
| `target` | string | Output only. Server-defined resource path for the target of the operation. |
| `verb` | string | Output only. Name of the verb executed by the operation. |

### `OrganizationSubscription` fields

| Field | Type | Description |
|---|---|---|
| `enabled` | boolean | Required. Enable org level subscription. |

### `Pipeline` fields

| Field | Type | Description |
|---|---|---|
| `annotations` | `map<string, string>` | Optional. User-defined annotations. See https://google.aip.dev/128#annotations. |
| `createTime` | string (google-datetime) | Output only. The creation time. A timestamp in RFC3339 UTC "Zulu" format, with nanosecond resolution and up to nine fractional digits. Examples: "2014-10-02T15:01:23Z" and "2014-10-02T15:01:23.045123456Z". |
| `cryptoKeyName` | string | Optional. Resource name of a KMS crypto key (managed by the user) used to encrypt/decrypt the event data. If not set, an internal Google-owned key will be used to encrypt messages. It must match the pattern "projects/{project}/locations/{location}/keyRings/{keyring}/cryptoKeys/{key}". |
| `destinations` | `array<GoogleCloudEventarcV1PipelineDestination>` | Required. List of destinations to which messages will be forwarded. Currently, exactly one destination is supported per Pipeline. |
| `displayName` | string | Optional. Display name of resource. |
| `etag` | string | Output only. This checksum is computed by the server based on the value of other fields, and might be sent only on create requests to ensure that the client has an up-to-date value before proceeding. |
| `inputPayloadFormat` | GoogleCloudEventarcV1PipelineMessagePayloadFormat | Optional. The payload format expected for the messages received by the Pipeline. If input_payload_format is set then any messages not matching this format will be treated as persistent errors. If input_payload_format is not set, then the message data will be treated as an opaque binary and no output format can be set on the Pipeline through the Pipeline.Destination.output_payload_format field. Any Mediations on the Pipeline that involve access to the data field will fail as persistent errors. |
| `labels` | `map<string, string>` | Optional. User labels attached to the Pipeline that can be used to group resources. An object containing a list of "key": value pairs. Example: { "name": "wrench", "mass": "1.3kg", "count": "3" }. |
| `loggingConfig` | LoggingConfig | Optional. Config to control Platform Logging for Pipelines. |
| `mediations` | `array<GoogleCloudEventarcV1PipelineMediation>` | Optional. List of mediation operations to be performed on the message. Currently, only one Transformation operation is allowed in each Pipeline. |
| `name` | string | Identifier. The resource name of the Pipeline. Must be unique within the location of the project and must be in `projects/{project}/locations/{location}/pipelines/{pipeline}` format. |
| `retryPolicy` | GoogleCloudEventarcV1PipelineRetryPolicy | Optional. The retry policy to use in the pipeline. |
| `satisfiesPzs` | boolean | Output only. Whether or not this Pipeline satisfies the requirements of physical zone separation |
| `uid` | string | Output only. Server-assigned unique identifier for the Pipeline. The value is a UUID4 string and guaranteed to remain unchanged until the resource is deleted. |
| `updateTime` | string (google-datetime) | Output only. The last-modified time. A timestamp in RFC3339 UTC "Zulu" format, with nanosecond resolution and up to nine fractional digits. Examples: "2014-10-02T15:01:23Z" and "2014-10-02T15:01:23.045123456Z". |

### `Policy` fields

| Field | Type | Description |
|---|---|---|
| `auditConfigs` | `array<AuditConfig>` | Specifies cloud audit logging configuration for this policy. |
| `bindings` | `array<Binding>` | Associates a list of `members`, or principals, with a `role`. Optionally, may specify a `condition` that determines how and when the `bindings` are applied. Each of the `bindings` must contain at least one principal. The `bindings` in a `Policy` can refer to up to 1,500 principals; up to 250 of these principals can be Google groups. Each occurrence of a principal counts towards these limits. For example, if the `bindings` grant 50 different roles to `user:alice@example.com`, and not to any other principal, then you can add another 1,450 principals to the `bindings` in the `Policy`. |
| `etag` | string (byte) | `etag` is used for optimistic concurrency control as a way to help prevent simultaneous updates of a policy from overwriting each other. It is strongly suggested that systems make use of the `etag` in the read-modify-write cycle to perform policy updates in order to avoid race conditions: An `etag` is returned in the response to `getIamPolicy`, and systems are expected to put that etag in the request to `setIamPolicy` to ensure that their change will be applied to the same version of the policy. \*\*Important:\*\* If you use IAM Conditions, you must include the `etag` field whenever you call `setIamPolicy`. If you omit this field, then IAM allows you to overwrite a version `3` policy with a version `1` policy, and all of the conditions in the version `3` policy are lost. |
| `version` | integer (int32) | Specifies the format of the policy. Valid values are `0`, `1`, and `3`. Requests that specify an invalid value are rejected. Any operation that affects conditional role bindings must specify version `3`. This requirement applies to the following operations: \* Getting a policy that includes a conditional role binding \* Adding a conditional role binding to a policy \* Changing a conditional role binding in a policy \* Removing any role binding, with or without a condition, from a policy that includes conditions \*\*Important:\*\* If you use IAM Conditions, you must include the `etag` field whenever you call `setIamPolicy`. If you omit this field, then IAM allows you to overwrite a version `3` policy with a version `1` policy, and all of the conditions in the version `3` policy are lost. If a policy does not include any conditions, operations on that policy may specify any valid version or leave the field unset. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `ProjectSubscriptions` fields

| Field | Type | Description |
|---|---|---|
| `list` | `array<string>` | Required. A list of projects to receive events from. All the projects must be in the same org. The listed projects should have the format project/{identifier} where identifier can be either the project id for project number. A single list may contain both formats. At most 100 projects can be listed. |

### `Provider` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Output only. Human friendly name for the Provider. For example "Cloud Storage". |
| `eventTypes` | `array<EventType>` | Output only. Event types for this provider. |
| `name` | string | Output only. In `projects/{project}/locations/{location}/providers/{provider_id}` format. |

### `Pubsub` fields

| Field | Type | Description |
|---|---|---|
| `subscription` | string | Output only. The name of the Pub/Sub subscription created and managed by Eventarc as a transport for the event delivery. Format: `projects/{PROJECT_ID}/subscriptions/{SUBSCRIPTION_NAME}`. |
| `topic` | string | Optional. The name of the Pub/Sub topic created and managed by Eventarc as a transport for the event delivery. Format: `projects/{PROJECT_ID}/topics/{TOPIC_NAME}`. You can set an existing topic for triggers of the type `google.cloud.pubsub.topic.v1.messagePublished`. The topic you provide here is not deleted by Eventarc at trigger deletion. |

### `RetryPolicy` fields

| Field | Type | Description |
|---|---|---|
| `maxAttempts` | integer (int32) | Optional. The maximum number of delivery attempts for any message. The only valid value is 1. |

### `SetIamPolicyRequest` fields

| Field | Type | Description |
|---|---|---|
| `policy` | Policy | REQUIRED: The complete policy to be applied to the `resource`. The size of the policy is limited to a few 10s of KB. An empty policy is a valid policy but certain Google Cloud services (such as Projects) might reject them. |
| `updateMask` | string (google-fieldmask) | OPTIONAL: A FieldMask specifying which fields of the policy to modify. Only the fields in the mask will be modified. If no mask is provided, the following default mask is used: `paths: "bindings, etag"` |

### `StateCondition` fields

| Field | Type | Description |
|---|---|---|
| `code` | string enum | The canonical code of the condition. Values: `OK`, `CANCELLED`, `UNKNOWN`, `INVALID_ARGUMENT`, `DEADLINE_EXCEEDED`, `NOT_FOUND`, `ALREADY_EXISTS`, `PERMISSION_DENIED`, `UNAUTHENTICATED`, `RESOURCE_EXHAUSTED`, `FAILED_PRECONDITION`, `ABORTED`, `OUT_OF_RANGE`, `UNIMPLEMENTED`, `INTERNAL`, `UNAVAILABLE`, `DATA_LOSS`. |
| `message` | string | Human-readable message. |

### `TestIamPermissionsRequest` fields

| Field | Type | Description |
|---|---|---|
| `permissions` | `array<string>` | The set of permissions to check for the `resource`. Permissions with wildcards (such as `*` or `storage.*`) are not allowed. For more information see IAM Overview (https://cloud.google.com/iam/docs/overview#permissions). |

### `TestIamPermissionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `permissions` | `array<string>` | A subset of `TestIamPermissionsRequest.permissions` that the caller is allowed (request type name corrected; see Notes). |

### `Transport` fields

| Field | Type | Description |
|---|---|---|
| `pubsub` | Pubsub | The Pub/Sub topic and subscription used by Eventarc as a transport intermediary. |

### `Trigger` fields

| Field | Type | Description |
|---|---|---|
| `channel` | string | Optional. The name of the channel associated with the trigger in `projects/{project}/locations/{location}/channels/{channel}` format. You must provide a channel to receive events from Eventarc SaaS partners. |
| `conditions` | `map<string, StateCondition>` | Output only. The reason(s) why a trigger is in FAILED state. |
| `createTime` | string (google-datetime) | Output only. The creation time. |
| `destination` | Destination | Required. Destination specifies where the events should be sent to. |
| `etag` | string | Output only. This checksum is computed by the server based on the value of other fields, and might be sent only on create requests to ensure that the client has an up-to-date value before proceeding. |
| `eventDataContentType` | string | Optional. EventDataContentType specifies the type of payload in MIME format that is expected from the CloudEvent data field. This is set to `application/json` if the value is not defined. |
| `eventFilters` | `array<EventFilter>` | Optional. Unordered list. The list of filters that applies to event attributes. Only events that match all the provided filters are sent to the destination. |
| `labels` | `map<string, string>` | Optional. User labels attached to the triggers that can be used to group resources. |
| `name` | string | Required. The resource name of the trigger. Must be unique within the location of the project and must be in `projects/{project}/locations/{location}/triggers/{trigger}` format. |
| `retryPolicy` | RetryPolicy | Optional. The retry policy to use in the Trigger. If unset, event delivery will be retried for up to 24 hours by default: https://cloud.google.com/eventarc/docs/retry-events |
| `satisfiesPzs` | boolean | Output only. Whether or not this Trigger satisfies the requirements of physical zone separation |
| `serviceAccount` | string | Optional. The IAM service account email associated with the trigger. The service account represents the identity of the trigger. The `iam.serviceAccounts.actAs` permission must be granted on the service account to allow a principal to impersonate the service account. For more information, see the Roles and permissions page specific to the trigger destination. |
| `transport` | Transport | Optional. To deliver messages, Eventarc might use other Google Cloud products as a transport intermediary. This field contains a reference to that transport intermediary. This information can be used for debugging purposes. |
| `uid` | string | Output only. Server-assigned unique identifier for the trigger. The value is a UUID4 string and guaranteed to remain unchanged until the resource is deleted. |
| `updateTime` | string (google-datetime) | Output only. The last-modified time. |

## Notes

- Generated from the Discovery document(s) v1 of `eventarc` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/eventarc.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261002) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/eventarc.v1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Adapted from the Discovery document: the JSON and YAML examples of the `Policy` description grant `roles/resourcemanager.organizationAdmin` to `domain:google.com`, a real domain; this page writes that member as `domain:example.com`, a domain reserved for examples (RFC 2606). The examples show the policy format only: do not apply them as they are, and grant each principal only the narrowest role it needs on the target resource.
- Adapted from the Discovery document: the `AuditConfig` description embeds an "Example Policy with multiple AuditConfigs" in one line with the proto field names (`audit_configs`, `audit_log_configs`, `log_type`, `exempted_members`); this page shows it as a JSON block of a `Policy` with the REST JSON (camelCase) field names; the values are unchanged.
- Corrected from the Discovery document: the JSON example in the `Policy` description (the `google.iam.v1` text shared by the IAM methods) has a trailing comma after the `condition.expression` value (`"expression": "request.time < timestamp('2020-10-01T00:00:00.000Z')", } }`), which is not valid JSON; the same comma is in the proto comment. This page shows the example as a JSON block without that comma. The Discovery text of the YAML example has lost its line breaks and indentation, so the YAML block is taken from the proto comment (`google/iam/v1/policy.proto`, https://github.com/googleapis/googleapis/blob/5ce024537af135bb2a0d3228072dd660047956aa/google/iam/v1/policy.proto, commit `5ce0245`, retrieved 2026-11-21).
- Corrected from the official docs (the Discovery text above is verbatim): the `serviceAccount` descriptions of the `OAuthToken` and `OidcToken` schemas say the Eventarc service agents must have "roles/roles/iam.serviceAccountTokenCreator"; the role is `roles/iam.serviceAccountTokenCreator` (Service Account Token Creator), with `roles/` once.
- Corrected from the official docs (the Discovery text above is verbatim): the `ChannelConnection.channel` description gives the format `projects/{project}/location/{location}/channels/{channel_id}`; the collection is `locations` (plural): the eventarc.v1 Discovery path pattern for channels is `projects/[^/]+/locations/[^/]+/channels/[^/]+`, so the value has the form `projects/{project}/locations/{location}/channels/{channel_id}`.
- Corrected from the official docs (the Discovery text above is verbatim): the `GoogleApiSource.destination` description gives the format `projects/{PROJECT_ID}/locations/{region}/messagesBuses/{MESSAGE_BUS_ID)`; the collection is `messageBuses` (the eventarc.v1 Discovery path pattern is `projects/[^/]+/locations/[^/]+/messageBuses/[^/]+`) and the closing brace is `}`, so the value has the form `projects/{PROJECT_ID}/locations/{region}/messageBuses/{MESSAGE_BUS_ID}`.
- Corrected from the official docs (the Discovery text above is verbatim): the `GoogleCloudEventarcV1PipelineDestination.topic` description gives the format `projects/{project}/locations/{location}/topics/{topic}`; a Pub/Sub topic name has no location segment: the pubsub.v1 Discovery path pattern is `projects/[^/]+/topics/[^/]+`, the `Channel.pubsubTopic` description in the same document gives `projects/{project}/topics/{topic_id}`, and `gcloud eventarc pipelines create --destinations=pubsub_topic=...` (gcloud 593.0.0, `googlecloudsdk/api_lib/eventarc/pipelines.py`) builds `projects/{project}/topics/{topic}`. The value has the form `projects/{project}/topics/{topic}`.
- Corrected from the official docs (the Discovery text above is verbatim): the `Enrollment.destination` description gives the format `projects/{PROJECT_ID}/locations/{region}/pipelines/{PIPELINE_ID)`; the closing brace is `}` (the eventarc.v1 Discovery path pattern is `projects/[^/]+/locations/[^/]+/pipelines/[^/]+`), so the value has the form `projects/{PROJECT_ID}/locations/{region}/pipelines/{PIPELINE_ID}`.
- Corrected from the Discovery document: the `AuditLogConfig` description gives the example `{ "audit_log_configs": [ { "log_type": "DATA_READ", "exempted_members": [ "user:jose@example.com" ] }, { "log_type": "DATA_WRITE" } ] }`, which is the `auditLogConfigs` array of the parent `AuditConfig` written with proto field names, not an `AuditLogConfig` value; the `AuditLogConfig` example above shows the two array elements as `AuditLogConfig` values with the REST JSON (camelCase) field names `logType` and `exemptedMembers` (a whole `AuditConfig` with the same values in REST JSON: `{ "service": "allServices", "auditLogConfigs": [ { "logType": "DATA_READ", "exemptedMembers": [ "user:jose@example.com" ] }, { "logType": "DATA_WRITE" } ] }`).
- Corrected from the Discovery document: the `TestIamPermissionsResponse.permissions` description reads "A subset of `TestPermissionsRequest.permissions` that the caller is allowed."; the same text is in the `google.iam.v1` proto, where the request message of `TestIamPermissions` is `TestIamPermissionsRequest` (`google/iam/v1/iam_policy.proto`, https://github.com/googleapis/googleapis/blob/5ce024537af135bb2a0d3228072dd660047956aa/google/iam/v1/iam_policy.proto, commit `5ce0245`, retrieved 2026-11-21).
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Source: https://eventarc.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
