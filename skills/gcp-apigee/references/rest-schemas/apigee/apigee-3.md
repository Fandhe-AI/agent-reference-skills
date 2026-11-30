---
source: https://apigee.googleapis.com/$discovery/rest?version=v1
---

# Apigee API message schemas (apigee) (part 3/3)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/apigee/`.

### `GoogleCloudApigeeV1SecurityAssessmentResultResourceApiHubDeploymentDetails`

- Additional details if the resource is an API Hub deployment.
- Version: v1

### `GoogleCloudApigeeV1SecurityAssessmentResultScoringResult`

- The result of the assessment.
- Version: v1

### `GoogleCloudApigeeV1SecurityAssessmentResultScoringResultAssessmentRecommendation`

- The message format of a recommendation from the assessment.
- Version: v1

### `GoogleCloudApigeeV1SecurityAssessmentResultScoringResultAssessmentRecommendationRecommendation`

- The format of the assessment recommendation.
- Version: v1

### `GoogleCloudApigeeV1SecurityAssessmentResultScoringResultAssessmentRecommendationRecommendationLink`

- The format for a link in the recommendation.
- Version: v1

### `GoogleCloudApigeeV1SecurityFeedback`

- Represents a feedback report from an Advanced API Security customer.
- Version: v1

### `GoogleCloudApigeeV1SecurityFeedbackFeedbackContext`

- FeedbackContext captures the intent of the submitted feedback.
- Version: v1

### `GoogleCloudApigeeV1SecurityIncident`

- Represents an SecurityIncident resource.
- Version: v1

### `GoogleCloudApigeeV1SecurityMonitoringCondition`

- Security monitoring condition for risk assessment version 2.
- Version: v1

### `GoogleCloudApigeeV1SecurityProfile`

- Represents a SecurityProfile resource.
- Version: v1

### `GoogleCloudApigeeV1SecurityProfileEnvironment`

- Environment information of attached environments. Scoring an environment is enabled only if it is attached to a security profile.
- Version: v1

### `GoogleCloudApigeeV1SecurityProfileEnvironmentAssociation`

- Represents a SecurityProfileEnvironmentAssociation resource.
- Version: v1

### `GoogleCloudApigeeV1SecurityProfileScoringConfig`

- Security configurations to manage scoring.
- Version: v1

### `GoogleCloudApigeeV1SecurityProfileV2`

- Security profile for risk assessment version 2.
- Version: v1

### `GoogleCloudApigeeV1SecurityProfileV2ProfileAssessmentConfig`

- The configuration definition for a specific assessment.
- Version: v1

### `GoogleCloudApigeeV1SecurityProfileV2ProfileAssessmentConfigApiHubGatewayTypeArray`

- Message for the array of API Hub Gateway Types.
- Version: v1

### `GoogleCloudApigeeV1SecurityReport`

- SecurityReport saves all the information about the created security report.
- Version: v1

### `GoogleCloudApigeeV1SecurityReportMetadata`

- Metadata for the security report.
- Version: v1

### `GoogleCloudApigeeV1SecurityReportQuery`

- Body structure when user makes a request to create a security report.
- Version: v1

### `GoogleCloudApigeeV1SecurityReportQueryMetric`

- Metric of the Query
- Version: v1

### `GoogleCloudApigeeV1SecurityReportResultMetadata`

- Contains informations about the security report results.
- Version: v1

### `GoogleCloudApigeeV1SecurityReportResultView`

- The response for security report result view APIs.
- Version: v1

### `GoogleCloudApigeeV1SecuritySettings`

- SecuritySettings reflects the current state of the SecuritySettings feature.
- Version: v1

### `GoogleCloudApigeeV1ServiceIssuersMapping`

- Version: v1

### `GoogleCloudApigeeV1Session`

- Session carries the debug session id and its creation time.
- Version: v1

### `GoogleCloudApigeeV1SetAddonEnablementRequest`

- Request for SetAddonEnablement.
- Version: v1

### `GoogleCloudApigeeV1SetAddonsRequest`

- Request for SetAddons.
- Version: v1

### `GoogleCloudApigeeV1SharedFlow`

- The metadata describing a shared flow
- Version: v1

### `GoogleCloudApigeeV1SharedFlowRevision`

- The metadata describing a shared flow revision.
- Version: v1

### `GoogleCloudApigeeV1Space`

- Organization space resource.
- Version: v1

### `GoogleCloudApigeeV1Stats`

- Encapsulates a `stats` response.
- Version: v1

### `GoogleCloudApigeeV1StatsEnvironmentStats`

- Encapsulates the environment wrapper: "environments": \[ { "metrics": \[ { "name": "sum(message_count)", "values": \[ "2.52056245E8" \] } \], "name": "prod" } \]
- Version: v1

### `GoogleCloudApigeeV1StatsHostStats`

- Encapsulates the hostname wrapper: "hosts": \[ { "metrics": \[ { "name": "sum(message_count)", "values": \[ "2.52056245E8" \] } \], "name": "example.com" } \]
- Version: v1

### `GoogleCloudApigeeV1Subscription`

- Pub/Sub subscription of an environment.
- Version: v1

### `GoogleCloudApigeeV1SyncAuthorization`

- Version: v1

### `GoogleCloudApigeeV1TargetServer`

- TargetServer configuration. TargetServers are used to decouple a proxy TargetEndpoint HTTPTargetConnections from concrete URLs for backend services.
- Version: v1

### `GoogleCloudApigeeV1TargetServerConfig`

- Version: v1

### `GoogleCloudApigeeV1TestDatastoreResponse`

- The response for TestDatastore
- Version: v1

### `GoogleCloudApigeeV1TlsInfo`

- TLS configuration information for virtual hosts and TargetServers.
- Version: v1

### `GoogleCloudApigeeV1TlsInfoCommonName`

- Version: v1

### `GoogleCloudApigeeV1TlsInfoConfig`

- Version: v1

### `GoogleCloudApigeeV1TraceConfig`

- TraceConfig defines the configurations in an environment of distributed trace.
- Version: v1

### `GoogleCloudApigeeV1TraceConfigOtelMtlsConfig`

- OtelMtlsConfig configures mutual TLS for the outbound OTel Collector connection by referencing already-uploaded Keystore/Truststore aliases. Key/cert material is uploaded via the existing Keystore Alias APIs (POST .../keystores/{ks}/aliases), the same APIs used to configure mTLS for `TargetServer.tls_info`. Only the resource IDs of those aliases live in this message; no secret material is inlined into TraceConfig. Field shape mirrors `TlsInfo` used by `TargetServer.tls_info`: - `key_store` and `trust_store` accept either a plain keystore ID or a `ref://{referenceID}` URI (an environment-scoped Reference whose `resource_type` is `KeyStore`/`TrustStore`). References enable rotation without editing the TraceConfig itself. - `key_alias` is the plain alias ID within `key_store`. Fields that would normally appear on `TlsInfo` (enabled, client_auth_enabled, protocols, enforce, ignore_validation_errors) are intentionally omitted from this customer surface. The runtime enforces secure defaults: - Mutual TLS is always required (both server AND client cert exchanged). - Server certificate validation is always strict (no ignoring errors). - TLS 1.2 and TLS 1.3 are enabled; older versions are rejected.
- Version: v1

