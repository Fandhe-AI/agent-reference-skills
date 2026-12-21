---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/apiportal/service/2026-04-30/apiportal-2026-04-30.json
---

# APIPortal data types (apiportal)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `apiportal`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/apiportal/service/2026-04-30/apiportal-2026-04-30.json#L5706-L5712 (shape `None`, lines 5706-5712 of the model file, verbatim):

```json
    "com.amazonaws.apiportal#None": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "An empty value, used in a union to choose the option that has no settings."
      }
    },
```

## Options / Props

### ACMManaged

- Kind: structure
- A custom domain for the portal and the ACM certificate that covers it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainName` | string | yes | length 3..256; pattern `^(([a-z0-9-]+\.)+[a-z0-9-]+)$` | The custom domain name for the portal. |
| `certificateArn` | string | yes | length 10..2048; pattern `^arn:aws[a-z\-]*:acm:[a-z0-9\-]+:[0-9]{12}:certificate/[a-zA-Z0-9\-]+$` | The ARN of the ACM certificate for the domain. The certificate must be in us-east-1, issued, not private, and must cover the domain name. |

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have permission to perform this operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ApiId

- Kind: structure
- Identifies the API an API page documents.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifierParts` | [IdentifierParts](shapes-1.md#identifierparts) | no |  | The resource, method, and path that identify the API. |

### ApiInventoryFilters

- Kind: structure
- Filters for listing API inventory items. All supplied filters must match.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `discoverySource` | [DiscoverySource](shapes-1.md#discoverysource) | no |  |  |
| `resourceArn` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:[a-z0-9\-]+:[a-z0-9\-]*:([0-9]{12})?:.+$` | Return only APIs served by this resource. |

### ApiInventoryItem

- Kind: structure
- An API found by discovery.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `method` | [HttpMethod](shapes-1.md#httpmethod) | yes |  | The HTTP method of the API. |
| `host` | string | yes | length 1..253; pattern `^[A-Za-z0-9.<>*-]+$` |  |
| `port` | integer | yes |  | The port the API listens on, from 0 to 65535. |
| `path` | string | yes | length 1..4096 | The request path of the API. |
| `accountId` | string | yes | pattern `^[0-9]{12}$` | The AWS account ID that owns the API. |
| `resourceArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:[a-z0-9\-]+:[a-z0-9\-]*:([0-9]{12})?:.+$` | The ARN of the resource that serves the API, such as an API Gateway stage or a load balancer. |
| `region` | string | yes |  | The AWS Region the API was discovered in. |
| `discoverySource` | [DiscoverySource](shapes-1.md#discoverysource) | yes |  |  |
| `firstSeen` | timestamp | no |  | When discovery first observed the API. |
| `lastSeen` | timestamp | no |  | When discovery most recently observed the API. |
| `visibility` | [Visibility](shapes-1.md#visibility) | no |  |  |
| `wafStatus` | [WafStatus](shapes-1.md#wafstatus) | no |  |  |
| `classification` | [Classification](shapes-1.md#classification) | no |  |  |
| `managedBy` | [ManagedBy](shapes-1.md#managedby) | no |  |  |
| `workloads` | list<[Workload](shapes-1.md#workload)> | no |  | AI protocols seen in this API's traffic, each listed at most once. Absent when none has been reported, which includes an account that has not enabled AI discovery. |

### ApiInventoryItemDetail

- Kind: structure
- The full details of an API found by discovery.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `method` | [HttpMethod](shapes-1.md#httpmethod) | yes |  | The HTTP method of the API. |
| `host` | string | yes | length 1..253; pattern `^[A-Za-z0-9.<>*-]+$` |  |
| `port` | integer | yes |  | The port the API listens on, from 0 to 65535. |
| `path` | string | yes | length 1..4096 | The request path of the API. |
| `accountId` | string | yes | pattern `^[0-9]{12}$` | The AWS account ID that owns the API. |
| `resourceArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:[a-z0-9\-]+:[a-z0-9\-]*:([0-9]{12})?:.+$` | The ARN of the resource that serves the API, such as an API Gateway stage or a load balancer. |
| `region` | string | yes |  | The AWS Region the API was discovered in. |
| `discoverySource` | [DiscoverySource](shapes-1.md#discoverysource) | yes |  |  |
| `visibility` | [Visibility](shapes-1.md#visibility) | no |  |  |
| `wafStatus` | [WafStatus](shapes-1.md#wafstatus) | no |  |  |
| `classification` | [Classification](shapes-1.md#classification) | no |  |  |
| `managedBy` | [ManagedBy](shapes-1.md#managedby) | no |  |  |
| `workloads` | list<[Workload](shapes-1.md#workload)> | no |  | AI protocols seen in this API's traffic, each listed at most once. Absent when none has been reported, which includes an account that has not enabled AI discovery. |
| `managedApiId` | string | no | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the Managed API created from this API. Absent if there is none. |

### ApiPageDisplayContent

- Kind: union
- Exactly one of the members is set: `none` to use default display content, or `overrides` to customize it. Modeled as a union so the "exactly one" choice is enforced by type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `none` | [None](shapes-1.md#none) | no |  | Use the content generated from the Managed API. |
| `overrides` | [DisplayContentOverrides](shapes-1.md#displaycontentoverrides) | no |  | Replace the generated content with your own. |

### ApiPageDisplayContentResponse

- Kind: structure
- The content shown on an API page.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `operationName` | string | no | length 1..255 | The operation name shown as the page title. |
| `apiUrl` | string | yes | length 1..1024 | The invoke URL shown on the page and used by Try-It. |
| `body` | string | no | length 1..32768 | The Markdown body of the page. Absent while the page is `IN_PROGRESS`. |

### ApiSelectionConfiguration

- Kind: structure
- How Managed APIs are selected for a product. With `CUSTOM`, you associate APIs yourself. With `RULE_BASED`, the APIs that match `ruleFilters` are selected.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `apiSelectionMode` | [ApiSelectionMode](shapes-1.md#apiselectionmode) | yes |  |  |
| `ruleFilters` | list<[RuleFilter](shapes-1.md#rulefilter)> | no | length 1..6 | Required for RULE_BASED, rejected for CUSTOM. Filters are combined with AND, the values within one filter with OR, and evaluated only over the account's Managed APIs. Replaced as a whole on update, not merged. |

### ApiSelectionMode

- Kind: enum
- How a product's member Managed APIs are chosen. CUSTOM - the customer associates and disassociates Managed APIs explicitly. RULE_BASED - membership is derived from ruleFilters: every Managed API in the account that matches is associated, and nothing else is. BatchAssociateManagedApi and BatchDisassociateManagedApi are rejected for these products. Fixed at create time. UpdateProduct cannot change the mode of an existing product.

| Value | Description |
|---|---|
| `CUSTOM` |  |
| `RULE_BASED` |  |

### ApiSignature

- Kind: structure
- The attributes that identify an API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:[a-z0-9\-]+:[a-z0-9\-]*:([0-9]{12})?:.+$` | The ARN of the resource that serves the API. |
| `method` | [HttpMethod](shapes-1.md#httpmethod) | yes |  | The HTTP method of the API. |
| `hostname` | string | yes | length 1..256 | The host name the API is served on. |
| `port` | integer | yes | range 0..65535 | The port the API listens on, from 0 to 65535. |
| `path` | string | yes | length 1..4096 | The request path of the API. |

### Authorization

- Kind: structure
- How readers sign in to a portal.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `authorizationConfig` | [AuthorizationConfig](shapes-1.md#authorizationconfig) | yes |  |  |
| `fineGrainedAccessControl` | [FineGrainedAccessControl](shapes-1.md#finegrainedaccesscontrol) | yes |  | Whether access to individual products in the portal is controlled per reader. |

### AuthorizationConfig

- Kind: union
- Exactly one of the members is set: `none` for no authorization, or `cognitoConfig` for Cognito. Modeled as a union so the "exactly one" choice is enforced by type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `none` | [None](shapes-1.md#none) | no |  | The portal is public and readers do not sign in. |
| `cognitoConfig` | [CognitoConfig](shapes-1.md#cognitoconfig) | no |  | Readers sign in through an Amazon Cognito user pool. |

### BadRequestException

- Kind: structure (error, client, HTTP 400)
- The request is not valid. The message identifies the field or value that failed validation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### Classification

- Kind: enum
- Whether any account has created a ManagedApi for a discovered API, and for a managed API whether it is unused or no longer in the caller's organization. SHADOW - no account has created a ManagedApi for this item. MANAGED - some account in the caller's organization has created a ManagedApi for this item. MANAGED_ZOMBIE - managed and unused: no traffic for at least the account's no-traffic window. The API is still reachable, so this clears once traffic resumes. MANAGED_ORPHANED - managed, but the account hosting the API has left the caller's organization or been closed. The item is a last-known snapshot: it is no longer rediscovered, and its findings are not authorized for the caller. An organizational unit move is not a trigger. MANAGED_ZOMBIE and MANAGED_ORPHANED add detail to a MANAGED item, so neither is returned for an item the caller does not manage, and MANAGED_ORPHANED takes priority over MANAGED_ZOMBIE. Both are derived per request rather than stored, so neither expires on its own.

| Value | Description |
|---|---|
| `SHADOW` |  |
| `MANAGED` |  |
| `MANAGED_ZOMBIE` |  |
| `MANAGED_ORPHANED` |  |

### CognitoConfig

- Kind: structure
- The Amazon Cognito resources readers use to sign in to a portal.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userPoolArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:cognito-idp:[a-z0-9\-]+:[0-9]{12}:userpool/[\w-]+_[0-9a-zA-Z]+$` | The ARN of the Cognito user pool. |
| `appClientId` | string | yes | length 1..128; pattern `^[\w+]+$` | The ID of the user pool app client the portal uses. |
| `userPoolDomain` | string | yes | length 20..2048; pattern `^(([a-zA-Z0-9-]+\.)+[a-zA-Z0-9-]+)$` | The domain of the user pool's hosted sign-in pages. |
| `identityPoolId` | string | no | length 1..64; pattern `^[\w-]+:[0-9a-f-]+$` | The ID of the Cognito identity pool. Required only for fine-grained access control. |

### Confidence

- Kind: enum
- Confidence tier of a detection.

| Value | Description |
|---|---|
| `LOW` |  |
| `MEDIUM` |  |
| `HIGH` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request conflicts with the current state of the resource, for example because another operation on it is still in progress.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### CustomColors

- Kind: structure
- The colors of a portal. Each value is a color string of up to 16 characters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `backgroundColor` | string | yes | length 1..16 | The page background color. |
| `navigationColor` | string | yes | length 1..16 | The navigation pane color. |
| `headerColor` | string | yes | length 1..16 | The header color. |
| `textColor` | string | yes | length 1..16 | The text color. |
| `accentColor` | string | yes | length 1..16 | The color of links, buttons, and other highlighted elements. |
| `errorValidationColor` | string | yes | length 1..16 | The color of error and validation messages. |

### DesiredPublishStatus

- Kind: enum
- The terminal publish state a caller can request for a portal via UpdatePortalPublishStatus. Only the two client-requestable targets are modeled here; the transient and failed states in PublishStatus are set by the service and are not valid caller input.

| Value | Description |
|---|---|
| `PUBLISHED` |  |
| `DISABLED` |  |

### DiscoveryConfigurationData

- Kind: structure
- An account-level discovery configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 20..1011; pattern `^arn:aws[a-z\-]*:apiportal:[a-z0-9\-]*:[0-9]{12}:discoveryconfiguration$` | The ARN of the discovery configuration. |
| `status` | [DiscoveryConfigurationStatus](shapes-1.md#discoveryconfigurationstatus) | no |  | The current status of the discovery configuration. |
| `discoverySources` | list<[DiscoverySource](shapes-1.md#discoverysource)> | no |  | The sources APIs are discovered from. |
| `excludedResources` | list<string> | no | length 0..50 | The ARNs of resources left out of discovery. |
| `features` | list<[DiscoveryFeature](shapes-1.md#discoveryfeature)> | no |  | Optional capabilities enabled for this configuration. Absent when none are. |
| `createdAt` | timestamp | no |  | When the resource was created. |
| `updatedAt` | timestamp | no |  | When the resource was last updated. |

### DiscoveryConfigurationStatus

- Kind: enum

| Value | Description |
|---|---|
| `DISABLED` |  |
| `ENABLED` |  |
| `UPDATING` |  |

### DiscoveryExclusionFilters

- Kind: structure
- Exclusion filters for organization-scoped discovery. Resources matching any of these filters are excluded from discovery.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `organizationalUnitIds` | list<string> | no | length 0..50 | List of organizational unit IDs to exclude from discovery. |
| `accountIds` | list<string> | no | length 0..50 | List of AWS account IDs to exclude from discovery. |
| `resourceArns` | list<string> | no | length 0..50 | List of resource ARNs to exclude. Only ELB and CloudFront resource ARNs are supported. |

### DiscoveryFailureReason

- Kind: enum
- Machine-readable reason discovery failed for a given account/service, present only when `status` is `FAILED`. Clients should branch recovery logic off this enum rather than parsing `message`, whose text is informational and may change. New reasons may be added over time, so clients MUST treat any unrecognized value as `UNKNOWN` and fall back to generic handling.

| Value | Description |
|---|---|
| `ACCESS_DENIED` | Discovery is not permitted for the target account/resource (e.g. missing or insufficient cross-account permissions, SLR not provisioned, or a denied assume-role). |
| `DEPENDENCY_ERROR` | A required dependency or upstream service was unavailable or returned an error. |
| `THROTTLED` | Discovery was throttled by a downstream service or an account/service quota was exceeded. |
| `INVALID_CONFIGURATION` | The account or resource configuration is invalid for discovery (e.g. unsupported region, account not in the organization, or an invalid exclusion filter). |
| `INTERNAL_ERROR` | An unexpected internal error occurred while running discovery. |

### DiscoveryFeature

- Kind: enum
- An optional discovery capability, enabled per discovery configuration. AI_DISCOVERY - also identify AI protocols (MCP, LLM, A2A) in each API's traffic and report them as the API's workloads.

| Value | Description |
|---|---|
| `AI_DISCOVERY` |  |

### DiscoveryInclusionFilters

- Kind: structure
- Inclusion filters for organization-scoped discovery. Only Resources matching any of these filters are included in discovery.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `organizationalUnitIds` | list<string> | no | length 0..50 | List of organizational unit IDs to include in discovery. |
| `accountIds` | list<string> | no | length 0..50 | List of AWS account IDs to include in discovery. |

### DiscoverySource

- Kind: enum
- The AWS service that is the SOURCE of discovered APIs — i.e. the front-door service type whose resources discovery crawls to find APIs. New source services may be added over time, so clients MUST treat any unrecognized value gracefully.

| Value | Description |
|---|---|
| `API_GATEWAY` |  |
| `ELB` |  |
| `CLOUDFRONT` |  |

### DiscoveryStatus

- Kind: structure
- The state of API discovery for one discovery source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | no | pattern `^[0-9]{12}$` | The AWS account ID the status applies to. |
| `discoverySource` | [DiscoverySource](shapes-1.md#discoverysource) | yes |  |  |
| `status` | [DiscoveryStatusValue](shapes-1.md#discoverystatusvalue) | yes |  | The current state of discovery for this source. |
| `failureReason` | [DiscoveryFailureReason](shapes-1.md#discoveryfailurereason) | no |  | Typed reason for failure, present only when `status` is `FAILED` |

### DiscoveryStatusValue

- Kind: enum

| Value | Description |
|---|---|
| `STOPPED` |  |
| `PROVISIONING` |  |
| `RUNNING` |  |
| `FAILED` |  |

### DisplayContent

- Kind: structure
- The content of a product page.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `title` | string | yes | length 1..255 | The page title, from 1 to 255 characters. |
| `body` | string | yes | length 1..32768 | The Markdown body of the page, from 1 to 32,768 characters. |

### DisplayContentOverrides

- Kind: structure
- Content that replaces the defaults generated for an API page.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `operationName` | string | no | length 1..255 | The operation name shown as the page title, from 1 to 255 characters. |
| `apiUrl` | string | no | pattern `` ^https?://[A-Za-z0-9.-]+(:[0-9]{1,5})?(/[^\s<>"'`]*)?$ ``; length 1..1024 | The invoke URL shown on the page and used for Try-It and the portal's allowed-domain list: http(s)://host[:port]\[/path], with no whitespace, quotes or angle brackets. On this request member only, as ApiEndpoint is also returned in responses. |
| `body` | string | no | length 1..32768 | The Markdown body of the page, from 1 to 32,768 characters. |

### DisplayOrder

- Kind: structure
- The order of a product's content in the portal navigation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `overviewPageArn` | string | no | length 20..1011; pattern `^arn:aws[a-z\-]*:apiportal:[a-z0-9\-]+:[0-9]{12}:products/[a-z0-9]{10,30}/productpages/[a-z0-9]{10,30}$` | The ARN of the product page shown as the product overview. |
| `productPageArns` | list<string> | no | length 0..40 |  |
| `contents` | list<[Section](shapes-1.md#section)> | no | length 0..100 |  |

### EndpointConfigurationRequest

- Kind: union
- Exactly one of the members is set: `none` for no custom domain, or `acmManaged` to bring a domain + ACM certificate. Modeled as a union so the "exactly one" choice is enforced by type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `none` | [None](shapes-1.md#none) | no |  | Serve the portal only on its default domain. |
| `acmManaged` | [ACMManaged](shapes-1.md#acmmanaged) | no |  | Serve the portal on your own domain, using a certificate from AWS Certificate Manager. |

### EndpointConfigurationResponse

- Kind: structure
- The domains a portal is served on.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainName` | string | no | length 3..256; pattern `^(([a-z0-9-]+\.)+[a-z0-9-]+)$` | The custom domain name of the portal. Absent if the portal has no custom domain. |
| `certificateArn` | string | no | length 10..2048; pattern `^arn:aws[a-z\-]*:acm:[a-z0-9\-]+:[0-9]{12}:certificate/[a-zA-Z0-9\-]+$` | The ARN of the ACM certificate for the custom domain. Absent if the portal has no custom domain. |
| `portalDomainHostedZoneId` | string | yes | length 1..64 | The ID of the hosted zone for the portal's distribution. Use it to create an alias record for a custom domain. |
| `portalDefaultDomainName` | string | yes | length 3..256; pattern `^(([a-z0-9-]+\.)+[a-z0-9-]+)$` | The default domain name assigned to the portal. |

### EventStatus

- Kind: enum
- Lifecycle status of a security event.

| Value | Description |
|---|---|
| `EVENT_STARTED` |  |
| `EVENT_IN_PROGRESS` |  |
| `EVENT_ENDED` |  |

### EventType

- Kind: enum
- The kind of security event surfaced for a managed API. Only WAF_API_SECURITY events are returned today; kept as a discriminator so additional per-API event categories can be added later without reshaping the summary.

| Value | Description |
|---|---|
| `WAF_API_SECURITY` |  |

### FailedItemErrorCode

- Kind: enum
- Machine-readable reason a Managed API ID couldn't be processed in a batch call. Clients should key retry logic off this enum rather than parsing errorMessage.

| Value | Description |
|---|---|
| `MANAGED_API_NOT_FOUND` |  |
| `INTERNAL_ERROR` |  |

### FailedManagedApiItem

- Kind: structure
- One entry per Managed API ID that could not be processed in a batch call. Ids that succeed are omitted from the response — callers infer success by absence.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `managedApiId` | string | yes | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the Managed API that could not be processed. |
| `errorCode` | [FailedItemErrorCode](shapes-1.md#faileditemerrorcode) | yes |  |  |
| `errorMessage` | string | yes | length ..1024 | A description of the failure. |

### FindingReason

- Kind: enum
- Why a posture is not satisfied, or why no verdict was reached. Present only when `postureStatus` is `FALSE` or `INSUFFICIENT_DATA`. New reasons may be added over time, so clients MUST treat any unrecognized value as `UNKNOWN` and fall back to generic handling.

| Value | Description |
|---|---|
| `AUTHENTICATION_NOT_CONFIGURED` |  |
| `REQUEST_VALIDATION_NOT_ENABLED` |  |
| `API_KEY_NOT_CONFIGURED` |  |
| `THROTTLING_NOT_ENABLED` |  |
| `THROTTLING_RATE_LIMIT_NOT_SET` |  |
| `THROTTLING_BURST_LIMIT_NOT_SET` |  |
| `RESPONSE_CACHING_NOT_ENABLED` |  |
| `STAGE_WAF_NOT_ASSOCIATED` |  |
| `STAGE_ACCESS_LOGGING_NOT_ENABLED` |  |
| `PRIVATE_API_RESOURCE_POLICY_MISSING` |  |
| `REST_API_TLS_BELOW_1_2` |  |
| `LOAD_BALANCER_WAF_NOT_ASSOCIATED` |  |
| `LISTENER_TLS_BELOW_1_2` |  |
| `DISTRIBUTION_TLS_BELOW_1_2` |  |
| `DISTRIBUTION_WAF_NOT_ASSOCIATED` |  |
| `DISTRIBUTION_SERVES_PLAINTEXT_HTTP` |  |
| `DISTRIBUTION_ACCESS_LOGGING_NOT_ENABLED` |  |
| `GEO_RESTRICTION_NOT_CONFIGURED` |  |
| `UNKNOWN` | A reason was recorded but has no more specific value. |

### FineGrainedAccessControl

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### HttpMethod

- Kind: enum

| Value | Description |
|---|---|
| `GET` |  |
| `POST` |  |
| `PUT` |  |
| `DELETE` |  |
| `PATCH` |  |
| `ANY` |  |
| `HEAD` |  |
| `OPTIONS` |  |

### IdentifierParts

- Kind: structure
- The parts that together identify an API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `path` | string | yes | length 1..4096 | The request path of the API. |
| `method` | string | yes | length 1..20 | The HTTP method of the API. |
| `resourceArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:[a-z0-9\-]+:[a-z0-9\-]*:([0-9]{12})?:.+$` | The ARN of the resource that serves the API. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The service encountered an internal error. Try the request again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### LimitExceededException

- Kind: structure (error, client, HTTP 429)
- The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ManagedApiEventSummary

- Kind: structure
- Summary of a single security event attributed to a managed API. This is the list view; full per-event detail will come from GetManagedApiEvent in future.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventId` | string | yes | length 1..128; pattern `^[a-z0-9\-]+$` | Event identifier; row identity and input to GetManagedApiEvent. |
| `eventType` | [EventType](shapes-1.md#eventtype) | no |  | Always WAF_API_SECURITY today. |
| `status` | [EventStatus](shapes-1.md#eventstatus) | no |  |  |
| `wafApiSecurityEventDetail` | [WafApiSecurityEventDetail](shapes-1.md#wafapisecurityeventdetail) | no |  | Detail specific to a WAF API-security event; populated when eventType is WAF_API_SECURITY. |
| `startedAt` | timestamp | no |  | When the event was first observed. |
| `endedAt` | timestamp | no |  | When the event completed; absent while it is still in progress. |
| `updatedAt` | timestamp | no |  | When the event was last updated. |

### ManagedApiFinding

- Kind: structure
- Security posture finding attached to this API. Shape mirrors the inventory's Finding sub-document.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `postureId` | string | no | length 1..128 | The identifier of the posture check that produced the finding. |
| `postureStatus` | [PostureStatus](shapes-1.md#posturestatus) | no |  |  |
| `reason` | [FindingReason](shapes-1.md#findingreason) | no |  |  |
| `updatedAt` | timestamp | no |  | When the finding was last updated. |

### ManagedApiSummary

- Kind: structure
- A summary of a Managed API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `managedApiId` | string | yes | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the Managed API. |
| `managedApiArn` | string | yes | length 20..1011 | The ARN of the Managed API. |
| `apiSignature` | [ApiSignature](shapes-1.md#apisignature) | yes |  | The attributes that identify the API. |
| `createdAt` | timestamp | yes |  | When the resource was created. |
| `updatedAt` | timestamp | yes |  | When the resource was last updated. |

### ManagedBy

- Kind: enum
- Who manages a MANAGED item, relative to the caller. Absent when the item is SHADOW. SELF - the caller account has created the ManagedApi. ORGANIZATION - some other account in the caller's organization has, but the caller has not.

| Value | Description |
|---|---|
| `SELF` |  |
| `ORGANIZATION` |  |

### None

- Kind: structure
- An empty value, used in a union to choose the option that has no settings.

(no members)

### OrganizationDiscoveryConfigurationData

- Kind: structure
- An organization-level discovery configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 20..1011; pattern `^arn:aws[a-z\-]*:apiportal:[a-z0-9\-]*:[0-9]{12}:orgdiscoveryconfiguration$` | The ARN of the organization discovery configuration. |
| `status` | [DiscoveryConfigurationStatus](shapes-1.md#discoveryconfigurationstatus) | no |  | The current status of the discovery configuration. |
| `discoverySources` | list<[DiscoverySource](shapes-1.md#discoverysource)> | no |  | The sources APIs are discovered from. |
| `exclusionFilters` | [DiscoveryExclusionFilters](shapes-1.md#discoveryexclusionfilters) | no |  | Exclusion filters for organization-scoped discovery. @deprecated. Remove this once client (Console) moves to discoveryFilters |
| `discoveryFilters` | [OrganizationDiscoveryFilters](shapes-1.md#organizationdiscoveryfilters) | no |  | The accounts or organizational units included in or excluded from discovery. |
| `features` | list<[DiscoveryFeature](shapes-1.md#discoveryfeature)> | no |  | Optional capabilities enabled for this configuration. Absent when none are. |
| `createdAt` | timestamp | no |  | When the resource was created. |
| `updatedAt` | timestamp | no |  | When the resource was last updated. |

### OrganizationDiscoveryFilters

- Kind: union
- Limits organization-scoped discovery. Set exactly one member: `inclusionFilters` to discover only the matching targets, or `exclusionFilters` to discover everything except them.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `exclusionFilters` | [DiscoveryExclusionFilters](shapes-1.md#discoveryexclusionfilters) | no |  |  |
| `inclusionFilters` | [DiscoveryInclusionFilters](shapes-1.md#discoveryinclusionfilters) | no |  |  |

### PortalContent

- Kind: structure
- The display settings of a portal.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `displayName` | string | yes | length 3..255 | The name shown in the portal, from 3 to 255 characters. |
| `description` | string | no | length 0..1024 | A description of the portal, up to 1024 characters. |
| `theme` | [PortalTheme](shapes-1.md#portaltheme) | yes |  | The colors and logo of the portal. |

### PortalStatusException

- Kind: structure
- Failure detail attached to a Portal's publish/preview status: a typed reason plus an optional human-readable message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `exception` | [PortalStatusExceptionType](shapes-1.md#portalstatusexceptiontype) | no |  |  |
| `message` | string | no | length 1..2048 | A description of the failure. |

### PortalStatusExceptionType

- Kind: enum
- Treat any unrecognized value as INTERNAL_FAILURE.

| Value | Description |
|---|---|
| `INTERNAL_FAILURE` |  |
| `UNSHARED_PRODUCT_EXCEPTION` |  |
| `CLOUDFRONT_DOMAIN_IN_USE` |  |
| `MISSING_CLOUDFRONT_PERMISSIONS` |  |

### PortalSummary

- Kind: structure
- A summary of a portal.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `portalId` | string | yes | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the portal. |
| `portalArn` | string | yes | length 20..1011 | The ARN of the portal. |
| `endpointConfiguration` | [EndpointConfigurationResponse](shapes-1.md#endpointconfigurationresponse) | yes |  | The domain configuration of the portal. |
| `authorization` | [Authorization](shapes-1.md#authorization) | yes |  | How readers sign in to the portal, and whether fine-grained access control is on. |
| `portalContent` | [PortalContent](shapes-1.md#portalcontent) | yes |  | The portal's display name, description, and theme. |
| `includedProductArns` | list<string> | yes | length 0..200 | The ARNs of the products the portal includes. |
| `publishStatus` | [PublishStatus](shapes-1.md#publishstatus) | no |  | The publish status of the portal. Absent if the portal has never been published. |
| `statusException` | [PortalStatusException](shapes-1.md#portalstatusexception) | no |  |  |
| `updatedAt` | timestamp | yes |  | When the resource was last updated. |
| `publishedAt` | timestamp | no |  | When the portal was last published. |
| `publishDescription` | string | no | length 0..1024 | The description supplied with the most recent publish request. |
| `rumAppMonitorName` | string | no | length 0..255 | The name of the CloudWatch RUM app monitor that collects reader telemetry for the portal. |
| `preview` | [Preview](shapes-1.md#preview) | no |  | The most recent preview of the portal. Absent if no preview has been created. |

### PortalTheme

- Kind: structure
- The visual theme of a portal.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `customColors` | [CustomColors](shapes-1.md#customcolors) | yes |  | The colors used in the portal. |
| `logoUploadedAt` | timestamp | no |  | When the portal logo was last uploaded. Absent if the portal has no logo. |

### PostureStatus

- Kind: enum
- Values are spelled exactly as the inventory document stores them, so the same string means the same thing at both layers and no second translation sits between the index and the wire.

| Value | Description |
|---|---|
| `TRUE` | The posture is satisfied. |
| `FALSE` | The posture is not satisfied. See reason. |
| `NOT_APPLICABLE` | The posture does not describe this resource, so it was not evaluated. Carries no reason. |
| `INSUFFICIENT_DATA` | No verdict could be reached. See reason. |

### Preview

- Kind: structure
- A preview of a portal.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `previewStatus` | [PreviewStatus](shapes-1.md#previewstatus) | yes |  | The status of the preview. |
| `statusException` | [PortalStatusException](shapes-1.md#portalstatusexception) | no |  |  |
| `previewUrl` | string | no |  | The URL to view the preview. Present when `previewStatus` is `PREVIEW_READY`. |

### PreviewStatus

- Kind: enum

| Value | Description |
|---|---|
| `PREVIEW_IN_PROGRESS` |  |
| `PREVIEW_FAILED` |  |
| `PREVIEW_READY` |  |

### ProductApiPageStatusException

- Kind: structure
- Failure detail attached to a ProductApiPage's status: a typed reason plus an optional human-readable message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `exception` | [ProductApiPageStatusExceptionType](shapes-1.md#productapipagestatusexceptiontype) | no |  |  |
| `message` | string | no | length 1..2048 | A description of the failure. |

### ProductApiPageStatusExceptionType

- Kind: enum
- treat any unrecognized value as INTERNAL_FAILURE.

| Value | Description |
|---|---|
| `INTERNAL_FAILURE` |  |
| `RESOURCE_DELETED` |  |
| `MEMBER_LEFT_ORG` |  |

### ProductApiPageSummaryNoBody

- Kind: structure
- A summary of an API page, without its body.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `productApiPageId` | string | yes | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the API page. |
| `productApiPageArn` | string | yes | length 20..1011; pattern `^arn:aws[a-z\-]*:apiportal:[a-z0-9\-]+:[0-9]{12}:products/[a-z0-9]{10,30}/apipages/[a-z0-9]{10,30}$` | The ARN of the API page. |
| `apiId` | [ApiId](shapes-1.md#apiid) | yes |  | The API the page documents. |
| `operationName` | string | no | length 1..255 | The operation name shown as the page title. |
| `apiUrl` | string | yes | length 1..1024 | The invoke URL shown on the page and used by Try-It. |
| `tryItState` | [TryItState](shapes-1.md#tryitstate) | yes |  | Whether Try-It is enabled on the page. |
| `updatedAt` | timestamp | yes |  | When the resource was last updated. |
| `status` | [Status](shapes-1.md#status) | yes |  | The status of the page content: `IN_PROGRESS` while it is generated, then `AVAILABLE` or `FAILED`. |
| `statusException` | [ProductApiPageStatusException](shapes-1.md#productapipagestatusexception) | no |  |  |

### ProductFailureReason

- Kind: enum
- Reason a product's rules could not be fully applied, present only when `status` is `FAILED`. New reasons may be added over time, so clients MUST treat any unrecognized value as `UNKNOWN` and fall back to generic handling.

| Value | Description |
|---|---|
| `API_PAGE_ATTACHED` | A Managed API that stopped matching was left associated because it still has an API page. Delete the page and update the product to retry. |
| `EVALUATION_ERROR` | An unexpected error occurred while applying the rules. Update the product to retry. |

### ProductPageSummaryNoBody

- Kind: structure
- A summary of a product page, without its body.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `productPageId` | string | yes | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the product page. |
| `productPageArn` | string | yes | length 20..1011; pattern `^arn:aws[a-z\-]*:apiportal:[a-z0-9\-]+:[0-9]{12}:products/[a-z0-9]{10,30}/productpages/[a-z0-9]{10,30}$` | The ARN of the product page. |
| `pageTitle` | string | yes | length 1..255 | The page title. |
| `updatedAt` | timestamp | yes |  | When the resource was last updated. |

### ProductStatus

- Kind: enum
- Whether the product's member APIs match its apiSelectionConfiguration. ACTIVE - membership matches. The only status a CUSTOM product reports. IN_PROGRESS - ruleFilters changed and membership is still being evaluated. FAILED - evaluation could not finish and membership is incomplete; failureReason says why.

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `IN_PROGRESS` |  |
| `FAILED` |  |

### ProductSummary

- Kind: structure
- A summary of a product.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `productId` | string | yes | length 10..30; pattern `^[a-z0-9]+$` | The identifier of the product. |
| `productArn` | string | yes | length 20..1011; pattern `^arn:aws[a-z\-]*:apiportal:[a-z0-9\-]+:[0-9]{12}:products/[a-z0-9]{10,30}$` | The ARN of the product. |
| `displayName` | string | yes | length 1..255 | The name of the product, from 1 to 255 characters. |
| `description` | string | yes | length 0..1024 | A description of the product, up to 1024 characters. |
| `updatedAt` | timestamp | yes |  | When the resource was last updated. |
| `apiSelectionConfiguration` | [ApiSelectionConfiguration](shapes-1.md#apiselectionconfiguration) | no |  | How Managed APIs are selected for the product. |
| `status` | [ProductStatus](shapes-1.md#productstatus) | no |  |  |
| `failureReason` | [ProductFailureReason](shapes-1.md#productfailurereason) | no |  |  |

### PublishStatus

- Kind: enum

| Value | Description |
|---|---|
| `PUBLISHED` |  |
| `PUBLISH_IN_PROGRESS` |  |
| `PUBLISH_FAILED` |  |
| `DISABLE_IN_PROGRESS` |  |
| `DISABLE_FAILED` |  |
| `DISABLED` |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The requested resource does not exist, or you do not have access to it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ResourceOwner

- Kind: enum

| Value | Description |
|---|---|
| `ALL` |  |
| `SELF` |  |
| `OTHER_ACCOUNTS` |  |

### RuleFilter

- Kind: structure
- Values are compared to the attribute as literals: exact and case-sensitive, no wildcards.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | [RuleFilterKey](shapes-1.md#rulefilterkey) | yes |  |  |
| `values` | list<string> | yes | length 1..10 | The values to match. The filter matches when the attribute equals any of them. |

### RuleFilterKey

- Kind: enum
- The Managed API attribute a RuleFilter compares against. RESOURCE_ARN - apiSignature.resourceArn HOST - apiSignature.hostname METHOD - apiSignature.method, so values must be HttpMethod names PATH - apiSignature.path PORT - apiSignature.port, compared as its decimal string, so values must be 0-65535 with no leading zeros ACCOUNT - the account hosting the API, which for an ORGANIZATION-scoped Managed API is the member account rather than the account that created it

| Value | Description |
|---|---|
| `RESOURCE_ARN` |  |
| `HOST` |  |
| `METHOD` |  |
| `PATH` |  |
| `PORT` |  |
| `ACCOUNT` |  |

### Section

- Kind: structure
- A named group of API pages in the portal navigation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sectionName` | string | no | length 1..255; pattern `^[^\u0000-\u001F\u007F]+$` | Shown in the portal navigation. Same bound as page titles and operation names, and no control characters (the service rejects a blank name). |
| `productApiPageArns` | list<string> | no | length 0..1000 |  |

### Status

- Kind: enum

| Value | Description |
|---|---|
| `AVAILABLE` |  |
| `IN_PROGRESS` |  |
| `FAILED` |  |

### TryItState

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### Visibility

- Kind: enum
- Whether a discovered API is reachable publicly or only from within a private network.

| Value | Description |
|---|---|
| `PUBLIC` |  |
| `PRIVATE` |  |

### WafApiSecurityEventDetail

- Kind: structure
- Detail specific to a WAF API-security event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `label` | string | no | length 1..1024 | Detection label (attack type + confidence tier). |
| `category` | string | no | length 1..64 | OWASP class — the primary display value (e.g. "API2:2023"). |
| `confidence` | [Confidence](shapes-1.md#confidence) | no |  | Confidence tier of the detection. |
| `webAclArn` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:wafv2:[a-z0-9\-]*:[0-9]{12}:(regional\|global)/webacl/.+$` | WebACL that produced the event. |

### WafStatus

- Kind: enum
- Whether a WAF web ACL is attached to the API's front-door service.

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### Workload

- Kind: enum
- An AI protocol seen in an API's traffic, detected by the front door from request or response headers (and, for A2A, a query parameter). MCP - Model Context Protocol. LLM - traffic to or from an LLM inference server or gateway. A2A - Agent2Agent protocol.

| Value | Description |
|---|---|
| `MCP` |  |
| `LLM` |  |
| `A2A` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/apiportal/service/2026-04-30/apiportal-2026-04-30.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Mentions deprecation: members of the data type `OrganizationDiscoveryConfigurationData`: the model description of `exclusionFilters` says "Exclusion filters for organization-scoped discovery. @deprecated. Remove this once client (Console) moves to discoveryFilters" (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).

## Related

- [README](README.md)
