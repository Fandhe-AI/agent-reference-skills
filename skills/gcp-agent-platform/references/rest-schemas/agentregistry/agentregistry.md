---
source:
  - https://agentregistry.googleapis.com/$discovery/rest?version=v1
  - https://agentregistry.googleapis.com/$discovery/rest?version=v1alpha
---

# Agent Registry API message schemas (agentregistry)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/agentregistry/`.

### `A2ASkill`

- Represents the skills of an Agent.
- Version: v1 (same fields in v1alpha)

### `Agent`

- Represents an Agent. "A2A" below refers to the Agent-to-Agent protocol.
- Version: v1 (same fields in v1alpha)

### `AgentSpec`

- The spec of the agent.
- Version: v1 (same fields in v1alpha)

### `AiApplication`

- Represents an AI Application.
- Version: v1 (same fields in v1alpha)

### `Annotations`

- Annotations describing the characteristics and behavior of a tool or operation.
- Version: v1 (same fields in v1alpha)

### `ApplicationProperties`

- Additional system properties of an Application.
- Version: v1 (same fields in v1alpha)

### `ArchiveUploadSource`

- Direct write-only raw archive payload upload.
- Version: v1 (same fields in v1alpha)

### `Attributes`

- Consumer provided attributes.
- Version: v1 (same fields in v1alpha)

### `AuthProviderBinding`

- The AuthProvider of the Binding.
- Version: v1 (same fields in v1alpha)

### `Binding`

- Represents a user-defined Binding.
- Version: v1 (same fields in v1alpha)

### `CancelOperationRequest`

- The request message for Operations.CancelOperation.
- Version: v1 (same fields in v1alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Card`

- Full Agent Card payload, often obtained from the A2A Agent Card.
- Version: v1 (same fields in v1alpha)

### `Channel`

- Separate message to accommodate custom formats across IRC and Slack.
- Version: v1alpha

### `ContactInfo`

- Contact information of stakeholders.
- Version: v1

### `ContactInfo` (v1alpha)

- Contact information of stakeholders.
- Version: v1alpha

### `Criticality`

- Criticality of the Application, Service, or Workload
- Version: v1

### `Criticality` (v1alpha)

- Criticality of the Application, Service, or Workload
- Version: v1alpha

### `Empty`

- A generic empty message that you can re-use to avoid defining duplicated empty messages in your APIs. A typical example is to use it as the request or the response type of an API method. For instance: service Foo { rpc Bar(google.protobuf.Empty) returns (google.protobuf.Empty); }
- Version: v1 (same fields in v1alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Endpoint`

- Represents an Endpoint.
- Version: v1 (same fields in v1alpha)

### `EndpointSpec`

- The spec of the endpoint.
- Version: v1 (same fields in v1alpha)

### `Environment`

- Environment of the Application, Service, or Workload
- Version: v1

### `Environment` (v1alpha)

- Environment of the Application, Service, or Workload
- Version: v1alpha

### `Expr`

- Represents a textual expression in the Common Expression Language (CEL) syntax. CEL is a C-like expression language. The syntax and semantics of CEL are documented at https://github.com/google/cel-spec. Example (Comparison): title: "Summary size limit" description: "Determines if a summary is less than 100 chars" expression: "document.summary.size() < 100" Example (Equality): title: "Requestor is owner" description: "Determines if requestor is the document owner" expression: "document.owner == request.auth.claims.email" Example (Logic): title: "Public documents" description: "Determine whether the document should be publicly visible" expression: "document.type != 'private' && document.type != 'internal'" Example (Data Manipulation): title: "Notification string" description: "Create a notification string with a timestamp." expression: "'New message received at ' + string(document.create_time)" The exact variables and functions that may be referenced within an expression are determined by the service that evaluates it. See the service documentation for additional information.
- Version: v1 (same fields in v1alpha)

### `ExtendedMetadata`

- Additional metadata for a Service or Workload.
- Version: v1 (same fields in v1alpha)

### `FetchAvailableBindingsResponse`

- Message for response to fetching available Bindings.
- Version: v1 (same fields in v1alpha)

### `File`

- File location of the finding.
- Version: v1 (same fields in v1alpha)

### `Finding`

- Represents a security Finding.
- Version: v1 (same fields in v1alpha)

### `Frontmatter`

- Structured metadata attributes extracted from the package's local SKILL.md frontmatter.
- Version: v1 (same fields in v1alpha)

### `GcsSource`

- Specifications for Cloud Storage objects.
- Version: v1 (same fields in v1alpha)

### `GoogleIamV1AuditConfig`

- Specifies the audit configuration for a service. The configuration determines which permission types are logged, and what identities, if any, are exempted from logging. An AuditConfig must have one or more AuditLogConfigs. If there are AuditConfigs for both `allServices` and a specific service, the union of the two AuditConfigs is used for that service: the log_types specified in each AuditConfig are enabled, and the exempted_members in each AuditLogConfig are exempted. The `Policy` example of this description is shown below with the REST JSON field names. For sampleservice, this policy enables DATA_READ, DATA_WRITE and ADMIN_READ logging. It also exempts `jose@example.com` from DATA_READ logging, and `aliya@example.com` from DATA_WRITE logging.
- Version: v1 (same fields in v1alpha)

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

### `GoogleIamV1AuditLogConfig`

- Provides the configuration for logging a type of permissions. Example (two `AuditLogConfig` values, the elements of `auditLogConfigs` in an `AuditConfig`, with REST JSON field names; example corrected, see Notes): `{ "logType": "DATA_READ", "exemptedMembers": [ "user:jose@example.com" ] }` and `{ "logType": "DATA_WRITE" }`. This enables 'DATA_READ' and 'DATA_WRITE' logging, while exempting jose@example.com from DATA_READ logging.
- Version: v1 (same fields in v1alpha)

### `GoogleIamV1Binding`

- Associates `members`, or principals, with a `role`.
- Version: v1 (same fields in v1alpha)

### `GoogleIamV1Policy`

- An Identity and Access Management (IAM) policy, which specifies access controls for Google Cloud resources. A `Policy` is a collection of `bindings`. A `binding` binds one or more `members`, or principals, to a single `role`. Principals can be user accounts, service accounts, Google groups, and domains (such as G Suite). A `role` is a named list of permissions; each `role` can be an IAM predefined role or a user-created custom role. For some types of Google Cloud resources, a `binding` can also specify a `condition`, which is a logical expression that allows access to a resource only if the expression evaluates to `true`. A condition can add constraints based on attributes of the request, the resource, or both. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). The JSON and YAML examples of this description are shown below. For a description of IAM and its features, see the IAM documentation (https://cloud.google.com/iam/docs/).
- Version: v1 (same fields in v1alpha)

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

### `GoogleIamV1SetIamPolicyRequest`

- Request message for `SetIamPolicy` method.
- Version: v1 (same fields in v1alpha)

### `GoogleIamV1TestIamPermissionsRequest`

- Request message for `TestIamPermissions` method.
- Version: v1 (same fields in v1alpha)

### `GoogleIamV1TestIamPermissionsResponse`

- Response message for `TestIamPermissions` method.
- Version: v1 (same fields in v1alpha)

### `Interface`

- Represents the connection details for an Agent or MCP Server.
- Version: v1 (same fields in v1alpha)

### `ListAgentsResponse`

- Message for response to listing Agents
- Version: v1 (same fields in v1alpha)

### `ListAiApplicationAgentsResponse`

- Message for response to listing Agents under an AI Application.
- Version: v1 (same fields in v1alpha)

### `ListAiApplicationEndpointsResponse`

- Message for response to listing Endpoints under an AI Application.
- Version: v1 (same fields in v1alpha)

### `ListAiApplicationMcpServersResponse`

- Message for response to listing McpServers under an AI Application.
- Version: v1 (same fields in v1alpha)

### `ListAiApplicationsResponse`

- Message for response to listing AiApplications.
- Version: v1 (same fields in v1alpha)

### `ListBindingsResponse`

- Message for response to listing Bindings
- Version: v1 (same fields in v1alpha)

### `ListEndpointsResponse`

- Message for response to listing Endpoints
- Version: v1 (same fields in v1alpha)

### `ListFindingsResponse`

- Message for response to listing Findings.
- Version: v1 (same fields in v1alpha)

### `ListLocationsResponse`

- The response message for Locations.ListLocations.
- Version: v1 (same fields in v1alpha)

### `ListMcpServersResponse`

- Message for response to listing McpServers
- Version: v1 (same fields in v1alpha)

### `ListOperationsResponse`

- The response message for Operations.ListOperations.
- Version: v1 (same fields in v1alpha)

### `ListPublishersResponse`

- Response listing Publishers.
- Version: v1 (same fields in v1alpha)

### `ListServicesResponse`

- Message for response to listing Services
- Version: v1 (same fields in v1alpha)

### `ListSkillRevisionsResponse`

- Response listing Revisions.
- Version: v1 (same fields in v1alpha)

### `ListSkillsResponse`

- Response structure listing logical Skills.
- Version: v1 (same fields in v1alpha)

### `Location`

- A resource that represents a Google Cloud location.
- Version: v1 (same fields in v1alpha)

### `McpServer`

- Represents an MCP (Model Context Protocol) Server.
- Version: v1 (same fields in v1alpha)

### `McpServerSpec`

- The spec of the MCP Server.
- Version: v1 (same fields in v1alpha)

### `Operation`

- This resource represents a long-running operation that is the result of a network API call.
- Version: v1 (same fields in v1alpha)

### `OperationMetadata`

- Represents the metadata of the long-running operation.
- Version: v1 (same fields in v1alpha)

### `Protocol`

- Represents the protocol of an Agent.
- Version: v1 (same fields in v1alpha)

### `Publisher`

- Represents a verified Publisher of Skills. Prepopulated publishers include `publishers/cloud.google.com` and `publishers/workspace.google.com`.
- Version: v1 (same fields in v1alpha)

### `ScanResult`

- Scan result of the skill revision.
- Version: v1 (same fields in v1alpha)

### `ScanningConfig`

- Configuration for scanning of the skill.
- Version: v1 (same fields in v1alpha)

### `SearchAgentsRequest`

- Message for searching Agents
- Version: v1 (same fields in v1alpha)

### `SearchAgentsResponse`

- Message for response to searching Agents
- Version: v1 (same fields in v1alpha)

### `SearchMcpServersRequest`

- Message for searching MCP Servers
- Version: v1 (same fields in v1alpha)

### `SearchMcpServersResponse`

- Message for response to searching MCP Servers
- Version: v1 (same fields in v1alpha)

### `SearchSkillsRequest`

- Requesting a deep search of Skills.
- Version: v1 (same fields in v1alpha)

### `SearchSkillsResponse`

- Response listing searched Skills.
- Version: v1 (same fields in v1alpha)

### `Service`

- Represents a user-defined Service.
- Version: v1 (same fields in v1alpha)

### `Skill`

- Represents an Executable Agent Skill or a Composite Tool Suite (Bundle). Sibling resource with Agent and McpServer under agentregistry.googleapis.com.
- Version: v1 (same fields in v1alpha)

### `SkillEncryptionSpec`

- Once the SkillEncryptionSpec is configured, new Skill payloads are protected using the provided customer-managed encryption key instead of a Google-managed encryption key. SkillEncryptionSpec cannot be set if any Skills have already been created in the project and location.
- Version: v1 (same fields in v1alpha)

### `SkillRevision`

- Represents an immutable, versioned snapshot of a Skill package.
- Version: v1 (same fields in v1alpha)

### `Source`

- The source of the Binding.
- Version: v1 (same fields in v1alpha)

### `Status`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v1 (same fields in v1alpha)

### `Target`

- The target of the Binding.
- Version: v1 (same fields in v1alpha)

### `Tool`

- Represents a single tool provided by an MCP Server.
- Version: v1 (same fields in v1alpha)

### Shape of `A2ASkill`

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "description": "string",
  "examples": "array<string>",
  "id": "string",
  "name": "string",
  "tags": "array<string>"
}
```

### Example `A2ASkill` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "description": "",
  "examples": [],
  "id": "",
  "name": "",
  "tags": []
}
```