### `GoogleCloudApigeeV1TraceConfigOverride`

- A representation of a configuration override.
- Version: v1

### `GoogleCloudApigeeV1TraceSamplingConfig`

- TraceSamplingConfig represents the detail settings of distributed tracing. Only the fields that are defined in the distributed trace configuration can be overridden using the distribute trace configuration override APIs.
- Version: v1

### `GoogleCloudApigeeV1UpdateAppGroupAppKeyRequest`

- Request for UpdateAppGroupAppKey
- Version: v1

### `GoogleCloudApigeeV1UpdateError`

- Details on why a resource update failed in the runtime.
- Version: v1

### `GoogleCloudApigeeV1UpdateSecurityIncidentRequest`

- Request for UpdateSecurityIncident.
- Version: v1

### `GoogleIamV1AuditConfig`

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

### `GoogleIamV1AuditLogConfig`

- Provides the configuration for logging a type of permissions. Example (two `AuditLogConfig` values, the elements of `auditLogConfigs` in an `AuditConfig`, with REST JSON field names; example corrected, see Notes): `{ "logType": "DATA_READ", "exemptedMembers": [ "user:jose@example.com" ] }` and `{ "logType": "DATA_WRITE" }`. This enables 'DATA_READ' and 'DATA_WRITE' logging, while exempting jose@example.com from DATA_READ logging.
- Version: v1

### `GoogleIamV1Binding`

- Associates `members`, or principals, with a `role`.
- Version: v1

### `GoogleIamV1Policy`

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

### `GoogleIamV1SetIamPolicyRequest`

- Request message for `SetIamPolicy` method.
- Version: v1

### `GoogleIamV1TestIamPermissionsRequest`

- Request message for `TestIamPermissions` method.
- Version: v1

### `GoogleIamV1TestIamPermissionsResponse`

- Response message for `TestIamPermissions` method.
- Version: v1

### `GoogleLongrunningListOperationsResponse`

- The response message for Operations.ListOperations.
- Version: v1

### `GoogleLongrunningOperation`

- This resource represents a long-running operation that is the result of a network API call.
- Version: v1

### `GoogleProtobufEmpty`

- A generic empty message that you can re-use to avoid defining duplicated empty messages in your APIs. A typical example is to use it as the request or the response type of an API method. For instance: service Foo { rpc Bar(google.protobuf.Empty) returns (google.protobuf.Empty); }
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleRpcPreconditionFailure`

- Describes what preconditions have failed. For example, if an RPC failed because it required the Terms of Service to be acknowledged, it could list the terms of service violation in the PreconditionFailure message.
- Version: v1

### `GoogleRpcPreconditionFailureViolation`

- A message type used to describe a single precondition failure.
- Version: v1

### `GoogleRpcStatus`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v1

### `GoogleTypeExpr`

- Represents a textual expression in the Common Expression Language (CEL) syntax. CEL is a C-like expression language. The syntax and semantics of CEL are documented at https://github.com/google/cel-spec. Example (Comparison): title: "Summary size limit" description: "Determines if a summary is less than 100 chars" expression: "document.summary.size() < 100" Example (Equality): title: "Requestor is owner" description: "Determines if requestor is the document owner" expression: "document.owner == request.auth.claims.email" Example (Logic): title: "Public documents" description: "Determine whether the document should be publicly visible" expression: "document.type != 'private' && document.type != 'internal'" Example (Data Manipulation): title: "Notification string" description: "Create a notification string with a timestamp." expression: "'New message received at ' + string(document.create_time)" The exact variables and functions that may be referenced within an expression are determined by the service that evaluates it. See the service documentation for additional information.
- Version: v1

### `GoogleTypeInterval`

- Represents a time interval, encoded as a Timestamp start (inclusive) and a Timestamp end (exclusive). The start must be less than or equal to the end. When the start equals the end, the interval is empty (matches no time). When both start and end are unspecified, the interval matches any time.
- Version: v1

### `GoogleTypeMoney`

- Represents an amount of money with its currency type.
- Version: v1

### `GoogleTypeTimeOfDay`

- Represents a time of day. The date and time zone are either not significant or are specified elsewhere. An API may choose to allow leap seconds. Related types are google.type.Date and `google.protobuf.Timestamp`.
- Version: v1

### Shape of `GoogleCloudApigeeV1SecurityAssessmentResultResourceApiHubDeploymentDetails`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "displayName": "string",
  "gateway": "string",
  "gatewayType": "string enum",
  "resourceUri": "string",
  "sourceProject": "string"
}
```

