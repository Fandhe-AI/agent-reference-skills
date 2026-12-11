---
source: https://securityposture.googleapis.com/$discovery/rest?version=v1
---

# Security Posture API message schemas (securityposture)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/securityposture/`.

### `AssetDetails`

- Details of a Cloud Asset Inventory asset that caused a violation.
- Version: v1

### `CancelOperationRequest`

- The request message for Operations.CancelOperation.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `ComplianceStandard`

- Information about a compliance standard that the policy helps enforce.
- Version: v1

### `Constraint`

- Metadata for a constraint in a Policy.
- Version: v1

### `CreateIaCValidationReportRequest`

- Request message for CreateIaCValidationReport.
- Version: v1

### `CustomConfig`

- A custom module configuration for Security Health Analytics. Use `CustomConfig` to create custom detectors that generate custom findings for resources that you specify.
- Version: v1

### `CustomOutputSpec`

- Definitions of custom source properties that can appear in findings.
- Version: v1

### `Empty`

- A generic empty message that you can re-use to avoid defining duplicated empty messages in your APIs. A typical example is to use it as the request or the response type of an API method. For instance: service Foo { rpc Bar(google.protobuf.Empty) returns (google.protobuf.Empty); }
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Expr`

- Represents a textual expression in the Common Expression Language (CEL) syntax. CEL is a C-like expression language. The syntax and semantics of CEL are documented at https://github.com/google/cel-spec. Example (Comparison): title: "Summary size limit" description: "Determines if a summary is less than 100 chars" expression: "document.summary.size() < 100" Example (Equality): title: "Requestor is owner" description: "Determines if requestor is the document owner" expression: "document.owner == request.auth.claims.email" Example (Logic): title: "Public documents" description: "Determine whether the document should be publicly visible" expression: "document.type != 'private' && document.type != 'internal'" Example (Data Manipulation): title: "Notification string" description: "Create a notification string with a timestamp." expression: "'New message received at ' + string(document.create_time)" The exact variables and functions that may be referenced within an expression are determined by the service that evaluates it. See the service documentation for additional information.
- Version: v1

### `ExtractPostureRequest`

- Request message for ExtractPosture.
- Version: v1

### `GoogleCloudSecuritypostureV1CustomConstraint`

- A custom, user-defined constraint. You can apply the constraint only to the resource types specified in the constraint, and only within the organization where the constraint is defined. \_When you create a custom constraint, it is not enforced automatically.\_ You must use an organization policy to enforce the constraint (https://cloud.google.com/resource-manager/help/organization-policy/constraints/enforce).
- Version: v1

### `GoogleCloudSecuritypostureV1PolicyRule`

- A rule that defines the allowed and denied values for an organization policy constraint.
- Version: v1

### `GoogleCloudSecuritypostureV1PolicyRuleStringValues`

- The allowed and denied values for a list constraint. For all constraints, these fields can contain literal values. Optionally, you can add the `is:` prefix to these values. If the value contains a colon (`:`), then the `is:` prefix is required. Some constraints allow you to specify a portion of the resource hierarchy, known as a \_hierarchy subtree\_ (https://cloud.google.com/resource-manager/help/organization-policy/hierarchy-subtree), that the constraint applies to. To specify a hierarchy subtree, use the `under:` prefix, followed by a value with one of these formats: - `projects/{project_id}` (for example, `projects/tokyo-rain-123`) - `folders/{folder_id}` (for example, `folders/1234567890123`) - `organizations/{organization_id}` (for example, `organizations/123456789012`) A constraint's `supports_under` field indicates whether you can specify a hierarchy subtree. To learn which predefined constraints let you specify a hierarchy subtree, see the constraints reference (https://cloud.google.com/resource-manager/help/organization-policy/constraints/reference).
- Version: v1

### `IaC`

- Details of an infrastructure-as-code (IaC) configuration.
- Version: v1

### `IaCValidationReport`

- Details of an infrastructure-as-code (IaC) validation report.
- Version: v1

### `ListLocationsResponse`

- The response message for Locations.ListLocations.
- Version: v1

### `ListOperationsResponse`

- The response message for Operations.ListOperations.
- Version: v1

### `ListPostureDeploymentsResponse`

- Response message for ListPostureDeployments.
- Version: v1

### `ListPostureRevisionsResponse`

- Response message for ListPostureRevisions.
- Version: v1

### `ListPostureTemplatesResponse`

- Response message for ListPostureTemplates.
- Version: v1

### `ListPosturesResponse`

- Response message for ListPostures.
- Version: v1

### `ListReportsResponse`

- Response message for ListReports.
- Version: v1

### `Location`

- A resource that represents a Google Cloud location.
- Version: v1

### `Operation`

- This resource represents a long-running operation that is the result of a network API call.
- Version: v1

### `OperationMetadata`

- Metadata for an Operation.
- Version: v1

### `OrgPolicyConstraint`

- A predefined organization policy constraint.
- Version: v1

### `OrgPolicyConstraintCustom`

- A custom organization policy constraint.
- Version: v1

### `Policy`

- The details of a policy, including the constraints that it includes.
- Version: v1

### `PolicyDetails`

- Details of a policy that was violated.
- Version: v1

### `PolicySet`

- A group of one or more Policy resources.
- Version: v1

### `Posture`

- The details of a posture.
- Version: v1

### `PostureDeployment`

- Details for a Posture deployment on an organization, folder, or project. You can deploy at most one posture to each organization, folder, or project. The parent resource for a posture deployment is always the organization, even if the deployment applies to a folder or project.
- Version: v1

### `PostureDetails`

- Details of a posture deployment.
- Version: v1

### `PostureTemplate`

- The details of a posture template.
- Version: v1

### `Property`

- A name-value pair used as a custom source property.
- Version: v1

### `Report`

- Details of a report.
- Version: v1

### `ResourceSelector`

- A selector for the resource types to run the detector on.
- Version: v1

### `ResourceTypes`

- Set multiple resource types for one policy, for example: resourceTypes: included: - compute.googleapis.com/Instance - compute.googleapis.com/Disk Constraint definition contains an empty resource type in order to support multiple resource types in the policy. Only supports managed constraints. Method type is `GOVERN_TAGS`.
- Version: v1

### `SecurityHealthAnalyticsCustomModule`

- A custom module for Security Health Analytics.
- Version: v1

### `SecurityHealthAnalyticsModule`

- A built-in detector for Security Health Analytics.
- Version: v1

### `Status`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v1

### `Violation`

- Details of a violation.
- Version: v1

### Shape of `AssetDetails`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "asset": "string",
  "assetType": "string"
}
```