## Options / Props

### `A2ASkill` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Output only. A more detailed description of the skill. |
| `examples` | `array<string>` | Output only. Example prompts or scenarios this skill can handle. |
| `id` | string | Output only. A unique identifier for the agent's skill. |
| `name` | string | Output only. A human-readable name for the agent's skill. |
| `tags` | `array<string>` | Output only. Keywords describing the skill. |

### `Agent` fields

| Field | Type | Description |
|---|---|---|
| `agentId` | string | Output only. A stable, globally unique identifier for agents. |
| `attributes` | `map<string, map<string, any>>` | Output only. Attributes of the Agent. Valid values: \* `agentregistry.googleapis.com/system/Framework`: {"framework": "google-adk"} - the agent framework used to develop the Agent. Example values: "google-adk", "langchain", "custom". \* `agentregistry.googleapis.com/system/RuntimeIdentity`: {"principal": "principal://..."} - the runtime identity associated with the Agent. \* `agentregistry.googleapis.com/system/RuntimeReference`: {"uri": "//..."} - the URI of the underlying resource hosting the Agent, for example, the Reasoning Engine URI. |
| `card` | Card | Output only. Full Agent Card payload, when available. |
| `createTime` | string (google-datetime) | Output only. Create time. |
| `description` | string | Output only. The description of the Agent, often obtained from the A2A Agent Card. Empty if Agent Card has no description. |
| `displayName` | string | Output only. The display name of the agent, often obtained from the A2A Agent Card. |
| `location` | string | Output only. The location where agent is hosted. The value is defined by the hosting environment (i.e. cloud provider). |
| `name` | string | Identifier. The resource name of an Agent. Format: `projects/{project}/locations/{location}/agents/{agent}`. |
| `protocols` | `array<Protocol>` | Output only. The connection details for the Agent. |
| `skills` | `array<A2ASkill>` | Output only. Skills the agent possesses, often obtained from the A2A Agent Card. |
| `uid` | string | Output only. A universally unique identifier for the Agent. |
| `updateTime` | string (google-datetime) | Output only. Update time. |
| `version` | string | Output only. The version of the Agent, often obtained from the A2A Agent Card. Empty if Agent Card has no version or agent is not an A2A Agent. |

### `AgentSpec` fields

| Field | Type | Description |
|---|---|---|
| `content` | `map<string, any>` | Optional. The content of the Agent spec in the JSON format. This payload is validated against the schema for the specified type. The content size is limited to `10KB`. |
| `type` | string enum | Required. Immutable. The type of the agent spec content. Values: `TYPE_UNSPECIFIED`, `NO_SPEC`, `A2A_AGENT_CARD`. |

### `AiApplication` fields