### Example `GoogleCloudApigeeV1SecurityAssessmentResultResourceApiHubDeploymentDetails` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "displayName": "",
  "gateway": "",
  "gatewayType": "APIGEE_X",
  "resourceUri": "",
  "sourceProject": ""
}
```

## Options / Props

### `GoogleCloudApigeeV1SecurityAssessmentResultResourceApiHubDeploymentDetails` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | The display name of the API Hub deployment. |
| `gateway` | string | The gateway for the API Hub deployment. Format: `projects/{project}/locations/{location}/plugins/{plugin}/instances/{instance}` |
| `gatewayType` | string enum | The gateway type for the API Hub deployment. Values: `API_HUB_GATEWAY_TYPE_UNSPECIFIED`, `APIGEE_X`, `APIGEE_HYBRID`, `APIGEE_EDGE`, `APIGEE_OPDK`. |
| `resourceUri` | string | The resource uri for the API Hub deployment. |
| `sourceProject` | string | The source project for the API Hub deployment. |

### `GoogleCloudApigeeV1SecurityAssessmentResultScoringResult` fields

| Field | Type | Description |
|---|---|---|
| `assessmentRecommendations` | `map<string, GoogleCloudApigeeV1SecurityAssessmentResultScoringResultAssessmentRecommendation>` | The recommendations of the assessment. The key is the "name" of the assessment (not display_name), and the value are the recommendations. |
| `dataUpdateTime` | string (google-datetime) | The time when resource data was last fetched for this resource. This time may be different than when the resource was actually updated due to lag in data collection. |
| `failedAssessmentPerWeight` | `map<string, integer (int32)>` | The number of failed assessments grouped by its weight. Keys are one of the following: "MAJOR", "MODERATE", "MINOR". |
| `score` | integer (int32) | The security score of the assessment. |
| `severity` | string enum | — Values: `SEVERITY_UNSPECIFIED`, `LOW`, `MEDIUM`, `HIGH`, `MINIMAL`. |

### `GoogleCloudApigeeV1SecurityAssessmentResultScoringResultAssessmentRecommendation` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | The display name of the assessment. |
| `recommendations` | `array<GoogleCloudApigeeV1SecurityAssessmentResultScoringResultAssessmentRecommendationRecommendation>` | The recommended steps of the assessment. |
| `scoreImpact` | integer (int32) | Score impact indicates the impact on the overall score if the assessment were to pass. |
| `verdict` | string enum | Verdict indicates the assessment result. Values: `VERDICT_UNSPECIFIED`, `PASS`, `FAIL`, `NOT_APPLICABLE`. |
| `weight` | string enum | The weight of the assessment which was set in the profile. Values: `WEIGHT_UNSPECIFIED`, `MINOR`, `MODERATE`, `MAJOR`. |

### `GoogleCloudApigeeV1SecurityAssessmentResultScoringResultAssessmentRecommendationRecommendation` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | The description of the recommendation. |
| `link` | GoogleCloudApigeeV1SecurityAssessmentResultScoringResultAssessmentRecommendationRecommendationLink | The link for the recommendation. |

### `GoogleCloudApigeeV1SecurityAssessmentResultScoringResultAssessmentRecommendationRecommendationLink` fields

| Field | Type | Description |
|---|---|---|
| `text` | string | The text of the url. (ie: "Learn more") |
| `uri` | string | The link itself. |

### `GoogleCloudApigeeV1SecurityFeedback` fields

| Field | Type | Description |
|---|---|---|
| `comment` | string | Optional. Optional text the user can provide for additional, unstructured context. |
| `createTime` | string (google-datetime) | Output only. The time when this specific feedback id was created. |
| `displayName` | string | Optional. The display name of the feedback. |
| `feedbackContexts` | `array<GoogleCloudApigeeV1SecurityFeedbackFeedbackContext>` | Required. One or more attribute/value pairs for constraining the feedback. |
| `feedbackType` | string enum | Required. The type of feedback being submitted. Values: `FEEDBACK_TYPE_UNSPECIFIED`, `EXCLUDED_DETECTION`. |
| `name` | string | Output only. Identifier. The feedback name is intended to be a system-generated uuid. |
| `reason` | string enum | Optional. The reason for the feedback. Values: `REASON_UNSPECIFIED`, `INTERNAL_SYSTEM`, `NON_RISK_CLIENT`, `NAT`, `PENETRATION_TEST`, `OTHER`. |
| `updateTime` | string (google-datetime) | Output only. The time when this specific feedback id was updated. |

### `GoogleCloudApigeeV1SecurityFeedbackFeedbackContext` fields

| Field | Type | Description |
|---|---|---|
| `attribute` | string enum | Required. The attribute the user is providing feedback about. Values: `ATTRIBUTE_UNSPECIFIED`, `ATTRIBUTE_ENVIRONMENTS`, `ATTRIBUTE_IP_ADDRESS_RANGES`. |
| `values` | `array<string>` | Required. The values of the attribute the user is providing feedback about. |

### `GoogleCloudApigeeV1SecurityIncident` fields

| Field | Type | Description |
|---|---|---|
| `detectionTypes` | `array<string>` | Output only. Detection types which are part of the incident. Examples: Flooder, OAuth Abuser, Static Content Scraper, Anomaly Detection. |
| `displayName` | string | Optional. Display name of the security incident. |
| `firstDetectedTime` | string (google-datetime) | Output only. The time when events associated with the incident were first detected. |
| `lastDetectedTime` | string (google-datetime) | Output only. The time when events associated with the incident were last detected. |
| `lastObservabilityChangeTime` | string (google-datetime) | Output only. The time when the incident observability was last changed. |
| `name` | string | Immutable. Name of the security incident resource. Format: organizations/{org}/environments/{environment}/securityIncidents/{incident} Example: organizations/apigee-org/environments/dev/securityIncidents/1234-5678-9101-1111 |
| `observability` | string enum | Optional. Indicates if the user archived this incident. Values: `OBSERVABILITY_UNSPECIFIED`, `ACTIVE`, `ARCHIVED`. |
| `riskLevel` | string enum | Output only. Risk level of the incident. Values: `RISK_LEVEL_UNSPECIFIED`, `LOW`, `MODERATE`, `SEVERE`. |
| `trafficCount` | string (int64) | Total traffic detected as part of the incident. |

### `GoogleCloudApigeeV1SecurityMonitoringCondition` fields

| Field | Type | Description |
|---|---|---|
| `apiHubGateway` | string | Optional. The API Hub gateway monitored by the security monitoring condition. This should only be set if risk_assessment_type is API_HUB. Format: `projects/{project}/locations/{location}/plugins/{plugin}/instances/{instance}` |
| `createTime` | string (google-datetime) | Output only. The time of the security monitoring condition creation. |
| `include` | GoogleCloudApigeeV1BatchComputeSecurityAssessmentResultsRequestResourceArray | Include only these resources. |
| `includeAllResources` | GoogleCloudApigeeV1BatchComputeSecurityAssessmentResultsRequestIncludeAll | Include all resources under the scope. |
| `name` | string | Identifier. Name of the security monitoring condition resource. Format: organizations/{org}/securityMonitoringConditions/{security_monitoring_condition} |
| `profile` | string | Required. ID of security profile of the security monitoring condition. |
| `riskAssessmentType` | string enum | Optional. The risk assessment type of the security monitoring condition. Defaults to ADVANCED_API_SECURITY. Values: `RISK_ASSESSMENT_TYPE_UNSPECIFIED`, `APIGEE`, `API_HUB`. |
| `scope` | string | Optional. Scope of the security monitoring condition. When RiskAssessmentType is APIGEE, the scope should be set to the environment of the resources. When RiskAssessmentType is API_HUB, the scope should not be set. |
| `totalDeployedResources` | integer (int32) | Output only. Total number of deployed resources within scope. |
| `totalMonitoredResources` | integer (int32) | Output only. Total number of monitored resources within this condition. |
| `updateTime` | string (google-datetime) | Output only. The time of the security monitoring condition update. |

### `GoogleCloudApigeeV1SecurityProfile` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Description of the security profile. |
| `displayName` | string | DEPRECATED: DO NOT USE Display name of the security profile. |
| `environments` | `array<GoogleCloudApigeeV1SecurityProfileEnvironment>` | List of environments attached to security profile. |
| `maxScore` | integer (int32) | Output only. Maximum security score that can be generated by this profile. |
| `minScore` | integer (int32) | Output only. Minimum security score that can be generated by this profile. |
| `name` | string | Immutable. Name of the security profile resource. Format: organizations/{org}/securityProfiles/{profile} |
| `profileConfig` | GoogleCloudApigeeV1ProfileConfig | Required. Customized profile configuration that computes the security score. |
| `revisionCreateTime` | string (google-datetime) | Output only. The time when revision was created. |
| `revisionId` | string (int64) | Output only. Revision ID of the security profile. |
| `revisionPublishTime` | string (google-datetime) | Output only. DEPRECATED: DO NOT USE The time when revision was published. Once published, the security profile revision cannot be updated further and can be attached to environments. |
| `revisionUpdateTime` | string (google-datetime) | Output only. The time when revision was updated. |
| `scoringConfigs` | `array<GoogleCloudApigeeV1SecurityProfileScoringConfig>` | List of profile scoring configs in this revision. |

### `GoogleCloudApigeeV1SecurityProfileEnvironment` fields

| Field | Type | Description |
|---|---|---|
| `attachTime` | string (google-datetime) | Output only. Time at which environment was attached to the security profile. |
| `environment` | string | Output only. Name of the environment. |

### `GoogleCloudApigeeV1SecurityProfileEnvironmentAssociation` fields

| Field | Type | Description |
|---|---|---|
| `attachTime` | string (google-datetime) | Output only. The time when environment was attached to the security profile. |
| `name` | string | Immutable. The environment ID that the profile is attached to, e.g. `prod`. This is the bare environment ID, not a full resource name; see (internal link). |
| `securityProfileRevisionId` | string (int64) | DEPRECATED: DO NOT USE Revision ID of the security profile. |

### `GoogleCloudApigeeV1SecurityProfileScoringConfig` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Description of the config. |
| `scorePath` | string | Path of the component config used for scoring. |
| `title` | string | Title of the config. |

### `GoogleCloudApigeeV1SecurityProfileV2` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time of the security profile creation. |
| `description` | string | Optional. The description of the security profile. |
| `googleDefined` | boolean | Output only. Whether the security profile is google defined. |
| `name` | string | Identifier. Name of the security profile v2 resource. Format: organizations/{org}/securityProfilesV2/{profile} |
| `profileAssessmentConfigs` | `map<string, GoogleCloudApigeeV1SecurityProfileV2ProfileAssessmentConfig>` | Required. The configuration for each assessment in this profile. Key is the name/id of the assessment. |
| `riskAssessmentType` | string enum | Optional. The risk assessment type of the security profile. Defaults to ADVANCED_API_SECURITY. Values: `RISK_ASSESSMENT_TYPE_UNSPECIFIED`, `APIGEE`, `API_HUB`. |
| `updateTime` | string (google-datetime) | Output only. The time of the security profile update. |

### `GoogleCloudApigeeV1SecurityProfileV2ProfileAssessmentConfig` fields

| Field | Type | Description |
|---|---|---|
| `include` | GoogleCloudApigeeV1SecurityProfileV2ProfileAssessmentConfigApiHubGatewayTypeArray | Include only these Gateway Types. |
| `weight` | string enum | The weight of the assessment. Values: `WEIGHT_UNSPECIFIED`, `MINOR`, `MODERATE`, `MAJOR`. |

### `GoogleCloudApigeeV1SecurityProfileV2ProfileAssessmentConfigApiHubGatewayTypeArray` fields

| Field | Type | Description |
|---|---|---|
| `gatewayTypes` | `array<string enum>` | Required. The array of API Hub Gateway Types. Values: `API_HUB_GATEWAY_TYPE_UNSPECIFIED`, `APIGEE_X`, `APIGEE_HYBRID`, `APIGEE_EDGE`, `APIGEE_OPDK`. |

### `GoogleCloudApigeeV1SecurityReport` fields

| Field | Type | Description |
|---|---|---|
| `created` | string | Creation time of the query. |
| `displayName` | string | Display Name specified by the user. |
| `envgroupHostname` | string | Hostname is available only when query is executed at host level. |
| `error` | string | Error is set when query fails. |
| `executionTime` | string | ExecutionTime is available only after the query is completed. |
| `queryParams` | GoogleCloudApigeeV1SecurityReportMetadata | Contains information like metrics, dimenstions etc of the Security Report. |
| `reportDefinitionId` | string | Report Definition ID. |
| `result` | GoogleCloudApigeeV1SecurityReportResultMetadata | Result is available only after the query is completed. |
| `resultFileSize` | string | ResultFileSize is available only after the query is completed. |
| `resultRows` | string (int64) | ResultRows is available only after the query is completed. |
| `self` | string | Self link of the query. Example: `/organizations/myorg/environments/myenv/securityReports/9cfc0d85-0f30-46d6-ae6f-318d0cb961bd` or following format if query is running at host level: `/organizations/myorg/hostSecurityReports/9cfc0d85-0f30-46d6-ae6f-318d0cb961bd` |
| `state` | string | Query state could be "enqueued", "running", "completed", "expired" and "failed". |
| `updated` | string | Output only. Last updated timestamp for the query. |

### `GoogleCloudApigeeV1SecurityReportMetadata` fields

| Field | Type | Description |
|---|---|---|
| `dimensions` | `array<string>` | Dimensions of the SecurityReport. |
| `endTimestamp` | string (google-datetime) | End timestamp of the query range. |
| `metrics` | `array<string>` | Metrics of the SecurityReport. Example: \["name:bot_count,func:sum,alias:sum_bot_count"\] |
| `mimeType` | string | MIME type / Output format. |
| `startTimestamp` | string (google-datetime) | Start timestamp of the query range. |
| `timeUnit` | string | Query GroupBy time unit. Example: "seconds", "minute", "hour" |

### `GoogleCloudApigeeV1SecurityReportQuery` fields

| Field | Type | Description |
|---|---|---|
| `csvDelimiter` | string | Delimiter used in the CSV file, if `outputFormat` is set to `csv`. Defaults to the `,` (comma) character. Supported delimiter characters include comma (`,`), pipe (`\|`), and tab (`\t`). |
| `dimensions` | `array<string>` | A list of dimensions. https://docs.apigee.com/api-platform/analytics/analytics-reference#dimensions |
| `displayName` | string | Security Report display name which users can specify. |
| `envgroupHostname` | string | Hostname needs to be specified if query intends to run at host level. This field is only allowed when query is submitted by CreateHostSecurityReport where analytics data will be grouped by organization and hostname. |
| `filter` | string | Boolean expression that can be used to filter data. Filter expressions can be combined using AND/OR terms and should be fully parenthesized to avoid ambiguity. See Analytics metrics, dimensions, and filters reference https://docs.apigee.com/api-platform/analytics/analytics-reference for more information on the fields available to filter on. For more information on the tokens that you use to build filter expressions, see Filter expression syntax. https://docs.apigee.com/api-platform/analytics/asynch-reports-api#filter-expression-syntax |
| `groupByTimeUnit` | string | Time unit used to group the result set. Valid values include: second, minute, hour, day, week, or month. If a query includes groupByTimeUnit, then the result is an aggregation based on the specified time unit and the resultant timestamp does not include milliseconds precision. If a query omits groupByTimeUnit, then the resultant timestamp includes milliseconds precision. |
| `limit` | integer (int32) | Maximum number of rows that can be returned in the result. |
| `metrics` | `array<GoogleCloudApigeeV1SecurityReportQueryMetric>` | A list of Metrics. |
| `mimeType` | string | Valid values include: `csv` or `json`. Defaults to `json`. Note: Configure the delimiter for CSV output using the csvDelimiter property. |
| `reportDefinitionId` | string | Report Definition ID. |
| `timeRange` | any | Required. Time range for the query. Can use the following predefined strings to specify the time range: `last60minutes` `last24hours` `last7days` Or, specify the timeRange as a structure describing start and end timestamps in the ISO format: yyyy-mm-ddThh:mm:ssZ. Example: "timeRange": { "start": "2018-07-29T00:13:00Z", "end": "2018-08-01T00:18:00Z" } |

### `GoogleCloudApigeeV1SecurityReportQueryMetric` fields

| Field | Type | Description |
|---|---|---|
| `aggregationFunction` | string | Aggregation function: avg, min, max, or sum. |
| `alias` | string | Alias for the metric. Alias will be used to replace metric name in query results. |
| `name` | string | Required. Metric name. |
| `operator` | string | One of `+`, `-`, `/`, `%`, `*`. |
| `value` | string | Operand value should be provided when operator is set. |

### `GoogleCloudApigeeV1SecurityReportResultMetadata` fields

| Field | Type | Description |
|---|---|---|
| `expires` | string | Output only. Expire_time is set to 7 days after report creation. Query result will be unaccessable after this time. Example: "2021-05-04T13:38:52-07:00" |
| `self` | string | Self link of the query results. Example: `/organizations/myorg/environments/myenv/securityReports/9cfc0d85-0f30-46d6-ae6f-318d0cb961bd/result` or following format if query is running at host level: `/organizations/myorg/hostSecurityReports/9cfc0d85-0f30-46d6-ae6f-318d0cb961bd/result` |

### `GoogleCloudApigeeV1SecurityReportResultView` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | Error code when there is a failure. |
| `error` | string | Error message when there is a failure. |
| `metadata` | GoogleCloudApigeeV1SecurityReportMetadata | Metadata contains information like metrics, dimenstions etc of the security report. |
| `rows` | `array<any>` | Rows of security report result. Each row is a JSON object. Example: {sum(message_count): 1, developer_app: "(not set)",…} |
| `state` | string | State of retrieving ResultView. |

### `GoogleCloudApigeeV1SecuritySettings` fields

| Field | Type | Description |
|---|---|---|
| `mlRetrainingFeedbackEnabled` | boolean | Optional. If true the user consents to the use of ML models for Abuse detection. |
| `name` | string | Identifier. Full resource name is always `organizations/{org}/securitySettings`. |

### `GoogleCloudApigeeV1ServiceIssuersMapping` fields

| Field | Type | Description |
|---|---|---|
| `emailIds` | `array<string>` | List of trusted issuer email ids. |
| `service` | string | String indicating the Apigee service name. |

### `GoogleCloudApigeeV1Session` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | The debug session ID. |
| `timestampMs` | string (int64) | The first transaction creation timestamp in millisecond, recorded by UAP. |

### `GoogleCloudApigeeV1SetAddonEnablementRequest` fields

| Field | Type | Description |
|---|---|---|
| `analyticsEnabled` | boolean | If the Analytics should be enabled in the environment. |
| `apiSecurityEnabled` | boolean | If the API Security should be enabled in the environment. |

### `GoogleCloudApigeeV1SetAddonsRequest` fields

| Field | Type | Description |
|---|---|---|
| `addonsConfig` | GoogleCloudApigeeV1AddonsConfig | Required. Add-on configurations. |

### `GoogleCloudApigeeV1SharedFlow` fields

| Field | Type | Description |
|---|---|---|
| `latestRevisionId` | string | The id of the most recently created revision for this shared flow. |
| `metaData` | GoogleCloudApigeeV1EntityMetadata | Metadata describing the shared flow. |
| `name` | string | The ID of the shared flow. |
| `revision` | `array<string>` | A list of revisions of this shared flow. |
| `space` | string | Optional. The ID of the space associated with this shared flow. Any IAM policies applied to the space will control access to this shared flow. To learn how Spaces can be used to manage resources, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). |

### `GoogleCloudApigeeV1SharedFlowRevision` fields

| Field | Type | Description |
|---|---|---|
| `configurationVersion` | GoogleCloudApigeeV1ConfigVersion | The version of the configuration schema to which this shared flow conforms. The only supported value currently is majorVersion 4 and minorVersion 0. This setting may be used in the future to enable evolution of the shared flow format. |
| `contextInfo` | string | A textual description of the shared flow revision. |
| `createdAt` | string (int64) | Time at which this shared flow revision was created, in milliseconds since epoch. |
| `description` | string | Description of the shared flow revision. |
| `displayName` | string | The human readable name of this shared flow. |
| `entityMetaDataAsProperties` | `map<string, string>` | A Key-Value map of metadata about this shared flow revision. |
| `lastModifiedAt` | string (int64) | Time at which this shared flow revision was most recently modified, in milliseconds since epoch. |
| `name` | string | The resource ID of the parent shared flow. |
| `policies` | `array<string>` | A list of policy names included in this shared flow revision. |
| `resourceFiles` | GoogleCloudApigeeV1ResourceFiles | The resource files included in this shared flow revision. |
| `resources` | `array<string>` | A list of the resources included in this shared flow revision formatted as "{type}://{name}". |
| `revision` | string | The resource ID of this revision. |
| `sharedFlows` | `array<string>` | A list of the shared flow names included in this shared flow revision. |
| `type` | string | The string "Application" |

### `GoogleCloudApigeeV1Space` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Create timestamp of the space. |
| `displayName` | string | Optional. Display name of the space. |
| `name` | string | Output only. Identifier. Id of the space. This field is used as the resource name, and must follow AIP-122 (https://google.aip.dev/122) guidelines. |
| `updateTime` | string (google-datetime) | Output only. Last modified timestamp of the space. |

### `GoogleCloudApigeeV1Stats` fields

| Field | Type | Description |
|---|---|---|
| `environments` | `array<GoogleCloudApigeeV1StatsEnvironmentStats>` | List of query results on the environment level. |
| `hosts` | `array<GoogleCloudApigeeV1StatsHostStats>` | List of query results grouped by host. |
| `metaData` | GoogleCloudApigeeV1Metadata | Metadata information. |

### `GoogleCloudApigeeV1StatsEnvironmentStats` fields

| Field | Type | Description |
|---|---|---|
| `dimensions` | `array<GoogleCloudApigeeV1DimensionMetric>` | List of metrics grouped under dimensions. |
| `metrics` | `array<GoogleCloudApigeeV1Metric>` | In the final response, only one of the following fields will be present based on the dimensions provided. If no dimensions are provided, then only top-level metrics is provided. If dimensions are included, then there will be a top-level dimensions field under environments which will contain metrics values and the dimension name. Example: "environments": \[ { "dimensions": \[ { "metrics": \[ { "name": "sum(message_count)", "values": \[ "2.14049521E8" \] } \], "name": "nit_proxy" } \], "name": "prod" } \] or "environments": \[ { "metrics": \[ { "name": "sum(message_count)", "values": \[ "2.19026331E8" \] } \], "name": "prod" } \] List of metric values. |
| `name` | string | Name of the environment. |

### `GoogleCloudApigeeV1StatsHostStats` fields

| Field | Type | Description |
|---|---|---|
| `dimensions` | `array<GoogleCloudApigeeV1DimensionMetric>` | List of metrics grouped under dimensions. |
| `metrics` | `array<GoogleCloudApigeeV1Metric>` | In the final response, only one of the following fields will be present based on the dimensions provided. If no dimensions are provided, then only the top-level metrics are provided. If dimensions are included, then there will be a top-level dimensions field under hostnames which will contain metrics values and the dimension name. Example: "hosts": \[ { "dimensions": \[ { "metrics": \[ { "name": "sum(message_count)", "values": \[ "2.14049521E8" \] } \], "name": "nit_proxy" } \], "name": "example.com" } \] OR "hosts": \[ { "metrics": \[ { "name": "sum(message_count)", "values": \[ "2.19026331E8" \] } \], "name": "example.com" } \] List of metric values. |
| `name` | string | Hostname used in query. |

### `GoogleCloudApigeeV1Subscription` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Full name of the Pub/Sub subcription. Use the following structure in your request: `subscription "projects/foo/subscription/bar"` |

### `GoogleCloudApigeeV1SyncAuthorization` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string (byte) | Entity tag (ETag) used for optimistic concurrency control as a way to help prevent simultaneous updates from overwriting each other. For example, when you call \[getSyncAuthorization\](organizations/getSyncAuthorization) an ETag is returned in the response. Pass that ETag when calling the \[setSyncAuthorization\](organizations/setSyncAuthorization) to ensure that you are updating the correct version. If you don't pass the ETag in the call to `setSyncAuthorization`, then the existing authorization is overwritten indiscriminately. \*\*Note\*\*: We strongly recommend that you use the ETag in the read-modify-write cycle to avoid race conditions. |
| `identities` | `array<string>` | Required. Array of service accounts to grant access to control plane resources, each specified using the following format: `serviceAccount:` service-account-name. The service-account-name is formatted like an email address. For example: `my-synchronizer-manager-service_account@my_project_id.iam.gserviceaccount.com` You might specify multiple service accounts, for example, if you have multiple environments and wish to assign a unique service account to each one. The service accounts must have \*\*Apigee Synchronizer Manager\*\* role. See also Create service accounts (https://cloud.google.com/apigee/docs/hybrid/latest/sa-about#create-the-service-accounts). |

### `GoogleCloudApigeeV1TargetServer` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Optional. A human-readable description of this TargetServer. |
| `host` | string | Required. The host name this target connects to. Value must be a valid hostname as described by RFC-1123. |
| `isEnabled` | boolean | Optional. Enabling/disabling a TargetServer is useful when TargetServers are used in load balancing configurations, and one or more TargetServers need to taken out of rotation periodically. Defaults to true. |
| `name` | string | Required. The resource id of this target server. |
| `port` | integer (int32) | Required. The port number this target connects to on the given host. Value must be between 1 and 65535, inclusive. |
| `protocol` | string enum | Immutable. The protocol used by this TargetServer. Values: `PROTOCOL_UNSPECIFIED`, `HTTP`, `HTTP2`, `GRPC_TARGET`, `GRPC`, `EXTERNAL_CALLOUT`. `PROTOCOL_UNSPECIFIED` defaults to `HTTP`. |
| `sSLInfo` | GoogleCloudApigeeV1TlsInfo | Optional. Specifies TLS configuration info for this TargetServer. The JSON name is `sSLInfo` for legacy/backwards compatibility reasons -- Edge originally supported SSL, and the name is still used for TLS configuration. |

### `GoogleCloudApigeeV1TargetServerConfig` fields

| Field | Type | Description |
|---|---|---|
| `enabled` | boolean | Whether the target server is enabled. An empty/omitted value for this field should be interpreted as true. |
| `host` | string | Host name of the target server. |
| `name` | string | Target server revision name in the following format: `organizations/{org}/environments/{env}/targetservers/{targetserver}/revisions/{rev}` |
| `port` | integer (int32) | Port number for the target server. |
| `protocol` | string enum | The protocol used by this target server. Values: `PROTOCOL_UNSPECIFIED`, `HTTP`, `HTTP2`, `GRPC_TARGET`, `GRPC`, `EXTERNAL_CALLOUT`. `PROTOCOL_UNSPECIFIED` defaults to `HTTP`. |
| `tlsInfo` | GoogleCloudApigeeV1TlsInfoConfig | TLS settings for the target server. |

### `GoogleCloudApigeeV1TestDatastoreResponse` fields

| Field | Type | Description |
|---|---|---|
| `error` | string | Output only. Error message of test connection failure |
| `state` | string | Output only. It could be `completed` or `failed` |

### `GoogleCloudApigeeV1TlsInfo` fields

| Field | Type | Description |
|---|---|---|
| `ciphers` | `array<string>` | The SSL/TLS cipher suites to be used. For programmable proxies, it must be one of the cipher suite names listed in: http://docs.oracle.com/javase/8/docs/technotes/guides/security/StandardNames.html#ciphersuites. For configurable proxies, it must follow the configuration specified in: https://commondatastorage.googleapis.com/chromium-boringssl-docs/ssl.h.html#Cipher-suite-configuration. This setting has no effect for configurable proxies when negotiating TLS 1.3. |
| `clientAuthEnabled` | boolean | Optional. Enables two-way TLS. |
| `commonName` | GoogleCloudApigeeV1TlsInfoCommonName | The TLS Common Name of the certificate. |
| `enabled` | boolean | Required. Enables TLS. If false, neither one-way nor two-way TLS will be enabled. |
| `enforce` | boolean | TLS is strictly enforced. |
| `ignoreValidationErrors` | boolean | If true, Edge ignores TLS certificate errors. Valid when configuring TLS for target servers and target endpoints, and when configuring virtual hosts that use 2-way TLS. When used with a target endpoint/target server, if the backend system uses SNI and returns a cert with a subject Distinguished Name (DN) that does not match the hostname, there is no way to ignore the error and the connection fails. |
| `keyAlias` | string | Required if `client_auth_enabled` is true. The resource ID for the alias containing the private key and cert. |
| `keyStore` | string | Required if `client_auth_enabled` is true. The resource ID of the keystore. |
| `protocols` | `array<string>` | The TLS versioins to be used. |
| `trustStore` | string | The resource ID of the truststore. |

### `GoogleCloudApigeeV1TlsInfoCommonName` fields

| Field | Type | Description |
|---|---|---|
| `value` | string | The TLS Common Name string of the certificate. |
| `wildcardMatch` | boolean | Indicates whether the cert should be matched against as a wildcard cert. |

### `GoogleCloudApigeeV1TlsInfoConfig` fields

| Field | Type | Description |
|---|---|---|
| `ciphers` | `array<string>` | List of ciphers that are granted access. |
| `clientAuthEnabled` | boolean | Flag that specifies whether client-side authentication is enabled for the target server. Enables two-way TLS. |
| `commonName` | GoogleCloudApigeeV1CommonNameConfig | Common name to validate the target server against. |
| `enabled` | boolean | Flag that specifies whether one-way TLS is enabled. Set to `true` to enable one-way TLS. |
| `enforce` | boolean | Flag that enforces TLS settings |
| `ignoreValidationErrors` | boolean | Flag that specifies whether to ignore TLS certificate validation errors. Set to `true` to ignore errors. |
| `keyAlias` | string | Name of the alias used for client-side authentication in the following format: `organizations/{org}/environments/{env}/keystores/{keystore}/aliases/{alias}` |
| `keyAliasReference` | GoogleCloudApigeeV1KeyAliasReference | Reference name and alias pair to use for client-side authentication. |
| `protocols` | `array<string>` | List of TLS protocols that are granted access. |
| `trustStore` | string | Name of the keystore or keystore reference containing trusted certificates for the server in the following format: `organizations/{org}/environments/{env}/keystores/{keystore}` or `organizations/{org}/environments/{env}/references/{reference}` |

### `GoogleCloudApigeeV1TraceConfig` fields

| Field | Type | Description |
|---|---|---|
| `endpoint` | string | Required. Endpoint of the exporter. |
| `exporter` | string enum | Required. Exporter that is used to view the distributed trace captured using the chosen trace protocol. An exporter sends traces to any backend that is capable of consuming them. Recorded spans can be exported by registered exporters. Values: `EXPORTER_UNSPECIFIED`, `JAEGER`, `CLOUD_TRACE`, `OPEN_TELEMETRY_COLLECTOR`, `OPEN_TELEMETRY_CLOUD_TRACE`. |
| `mtlsConfig` | GoogleCloudApigeeV1TraceConfigOtelMtlsConfig | Optional. mTLS configuration for the OTel Collector endpoint. Required when `otel_collector_security_scheme` == MTLS; must not be set otherwise. |
| `otelCollectorSecurityScheme` | string enum | Optional. The security scheme for the OTel Collector endpoint. Defaults to NONE (unauthenticated OTLP/HTTP), preserving today's behavior for existing configurations. Only applicable when `exporter` == OPEN_TELEMETRY_COLLECTOR. Values: `OTEL_COLLECTOR_SECURITY_SCHEME_UNSPECIFIED`, `NONE`, `MTLS`. |
| `samplingConfig` | GoogleCloudApigeeV1TraceSamplingConfig | Distributed trace configuration for all API proxies in an environment. You can also override the configuration for a specific API proxy using the distributed trace configuration overrides API. |
| `spanSemantics` | string enum | Optional. The span semantics to use. Configuration Requirements (if span_semantics is OTEL): - trace_protocol must be OTLP. Values: `SPAN_SEMANTICS_UNSPECIFIED`, `LEGACY`, `OTEL`. `SPAN_SEMANTICS_UNSPECIFIED` defaults to `LEGACY`. |
| `traceProtocol` | string enum | Optional. The trace protocol to use. Configuration Requirements (if trace_protocol is OTLP): - Allowed Exporters: CLOUD_TRACE or OPEN_TELEMETRY_COLLECTOR. - If Exporter is OPEN_TELEMETRY_COLLECTOR: - endpoint refers to a valid OTLP collector URL. - If Exporter is CLOUD_TRACE: - endpoint refers to a valid project ID. Values: `TRACE_PROTOCOL_UNSPECIFIED`, `OPEN_CENSUS`, `OTLP`. `TRACE_PROTOCOL_UNSPECIFIED` defaults to `OPEN_CENSUS`. |

### `GoogleCloudApigeeV1TraceConfigOtelMtlsConfig` fields

| Field | Type | Description |
|---|---|---|
| `keyAlias` | string | Required. Plain alias ID within `key_store` that contains the client key/cert used for mTLS. |
| `keyStore` | string | Required. Keystore holding the client-side key/cert alias. Accepts either a plain keystore ID (e.g. `my-keystore`) resolving to `organizations/{org}/environments/{env}/keystores/{key_store}`, or a reference URI of the form `ref://{referenceID}` that points to a Reference whose `resource_type` is `KeyStore`. |
| `trustStore` | string | Required. Truststore holding the CA(s) that signed the OTel Collector's server certificate. Accepts either a plain keystore ID (e.g. `my-truststore`) resolving to `organizations/{org}/environments/{env}/keystores/{trust_store}`, or a reference URI of the form `ref://{referenceID}` that points to a Reference whose `resource_type` is `KeyStore` (used as a truststore). |

