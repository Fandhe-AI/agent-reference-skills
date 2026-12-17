---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/controlcatalog/service/2018-05-10/controlcatalog-2018-05-10.json
---

# AWS Control Catalog operations (controlcatalog)

## Signature / Usage

Operations of `controlcatalog` (sdkId `ControlCatalog`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `GetControl`, built from the `smithy.api#http` trait; no values or body.

```http
POST /get-control HTTP/1.1
```

## Options / Props

### `GetControl`

- Returns details about a specific control, most notably a list of Amazon Web Services Regions where this control is supported. Input a value for the ControlArn parameter, in ARN form. `GetControl` accepts controltower or controlcatalog control ARNs as input. Returns a controlcatalog ARN format.<br>In the API response, controls that have the value `GLOBAL` in the `Scope` field do not show the `DeployableRegions` field, because it does not apply. Controls that have the value `REGIONAL` in the `Scope` field return a value for the `DeployableRegions` field, as shown in the example.
- HTTP: `POST /get-control` (success 200)
- CLI: `aws controlcatalog get-control`
- boto3: `get_control` (client `controlcatalog`)
- IAM actions: `controlcatalog:GetControl`, `controltower:DescribeGuardrail`
- Read-only

Request (`GetControlRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ControlArn` | string | body | yes | length 34..2048; pattern `^arn:(aws(?:[-a-z]*)?):(controlcatalog\|controltower):[a-zA-Z0-9-]*::control/[0-9a-zA-Z_\-]+$` | The Amazon Resource Name (ARN) of the control. It has one of the following formats:<br>Global format<br>`arn:{PARTITION}:controlcatalog:::control/{CONTROL_CATALOG_OPAQUE_ID}`<br>Or Regional format<br>`arn:{PARTITION}:controltower:{REGION}::control/{CONTROL_TOWER_OPAQUE_ID}`<br>Here is a more general pattern that covers Amazon Web Services Control Tower and Control Catalog ARNs:<br>`^arn:(aws(?:[-a-z]*)?):(controlcatalog\|controltower):[a-zA-Z0-9-]*::control/[0-9a-zA-Z_\\-]+$` |

Response (`GetControlResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | length 34..2048; pattern `^arn:(aws(?:[-a-z]*)?):(controlcatalog\|controltower):[a-zA-Z0-9-]*::control/[0-9a-zA-Z_\-]+$` | The Amazon Resource Name (ARN) of the control. |
| `Aliases` | list<string> | body |  | A list of alternative identifiers for the control. These are human-readable designators, such as `SH.S3.1`. Several aliases can refer to the same control across different Amazon Web Services services or compliance frameworks. |
| `Name` | string | body |  | The display name of the control. |
| `Description` | string | body |  | A description of what the control does. |
| `Behavior` | [ControlBehavior](shapes-1.md#controlbehavior) | body |  | A term that identifies the control's functional behavior. One of `Preventive`, `Detective`, `Proactive` |
| `Severity` | [ControlSeverity](shapes-1.md#controlseverity) | body |  | An enumerated type, with the following possible values: |
| `RegionConfiguration` | [RegionConfiguration](shapes-1.md#regionconfiguration) | body |  |  |
| `Implementation` | [ImplementationDetails](shapes-1.md#implementationdetails) | body |  | Returns information about the control, as an `ImplementationDetails` object that shows the underlying implementation type for a control. |
| `ParameterRequirementSummary` | [ParameterRequirementSummary](shapes-1.md#parameterrequirementsummary) | body |  | A summary that indicates whether the control requires parameters, accepts optional parameters, or does not support parameters. Use this field to determine whether you need to supply parameter values when you enable the control. |
| `Parameters` | list<[ControlParameter](shapes-1.md#controlparameter)> | body |  | Returns an array of `ControlParameter` objects that specify the parameters a control supports. An empty list is returned for controls that don’t support parameters. |
| `CreateTime` | timestamp | body |  | A timestamp that notes the time when the control was released (start of its life) as a governance capability in Amazon Web Services. |
| `GovernedResources` | list<string> | body |  | A list of resource types that are governed by this control. This information helps you understand which controls can govern certain types of resources, and conversely, which resources are affected when the control is implemented. For Amazon Web Services controls, the resources are represented as CloudFormation resource types. For non-Amazon Web Services controls, the resources are represented in a provider-specific format. If `GovernedResources` cannot be represented by available resource types, it’s returned as an empty list. |
| `GovernedProviders` | list<string> | body |  | A list of providers whose resources are governed by this control. For example, a value of `AWS` indicates that the control governs Amazon Web Services resources. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListCommonControls`

- Returns a paginated list of common controls from the Amazon Web Services Control Catalog.<br>You can apply an optional filter to see common controls that have a specific objective. If you don’t provide a filter, the operation returns all common controls.
- HTTP: `POST /common-controls` (success 200)
- CLI: `aws controlcatalog list-common-controls`
- boto3: `list_common_controls` (client `controlcatalog`)
- IAM actions: `controlcatalog:ListCommonControls`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `CommonControls`
- Read-only

Request (`ListCommonControlsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results on a page or for an API request call. |
| `NextToken` | string | query `nextToken` | no | length ..1024 | The pagination token that's used to fetch the next set of results. |
| `CommonControlFilter` | [CommonControlFilter](shapes-1.md#commoncontrolfilter) | body | no |  | An optional filter that narrows the results to a specific objective.<br>This filter allows you to specify one objective ARN at a time. Passing multiple ARNs in the `CommonControlFilter` isn’t supported. |

Response (`ListCommonControlsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CommonControls` | list<[CommonControlSummary](shapes-1.md#commoncontrolsummary)> | body |  | The list of common controls that the `ListCommonControls` API returns. |
| `NextToken` | string | body | length ..1024 | The pagination token that's used to fetch the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListControlMappings`

- Returns a paginated list of control mappings from the Control Catalog. Control mappings show relationships between controls and other entities, such as common controls or compliance frameworks.
- HTTP: `POST /list-control-mappings` (success 200)
- CLI: `aws controlcatalog list-control-mappings`
- boto3: `list_control_mappings` (client `controlcatalog`)
- IAM actions: `controlcatalog:ListControlMappings`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `ControlMappings`
- Read-only

Request (`ListControlMappingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `nextToken` | no | length ..1024 | The pagination token that's used to fetch the next set of results. |
| `MaxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of results on a page or for an API request call. |
| `Filter` | [ControlMappingFilter](shapes-1.md#controlmappingfilter) | body | no |  | An optional filter that narrows the results to specific control mappings based on control ARNs, common control ARNs, or mapping types. |

Response (`ListControlMappingsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ControlMappings` | list<[ControlMapping](shapes-1.md#controlmapping)> | body |  | The list of control mappings that the ListControlMappings API returns. |
| `NextToken` | string | body | length ..1024 | The pagination token that's used to fetch the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListControls`

- Returns a paginated list of all available controls in the Control Catalog library. Allows you to discover available controls. The list of controls is given as structures of type controlSummary. The ARN is returned in the global controlcatalog format, as shown in the examples.
- HTTP: `POST /list-controls` (success 200)
- CLI: `aws controlcatalog list-controls`
- boto3: `list_controls` (client `controlcatalog`)
- IAM actions: `controlcatalog:ListControls`, `controltower:ListGuardrails`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Controls`
- Read-only

Request (`ListControlsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `nextToken` | no | length ..1024 | The pagination token that's used to fetch the next set of results. |
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results on a page or for an API request call. |
| `Filter` | [ControlFilter](shapes-1.md#controlfilter) | body | no |  | An optional filter that narrows the results to controls with specific implementation types or identifiers. If you don't provide a filter, the operation returns all available controls. |

Response (`ListControlsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Controls` | list<[ControlSummary](shapes-1.md#controlsummary)> | body |  | Returns a list of controls, given as structures of type controlSummary. |
| `NextToken` | string | body | length ..1024 | The pagination token that's used to fetch the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListDomains`

- Returns a paginated list of domains from the Control Catalog.
- HTTP: `POST /domains` (success 200)
- CLI: `aws controlcatalog list-domains`
- boto3: `list_domains` (client `controlcatalog`)
- IAM actions: `controlcatalog:ListDomains`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Domains`
- Read-only

Request (`ListDomainsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results on a page or for an API request call. |
| `NextToken` | string | query `nextToken` | no | length ..1024 | The pagination token that's used to fetch the next set of results. |

Response (`ListDomainsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Domains` | list<[DomainSummary](shapes-1.md#domainsummary)> | body |  | The list of domains that the `ListDomains` API returns. |
| `NextToken` | string | body | length ..1024 | The pagination token that's used to fetch the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListObjectives`

- Returns a paginated list of objectives from the Control Catalog.<br>You can apply an optional filter to see the objectives that belong to a specific domain. If you don’t provide a filter, the operation returns all objectives.
- HTTP: `POST /objectives` (success 200)
- CLI: `aws controlcatalog list-objectives`
- boto3: `list_objectives` (client `controlcatalog`)
- IAM actions: `controlcatalog:ListObjectives`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Objectives`
- Read-only

Request (`ListObjectivesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results on a page or for an API request call. |
| `NextToken` | string | query `nextToken` | no | length ..1024 | The pagination token that's used to fetch the next set of results. |
| `ObjectiveFilter` | [ObjectiveFilter](shapes-1.md#objectivefilter) | body | no |  | An optional filter that narrows the results to a specific domain.<br>This filter allows you to specify one domain ARN at a time. Passing multiple ARNs in the `ObjectiveFilter` isn’t supported. |

Response (`ListObjectivesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Objectives` | list<[ObjectiveSummary](shapes-1.md#objectivesummary)> | body |  | The list of objectives that the `ListObjectives` API returns. |
| `NextToken` | string | body | length ..1024 | The pagination token that's used to fetch the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/controlcatalog/service/2018-05-10/controlcatalog-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_controlcatalog.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/controlcatalog/2018-05-10/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/controlcatalog/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