| Field | Type | Description |
|---|---|---|
| `applicationProperties` | ApplicationProperties | Output only. Properties of an underlying cloud resource that can comprise an AI Application. |
| `attributes` | Attributes | Optional. Consumer provided attributes. |
| `createTime` | string (google-datetime) | Output only. Creation time. |
| `description` | string | Optional. User-defined description of the AI Application. |
| `displayName` | string | Optional. User-defined name for the AI Application. |
| `name` | string | Identifier. Resource name of the AI Application. Format: `projects/{project}/locations/{location}/aiApplications/{ai_application}` |
| `state` | string enum | Output only. The current state of the AI Application. Values: `STATE_UNSPECIFIED`, `CREATING`, `ACTIVE`, `DELETING`. |
| `uid` | string | Output only. Universally unique identifier (UUID4) for the AI Application. |
| `updateTime` | string (google-datetime) | Output only. Last update time. |

### `Annotations` fields

| Field | Type | Description |
|---|---|---|
| `destructiveHint` | boolean | Output only. If true, the tool may perform destructive updates to its environment. If false, the tool performs only additive updates. NOTE: This property is meaningful only when `read_only_hint == false` Default: true |
| `idempotentHint` | boolean | Output only. If true, calling the tool repeatedly with the same arguments will have no additional effect on its environment. NOTE: This property is meaningful only when `read_only_hint == false` Default: false |
| `openWorldHint` | boolean | Output only. If true, this tool may interact with an "open world" of external entities. If false, the tool's domain of interaction is closed. For example, the world of a web search tool is open, whereas that of a memory tool is not. Default: true |
| `readOnlyHint` | boolean | Output only. If true, the tool does not modify its environment. Default: false |
| `title` | string | Output only. A human-readable title for the tool. |

### `ApplicationProperties` fields

| Field | Type | Description |
|---|---|---|
| `extendedMetadata` | `map<string, ExtendedMetadata>` | Output only. Additional metadata specific to the App Hub application. The key is a string that identifies the type of metadata and the value is the metadata contents specific to that type. Key format: `apphub.googleapis.com/{metadataType}` |

### `ArchiveUploadSource` fields

| Field | Type | Description |
|---|---|---|
| `archiveContent` | string (byte) | Required. Input only. Write-only raw ZIP/TAR archive payload bytes containing the skill package. |

### `Attributes` fields