### Example `AssetDetails` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "asset": "",
  "assetType": ""
}
```

## Options / Props

### `AssetDetails` fields

| Field | Type | Description |
|---|---|---|
| `asset` | string | Information about the Cloud Asset Inventory asset that violated a policy. The format of this information can change at any time without prior notice. Your application must not depend on this information in any way. |
| `assetType` | string | The type of Cloud Asset Inventory asset. For a list of asset types, see Supported asset types (https://cloud.google.com/asset-inventory/docs/supported-asset-types). |

### `ComplianceStandard` fields

| Field | Type | Description |
|---|---|---|
| `control` | string | Optional. The control in the compliance standard that the policy helps enforce. For example, `AC-3`. |
| `standard` | string | Optional. The compliance standard that the policy helps enforce. For example, `NIST SP 800-53`. |

### `Constraint` fields

| Field | Type | Description |
|---|---|---|
| `orgPolicyConstraint` | OrgPolicyConstraint | Optional. A predefined organization policy constraint. |
| `orgPolicyConstraintCustom` | OrgPolicyConstraintCustom | Optional. A custom organization policy constraint. |
| `securityHealthAnalyticsCustomModule` | SecurityHealthAnalyticsCustomModule | Optional. A custom module for Security Health Analytics. |
| `securityHealthAnalyticsModule` | SecurityHealthAnalyticsModule | Optional. A built-in detector for Security Health Analytics. |

### `CreateIaCValidationReportRequest` fields

| Field | Type | Description |
|---|---|---|
| `iac` | IaC | Required. The infrastructure-as-code (IaC) configuration to validate. |

### `CustomConfig` fields

| Field | Type | Description |
|---|---|---|
| `customOutput` | CustomOutputSpec | Optional. Definitions of custom source properties to include in findings. |
| `description` | string | Optional. A description of the vulnerability or misconfiguration that the custom module detects. The description appears in each finding. Provide enough information to help an investigator understand the finding. The value must be enclosed in quotation marks. |
| `predicate` | Expr | Required. The Common Expression Language (CEL) expression to evaluate. When the expression evaluates to `true` for a resource, a finding is generated. |
| `recommendation` | string | Required. An explanation of the steps that security teams can take to resolve the detected issue. The explanation appears in each finding. |
| `resourceSelector` | ResourceSelector | Required. The resource types that the custom module operates on. |
| `severity` | string enum | Required. The severity of findings generated by the custom module. Values: `SEVERITY_UNSPECIFIED`, `CRITICAL`, `HIGH`, `MEDIUM`, `LOW`. |

### `CustomOutputSpec` fields

| Field | Type | Description |
|---|---|---|
| `properties` | `array<Property>` | Optional. The custom source properties that can appear in findings. |

### `Expr` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Optional. Description of the expression. This is a longer text which describes the expression, e.g. when hovered over it in a UI. |
| `expression` | string | Textual representation of an expression in Common Expression Language syntax. |
| `location` | string | Optional. String indicating the location of the expression for error reporting, e.g. a file name and a position in the file. |
| `title` | string | Optional. Title for the expression, i.e. a short string describing its purpose. This can be used e.g. in UIs which allow to enter the expression. |

### `ExtractPostureRequest` fields

| Field | Type | Description |
|---|---|---|
| `postureId` | string | Required. An identifier for the posture. |
| `workload` | string | Required. The organization, folder, or project from which policies are extracted. Must be within the organization defined in parent. Use one of the following formats: \* `organization/{organization_number}` \* `folder/{folder_number}` \* `project/{project_number}` |

### `GoogleCloudSecuritypostureV1CustomConstraint` fields

| Field | Type | Description |
|---|---|---|
| `actionType` | string enum | Whether to allow or deny the action. Values: `ACTION_TYPE_UNSPECIFIED`, `ALLOW`, `DENY`. |
| `condition` | string | A Common Expression Language (CEL) condition expression that must evaluate to `true` for the constraint to be enforced. The maximum length is 1000 characters. For example: + `resource.instanceName.matches('(production\|test)_(.+_)?[\d]+')`: Evaluates to `true` if the resource's `instanceName` attribute contains the following: + The prefix `production` or `test` + An underscore (`_`) + Optional: One or more characters, followed by an underscore (`_`) + One or more digits + `resource.management.auto_upgrade == true`: Evaluates to `true` if the resource's `management.auto_upgrade` attribute is `true`. |
| `description` | string | A description of the constraint. The maximum length is 2000 characters. |
| `displayName` | string | A display name for the constraint. The maximum length is 200 characters. |
| `methodTypes` | `array<string enum>` | The types of operations that the constraint applies to. Values: `METHOD_TYPE_UNSPECIFIED`, `CREATE`, `UPDATE`, `DELETE`. |
| `name` | string | Immutable. The name of the constraint, in the format `organizations/{organization_id}/customConstraints/custom.{custom_constraint_id}`. For example, `organizations/123456789012/customConstraints/custom.createOnlyE2TypeVms`. Must contain 1 to 62 characters, excluding the prefix `organizations/{organization_id}/customConstraints/custom.`. |
| `resourceTypes` | `array<string>` | Immutable. The resource type that the constraint applies to, in the format `{canonical_service_name}/{resource_type_name}`. For example, `compute.googleapis.com/Instance`. |
| `updateTime` | string (google-datetime) | Output only. The last time at which the constraint was updated or created. |

### `GoogleCloudSecuritypostureV1PolicyRule` fields

| Field | Type | Description |
|---|---|---|
| `allowAll` | boolean | Whether to allow any value for a list constraint. Valid only for list constraints. |
| `condition` | Expr | A condition that determines whether this rule is used to evaluate the policy. When set, the google.type.Expr.expression field must contain 1 to 10 subexpressions, joined by the `\|\|` or `&&` operators. Each subexpression must use the `resource.matchTag()`, `resource.matchTagId()`, `resource.hasTagKey()`, or `resource.hasTagKeyId()` Common Expression Language (CEL) function. The `resource.matchTag()` function takes the following arguments: \* `key_name`: the namespaced name of the tag key, with the organization ID and a slash (`/`) as a prefix; for example, `123456789012/environment` \* `value_name`: the short name of the tag value For example: `resource.matchTag('123456789012/environment, 'prod')` The `resource.matchTagId()` function takes the following arguments: \* `key_id`: the permanent ID of the tag key; for example, `tagKeys/123456789012` \* `value_id`: the permanent ID of the tag value; for example, `tagValues/567890123456` For example: `resource.matchTagId('tagKeys/123456789012', 'tagValues/567890123456')` The `resource.hasTagKey()` function takes the following argument: \* `key_name`: the namespaced name of the tag key, with the organization ID and a slash (`/`) as a prefix; for example, `123456789012/environment` For example: `resource.hasTagKey('123456789012/environment')` The `resource.hasTagKeyId()` function takes the following arguments: \* `key_id`: the permanent ID of the tag key; for example, `tagKeys/123456789012` For example: `resource.hasTagKeyId('tagKeys/123456789012')` |
| `denyAll` | boolean | Whether to deny all values for a list constraint. Valid only for list constraints. |
| `enforce` | boolean | Whether to enforce the constraint. Valid only for boolean constraints. |
| `parameters` | `map<string, any>` | Optional. Required for managed constraints if parameters are defined. Passes parameter values when policy enforcement is enabled. Ensure that parameter value types match those defined in the constraint definition. For example: { "allowedLocations": \["us-east1", "us-west1"\], "allowAll": true } |
| `resourceTypes` | ResourceTypes | Optional. The resource types policies can support, only used for managed constraints. Method type is `GOVERN_TAGS`. |
| `values` | GoogleCloudSecuritypostureV1PolicyRuleStringValues | The allowed and denied values for a list constraint. Valid only for list constraints. |

### `GoogleCloudSecuritypostureV1PolicyRuleStringValues` fields

| Field | Type | Description |
|---|---|---|
| `allowedValues` | `array<string>` | The allowed values for the constraint. |
| `deniedValues` | `array<string>` | The denied values for the constraint. |

### `IaC` fields

| Field | Type | Description |
|---|---|---|
| `tfPlan` | string (byte) | Optional. A Terraform plan file, formatted as a stringified JSON object. To learn how to generate a Terraform plan file in JSON format, see JSON output format (https://developer.hashicorp.com/terraform/internals/json-format) in the Terraform documentation. |

### `IaCValidationReport` fields

| Field | Type | Description |
|---|---|---|
| `note` | string | Additional information about the report. |
| `violations` | `array<Violation>` | A list of every Violation found in the IaC configuration. |

### `ListLocationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `locations` | `array<Location>` | A list of locations that matches the specified filter in the request. |
| `nextPageToken` | string | The standard List next-page token. |

### `ListOperationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | The standard List next-page token. |
| `operations` | `array<Operation>` | A list of operations that matches the specified filter in the request. |
| `unreachable` | `array<string>` | Unordered list. Unreachable resources. Populated when the request sets `ListOperationsRequest.return_partial_success` and reads across collections. For example, when attempting to list all resources across all supported locations. |

### `ListPostureDeploymentsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A pagination token. To retrieve the next page of results, call the method again with this token. |
| `postureDeployments` | `array<PostureDeployment>` | The list of PostureDeployment resources. |
| `unreachable` | `array<string>` | Locations that were temporarily unavailable and could not be reached. |

### `ListPostureRevisionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A pagination token. To retrieve the next page of results, call the method again with this token. |
| `revisions` | `array<Posture>` | The list of revisions for the Posture. |

### `ListPostureTemplatesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A pagination token. To retrieve the next page of results, call the method again with this token. |
| `postureTemplates` | `array<PostureTemplate>` | The list of PostureTemplate resources. |

### `ListPosturesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A pagination token. To retrieve the next page of results, call the method again with this token. |
| `postures` | `array<Posture>` | The list of Posture resources. |
| `unreachable` | `array<string>` | Locations that were temporarily unavailable and could not be reached. |

### `ListReportsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A pagination token. To retrieve the next page of results, call the method again with this token. |
| `reports` | `array<Report>` | The list of Report resources. |
| `unreachable` | `array<string>` | Locations that were temporarily unavailable and could not be reached. |

### `Location` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | The friendly name for this location, typically a nearby city name. For example, "Tokyo". |
| `labels` | `map<string, string>` | Cross-service attributes for the location. For example {"cloud.googleapis.com/region": "us-east1"} |
| `locationId` | string | The canonical id for this location. For example: `"us-east1"`. |
| `metadata` | `map<string, any>` | Service-specific metadata. For example the available capacity at the given location. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | Resource name for the location, which may vary between implementations. For example: `"projects/example-project/locations/us-east1"` |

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
| `apiVersion` | string | Output only. The API version used to start the operation. |
| `createTime` | string (google-datetime) | Output only. The time at which the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time at which the operation finished running. |
| `errorMessage` | string | Output only. An error message. Returned when a PostureDeployment enters a failure state like UPDATE_FAILED. |
| `requestedCancellation` | boolean | Output only. Whether a request to cancel the operation has been received. For operations that have been cancelled successfully, the Operation.error field contains the error code CANCELLED. |
| `statusMessage` | string | Output only. The status of the operation, if any. |
| `target` | string | Output only. The server-defined resource path for the target of the operation. |
| `verb` | string | Output only. The name of the action executed by the operation. |

### `OrgPolicyConstraint` fields

| Field | Type | Description |
|---|---|---|
| `cannedConstraintId` | string | Required. A unique identifier for the constraint. |
| `policyRules` | `array<GoogleCloudSecuritypostureV1PolicyRule>` | Required. The rules enforced by the constraint. |

### `OrgPolicyConstraintCustom` fields

| Field | Type | Description |
|---|---|---|
| `customConstraint` | GoogleCloudSecuritypostureV1CustomConstraint | Required. Metadata for the constraint. |
| `policyRules` | `array<GoogleCloudSecuritypostureV1PolicyRule>` | Required. The rules enforced by the constraint. |

### `Policy` fields

| Field | Type | Description |
|---|---|---|
| `complianceStandards` | `array<ComplianceStandard>` | Optional. The compliance standards that the policy helps enforce. |
| `constraint` | Constraint | Required. The constraints that the policy includes. |
| `description` | string | Optional. A description of the policy. |
| `policyId` | string | Required. A user-specified identifier for the policy. In a PolicySet, each policy must have a unique identifier. |

### `PolicyDetails` fields

| Field | Type | Description |
|---|---|---|
| `complianceStandards` | `array<string>` | The compliance standards that the policy maps to. For example, `CIS-2.0 1.15`. |
| `constraint` | string | Information about the constraint that was violated. The format of this information can change at any time without prior notice. Your application must not depend on this information in any way. |
| `constraintType` | string enum | The type of constraint that was violated. Values: `CONSTRAINT_TYPE_UNSPECIFIED`, `SECURITY_HEALTH_ANALYTICS_CUSTOM_MODULE`, `ORG_POLICY_CUSTOM`, `SECURITY_HEALTH_ANALYTICS_MODULE`, `ORG_POLICY`, `REGO_POLICY`. |
| `description` | string | A description of the policy. |

### `PolicySet` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Optional. A description of the policy set. |
| `policies` | `array<Policy>` | Required. The Policy resources in the policy set. Each policy must have a policy_id that's unique within the policy set. |
| `policySetId` | string | Required. An identifier for the policy set. |

### `Posture` fields

| Field | Type | Description |
|---|---|---|
| `annotations` | `map<string, string>` | Optional. The user-specified annotations for the posture. For details about the values you can use in an annotation, see AIP-148: Standard fields (https://google.aip.dev/148#annotations). |
| `categories` | `array<string enum>` | Output only. The categories that the posture belongs to, as determined by the Security Posture API. Values: `CATEGORY_UNSPECIFIED`, `AI`, `AWS`, `GCP`, `AZURE`. |
| `createTime` | string (google-datetime) | Output only. The time at which the posture was created. |
| `description` | string | Optional. A description of the posture. |
| `etag` | string | Optional. An opaque identifier for the current version of the posture at the specified `revision_id`. To prevent concurrent updates from overwriting each other, always provide the `etag` when you update a posture. You can also provide the `etag` when you delete a posture, to help ensure that you're deleting the intended version of the posture. |
| `name` | string | Required. Identifier. The name of the posture, in the format `organizations/{organization}/locations/global/postures/{posture_id}`. |
| `policySets` | `array<PolicySet>` | Required. The PolicySet resources that the posture includes. |
| `reconciling` | boolean | Output only. Whether the posture is in the process of being updated. |
| `revisionId` | string | Output only. Immutable. An opaque eight-character string that identifies the revision of the posture. A posture can have multiple revisions; when you deploy a posture, you deploy a specific revision of the posture. |
| `state` | string enum | Required. The state of the posture at the specified `revision_id`. Values: `STATE_UNSPECIFIED`, `DEPRECATED`, `DRAFT`, `ACTIVE`. |
| `updateTime` | string (google-datetime) | Output only. The time at which the posture was last updated. |

### `PostureDeployment` fields

| Field | Type | Description |
|---|---|---|
| `annotations` | `map<string, string>` | Optional. The user-specified annotations for the posture deployment. For details about the values you can use in an annotation, see AIP-148: Standard fields (https://google.aip.dev/148#annotations). |
| `categories` | `array<string enum>` | Output only. The categories that the posture deployment belongs to, as determined by the Security Posture API. Values: `CATEGORY_UNSPECIFIED`, `AI`, `AWS`, `GCP`, `AZURE`. |
| `createTime` | string (google-datetime) | Output only. The time at which the posture deployment was created. |
| `description` | string | Optional. A description of the posture deployment. |
| `desiredPostureId` | string | Output only. The posture ID that was specified for the deployment. Present only if the posture deployment is in a failed state. |
| `desiredPostureRevisionId` | string | Output only. The revision ID of the posture that was specified for the deployment. Present only if the deployment is in a failed state. |
| `etag` | string | Optional. An opaque identifier for the current version of the posture deployment. To prevent concurrent updates from overwriting each other, always provide the `etag` when you update a posture deployment. You can also provide the `etag` when you delete a posture deployment, to help ensure that you're deleting the intended posture deployment. |
| `failureMessage` | string | Output only. A description of why the posture deployment failed. Present only if the deployment is in a failed state. |
| `name` | string | Required. Identifier. The name of the posture deployment, in the format `organizations/{organization}/locations/global/postureDeployments/{deployment_id}`. |
| `postureId` | string | Required. The posture used in the deployment, in the format `organizations/{organization}/locations/global/postures/{posture_id}`. |
| `postureRevisionId` | string | Required. The revision ID of the posture used in the deployment. |
| `reconciling` | boolean | Output only. Whether the posture deployment is in the process of being updated. |
| `state` | string enum | Output only. The state of the posture deployment. Values: `STATE_UNSPECIFIED`, `CREATING`, `DELETING`, `UPDATING`, `ACTIVE`, `CREATE_FAILED`, `UPDATE_FAILED`, `DELETE_FAILED`. |
| `targetResource` | string | Required. The organization, folder, or project where the posture is deployed. Uses one of the following formats: \* `organizations/{organization_number}` \* `folders/{folder_number}` \* `projects/{project_number}` |
| `updateTime` | string (google-datetime) | Output only. The time at which the posture deployment was last updated. |

### `PostureDetails` fields

| Field | Type | Description |
|---|---|---|
| `policySet` | string | The identifier for the PolicySet that the relevant policy belongs to. |
| `posture` | string | The posture used in the deployment, in the format `organizations/{organization}/locations/global/postures/{posture_id}`. |
| `postureDeployment` | string | The name of the posture deployment, in the format `organizations/{organization}/locations/global/postureDeployments/{deployment_id}`. |
| `postureDeploymentTargetResource` | string | The organization, folder, or project where the posture is deployed. Uses one of the following formats: \* `organizations/{organization_number}` \* `folders/{folder_number}` \* `projects/{project_number}` |
| `postureRevisionId` | string | The revision ID of the posture used in the deployment. |

### `PostureTemplate` fields

| Field | Type | Description |
|---|---|---|
| `categories` | `array<string enum>` | Output only. The categories that the posture template belongs to, as determined by the Security Posture API. Values: `CATEGORY_UNSPECIFIED`, `AI`, `AWS`, `GCP`, `AZURE`. |
| `description` | string | Output only. A description of the posture template. |
| `name` | string | Output only. Identifier. The name of the posture template, in the format `organizations/{organization}/locations/global/postureTemplates/{posture_template}`. |
| `policySets` | `array<PolicySet>` | Output only. The PolicySet resources that the posture template includes. |
| `revisionId` | string | Output only. A string that identifies the revision of the posture template. |
| `state` | string enum | Output only. The state of the posture template at the specified `revision_id`. Values: `STATE_UNSPECIFIED`, `ACTIVE`, `DEPRECATED`. |

### `Property` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Required. The name of the custom source property. |
| `valueExpression` | Expr | Optional. The CEL expression for the value of the custom source property. For resource properties, you can return the value of the property or a string enclosed in quotation marks. |

### `Report` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time at which the report was created. |
| `iacValidationReport` | IaCValidationReport | Output only. An infrastructure-as-code (IaC) validation report. |
| `name` | string | Required. The name of the report, in the format `organizations/{organization}/locations/global/reports/{report_id}`. |
| `updateTime` | string (google-datetime) | Output only. The time at which the report was last updated. |

### `ResourceSelector` fields

| Field | Type | Description |
|---|---|---|
| `resourceTypes` | `array<string>` | Required. The resource types to run the detector on. Each custom module can specify up to 5 resource types. |

### `ResourceTypes` fields

| Field | Type | Description |
|---|---|---|
| `included` | `array<string>` | Optional. The resource types we support. |

### `SecurityHealthAnalyticsCustomModule` fields

| Field | Type | Description |
|---|---|---|
| `config` | CustomConfig | Required. Configuration settings for the custom module. |
| `displayName` | string | Optional. The display name of the custom module. This value is used as the finding category for all the asset violation findings that the custom module returns. The display name must contain between 1 and 128 alphanumeric characters or underscores, and it must start with a lowercase letter. |
| `id` | string | Output only. Immutable. The unique identifier for the custom module. Contains 1 to 20 digits. |
| `moduleEnablementState` | string enum | Whether the custom module is enabled at a specified level of the resource hierarchy. Values: `ENABLEMENT_STATE_UNSPECIFIED`, `ENABLED`, `DISABLED`. |

### `SecurityHealthAnalyticsModule` fields

| Field | Type | Description |
|---|---|---|
| `moduleEnablementState` | string enum | Whether the detector is enabled at a specified level of the resource hierarchy. Values: `ENABLEMENT_STATE_UNSPECIFIED`, `ENABLED`, `DISABLED`. |
| `moduleName` | string | Required. The name of the detector. For example, `BIGQUERY_TABLE_CMEK_DISABLED`. This field is also used as the finding category for all the asset violation findings that the detector returns. |

### `Status` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

### `Violation` fields

| Field | Type | Description |
|---|---|---|
| `assetId` | string | The full resource name of the asset that caused the violation. For details about the format of the full resource name for each asset type, see Resource name format (https://cloud.google.com/asset-inventory/docs/resource-name-format). |
| `nextSteps` | string | A description of the steps that you can take to fix the violation. |
| `policyId` | string | The policy that was violated. |
| `severity` | string enum | The severity of the violation. Values: `SEVERITY_UNSPECIFIED`, `CRITICAL`, `HIGH`, `MEDIUM`, `LOW`. |
| `violatedAsset` | AssetDetails | Details of the Cloud Asset Inventory asset that caused the violation. |
| `violatedPolicy` | PolicyDetails | Details of the policy that was violated. |
| `violatedPosture` | PostureDetails | Details for the posture that was violated. This field is present only if the violated policy belongs to a deployed posture. |

## Notes

- Generated from the Discovery document(s) v1 of `securityposture` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/securityposture.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260817) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/securityposture.v1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Source: https://securityposture.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