### `GoogleCloudApigeeV1TraceConfigOverride` fields

| Field | Type | Description |
|---|---|---|
| `apiProxy` | string | ID of the API proxy that will have its trace configuration overridden. |
| `name` | string | ID of the trace configuration override specified as a system-generated UUID. |
| `samplingConfig` | GoogleCloudApigeeV1TraceSamplingConfig | Trace configuration to override. |

### `GoogleCloudApigeeV1TraceSamplingConfig` fields

| Field | Type | Description |
|---|---|---|
| `sampler` | string enum | Sampler of distributed tracing. OFF is the default value. Values: `SAMPLER_UNSPECIFIED`, `OFF`, `PROBABILITY`. |
| `samplingRate` | number (float) | Field sampling rate. This value is only applicable when using the PROBABILITY sampler. The supported values are > 0 and <= 0.5. |

### `GoogleCloudApigeeV1UpdateAppGroupAppKeyRequest` fields

| Field | Type | Description |
|---|---|---|
| `action` | string | Approve or revoke the consumer key by setting this value to `approve` or `revoke` respectively. The `Content-Type` header, if set, must be set to `application/octet-stream`, with empty body. |
| `apiProducts` | `array<string>` | The list of API products that will be associated with the credential. This list will be appended to the existing list of associated API Products for this App Key. Duplicates will be ignored. |
| `appGroupAppKey` | GoogleCloudApigeeV1AppGroupAppKey | Note that only Scopes and Attributes of the AppGroupAppKey can be amended. Scopes and Attributes mentioned in the request will be inserted and the existing scopes and attributes will be removed. |