| Field | Type | Description |
|---|---|---|
| `businessOwners` | `array<ContactInfo>` (definitions by version: [`ContactInfo` (v1)](#contactinfo), [`ContactInfo` (v1alpha)](#contactinfo-v1alpha)) | Optional. Business team that ensures user needs are met and value is delivered |
| `criticality` | Criticality (definitions by version: [`Criticality` (v1)](#criticality), [`Criticality` (v1alpha)](#criticality-v1alpha)) | Optional. User-defined criticality information. |
| `developerOwners` | `array<ContactInfo>` (definitions by version: [`ContactInfo` (v1)](#contactinfo), [`ContactInfo` (v1alpha)](#contactinfo-v1alpha)) | Optional. Developer team that owns development and coding. |
| `environment` | Environment (definitions by version: [`Environment` (v1)](#environment), [`Environment` (v1alpha)](#environment-v1alpha)) | Optional. User-defined environment information. |
| `operatorOwners` | `array<ContactInfo>` (definitions by version: [`ContactInfo` (v1)](#contactinfo), [`ContactInfo` (v1alpha)](#contactinfo-v1alpha)) | Optional. Operator team that ensures runtime and operations. |

### `AuthProviderBinding` fields

| Field | Type | Description |
|---|---|---|
| `authProvider` | string | Required. The resource name of the target AuthProvider. Format: \* `projects/{project}/locations/{location}/authProviders/{auth_provider}` |
| `continueUri` | string | Optional. The continue URI of the AuthProvider. The URI is used to reauthenticate the user and finalize the managed OAuth flow. |
| `scopes` | `array<string>` | Optional. The list of OAuth2 scopes of the AuthProvider. |

### `Binding` fields

| Field | Type | Description |
|---|---|---|
| `authProviderBinding` | AuthProviderBinding | The binding for AuthProvider. |
| `createTime` | string (google-datetime) | Output only. Timestamp when this binding was created. |
| `description` | string | Optional. User-defined description of a Binding. Can have a maximum length of `2048` characters. |
| `displayName` | string | Optional. User-defined display name for the Binding. Can have a maximum length of `63` characters. |
| `name` | string | Required. Identifier. The resource name of the Binding. Format: `projects/{project}/locations/{location}/bindings/{binding}`. |
| `source` | Source | Optional. The source Agent of the Binding. |
| `target` | Target | Required. The target Agent Registry Resource of the Binding. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this binding was last updated. |

### `Card` fields

| Field | Type | Description |
|---|---|---|
| `content` | `map<string, any>` | Output only. The content of the agent card. |
| `type` | string enum | Output only. The type of agent card. Values: `TYPE_UNSPECIFIED`, `A2A_AGENT_CARD`. |

### `Channel` fields

| Field | Type | Description |
|---|---|---|
| `uri` | string | Required. URI of the channel. |

### `ContactInfo` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Optional. Contact's name. Can have a maximum length of 63 characters. |
| `email` | string | Required. Email address of the contacts. |

### `ContactInfo` (v1alpha) fields

| Field | Type | Description |
|---|---|---|
| `channel` | Channel | Optional. Communication channel of the contacts. |
| `displayName` | string | Optional. Contact's name. Can have a maximum length of 63 characters. |
| `email` | string | Required. Email address of the contacts. |

### `Criticality` fields

| Field | Type | Description |
|---|---|---|
| `type` | string enum | Required. Criticality Type. Values: `TYPE_UNSPECIFIED`, `MISSION_CRITICAL`, `HIGH`, `MEDIUM`, `LOW`. |

### `Criticality` (v1alpha) fields

| Field | Type | Description |
|---|---|---|
| `level` | string | Optional. Criticality level. Can contain only lowercase letters, numeric characters, underscores, and dashes. Can have a maximum length of 63 characters. Deprecated: Please refer to type instead. |
| `missionCritical` | boolean | Optional. Indicates mission-critical Application, Service, or Workload. Deprecated: Please refer to type instead. |
| `type` | string enum | Required. Criticality Type. Values: `TYPE_UNSPECIFIED`, `MISSION_CRITICAL`, `HIGH`, `MEDIUM`, `LOW`. |

### `Endpoint` fields

| Field | Type | Description |
|---|---|---|
| `attributes` | `map<string, map<string, any>>` | Output only. Attributes of the Endpoint. Valid values: \* `agentregistry.googleapis.com/system/RuntimeReference`: {"uri": "//..."} - the URI of the underlying resource hosting the Endpoint, for example, the GKE Deployment. |
| `createTime` | string (google-datetime) | Output only. Create time. |
| `description` | string | Output only. Description of an Endpoint. |
| `displayName` | string | Output only. Display name for the Endpoint. |
| `endpointId` | string | Output only. A stable, globally unique identifier for Endpoint. |
| `interfaces` | `array<Interface>` | Required. The connection details for the Endpoint. |
| `name` | string | Identifier. The resource name of the Endpoint. Format: `projects/{project}/locations/{location}/endpoints/{endpoint}`. |
| `updateTime` | string (google-datetime) | Output only. Update time. |

### `EndpointSpec` fields

| Field | Type | Description |
|---|---|---|
| `content` | `map<string, any>` | Optional. The content of the endpoint spec. Reserved for future use. |
| `type` | string enum | Required. Immutable. The type of the endpoint spec content. Values: `TYPE_UNSPECIFIED`, `NO_SPEC`. |

### `Environment` fields

| Field | Type | Description |
|---|---|---|
| `type` | string enum | Required. Environment Type. Values: `TYPE_UNSPECIFIED`, `PRODUCTION`, `STAGING`, `TEST`, `DEVELOPMENT`. |

### `Environment` (v1alpha) fields

| Field | Type | Description |
|---|---|---|
| `environment` | string | Optional. Environment name. Can contain only lowercase letters, numeric characters, underscores, and dashes. Can have a maximum length of 63 characters. Deprecated: Please refer to type instead. |
| `type` | string enum | Required. Environment Type. Values: `TYPE_UNSPECIFIED`, `PRODUCTION`, `STAGING`, `TEST`, `DEVELOPMENT`. |

### `Expr` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Optional. Description of the expression. This is a longer text which describes the expression, e.g. when hovered over it in a UI. |
| `expression` | string | Textual representation of an expression in Common Expression Language syntax. |
| `location` | string | Optional. String indicating the location of the expression for error reporting, e.g. a file name and a position in the file. |
| `title` | string | Optional. Title for the expression, i.e. a short string describing its purpose. This can be used e.g. in UIs which allow to enter the expression. |

### `ExtendedMetadata` fields

| Field | Type | Description |
|---|---|---|
| `metadataStruct` | `map<string, any>` | Output only. The metadata contents. |

### `FetchAvailableBindingsResponse` fields

| Field | Type | Description |
|---|---|---|
| `bindings` | `array<Binding>` | The list of Bindings. |
| `nextPageToken` | string | A token identifying a page of results the server should return. |

### `File` fields

| Field | Type | Description |
|---|---|---|
| `lineNumber` | string (int64) | Optional. Line number (1-based), or 0 if whole File / unknown. |
| `path` | string | Optional. Relative path of the file containing the finding. |

### `Finding` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Create time. |
| `detail` | string | Optional. Detailed description of the finding. |
| `files` | `array<File>` | Optional. File associated with the finding. |
| `findingClass` | string enum | Optional. Class of the finding. Values: `FINDING_CLASS_UNSPECIFIED`, `VULNERABILITY`, `SECRET`. |
| `name` | string | Identifier. Resource name of the Finding. Format: `projects/{project}/locations/{location}/findings/{finding}`. |
| `resource` | string | Optional. The resource that the finding is associated with. |
| `severity` | string enum | Optional. Severity of the finding. Values: `SEVERITY_UNSPECIFIED`, `SEVERITY_CRITICAL`, `SEVERITY_HIGH`, `SEVERITY_MEDIUM`, `SEVERITY_LOW`. |
| `uid` | string | Output only. Universally unique identifier (UUID4) for the Finding. |
| `updateTime` | string (google-datetime) | Output only. Update time. |

### `Frontmatter` fields

| Field | Type | Description |
|---|---|---|
| `compatibility` | string | Optional. Environmental dependencies or companion services. |
| `description` | string | Required. Functional description. |
| `license` | string | Optional. License. |
| `metadata` | `map<string, string>` | Optional. Extensible flattened map mapping custom tags, authors, and version parameters. |
| `name` | string | Required. The name of the skill. |

### `GcsSource` fields

| Field | Type | Description |
|---|---|---|
| `generation` | string (int64) | Optional. Cloud Storage object generation ID. If not specified, the latest generation is used. |
| `uri` | string | Required. Cloud Storage object URI. Format: `gs://{bucket_name}/{object_name}` |

### `GoogleIamV1AuditConfig` fields

| Field | Type | Description |
|---|---|---|
| `auditLogConfigs` | `array<GoogleIamV1AuditLogConfig>` | The configuration for logging of each type of permission. |
| `service` | string | Specifies a service that will be enabled for audit logging. For example, `storage.googleapis.com`, `cloudsql.googleapis.com`. `allServices` is a special value that covers all services. |

### `GoogleIamV1AuditLogConfig` fields

| Field | Type | Description |
|---|---|---|
| `exemptedMembers` | `array<string>` | Specifies the identities that do not cause logging for this type of permission. Follows the same format of Binding.members. |
| `logType` | string enum | The log type that this config enables. Values: `LOG_TYPE_UNSPECIFIED`, `ADMIN_READ`, `DATA_WRITE`, `DATA_READ`. |

### `GoogleIamV1Binding` fields

| Field | Type | Description |
|---|---|---|
| `condition` | Expr | The condition that is associated with this binding. If the condition evaluates to `true`, then this binding applies to the current request. If the condition evaluates to `false`, then this binding does not apply to the current request. However, a different role binding might grant the same role to one or more of the principals in this binding. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |
| `members` | `array<string>` | Specifies the principals requesting access for a Google Cloud resource. `members` can have the following values: \* `allUsers`: A special identifier that represents anyone who is on the internet; with or without a Google account. \* `allAuthenticatedUsers`: A special identifier that represents anyone who is authenticated with a Google account or a service account. Does not include identities that come from external identity providers (IdPs) through identity federation. \* `user:{emailid}`: An email address that represents a specific Google account. For example, `alice@example.com` . \* `serviceAccount:{emailid}`: An email address that represents a Google service account. For example, `my-other-app@appspot.gserviceaccount.com`. \* `serviceAccount:{projectid}.svc.id.goog[{namespace}/{kubernetes-sa}]`: An identifier for a Kubernetes service account (https://cloud.google.com/kubernetes-engine/docs/how-to/kubernetes-service-accounts). For example, `my-project.svc.id.goog[my-namespace/my-kubernetes-sa]`. \* `group:{emailid}`: An email address that represents a Google group. For example, `admins@example.com`. \* `domain:{domain}`: The G Suite domain (primary) that represents all the users of that domain. For example, `google.com` or `example.com`. \* `principal://iam.googleapis.com/locations/global/workforcePools/{pool_id}/subject/{subject_attribute_value}`: A single identity in a workforce identity pool. \* `principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/group/{group_id}`: All workforce identities in a group. \* `principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/attribute.{attribute_name}/{attribute_value}`: All workforce identities with a specific attribute value. \* `principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/*`: All identities in a workforce identity pool. \* `principal://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/subject/{subject_attribute_value}`: A single identity in a workload identity pool. \* `principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/group/{group_id}`: A workload identity pool group. \* `principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/attribute.{attribute_name}/{attribute_value}`: All identities in a workload identity pool with a certain attribute. \* `principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/*`: All identities in a workload identity pool. \* `deleted:user:{emailid}?uid={uniqueid}`: An email address (plus unique identifier) representing a user that has been recently deleted. For example, `alice@example.com?uid=123456789012345678901`. If the user is recovered, this value reverts to `user:{emailid}` and the recovered user retains the role in the binding. \* `deleted:serviceAccount:{emailid}?uid={uniqueid}`: An email address (plus unique identifier) representing a service account that has been recently deleted. For example, `my-other-app@appspot.gserviceaccount.com?uid=123456789012345678901`. If the service account is undeleted, this value reverts to `serviceAccount:{emailid}` and the undeleted service account retains the role in the binding. \* `deleted:group:{emailid}?uid={uniqueid}`: An email address (plus unique identifier) representing a Google group that has been recently deleted. For example, `admins@example.com?uid=123456789012345678901`. If the group is recovered, this value reverts to `group:{emailid}` and the recovered group retains the role in the binding. \* `deleted:principal://iam.googleapis.com/locations/global/workforcePools/{pool_id}/subject/{subject_attribute_value}`: Deleted single identity in a workforce identity pool. For example, `deleted:principal://iam.googleapis.com/locations/global/workforcePools/my-pool-id/subject/my-subject-attribute-value`. |
| `role` | string | Role that is assigned to the list of `members`, or principals. For example, `roles/viewer`, `roles/editor`, or `roles/owner`. For an overview of the IAM roles and permissions, see the IAM documentation (https://cloud.google.com/iam/docs/roles-overview). For a list of the available pre-defined roles, see here (https://cloud.google.com/iam/docs/understanding-roles). |

### `GoogleIamV1Policy` fields

| Field | Type | Description |
|---|---|---|
| `auditConfigs` | `array<GoogleIamV1AuditConfig>` | Specifies cloud audit logging configuration for this policy. |
| `bindings` | `array<GoogleIamV1Binding>` | Associates a list of `members`, or principals, with a `role`. Optionally, may specify a `condition` that determines how and when the `bindings` are applied. Each of the `bindings` must contain at least one principal. The `bindings` in a `Policy` can refer to up to 1,500 principals; up to 250 of these principals can be Google groups. Each occurrence of a principal counts towards these limits. For example, if the `bindings` grant 50 different roles to `user:alice@example.com`, and not to any other principal, then you can add another 1,450 principals to the `bindings` in the `Policy`. |
| `etag` | string (byte) | `etag` is used for optimistic concurrency control as a way to help prevent simultaneous updates of a policy from overwriting each other. It is strongly suggested that systems make use of the `etag` in the read-modify-write cycle to perform policy updates in order to avoid race conditions: An `etag` is returned in the response to `getIamPolicy`, and systems are expected to put that etag in the request to `setIamPolicy` to ensure that their change will be applied to the same version of the policy. \*\*Important:\*\* If you use IAM Conditions, you must include the `etag` field whenever you call `setIamPolicy`. If you omit this field, then IAM allows you to overwrite a version `3` policy with a version `1` policy, and all of the conditions in the version `3` policy are lost. |
| `version` | integer (int32) | Specifies the format of the policy. Valid values are `0`, `1`, and `3`. Requests that specify an invalid value are rejected. Any operation that affects conditional role bindings must specify version `3`. This requirement applies to the following operations: \* Getting a policy that includes a conditional role binding \* Adding a conditional role binding to a policy \* Changing a conditional role binding in a policy \* Removing any role binding, with or without a condition, from a policy that includes conditions \*\*Important:\*\* If you use IAM Conditions, you must include the `etag` field whenever you call `setIamPolicy`. If you omit this field, then IAM allows you to overwrite a version `3` policy with a version `1` policy, and all of the conditions in the version `3` policy are lost. If a policy does not include any conditions, operations on that policy may specify any valid version or leave the field unset. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `GoogleIamV1SetIamPolicyRequest` fields

| Field | Type | Description |
|---|---|---|
| `policy` | GoogleIamV1Policy | REQUIRED: The complete policy to be applied to the `resource`. The size of the policy is limited to a few 10s of KB. An empty policy is a valid policy but certain Google Cloud services (such as Projects) might reject them. |
| `updateMask` | string (google-fieldmask) | OPTIONAL: A FieldMask specifying which fields of the policy to modify. Only the fields in the mask will be modified. If no mask is provided, the following default mask is used: `paths: "bindings, etag"` |

### `GoogleIamV1TestIamPermissionsRequest` fields

| Field | Type | Description |
|---|---|---|
| `permissions` | `array<string>` | The set of permissions to check for the `resource`. Permissions with wildcards (such as `*` or `storage.*`) are not allowed. For more information see IAM Overview (https://cloud.google.com/iam/docs/overview#permissions). |

### `GoogleIamV1TestIamPermissionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `permissions` | `array<string>` | A subset of `TestIamPermissionsRequest.permissions` that the caller is allowed (request type name corrected; see Notes). |

### `Interface` fields

| Field | Type | Description |
|---|---|---|
| `protocolBinding` | string enum | Required. The protocol binding of the interface. Values: `PROTOCOL_BINDING_UNSPECIFIED`, `JSONRPC`, `GRPC`, `HTTP_JSON`. |
| `url` | string | Required. The destination URL. |

### `ListAgentsResponse` fields

| Field | Type | Description |
|---|---|---|
| `agents` | `array<Agent>` | The list of Agents. |
| `nextPageToken` | string | A token identifying a page of results the server should return. |

### `ListAiApplicationAgentsResponse` fields

| Field | Type | Description |
|---|---|---|
| `agents` | `array<Agent>` | The list of Agents. |
| `nextPageToken` | string | A token identifying a page of results the server should return. |

### `ListAiApplicationEndpointsResponse` fields

| Field | Type | Description |
|---|---|---|
| `endpoints` | `array<Endpoint>` | The list of Endpoints. |
| `nextPageToken` | string | A token identifying a page of results the server should return. |

### `ListAiApplicationMcpServersResponse` fields

| Field | Type | Description |
|---|---|---|
| `mcpServers` | `array<McpServer>` | The list of McpServers. |
| `nextPageToken` | string | A token identifying a page of results the server should return. |

### `ListAiApplicationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `aiApplications` | `array<AiApplication>` | The list of AiApplications. |
| `nextPageToken` | string | A token identifying a page of results the server should return. |
| `unreachable` | `array<string>` | Unordered list. Locations that could not be reached. |

### `ListBindingsResponse` fields

| Field | Type | Description |
|---|---|---|
| `bindings` | `array<Binding>` | The list of Binding resources matching the parent and filter criteria in the request. Each Binding resource follows the format: `projects/{project}/locations/{location}/bindings/{binding}`. |
| `nextPageToken` | string | A token identifying a page of results the server should return. Used in page_token. |

### `ListEndpointsResponse` fields

| Field | Type | Description |
|---|---|---|
| `endpoints` | `array<Endpoint>` | The list of Endpoint resources matching the parent and filter criteria in the request. Each Endpoint resource follows the format: `projects/{project}/locations/{location}/endpoints/{endpoint}`. |
| `nextPageToken` | string | A token identifying a page of results the server should return. Used in page_token. |

### `ListFindingsResponse` fields

| Field | Type | Description |
|---|---|---|
| `findings` | `array<Finding>` | The list of Findings. |
| `nextPageToken` | string | A token identifying a page of results the server should return. |

### `ListLocationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `locations` | `array<Location>` | A list of locations that matches the specified filter in the request. |
| `nextPageToken` | string | The standard List next-page token. |

### `ListMcpServersResponse` fields

| Field | Type | Description |
|---|---|---|
| `mcpServers` | `array<McpServer>` | The list of McpServers. |
| `nextPageToken` | string | A token identifying a page of results the server should return. |

### `ListOperationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | The standard List next-page token. |
| `operations` | `array<Operation>` | A list of operations that matches the specified filter in the request. |
| `unreachable` | `array<string>` | Unordered list. Unreachable resources. Populated when the request sets `ListOperationsRequest.return_partial_success` and reads across collections. For example, when attempting to list all resources across all supported locations. |

### `ListPublishersResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Page offset continuation token. |
| `publishers` | `array<Publisher>` | The returned list of Publishers. |

### `ListServicesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token identifying a page of results the server should return. Used in page_token. |
| `services` | `array<Service>` | The list of Service resources matching the parent and filter criteria in the request. Each Service resource follows the format: `projects/{project}/locations/{location}/services/{service}`. |

### `ListSkillRevisionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Page offset continuation token. |
| `skillRevisions` | `array<SkillRevision>` | Returned version snapshot list. |

### `ListSkillsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Page continuation continuation token. |
| `skills` | `array<Skill>` | Returned container list. |
| `unreachable` | `array<string>` | Unreachable locations or failures. |

### `Location` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | The friendly name for this location, typically a nearby city name. For example, "Tokyo". |
| `labels` | `map<string, string>` | Cross-service attributes for the location. For example {"cloud.googleapis.com/region": "us-east1"} |
| `locationId` | string | The canonical id for this location. For example: `"us-east1"`. |
| `metadata` | `map<string, any>` | Service-specific metadata. For example the available capacity at the given location. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | Resource name for the location, which may vary between implementations. For example: `"projects/example-project/locations/us-east1"` |

### `McpServer` fields

| Field | Type | Description |
|---|---|---|
| `attributes` | `map<string, map<string, any>>` | Output only. Attributes of the MCP Server. Valid values: \* `agentregistry.googleapis.com/system/RuntimeIdentity`: {"principal": "principal://..."} - the runtime identity associated with the MCP Server. \* `agentregistry.googleapis.com/system/RuntimeReference`: {"uri": "//..."} - the URI of the underlying resource hosting the MCP Server, for example, the GKE Deployment. |
| `createTime` | string (google-datetime) | Output only. Create time. |
| `description` | string | Output only. The description of the MCP Server. |
| `displayName` | string | Output only. The display name of the MCP Server. |
| `interfaces` | `array<Interface>` | Output only. The connection details for the MCP Server. |
| `mcpServerId` | string | Output only. A stable, globally unique identifier for MCP Servers. |
| `name` | string | Identifier. The resource name of the MCP Server. Format: `projects/{project}/locations/{location}/mcpServers/{mcp_server}`. |
| `tools` | `array<Tool>` | Output only. Tools provided by the MCP Server. |
| `updateTime` | string (google-datetime) | Output only. Update time. |

### `McpServerSpec` fields

| Field | Type | Description |
|---|---|---|
| `content` | `map<string, any>` | Optional. The content of the MCP Server spec. This payload is validated against the schema for the specified type. The content size is limited to `10KB`. |
| `type` | string enum | Required. Immutable. The type of the MCP Server spec content. Values: `TYPE_UNSPECIFIED`, `NO_SPEC`, `TOOL_SPEC`. |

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
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `requestedCancellation` | boolean | Output only. Identifies whether the user has requested cancellation of the operation. Operations that have been cancelled successfully have google.longrunning.Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`. |
| `statusMessage` | string | Output only. Human-readable status of the operation, if any. |
| `target` | string | Output only. Server-defined resource path for the target of the operation. |
| `verb` | string | Output only. Name of the verb executed by the operation. |

### `Protocol` fields

| Field | Type | Description |
|---|---|---|
| `interfaces` | `array<Interface>` | Output only. The connection details for the Agent. |
| `protocolVersion` | string | Output only. The version of the protocol, for example, the A2A Agent Card version. |
| `type` | string enum | Output only. The type of the protocol. Values: `TYPE_UNSPECIFIED`, `A2A_AGENT`, `CUSTOM`. |

### `Publisher` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Optional. Human readable display name of the publisher. |
| `documentationUri` | string | Optional. URI pointing to official publisher documentation. |
| `name` | string | Identifier. Resource name of the publisher. Format: `projects/{project}/locations/{location}/publishers/{publisher}` |
| `publisherTier` | string enum | Output only. The curation tier of the publisher. Values: `PUBLISHER_TIER_UNSPECIFIED`, `FIRST_PARTY`, `THIRD_PARTY`, `PRIVATE`. |
| `supportUri` | string | Optional. URI pointing to the support portal or email. |
| `verifiedPrefix` | string | Required. The verified prefix (e.g. "snowflake-", "google-") associated with this publisher. The system uses this prefix to enforce name-squatting rules during Skill registration. Must be globally unique across all publishers. |

### `ScanResult` fields

| Field | Type | Description |
|---|---|---|
| `errorMessage` | string | Output only. The error message if the scan failed. |
| `findings` | `array<string>` | Output only. The finding resource names for the skill revision. |
| `scanState` | string enum | Output only. The state of the vulnerability check. Values: `SCAN_STATE_UNSPECIFIED`, `FAILED`, `UNSUPPORTED_FORMAT`, `SUCCEEDED`, `DISABLED`, `RUNNING`. |
| `scanTime` | string (google-datetime) | Output only. The time when the scan was completed. |

### `ScanningConfig` fields

| Field | Type | Description |
|---|---|---|
| `policy` | string enum | Optional. The security scanning policy. Values: `POLICY_UNSPECIFIED`, `DISABLED`, `ENABLED_BLOCKING`, `ENABLED_NONBLOCKING`. |

### `SearchAgentsRequest` fields

| Field | Type | Description |
|---|---|---|
| `pageSize` | integer (int32) | Optional. The maximum number of search results to return per page. The page size is capped at `100`, even if a larger value is specified. A negative value will result in an `INVALID_ARGUMENT` error. If unspecified or set to `0`, a default value of `20` will be used. The server may return fewer results than requested. |
| `pageToken` | string | Optional. If present, retrieve the next batch of results from the preceding call to this method. `page_token` must be the value of `next_page_token` from the previous response. The values of all other method parameters, must be identical to those in the previous call. In REST JSON, `page_token` in the description is this `pageToken` field; set it to the `nextPageToken` of the previous response. |
| `searchString` | string | Optional. Search criteria used to select the Agents to return. If no search criteria is specified then all accessible Agents will be returned. Search expressions can be used to restrict results based upon searchable fields, where the operators can be used along with the suffix wildcard symbol `*`. See instructions (https://docs.cloud.google.com/agent-registry/search-agents-and-tools) for more details. Allowed operators: `=`, `:`, `NOT`, `AND`, `OR`, and `()`. Searchable fields: \| Field \| `=` \| `:` \| `*` \| Keyword Search \| \|--------------------\|-----\|-----\|-----\|----------------\| \| agentId \| Yes \| Yes \| Yes \| Included \| \| name \| No \| Yes \| Yes \| Included \| \| displayName \| No \| Yes \| Yes \| Included \| \| description \| No \| Yes \| No \| Included \| \| skills \| No \| Yes \| No \| Included \| \| skills.id \| No \| Yes \| No \| Included \| \| skills.name \| No \| Yes \| No \| Included \| \| skills.description \| No \| Yes \| No \| Included \| \| skills.tags \| No \| Yes \| No \| Included \| \| skills.examples \| No \| Yes \| No \| Included \| Examples: \* `agentId="urn:agent:projects-123:projects:123:locations:us-central1:aiplatform:reasoningEngines:1234"` to find the agent with the specified agent ID. \* `name:important` to find agents whose name contains `important` as a word. \* `displayName:works*` to find agents whose display name contains words that start with `works`. \* `skills.tags:test` to find agents whose skills tags contain `test`. \* `planner OR booking` to find agents whose metadata contains the words `planner` or `booking`. |

### `SearchAgentsResponse` fields

| Field | Type | Description |
|---|---|---|
| `agents` | `array<Agent>` | A list of Agents that match the `search_string`. |
| `nextPageToken` | string | If there are more results than those appearing in this response, then `next_page_token` is included. To get the next set of results, call this method again using the value of `next_page_token` as `page_token`. In REST, pass the value as the `pageToken` field of the request body of the next request to the same method (`page_token` is the proto field name). |

### `SearchMcpServersRequest` fields

| Field | Type | Description |
|---|---|---|
| `pageSize` | integer (int32) | Optional. The maximum number of search results to return per page. The page size is capped at `100`, even if a larger value is specified. A negative value will result in an `INVALID_ARGUMENT` error. If unspecified or set to `0`, a default value of `20` will be used. The server may return fewer results than requested. |
| `pageToken` | string | Optional. If present, retrieve the next batch of results from the preceding call to this method. `page_token` must be the value of `next_page_token` from the previous response. The values of all other method parameters, must be identical to those in the previous call. In REST JSON, `page_token` in the description is this `pageToken` field; set it to the `nextPageToken` of the previous response. |
| `searchString` | string | Optional. Search criteria used to select the MCP Servers to return. If no search criteria is specified then all accessible MCP Servers will be returned. Search expressions can be used to restrict results based upon searchable fields, where the operators can be used along with the suffix wildcard symbol `*`. See instructions (https://docs.cloud.google.com/agent-registry/search-agents-and-tools) for more details. Allowed operators: `=`, `:`, `NOT`, `AND`, `OR`, and `()`. Searchable fields: \| Field \| `=` \| `:` \| `*` \| Keyword Search \| \|--------------------\|-----\|-----\|-----\|----------------\| \| mcpServerId \| Yes \| Yes \| Yes \| Included \| \| name \| No \| Yes \| Yes \| Included \| \| displayName \| No \| Yes \| Yes \| Included \| Examples: \* `mcpServerId="urn:mcp:projects-123:projects:123:locations:us-central1:agentregistry:services:service-id"` to find the MCP Server with the specified MCP Server ID. \* `name:important` to find MCP Servers whose name contains `important` as a word. \* `displayName:works*` to find MCP Servers whose display name contains words that start with `works`. \* `planner OR booking` to find MCP Servers whose metadata contains the words `planner` or `booking`. \* `mcpServerId:service-id AND (displayName:planner OR displayName:booking)` to find MCP Servers whose MCP Server ID contains `service-id` and whose display name contains `planner` or `booking`. |

### `SearchMcpServersResponse` fields

| Field | Type | Description |
|---|---|---|
| `mcpServers` | `array<McpServer>` | A list of McpServers that match the `search_string`. |
| `nextPageToken` | string | If there are more results than those appearing in this response, then `next_page_token` is included. To get the next set of results, call this method again using the value of `next_page_token` as `page_token`. In REST, pass the value as the `pageToken` field of the request body of the next request to the same method (`page_token` is the proto field name). |

### `SearchSkillsRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | Optional. Use this field to specify additional filter criteria on search results. Filter expressions can be used to restrict results based upon filterable fields, where equality operators can be used. See instructions (https://docs.cloud.google.com/agent-registry/search-agents-and-tools) for more details. Allowed operators: `=`, `<`, `>`, `NOT`, `AND`, `OR`, and `()`. \| Field \| `=` \| `<`, `>` \| \|--------------\|-----\|----------\| \| state \| Yes \| No \| \| targetState \| Yes \| No \| \| createTime \| Yes \| Yes \| \| updateTime \| Yes \| Yes \| Examples: \* `state=ACTIVE` to restrict results to skills in the `ACTIVE` state. |
| `pageSize` | integer (int32) | Optional. The maximum number of search results to return per page. The page size is capped at `100`, even if a larger value is specified. A negative value will result in an `INVALID_ARGUMENT` error. If unspecified or set to `0`, a default value of `20` will be used. The server may return fewer results than requested. |
| `pageToken` | string | Optional. If present, retrieve the next batch of results from the preceding call to this method. `page_token` must be the value of `next_page_token` from the previous response. The values of all other method parameters, must be identical to those in the previous call. |
| `searchString` | string | Optional. Search criteria used to select the Skills to return. If no search criteria is specified then all accessible Skills will be returned. Search expressions can be used to restrict results based upon searchable fields, where the operators can be used along with the suffix wildcard symbol `*`. See instructions (https://docs.cloud.google.com/agent-registry/search-agents-and-tools) for more details. Allowed operators: `=`, `:`, `NOT`, `AND`, `OR`, and `()`. Searchable fields: \| Field \| `=` \| `:` \| `*` \| Keyword Search \| \|---------------------------\|-----\|-----\|-----\|----------------\| \| skillId \| Yes \| Yes \| Yes \| Included \| \| name \| No \| Yes \| Yes \| Included \| \| displayName \| No \| Yes \| Yes \| Included \| \| description \| No \| Yes \| No \| Included \| \| frontmatter.name \| No \| Yes \| No \| Included \| \| frontmatter.description \| No \| Yes \| No \| Included \| \| frontmatter.compatibility \| No \| Yes \| No \| Included \| \| frontmatter.license \| No \| Yes \| No \| Included \| Examples: \* `skillId="urn:skill:projects-1234:locations:global:private-important-skill"` to find the skill with the specified skill ID. \* `name:important` to find skills whose name contains `important` as a word. \* `displayName:works*` to find skills whose display name contains words that start with `works`. |
| `searchType` | string enum | Optional. The type of search. Values: `SEARCH_TYPE_UNSPECIFIED`, `KEYWORD`, `SEMANTIC`. |

### `SearchSkillsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Query page offset continuation token. |
| `skills` | `array<Skill>` | Matched Skills list. |

### `Service` fields

| Field | Type | Description |
|---|---|---|
| `agentSpec` | AgentSpec | Optional. The spec of the Agent. When `agent_spec` is set, the type of the service is Agent. |
| `createTime` | string (google-datetime) | Output only. Create time. |
| `description` | string | Optional. User-defined description of an Service. Can have a maximum length of `2048` characters. |
| `displayName` | string | Optional. User-defined display name for the Service. Can have a maximum length of `63` characters. |
| `endpointSpec` | EndpointSpec | Optional. The spec of the Endpoint. When `endpoint_spec` is set, the type of the service is Endpoint. |
| `interfaces` | `array<Interface>` | Optional. The connection details for the Service. |
| `mcpServerSpec` | McpServerSpec | Optional. The spec of the MCP Server. When `mcp_server_spec` is set, the type of the service is MCP Server. |
| `name` | string | Identifier. The resource name of the Service. Format: `projects/{project}/locations/{location}/services/{service}`. |
| `registryResource` | string | Output only. The resource name of the resulting Agent, MCP Server, or Endpoint. Format: \* `projects/{project}/locations/{location}/mcpServers/{mcp_server}` \* `projects/{project}/locations/{location}/agents/{agent}` \* `projects/{project}/locations/{location}/endpoints/{endpoint}` |
| `updateTime` | string (google-datetime) | Output only. Update time. |

### `Skill` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Create time. |
| `defaultRevision` | string | Optional. The full resource name of the revision currently served by default (floating track). Format: `projects/{project}/locations/{location}/skills/{skill}/revisions/{revision}` |
| `description` | string | Optional. Brief summary describing the capabilities of the skill. Maximum length is 2048 characters. |
| `displayName` | string | Optional. Human-readable display name of the skill. Maximum length is 128 characters. |
| `frontmatter` | Frontmatter | Output only. Lightweight frontmatter metadata attributes copied from the default revision. |
| `initialRevision` | SkillRevision | Optional. Input only. Optional nested initial revision payload to support standard one-shot creation. The server processes this field on input during creation but must never return it in responses. |
| `name` | string | Identifier. Resource name of the Skill. Format: `projects/{project}/locations/{location}/skills/{skill}` The `{skill}` segment acts as the resource ID. If the skill is associated with a Publisher, this segment typically uses a hyphenated namespace prefix corresponding to the publisher (e.g., `google-workspace-create-docs`). |
| `publisher` | string | Optional. The publisher resource associated with this skill. Format: `projects/{project}/locations/{location}/publishers/{publisher}` The publisher dictates the allowed namespace prefixes for the skill's name and logical `skill_id` (e.g., Publisher `google` authorizes the `google-*` prefix). |
| `scanningConfig` | ScanningConfig | Optional. Optional. Scanning configuration for the skill. |
| `skillId` | string | Output only. A stable, globally unique logical identifier for the skill. It is securely constructed by the backend by combining the associated `publisher`'s verified namespace and the skill's resource ID to enforce strict ownership. For example, the prefix `google-` is reserved exclusively for first-party Google publishers to prevent namespace squatting. Example: `urn:skill:google-workspace:create-docs` |
| `state` | string enum | Output only. The system-managed state of the skill. Values: `STATE_UNSPECIFIED`, `STATE_CREATING`, `STATE_DRAFT`, `STATE_ACTIVE`, `STATE_DISABLED`, `STATE_DEPRECATED`, `STATE_DECOMMISSIONED`, `STATE_DELETING`. |
| `targetState` | string enum | Required. User-managed target state of the skill. Values: `TARGET_STATE_UNSPECIFIED`, `TARGET_STATE_DRAFT`, `TARGET_STATE_ACTIVE`, `TARGET_STATE_DISABLED`, `TARGET_STATE_DEPRECATED`, `TARGET_STATE_DECOMMISSIONED`. |
| `type` | string enum | Required. Structural deployment type (SIMPLE leaf vs COMPOSITE bundle). Values: `TYPE_UNSPECIFIED`, `SIMPLE`. |
| `uid` | string | Output only. Universally unique identifier (UUID4) for the logical container. |
| `updateTime` | string (google-datetime) | Output only. Update time. |

### `SkillEncryptionSpec` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Creation timestamp. |
| `cryptoKeyName` | string | Required. The Cloud KMS CryptoKey resource name used to protect Skill payloads in this project and location. This field can be set or updated only when no Skills exist in the target project and location. Once any Skill exists in the location, updating this field is rejected with `FAILED_PRECONDITION`. Format: `projects/{project}/locations/{location}/keyRings/{keyRing}/cryptoKeys/{cryptoKey}` |
| `name` | string | Identifier. Resource name of the SkillEncryptionSpec. Format: `projects/{project}/locations/{location}/skillEncryptionSpec` |
| `updateTime` | string (google-datetime) | Output only. Most recent update timestamp. |

### `SkillRevision` fields

| Field | Type | Description |
|---|---|---|
| `archiveUploadSource` | ArchiveUploadSource | Optional. Immutable. Direct write-only raw archive upload source. |
| `createTime` | string (google-datetime) | Output only. Revision creation timestamp. |
| `frontmatter` | Frontmatter | Output only. Extracted YAML frontmatter configuration snapshot. |
| `gcsSource` | GcsSource | Optional. Immutable. Cloud Storage object generation URI. |
| `name` | string | Identifier. Resource name of the SkillRevision. Format: `projects/{project}/locations/{location}/skills/{skill}/revisions/{revision}` |
| `scanResult` | ScanResult | Output only. Scan result of the skill revision. |
| `sha256Hash` | string | Output only. Cryptographic SHA-256 integrity and deduplication digest of the payload zip. |
| `sizeBytes` | string (int64) | Output only. Size of the compiled zip payload in bytes (assists client download progress). |
| `state` | string enum | Output only. The system-managed lifecycle state of this revision. Values: `STATE_UNSPECIFIED`, `CREATING`, `ACTIVE`, `FAILED`, `DELETING`. |
| `uid` | string | Output only. Universally unique identifier (UUID4) for the skill revision. |

### `Source` fields

| Field | Type | Description |
|---|---|---|
| `identifier` | string | The identifier of the source Agent. Format: \* `urn:agent:{publisher}:{namespace}:{name}` |

### `Status` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

### `Target` fields

| Field | Type | Description |
|---|---|---|
| `identifier` | string | The identifier of the target Agent, MCP Server, or Endpoint. Format: \* `urn:agent:{publisher}:{namespace}:{name}` \* `urn:mcp:{publisher}:{namespace}:{name}` \* `urn:endpoint:{publisher}:{namespace}:{name}` |

### `Tool` fields

| Field | Type | Description |
|---|---|---|
| `_meta` | `map<string, any>` | Output only. Protocol-level tool metadata conforming to MCP \_meta specification. Output only. |
| `annotations` | Annotations | Output only. Annotations associated with the tool. |
| `description` | string | Output only. Description of what the tool does. |
| `name` | string | Output only. Human-readable name of the tool. |

## Notes

- Generated from the Discovery document(s) v1, v1alpha of `agentregistry` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/agentregistry.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261204) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/agentregistry.v1.json, v1alpha (revision 20261114) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/agentregistry.v1alpha.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Added to the Discovery description: the `nextPageToken` rows of `SearchAgentsResponse` and `SearchMcpServersResponse` end with "In REST, pass the value as the `pageToken` field of the request body of the next request to the same method (`page_token` is the proto field name)."; the Discovery descriptions do not say this. It restates the `pageToken` field that the request body type of the method returning this type defines in the same Discovery document.
- Adapted from the Discovery document: the JSON and YAML examples of the `Policy` description grant `roles/resourcemanager.organizationAdmin` to `domain:google.com`, a real domain; this page writes that member as `domain:example.com`, a domain reserved for examples (RFC 2606). The examples show the policy format only: do not apply them as they are, and grant each principal only the narrowest role it needs on the target resource.
- Adapted from the Discovery document: the `AuditConfig` description embeds an "Example Policy with multiple AuditConfigs" in one line with the proto field names (`audit_configs`, `audit_log_configs`, `log_type`, `exempted_members`); this page shows it as a JSON block of a `Policy` with the REST JSON (camelCase) field names; the values are unchanged.
- Corrected from the Discovery document: the JSON example in the `Policy` description (the `google.iam.v1` text shared by the IAM methods) has a trailing comma after the `condition.expression` value (`"expression": "request.time < timestamp('2020-10-01T00:00:00.000Z')", } }`), which is not valid JSON; the same comma is in the proto comment. This page shows the example as a JSON block without that comma. The Discovery text of the YAML example has lost its line breaks and indentation, so the YAML block is taken from the proto comment (`google/iam/v1/policy.proto`, https://github.com/googleapis/googleapis/blob/5ce024537af135bb2a0d3228072dd660047956aa/google/iam/v1/policy.proto, commit `5ce0245`, retrieved 2026-11-21).
- Corrected from the Discovery document: the `AuditLogConfig` description gives the example `{ "audit_log_configs": [ { "log_type": "DATA_READ", "exempted_members": [ "user:jose@example.com" ] }, { "log_type": "DATA_WRITE" } ] }`, which is the `auditLogConfigs` array of the parent `AuditConfig` written with proto field names, not an `AuditLogConfig` value; the `AuditLogConfig` example above shows the two array elements as `AuditLogConfig` values with the REST JSON (camelCase) field names `logType` and `exemptedMembers` (a whole `AuditConfig` with the same values in REST JSON: `{ "service": "allServices", "auditLogConfigs": [ { "logType": "DATA_READ", "exemptedMembers": [ "user:jose@example.com" ] }, { "logType": "DATA_WRITE" } ] }`).
- Corrected from the Discovery document: the `TestIamPermissionsResponse.permissions` description reads "A subset of `TestPermissionsRequest.permissions` that the caller is allowed."; the same text is in the `google.iam.v1` proto, where the request message of `TestIamPermissions` is `TestIamPermissionsRequest` (`google/iam/v1/iam_policy.proto`, https://github.com/googleapis/googleapis/blob/5ce024537af135bb2a0d3228072dd660047956aa/google/iam/v1/iam_policy.proto, commit `5ce0245`, retrieved 2026-11-21).
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `Criticality.level` (v1alpha) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Please refer to type instead."
- Deprecated: `Criticality.missionCritical` (v1alpha) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Please refer to type instead."
- Deprecated: `Environment.environment` (v1alpha) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Please refer to type instead."
- Source: https://agentregistry.googleapis.com/$discovery/rest?version=v1, https://agentregistry.googleapis.com/$discovery/rest?version=v1alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
