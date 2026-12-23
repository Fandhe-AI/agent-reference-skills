---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/wafv2/service/2019-07-29/wafv2-2019-07-29.json
---

# AWS WAFV2 data types (wafv2) (part 1/3)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `wafv2`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/wafv2/service/2019-07-29/wafv2-2019-07-29.json#L1917-L1923 (shape `All`, lines 1917-1923 of the model file, verbatim):

```json
    "com.amazonaws.wafv2#All": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>Inspect all of the elements that WAF has parsed and extracted from the web request\n         component that you've identified in your <a>FieldToMatch</a> specifications. </p>\n         <p>This is used in the <a>FieldToMatch</a> specification for some web request component types. </p>\n         <p>JSON specification: <code>\"All\": {}</code>\n         </p>"
      }
    },
```

## Options / Props

### APIKeySummary

- Kind: structure
- Information for a single API key.<br>API keys are required for the integration of the CAPTCHA API in your JavaScript client applications. The API lets you customize the placement and characteristics of the CAPTCHA puzzle for your end users. For more information about the CAPTCHA JavaScript integration, see [WAF client application integration](https://docs.aws.amazon.com/waf/latest/developerguide/waf-application-integration.html) in the WAF Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TokenDomains` | list<string> | no |  | The token domains that are defined in this API key. |
| `APIKey` | string | no | length 1..2048; pattern `\S` | The generated, encrypted API key. You can copy this for use in your JavaScript CAPTCHA integration. |
| `CreationTimestamp` | timestamp | no |  | The date and time that the key was created. |
| `Version` | integer | no | range 0..; model default `0` | Internal value used by WAF to manage the key. |

### AWSManagedRulesAISecurityRuleSet

- Kind: structure
- Configures the use of the AI security managed rule group, `AWSManagedRulesAISecurityRuleSet`. This configuration is used in `ManagedRuleGroupConfig`.<br>The rule group always runs its own inspections. The configuration that you provide here determines whether the rule group also uses Amazon Bedrock Guardrails to inspect web requests, or web requests and responses.<br>Use of this rule group is not supported in Firewall Manager.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BedrockGuardrails` | [BedrockGuardrails](shapes-1.md#bedrockguardrails) | yes |  | Specifies whether and how the rule group uses Amazon Bedrock Guardrails. |

### AWSManagedRulesBotControlRuleSet

- Kind: structure
- Details for your use of the Bot Control managed rule group, `AWSManagedRulesBotControlRuleSet`. This configuration is used in `ManagedRuleGroupConfig`.<br>For additional information about this and the other intelligent threat mitigation rule groups, see [Intelligent threat mitigation in WAF](https://docs.aws.amazon.com/waf/latest/developerguide/waf-managed-protections) and [Amazon Web Services Managed Rules rule groups list](https://docs.aws.amazon.com/waf/latest/developerguide/aws-managed-rule-groups-list) in the WAF Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InspectionLevel` | [InspectionLevel](shapes-1.md#inspectionlevel) | yes |  | The inspection level to use for the Bot Control rule group. The common level is the least expensive. The targeted level includes all common level rules and adds rules with more advanced inspection criteria. For details, see [WAF Bot Control rule group](https://docs.aws.amazon.com/waf/latest/developerguide/aws-managed-rule-groups-bot.html) in the WAF Developer Guide. |
| `EnableMachineLearning` | boolean | no | model default `true` | Applies only to the targeted inspection level.<br>Determines whether to use machine learning (ML) to analyze your web traffic for bot-related activity. Machine learning is required for the Bot Control rules `TGT_ML_CoordinatedActivityLow` and `TGT_ML_CoordinatedActivityMedium`, which inspect for anomalous behavior that might indicate distributed, coordinated bot activity.<br>For more information about this choice, see the listing for these rules in the table at [Bot Control rules listing](https://docs.aws.amazon.com/waf/latest/developerguide/aws-managed-rule-groups-bot.html#aws-managed-rule-groups-bot-rules) in the WAF Developer Guide.<br>Default: `TRUE` |

### ActionCondition

- Kind: structure
- A single action condition for a Condition in a logging filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | [ActionValue](shapes-1.md#actionvalue) | yes |  | The action setting that a log record must contain in order to meet the condition. This is the action that WAF applied to the web request.<br>For rule groups, this is either the configured rule action setting, or if you've applied a rule action override to the rule, it's the override action. The value `EXCLUDED_AS_COUNT` matches on excluded rules and also on rules that have a rule action override of Count. |

### ActionValue

- Kind: enum

| Value | Description |
|---|---|
| `ALLOW` |  |
| `BLOCK` |  |
| `COUNT` |  |
| `CAPTCHA` |  |
| `CHALLENGE` |  |
| `MONETIZE` |  |
| `EXCLUDED_AS_COUNT` |  |

### AddressField

- Kind: structure
- The name of a field in the request payload that contains part or all of your customer's primary physical address.<br>This data type is used in the `RequestInspectionACFP` data type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | yes | length 1..512; pattern `\S` | The name of a single primary address field.<br>How you specify the address fields depends on the request inspection payload type.<br>- For JSON payloads, specify the field identifiers in JSON pointer syntax. For information about the JSON Pointer syntax, see the Internet Engineering Task Force (IETF) documentation [JavaScript Object Notation (JSON) Pointer](https://tools.ietf.org/html/rfc6901).<br>For example, for the JSON payload `{ "form": { "primaryaddressline1": "THE_ADDRESS1", "primaryaddressline2": "THE_ADDRESS2", "primaryaddressline3": "THE_ADDRESS3" } }`, the address field idenfiers are `/form/primaryaddressline1`, `/form/primaryaddressline2`, and `/form/primaryaddressline3`.<br>- For form encoded payload types, use the HTML form names.<br>For example, for an HTML form with input elements named `primaryaddressline1`, `primaryaddressline2`, and `primaryaddressline3`, the address fields identifiers are `primaryaddressline1`, `primaryaddressline2`, and `primaryaddressline3`. |

### All

- Kind: structure
- Inspect all of the elements that WAF has parsed and extracted from the web request component that you've identified in your FieldToMatch specifications.<br>This is used in the FieldToMatch specification for some web request component types.<br>JSON specification: `"All": {}`

(no members)

### AllQueryArguments

- Kind: structure
- Inspect all query arguments of the web request.<br>This is used in the FieldToMatch specification for some web request component types.<br>JSON specification: `"AllQueryArguments": {}`

(no members)

### AllowAction

- Kind: structure
- Specifies that WAF should allow the request and optionally defines additional custom handling for the request.<br>This is used in the context of other settings, for example to specify values for RuleAction and web ACL DefaultAction.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomRequestHandling` | [CustomRequestHandling](shapes-1.md#customrequesthandling) | no |  | Defines custom handling for the web request.<br>For information about customizing web requests and responses, see [Customizing web requests and responses in WAF](https://docs.aws.amazon.com/waf/latest/developerguide/waf-custom-request-response.html) in the WAF Developer Guide. |

### AnalyticsConfig

- Kind: structure
- Specifies the security analytics configuration for the web ACL. Security analytics shows the web ACL's request log data from multiple Amazon Web Services Regions in a single dashboard in the WAF console.<br>When you enable security analytics, you authorize Amazon Web Services to transfer and store full request logs outside the Amazon Web Services Region where the web ACL is hosted. For regional web ACLs, security analytics is disabled by default when you omit this configuration. For web ACLs that protect CloudFront distributions (global web ACLs), security analytics is enabled by default. For more information, see [Enabling security analytics for a protection pack (web ACL)](https://docs.aws.amazon.com/waf/latest/developerguide/web-acl-security-analytics-enabling.html) in the WAF Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Mode` | [AnalyticsMode](shapes-1.md#analyticsmode) | yes |  | The security analytics mode for the web ACL. Valid values:<br>- `CROSS_REGION` - Enables security analytics. WAF transfers and stores the web ACL's request logs outside the Amazon Web Services Region where the web ACL is hosted, for aggregation and processing.<br>- `DISABLED` - Disables security analytics. WAF stops transferring the web ACL's request logs. |

### AnalyticsMode

- Kind: enum

| Value | Description |
|---|---|
| `CROSS_REGION` |  |
| `DISABLED` |  |

### ApiPattern

- Kind: structure
- An API endpoint pattern that an API security event involves.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Method` | string | no | length 1..16 | The HTTP method of the API pattern. For example, `GET` or `POST`. |
| `PathPattern` | string | no | length 1..512 | The normalized URI path of the API pattern. Templated path segments are shown in braces. For example, `/api/v1/accounts/{id}`. |
| `Port` | integer | no | range 0..65535; model default `0` | The port of the API pattern. For example, `443`. |
| `Domains` | list<string> | no | length 0..100 | The domains that the API pattern was observed on. For example, `api.example.com`. |

### ApiPatternFilter

- Kind: structure
- An API pattern to filter events by, used in ListEvents and ListEventsByWebACL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Method` | string | no | length 1..16 | The HTTP method that you want the filter to match. For example, `GET` or `POST`. |
| `PathPattern` | string | no | length 1..512 | The normalized URI path that you want the filter to match. For example, `/api/v1/accounts/{id}`. |
| `Port` | integer | no | range 0..65535; model default `0` | The port that you want the filter to match. For example, `443`. |
| `Domains` | list<string> | no | length 0..10 | The domains that you want the filter to match. You can specify up to 10 domains. |

### ApiSecurityEventDetail

- Kind: structure
- The API security details of an event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Label` | string | no | length 1..1024; pattern `^[0-9A-Za-z_\-:]+$` | The fully qualified name of the label that WAF assigned to the event. For example, `awswaf:managed:aws:api-security:credential-stuffing-high`. |
| `Category` | string | no | length 1..128; pattern `\S` | The API security threat category of the event. For example, `API2:2023`. |
| `Confidence` | [Confidence](shapes-1.md#confidence) | no |  | The confidence level of the event detection: `LOW`, `MEDIUM`, or `HIGH`. |
| `ApiPatterns` | list<[ApiPattern](shapes-1.md#apipattern)> | no | length 0..20 | The API patterns that the event involves. The list contains up to 20 API patterns. |
| `EventActors` | list<[EventActorReference](shapes-1.md#eventactorreference)> | no | length 0..20 | The event actors that are associated with the event. The list contains up to 20 event actors. To retrieve the details of an event actor, provide its `EventActorId` to GetEventActor. |
| `Timeline` | list<[EventTimelineEntry](shapes-1.md#eventtimelineentry)> | no | length 0..32 | The changes to the event's label, confidence, and API patterns over time, ordered from oldest to newest. The list contains up to 32 entries.<br>For ListEvents and ListEventsByWebACL, this is returned only if you specify `TIMELINE` in the request `Include` setting. |

### ApplicationAttribute

- Kind: structure
- Application details defined during the web ACL creation process. Application attributes help WAF give recommendations for protection packs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..64; pattern `^[\w\-]+$` | Specifies the attribute name. |
| `Values` | list<string> | no | length 1..50 | Specifies the attribute value. |

### ApplicationConfig

- Kind: structure
- A list of `ApplicationAttribute`s that contains information about the application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attributes` | list<[ApplicationAttribute](shapes-1.md#applicationattribute)> | no | length 1..10 | Contains the attribute name and a list of values for that attribute. |

### AsnMatchStatement

- Kind: structure
- A rule statement that inspects web traffic based on the Autonomous System Number (ASN) associated with the request's IP address.<br>For additional details, see [ASN match rule statement](https://docs.aws.amazon.com/waf/latest/developerguide/waf-rule-statement-type-asn-match.html) in the [WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AsnList` | list<long> | yes | length 1..100 | Contains one or more Autonomous System Numbers (ASNs). ASNs are unique identifiers assigned to large internet networks managed by organizations such as internet service providers, enterprises, universities, or government agencies. |
| `ForwardedIPConfig` | [ForwardedIPConfig](shapes-1.md#forwardedipconfig) | no |  | The configuration for inspecting IP addresses to match against an ASN in an HTTP header that you specify, instead of using the IP address that's reported by the web request origin. Commonly, this is the X-Forwarded-For (XFF) header, but you can specify any header name. |

### AssociatedResourceType

- Kind: enum

| Value | Description |
|---|---|
| `CLOUDFRONT` |  |
| `API_GATEWAY` |  |
| `COGNITO_USER_POOL` |  |
| `APP_RUNNER_SERVICE` |  |
| `VERIFIED_ACCESS_INSTANCE` |  |
| `ELB_PROXY` |  |
| `AGENTCORE_GATEWAY` |  |
| `APPLICATION_LOAD_BALANCER` |  |

### BedrockGuardrails

- Kind: structure
- Specifies whether the AI security managed rule group, `AWSManagedRulesAISecurityRuleSet`, uses Amazon Bedrock Guardrails to inspect web requests, or web requests and responses.<br>Specify exactly one of the following settings: `Disable`, `ProtectRequestOnly`, or `ProtectRequestAndResponse`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Disable` | [DisableBedrockGuardrails](shapes-1.md#disablebedrockguardrails) | no |  | Turns off the use of Amazon Bedrock Guardrails. The rule group continues to run its own inspections.<br>JSON specification: `"Disable": {}` |
| `ProtectRequestOnly` | [BedrockGuardrailsRequestOnly](shapes-1.md#bedrockguardrailsrequestonly) | no |  | Uses Amazon Bedrock Guardrails to inspect web requests. |
| `ProtectRequestAndResponse` | [BedrockGuardrailsRequestAndResponse](shapes-1.md#bedrockguardrailsrequestandresponse) | no |  | Uses Amazon Bedrock Guardrails to inspect web requests and the responses to them. |

### BedrockGuardrailsRequestAndResponse

- Kind: structure
- Configures the AI security managed rule group to use Amazon Bedrock Guardrails to inspect web requests and the responses to them.<br>This is used in the `BedrockGuardrails` setting of `AWSManagedRulesAISecurityRuleSet`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleArn` | string | yes | length 20..2048; pattern `^arn:aws[a-zA-Z-]*:iam::\d{12}:role/(?:[\x21-\x7F]+/)?[\w+=,.@-]+$` | The Amazon Resource Name (ARN) of the IAM role that WAF uses to call Amazon Bedrock Guardrails for the rule group. The role must be in the same Amazon Web Services account as the web ACL.<br>To specify the role, you must have permission to call `iam:PassRole` on it, to pass it to the WAF service principal `wafv2.amazonaws.com`. |

### BedrockGuardrailsRequestOnly

- Kind: structure
- Configures the AI security managed rule group to use Amazon Bedrock Guardrails to inspect web requests.<br>This is used in the `BedrockGuardrails` setting of `AWSManagedRulesAISecurityRuleSet`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleArn` | string | yes | length 20..2048; pattern `^arn:aws[a-zA-Z-]*:iam::\d{12}:role/(?:[\x21-\x7F]+/)?[\w+=,.@-]+$` | The Amazon Resource Name (ARN) of the IAM role that WAF uses to call Amazon Bedrock Guardrails for the rule group. The role must be in the same Amazon Web Services account as the web ACL.<br>To specify the role, you must have permission to call `iam:PassRole` on it, to pass it to the WAF service principal `wafv2.amazonaws.com`. |

### BlockAction

- Kind: structure
- Specifies that WAF should block the request and optionally defines additional custom handling for the response to the web request.<br>This is used in the context of other settings, for example to specify values for RuleAction and web ACL DefaultAction.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomResponse` | [CustomResponse](shapes-1.md#customresponse) | no |  | Defines a custom response for the web request.<br>For information about customizing web requests and responses, see [Customizing web requests and responses in WAF](https://docs.aws.amazon.com/waf/latest/developerguide/waf-custom-request-response.html) in the WAF Developer Guide. |

### BlockchainChain

- Kind: enum

| Value | Description |
|---|---|
| `BASE` |  |
| `SOLANA` |  |
| `BASE_SEPOLIA` |  |
| `SOLANA_DEVNET` |  |

### BodyParsingFallbackBehavior

- Kind: enum

| Value | Description |
|---|---|
| `MATCH` |  |
| `NO_MATCH` |  |
| `EVALUATE_AS_STRING` |  |

### BotStatistics

- Kind: structure
- Statistics about a specific bot's traffic to a path, including the bot name, request count, and percentage of traffic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BotName` | string | yes | length 1..256; pattern `\S` | The name of the bot. For example, `gptbot` or `googlebot`. |
| `RequestCount` | long | yes | range 0..; model default `0` | The number of requests from this bot to the associated path within the specified time window. |
| `Percentage` | double | yes | range 0.0..100.0; model default `0` | The percentage of total requests to the associated path that came from this bot. |

### CaptchaAction

- Kind: structure
- Specifies that WAF should run a `CAPTCHA` check against the request:<br>- If the request includes a valid, unexpired `CAPTCHA` token, WAF applies any custom request handling and labels that you've configured and then allows the web request inspection to proceed to the next rule, similar to a `CountAction`.<br>- If the request doesn't include a valid, unexpired token, WAF discontinues the web ACL evaluation of the request and blocks it from going to its intended destination.<br>WAF generates a response that it sends back to the client, which includes the following:<br>- The header `x-amzn-waf-action` with a value of `captcha`.<br>- The HTTP status code `405 Method Not Allowed`.<br>- If the request contains an `Accept` header with a value of `text/html`, the response includes a `CAPTCHA` JavaScript page interstitial.<br>You can configure the expiration time in the `CaptchaConfig` `ImmunityTimeProperty` setting at the rule and web ACL level. The rule setting overrides the web ACL setting.<br>This action option is available for rules. It isn't available for web ACL default actions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomRequestHandling` | [CustomRequestHandling](shapes-1.md#customrequesthandling) | no |  | Defines custom handling for the web request, used when the `CAPTCHA` inspection determines that the request's token is valid and unexpired.<br>For information about customizing web requests and responses, see [Customizing web requests and responses in WAF](https://docs.aws.amazon.com/waf/latest/developerguide/waf-custom-request-response.html) in the WAF Developer Guide. |

### CaptchaConfig

- Kind: structure
- Specifies how WAF should handle `CAPTCHA` evaluations. This is available at the web ACL level and in each rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImmunityTimeProperty` | [ImmunityTimeProperty](shapes-1.md#immunitytimeproperty) | no |  | Determines how long a `CAPTCHA` timestamp in the token remains valid after the client successfully solves a `CAPTCHA` puzzle. |

### CaptchaResponse

- Kind: structure
- The result from the inspection of the web request for a valid `CAPTCHA` token.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResponseCode` | integer | no |  | The HTTP response code indicating the status of the `CAPTCHA` token in the web request. If the token is missing, invalid, or expired, this code is `405 Method Not Allowed`. |
| `SolveTimestamp` | long | no |  | The time that the `CAPTCHA` was last solved for the supplied token. |
| `FailureReason` | [FailureReason](shapes-1.md#failurereason) | no |  | The reason for failure, populated when the evaluation of the token fails. |

### ChallengeAction

- Kind: structure
- Specifies that WAF should run a `Challenge` check against the request to verify that the request is coming from a legitimate client session:<br>- If the request includes a valid, unexpired challenge token, WAF applies any custom request handling and labels that you've configured and then allows the web request inspection to proceed to the next rule, similar to a `CountAction`.<br>- If the request doesn't include a valid, unexpired challenge token, WAF discontinues the web ACL evaluation of the request and blocks it from going to its intended destination.<br>WAF then generates a challenge response that it sends back to the client, which includes the following:<br>- The header `x-amzn-waf-action` with a value of `challenge`.<br>- The HTTP status code `202 Request Accepted`.<br>- If the request contains an `Accept` header with a value of `text/html`, the response includes a JavaScript page interstitial with a challenge script.<br>Challenges run silent browser interrogations in the background, and don't generally affect the end user experience.<br>A challenge enforces token acquisition using an interstitial JavaScript challenge that inspects the client session for legitimate behavior. The challenge blocks bots or at least increases the cost of operating sophisticated bots.<br>After the client session successfully responds to the challenge, it receives a new token from WAF, which the challenge script uses to resubmit the original request.<br>You can configure the expiration time in the `ChallengeConfig` `ImmunityTimeProperty` setting at the rule and web ACL level. The rule setting overrides the web ACL setting.<br>This action option is available for rules. It isn't available for web ACL default actions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomRequestHandling` | [CustomRequestHandling](shapes-1.md#customrequesthandling) | no |  | Defines custom handling for the web request, used when the challenge inspection determines that the request's token is valid and unexpired.<br>For information about customizing web requests and responses, see [Customizing web requests and responses in WAF](https://docs.aws.amazon.com/waf/latest/developerguide/waf-custom-request-response.html) in the WAF Developer Guide. |

### ChallengeConfig

- Kind: structure
- Specifies how WAF should handle `Challenge` evaluations. This is available at the web ACL level and in each rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImmunityTimeProperty` | [ImmunityTimeProperty](shapes-1.md#immunitytimeproperty) | no |  | Determines how long a challenge timestamp in the token remains valid after the client successfully responds to a challenge. |

### ChallengeJavascriptSdkInjectionConfig

- Kind: structure
- Specifies whether the associated CloudFront distribution inserts the WAF challenge JavaScript SDK into the HTML responses that it returns. The structure is empty: including it turns insertion on, and removing it turns insertion off.<br>This is used in the `ChallengeJavascriptSdkInjection` map of the `AssociationConfig` of the web ACL. The map key identifies the resource type and must be `CLOUDFRONT`.<br>JSON specification: `"CLOUDFRONT": {}`

(no members)

### ChallengeResponse

- Kind: structure
- The result from the inspection of the web request for a valid challenge token.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResponseCode` | integer | no |  | The HTTP response code indicating the status of the challenge token in the web request. If the token is missing, invalid, or expired, this code is `202 Request Accepted`. |
| `SolveTimestamp` | long | no |  | The time that the challenge was last solved for the supplied token. |
| `FailureReason` | [FailureReason](shapes-1.md#failurereason) | no |  | The reason for failure, populated when the evaluation of the token fails. |

### ComparisonOperator

- Kind: enum

| Value | Description |
|---|---|
| `EQ` |  |
| `NE` |  |
| `LE` |  |
| `LT` |  |
| `GE` |  |
| `GT` |  |

### Condition

- Kind: structure
- A single match condition for a Filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActionCondition` | [ActionCondition](shapes-1.md#actioncondition) | no |  | A single action condition. This is the action setting that a log record must contain in order to meet the condition. |
| `LabelNameCondition` | [LabelNameCondition](shapes-1.md#labelnamecondition) | no |  | A single label name condition. This is the fully qualified label name that a log record must contain in order to meet the condition. Fully qualified labels have a prefix, optional namespaces, and label name. The prefix identifies the rule group or web ACL context of the rule that added the label. |

### Confidence

- Kind: enum

| Value | Description |
|---|---|
| `LOW` |  |
| `MEDIUM` |  |
| `HIGH` |  |

### ConnectedAccountChain

- Kind: enum
- The blockchain network for a connected account. Production networks only. Test networks are not supported because connected accounts settle production payments only.<br>Valid values:<br>- `BASE` - Base mainnet.<br>- `SOLANA` - Solana mainnet.

| Value | Description |
|---|---|
| `BASE` |  |
| `SOLANA` |  |

### ConnectedAccountChainConfig

- Kind: structure
- A per-network configuration for a connected account, specifying the blockchain network and the price per request. Unlike `PaymentNetwork`, you do not provide a wallet address; the receiving address is managed for the connected account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Chain` | [ConnectedAccountChain](shapes-1.md#connectedaccountchain) | yes |  | The blockchain network for receiving payments through the connected account. Test networks are not supported for connected accounts.<br>Valid values:<br>- `BASE` - Base mainnet.<br>- `SOLANA` - Solana mainnet. |
| `Prices` | list<[ConnectedAccountPrice](shapes-1.md#connectedaccountprice)> | yes | length 1..1 | The price configuration for this network. Currently supports a single price entry in USDC. |

### ConnectedAccountConfig

- Kind: structure
- A connected account configuration for AI bot monetization. Specifies the connected account that payments settle to and the per-network pricing. Settlement through a connected account is an alternative to the self-managed wallets in `CryptoConfig`; wallet addresses are managed for the connected account rather than configured by you. If the referenced connected account is not active or not enabled for crypto settlement, the `CreateWebACL`, `UpdateWebACL`, `CreateRuleGroup`, or `UpdateRuleGroup` request that includes it is rejected. Specifically, a request that references the account is rejected with `WAFInvalidOperationException` if the account or its crypto settlement capability isn't active, `WAFNonexistentItemException` if the ARN no longer exists, `AccessDeniedException` if you don't have `payments:GetConnectedAccount`, or `WAFInvalidParameterException` if the ARN is invalid or the partition is unsupported. Connected accounts are available only in the commercial Amazon Web Services partition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectedAccountArn` | string | yes | length 56..140; pattern `^arn:aws(-[a-z]+)*:payments::[0-9]{12}:connectedaccount/[a-zA-Z0-9][a-zA-Z0-9_-]{0,63}-[A-Za-z0-9]{6}$` | The Amazon Resource Name (ARN) of the connected account that payments settle to. You obtain this ARN from Payment preferences > Connected accounts in the Amazon Web Services Billing and Cost Management console. For more information, see [Managing connected accounts](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/manage-connected-accounts.html). The connected account must be active and enabled for crypto settlement; otherwise the request is rejected. To use a connected account, you must have the `payments:GetConnectedAccount` permission on this ARN. |
| `PaymentNetworks` | list<[ConnectedAccountChainConfig](shapes-1.md#connectedaccountchainconfig)> | yes | length 1..2 | The per-network configurations for the connected account. You can specify 1 to 2 networks. Each entry specifies a blockchain network and the price for each request. |

### ConnectedAccountPrice

- Kind: structure
- The price per request for a connected account payment network, specifying the amount and cryptocurrency.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Amount` | string | yes | length 1..9; pattern `^([1-9][0-9]{0,5}(\.[0-9]{1,2})?\|0\.(0[1-9]\|[1-9][0-9]?))$` | The price per request as a decimal string in the specified currency. Valid values range from 0.01 to 999999.99 USDC, with up to two decimal places. Sub-cent amounts are not supported. |
| `Currency` | [CryptoCurrency](shapes-1.md#cryptocurrency) | yes |  | The cryptocurrency for payment. Currently only `USDC` is supported. |

### CookieMatchPattern

- Kind: structure
- The filter to use to identify the subset of cookies to inspect in a web request.<br>You must specify exactly one setting: either `All`, `IncludedCookies`, or `ExcludedCookies`.<br>Example JSON: `"MatchPattern": { "IncludedCookies": [ "session-id-time", "session-id" ] }`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `All` | [All](shapes-1.md#all) | no |  | Inspect all cookies. |
| `IncludedCookies` | list<string> | no | length 1..199 | Inspect only the cookies that have a key that matches one of the strings specified here. |
| `ExcludedCookies` | list<string> | no | length 1..199 | Inspect only the cookies whose keys don't match any of the strings specified here. |

### CountAction

- Kind: structure
- Specifies that WAF should count the request. Optionally defines additional custom handling for the request.<br>This is used in the context of other settings, for example to specify values for RuleAction and web ACL DefaultAction.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomRequestHandling` | [CustomRequestHandling](shapes-1.md#customrequesthandling) | no |  | Defines custom handling for the web request.<br>For information about customizing web requests and responses, see [Customizing web requests and responses in WAF](https://docs.aws.amazon.com/waf/latest/developerguide/waf-custom-request-response.html) in the WAF Developer Guide. |

### CountryCode

- Kind: enum

| Value | Description |
|---|---|
| `AF` |  |
| `AX` |  |
| `AL` |  |
| `DZ` |  |
| `AS` |  |
| `AD` |  |
| `AO` |  |
| `AI` |  |
| `AQ` |  |
| `AG` |  |
| `AR` |  |
| `AM` |  |
| `AW` |  |
| `AU` |  |
| `AT` |  |
| `AZ` |  |
| `BS` |  |
| `BH` |  |
| `BD` |  |
| `BB` |  |
| `BY` |  |
| `BE` |  |
| `BZ` |  |
| `BJ` |  |
| `BM` |  |
| `BT` |  |
| `BO` |  |
| `BQ` |  |
| `BA` |  |
| `BW` |  |
| `BV` |  |
| `BR` |  |
| `IO` |  |
| `BN` |  |
| `BG` |  |
| `BF` |  |
| `BI` |  |
| `KH` |  |
| `CM` |  |
| `CA` |  |
| `CV` |  |
| `KY` |  |
| `CF` |  |
| `TD` |  |
| `CL` |  |
| `CN` |  |
| `CX` |  |
| `CC` |  |
| `CO` |  |
| `KM` |  |
| `CG` |  |
| `CD` |  |
| `CK` |  |
| `CR` |  |
| `CI` |  |
| `HR` |  |
| `CU` |  |
| `CW` |  |
| `CY` |  |
| `CZ` |  |
| `DK` |  |
| `DJ` |  |
| `DM` |  |
| `DO` |  |
| `EC` |  |
| `EG` |  |
| `SV` |  |
| `GQ` |  |
| `ER` |  |
| `EE` |  |
| `ET` |  |
| `FK` |  |
| `FO` |  |
| `FJ` |  |
| `FI` |  |
| `FR` |  |
| `GF` |  |
| `PF` |  |
| `TF` |  |
| `GA` |  |
| `GM` |  |
| `GE` |  |
| `DE` |  |
| `GH` |  |
| `GI` |  |
| `GR` |  |
| `GL` |  |
| `GD` |  |
| `GP` |  |
| `GU` |  |
| `GT` |  |
| `GG` |  |
| `GN` |  |
| `GW` |  |
| `GY` |  |
| `HT` |  |
| `HM` |  |
| `VA` |  |
| `HN` |  |
| `HK` |  |
| `HU` |  |
| `IS` |  |
| `IN` |  |
| `ID` |  |
| `IR` |  |
| `IQ` |  |
| `IE` |  |
| `IM` |  |
| `IL` |  |
| `IT` |  |
| `JM` |  |
| `JP` |  |
| `JE` |  |
| `JO` |  |
| `KZ` |  |
| `KE` |  |
| `KI` |  |
| `KP` |  |
| `KR` |  |
| `KW` |  |
| `KG` |  |
| `LA` |  |
| `LV` |  |
| `LB` |  |
| `LS` |  |
| `LR` |  |
| `LY` |  |
| `LI` |  |
| `LT` |  |
| `LU` |  |
| `MO` |  |
| `MK` |  |
| `MG` |  |
| `MW` |  |
| `MY` |  |
| `MV` |  |
| `ML` |  |
| `MT` |  |
| `MH` |  |
| `MQ` |  |
| `MR` |  |
| `MU` |  |
| `YT` |  |
| `MX` |  |
| `FM` |  |
| `MD` |  |
| `MC` |  |
| `MN` |  |
| `ME` |  |
| `MS` |  |
| `MA` |  |
| `MZ` |  |
| `MM` |  |
| `NA` |  |
| `NR` |  |
| `NP` |  |
| `NL` |  |
| `NC` |  |
| `NZ` |  |
| `NI` |  |
| `NE` |  |
| `NG` |  |
| `NU` |  |
| `NF` |  |
| `MP` |  |
| `NO` |  |
| `OM` |  |
| `PK` |  |
| `PW` |  |
| `PS` |  |
| `PA` |  |
| `PG` |  |
| `PY` |  |
| `PE` |  |
| `PH` |  |
| `PN` |  |
| `PL` |  |
| `PT` |  |
| `PR` |  |
| `QA` |  |
| `RE` |  |
| `RO` |  |
| `RU` |  |
| `RW` |  |
| `BL` |  |
| `SH` |  |
| `KN` |  |
| `LC` |  |
| `MF` |  |
| `PM` |  |
| `VC` |  |
| `WS` |  |
| `SM` |  |
| `ST` |  |
| `SA` |  |
| `SN` |  |
| `RS` |  |
| `SC` |  |
| `SL` |  |
| `SG` |  |
| `SX` |  |
| `SK` |  |
| `SI` |  |
| `SB` |  |
| `SO` |  |
| `ZA` |  |
| `GS` |  |
| `SS` |  |
| `ES` |  |
| `LK` |  |
| `SD` |  |
| `SR` |  |
| `SJ` |  |
| `SZ` |  |
| `SE` |  |
| `CH` |  |
| `SY` |  |
| `TW` |  |
| `TJ` |  |
| `TZ` |  |
| `TH` |  |
| `TL` |  |
| `TG` |  |
| `TK` |  |
| `TO` |  |
| `TT` |  |
| `TN` |  |
| `TR` |  |
| `TM` |  |
| `TC` |  |
| `TV` |  |
| `UG` |  |
| `UA` |  |
| `AE` |  |
| `GB` |  |
| `US` |  |
| `UM` |  |
| `UY` |  |
| `UZ` |  |
| `VU` |  |
| `VE` |  |
| `VN` |  |
| `VG` |  |
| `VI` |  |
| `WF` |  |
| `EH` |  |
| `YE` |  |
| `ZM` |  |
| `ZW` |  |
| `XK` |  |

### CryptoCurrency

- Kind: enum

| Value | Description |
|---|---|
| `USDC` |  |

### Currency

- Kind: enum

| Value | Description |
|---|---|
| `USDC` |  |

### CurrencyMode

- Kind: enum

| Value | Description |
|---|---|
| `REAL` |  |
| `TEST` |  |

### CustomHTTPHeader

- Kind: structure
- A custom header for custom request and response handling. This is used in CustomResponse and CustomRequestHandling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..64; pattern `^[a-zA-Z0-9._$-]+$` | The name of the custom header.<br>For custom request header insertion, when WAF inserts the header into the request, it prefixes this name `x-amzn-waf-`, to avoid confusion with the headers that are already in the request. For example, for the header name `sample`, WAF inserts the header `x-amzn-waf-sample`. |
| `Value` | string | yes | length 1..255; pattern `.*` | The value of the custom header. |

### CustomRequestHandling

- Kind: structure
- Custom request handling behavior that inserts custom headers into a web request. You can add custom request handling for WAF to use when the rule action doesn't block the request. For example, `CaptchaAction` for requests with valid t okens, and `AllowAction`.<br>For information about customizing web requests and responses, see [Customizing web requests and responses in WAF](https://docs.aws.amazon.com/waf/latest/developerguide/waf-custom-request-response.html) in the WAF Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InsertHeaders` | list<[CustomHTTPHeader](shapes-1.md#customhttpheader)> | yes | length 1.. | The HTTP headers to insert into the request. Duplicate header names are not allowed.<br>For information about the limits on count and size for custom request and response settings, see [WAF quotas](https://docs.aws.amazon.com/waf/latest/developerguide/limits.html) in the WAF Developer Guide. |

### CustomResponse

- Kind: structure
- A custom response to send to the client. You can define a custom response for rule actions and default web ACL actions that are set to BlockAction.<br>For information about customizing web requests and responses, see [Customizing web requests and responses in WAF](https://docs.aws.amazon.com/waf/latest/developerguide/waf-custom-request-response.html) in the WAF Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResponseCode` | integer | yes | range 200..599 | The HTTP status code to return to the client.<br>For a list of status codes that you can use in your custom responses, see [Supported status codes for custom response](https://docs.aws.amazon.com/waf/latest/developerguide/customizing-the-response-status-codes.html) in the WAF Developer Guide. |
| `CustomResponseBodyKey` | string | no | length 1..128; pattern `^[\w\-]+$` | References the response body that you want WAF to return to the web request client. You can define a custom response for a rule action or a default web ACL action that is set to block. To do this, you first define the response body key and value in the `CustomResponseBodies` setting for the WebACL or RuleGroup where you want to use it. Then, in the rule action or web ACL default action `BlockAction` setting, you reference the response body using this key. |
| `ResponseHeaders` | list<[CustomHTTPHeader](shapes-1.md#customhttpheader)> | no | length 1.. | The HTTP headers to use in the response. You can specify any header name except for `content-type`. Duplicate header names are not allowed.<br>For information about the limits on count and size for custom request and response settings, see [WAF quotas](https://docs.aws.amazon.com/waf/latest/developerguide/limits.html) in the WAF Developer Guide. |

### DataPointEntry

- Kind: structure
- A single data point in a revenue time series, representing aggregated monetization metrics for a specific time interval.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Date` | timestamp | no |  | The timestamp for this data point. |
| `MonetizeServedCount` | long | no | range 0..; model default `0` | The number of HTTP 402 Payment Required responses served during this interval. |
| `SettledCount` | long | no | range 0..; model default `0` | The number of successfully settled payments during this interval. |
| `TotalAmount` | string | no |  | The total revenue amount during this interval in the specified currency. |
| `Category` | string | no | length 1..256; pattern `\S` | The bot category for this data point, when grouped by category. |
| `Intent` | string | no | length 1..256; pattern `\S` | The intent classification for this data point, when grouped by intent. |
| `GroupByValue` | string | no | length 1..256; pattern `\S` | The group-by dimension value for this data point. |

### DataProtection

- Kind: structure
- Specifies the protection behavior for a field type. This is part of the data protection configuration for a web ACL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Field` | [FieldToProtect](shapes-1.md#fieldtoprotect) | yes |  | Specifies the field type and optional keys to apply the protection behavior to. |
| `Action` | [DataProtectionAction](shapes-1.md#dataprotectionaction) | yes |  | Specifies how to protect the field. WAF can apply a one-way hash to the field or hard code a string substitution.<br>- One-way hash example: `ade099751dEXAMPLEHASH2ea9f3393f80dd5d3bEXAMPLEHASH966ae0d3cd5a1e`<br>- Substitution example: `REDACTED` |
| `ExcludeRuleMatchDetails` | boolean | no | model default `false` | Specifies whether to also exclude any rule match details from the data protection you have enabled for a given field. WAF logs these details for non-terminating matching rules and for the terminating matching rule. For additional information, see [Log fields for web ACL traffic](https://docs.aws.amazon.com/waf/latest/developerguide/logging-fields.html) in the WAF Developer Guide.<br>Default: `FALSE` |
| `ExcludeRateBasedDetails` | boolean | no | model default `false` | Specifies whether to also exclude any rate-based rule details from the data protection you have enabled for a given field. If you specify this exception, RateBasedDetails will show the value of the field. For additional information, see the log field `rateBasedRuleList` at [Log fields for web ACL traffic](https://docs.aws.amazon.com/waf/latest/developerguide/logging-fields.html) in the WAF Developer Guide.<br>Default: `FALSE` |

### DataProtectionAction

- Kind: enum

| Value | Description |
|---|---|
| `SUBSTITUTION` |  |
| `HASH` |  |

### DataProtectionConfig

- Kind: structure
- Specifies data protection to apply to the web request data for the web ACL. This is a web ACL level data protection option.<br>The data protection that you configure for the web ACL alters the data that's available for any other data collection activity, including your WAF logging destinations, web ACL request sampling, and Amazon Security Lake data collection and management. Your other option for data protection is in the logging configuration, which only affects logging.<br>This is part of the data protection configuration for a web ACL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataProtections` | list<[DataProtection](shapes-1.md#dataprotection)> | yes | length 1..26 | An array of data protection configurations for specific web request field types. This is defined for each web ACL. WAF applies the specified protection to all web requests that the web ACL inspects. |

### DefaultAction

- Kind: structure
- In a WebACL, this is the action that you want WAF to perform when a web request doesn't match any of the rules in the `WebACL`. The default action must be a terminating action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Block` | [BlockAction](shapes-1.md#blockaction) | no |  | Specifies that WAF should block requests by default. |
| `Allow` | [AllowAction](shapes-1.md#allowaction) | no |  | Specifies that WAF should allow requests by default. |

### DisableBedrockGuardrails

- Kind: structure
- Turns off the use of Amazon Bedrock Guardrails in the AI security managed rule group. The rule group continues to run its own inspections.<br>This is used in the `BedrockGuardrails` setting of `AWSManagedRulesAISecurityRuleSet`.<br>JSON specification: `"Disable": {}`

(no members)

### DisallowedFeature

- Kind: structure
- A WAF feature that is not supported by the CloudFront pricing plan associated with the web ACL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Feature` | string | no | length 1..128; pattern `^[\w\-]+$` | The name of the disallowed WAF feature. |
| `RequiredPricingPlan` | string | no | length 1..64; pattern `^[\w\-]+$` | The name of the CloudFront pricing plan required to use the WAF feature. |

### EmailField

- Kind: structure
- The name of the field in the request payload that contains your customer's email.<br>This data type is used in the `RequestInspectionACFP` data type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | yes | length 1..512; pattern `\S` | The name of the email field.<br>How you specify this depends on the request inspection payload type.<br>- For JSON payloads, specify the field name in JSON pointer syntax. For information about the JSON Pointer syntax, see the Internet Engineering Task Force (IETF) documentation [JavaScript Object Notation (JSON) Pointer](https://tools.ietf.org/html/rfc6901).<br>For example, for the JSON payload `{ "form": { "email": "THE_EMAIL" } }`, the email field specification is `/form/email`.<br>- For form encoded payload types, use the HTML form names.<br>For example, for an HTML form with the input element named `email1`, the email field specification is `email1`. |

### EventActorChange

- Kind: structure
- A change to the network attributes of an event actor.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChangeTime` | timestamp | no |  | The time of the change. |
| `ClientIp` | string | no | length 1..64 | The client IP address of the event actor after the change. |
| `TlsFingerprint` | string | no | length 1..512 | The TLS fingerprint of the event actor after the change, such as a JA3 or JA4 fingerprint. |
| `Asn` | string | no | length 1..32 | The autonomous system number (ASN) that is associated with the client IP address after the change. |
| `AsnOrganization` | string | no | length 1..256 | The name of the organization that owns the ASN after the change. |
| `Country` | string | no | length 1..64 | The country of the client IP address after the change. |

### EventActorDetailSummary

- Kind: structure
- The latest observed attributes of an event actor.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventActorId` | string | yes | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | The unique identifier of the event actor. |
| `ClientIp` | string | no | length 1..64 | The client IP address of the event actor. |
| `TlsFingerprint` | string | no | length 1..512 | The TLS fingerprint of the event actor, such as a JA3 or JA4 fingerprint. |
| `Asn` | string | no | length 1..32 | The autonomous system number (ASN) that is associated with the client IP address of the event actor. |
| `AsnOrganization` | string | no | length 1..256 | The name of the organization that owns the ASN. For example, `AMAZON-02`. |
| `Country` | string | no | length 1..64 | The country of the client IP address of the event actor. |
| `AuthFingerprint` | string | no | length 1..512 | A hash of the authentication credentials that the client of the event actor provides in the request. These can include a JSON Web Token (JWT), a JSON Web Encryption (JWE) token, an Amazon Web Services Signature Version 4 (SigV4) signature, or basic authentication credentials. You can use the fingerprint to match the same client across events and in your WAF logs. |
| `CreatedAt` | timestamp | no |  | The time when WAF first observed the event actor. |

### EventActorReference

- Kind: structure
- A reference to an event actor that is associated with an API security event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventActorId` | string | no | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | The unique identifier of the event actor. You provide this to GetEventActor to retrieve the details of the event actor. |
| `EventActorValue` | string | no | length 1..512 | The observed identifier of the event actor. For example, a client IP address or an authentication fingerprint. |

### EventActorSortBy

- Kind: enum

| Value | Description |
|---|---|
| `EVENT_COUNT` |  |

### EventActorSummary

- Kind: structure
- High-level information about an event actor, returned by ListEventActors.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventActorId` | string | yes | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | The unique identifier of the event actor. You provide this to GetEventActor to retrieve the details of the event actor. |
| `ClientIp` | string | no | length 1..64 | The client IP address of the event actor. |
| `TlsFingerprint` | string | no | length 1..512 | The TLS fingerprint of the event actor, such as a JA3 or JA4 fingerprint. |
| `Asn` | string | no | length 1..32 | The autonomous system number (ASN) that is associated with the client IP address of the event actor. |
| `AsnOrganization` | string | no | length 1..256 | The name of the organization that owns the ASN. For example, `AMAZON-02`. |
| `Country` | string | no | length 1..64 | The country of the client IP address of the event actor. |
| `AuthFingerprint` | string | no | length 1..512 | A hash of the authentication credentials that the client of the event actor provides in the request. These can include a JSON Web Token (JWT), a JSON Web Encryption (JWE) token, an Amazon Web Services Signature Version 4 (SigV4) signature, or basic authentication credentials. You can use the fingerprint to match the same client across events and in your WAF logs. |
| `CreatedAt` | timestamp | no |  | The time when WAF first observed the event actor. |
| `EventCount` | integer | no | range 0..; model default `0` | The number of API security events that the event actor is associated with in the requested time window. |

### EventCategory

- Kind: enum

| Value | Description |
|---|---|
| `API_SECURITY` |  |

### EventDetailSummary

- Kind: structure
- Information about an API security event, returned by ListEvents, ListEventsByWebACL, and GetEvent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventId` | string | yes | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | The unique identifier of the event. You provide this to GetEvent to retrieve the details of the event. |
| `EventStatus` | [EventStatus](shapes-1.md#eventstatus) | no |  | The current status of the event. |
| `EventCategory` | [EventCategory](shapes-1.md#eventcategory) | no |  | The category of the event. The only supported value is `API_SECURITY`. |
| `StartTime` | timestamp | no |  | The time when the event started. |
| `LastUpdatedTime` | timestamp | no |  | The time when the event was last updated. |
| `EndTime` | timestamp | no |  | The time when the event ended. This is not populated while the event is ongoing. |
| `ResourceArn` | string | no | length 20..2048; pattern `\S` | The Amazon Resource Name (ARN) of the protected resource that the event is associated with. |
| `WebAclArn` | string | no | length 20..2048; pattern `\S` | The Amazon Resource Name (ARN) of the web ACL that the event is associated with. |
| `ApiSecurityEventDetail` | [ApiSecurityEventDetail](shapes-1.md#apisecurityeventdetail) | no |  | The API security details of the event, such as the label, category, confidence, API patterns, and event actors. |

### EventFilter

- Kind: structure
- A filter to narrow the events that are returned by ListEvents and ListEventsByWebACL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [EventFilterKey](shapes-1.md#eventfilterkey) | yes |  | The name of the field to filter on. Valid values:<br>- `EVENT_CATEGORY` - Filter by event category. The only supported filter value is `API_SECURITY`.<br>- `RESOURCE_ARN` - Filter by protected resource. The filter values are the Amazon Resource Name (ARN)s of the protected resources. |
| `Values` | list<string> | yes | length 1..10 | The values to filter on. You can specify up to 10 values. |

### EventFilterKey

- Kind: enum

| Value | Description |
|---|---|
| `EVENT_CATEGORY` |  |
| `RESOURCE_ARN` |  |

### EventIncludeField

- Kind: enum

| Value | Description |
|---|---|
| `TIMELINE` |  |

### EventSortBy

- Kind: enum

| Value | Description |
|---|---|
| `START_TIME` |  |
| `END_TIME` |  |
| `CONFIDENCE` |  |

### EventStatus

- Kind: enum

| Value | Description |
|---|---|
| `EVENT_STARTED` |  |
| `EVENT_IN_PROGRESS` |  |
| `EVENT_COMPLETED` |  |
| `EVENT_ENDED` |  |

### EventTimelineEntry

- Kind: structure
- A change to the label, confidence, or API patterns of an API security event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChangeTime` | timestamp | no |  | The time of the change. |
| `Label` | string | no | length 1..1024; pattern `^[0-9A-Za-z_\-:]+$` | The fully qualified name of the label that was assigned to the event at the time of the change. |
| `Confidence` | [Confidence](shapes-1.md#confidence) | no |  | The confidence level of the event detection at the time of the change: `LOW`, `MEDIUM`, or `HIGH`. |
| `ApiPatterns` | list<[ApiPattern](shapes-1.md#apipattern)> | no | length 0..20 | The API patterns that the event involved at the time of the change. |

### ExcludedRule

- Kind: structure
- Specifies a single rule in a rule group whose action you want to override to `Count`.<br>Note:<br>Instead of this option, use `RuleActionOverrides`. It accepts any valid action setting, including `Count`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `^[\w\-]+$` | The name of the rule whose action you want to override to `Count`. |

### FailureReason

- Kind: enum

| Value | Description |
|---|---|
| `TOKEN_MISSING` |  |
| `TOKEN_EXPIRED` |  |
| `TOKEN_INVALID` |  |
| `TOKEN_DOMAIN_MISMATCH` |  |

### FallbackBehavior

- Kind: enum

| Value | Description |
|---|---|
| `MATCH` |  |
| `NO_MATCH` |  |

### FieldToProtect

- Kind: structure
- Specifies a field type and keys to protect in stored web request data. This is part of the data protection configuration for a web ACL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldType` | [FieldToProtectType](shapes-1.md#fieldtoprotecttype) | yes |  | Specifies the web request component type to protect. |
| `FieldKeys` | list<string> | no | length 0..100 | Specifies the keys to protect for the specified field type.<br>Required for `SINGLE_HEADER`, `SINGLE_COOKIE`, and `SINGLE_QUERY_ARGUMENT`: provide a non-empty array naming the specific headers, cookies, or query arguments to protect. There is no option to protect all keys of these field types, so enumerate each key you intend to protect.<br>Must be omitted for `QUERY_STRING` and `BODY`: the entire component is protected and these field types take no keys. Supplying `FieldKeys` for them is rejected. |

### FieldToProtectType

- Kind: enum

| Value | Description |
|---|---|
| `SINGLE_HEADER` |  |
| `SINGLE_COOKIE` |  |
| `SINGLE_QUERY_ARGUMENT` |  |
| `QUERY_STRING` |  |
| `BODY` |  |

### Filter

- Kind: structure
- A single logging filter, used in LoggingFilter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Behavior` | [FilterBehavior](shapes-1.md#filterbehavior) | yes |  | How to handle logs that satisfy the filter's conditions and requirement. |
| `Requirement` | [FilterRequirement](shapes-1.md#filterrequirement) | yes |  | Logic to apply to the filtering conditions. You can specify that, in order to satisfy the filter, a log must match all conditions or must match at least one condition. |
| `Conditions` | list<[Condition](shapes-1.md#condition)> | yes | length 1.. | Match conditions for the filter. |

### FilterBehavior

- Kind: enum

| Value | Description |
|---|---|
| `KEEP` |  |
| `DROP` |  |

### FilterRequirement

- Kind: enum

| Value | Description |
|---|---|
| `MEETS_ALL` |  |
| `MEETS_ANY` |  |

### FilterSource

- Kind: structure
- Information about the bot filter that was applied to the request. This structure is populated in the response when you filter by bot category, organization, or name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BotCategory` | string | no | length 1..256; pattern `\S` | The bot category that was used to filter the results. For example, `ai` or `search_engine`. |
| `BotOrganization` | string | no | length 1..256; pattern `\S` | The bot organization that was used to filter the results. For example, `OpenAI` or `Google`. |
| `BotName` | string | no | length 1..256; pattern `\S` | The bot name that was used to filter the results. For example, `gptbot` or `googlebot`. |

### ForwardedIPConfig

- Kind: structure
- The configuration for inspecting IP addresses in an HTTP header that you specify, instead of using the IP address that's reported by the web request origin. Commonly, this is the X-Forwarded-For (XFF) header, but you can specify any header name.<br>Note:<br>If the specified header isn't present in the request, WAF doesn't apply the rule to the web request at all.<br>This configuration is used for GeoMatchStatement, AsnMatchStatement, and RateBasedStatement. For IPSetReferenceStatement, use IPSetForwardedIPConfig instead.<br>WAF only evaluates the first IP address found in the specified HTTP header.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HeaderName` | string | yes | length 1..255; pattern `^[a-zA-Z0-9-]+$` | The name of the HTTP header to use for the IP address. For example, to use the X-Forwarded-For (XFF) header, set this to `X-Forwarded-For`.<br>Note:<br>If the specified header isn't present in the request, WAF doesn't apply the rule to the web request at all. |
| `FallbackBehavior` | [FallbackBehavior](shapes-1.md#fallbackbehavior) | yes |  | The match status to assign to the web request if the request doesn't have a valid IP address in the specified position.<br>Note:<br>If the specified header isn't present in the request, WAF doesn't apply the rule to the web request at all.<br>You can specify the following fallback behaviors:<br>- `MATCH` - Treat the web request as matching the rule statement. WAF applies the rule action to the request.<br>- `NO_MATCH` - Treat the web request as not matching the rule statement. |

### ForwardedIPPosition

- Kind: enum

| Value | Description |
|---|---|
| `FIRST` |  |
| `LAST` |  |
| `ANY` |  |

### GeoMatchStatement

- Kind: structure
- A rule statement that labels web requests by country and region and that matches against web requests based on country code. A geo match rule labels every request that it inspects regardless of whether it finds a match.<br>- To manage requests only by country, you can use this statement by itself and specify the countries that you want to match against in the `CountryCodes` array.<br>- Otherwise, configure your geo match rule with Count action so that it only labels requests. Then, add one or more label match rules to run after the geo match rule and configure them to match against the geographic labels and handle the requests as needed.<br>WAF labels requests using the alpha-2 country and region codes from the International Organization for Standardization (ISO) 3166 standard. WAF determines the codes using either the IP address in the web request origin or, if you specify it, the address in the geo match `ForwardedIPConfig`.<br>If you use the web request origin, the label formats are `awswaf:clientip:geo:region:<ISO country code>-<ISO region code>` and `awswaf:clientip:geo:country:<ISO country code>`.<br>If you use a forwarded IP address, the label formats are `awswaf:forwardedip:geo:region:<ISO country code>-<ISO region code>` and `awswaf:forwardedip:geo:country:<ISO country code>`.<br>For additional details, see [Geographic match rule statement](https://docs.aws.amazon.com/waf/latest/developerguide/waf-rule-statement-type-geo-match.html) in the [WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CountryCodes` | list<[CountryCode](shapes-1.md#countrycode)> | no | length 1.. | An array of two-character country codes that you want to match against, for example, `[ "US", "CN" ]`, from the alpha-2 country ISO codes of the ISO 3166 international standard.<br>When you use a geo match statement just for the region and country labels that it adds to requests, you still have to supply a country code for the rule to evaluate. In this case, you configure the rule to only count matching requests, but it will still generate logging and count metrics for any matches. You can reduce the logging and metrics that the rule produces by specifying a country that's unlikely to be a source of traffic to your site. |
| `ForwardedIPConfig` | [ForwardedIPConfig](shapes-1.md#forwardedipconfig) | no |  | The configuration for inspecting IP addresses in an HTTP header that you specify, instead of using the IP address that's reported by the web request origin. Commonly, this is the X-Forwarded-For (XFF) header, but you can specify any header name.<br>Note:<br>If the specified header isn't present in the request, WAF doesn't apply the rule to the web request at all. |

### GroupByType

- Kind: enum

| Value | Description |
|---|---|
| `NAME` |  |
| `CATEGORY` |  |
| `INTENT` |  |
| `ORGANIZATION` |  |
| `WEBACL` |  |

### HTTPHeader

- Kind: structure
- Part of the response from GetSampledRequests. This is a complex type that appears as `Headers` in the response syntax. `HTTPHeader` contains the names and values of all of the headers that appear in one of the web requests.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the HTTP header. |
| `Value` | string | no |  | The value of the HTTP header. |

### HTTPRequest

- Kind: structure
- Part of the response from GetSampledRequests. This is a complex type that appears as `Request` in the response syntax. `HTTPRequest` contains information about one of the web requests.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientIP` | string | no |  | The IP address that the request originated from. If the web ACL is associated with a CloudFront distribution, this is the value of one of the following fields in CloudFront access logs:<br>- `c-ip`, if the viewer did not use an HTTP proxy or a load balancer to send the request<br>- `x-forwarded-for`, if the viewer did use an HTTP proxy or a load balancer to send the request |
| `Country` | string | no |  | The two-letter country code for the country that the request originated from. For a current list of country codes, see the Wikipedia entry [ISO 3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2). |
| `URI` | string | no |  | The URI path of the request, which identifies the resource, for example, `/images/daily-ad.jpg`. |
| `Method` | string | no |  | The HTTP method specified in the sampled web request. |
| `HTTPVersion` | string | no |  | The HTTP version specified in the sampled web request, for example, `HTTP/1.1`. |
| `Headers` | list<[HTTPHeader](shapes-1.md#httpheader)> | no |  | A complex type that contains the name and value for each header in the sampled web request. |

### HeaderMatchPattern

- Kind: structure
- The filter to use to identify the subset of headers to inspect in a web request.<br>You must specify exactly one setting: either `All`, `IncludedHeaders`, or `ExcludedHeaders`.<br>Example JSON: `"MatchPattern": { "ExcludedHeaders": [ "KeyToExclude1", "KeyToExclude2" ] }`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `All` | [All](shapes-1.md#all) | no |  | Inspect all headers. |
| `IncludedHeaders` | list<string> | no | length 1..199 | Inspect only the headers that have a key that matches one of the strings specified here. |
| `ExcludedHeaders` | list<string> | no | length 1..199 | Inspect only the headers whose keys don't match any of the strings specified here. |

### IPAddressVersion

- Kind: enum

| Value | Description |
|---|---|
| `IPV4` |  |
| `IPV6` |  |

### IPSet

- Kind: structure
- Contains zero or more IP addresses or blocks of IP addresses specified in Classless Inter-Domain Routing (CIDR) notation. WAF supports all IPv4 and IPv6 CIDR ranges except for /0. For information about CIDR notation, see the Wikipedia entry [Classless Inter-Domain Routing](https://en.wikipedia.org/wiki/Classless_Inter-Domain_Routing).<br>WAF assigns an ARN to each `IPSet` that you create. To use an IP set in a rule, you provide the ARN to the Rule statement IPSetReferenceStatement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `^[\w\-]+$` | The name of the IP set. You cannot change the name of an `IPSet` after you create it. |
| `Id` | string | yes | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A unique identifier for the set. This ID is returned in the responses to create and list commands. You provide it to operations like update and delete. |
| `ARN` | string | yes | length 20..2048; pattern `\S` | The Amazon Resource Name (ARN) of the entity. |
| `Description` | string | no | length 1..256; pattern `^[\w+=:#@/\-,\.][\w+=:#@/\-,\.\s]+[\w+=:#@/\-,\.]$` | A description of the IP set that helps with identification. |
| `IPAddressVersion` | [IPAddressVersion](shapes-1.md#ipaddressversion) | yes |  | The version of the IP addresses, either `IPV4` or `IPV6`. |
| `Addresses` | list<string> | yes |  | Contains an array of strings that specifies zero or more IP addresses or blocks of IP addresses that you want WAF to inspect for in incoming requests. All addresses must be specified using Classless Inter-Domain Routing (CIDR) notation. WAF supports all IPv4 and IPv6 CIDR ranges except for `/0`.<br>Example address strings:<br>- For requests that originated from the IP address 192.0.2.44, specify `192.0.2.44/32`.<br>- For requests that originated from IP addresses from 192.0.2.0 to 192.0.2.255, specify `192.0.2.0/24`.<br>- For requests that originated from the IP address 1111:0000:0000:0000:0000:0000:0000:0111, specify `1111:0000:0000:0000:0000:0000:0000:0111/128`.<br>- For requests that originated from IP addresses 1111:0000:0000:0000:0000:0000:0000:0000 to 1111:0000:0000:0000:ffff:ffff:ffff:ffff, specify `1111:0000:0000:0000:0000:0000:0000:0000/64`.<br>For more information about CIDR notation, see the Wikipedia entry [Classless Inter-Domain Routing](https://en.wikipedia.org/wiki/Classless_Inter-Domain_Routing).<br>Example JSON `Addresses` specifications:<br>- Empty array: `"Addresses": []`<br>- Array with one address: `"Addresses": ["192.0.2.44/32"]`<br>- Array with three addresses: `"Addresses": ["192.0.2.44/32", "192.0.2.0/24", "192.0.0.0/16"]`<br>- INVALID specification: `"Addresses": [""]` INVALID |

### IPSetForwardedIPConfig

- Kind: structure
- The configuration for inspecting IP addresses in an HTTP header that you specify, instead of using the IP address that's reported by the web request origin. Commonly, this is the X-Forwarded-For (XFF) header, but you can specify any header name.<br>Note:<br>If the specified header isn't present in the request, WAF doesn't apply the rule to the web request at all.<br>This configuration is used only for IPSetReferenceStatement. For GeoMatchStatement and RateBasedStatement, use ForwardedIPConfig instead.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HeaderName` | string | yes | length 1..255; pattern `^[a-zA-Z0-9-]+$` | The name of the HTTP header to use for the IP address. For example, to use the X-Forwarded-For (XFF) header, set this to `X-Forwarded-For`.<br>Note:<br>If the specified header isn't present in the request, WAF doesn't apply the rule to the web request at all. |
| `FallbackBehavior` | [FallbackBehavior](shapes-1.md#fallbackbehavior) | yes |  | The match status to assign to the web request if the request doesn't have a valid IP address in the specified position.<br>Note:<br>If the specified header isn't present in the request, WAF doesn't apply the rule to the web request at all.<br>You can specify the following fallback behaviors:<br>- `MATCH` - Treat the web request as matching the rule statement. WAF applies the rule action to the request.<br>- `NO_MATCH` - Treat the web request as not matching the rule statement. |
| `Position` | [ForwardedIPPosition](shapes-1.md#forwardedipposition) | yes |  | The position in the header to search for the IP address. The header can contain IP addresses of the original client and also of proxies. For example, the header value could be `10.1.1.1, 127.0.0.0, 10.10.10.10` where the first IP address identifies the original client and the rest identify proxies that the request went through.<br>The options for this setting are the following:<br>- FIRST - Inspect the first IP address in the list of IP addresses in the header. This is usually the client's original IP.<br>- LAST - Inspect the last IP address in the list of IP addresses in the header.<br>- ANY - Inspect all IP addresses in the header for a match. If the header contains more than 10 IP addresses, WAF inspects the last 10. |

### IPSetReferenceStatement

- Kind: structure
- A rule statement used to detect web requests coming from particular IP addresses or address ranges. To use this, create an IPSet that specifies the addresses you want to detect, then use the ARN of that set in this statement. To create an IP set, see CreateIPSet.<br>Each IP set rule statement references an IP set. You create and maintain the set independent of your rules. This allows you to use the single set in multiple rules. When you update the referenced set, WAF automatically updates all rules that reference it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ARN` | string | yes | length 20..2048; pattern `\S` | The Amazon Resource Name (ARN) of the IPSet that this statement references. |
| `IPSetForwardedIPConfig` | [IPSetForwardedIPConfig](shapes-1.md#ipsetforwardedipconfig) | no |  | The configuration for inspecting IP addresses in an HTTP header that you specify, instead of using the IP address that's reported by the web request origin. Commonly, this is the X-Forwarded-For (XFF) header, but you can specify any header name.<br>Note:<br>If the specified header isn't present in the request, WAF doesn't apply the rule to the web request at all. |

### IPSetSummary

- Kind: structure
- High-level information about an IPSet, returned by operations like create and list. This provides information like the ID, that you can use to retrieve and manage an `IPSet`, and the ARN, that you provide to the IPSetReferenceStatement to use the address set in a Rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..128; pattern `^[\w\-]+$` | The name of the IP set. You cannot change the name of an `IPSet` after you create it. |
| `Id` | string | no | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A unique identifier for the set. This ID is returned in the responses to create and list commands. You provide it to operations like update and delete. |
| `Description` | string | no | length 1..256; pattern `^[\w+=:#@/\-,\.][\w+=:#@/\-,\.\s]+[\w+=:#@/\-,\.]$` | A description of the IP set that helps with identification. |
| `LockToken` | string | no | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A token used for optimistic locking. WAF returns a token to your `get` and `list` requests, to mark the state of the entity at the time of the request. To make changes to the entity associated with the token, you provide the token to operations like `update` and `delete`. WAF uses the token to ensure that no changes have been made to the entity since you last retrieved it. If a change has been made, the update fails with a `WAFOptimisticLockException`. If this happens, perform another `get`, and use the new token returned by that operation. |
| `ARN` | string | no | length 20..2048; pattern `\S` | The Amazon Resource Name (ARN) of the entity. |

### ImmunityTimeProperty

- Kind: structure
- Used for CAPTCHA and challenge token settings. Determines how long a `CAPTCHA` or challenge timestamp remains valid after WAF updates it for a successful `CAPTCHA` or challenge response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImmunityTime` | long | yes | range 60..259200 | The amount of time, in seconds, that a `CAPTCHA` or challenge timestamp is considered valid by WAF. The default setting is 300.<br>For the Challenge action, the minimum setting is 300. |

### InspectionLevel

- Kind: enum

| Value | Description |
|---|---|
| `COMMON` |  |
| `TARGETED` |  |

### IntervalType

- Kind: enum

| Value | Description |
|---|---|
| `MINUTELY` |  |
| `FIVE_MINUTELY` |  |
| `HOURLY` |  |
| `DAILY` |  |

### JA3Fingerprint

- Kind: structure
- Available for use with Amazon CloudFront distributions, Application Load Balancers, and Elastic Load Balancing for Envoy proxies. Match against the request's JA3 fingerprint. The JA3 fingerprint is a 32-character hash derived from the TLS Client Hello of an incoming request. This fingerprint serves as a unique identifier for the client's TLS configuration. WAF calculates and logs this fingerprint for each request that has enough TLS Client Hello information for the calculation. Almost all web requests include this information.<br>Note:<br>You can use this choice with a `ByteMatchStatement`, `RegexMatchStatement`, `RegexPatternSetReferenceStatement`, or `SizeConstraintStatement`. You can't use it with `SqliMatchStatement` or `XssMatchStatement`.<br>You can obtain the JA3 fingerprint for client requests from the web ACL logs. If WAF is able to calculate the fingerprint, it includes it in the logs. For information about the logging fields, see [Log fields](https://docs.aws.amazon.com/waf/latest/developerguide/logging-fields.html) in the WAF Developer Guide.<br>Provide the JA3 fingerprint string from the logs in your string match statement specification, to match with any future requests that have the same TLS configuration. To match a group of TLS configurations with a single pattern, use a regex statement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FallbackBehavior` | [FallbackBehavior](shapes-1.md#fallbackbehavior) | yes |  | The match status to assign to the web request if the request doesn't have a JA3 fingerprint.<br>You can specify the following fallback behaviors:<br>- `MATCH` - Treat the web request as matching the rule statement. WAF applies the rule action to the request.<br>- `NO_MATCH` - Treat the web request as not matching the rule statement. |

### JA4Fingerprint

- Kind: structure
- Available for use with Amazon CloudFront distributions, Application Load Balancers, and Elastic Load Balancing for Envoy proxies. Match against the request's JA4 fingerprint. The JA4 fingerprint is a 36-character hash derived from the TLS Client Hello of an incoming request. This fingerprint serves as a unique identifier for the client's TLS configuration. WAF calculates and logs this fingerprint for each request that has enough TLS Client Hello information for the calculation. Almost all web requests include this information.<br>Note:<br>You can use this choice with a `ByteMatchStatement`, `RegexMatchStatement`, `RegexPatternSetReferenceStatement`, or `SizeConstraintStatement`. You can't use it with `SqliMatchStatement` or `XssMatchStatement`.<br>You can obtain the JA4 fingerprint for client requests from the web ACL logs. If WAF is able to calculate the fingerprint, it includes it in the logs. For information about the logging fields, see [Log fields](https://docs.aws.amazon.com/waf/latest/developerguide/logging-fields.html) in the WAF Developer Guide.<br>Provide the JA4 fingerprint string from the logs in your string match statement specification, to match with any future requests that have the same TLS configuration. To match a group of TLS configurations with a single pattern, use a regex statement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FallbackBehavior` | [FallbackBehavior](shapes-1.md#fallbackbehavior) | yes |  | The match status to assign to the web request if the request doesn't have a JA4 fingerprint.<br>You can specify the following fallback behaviors:<br>- `MATCH` - Treat the web request as matching the rule statement. WAF applies the rule action to the request.<br>- `NO_MATCH` - Treat the web request as not matching the rule statement. |

### JsonMatchPattern

- Kind: structure
- The patterns to look for in the JSON body. WAF inspects the results of these pattern matches against the rule inspection criteria. This is used with the FieldToMatch option `JsonBody`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `All` | [All](shapes-1.md#all) | no |  | Match all of the elements. See also `MatchScope` in JsonBody.<br>You must specify either this setting or the `IncludedPaths` setting, but not both. |
| `IncludedPaths` | list<string> | no | length 1.. | Match only the specified include paths. See also `MatchScope` in JsonBody.<br>Provide the include paths using JSON Pointer syntax. For example, `"IncludedPaths": ["/dogs/0/name", "/dogs/1/name"]`. For information about this syntax, see the Internet Engineering Task Force (IETF) documentation [JavaScript Object Notation (JSON) Pointer](https://tools.ietf.org/html/rfc6901).<br>You must specify either this setting or the `All` setting, but not both.<br>Note:<br>Don't use this option to include all paths. Instead, use the `All` setting. |

### JsonMatchScope

- Kind: enum

| Value | Description |
|---|---|
| `ALL` |  |
| `KEY` |  |
| `VALUE` |  |

### Label

- Kind: structure
- A single label container. This is used as an element of a label array in multiple contexts, for example, in `RuleLabels` inside a Rule and in `Labels` inside a SampledHTTPRequest.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..1024; pattern `^[0-9A-Za-z_\-:]+$` | The label string. |

### LabelMatchScope

- Kind: enum

| Value | Description |
|---|---|
| `LABEL` |  |
| `NAMESPACE` |  |

### LabelMatchStatement

- Kind: structure
- A rule statement to match against labels that have been added to the web request by rules that have already run in the web ACL.<br>The label match statement provides the label or namespace string to search for. The label string can represent a part or all of the fully qualified label name that had been added to the web request. Fully qualified labels have a prefix, optional namespaces, and label name. The prefix identifies the rule group or web ACL context of the rule that added the label. If you do not provide the fully qualified name in your label match string, WAF performs the search for labels that were added in the same context as the label match statement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Scope` | [LabelMatchScope](shapes-1.md#labelmatchscope) | yes |  | Specify whether you want to match using the label name or just the namespace. |
| `Key` | string | yes | length 1..1024; pattern `^[0-9A-Za-z_\-:]+$` | The string to match against. The setting you provide for this depends on the match statement's `Scope` setting:<br>- If the `Scope` indicates `LABEL`, then this specification must include the name and can include any number of preceding namespace specifications and prefix up to providing the fully qualified label name.<br>- If the `Scope` indicates `NAMESPACE`, then this specification can include any number of contiguous namespace strings, and can include the entire label namespace prefix from the rule group or web ACL where the label originates.<br>Labels are case sensitive and components of a label must be separated by colon, for example `NS1:NS2:name`. |

### LabelNameCondition

- Kind: structure
- A single label name condition for a Condition in a logging filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LabelName` | string | yes | length 1..1024; pattern `^[0-9A-Za-z_\-:]+$` | The label name that a log record must contain in order to meet the condition. This must be a fully qualified label name. Fully qualified labels have a prefix, optional namespaces, and label name. The prefix identifies the rule group or web ACL context of the rule that added the label. |

### LabelSummary

- Kind: structure
- List of labels used by one or more of the rules of a RuleGroup. This summary object is used for the following rule group lists:<br>- `AvailableLabels` - Labels that rules add to matching requests. These labels are defined in the `RuleLabels` for a Rule.<br>- `ConsumedLabels` - Labels that rules match against. These labels are defined in a `LabelMatchStatement` specification, in the Statement definition of a rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..1024; pattern `^[0-9A-Za-z_\-:]+$` | An individual label specification. |

### LogScope

- Kind: enum

| Value | Description |
|---|---|
| `CUSTOMER` |  |
| `SECURITY_LAKE` |  |
| `CLOUDWATCH_TELEMETRY_RULE_MANAGED` |  |

### LogType

- Kind: enum

| Value | Description |
|---|---|
| `WAF_LOGS` |  |

### LoggingFilter

- Kind: structure
- Filtering that specifies which web requests are kept in the logs and which are dropped, defined for a web ACL's LoggingConfiguration.<br>You can filter on the rule action and on the web request labels that were applied by matching rules during web ACL evaluation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-1.md#filter)> | yes | length 1.. | The filters that you want to apply to the logs. |
| `DefaultBehavior` | [FilterBehavior](shapes-1.md#filterbehavior) | yes |  | Default handling for logs that don't match any of the specified filtering conditions. |

### LowReputationMode

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE_UNDER_DDOS` |  |
| `ALWAYS_ON` |  |

### ManagedProductDescriptor

- Kind: structure
- The properties of a managed product, such as an Amazon Web Services Managed Rules rule group or an Amazon Web Services Marketplace managed rule group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VendorName` | string | no | length 1..128; pattern `\S` | The name of the managed rule group vendor. You use this, along with the rule group name, to identify a rule group. |
| `ManagedRuleSetName` | string | no | length 1..128; pattern `^[\w\-]+$` | The name of the managed rule group. For example, `AWSManagedRulesAnonymousIpList` or `AWSManagedRulesATPRuleSet`. |
| `ProductId` | string | no | length 1..128; pattern `\S` | A unique identifier for the rule group. This ID is returned in the responses to create and list commands. You provide it to operations like update and delete. |
| `ProductLink` | string | no | length 1..2048; pattern `\S` | For Amazon Web Services Marketplace managed rule groups only, the link to the rule group product page. |
| `ProductTitle` | string | no | length 1..; pattern `\S` | The display name for the managed rule group. For example, `Anonymous IP list` or `Account takeover prevention`. |
| `ProductDescription` | string | no | length 1..; pattern `\S` | A short description of the managed rule group. |
| `SnsTopicArn` | string | no | length 20..2048; pattern `\S` | The Amazon resource name (ARN) of the Amazon Simple Notification Service SNS topic that's used to provide notification of changes to the managed rule group. You can subscribe to the SNS topic to receive notifications when the managed rule group is modified, such as for new versions and for version expiration. For more information, see the [Amazon Simple Notification Service Developer Guide](https://docs.aws.amazon.com/sns/latest/dg/welcome.html). |
| `IsVersioningSupported` | boolean | no | model default `false` | Indicates whether the rule group is versioned. |
| `IsAdvancedManagedRuleSet` | boolean | no | model default `false` | Indicates whether the rule group provides an advanced set of protections, such as the the Amazon Web Services Managed Rules rule groups that are used for WAF intelligent threat mitigation. |

### ManagedRuleGroupSummary

- Kind: structure
- High-level information about a managed rule group, returned by ListAvailableManagedRuleGroups. This provides information like the name and vendor name, that you provide when you add a ManagedRuleGroupStatement to a web ACL. Managed rule groups include Amazon Web Services Managed Rules rule groups and Amazon Web Services Marketplace managed rule groups. To use any Amazon Web Services Marketplace managed rule group, first subscribe to the rule group through Amazon Web Services Marketplace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VendorName` | string | no | length 1..128; pattern `\S` | The name of the managed rule group vendor. You use this, along with the rule group name, to identify a rule group. |
| `Name` | string | no | length 1..128; pattern `^[\w\-]+$` | The name of the managed rule group. You use this, along with the vendor name, to identify the rule group. |
| `VersioningSupported` | boolean | no | model default `false` | Indicates whether the managed rule group is versioned. If it is, you can retrieve the versions list by calling ListAvailableManagedRuleGroupVersions. |
| `Description` | string | no | length 1..256; pattern `^[\w+=:#@/\-,\.][\w+=:#@/\-,\.\s]+[\w+=:#@/\-,\.]$` | The description of the managed rule group, provided by Amazon Web Services Managed Rules or the Amazon Web Services Marketplace seller who manages it. |

### ManagedRuleGroupVersion

- Kind: structure
- Describes a single version of a managed rule group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..64; pattern `^[\w#:\.\-/]+$` | The version name. |
| `LastUpdateTimestamp` | timestamp | no |  | The date and time that the managed rule group owner updated the rule group version information. |

### ManagedRuleSet

- Kind: structure
- A set of rules that is managed by Amazon Web Services and Amazon Web Services Marketplace sellers to provide versioned managed rule groups for customers of WAF.<br>Note:<br>This is intended for use only by vendors of managed rule sets. Vendors are Amazon Web Services and Amazon Web Services Marketplace sellers.<br>Vendors, you can use the managed rule set APIs to provide controlled rollout of your versioned managed rule group offerings for your customers. The APIs are `ListManagedRuleSets`, `GetManagedRuleSet`, `PutManagedRuleSetVersions`, and `UpdateManagedRuleSetVersionExpiryDate`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `^[\w\-]+$` | The name of the managed rule set. You use this, along with the rule set ID, to identify the rule set.<br>This name is assigned to the corresponding managed rule group, which your customers can access and use. |
| `Id` | string | yes | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A unique identifier for the managed rule set. The ID is returned in the responses to commands like `list`. You provide it to operations like `get` and `update`. |
| `ARN` | string | yes | length 20..2048; pattern `\S` | The Amazon Resource Name (ARN) of the entity. |
| `Description` | string | no | length 1..256; pattern `^[\w+=:#@/\-,\.][\w+=:#@/\-,\.\s]+[\w+=:#@/\-,\.]$` | A description of the set that helps with identification. |
| `PublishedVersions` | map<string, [ManagedRuleSetVersion](shapes-1.md#managedrulesetversion)> | no |  | The versions of this managed rule set that are available for use by customers. |
| `RecommendedVersion` | string | no | length 1..64; pattern `^[\w#:\.\-/]+$` | The version that you would like your customers to use. |
| `LabelNamespace` | string | no | length 1..1024; pattern `^[0-9A-Za-z_\-:]+$` | The label namespace prefix for the managed rule groups that are offered to customers from this managed rule set. All labels that are added by rules in the managed rule group have this prefix.<br>- The syntax for the label namespace prefix for a managed rule group is the following:<br>`awswaf:managed:<vendor>:<rule group name>`:<br>- When a rule with a label matches a web request, WAF adds the fully qualified label to the request. A fully qualified label is made up of the label namespace from the rule group or web ACL where the rule is defined and the label from the rule, separated by a colon:<br>`<label namespace>:<label from rule>` |

### ManagedRuleSetSummary

- Kind: structure
- High-level information for a managed rule set.<br>Note:<br>This is intended for use only by vendors of managed rule sets. Vendors are Amazon Web Services and Amazon Web Services Marketplace sellers.<br>Vendors, you can use the managed rule set APIs to provide controlled rollout of your versioned managed rule group offerings for your customers. The APIs are `ListManagedRuleSets`, `GetManagedRuleSet`, `PutManagedRuleSetVersions`, and `UpdateManagedRuleSetVersionExpiryDate`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..128; pattern `^[\w\-]+$` | The name of the managed rule set. You use this, along with the rule set ID, to identify the rule set.<br>This name is assigned to the corresponding managed rule group, which your customers can access and use. |
| `Id` | string | no | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A unique identifier for the managed rule set. The ID is returned in the responses to commands like `list`. You provide it to operations like `get` and `update`. |
| `Description` | string | no | length 1..256; pattern `^[\w+=:#@/\-,\.][\w+=:#@/\-,\.\s]+[\w+=:#@/\-,\.]$` | A description of the set that helps with identification. |
| `LockToken` | string | no | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A token used for optimistic locking. WAF returns a token to your `get` and `list` requests, to mark the state of the entity at the time of the request. To make changes to the entity associated with the token, you provide the token to operations like `update` and `delete`. WAF uses the token to ensure that no changes have been made to the entity since you last retrieved it. If a change has been made, the update fails with a `WAFOptimisticLockException`. If this happens, perform another `get`, and use the new token returned by that operation. |
| `ARN` | string | no | length 20..2048; pattern `\S` | The Amazon Resource Name (ARN) of the entity. |
| `LabelNamespace` | string | no | length 1..1024; pattern `^[0-9A-Za-z_\-:]+$` | The label namespace prefix for the managed rule groups that are offered to customers from this managed rule set. All labels that are added by rules in the managed rule group have this prefix.<br>- The syntax for the label namespace prefix for a managed rule group is the following:<br>`awswaf:managed:<vendor>:<rule group name>`:<br>- When a rule with a label matches a web request, WAF adds the fully qualified label to the request. A fully qualified label is made up of the label namespace from the rule group or web ACL where the rule is defined and the label from the rule, separated by a colon:<br>`<label namespace>:<label from rule>` |

### ManagedRuleSetVersion

- Kind: structure
- Information for a single version of a managed rule set.<br>Note:<br>This is intended for use only by vendors of managed rule sets. Vendors are Amazon Web Services and Amazon Web Services Marketplace sellers.<br>Vendors, you can use the managed rule set APIs to provide controlled rollout of your versioned managed rule group offerings for your customers. The APIs are `ListManagedRuleSets`, `GetManagedRuleSet`, `PutManagedRuleSetVersions`, and `UpdateManagedRuleSetVersionExpiryDate`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociatedRuleGroupArn` | string | no | length 20..2048; pattern `\S` | The Amazon Resource Name (ARN) of the vendor rule group that's used to define the published version of your managed rule group. |
| `Capacity` | long | no | range 1.. | The web ACL capacity units (WCUs) required for this rule group.<br>WAF uses WCUs to calculate and control the operating resources that are used to run your rules, rule groups, and web ACLs. WAF calculates capacity differently for each rule type, to reflect the relative cost of each rule. Simple rules that cost little to run use fewer WCUs than more complex rules that use more processing power. Rule group capacity is fixed at creation, which helps users plan their web ACL WCU usage when they use a rule group. For more information, see [WAF web ACL capacity units (WCU)](https://docs.aws.amazon.com/waf/latest/developerguide/aws-waf-capacity-units.html) in the WAF Developer Guide. |
| `ForecastedLifetime` | integer | no | range 1.. | The amount of time you expect this version of your managed rule group to last, in days. |
| `PublishTimestamp` | timestamp | no |  | The time that you first published this version.<br>Times are in Coordinated Universal Time (UTC) format. UTC format includes the special designator, Z. For example, "2016-09-27T14:50Z". |
| `LastUpdateTimestamp` | timestamp | no |  | The last time that you updated this version.<br>Times are in Coordinated Universal Time (UTC) format. UTC format includes the special designator, Z. For example, "2016-09-27T14:50Z". |
| `ExpiryTimestamp` | timestamp | no |  | The time that this version is set to expire.<br>Times are in Coordinated Universal Time (UTC) format. UTC format includes the special designator, Z. For example, "2016-09-27T14:50Z". |

### MapMatchScope

- Kind: enum

| Value | Description |
|---|---|
| `ALL` |  |
| `KEY` |  |
| `VALUE` |  |

### Method

- Kind: structure
- Inspect the HTTP method of the web request. The method indicates the type of operation that the request is asking the origin to perform.<br>This is used in the FieldToMatch specification for some web request component types.<br>JSON specification: `"Method": {}`

(no members)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/wafv2/service/2019-07-29/wafv2-2019-07-29.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