### `GoogleCloudApigeeV1UpdateError` fields

| Field | Type | Description |
|---|---|---|
| `code` | string enum | Status code. Values: `OK`, `CANCELLED`, `UNKNOWN`, `INVALID_ARGUMENT`, `DEADLINE_EXCEEDED`, `NOT_FOUND`, `ALREADY_EXISTS`, `PERMISSION_DENIED`, `UNAUTHENTICATED`, `RESOURCE_EXHAUSTED`, `FAILED_PRECONDITION`, `ABORTED`, `OUT_OF_RANGE`, `UNIMPLEMENTED`, `INTERNAL`, `UNAVAILABLE`, `DATA_LOSS`. |
| `message` | string | User-friendly error message. |
| `resource` | string | The sub resource specific to this error (e.g. a proxy deployed within the EnvironmentConfig). If empty the error refers to the top level resource. |
| `type` | string | A string that uniquely identifies the type of error. This provides a more reliable means to deduplicate errors across revisions and instances. |

### `GoogleCloudApigeeV1UpdateSecurityIncidentRequest` fields

| Field | Type | Description |
|---|---|---|
| `securityIncident` | GoogleCloudApigeeV1SecurityIncident | Required. The security incident to update. Must contain all existing populated fields of the current incident. |
| `updateMask` | string (google-fieldmask) | Required. The list of fields to update. Allowed fields are: - observability |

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
| `condition` | GoogleTypeExpr | The condition that is associated with this binding. If the condition evaluates to `true`, then this binding applies to the current request. If the condition evaluates to `false`, then this binding does not apply to the current request. However, a different role binding might grant the same role to one or more of the principals in this binding. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |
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

### `GoogleRpcPreconditionFailure` fields

| Field | Type | Description |
|---|---|---|
| `violations` | `array<GoogleRpcPreconditionFailureViolation>` | Describes all precondition violations. |

### `GoogleRpcPreconditionFailureViolation` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | A description of how the precondition failed. Developers can use this description to understand how to fix the failure. For example: "Terms of service not accepted". |
| `subject` | string | The subject, relative to the type, that failed. For example, "google.com/cloud" relative to the "TOS" type would indicate which terms of service is being referenced. |
| `type` | string | The type of PreconditionFailure. We recommend using a service-specific enum type to define the supported precondition violation subjects. For example, "TOS" for "Terms of Service violation". |

### `GoogleRpcStatus` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

### `GoogleTypeExpr` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Optional. Description of the expression. This is a longer text which describes the expression, e.g. when hovered over it in a UI. |
| `expression` | string | Textual representation of an expression in Common Expression Language syntax. |
| `location` | string | Optional. String indicating the location of the expression for error reporting, e.g. a file name and a position in the file. |
| `title` | string | Optional. Title for the expression, i.e. a short string describing its purpose. This can be used e.g. in UIs which allow to enter the expression. |

### `GoogleTypeInterval` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | Optional. Exclusive end of the interval. If specified, a Timestamp matching this interval will have to be before the end. |
| `startTime` | string (google-datetime) | Optional. Inclusive start of the interval. If specified, a Timestamp matching this interval will have to be the same or after the start. |

### `GoogleTypeMoney` fields

| Field | Type | Description |
|---|---|---|
| `currencyCode` | string | The three-letter currency code defined in ISO 4217. |
| `nanos` | integer (int32) | Number of nano (10^-9) units of the amount. The value must be between -999,999,999 and +999,999,999 inclusive. If `units` is positive, `nanos` must be positive or zero. If `units` is zero, `nanos` can be positive, zero, or negative. If `units` is negative, `nanos` must be negative or zero. For example $-1.75 is represented as `units`=-1 and `nanos`=-750,000,000. |
| `units` | string (int64) | The whole units of the amount. For example if `currencyCode` is `"USD"`, then 1 unit is one US dollar. |

### `GoogleTypeTimeOfDay` fields

| Field | Type | Description |
|---|---|---|
| `hours` | integer (int32) | Hours of a day in 24 hour format. Must be greater than or equal to 0 and typically must be less than or equal to 23. An API may choose to allow the value "24:00:00" for scenarios like business closing time. |
| `minutes` | integer (int32) | Minutes of an hour. Must be greater than or equal to 0 and less than or equal to 59. |
| `nanos` | integer (int32) | Fractions of seconds, in nanoseconds. Must be greater than or equal to 0 and less than or equal to 999,999,999. |
| `seconds` | integer (int32) | Seconds of a minute. Must be greater than or equal to 0 and typically must be less than or equal to 59. An API may allow the value 60 if it allows leap-seconds. |

## Notes

- Generated from the Discovery document(s) v1 of `apigee` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/apigee.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261006) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/apigee.v1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Adapted from the Discovery document: the JSON and YAML examples of the `Policy` description grant `roles/resourcemanager.organizationAdmin` to `domain:google.com`, a real domain; this page writes that member as `domain:example.com`, a domain reserved for examples (RFC 2606). The examples show the policy format only: do not apply them as they are, and grant each principal only the narrowest role it needs on the target resource.
- Adapted from the Discovery document: the `AuditConfig` description embeds an "Example Policy with multiple AuditConfigs" in one line with the proto field names (`audit_configs`, `audit_log_configs`, `log_type`, `exempted_members`); this page shows it as a JSON block of a `Policy` with the REST JSON (camelCase) field names; the values are unchanged.
- Corrected from the Discovery document: the JSON example in the `Policy` description (the `google.iam.v1` text shared by the IAM methods) has a trailing comma after the `condition.expression` value (`"expression": "request.time < timestamp('2020-10-01T00:00:00.000Z')", } }`), which is not valid JSON; the same comma is in the proto comment. This page shows the example as a JSON block without that comma. The Discovery text of the YAML example has lost its line breaks and indentation, so the YAML block is taken from the proto comment (`google/iam/v1/policy.proto`, https://github.com/googleapis/googleapis/blob/5ce024537af135bb2a0d3228072dd660047956aa/google/iam/v1/policy.proto, commit `5ce0245`, retrieved 2026-11-21).
- Corrected from the Discovery document (the text above is verbatim): `Subscription.name` ("Full name of the Pub/Sub subcription") gives `subscription "projects/foo/subscription/bar"` (singular `subscription`); Pub/Sub subscription names have the form `projects/{project}/subscriptions/{sub}` (the `subscription` parameter of `pubsub.projects.subscriptions.get` in the pinned `pubsub.v1` Discovery document, path pattern `^projects/[^/]+/subscriptions/[^/]+$`).
- Corrected from the Discovery document: the `AuditLogConfig` description gives the example `{ "audit_log_configs": [ { "log_type": "DATA_READ", "exempted_members": [ "user:jose@example.com" ] }, { "log_type": "DATA_WRITE" } ] }`, which is the `auditLogConfigs` array of the parent `AuditConfig` written with proto field names, not an `AuditLogConfig` value; the table shows the two array elements as `AuditLogConfig` values with the REST JSON (camelCase) field names `logType` and `exemptedMembers` (a whole `AuditConfig` with the same values in REST JSON: `{ "service": "allServices", "auditLogConfigs": [ { "logType": "DATA_READ", "exemptedMembers": [ "user:jose@example.com" ] }, { "logType": "DATA_WRITE" } ] }`).
- Corrected from the Discovery document: the `TestIamPermissionsResponse.permissions` description reads "A subset of `TestPermissionsRequest.permissions` that the caller is allowed."; the same text is in the `google.iam.v1` proto, where the request message of `TestIamPermissions` is `TestIamPermissionsRequest` (`google/iam/v1/iam_policy.proto`, https://github.com/googleapis/googleapis/blob/5ce024537af135bb2a0d3228072dd660047956aa/google/iam/v1/iam_policy.proto, commit `5ce0245`, retrieved 2026-11-21).
- Corrected from the Discovery document: the upstream tooling markers `LINT.IfChange(allowed_update_fields_comment)` and `LINT.ThenChange()` are removed from the `updateMask` description of `apigee.organizations.environments.securityIncidents.patch` and of `GoogleCloudApigeeV1UpdateSecurityIncidentRequest` (the remaining text, "Allowed fields are: - observability", is verbatim); they are not part of the API contract.
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- Google-internal links in the Discovery descriptions (short links `go/`, `b/`, `cs/`, `google3/` and `yaqs/`, their `http://` forms such as `http://go/...`, and links to Google-internal hosts such as `*.corp.google.com` and `*.googleplex.com`, with or without a scheme) are replaced with `(internal link)`; they are not reachable outside Google.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `GoogleCloudApigeeV1SecurityProfile.displayName` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "DEPRECATED: DO NOT USE Display name of the security profile."
- Deprecated: `GoogleCloudApigeeV1SecurityProfile.revisionPublishTime` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "DEPRECATED: DO NOT USE The time when revision was published."
- Deprecated: `GoogleCloudApigeeV1SecurityProfileEnvironmentAssociation.securityProfileRevisionId` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "DEPRECATED: DO NOT USE Revision ID of the security profile."
- Source: https://apigee.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
