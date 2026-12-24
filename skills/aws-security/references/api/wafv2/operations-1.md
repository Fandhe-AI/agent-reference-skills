---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/wafv2/service/2019-07-29/wafv2-2019-07-29.json
---

# AWS WAFV2 operations (wafv2) (part 1/2)

## Signature / Usage

Operations of `wafv2` (sdkId `WAFV2`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AssociateWebACL`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AWSWAF_20190729.AssociateWebACL
```

## Options / Props

### `AssociateWebACL`

- Associates a web ACL with a resource, to protect the resource.<br>Use this for all resource types except for Amazon CloudFront distributions. For Amazon CloudFront, call `UpdateDistribution` for the distribution and provide the Amazon Resource Name (ARN) of the web ACL in the web ACL ID. For information, see [UpdateDistribution](https://docs.aws.amazon.com/cloudfront/latest/APIReference/API_UpdateDistribution.html) in the Amazon CloudFront Developer Guide.<br>Required permissions for customer-managed IAM policies<br>This call requires permissions that are specific to the protected resource type. For details, see [Permissions for AssociateWebACL](https://docs.aws.amazon.com/waf/latest/developerguide/security_iam_service-with-iam.html#security_iam_action-AssociateWebACL) in the WAF Developer Guide.<br>Temporary inconsistencies during updates<br>When you create or change a web ACL or other WAF resources, the changes take a small amount of time to propagate to all areas where the resources are stored. The propagation time can be from a few seconds to a number of minutes.<br>The following are examples of the temporary inconsistencies that you might notice during change propagation:<br>- After you create a web ACL, if you try to associate it with a resource, you might get an exception indicating that the web ACL is unavailable.<br>- After you add a rule group to a web ACL, the new rule group rules might be in effect in one area where the web ACL is used and not in another.<br>- After you change a rule action setting, you might see the old action in some places and the new action in others.<br>- After you add an IP address to an IP set that is in use in a blocking rule, the new address might be blocked in one area while still allowed in another.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.AssociateWebACL`
- CLI: `aws wafv2 associate-web-acl`
- boto3: `associate_web_acl` (client `wafv2`)
- IAM actions: `wafv2:AssociateWebACL`, `apigateway:SetWebACL`, `appsync:AssociateWebACL`, `appsync:SetWebACL`, `elasticloadbalancing:CreateWebACLAssociation`, `elasticloadbalancing:SetWebAcl`

Request (`AssociateWebACLRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WebACLArn` | string | yes | length 20..2048; pattern `\S` | The Amazon Resource Name (ARN) of the web ACL that you want to associate with the resource. |
| `ResourceArn` | string | yes | length 20..2048; pattern `\S` | The Amazon Resource Name (ARN) of the resource to associate with the web ACL.<br>The ARN must be in one of the following formats:<br>- For an Application Load Balancer: `arn:partition:elasticloadbalancing:region:account-id:loadbalancer/app/load-balancer-name/load-balancer-id`<br>- For an Elastic Load Balancing for Envoy proxy: `arn:partition:elasticloadbalancing:region:account-id:proxy/proxy-name:proxy-id`<br>- For an Amazon API Gateway REST API: `arn:partition:apigateway:region::/restapis/api-id/stages/stage-name`<br>- For an AppSync GraphQL API: `arn:partition:appsync:region:account-id:apis/GraphQLApiId`<br>- For an Amazon Cognito user pool: `arn:partition:cognito-idp:region:account-id:userpool/user-pool-id`<br>- For an App Runner service: `arn:partition:apprunner:region:account-id:service/apprunner-service-name/apprunner-service-id`<br>- For an Amazon Web Services Verified Access instance: `arn:partition:ec2:region:account-id:verified-access-instance/instance-id`<br>- For an Amplify application: `arn:partition:amplify:region:account-id:apps/app-id`<br>- For an Amazon Web Services Amplify Gen 3 application: `arn:partition:amplifygen3:region:account-id:app/app-name`<br>- For an Amazon Bedrock AgentCore Gateway: `arn:partition:bedrock-agentcore:region:account-id:gateway/gateway-id` |

Response (`AssociateWebACLResponse`):

(no members)

Errors: [`WAFFeatureNotIncludedInPricingPlanException`](shapes-2.md#waffeaturenotincludedinpricingplanexception), [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFLimitsExceededException`](shapes-2.md#waflimitsexceededexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception), [`WAFUnavailableEntityException`](shapes-2.md#wafunavailableentityexception)

### `CheckCapacity`

- Returns the web ACL capacity unit (WCU) requirements for a specified scope and set of rules. You can use this to check the capacity requirements for the rules you want to use in a RuleGroup or WebACL.<br>WAF uses WCUs to calculate and control the operating resources that are used to run your rules, rule groups, and web ACLs. WAF calculates capacity differently for each rule type, to reflect the relative cost of each rule. Simple rules that cost little to run use fewer WCUs than more complex rules that use more processing power. Rule group capacity is fixed at creation, which helps users plan their web ACL WCU usage when they use a rule group. For more information, see [WAF web ACL capacity units (WCU)](https://docs.aws.amazon.com/waf/latest/developerguide/aws-waf-capacity-units.html) in the WAF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.CheckCapacity`
- CLI: `aws wafv2 check-capacity`
- boto3: `check_capacity` (client `wafv2`)
- IAM actions: `wafv2:CheckCapacity`

Request (`CheckCapacityRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Scope` | [Scope](shapes-2.md#scope) | yes |  | Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use `CLOUDFRONT`.<br>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows:<br>- CLI - Specify the Region when you use the CloudFront scope: `--scope=CLOUDFRONT --region=us-east-1`.<br>- API and SDKs - For all calls, use the Region endpoint us-east-1. |
| `Rules` | list<[Rule](shapes-3.md#rule)> | yes |  | An array of Rule that you're configuring to use in a rule group or web ACL. |

Response (`CheckCapacityResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Capacity` | long | range 0..; model default `0` | The capacity required by the rules and scope. |

Errors: [`WAFExpiredManagedRuleGroupVersionException`](shapes-2.md#wafexpiredmanagedrulegroupversionexception), [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFInvalidResourceException`](shapes-2.md#wafinvalidresourceexception), [`WAFLimitsExceededException`](shapes-2.md#waflimitsexceededexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception), [`WAFSubscriptionNotFoundException`](shapes-2.md#wafsubscriptionnotfoundexception), [`WAFUnavailableEntityException`](shapes-2.md#wafunavailableentityexception)

### `CreateAPIKey`

- Creates an API key that contains a set of token domains.<br>API keys are required for the integration of the CAPTCHA API in your JavaScript client applications. The API lets you customize the placement and characteristics of the CAPTCHA puzzle for your end users. For more information about the CAPTCHA JavaScript integration, see [WAF client application integration](https://docs.aws.amazon.com/waf/latest/developerguide/waf-application-integration.html) in the WAF Developer Guide.<br>You can use a single key for up to 5 domains. After you generate a key, you can copy it for use in your JavaScript integration.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.CreateAPIKey`
- CLI: `aws wafv2 create-api-key`
- boto3: `create_api_key` (client `wafv2`)
- IAM actions: `wafv2:CreateAPIKey`

Request (`CreateAPIKeyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Scope` | [Scope](shapes-2.md#scope) | yes |  | Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use `CLOUDFRONT`.<br>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows:<br>- CLI - Specify the Region when you use the CloudFront scope: `--scope=CLOUDFRONT --region=us-east-1`.<br>- API and SDKs - For all calls, use the Region endpoint us-east-1. |
| `TokenDomains` | list<string> | yes | length 1.. | The client application domains that you want to use this API key for.<br>Example JSON: `"TokenDomains": ["abc.com", "store.abc.com"]`<br>Public suffixes aren't allowed. For example, you can't use `gov.au` or `co.uk` as token domains. |

Response (`CreateAPIKeyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `APIKey` | string | length 1..2048; pattern `\S` | The generated, encrypted API key. You can copy this for use in your JavaScript CAPTCHA integration. |

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFLimitsExceededException`](shapes-2.md#waflimitsexceededexception)

### `CreateIPSet`

- Creates an IPSet, which you use to identify web requests that originate from specific IP addresses or ranges of IP addresses. For example, if you're receiving a lot of requests from a ranges of IP addresses, you can configure WAF to block them using an IPSet that lists those IP addresses.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.CreateIPSet`
- CLI: `aws wafv2 create-ip-set`
- boto3: `create_ip_set` (client `wafv2`)
- IAM actions: `wafv2:CreateIPSet`, `wafv2:TagResource`

Request (`CreateIPSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `^[\w\-]+$` | The name of the IP set. You cannot change the name of an `IPSet` after you create it. |
| `Scope` | [Scope](shapes-2.md#scope) | yes |  | Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use `CLOUDFRONT`.<br>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows:<br>- CLI - Specify the Region when you use the CloudFront scope: `--scope=CLOUDFRONT --region=us-east-1`.<br>- API and SDKs - For all calls, use the Region endpoint us-east-1. |
| `Description` | string | no | length 1..256; pattern `^[\w+=:#@/\-,\.][\w+=:#@/\-,\.\s]+[\w+=:#@/\-,\.]$` | A description of the IP set that helps with identification. |
| `IPAddressVersion` | [IPAddressVersion](shapes-1.md#ipaddressversion) | yes |  | The version of the IP addresses, either `IPV4` or `IPV6`. |
| `Addresses` | list<string> | yes |  | Contains an array of strings that specifies zero or more IP addresses or blocks of IP addresses that you want WAF to inspect for in incoming requests. All addresses must be specified using Classless Inter-Domain Routing (CIDR) notation. WAF supports all IPv4 and IPv6 CIDR ranges except for `/0`.<br>Example address strings:<br>- For requests that originated from the IP address 192.0.2.44, specify `192.0.2.44/32`.<br>- For requests that originated from IP addresses from 192.0.2.0 to 192.0.2.255, specify `192.0.2.0/24`.<br>- For requests that originated from the IP address 1111:0000:0000:0000:0000:0000:0000:0111, specify `1111:0000:0000:0000:0000:0000:0000:0111/128`.<br>- For requests that originated from IP addresses 1111:0000:0000:0000:0000:0000:0000:0000 to 1111:0000:0000:0000:ffff:ffff:ffff:ffff, specify `1111:0000:0000:0000:0000:0000:0000:0000/64`.<br>For more information about CIDR notation, see the Wikipedia entry [Classless Inter-Domain Routing](https://en.wikipedia.org/wiki/Classless_Inter-Domain_Routing).<br>Example JSON `Addresses` specifications:<br>- Empty array: `"Addresses": []`<br>- Array with one address: `"Addresses": ["192.0.2.44/32"]`<br>- Array with three addresses: `"Addresses": ["192.0.2.44/32", "192.0.2.0/24", "192.0.0.0/16"]`<br>- INVALID specification: `"Addresses": [""]` INVALID |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1.. | An array of key:value pairs to associate with the resource. |

Response (`CreateIPSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Summary` | [IPSetSummary](shapes-1.md#ipsetsummary) |  | High-level information about an IPSet, returned by operations like create and list. This provides information like the ID, that you can use to retrieve and manage an `IPSet`, and the ARN, that you provide to the IPSetReferenceStatement to use the address set in a Rule. |

Errors: [`WAFDuplicateItemException`](shapes-2.md#wafduplicateitemexception), [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFLimitsExceededException`](shapes-2.md#waflimitsexceededexception), [`WAFOptimisticLockException`](shapes-2.md#wafoptimisticlockexception), [`WAFTagOperationException`](shapes-2.md#waftagoperationexception), [`WAFTagOperationInternalErrorException`](shapes-2.md#waftagoperationinternalerrorexception)

### `CreateRegexPatternSet`

- Creates a RegexPatternSet, which you reference in a RegexPatternSetReferenceStatement, to have WAF inspect a web request component for the specified patterns.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.CreateRegexPatternSet`
- CLI: `aws wafv2 create-regex-pattern-set`
- boto3: `create_regex_pattern_set` (client `wafv2`)
- IAM actions: `wafv2:CreateRegexPatternSet`, `wafv2:TagResource`

Request (`CreateRegexPatternSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `^[\w\-]+$` | The name of the set. You cannot change the name after you create the set. |
| `Scope` | [Scope](shapes-2.md#scope) | yes |  | Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use `CLOUDFRONT`.<br>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows:<br>- CLI - Specify the Region when you use the CloudFront scope: `--scope=CLOUDFRONT --region=us-east-1`.<br>- API and SDKs - For all calls, use the Region endpoint us-east-1. |
| `Description` | string | no | length 1..256; pattern `^[\w+=:#@/\-,\.][\w+=:#@/\-,\.\s]+[\w+=:#@/\-,\.]$` | A description of the set that helps with identification. |
| `RegularExpressionList` | list<[Regex](shapes-2.md#regex)> | yes |  | Array of regular expression strings. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1.. | An array of key:value pairs to associate with the resource. |

Response (`CreateRegexPatternSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Summary` | [RegexPatternSetSummary](shapes-2.md#regexpatternsetsummary) |  | High-level information about a RegexPatternSet, returned by operations like create and list. This provides information like the ID, that you can use to retrieve and manage a `RegexPatternSet`, and the ARN, that you provide to the RegexPatternSetReferenceStatement to use the pattern set in a Rule. |

Errors: [`WAFDuplicateItemException`](shapes-2.md#wafduplicateitemexception), [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFLimitsExceededException`](shapes-2.md#waflimitsexceededexception), [`WAFOptimisticLockException`](shapes-2.md#wafoptimisticlockexception), [`WAFTagOperationException`](shapes-2.md#waftagoperationexception), [`WAFTagOperationInternalErrorException`](shapes-2.md#waftagoperationinternalerrorexception)

### `CreateRuleGroup`

- Creates a RuleGroup per the specifications provided.<br>A rule group defines a collection of rules to inspect and control web requests that you can use in a WebACL. When you create a rule group, you define an immutable capacity limit. If you update a rule group, you must stay within the capacity. This allows others to reuse the rule group with confidence in its capacity requirements.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.CreateRuleGroup`
- CLI: `aws wafv2 create-rule-group`
- boto3: `create_rule_group` (client `wafv2`)
- IAM actions: `wafv2:CreateRuleGroup`, `wafv2:TagResource`

Request (`CreateRuleGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `^[\w\-]+$` | The name of the rule group. You cannot change the name of a rule group after you create it. |
| `Scope` | [Scope](shapes-2.md#scope) | yes |  | Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use `CLOUDFRONT`.<br>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows:<br>- CLI - Specify the Region when you use the CloudFront scope: `--scope=CLOUDFRONT --region=us-east-1`.<br>- API and SDKs - For all calls, use the Region endpoint us-east-1. |
| `Capacity` | long | yes | range 1.. | The web ACL capacity units (WCUs) required for this rule group.<br>When you create your own rule group, you define this, and you cannot change it after creation. When you add or modify the rules in a rule group, WAF enforces this limit. You can check the capacity for a set of rules using CheckCapacity.<br>WAF uses WCUs to calculate and control the operating resources that are used to run your rules, rule groups, and web ACLs. WAF calculates capacity differently for each rule type, to reflect the relative cost of each rule. Simple rules that cost little to run use fewer WCUs than more complex rules that use more processing power. Rule group capacity is fixed at creation, which helps users plan their web ACL WCU usage when they use a rule group. For more information, see [WAF web ACL capacity units (WCU)](https://docs.aws.amazon.com/waf/latest/developerguide/aws-waf-capacity-units.html) in the WAF Developer Guide. |
| `Description` | string | no | length 1..256; pattern `^[\w+=:#@/\-,\.][\w+=:#@/\-,\.\s]+[\w+=:#@/\-,\.]$` | A description of the rule group that helps with identification. |
| `Rules` | list<[Rule](shapes-3.md#rule)> | no |  | The Rule statements used to identify the web requests that you want to manage. Each rule includes one top-level statement that WAF uses to identify matching web requests, and parameters that govern how WAF handles them. |
| `VisibilityConfig` | [VisibilityConfig](shapes-2.md#visibilityconfig) | yes |  | Defines and enables Amazon CloudWatch metrics and web request sample collection. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1.. | An array of key:value pairs to associate with the resource. |
| `CustomResponseBodies` | map<string, [CustomResponseBody](shapes-2.md#customresponsebody)> | no | length 1.. | A map of custom response keys and content bodies. When you create a rule with a block action, you can send a custom response to the web request. You define these for the rule group, and then use them in the rules that you define in the rule group.<br>For information about customizing web requests and responses, see [Customizing web requests and responses in WAF](https://docs.aws.amazon.com/waf/latest/developerguide/waf-custom-request-response.html) in the WAF Developer Guide.<br>For information about the limits on count and size for custom request and response settings, see [WAF quotas](https://docs.aws.amazon.com/waf/latest/developerguide/limits.html) in the WAF Developer Guide. |
| `MonetizationConfig` | [MonetizationConfig](shapes-2.md#monetizationconfig) | no |  | The monetization configuration for the rule group. Provide this when any rule in the rule group uses the `Monetize` action. |

Response (`CreateRuleGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Summary` | [RuleGroupSummary](shapes-2.md#rulegroupsummary) |  | High-level information about a RuleGroup, returned by operations like create and list. This provides information like the ID, that you can use to retrieve and manage a `RuleGroup`, and the ARN, that you provide to the RuleGroupReferenceStatement to use the rule group in a Rule. |

Errors: [`WAFDuplicateItemException`](shapes-2.md#wafduplicateitemexception), [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFLimitsExceededException`](shapes-2.md#waflimitsexceededexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception), [`WAFOptimisticLockException`](shapes-2.md#wafoptimisticlockexception), [`WAFSubscriptionNotFoundException`](shapes-2.md#wafsubscriptionnotfoundexception), [`WAFTagOperationException`](shapes-2.md#waftagoperationexception), [`WAFTagOperationInternalErrorException`](shapes-2.md#waftagoperationinternalerrorexception), [`WAFUnavailableEntityException`](shapes-2.md#wafunavailableentityexception)

### `CreateWebACL`

- Creates a WebACL per the specifications provided.<br>A web ACL defines a collection of rules to use to inspect and control web requests. Each rule has a statement that defines what to look for in web requests and an action that WAF applies to requests that match the statement. In the web ACL, you assign a default action to take (allow, block) for any request that does not match any of the rules. The rules in a web ACL can be a combination of the types Rule, RuleGroup, and managed rule group. You can associate a web ACL with one or more Amazon Web Services resources to protect. The resource types include Amazon CloudFront distribution, Amazon API Gateway REST API, Application Load Balancer, Elastic Load Balancing for Envoy proxy, AppSync GraphQL API, Amazon Cognito user pool, App Runner service, Amplify application, Amazon Web Services Amplify Gen 3 application, Amazon Web Services Verified Access instance, and Amazon Bedrock AgentCore Gateway.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.CreateWebACL`
- CLI: `aws wafv2 create-web-acl`
- boto3: `create_web_acl` (client `wafv2`)
- IAM actions: `wafv2:CreateWebACL`, `wafv2:TagResource`, `iam:PassRole`

Request (`CreateWebACLRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `^[\w\-]+$` | The name of the web ACL. You cannot change the name of a web ACL after you create it. |
| `Scope` | [Scope](shapes-2.md#scope) | yes |  | Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use `CLOUDFRONT`.<br>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows:<br>- CLI - Specify the Region when you use the CloudFront scope: `--scope=CLOUDFRONT --region=us-east-1`.<br>- API and SDKs - For all calls, use the Region endpoint us-east-1. |
| `DefaultAction` | [DefaultAction](shapes-1.md#defaultaction) | yes |  | The action to perform if none of the `Rules` contained in the `WebACL` match. |
| `Description` | string | no | length 1..256; pattern `^[\w+=:#@/\-,\.][\w+=:#@/\-,\.\s]+[\w+=:#@/\-,\.]$` | A description of the web ACL that helps with identification. |
| `Rules` | list<[Rule](shapes-3.md#rule)> | no |  | The Rule statements used to identify the web requests that you want to manage. Each rule includes one top-level statement that WAF uses to identify matching web requests, and parameters that govern how WAF handles them. |
| `VisibilityConfig` | [VisibilityConfig](shapes-2.md#visibilityconfig) | yes |  | Defines and enables Amazon CloudWatch metrics and web request sample collection. |
| `DataProtectionConfig` | [DataProtectionConfig](shapes-1.md#dataprotectionconfig) | no |  | Specifies data protection to apply to the web request data for the web ACL. This is a web ACL level data protection option.<br>The data protection that you configure for the web ACL alters the data that's available for any other data collection activity, including your WAF logging destinations, web ACL request sampling, and Amazon Security Lake data collection and management. Your other option for data protection is in the logging configuration, which only affects logging. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1.. | An array of key:value pairs to associate with the resource. |
| `CustomResponseBodies` | map<string, [CustomResponseBody](shapes-2.md#customresponsebody)> | no | length 1.. | A map of custom response keys and content bodies. When you create a rule with a block action, you can send a custom response to the web request. You define these for the web ACL, and then use them in the rules and default actions that you define in the web ACL.<br>For information about customizing web requests and responses, see [Customizing web requests and responses in WAF](https://docs.aws.amazon.com/waf/latest/developerguide/waf-custom-request-response.html) in the WAF Developer Guide.<br>For information about the limits on count and size for custom request and response settings, see [WAF quotas](https://docs.aws.amazon.com/waf/latest/developerguide/limits.html) in the WAF Developer Guide. |
| `CaptchaConfig` | [CaptchaConfig](shapes-1.md#captchaconfig) | no |  | Specifies how WAF should handle `CAPTCHA` evaluations for rules that don't have their own `CaptchaConfig` settings. If you don't specify this, WAF uses its default settings for `CaptchaConfig`. |
| `ChallengeConfig` | [ChallengeConfig](shapes-1.md#challengeconfig) | no |  | Specifies how WAF should handle challenge evaluations for rules that don't have their own `ChallengeConfig` settings. If you don't specify this, WAF uses its default settings for `ChallengeConfig`. |
| `TokenDomains` | list<string> | no |  | Specifies the domains that WAF should accept in a web request token. This enables the use of tokens across multiple protected websites. When WAF provides a token, it uses the domain of the Amazon Web Services resource that the web ACL is protecting. If you don't specify a list of token domains, WAF accepts tokens only for the domain of the protected resource. With a token domain list, WAF accepts the resource's host domain plus all domains in the token domain list, including their prefixed subdomains.<br>Example JSON: `"TokenDomains": { "mywebsite.com", "myotherwebsite.com" }`<br>Public suffixes aren't allowed. For example, you can't use `gov.au` or `co.uk` as token domains. |
| `AssociationConfig` | [AssociationConfig](shapes-2.md#associationconfig) | no |  | Specifies custom configurations for the associations between the web ACL and protected resources.<br>Use this to customize the maximum size of the request body that your protected resources forward to WAF for inspection. You can customize this setting for Application Load Balancer, CloudFront, API Gateway, Amazon Cognito, App Runner, Verified Access, or Elastic Load Balancing for Envoy resources. The default setting is 8 KB (8,192 bytes) for Application Load Balancer and 16 KB (16,384 bytes) for the other resource types.<br>Note:<br>You are charged additional fees when your protected resources forward body sizes that are larger than the default. For more information, see [WAF Pricing](http://aws.amazon.com/waf/pricing/).<br>For AppSync, the limit is fixed at 8 KB (8,192 bytes).<br>You can also use this to have your CloudFront distributions insert the WAF challenge JavaScript SDK into the HTML responses that they return. For more information, see the `ChallengeJavascriptSdkInjection` setting. |
| `OnSourceDDoSProtectionConfig` | [OnSourceDDoSProtectionConfig](shapes-2.md#onsourceddosprotectionconfig) | no |  | Specifies the type of DDoS protection to apply to web request data for a web ACL. For most scenarios, it is recommended to use the default protection level, `ACTIVE_UNDER_DDOS`. If a web ACL is associated with multiple Application Load Balancers, the changes you make to DDoS protection in that web ACL will apply to all associated Application Load Balancers. |
| `ApplicationConfig` | [ApplicationConfig](shapes-1.md#applicationconfig) | no |  | Configures the ability for the WAF console to store and retrieve application attributes during the web ACL creation process. Application attributes help WAF give recommendations for protection packs. |
| `MonetizationConfig` | [MonetizationConfig](shapes-2.md#monetizationconfig) | no |  | The monetization configuration for the web ACL. Provide this when any rule in the web ACL uses the `Monetize` action. |
| `AnalyticsConfig` | [AnalyticsConfig](shapes-1.md#analyticsconfig) | no |  | Specifies the security analytics configuration for the web ACL. For more information, see AnalyticsConfig. |

Response (`CreateWebACLResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Summary` | [WebACLSummary](shapes-3.md#webaclsummary) |  | High-level information about a WebACL, returned by operations like create and list. This provides information like the ID, that you can use to retrieve and manage a `WebACL`, and the ARN, that you provide to operations like AssociateWebACL. |

Errors: [`WAFConfigurationWarningException`](shapes-2.md#wafconfigurationwarningexception), [`WAFDuplicateItemException`](shapes-2.md#wafduplicateitemexception), [`WAFExpiredManagedRuleGroupVersionException`](shapes-2.md#wafexpiredmanagedrulegroupversionexception), [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFInvalidResourceException`](shapes-2.md#wafinvalidresourceexception), [`WAFLimitsExceededException`](shapes-2.md#waflimitsexceededexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception), [`WAFOptimisticLockException`](shapes-2.md#wafoptimisticlockexception), [`WAFSubscriptionNotFoundException`](shapes-2.md#wafsubscriptionnotfoundexception), [`WAFTagOperationException`](shapes-2.md#waftagoperationexception), [`WAFTagOperationInternalErrorException`](shapes-2.md#waftagoperationinternalerrorexception), [`WAFUnavailableEntityException`](shapes-2.md#wafunavailableentityexception)

### `DeleteAPIKey`

- Deletes the specified API key.<br>After you delete a key, it can take up to 24 hours for WAF to disallow use of the key in all regions.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.DeleteAPIKey`
- CLI: `aws wafv2 delete-api-key`
- boto3: `delete_api_key` (client `wafv2`)
- IAM actions: `wafv2:DeleteAPIKey`

Request (`DeleteAPIKeyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Scope` | [Scope](shapes-2.md#scope) | yes |  | Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use `CLOUDFRONT`.<br>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows:<br>- CLI - Specify the Region when you use the CloudFront scope: `--scope=CLOUDFRONT --region=us-east-1`.<br>- API and SDKs - For all calls, use the Region endpoint us-east-1. |
| `APIKey` | string | yes | length 1..2048; pattern `\S` | The encrypted API key that you want to delete. |

Response (`DeleteAPIKeyResponse`):

(no members)

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception), [`WAFOptimisticLockException`](shapes-2.md#wafoptimisticlockexception)

### `DeleteFirewallManagerRuleGroups`

- Deletes all rule groups that are managed by Firewall Manager from the specified WebACL.<br>You can only use this if `ManagedByFirewallManager` and `RetrofittedByFirewallManager` are both false in the web ACL.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.DeleteFirewallManagerRuleGroups`
- CLI: `aws wafv2 delete-firewall-manager-rule-groups`
- boto3: `delete_firewall_manager_rule_groups` (client `wafv2`)
- IAM actions: `wafv2:DeleteFirewallManagerRuleGroups`

Request (`DeleteFirewallManagerRuleGroupsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WebACLArn` | string | yes | length 20..2048; pattern `\S` | The Amazon Resource Name (ARN) of the web ACL. |
| `WebACLLockToken` | string | yes | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A token used for optimistic locking. WAF returns a token to your `get` and `list` requests, to mark the state of the entity at the time of the request. To make changes to the entity associated with the token, you provide the token to operations like `update` and `delete`. WAF uses the token to ensure that no changes have been made to the entity since you last retrieved it. If a change has been made, the update fails with a `WAFOptimisticLockException`. If this happens, perform another `get`, and use the new token returned by that operation. |

Response (`DeleteFirewallManagerRuleGroupsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextWebACLLockToken` | string | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A token used for optimistic locking. WAF returns a token to your `get` and `list` requests, to mark the state of the entity at the time of the request. To make changes to the entity associated with the token, you provide the token to operations like `update` and `delete`. WAF uses the token to ensure that no changes have been made to the entity since you last retrieved it. If a change has been made, the update fails with a `WAFOptimisticLockException`. If this happens, perform another `get`, and use the new token returned by that operation. |

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception), [`WAFOptimisticLockException`](shapes-2.md#wafoptimisticlockexception)

### `DeleteIPSet`

- Deletes the specified IPSet.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.DeleteIPSet`
- CLI: `aws wafv2 delete-ip-set`
- boto3: `delete_ip_set` (client `wafv2`)
- IAM actions: `wafv2:DeleteIPSet`

Request (`DeleteIPSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `^[\w\-]+$` | The name of the IP set. You cannot change the name of an `IPSet` after you create it. |
| `Scope` | [Scope](shapes-2.md#scope) | yes |  | Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use `CLOUDFRONT`.<br>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows:<br>- CLI - Specify the Region when you use the CloudFront scope: `--scope=CLOUDFRONT --region=us-east-1`.<br>- API and SDKs - For all calls, use the Region endpoint us-east-1. |
| `Id` | string | yes | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A unique identifier for the set. This ID is returned in the responses to create and list commands. You provide it to operations like update and delete. |
| `LockToken` | string | yes | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A token used for optimistic locking. WAF returns a token to your `get` and `list` requests, to mark the state of the entity at the time of the request. To make changes to the entity associated with the token, you provide the token to operations like `update` and `delete`. WAF uses the token to ensure that no changes have been made to the entity since you last retrieved it. If a change has been made, the update fails with a `WAFOptimisticLockException`. If this happens, perform another `get`, and use the new token returned by that operation. |

Response (`DeleteIPSetResponse`):

(no members)

Errors: [`WAFAssociatedItemException`](shapes-2.md#wafassociateditemexception), [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception), [`WAFOptimisticLockException`](shapes-2.md#wafoptimisticlockexception), [`WAFTagOperationException`](shapes-2.md#waftagoperationexception), [`WAFTagOperationInternalErrorException`](shapes-2.md#waftagoperationinternalerrorexception)

### `DeleteLoggingConfiguration`

- Deletes the LoggingConfiguration from the specified web ACL.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.DeleteLoggingConfiguration`
- CLI: `aws wafv2 delete-logging-configuration`
- boto3: `delete_logging_configuration` (client `wafv2`)
- IAM actions: `wafv2:DeleteLoggingConfiguration`

Request (`DeleteLoggingConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 20..2048; pattern `\S` | The Amazon Resource Name (ARN) of the web ACL from which you want to delete the LoggingConfiguration. |
| `LogType` | [LogType](shapes-1.md#logtype) | no |  | Used to distinguish between various logging options. Currently, there is one option.<br>Default: `WAF_LOGS` |
| `LogScope` | [LogScope](shapes-1.md#logscope) | no |  | The owner of the logging configuration, which must be set to `CUSTOMER` for the configurations that you manage.<br>The log scope `SECURITY_LAKE` indicates a configuration that is managed through Amazon Security Lake. You can use Security Lake to collect log and event data from various sources for normalization, analysis, and management. For information, see [Collecting data from Amazon Web Services services](https://docs.aws.amazon.com/security-lake/latest/userguide/internal-sources.html) in the Amazon Security Lake user guide.<br>The log scope `CLOUDWATCH_TELEMETRY_RULE_MANAGED` indicates a configuration that is managed through Amazon CloudWatch Logs for telemetry data collection and analysis. For information, see [What is Amazon CloudWatch Logs ?](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/WhatIsCloudWatchLogs.html) in the Amazon CloudWatch Logs user guide.<br>Default: `CUSTOMER` |

Response (`DeleteLoggingConfigurationResponse`):

(no members)

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception), [`WAFOptimisticLockException`](shapes-2.md#wafoptimisticlockexception)

### `DeletePermissionPolicy`

- Permanently deletes an IAM policy from the specified rule group.<br>You must be the owner of the rule group to perform this operation.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.DeletePermissionPolicy`
- CLI: `aws wafv2 delete-permission-policy`
- boto3: `delete_permission_policy` (client `wafv2`)
- IAM actions: `wafv2:DeletePermissionPolicy`

Request (`DeletePermissionPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 20..2048; pattern `\S` | The Amazon Resource Name (ARN) of the rule group from which you want to delete the policy.<br>You must be the owner of the rule group to perform this operation. |

Response (`DeletePermissionPolicyResponse`):

(no members)

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception)

### `DeleteRegexPatternSet`

- Deletes the specified RegexPatternSet.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.DeleteRegexPatternSet`
- CLI: `aws wafv2 delete-regex-pattern-set`
- boto3: `delete_regex_pattern_set` (client `wafv2`)
- IAM actions: `wafv2:DeleteRegexPatternSet`

Request (`DeleteRegexPatternSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `^[\w\-]+$` | The name of the set. You cannot change the name after you create the set. |
| `Scope` | [Scope](shapes-2.md#scope) | yes |  | Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use `CLOUDFRONT`.<br>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows:<br>- CLI - Specify the Region when you use the CloudFront scope: `--scope=CLOUDFRONT --region=us-east-1`.<br>- API and SDKs - For all calls, use the Region endpoint us-east-1. |
| `Id` | string | yes | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A unique identifier for the set. This ID is returned in the responses to create and list commands. You provide it to operations like update and delete. |
| `LockToken` | string | yes | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A token used for optimistic locking. WAF returns a token to your `get` and `list` requests, to mark the state of the entity at the time of the request. To make changes to the entity associated with the token, you provide the token to operations like `update` and `delete`. WAF uses the token to ensure that no changes have been made to the entity since you last retrieved it. If a change has been made, the update fails with a `WAFOptimisticLockException`. If this happens, perform another `get`, and use the new token returned by that operation. |

Response (`DeleteRegexPatternSetResponse`):

(no members)

Errors: [`WAFAssociatedItemException`](shapes-2.md#wafassociateditemexception), [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception), [`WAFOptimisticLockException`](shapes-2.md#wafoptimisticlockexception), [`WAFTagOperationException`](shapes-2.md#waftagoperationexception), [`WAFTagOperationInternalErrorException`](shapes-2.md#waftagoperationinternalerrorexception)

### `DeleteRuleGroup`

- Deletes the specified RuleGroup.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.DeleteRuleGroup`
- CLI: `aws wafv2 delete-rule-group`
- boto3: `delete_rule_group` (client `wafv2`)
- IAM actions: `wafv2:DeleteRuleGroup`

Request (`DeleteRuleGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `^[\w\-]+$` | The name of the rule group. You cannot change the name of a rule group after you create it. |
| `Scope` | [Scope](shapes-2.md#scope) | yes |  | Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use `CLOUDFRONT`.<br>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows:<br>- CLI - Specify the Region when you use the CloudFront scope: `--scope=CLOUDFRONT --region=us-east-1`.<br>- API and SDKs - For all calls, use the Region endpoint us-east-1. |
| `Id` | string | yes | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A unique identifier for the rule group. This ID is returned in the responses to create and list commands. You provide it to operations like update and delete. |
| `LockToken` | string | yes | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A token used for optimistic locking. WAF returns a token to your `get` and `list` requests, to mark the state of the entity at the time of the request. To make changes to the entity associated with the token, you provide the token to operations like `update` and `delete`. WAF uses the token to ensure that no changes have been made to the entity since you last retrieved it. If a change has been made, the update fails with a `WAFOptimisticLockException`. If this happens, perform another `get`, and use the new token returned by that operation. |

Response (`DeleteRuleGroupResponse`):

(no members)

Errors: [`WAFAssociatedItemException`](shapes-2.md#wafassociateditemexception), [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception), [`WAFOptimisticLockException`](shapes-2.md#wafoptimisticlockexception), [`WAFTagOperationException`](shapes-2.md#waftagoperationexception), [`WAFTagOperationInternalErrorException`](shapes-2.md#waftagoperationinternalerrorexception)

### `DeleteWebACL`

- Deletes the specified WebACL.<br>You can only use this if `ManagedByFirewallManager` is false in the web ACL.<br>Note:<br>Before deleting any web ACL, first disassociate it from all resources.<br>- To retrieve a list of the resources that are associated with a web ACL, use the following calls:<br>- For Amazon CloudFront distributions, use the CloudFront call `ListDistributionsByWebACLId`. For information, see [ListDistributionsByWebACLId](https://docs.aws.amazon.com/cloudfront/latest/APIReference/API_ListDistributionsByWebACLId.html) in the Amazon CloudFront API Reference.<br>- For all other resources, call ListResourcesForWebACL.<br>- To disassociate a resource from a web ACL, use the following calls:<br>- For Amazon CloudFront distributions, provide an empty web ACL ID in the CloudFront call `UpdateDistribution`. For information, see [UpdateDistribution](https://docs.aws.amazon.com/cloudfront/latest/APIReference/API_UpdateDistribution.html) in the Amazon CloudFront API Reference.<br>- For all other resources, call DisassociateWebACL.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.DeleteWebACL`
- CLI: `aws wafv2 delete-web-acl`
- boto3: `delete_web_acl` (client `wafv2`)
- IAM actions: `wafv2:DeleteWebACL`

Request (`DeleteWebACLRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `^[\w\-]+$` | The name of the web ACL. You cannot change the name of a web ACL after you create it. |
| `Scope` | [Scope](shapes-2.md#scope) | yes |  | Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use `CLOUDFRONT`.<br>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows:<br>- CLI - Specify the Region when you use the CloudFront scope: `--scope=CLOUDFRONT --region=us-east-1`.<br>- API and SDKs - For all calls, use the Region endpoint us-east-1. |
| `Id` | string | yes | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | The unique identifier for the web ACL. This ID is returned in the responses to create and list commands. You provide it to operations like update and delete. |
| `LockToken` | string | yes | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A token used for optimistic locking. WAF returns a token to your `get` and `list` requests, to mark the state of the entity at the time of the request. To make changes to the entity associated with the token, you provide the token to operations like `update` and `delete`. WAF uses the token to ensure that no changes have been made to the entity since you last retrieved it. If a change has been made, the update fails with a `WAFOptimisticLockException`. If this happens, perform another `get`, and use the new token returned by that operation. |

Response (`DeleteWebACLResponse`):

(no members)

Errors: [`WAFAssociatedItemException`](shapes-2.md#wafassociateditemexception), [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception), [`WAFOptimisticLockException`](shapes-2.md#wafoptimisticlockexception), [`WAFTagOperationException`](shapes-2.md#waftagoperationexception), [`WAFTagOperationInternalErrorException`](shapes-2.md#waftagoperationinternalerrorexception)

### `DescribeAllManagedProducts`

- Provides high-level information for the Amazon Web Services Managed Rules rule groups and Amazon Web Services Marketplace managed rule groups.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.DescribeAllManagedProducts`
- CLI: `aws wafv2 describe-all-managed-products`
- boto3: `describe_all_managed_products` (client `wafv2`)
- IAM actions: `wafv2:DescribeAllManagedProducts`

Request (`DescribeAllManagedProductsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Scope` | [Scope](shapes-2.md#scope) | yes |  | Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use `CLOUDFRONT`.<br>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows:<br>- CLI - Specify the Region when you use the CloudFront scope: `--scope=CLOUDFRONT --region=us-east-1`.<br>- API and SDKs - For all calls, use the Region endpoint us-east-1. |

Response (`DescribeAllManagedProductsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ManagedProducts` | list<[ManagedProductDescriptor](shapes-1.md#managedproductdescriptor)> |  | High-level information for the Amazon Web Services Managed Rules rule groups and Amazon Web Services Marketplace managed rule groups. |

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception)

### `DescribeManagedProductsByVendor`

- Provides high-level information for the managed rule groups owned by a specific vendor.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.DescribeManagedProductsByVendor`
- CLI: `aws wafv2 describe-managed-products-by-vendor`
- boto3: `describe_managed_products_by_vendor` (client `wafv2`)
- IAM actions: `wafv2:DescribeManagedProductsByVendor`

Request (`DescribeManagedProductsByVendorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VendorName` | string | yes | length 1..128; pattern `\S` | The name of the managed rule group vendor. You use this, along with the rule group name, to identify a rule group. |
| `Scope` | [Scope](shapes-2.md#scope) | yes |  | Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use `CLOUDFRONT`.<br>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows:<br>- CLI - Specify the Region when you use the CloudFront scope: `--scope=CLOUDFRONT --region=us-east-1`.<br>- API and SDKs - For all calls, use the Region endpoint us-east-1. |

Response (`DescribeManagedProductsByVendorResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ManagedProducts` | list<[ManagedProductDescriptor](shapes-1.md#managedproductdescriptor)> |  | High-level information for the managed rule groups owned by the specified vendor. |

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception)

### `DescribeManagedRuleGroup`

- Provides high-level information for a managed rule group, including descriptions of the rules.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.DescribeManagedRuleGroup`
- CLI: `aws wafv2 describe-managed-rule-group`
- boto3: `describe_managed_rule_group` (client `wafv2`)
- IAM actions: `wafv2:DescribeManagedRuleGroup`

Request (`DescribeManagedRuleGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VendorName` | string | yes | length 1..128; pattern `\S` | The name of the managed rule group vendor. You use this, along with the rule group name, to identify a rule group. |
| `Name` | string | yes | length 1..128; pattern `^[\w\-]+$` | The name of the managed rule group. You use this, along with the vendor name, to identify the rule group. |
| `Scope` | [Scope](shapes-2.md#scope) | yes |  | Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use `CLOUDFRONT`.<br>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows:<br>- CLI - Specify the Region when you use the CloudFront scope: `--scope=CLOUDFRONT --region=us-east-1`.<br>- API and SDKs - For all calls, use the Region endpoint us-east-1. |
| `VersionName` | string | no | length 1..64; pattern `^[\w#:\.\-/]+$` | The version of the rule group. You can only use a version that is not scheduled for expiration. If you don't provide this, WAF uses the vendor's default version. |

Response (`DescribeManagedRuleGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `VersionName` | string | length 1..64; pattern `^[\w#:\.\-/]+$` | The managed rule group's version. |
| `SnsTopicArn` | string | length 20..2048; pattern `\S` | The Amazon resource name (ARN) of the Amazon Simple Notification Service SNS topic that's used to provide notification of changes to the managed rule group. You can subscribe to the SNS topic to receive notifications when the managed rule group is modified, such as for new versions and for version expiration. For more information, see the [Amazon Simple Notification Service Developer Guide](https://docs.aws.amazon.com/sns/latest/dg/welcome.html). |
| `Capacity` | long | range 1.. | The web ACL capacity units (WCUs) required for this rule group.<br>WAF uses WCUs to calculate and control the operating resources that are used to run your rules, rule groups, and web ACLs. WAF calculates capacity differently for each rule type, to reflect the relative cost of each rule. Simple rules that cost little to run use fewer WCUs than more complex rules that use more processing power. Rule group capacity is fixed at creation, which helps users plan their web ACL WCU usage when they use a rule group. For more information, see [WAF web ACL capacity units (WCU)](https://docs.aws.amazon.com/waf/latest/developerguide/aws-waf-capacity-units.html) in the WAF Developer Guide. |
| `Rules` | list<[RuleSummary](shapes-2.md#rulesummary)> |  |  |
| `LabelNamespace` | string | length 1..1024; pattern `^[0-9A-Za-z_\-:]+$` | The label namespace prefix for this rule group. All labels added by rules in this rule group have this prefix.<br>- The syntax for the label namespace prefix for a managed rule group is the following:<br>`awswaf:managed:<vendor>:<rule group name>`:<br>- When a rule with a label matches a web request, WAF adds the fully qualified label to the request. A fully qualified label is made up of the label namespace from the rule group or web ACL where the rule is defined and the label from the rule, separated by a colon:<br>`<label namespace>:<label from rule>` |
| `AvailableLabels` | list<[LabelSummary](shapes-1.md#labelsummary)> |  | The labels that one or more rules in this rule group add to matching web requests. These labels are defined in the `RuleLabels` for a Rule. |
| `ConsumedLabels` | list<[LabelSummary](shapes-1.md#labelsummary)> |  | The labels that one or more rules in this rule group match against in label match statements. These labels are defined in a `LabelMatchStatement` specification, in the Statement definition of a rule. |

Errors: [`WAFExpiredManagedRuleGroupVersionException`](shapes-2.md#wafexpiredmanagedrulegroupversionexception), [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFInvalidResourceException`](shapes-2.md#wafinvalidresourceexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception)

### `DisassociateWebACL`

- Disassociates the specified resource from its web ACL association, if it has one.<br>Use this for all resource types except for Amazon CloudFront distributions. For Amazon CloudFront, call `UpdateDistribution` for the distribution and provide an empty web ACL ID. For information, see [UpdateDistribution](https://docs.aws.amazon.com/cloudfront/latest/APIReference/API_UpdateDistribution.html) in the Amazon CloudFront API Reference.<br>Required permissions for customer-managed IAM policies<br>This call requires permissions that are specific to the protected resource type. For details, see [Permissions for DisassociateWebACL](https://docs.aws.amazon.com/waf/latest/developerguide/security_iam_service-with-iam.html#security_iam_action-DisassociateWebACL) in the WAF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.DisassociateWebACL`
- CLI: `aws wafv2 disassociate-web-acl`
- boto3: `disassociate_web_acl` (client `wafv2`)
- IAM actions: `wafv2:DisassociateWebACL`, `apigateway:SetWebACL`, `appsync:DisassociateWebACL`, `appsync:SetWebACL`, `elasticloadbalancing:DeleteWebACLAssociation`, `elasticloadbalancing:SetWebAcl`

Request (`DisassociateWebACLRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 20..2048; pattern `\S` | The Amazon Resource Name (ARN) of the resource to disassociate from the web ACL.<br>The ARN must be in one of the following formats:<br>- For an Application Load Balancer: `arn:partition:elasticloadbalancing:region:account-id:loadbalancer/app/load-balancer-name/load-balancer-id`<br>- For an Elastic Load Balancing for Envoy proxy: `arn:partition:elasticloadbalancing:region:account-id:proxy/proxy-name:proxy-id`<br>- For an Amazon API Gateway REST API: `arn:partition:apigateway:region::/restapis/api-id/stages/stage-name`<br>- For an AppSync GraphQL API: `arn:partition:appsync:region:account-id:apis/GraphQLApiId`<br>- For an Amazon Cognito user pool: `arn:partition:cognito-idp:region:account-id:userpool/user-pool-id`<br>- For an App Runner service: `arn:partition:apprunner:region:account-id:service/apprunner-service-name/apprunner-service-id`<br>- For an Amazon Web Services Verified Access instance: `arn:partition:ec2:region:account-id:verified-access-instance/instance-id`<br>- For an Amplify application: `arn:partition:amplify:region:account-id:apps/app-id`<br>- For an Amazon Web Services Amplify Gen 3 application: `arn:partition:amplifygen3:region:account-id:app/app-name`<br>- For an Amazon Bedrock AgentCore Gateway: `arn:partition:bedrock-agentcore:region:account-id:gateway/gateway-id` |

Response (`DisassociateWebACLResponse`):

(no members)

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception)

### `GenerateMobileSdkReleaseUrl`

- Generates a presigned download URL for the specified release of the mobile SDK.<br>The mobile SDK is not generally available. Customers who have access to the mobile SDK can use it to establish and manage WAF tokens for use in HTTP(S) requests from a mobile device to WAF. For more information, see [WAF client application integration](https://docs.aws.amazon.com/waf/latest/developerguide/waf-application-integration.html) in the WAF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.GenerateMobileSdkReleaseUrl`
- CLI: `aws wafv2 generate-mobile-sdk-release-url`
- boto3: `generate_mobile_sdk_release_url` (client `wafv2`)
- IAM actions: `wafv2:GenerateMobileSdkReleaseUrl`

Request (`GenerateMobileSdkReleaseUrlRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Platform` | [Platform](shapes-2.md#platform) | yes |  | The device platform. |
| `ReleaseVersion` | string | yes | length 1..64; pattern `^[\w#:\.\-/]+$` | The release version. For the latest available version, specify `LATEST`. |

Response (`GenerateMobileSdkReleaseUrlResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Url` | string |  | The presigned download URL for the specified SDK release. |

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception)

### `GetDecryptedAPIKey`

- Returns your API key in decrypted form. Use this to check the token domains that you have defined for the key.<br>API keys are required for the integration of the CAPTCHA API in your JavaScript client applications. The API lets you customize the placement and characteristics of the CAPTCHA puzzle for your end users. For more information about the CAPTCHA JavaScript integration, see [WAF client application integration](https://docs.aws.amazon.com/waf/latest/developerguide/waf-application-integration.html) in the WAF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.GetDecryptedAPIKey`
- CLI: `aws wafv2 get-decrypted-api-key`
- boto3: `get_decrypted_api_key` (client `wafv2`)
- IAM actions: `wafv2:GetDecryptedAPIKey`

Request (`GetDecryptedAPIKeyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Scope` | [Scope](shapes-2.md#scope) | yes |  | Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use `CLOUDFRONT`.<br>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows:<br>- CLI - Specify the Region when you use the CloudFront scope: `--scope=CLOUDFRONT --region=us-east-1`.<br>- API and SDKs - For all calls, use the Region endpoint us-east-1. |
| `APIKey` | string | yes | length 1..2048; pattern `\S` | The encrypted API key. |

Response (`GetDecryptedAPIKeyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TokenDomains` | list<string> |  | The token domains that are defined in this API key. |
| `CreationTimestamp` | timestamp |  | The date and time that the key was created. |

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFInvalidResourceException`](shapes-2.md#wafinvalidresourceexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception)

### `GetEvent`

- Retrieves the details of the specified event for the specified web ACL, including the event actors that are associated with the event and the event timeline. Currently, this operation supports API Security Amazon Web Services Managed Rules.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.GetEvent`
- CLI: `aws wafv2 get-event`
- boto3: `get_event` (client `wafv2`)
- IAM actions: `wafv2:GetEvent`

Request (`GetEventRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Scope` | [Scope](shapes-2.md#scope) | yes |  | Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use `CLOUDFRONT`.<br>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows:<br>- CLI - Specify the Region when you use the CloudFront scope: `--scope=CLOUDFRONT --region=us-east-1`.<br>- API and SDKs - For all calls, use the Region endpoint us-east-1. |
| `EventId` | string | yes | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | The unique identifier of the event. WAF returns the event ID in the responses to ListEvents and ListEventsByWebACL. |
| `WebAclArn` | string | yes | length 20..2048; pattern `\S` | The Amazon Resource Name (ARN) of the web ACL that the event is associated with. |

Response (`GetEventResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Event` | [EventDetailSummary](shapes-1.md#eventdetailsummary) |  | The details of the event. |

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception)

### `GetEventActor`

- Retrieves the details of the specified event actor. An event actor is a client that is associated with one or more events. The details include the latest observed attributes of the event actor, the events that it's associated with, and the history of changes to its attributes. Currently, this operation supports API Security Amazon Web Services Managed Rules.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.GetEventActor`
- CLI: `aws wafv2 get-event-actor`
- boto3: `get_event_actor` (client `wafv2`)
- IAM actions: `wafv2:GetEventActor`

Request (`GetEventActorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Scope` | [Scope](shapes-2.md#scope) | yes |  | Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use `CLOUDFRONT`.<br>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows:<br>- CLI - Specify the Region when you use the CloudFront scope: `--scope=CLOUDFRONT --region=us-east-1`.<br>- API and SDKs - For all calls, use the Region endpoint us-east-1. |
| `EventActorId` | string | yes | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | The unique identifier of the event actor. WAF returns the event actor ID in the event details of ListEvents, ListEventsByWebACL, and GetEvent, and in the response to ListEventActors. |

Response (`GetEventActorResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventActor` | [EventActorDetail](shapes-2.md#eventactordetail) |  | The details of the event actor. |

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception)

### `GetIPSet`

- Retrieves the specified IPSet.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.GetIPSet`
- CLI: `aws wafv2 get-ip-set`
- boto3: `get_ip_set` (client `wafv2`)
- IAM actions: `wafv2:GetIPSet`

Request (`GetIPSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `^[\w\-]+$` | The name of the IP set. You cannot change the name of an `IPSet` after you create it. |
| `Scope` | [Scope](shapes-2.md#scope) | yes |  | Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use `CLOUDFRONT`.<br>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows:<br>- CLI - Specify the Region when you use the CloudFront scope: `--scope=CLOUDFRONT --region=us-east-1`.<br>- API and SDKs - For all calls, use the Region endpoint us-east-1. |
| `Id` | string | yes | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A unique identifier for the set. This ID is returned in the responses to create and list commands. You provide it to operations like update and delete. |

Response (`GetIPSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IPSet` | [IPSet](shapes-1.md#ipset) |  |  |
| `LockToken` | string | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A token used for optimistic locking. WAF returns a token to your `get` and `list` requests, to mark the state of the entity at the time of the request. To make changes to the entity associated with the token, you provide the token to operations like `update` and `delete`. WAF uses the token to ensure that no changes have been made to the entity since you last retrieved it. If a change has been made, the update fails with a `WAFOptimisticLockException`. If this happens, perform another `get`, and use the new token returned by that operation. |

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception)

### `GetLoggingConfiguration`

- Returns the LoggingConfiguration for the specified web ACL.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.GetLoggingConfiguration`
- CLI: `aws wafv2 get-logging-configuration`
- boto3: `get_logging_configuration` (client `wafv2`)
- IAM actions: `wafv2:GetLoggingConfiguration`

Request (`GetLoggingConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 20..2048; pattern `\S` | The Amazon Resource Name (ARN) of the web ACL for which you want to get the LoggingConfiguration. |
| `LogType` | [LogType](shapes-1.md#logtype) | no |  | Used to distinguish between various logging options. Currently, there is one option.<br>Default: `WAF_LOGS` |
| `LogScope` | [LogScope](shapes-1.md#logscope) | no |  | The owner of the logging configuration, which must be set to `CUSTOMER` for the configurations that you manage.<br>The log scope `SECURITY_LAKE` indicates a configuration that is managed through Amazon Security Lake. You can use Security Lake to collect log and event data from various sources for normalization, analysis, and management. For information, see [Collecting data from Amazon Web Services services](https://docs.aws.amazon.com/security-lake/latest/userguide/internal-sources.html) in the Amazon Security Lake user guide.<br>The log scope `CLOUDWATCH_TELEMETRY_RULE_MANAGED` indicates a configuration that is managed through Amazon CloudWatch Logs for telemetry data collection and analysis. For information, see [What is Amazon CloudWatch Logs ?](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/WhatIsCloudWatchLogs.html) in the Amazon CloudWatch Logs user guide.<br>Default: `CUSTOMER` |

Response (`GetLoggingConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LoggingConfiguration` | [LoggingConfiguration](shapes-2.md#loggingconfiguration) |  | The LoggingConfiguration for the specified web ACL. |

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception)

### `GetManagedRuleSet`

- Retrieves the specified managed rule set.<br>Note:<br>This is intended for use only by vendors of managed rule sets. Vendors are Amazon Web Services and Amazon Web Services Marketplace sellers.<br>Vendors, you can use the managed rule set APIs to provide controlled rollout of your versioned managed rule group offerings for your customers. The APIs are `ListManagedRuleSets`, `GetManagedRuleSet`, `PutManagedRuleSetVersions`, and `UpdateManagedRuleSetVersionExpiryDate`.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.GetManagedRuleSet`
- CLI: `aws wafv2 get-managed-rule-set`
- boto3: `get_managed_rule_set` (client `wafv2`)
- IAM actions: `wafv2:GetManagedRuleSet`

Request (`GetManagedRuleSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `^[\w\-]+$` | The name of the managed rule set. You use this, along with the rule set ID, to identify the rule set.<br>This name is assigned to the corresponding managed rule group, which your customers can access and use. |
| `Scope` | [Scope](shapes-2.md#scope) | yes |  | Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use `CLOUDFRONT`.<br>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows:<br>- CLI - Specify the Region when you use the CloudFront scope: `--scope=CLOUDFRONT --region=us-east-1`.<br>- API and SDKs - For all calls, use the Region endpoint us-east-1. |
| `Id` | string | yes | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A unique identifier for the managed rule set. The ID is returned in the responses to commands like `list`. You provide it to operations like `get` and `update`. |

Response (`GetManagedRuleSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ManagedRuleSet` | [ManagedRuleSet](shapes-1.md#managedruleset) |  | The managed rule set that you requested. |
| `LockToken` | string | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A token used for optimistic locking. WAF returns a token to your `get` and `list` requests, to mark the state of the entity at the time of the request. To make changes to the entity associated with the token, you provide the token to operations like `update` and `delete`. WAF uses the token to ensure that no changes have been made to the entity since you last retrieved it. If a change has been made, the update fails with a `WAFOptimisticLockException`. If this happens, perform another `get`, and use the new token returned by that operation. |

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception)

### `GetMobileSdkRelease`

- Retrieves information for the specified mobile SDK release, including release notes and tags.<br>The mobile SDK is not generally available. Customers who have access to the mobile SDK can use it to establish and manage WAF tokens for use in HTTP(S) requests from a mobile device to WAF. For more information, see [WAF client application integration](https://docs.aws.amazon.com/waf/latest/developerguide/waf-application-integration.html) in the WAF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.GetMobileSdkRelease`
- CLI: `aws wafv2 get-mobile-sdk-release`
- boto3: `get_mobile_sdk_release` (client `wafv2`)
- IAM actions: `wafv2:GetMobileSdkRelease`

Request (`GetMobileSdkReleaseRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Platform` | [Platform](shapes-2.md#platform) | yes |  | The device platform. |
| `ReleaseVersion` | string | yes | length 1..64; pattern `^[\w#:\.\-/]+$` | The release version. For the latest available version, specify `LATEST`. |

Response (`GetMobileSdkReleaseResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MobileSdkRelease` | [MobileSdkRelease](shapes-2.md#mobilesdkrelease) |  | Information for a specified SDK release, including release notes and tags. |

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception)

### `GetPermissionPolicy`

- Returns the IAM policy that is attached to the specified rule group.<br>You must be the owner of the rule group to perform this operation.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.GetPermissionPolicy`
- CLI: `aws wafv2 get-permission-policy`
- boto3: `get_permission_policy` (client `wafv2`)
- IAM actions: `wafv2:GetPermissionPolicy`

Request (`GetPermissionPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 20..2048; pattern `\S` | The Amazon Resource Name (ARN) of the rule group for which you want to get the policy. |

Response (`GetPermissionPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Policy` | string | length 1..395000; pattern `\S` | The IAM policy that is attached to the specified rule group. |

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception)

### `GetRateBasedStatementManagedKeys`

- Retrieves the IP addresses that are currently blocked by a rate-based rule instance. This is only available for rate-based rules that aggregate solely on the IP address or on the forwarded IP address.<br>The maximum number of addresses that can be blocked for a single rate-based rule instance is 10,000. If more than 10,000 addresses exceed the rate limit, those with the highest rates are blocked.<br>For a rate-based rule that you've defined inside a rule group, provide the name of the rule group reference statement in your request, in addition to the rate-based rule name and the web ACL name.<br>WAF monitors web requests and manages keys independently for each unique combination of web ACL, optional rule group, and rate-based rule. For example, if you define a rate-based rule inside a rule group, and then use the rule group in a web ACL, WAF monitors web requests and manages keys for that web ACL, rule group reference statement, and rate-based rule instance. If you use the same rule group in a second web ACL, WAF monitors web requests and manages keys for this second usage completely independent of your first.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.GetRateBasedStatementManagedKeys`
- CLI: `aws wafv2 get-rate-based-statement-managed-keys`
- boto3: `get_rate_based_statement_managed_keys` (client `wafv2`)
- IAM actions: `wafv2:GetRateBasedStatementManagedKeys`

Request (`GetRateBasedStatementManagedKeysRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Scope` | [Scope](shapes-2.md#scope) | yes |  | Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use `CLOUDFRONT`.<br>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows:<br>- CLI - Specify the Region when you use the CloudFront scope: `--scope=CLOUDFRONT --region=us-east-1`.<br>- API and SDKs - For all calls, use the Region endpoint us-east-1. |
| `WebACLName` | string | yes | length 1..128; pattern `^[\w\-]+$` | The name of the web ACL. You cannot change the name of a web ACL after you create it. |
| `WebACLId` | string | yes | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | The unique identifier for the web ACL. This ID is returned in the responses to create and list commands. You provide it to operations like update and delete. |
| `RuleGroupRuleName` | string | no | length 1..128; pattern `^[\w\-]+$` | The name of the rule group reference statement in your web ACL. This is required only when you have the rate-based rule nested inside a rule group. |
| `RuleName` | string | yes | length 1..128; pattern `^[\w\-]+$` | The name of the rate-based rule to get the keys for. If you have the rule defined inside a rule group that you're using in your web ACL, also provide the name of the rule group reference statement in the request parameter `RuleGroupRuleName`. |

Response (`GetRateBasedStatementManagedKeysResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ManagedKeysIPV4` | [RateBasedStatementManagedKeysIPSet](shapes-2.md#ratebasedstatementmanagedkeysipset) |  | The keys that are of Internet Protocol version 4 (IPv4). |
| `ManagedKeysIPV6` | [RateBasedStatementManagedKeysIPSet](shapes-2.md#ratebasedstatementmanagedkeysipset) |  | The keys that are of Internet Protocol version 6 (IPv6). |

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception), [`WAFUnsupportedAggregateKeyTypeException`](shapes-2.md#wafunsupportedaggregatekeytypeexception)

### `GetRegexPatternSet`

- Retrieves the specified RegexPatternSet.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.GetRegexPatternSet`
- CLI: `aws wafv2 get-regex-pattern-set`
- boto3: `get_regex_pattern_set` (client `wafv2`)
- IAM actions: `wafv2:GetRegexPatternSet`

Request (`GetRegexPatternSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `^[\w\-]+$` | The name of the set. You cannot change the name after you create the set. |
| `Scope` | [Scope](shapes-2.md#scope) | yes |  | Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use `CLOUDFRONT`.<br>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows:<br>- CLI - Specify the Region when you use the CloudFront scope: `--scope=CLOUDFRONT --region=us-east-1`.<br>- API and SDKs - For all calls, use the Region endpoint us-east-1. |
| `Id` | string | yes | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A unique identifier for the set. This ID is returned in the responses to create and list commands. You provide it to operations like update and delete. |

Response (`GetRegexPatternSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RegexPatternSet` | [RegexPatternSet](shapes-2.md#regexpatternset) |  |  |
| `LockToken` | string | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A token used for optimistic locking. WAF returns a token to your `get` and `list` requests, to mark the state of the entity at the time of the request. To make changes to the entity associated with the token, you provide the token to operations like `update` and `delete`. WAF uses the token to ensure that no changes have been made to the entity since you last retrieved it. If a change has been made, the update fails with a `WAFOptimisticLockException`. If this happens, perform another `get`, and use the new token returned by that operation. |

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception)

### `GetRevenueStatistics`

- Retrieves ranked monetization statistics. Use the `StatisticType` parameter to specify the ranking: `TOP_SOURCES_BY_REVENUE` for top sources by revenue, or `TOP_PATHS_BY_REVENUE` for top content paths by revenue. This operation is only available for `CLOUDFRONT` scope. The maximum supported time window is 90 days. When no `CurrencyMode` filter is provided, results default to `REAL`. To retrieve test data, include a `CurrencyMode` filter with the value `TEST`.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.GetRevenueStatistics`
- CLI: `aws wafv2 get-revenue-statistics`
- boto3: `get_revenue_statistics` (client `wafv2`)
- IAM actions: `wafv2:GetRevenueStatistics`

Request (`GetRevenueStatisticsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StatisticType` | [RankingStatisticType](shapes-2.md#rankingstatistictype) | yes |  | `TOP_SOURCES_BY_REVENUE` ranks revenue from AI bot traffic, grouped by the dimension you specify in the `GroupBy` parameter (`NAME`, `CATEGORY`, `INTENT`, `ORGANIZATION`, or `WEBACL`); `GroupBy` is required for this statistic type. `TOP_PATHS_BY_REVENUE` ranks revenue by path. |
| `TimeWindow` | [TimeWindow](shapes-2.md#timewindow) | yes |  | The time range for the query. Specify start and end timestamps. |
| `Scope` | [Scope](shapes-2.md#scope) | yes |  | Specifies whether this is for a Amazon CloudFront distribution (`CLOUDFRONT`) or for a regional application (`REGIONAL`). |
| `Currency` | [Currency](shapes-1.md#currency) | yes |  | The currency for the revenue amounts in the response. |
| `GroupBy` | [GroupByType](shapes-1.md#groupbytype) | no |  | The dimension to group results by: `NAME`, `CATEGORY`, `INTENT`, `ORGANIZATION`, or `WEBACL`. Required when `StatisticType` is `TOP_SOURCES_BY_REVENUE`. Not required for `TOP_PATHS_BY_REVENUE`, where results are grouped by content path. If `StatisticType` is `TOP_SOURCES_BY_REVENUE` and `GroupBy` is omitted, the request is rejected with a `WAFInvalidParameterException`. |
| `Filters` | list<[MonetizationFilter](shapes-2.md#monetizationfilter)> | no | length 1..20 | Optional filters to narrow the results. |
| `NextMarker` | string | no | length 1..256; pattern `\S` | When you get a paginated response, this marker indicates that additional results are available. Use it in a subsequent request to retrieve the next page of results. |
| `Limit` | integer | no | range 1..100 | The maximum number of results to return. |
| `SortBy` | [RankingSortBy](shapes-2.md#rankingsortby) | no |  | The field to sort results by: `REVENUE`, `PERCENTAGE`, or `NAME`. |
| `SortOrder` | [SortOrder](shapes-2.md#sortorder) | no |  | The sort order: `ASC` for ascending or `DESC` for descending. |

Response (`GetRevenueStatisticsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SourceStatistics` | list<[SourceStatistics](shapes-2.md#sourcestatistics)> |  | Statistics for top revenue sources (AI bots). Populated when `StatisticType` is `TOP_SOURCES_BY_REVENUE`. |
| `RevenuePathStatistics` | list<[RevenuePathStatistics](shapes-2.md#revenuepathstatistics)> |  | Statistics for top revenue paths. Populated when `StatisticType` is `TOP_PATHS_BY_REVENUE`. |
| `NextMarker` | string | length 1..256; pattern `\S` | When you get a paginated response, this marker indicates that additional results are available. |

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception)

### `GetRevenueStatisticsSummary`

- Retrieves a summary of monetization revenue for the specified time window. Returns total revenue, revenue by verification tier, total settlements, and total HTTP 402 responses served. This operation is only available for `CLOUDFRONT` scope. The maximum supported time window is 90 days. When no `CurrencyMode` filter is provided, results default to `REAL`. To retrieve test data, include a `CurrencyMode` filter with the value `TEST`.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.GetRevenueStatisticsSummary`
- CLI: `aws wafv2 get-revenue-statistics-summary`
- boto3: `get_revenue_statistics_summary` (client `wafv2`)
- IAM actions: `wafv2:GetRevenueStatisticsSummary`

Request (`GetRevenueStatisticsSummaryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TimeWindow` | [TimeWindow](shapes-2.md#timewindow) | yes |  | The time range for the revenue summary query. Specify start and end timestamps. |
| `Scope` | [Scope](shapes-2.md#scope) | yes |  | Specifies whether this is for a Amazon CloudFront distribution (`CLOUDFRONT`) or for a regional application (`REGIONAL`). AI bot monetization is only available for `CLOUDFRONT` scope. |
| `Currency` | [Currency](shapes-1.md#currency) | yes |  | The currency for the revenue amounts in the response. Currently only `USDC` is supported. |
| `Filters` | list<[MonetizationFilter](shapes-2.md#monetizationfilter)> | no | length 1..20 | Optional filters to narrow the results. You can filter by source name, category, organization, intent, verified status, content path, web ACL ARN, or currency mode. |

Response (`GetRevenueStatisticsSummaryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RevenueBreakdown` | [RevenueBreakdown](shapes-2.md#revenuebreakdown) |  | The revenue breakdown summary for the specified time window and filters. |

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception)

### `GetRevenueStatisticsTimeSeries`

- Retrieves time series data for monetization revenue. Returns data points aggregated at the specified interval for the given time window. This operation is only available for `CLOUDFRONT` scope. The maximum supported time window is 90 days. When no `CurrencyMode` filter is provided, results default to `REAL`. To retrieve test data, include a `CurrencyMode` filter with the value `TEST`.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.GetRevenueStatisticsTimeSeries`
- CLI: `aws wafv2 get-revenue-statistics-time-series`
- boto3: `get_revenue_statistics_time_series` (client `wafv2`)
- IAM actions: `wafv2:GetRevenueStatisticsTimeSeries`

Request (`GetRevenueStatisticsTimeSeriesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StatisticType` | [TimeSeriesStatisticType](shapes-2.md#timeseriesstatistictype) | yes |  | The type of time series data to retrieve: `DATE_HISTOGRAM` for revenue over time, or `PAYMENT_TRAFFIC` for payment traffic patterns. |
| `TimeWindow` | [TimeWindow](shapes-2.md#timewindow) | yes |  | The time range for the query. Specify start and end timestamps. |
| `Scope` | [Scope](shapes-2.md#scope) | yes |  | Specifies whether this is for a Amazon CloudFront distribution (`CLOUDFRONT`) or for a regional application (`REGIONAL`). |
| `Interval` | [IntervalType](shapes-1.md#intervaltype) | yes |  | The time interval for aggregating data points: `MINUTELY`, `FIVE_MINUTELY`, `HOURLY`, or `DAILY`. |
| `Currency` | [Currency](shapes-1.md#currency) | yes |  | The currency for the amounts in the response. |
| `GroupBy` | [GroupByType](shapes-1.md#groupbytype) | no |  | The dimension to group results by. |
| `Filters` | list<[MonetizationFilter](shapes-2.md#monetizationfilter)> | no | length 1..20 | Optional filters to narrow the results. |
| `Limit` | integer | no | range 1..10000 | The maximum number of data points to return. Minimum: 1. Maximum: 10000. |
| `NextMarker` | string | no | length 1..256; pattern `\S` | When you get a paginated response, this marker indicates that additional results are available. |

Response (`GetRevenueStatisticsTimeSeriesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DataPoints` | list<[DataPointEntry](shapes-1.md#datapointentry)> |  | The list of time series data points. |
| `NextMarker` | string | length 1..256; pattern `\S` | When you get a paginated response, this marker indicates that additional results are available. |

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception)

### `GetRuleGroup`

- Retrieves the specified RuleGroup.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.GetRuleGroup`
- CLI: `aws wafv2 get-rule-group`
- boto3: `get_rule_group` (client `wafv2`)
- IAM actions: `wafv2:GetRuleGroup`

Request (`GetRuleGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..128; pattern `^[\w\-]+$` | The name of the rule group. You cannot change the name of a rule group after you create it. |
| `Scope` | [Scope](shapes-2.md#scope) | no |  | Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use `CLOUDFRONT`.<br>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows:<br>- CLI - Specify the Region when you use the CloudFront scope: `--scope=CLOUDFRONT --region=us-east-1`.<br>- API and SDKs - For all calls, use the Region endpoint us-east-1. |
| `Id` | string | no | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A unique identifier for the rule group. This ID is returned in the responses to create and list commands. You provide it to operations like update and delete. |
| `ARN` | string | no | length 20..2048; pattern `\S` | The Amazon Resource Name (ARN) of the entity. |

Response (`GetRuleGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RuleGroup` | [RuleGroup](shapes-3.md#rulegroup) |  |  |
| `LockToken` | string | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A token used for optimistic locking. WAF returns a token to your `get` and `list` requests, to mark the state of the entity at the time of the request. To make changes to the entity associated with the token, you provide the token to operations like `update` and `delete`. WAF uses the token to ensure that no changes have been made to the entity since you last retrieved it. If a change has been made, the update fails with a `WAFOptimisticLockException`. If this happens, perform another `get`, and use the new token returned by that operation. |

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception)

### `GetSampledRequests`

- Gets detailed information about a specified number of requests--a sample--that WAF randomly selects from among the first 5,000 requests that your Amazon Web Services resource received during a time range that you choose. You can specify a sample size of up to 500 requests, and you can specify any time range in the previous three hours.<br>`GetSampledRequests` returns a time range, which is usually the time range that you specified. However, if your resource (such as a CloudFront distribution) received 5,000 requests before the specified time range elapsed, `GetSampledRequests` returns an updated time range. This new time range indicates the actual period during which WAF selected the requests in the sample.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.GetSampledRequests`
- CLI: `aws wafv2 get-sampled-requests`
- boto3: `get_sampled_requests` (client `wafv2`)
- IAM actions: `wafv2:GetSampledRequests`

Request (`GetSampledRequestsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WebAclArn` | string | yes | length 20..2048; pattern `\S` | The Amazon resource name (ARN) of the `WebACL` for which you want a sample of requests. |
| `RuleMetricName` | string | yes | length 1..255; pattern `^[\w#:\.\-/]+$` | The metric name assigned to the `Rule` or `RuleGroup` dimension for which you want a sample of requests. |
| `Scope` | [Scope](shapes-2.md#scope) | yes |  | Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use `CLOUDFRONT`.<br>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows:<br>- CLI - Specify the Region when you use the CloudFront scope: `--scope=CLOUDFRONT --region=us-east-1`.<br>- API and SDKs - For all calls, use the Region endpoint us-east-1. |
| `TimeWindow` | [TimeWindow](shapes-2.md#timewindow) | yes |  | The start date and time and the end date and time of the range for which you want `GetSampledRequests` to return a sample of requests. You must specify the times in Coordinated Universal Time (UTC) format. UTC format includes the special designator, `Z`. For example, `"2016-09-27T14:50Z"`. You can specify any time range in the previous three hours. If you specify a start time that's earlier than three hours ago, WAF sets it to three hours ago. |
| `MaxItems` | long | yes | range 1..500 | The number of requests that you want WAF to return from among the first 5,000 requests that your Amazon Web Services resource received during the time range. If your resource received fewer requests than the value of `MaxItems`, `GetSampledRequests` returns information about all of them. |

Response (`GetSampledRequestsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SampledRequests` | list<[SampledHTTPRequest](shapes-2.md#sampledhttprequest)> |  | A complex type that contains detailed information about each of the requests in the sample. |
| `PopulationSize` | long | model default `0` | The total number of requests from which `GetSampledRequests` got a sample of `MaxItems` requests. If `PopulationSize` is less than `MaxItems`, the sample includes every request that your Amazon Web Services resource received during the specified time range. |
| `TimeWindow` | [TimeWindow](shapes-2.md#timewindow) |  | Usually, `TimeWindow` is the time range that you specified in the `GetSampledRequests` request. However, if your Amazon Web Services resource received more than 5,000 requests during the time range that you specified in the request, `GetSampledRequests` returns the time range for the first 5,000 requests. Times are in Coordinated Universal Time (UTC) format. |

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception)

### `GetTopPathStatisticsByTraffic`

- Retrieves aggregated statistics about the top URI paths accessed by bot traffic for a specified web ACL and time window. You can use this operation to analyze which paths on your web application receive the most bot traffic and identify the specific bots accessing those paths. The operation supports filtering by bot category, organization, or name, and allows you to drill down into specific path prefixes to view detailed URI-level statistics.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.GetTopPathStatisticsByTraffic`
- CLI: `aws wafv2 get-top-path-statistics-by-traffic`
- boto3: `get_top_path_statistics_by_traffic` (client `wafv2`)
- IAM actions: `wafv2:GetTopPathStatisticsByTraffic`

Request (`GetTopPathStatisticsByTrafficRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WebAclArn` | string | yes | length 20..2048; pattern `\S` | The Amazon Resource Name (ARN) of the web ACL for which you want to retrieve path statistics. |
| `Scope` | [Scope](shapes-2.md#scope) | yes |  | Specifies whether the web ACL is for an Amazon Web Services CloudFront distribution or for a regional application. A regional application can be an Application Load Balancer, an Elastic Load Balancing for Envoy proxy, an AppSync GraphQL API, an Amazon Cognito user pool, an Amazon Web Services App Runner service, or an Amazon Web Services Verified Access instance. |
| `UriPathPrefix` | string | no | length 1..512; pattern `^\/[^ ]*$` | A URI path prefix to filter the results. When you specify this parameter, the operation returns statistics for individual URIs within the specified path prefix. For example, if you specify `/api`, the response includes statistics for paths like `/api/v1/users` and `/api/v2/orders`. If you don't specify this parameter, the operation returns top-level path statistics. |
| `TimeWindow` | [TimeWindow](shapes-2.md#timewindow) | yes |  | The time window for which you want to retrieve path statistics. The time window must be within the data retention period for your web ACL. |
| `BotCategory` | string | no | length 1..256; pattern `\S` | Filters the results to include only traffic from bots in the specified category. For example, you can filter by `ai` to see only AI crawler traffic, or `search_engine` to see only search engine bot traffic. When you apply this filter, the `Source` field is populated in the response. |
| `BotOrganization` | string | no | length 1..256; pattern `\S` | Filters the results to include only traffic from bots belonging to the specified organization. For example, you can filter by `openai` or `google`. When you apply this filter, the `Source` field is populated in the response. |
| `BotName` | string | no | length 1..256; pattern `\S` | Filters the results to include only traffic from the specified bot. For example, you can filter by `gptbot` or `googlebot`. When you apply this filter, the `Source` field is populated in the response. |
| `Limit` | integer | yes | range 1..100 | The maximum number of path statistics to return. Valid values are 1 to 100. |
| `NumberOfTopTrafficBotsPerPath` | integer | yes | range 1..10 | The maximum number of top bots to include in the statistics for each path. Valid values are 1 to 10. |
| `NextMarker` | string | no | length 1..256; pattern `\S` | When you request a list of objects with a `Limit` setting, if the number of objects that are still available for retrieval exceeds the limit, WAF returns a `NextMarker` value in the response. To retrieve the next batch of objects, provide the marker from the prior call in your next request. |

Response (`GetTopPathStatisticsByTrafficResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PathStatistics` | list<[PathStatistics](shapes-2.md#pathstatistics)> |  | The list of path statistics, ordered by request count. Each entry includes the path, request count, percentage of total traffic, and the top bots accessing that path. |
| `TotalRequestCount` | long | range 0..; model default `0` | The total number of requests that match the query criteria within the specified time window. |
| `NextMarker` | string | length 1..256; pattern `\S` | When you request a list of objects with a `Limit` setting, if the number of objects that are still available for retrieval exceeds the limit, WAF returns a `NextMarker` value in the response. To retrieve the next batch of objects, provide the marker from the prior call in your next request. |
| `TopCategories` | list<[PathStatistics](shapes-2.md#pathstatistics)> |  | Category-level aggregations for visualizing bot category to path relationships. This field is only populated when no bot filters are applied to the request. Each entry includes the bot category and the paths accessed by bots in that category. |

Errors: [`WAFFeatureNotIncludedInPricingPlanException`](shapes-2.md#waffeaturenotincludedinpricingplanexception), [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception)

### `GetWebACL`

- Retrieves the specified WebACL.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.GetWebACL`
- CLI: `aws wafv2 get-web-acl`
- boto3: `get_web_acl` (client `wafv2`)
- IAM actions: `wafv2:GetWebACL`

Request (`GetWebACLRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..128; pattern `^[\w\-]+$` | The name of the web ACL. You cannot change the name of a web ACL after you create it. |
| `Scope` | [Scope](shapes-2.md#scope) | no |  | Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use `CLOUDFRONT`.<br>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows:<br>- CLI - Specify the Region when you use the CloudFront scope: `--scope=CLOUDFRONT --region=us-east-1`.<br>- API and SDKs - For all calls, use the Region endpoint us-east-1. |
| `Id` | string | no | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | The unique identifier for the web ACL. This ID is returned in the responses to create and list commands. You provide it to operations like update and delete. |
| `ARN` | string | no | length 20..2048; pattern `\S` | The Amazon Resource Name (ARN) of the web ACL that you want to retrieve. |

Response (`GetWebACLResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WebACL` | [WebACL](shapes-3.md#webacl) |  | The web ACL specification. You can modify the settings in this web ACL and use it to update this web ACL or create a new one. |
| `LockToken` | string | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A token used for optimistic locking. WAF returns a token to your `get` and `list` requests, to mark the state of the entity at the time of the request. To make changes to the entity associated with the token, you provide the token to operations like `update` and `delete`. WAF uses the token to ensure that no changes have been made to the entity since you last retrieved it. If a change has been made, the update fails with a `WAFOptimisticLockException`. If this happens, perform another `get`, and use the new token returned by that operation. |
| `ApplicationIntegrationURL` | string |  | The URL to use in SDK integrations with Amazon Web Services managed rule groups. For example, you can use the integration SDKs with the account takeover prevention managed rule group `AWSManagedRulesATPRuleSet` and the account creation fraud prevention managed rule group `AWSManagedRulesACFPRuleSet`. This is only populated if you are using a rule group in your web ACL that integrates with your applications in this way. For more information, see [WAF client application integration](https://docs.aws.amazon.com/waf/latest/developerguide/waf-application-integration.html) in the WAF Developer Guide. |

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception)

### `GetWebACLForResource`

- Retrieves the WebACL for the specified resource.<br>This call uses `GetWebACL`, to verify that your account has permission to access the retrieved web ACL. If you get an error that indicates that your account isn't authorized to perform `wafv2:GetWebACL` on the resource, that error won't be included in your CloudTrail event history.<br>For Amazon CloudFront, don't use this call. Instead, call the CloudFront action `GetDistributionConfig`. For information, see [GetDistributionConfig](https://docs.aws.amazon.com/cloudfront/latest/APIReference/API_GetDistributionConfig.html) in the Amazon CloudFront API Reference.<br>Required permissions for customer-managed IAM policies<br>This call requires permissions that are specific to the protected resource type. For details, see [Permissions for GetWebACLForResource](https://docs.aws.amazon.com/waf/latest/developerguide/security_iam_service-with-iam.html#security_iam_action-GetWebACLForResource) in the WAF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.GetWebACLForResource`
- CLI: `aws wafv2 get-web-acl-for-resource`
- boto3: `get_web_acl_for_resource` (client `wafv2`)
- IAM actions: `wafv2:GetWebACLForResource`, `appsync:GetWebACLForResource`, `elasticloadbalancing:GetLoadBalancerWebACL`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `wafv2:GetWebACL`

Request (`GetWebACLForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 20..2048; pattern `\S` | The Amazon Resource Name (ARN) of the resource whose web ACL you want to retrieve.<br>The ARN must be in one of the following formats:<br>- For an Application Load Balancer: `arn:partition:elasticloadbalancing:region:account-id:loadbalancer/app/load-balancer-name/load-balancer-id`<br>- For an Elastic Load Balancing for Envoy proxy: `arn:partition:elasticloadbalancing:region:account-id:proxy/proxy-name:proxy-id`<br>- For an Amazon API Gateway REST API: `arn:partition:apigateway:region::/restapis/api-id/stages/stage-name`<br>- For an AppSync GraphQL API: `arn:partition:appsync:region:account-id:apis/GraphQLApiId`<br>- For an Amazon Cognito user pool: `arn:partition:cognito-idp:region:account-id:userpool/user-pool-id`<br>- For an App Runner service: `arn:partition:apprunner:region:account-id:service/apprunner-service-name/apprunner-service-id`<br>- For an Amazon Web Services Verified Access instance: `arn:partition:ec2:region:account-id:verified-access-instance/instance-id`<br>- For an Amplify application: `arn:partition:amplify:region:account-id:apps/app-id`<br>- For an Amazon Web Services Amplify Gen 3 application: `arn:partition:amplifygen3:region:account-id:app/app-name`<br>- For an Amazon Bedrock AgentCore Gateway: `arn:partition:bedrock-agentcore:region:account-id:gateway/gateway-id` |

Response (`GetWebACLForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WebACL` | [WebACL](shapes-3.md#webacl) |  | The web ACL that is associated with the resource. If there is no associated resource, WAF returns a null web ACL. |

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception), [`WAFUnavailableEntityException`](shapes-2.md#wafunavailableentityexception)

### `ListAPIKeys`

- Retrieves a list of the API keys that you've defined for the specified scope.<br>API keys are required for the integration of the CAPTCHA API in your JavaScript client applications. The API lets you customize the placement and characteristics of the CAPTCHA puzzle for your end users. For more information about the CAPTCHA JavaScript integration, see [WAF client application integration](https://docs.aws.amazon.com/waf/latest/developerguide/waf-application-integration.html) in the WAF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.ListAPIKeys`
- CLI: `aws wafv2 list-api-keys`
- boto3: `list_api_keys` (client `wafv2`)
- IAM actions: `wafv2:ListAPIKeys`

Request (`ListAPIKeysRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Scope` | [Scope](shapes-2.md#scope) | yes |  | Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use `CLOUDFRONT`.<br>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows:<br>- CLI - Specify the Region when you use the CloudFront scope: `--scope=CLOUDFRONT --region=us-east-1`.<br>- API and SDKs - For all calls, use the Region endpoint us-east-1. |
| `NextMarker` | string | no | length 1..256; pattern `\S` | When you request a list of objects with a `Limit` setting, if the number of objects that are still available for retrieval exceeds the limit, WAF returns a `NextMarker` value in the response. To retrieve the next batch of objects, provide the marker from the prior call in your next request. |
| `Limit` | integer | no | range 1..100 | The maximum number of objects that you want WAF to return for this request. If more objects are available, in the response, WAF provides a `NextMarker` value that you can use in a subsequent call to get the next batch of objects. |

Response (`ListAPIKeysResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextMarker` | string | length 1..256; pattern `\S` | When you request a list of objects with a `Limit` setting, if the number of objects that are still available for retrieval exceeds the limit, WAF returns a `NextMarker` value in the response. To retrieve the next batch of objects, provide the marker from the prior call in your next request. |
| `APIKeySummaries` | list<[APIKeySummary](shapes-1.md#apikeysummary)> |  | The array of key summaries. If you specified a `Limit` in your request, this might not be the full list. |
| `ApplicationIntegrationURL` | string |  | The CAPTCHA application integration URL, for use in your JavaScript implementation. |

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFInvalidResourceException`](shapes-2.md#wafinvalidresourceexception)

### `ListAvailableManagedRuleGroupVersions`

- Returns a list of the available versions for the specified managed rule group.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.ListAvailableManagedRuleGroupVersions`
- CLI: `aws wafv2 list-available-managed-rule-group-versions`
- boto3: `list_available_managed_rule_group_versions` (client `wafv2`)
- IAM actions: `wafv2:ListAvailableManagedRuleGroupVersions`

Request (`ListAvailableManagedRuleGroupVersionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VendorName` | string | yes | length 1..128; pattern `\S` | The name of the managed rule group vendor. You use this, along with the rule group name, to identify a rule group. |
| `Name` | string | yes | length 1..128; pattern `^[\w\-]+$` | The name of the managed rule group. You use this, along with the vendor name, to identify the rule group. |
| `Scope` | [Scope](shapes-2.md#scope) | yes |  | Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use `CLOUDFRONT`.<br>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows:<br>- CLI - Specify the Region when you use the CloudFront scope: `--scope=CLOUDFRONT --region=us-east-1`.<br>- API and SDKs - For all calls, use the Region endpoint us-east-1. |
| `NextMarker` | string | no | length 1..256; pattern `\S` | When you request a list of objects with a `Limit` setting, if the number of objects that are still available for retrieval exceeds the limit, WAF returns a `NextMarker` value in the response. To retrieve the next batch of objects, provide the marker from the prior call in your next request. |
| `Limit` | integer | no | range 1..100 | The maximum number of objects that you want WAF to return for this request. If more objects are available, in the response, WAF provides a `NextMarker` value that you can use in a subsequent call to get the next batch of objects. |

Response (`ListAvailableManagedRuleGroupVersionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextMarker` | string | length 1..256; pattern `\S` | When you request a list of objects with a `Limit` setting, if the number of objects that are still available for retrieval exceeds the limit, WAF returns a `NextMarker` value in the response. To retrieve the next batch of objects, provide the marker from the prior call in your next request. |
| `Versions` | list<[ManagedRuleGroupVersion](shapes-1.md#managedrulegroupversion)> |  | The versions that are currently available for the specified managed rule group. If you specified a `Limit` in your request, this might not be the full list. |
| `CurrentDefaultVersion` | string | length 1..64; pattern `^[\w#:\.\-/]+$` | The name of the version that's currently set as the default. |

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception)

### `ListAvailableManagedRuleGroups`

- Retrieves an array of managed rule groups that are available for you to use. This list includes all Amazon Web Services Managed Rules rule groups and all of the Amazon Web Services Marketplace managed rule groups that you're subscribed to.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.ListAvailableManagedRuleGroups`
- CLI: `aws wafv2 list-available-managed-rule-groups`
- boto3: `list_available_managed_rule_groups` (client `wafv2`)
- IAM actions: `wafv2:ListAvailableManagedRuleGroups`

Request (`ListAvailableManagedRuleGroupsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Scope` | [Scope](shapes-2.md#scope) | yes |  | Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use `CLOUDFRONT`.<br>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows:<br>- CLI - Specify the Region when you use the CloudFront scope: `--scope=CLOUDFRONT --region=us-east-1`.<br>- API and SDKs - For all calls, use the Region endpoint us-east-1. |
| `NextMarker` | string | no | length 1..256; pattern `\S` | When you request a list of objects with a `Limit` setting, if the number of objects that are still available for retrieval exceeds the limit, WAF returns a `NextMarker` value in the response. To retrieve the next batch of objects, provide the marker from the prior call in your next request. |
| `Limit` | integer | no | range 1..100 | The maximum number of objects that you want WAF to return for this request. If more objects are available, in the response, WAF provides a `NextMarker` value that you can use in a subsequent call to get the next batch of objects. |

Response (`ListAvailableManagedRuleGroupsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextMarker` | string | length 1..256; pattern `\S` | When you request a list of objects with a `Limit` setting, if the number of objects that are still available for retrieval exceeds the limit, WAF returns a `NextMarker` value in the response. To retrieve the next batch of objects, provide the marker from the prior call in your next request. |
| `ManagedRuleGroups` | list<[ManagedRuleGroupSummary](shapes-1.md#managedrulegroupsummary)> |  | Array of managed rule groups that you can use. If you specified a `Limit` in your request, this might not be the full list. |

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception)

### `ListEventActors`

- Retrieves a paginated list of the event actors in your account that are associated with events in the specified time window. An event actor is a client that is associated with one or more events. The operation returns up to the top 100 event actors by event count. Results are paginated. Use the `NextMarker` value from the response to retrieve the next batch of results. Currently, this operation supports API Security Amazon Web Services Managed Rules.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.ListEventActors`
- CLI: `aws wafv2 list-event-actors`
- boto3: `list_event_actors` (client `wafv2`)
- IAM actions: `wafv2:ListEventActors`

Request (`ListEventActorsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Scope` | [Scope](shapes-2.md#scope) | yes |  | Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use `CLOUDFRONT`.<br>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows:<br>- CLI - Specify the Region when you use the CloudFront scope: `--scope=CLOUDFRONT --region=us-east-1`.<br>- API and SDKs - For all calls, use the Region endpoint us-east-1. |
| `TimeWindow` | [TimeWindow](shapes-2.md#timewindow) | yes |  | The time range for the event actors to return. The time window can't be longer than one year. |
| `SortBy` | [EventActorSortBy](shapes-1.md#eventactorsortby) | no |  | The field to sort event actors by. The only supported value is `EVENT_COUNT`. |
| `Limit` | integer | no | range 1..100 | The maximum number of event actors that you want WAF to return for this request. Valid values are 1 to 100. If more event actors are available, WAF returns a `NextMarker` value in the response that you can use in a subsequent call to get the next batch of event actors. |
| `NextMarker` | string | no | length 1..1024; pattern `\S` | When you request a list of objects with a `Limit` setting, if the number of objects that are still available for retrieval exceeds the limit, WAF returns a `NextMarker` value in the response. To retrieve the next batch of objects, provide the marker from the prior call in your next request. |

Response (`ListEventActorsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventActors` | list<[EventActorSummary](shapes-1.md#eventactorsummary)> | length 0..100 | The list of event actor summaries. |
| `NextMarker` | string | length 1..1024; pattern `\S` | When you request a list of objects with a `Limit` setting, if the number of objects that are still available for retrieval exceeds the limit, WAF returns a `NextMarker` value in the response. To retrieve the next batch of objects, provide the marker from the prior call in your next request. |

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception)

### `ListEvents`

- Retrieves a paginated list of event summaries for your account. Use this operation to monitor and investigate potential threats to the resources that your web ACLs protect. Results are paginated. Use the `NextMarker` value from the response to retrieve the next batch of results. Currently, this operation supports API Security Amazon Web Services Managed Rules.<br>You can filter the results by time window, event category, resource, and API pattern, and sort them by start time, end time, or confidence.<br>To retrieve the events for a single web ACL, use ListEventsByWebACL. To retrieve the full details of a single event, use GetEvent.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.ListEvents`
- CLI: `aws wafv2 list-events`
- boto3: `list_events` (client `wafv2`)
- IAM actions: `wafv2:ListEvents`

Request (`ListEventsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Scope` | [Scope](shapes-2.md#scope) | yes |  | Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use `CLOUDFRONT`.<br>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows:<br>- CLI - Specify the Region when you use the CloudFront scope: `--scope=CLOUDFRONT --region=us-east-1`.<br>- API and SDKs - For all calls, use the Region endpoint us-east-1. |
| `TimeWindow` | [TimeWindow](shapes-2.md#timewindow) | no |  | The time range for the events to return. If you don't specify a time window, WAF returns events from the past year. The time window can't be longer than one year. |
| `Filters` | list<[EventFilter](shapes-1.md#eventfilter)> | no | length 1..8 | Filters that narrow the results by event category or by the Amazon Resource Name (ARN) of the protected resource. You can specify up to 8 filters. |
| `ApiPatternFilters` | list<[ApiPatternFilter](shapes-1.md#apipatternfilter)> | no | length 1..20 | Filters that narrow the results to events that involve the specified API patterns. If you specify more than one API pattern filter, WAF returns the events that match any of the filters. You can specify up to 20 API pattern filters. |
| `Limit` | integer | no | range 1..20 | The maximum number of events that you want WAF to return for this request. Valid values are 1 to 20. If more events are available, WAF returns a `NextMarker` value in the response that you can use in a subsequent call to get the next batch of events. |
| `NextMarker` | string | no | length 1..1024; pattern `\S` | When you request a list of objects with a `Limit` setting, if the number of objects that are still available for retrieval exceeds the limit, WAF returns a `NextMarker` value in the response. To retrieve the next batch of objects, provide the marker from the prior call in your next request.<br>The marker is valid only for a request with the same `TimeWindow`, `Filters`, `SortBy`, and `SortOrder` settings as the request that returned it. |
| `SortOrder` | [SortOrder](shapes-2.md#sortorder) | no |  | The order in which WAF sorts the events. Valid values:<br>- `ASC` - Sort in ascending order.<br>- `DESC` - Sort in descending order. This is the default. |
| `SortBy` | [EventSortBy](shapes-1.md#eventsortby) | no |  | The field that WAF sorts the events by. Valid values:<br>- `CONFIDENCE` - Sort by the confidence level of the event detection.<br>- `END_TIME` - Sort by the time that the event ended.<br>- `START_TIME` - Sort by the time that the event started. |
| `Include` | list<[EventIncludeField](shapes-1.md#eventincludefield)> | no | length 1..10 | Additional fields to return with each event summary. By default, the response includes only the default summary fields.<br>Specify `TIMELINE` to return the timeline of each event in `ApiSecurityEventDetail$Timeline`. |

Response (`ListEventsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Events` | list<[EventDetailSummary](shapes-1.md#eventdetailsummary)> | length 0..100 | The list of event summaries. |
| `NextMarker` | string | length 1..1024; pattern `\S` | When you request a list of objects with a `Limit` setting, if the number of objects that are still available for retrieval exceeds the limit, WAF returns a `NextMarker` value in the response. To retrieve the next batch of objects, provide the marker from the prior call in your next request. |

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception)

### `ListEventsByWebACL`

- Retrieves a paginated list of event summaries for the specified web ACL. Use this operation to monitor and investigate potential threats to the resources that the web ACL protects. Results are paginated. Use the `NextMarker` value from the response to retrieve the next batch of results. Currently, this operation supports API Security Amazon Web Services Managed Rules.<br>You can filter the results by time window, event category, resource, and API pattern, and sort them by start time, end time, or confidence.<br>To retrieve the events for all of the web ACLs in your account, use ListEvents. To retrieve the full details of a single event, use GetEvent.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.ListEventsByWebACL`
- CLI: `aws wafv2 list-events-by-web-acl`
- boto3: `list_events_by_web_acl` (client `wafv2`)
- IAM actions: `wafv2:ListEventsByWebACL`

Request (`ListEventsByWebACLRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Scope` | [Scope](shapes-2.md#scope) | yes |  | Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use `CLOUDFRONT`.<br>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows:<br>- CLI - Specify the Region when you use the CloudFront scope: `--scope=CLOUDFRONT --region=us-east-1`.<br>- API and SDKs - For all calls, use the Region endpoint us-east-1. |
| `WebAclArn` | string | yes | length 20..2048; pattern `\S` | The Amazon Resource Name (ARN) of the web ACL whose events you want to retrieve. |
| `TimeWindow` | [TimeWindow](shapes-2.md#timewindow) | no |  | The time range for the events to return. If you don't specify a time window, WAF returns events from the past year. The time window can't be longer than one year. |
| `Filters` | list<[EventFilter](shapes-1.md#eventfilter)> | no | length 1..8 | Filters that narrow the results by event category or by the Amazon Resource Name (ARN) of the protected resource. You can specify up to 8 filters. |
| `ApiPatternFilters` | list<[ApiPatternFilter](shapes-1.md#apipatternfilter)> | no | length 1..20 | Filters that narrow the results to events that involve the specified API patterns. If you specify more than one API pattern filter, WAF returns the events that match any of the filters. You can specify up to 20 API pattern filters. |
| `Limit` | integer | no | range 1..20 | The maximum number of events that you want WAF to return for this request. Valid values are 1 to 20. If more events are available, WAF returns a `NextMarker` value in the response that you can use in a subsequent call to get the next batch of events. |
| `NextMarker` | string | no | length 1..1024; pattern `\S` | When you request a list of objects with a `Limit` setting, if the number of objects that are still available for retrieval exceeds the limit, WAF returns a `NextMarker` value in the response. To retrieve the next batch of objects, provide the marker from the prior call in your next request.<br>The marker is valid only for a request with the same `WebAclArn`, `TimeWindow`, `Filters`, `SortBy`, and `SortOrder` settings as the request that returned it. |
| `SortOrder` | [SortOrder](shapes-2.md#sortorder) | no |  | The order in which WAF sorts the events. Valid values:<br>- `ASC` - Sort in ascending order.<br>- `DESC` - Sort in descending order. This is the default. |
| `SortBy` | [EventSortBy](shapes-1.md#eventsortby) | no |  | The field that WAF sorts the events by. Valid values:<br>- `CONFIDENCE` - Sort by the confidence level of the event detection.<br>- `END_TIME` - Sort by the time that the event ended.<br>- `START_TIME` - Sort by the time that the event started. |
| `Include` | list<[EventIncludeField](shapes-1.md#eventincludefield)> | no | length 1..10 | Additional fields to return with each event summary. By default, the response includes only the default summary fields.<br>Specify `TIMELINE` to return the timeline of each event in `ApiSecurityEventDetail$Timeline`. |

Response (`ListEventsByWebACLResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Events` | list<[EventDetailSummary](shapes-1.md#eventdetailsummary)> | length 0..100 | The list of event summaries. |
| `NextMarker` | string | length 1..1024; pattern `\S` | When you request a list of objects with a `Limit` setting, if the number of objects that are still available for retrieval exceeds the limit, WAF returns a `NextMarker` value in the response. To retrieve the next batch of objects, provide the marker from the prior call in your next request. |

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception)

### `ListIPSets`

- Retrieves an array of IPSetSummary objects for the IP sets that you manage.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.ListIPSets`
- CLI: `aws wafv2 list-ip-sets`
- boto3: `list_ip_sets` (client `wafv2`)
- IAM actions: `wafv2:ListIPSets`

Request (`ListIPSetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Scope` | [Scope](shapes-2.md#scope) | yes |  | Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use `CLOUDFRONT`.<br>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows:<br>- CLI - Specify the Region when you use the CloudFront scope: `--scope=CLOUDFRONT --region=us-east-1`.<br>- API and SDKs - For all calls, use the Region endpoint us-east-1. |
| `NextMarker` | string | no | length 1..256; pattern `\S` | When you request a list of objects with a `Limit` setting, if the number of objects that are still available for retrieval exceeds the limit, WAF returns a `NextMarker` value in the response. To retrieve the next batch of objects, provide the marker from the prior call in your next request. |
| `Limit` | integer | no | range 1..100 | The maximum number of objects that you want WAF to return for this request. If more objects are available, in the response, WAF provides a `NextMarker` value that you can use in a subsequent call to get the next batch of objects. |

Response (`ListIPSetsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextMarker` | string | length 1..256; pattern `\S` | When you request a list of objects with a `Limit` setting, if the number of objects that are still available for retrieval exceeds the limit, WAF returns a `NextMarker` value in the response. To retrieve the next batch of objects, provide the marker from the prior call in your next request. |
| `IPSets` | list<[IPSetSummary](shapes-1.md#ipsetsummary)> |  | Array of IPSets. If you specified a `Limit` in your request, this might not be the full list. |

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception)

### `ListLoggingConfigurations`

- Retrieves an array of your LoggingConfiguration objects.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.ListLoggingConfigurations`
- CLI: `aws wafv2 list-logging-configurations`
- boto3: `list_logging_configurations` (client `wafv2`)
- IAM actions: `wafv2:ListLoggingConfigurations`

Request (`ListLoggingConfigurationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Scope` | [Scope](shapes-2.md#scope) | yes |  | Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use `CLOUDFRONT`.<br>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows:<br>- CLI - Specify the Region when you use the CloudFront scope: `--scope=CLOUDFRONT --region=us-east-1`.<br>- API and SDKs - For all calls, use the Region endpoint us-east-1. |
| `NextMarker` | string | no | length 1..256; pattern `\S` | When you request a list of objects with a `Limit` setting, if the number of objects that are still available for retrieval exceeds the limit, WAF returns a `NextMarker` value in the response. To retrieve the next batch of objects, provide the marker from the prior call in your next request. |
| `Limit` | integer | no | range 1..100 | The maximum number of objects that you want WAF to return for this request. If more objects are available, in the response, WAF provides a `NextMarker` value that you can use in a subsequent call to get the next batch of objects. |
| `LogScope` | [LogScope](shapes-1.md#logscope) | no |  | The owner of the logging configuration, which must be set to `CUSTOMER` for the configurations that you manage.<br>The log scope `SECURITY_LAKE` indicates a configuration that is managed through Amazon Security Lake. You can use Security Lake to collect log and event data from various sources for normalization, analysis, and management. For information, see [Collecting data from Amazon Web Services services](https://docs.aws.amazon.com/security-lake/latest/userguide/internal-sources.html) in the Amazon Security Lake user guide.<br>The log scope `CLOUDWATCH_TELEMETRY_RULE_MANAGED` indicates a configuration that is managed through Amazon CloudWatch Logs for telemetry data collection and analysis. For information, see [What is Amazon CloudWatch Logs ?](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/WhatIsCloudWatchLogs.html) in the Amazon CloudWatch Logs user guide.<br>Default: `CUSTOMER` |

Response (`ListLoggingConfigurationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LoggingConfigurations` | list<[LoggingConfiguration](shapes-2.md#loggingconfiguration)> |  | Array of logging configurations. If you specified a `Limit` in your request, this might not be the full list. |
| `NextMarker` | string | length 1..256; pattern `\S` | When you request a list of objects with a `Limit` setting, if the number of objects that are still available for retrieval exceeds the limit, WAF returns a `NextMarker` value in the response. To retrieve the next batch of objects, provide the marker from the prior call in your next request. |

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception)

### `ListManagedRuleSets`

- Retrieves the managed rule sets that you own.<br>Note:<br>This is intended for use only by vendors of managed rule sets. Vendors are Amazon Web Services and Amazon Web Services Marketplace sellers.<br>Vendors, you can use the managed rule set APIs to provide controlled rollout of your versioned managed rule group offerings for your customers. The APIs are `ListManagedRuleSets`, `GetManagedRuleSet`, `PutManagedRuleSetVersions`, and `UpdateManagedRuleSetVersionExpiryDate`.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.ListManagedRuleSets`
- CLI: `aws wafv2 list-managed-rule-sets`
- boto3: `list_managed_rule_sets` (client `wafv2`)
- IAM actions: `wafv2:ListManagedRuleSets`

Request (`ListManagedRuleSetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Scope` | [Scope](shapes-2.md#scope) | yes |  | Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use `CLOUDFRONT`.<br>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows:<br>- CLI - Specify the Region when you use the CloudFront scope: `--scope=CLOUDFRONT --region=us-east-1`.<br>- API and SDKs - For all calls, use the Region endpoint us-east-1. |
| `NextMarker` | string | no | length 1..256; pattern `\S` | When you request a list of objects with a `Limit` setting, if the number of objects that are still available for retrieval exceeds the limit, WAF returns a `NextMarker` value in the response. To retrieve the next batch of objects, provide the marker from the prior call in your next request. |
| `Limit` | integer | no | range 1..100 | The maximum number of objects that you want WAF to return for this request. If more objects are available, in the response, WAF provides a `NextMarker` value that you can use in a subsequent call to get the next batch of objects. |

Response (`ListManagedRuleSetsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextMarker` | string | length 1..256; pattern `\S` | When you request a list of objects with a `Limit` setting, if the number of objects that are still available for retrieval exceeds the limit, WAF returns a `NextMarker` value in the response. To retrieve the next batch of objects, provide the marker from the prior call in your next request. |
| `ManagedRuleSets` | list<[ManagedRuleSetSummary](shapes-1.md#managedrulesetsummary)> |  | Your managed rule sets. If you specified a `Limit` in your request, this might not be the full list. |

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception)

### `ListMobileSdkReleases`

- Retrieves a list of the available releases for the mobile SDK and the specified device platform.<br>The mobile SDK is not generally available. Customers who have access to the mobile SDK can use it to establish and manage WAF tokens for use in HTTP(S) requests from a mobile device to WAF. For more information, see [WAF client application integration](https://docs.aws.amazon.com/waf/latest/developerguide/waf-application-integration.html) in the WAF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.ListMobileSdkReleases`
- CLI: `aws wafv2 list-mobile-sdk-releases`
- boto3: `list_mobile_sdk_releases` (client `wafv2`)
- IAM actions: `wafv2:ListMobileSdkReleases`

Request (`ListMobileSdkReleasesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Platform` | [Platform](shapes-2.md#platform) | yes |  | The device platform to retrieve the list for. |
| `NextMarker` | string | no | length 1..256; pattern `\S` | When you request a list of objects with a `Limit` setting, if the number of objects that are still available for retrieval exceeds the limit, WAF returns a `NextMarker` value in the response. To retrieve the next batch of objects, provide the marker from the prior call in your next request. |
| `Limit` | integer | no | range 1..100 | The maximum number of objects that you want WAF to return for this request. If more objects are available, in the response, WAF provides a `NextMarker` value that you can use in a subsequent call to get the next batch of objects. |

Response (`ListMobileSdkReleasesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReleaseSummaries` | list<[ReleaseSummary](shapes-2.md#releasesummary)> |  | The high level information for the available SDK releases. If you specified a `Limit` in your request, this might not be the full list. |
| `NextMarker` | string | length 1..256; pattern `\S` | When you request a list of objects with a `Limit` setting, if the number of objects that are still available for retrieval exceeds the limit, WAF returns a `NextMarker` value in the response. To retrieve the next batch of objects, provide the marker from the prior call in your next request. |

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception)

### `ListRegexPatternSets`

- Retrieves an array of RegexPatternSetSummary objects for the regex pattern sets that you manage.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.ListRegexPatternSets`
- CLI: `aws wafv2 list-regex-pattern-sets`
- boto3: `list_regex_pattern_sets` (client `wafv2`)
- IAM actions: `wafv2:ListRegexPatternSets`

Request (`ListRegexPatternSetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Scope` | [Scope](shapes-2.md#scope) | yes |  | Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use `CLOUDFRONT`.<br>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows:<br>- CLI - Specify the Region when you use the CloudFront scope: `--scope=CLOUDFRONT --region=us-east-1`.<br>- API and SDKs - For all calls, use the Region endpoint us-east-1. |
| `NextMarker` | string | no | length 1..256; pattern `\S` | When you request a list of objects with a `Limit` setting, if the number of objects that are still available for retrieval exceeds the limit, WAF returns a `NextMarker` value in the response. To retrieve the next batch of objects, provide the marker from the prior call in your next request. |
| `Limit` | integer | no | range 1..100 | The maximum number of objects that you want WAF to return for this request. If more objects are available, in the response, WAF provides a `NextMarker` value that you can use in a subsequent call to get the next batch of objects. |

Response (`ListRegexPatternSetsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextMarker` | string | length 1..256; pattern `\S` | When you request a list of objects with a `Limit` setting, if the number of objects that are still available for retrieval exceeds the limit, WAF returns a `NextMarker` value in the response. To retrieve the next batch of objects, provide the marker from the prior call in your next request. |
| `RegexPatternSets` | list<[RegexPatternSetSummary](shapes-2.md#regexpatternsetsummary)> |  | Array of regex pattern sets. If you specified a `Limit` in your request, this might not be the full list. |

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception)

### `ListResourcesForWebACL`

- Retrieves an array of the Amazon Resource Names (ARNs) for the resources that are associated with the specified web ACL.<br>For Amazon CloudFront, don't use this call. Instead, use the CloudFront call `ListDistributionsByWebACLId`. For information, see [ListDistributionsByWebACLId](https://docs.aws.amazon.com/cloudfront/latest/APIReference/API_ListDistributionsByWebACLId.html) in the Amazon CloudFront API Reference.<br>Required permissions for customer-managed IAM policies<br>This call requires permissions that are specific to the protected resource type. For details, see [Permissions for ListResourcesForWebACL](https://docs.aws.amazon.com/waf/latest/developerguide/security_iam_service-with-iam.html#security_iam_action-ListResourcesForWebACL) in the WAF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.ListResourcesForWebACL`
- CLI: `aws wafv2 list-resources-for-web-acl`
- boto3: `list_resources_for_web_acl` (client `wafv2`)
- IAM actions: `wafv2:ListResourcesForWebACL`, `appsync:ListResourcesForWebACL`, `elasticloadbalancing:DescribeWebACLAssociation`

Request (`ListResourcesForWebACLRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WebACLArn` | string | yes | length 20..2048; pattern `\S` | The Amazon Resource Name (ARN) of the web ACL. |
| `ResourceType` | [ResourceType](shapes-2.md#resourcetype) | no |  | Retrieves the web ACLs that are used by the specified resource type.<br>For Amazon CloudFront, don't use this call. Instead, use the CloudFront call `ListDistributionsByWebACLId`. For information, see [ListDistributionsByWebACLId](https://docs.aws.amazon.com/cloudfront/latest/APIReference/API_ListDistributionsByWebACLId.html) in the Amazon CloudFront API Reference.<br>Note:<br>If you don't provide a resource type, the call uses the resource type `APPLICATION_LOAD_BALANCER`.<br>Default: `APPLICATION_LOAD_BALANCER` |

Response (`ListResourcesForWebACLResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceArns` | list<string> |  | The array of Amazon Resource Names (ARNs) of the associated resources. |

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception)

### `ListRuleGroups`

- Retrieves an array of RuleGroupSummary objects for the rule groups that you manage.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.ListRuleGroups`
- CLI: `aws wafv2 list-rule-groups`
- boto3: `list_rule_groups` (client `wafv2`)
- IAM actions: `wafv2:ListRuleGroups`

Request (`ListRuleGroupsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Scope` | [Scope](shapes-2.md#scope) | yes |  | Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use `CLOUDFRONT`.<br>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows:<br>- CLI - Specify the Region when you use the CloudFront scope: `--scope=CLOUDFRONT --region=us-east-1`.<br>- API and SDKs - For all calls, use the Region endpoint us-east-1. |
| `NextMarker` | string | no | length 1..256; pattern `\S` | When you request a list of objects with a `Limit` setting, if the number of objects that are still available for retrieval exceeds the limit, WAF returns a `NextMarker` value in the response. To retrieve the next batch of objects, provide the marker from the prior call in your next request. |
| `Limit` | integer | no | range 1..100 | The maximum number of objects that you want WAF to return for this request. If more objects are available, in the response, WAF provides a `NextMarker` value that you can use in a subsequent call to get the next batch of objects. |

Response (`ListRuleGroupsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextMarker` | string | length 1..256; pattern `\S` | When you request a list of objects with a `Limit` setting, if the number of objects that are still available for retrieval exceeds the limit, WAF returns a `NextMarker` value in the response. To retrieve the next batch of objects, provide the marker from the prior call in your next request. |
| `RuleGroups` | list<[RuleGroupSummary](shapes-2.md#rulegroupsummary)> |  | Array of rule groups. If you specified a `Limit` in your request, this might not be the full list. |

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception)

### `ListSettlementRecords`

- Retrieves individual settlement transaction records for monetization. Each record represents a single payment transaction between a client and your protected resource. This operation is only available for `CLOUDFRONT` scope. The maximum supported time window is 90 days. When no `CurrencyMode` filter is provided, results default to `REAL`. To retrieve test data, include a `CurrencyMode` filter with the value `TEST`.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.ListSettlementRecords`
- CLI: `aws wafv2 list-settlement-records`
- boto3: `list_settlement_records` (client `wafv2`)
- IAM actions: `wafv2:ListSettlementRecords`

Request (`ListSettlementRecordsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TimeWindow` | [TimeWindow](shapes-2.md#timewindow) | yes |  | The time range for the query. Specify start and end timestamps. |
| `Scope` | [Scope](shapes-2.md#scope) | yes |  | Specifies whether this is for a Amazon CloudFront distribution (`CLOUDFRONT`) or for a regional application (`REGIONAL`). |
| `Currency` | [Currency](shapes-1.md#currency) | yes |  | The currency for the amounts in the response. |
| `Filters` | list<[MonetizationFilter](shapes-2.md#monetizationfilter)> | no | length 1..20 | Optional filters to narrow the results. You can filter by payer address, status, source name, network, or other settlement fields. |
| `SortBy` | [SettlementSortBy](shapes-2.md#settlementsortby) | no |  | The field to sort settlement records by: `TIMESTAMP`, `AMOUNT`, `NAME`, or `STATUS`. |
| `SortOrder` | [SortOrder](shapes-2.md#sortorder) | no |  | The sort order: `ASC` for ascending or `DESC` for descending. |
| `Limit` | integer | no | range 1..100 | The maximum number of settlement records to return. Minimum: 1. Maximum: 100. |
| `NextMarker` | string | no | length 1..256; pattern `\S` | When you get a paginated response, this marker indicates that additional results are available. |

Response (`ListSettlementRecordsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Settlements` | list<[SettlementRecord](shapes-2.md#settlementrecord)> |  | The list of settlement records. |
| `NextMarker` | string | length 1..256; pattern `\S` | When you get a paginated response, this marker indicates that additional results are available. |

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception)

### `ListTagsForResource`

- Retrieves the TagInfoForResource for the specified resource. Tags are key:value pairs that you can use to categorize and manage your resources, for purposes like billing. For example, you might set the tag key to "customer" and the value to the customer name or ID. You can specify one or more tags to add to each Amazon Web Services resource, up to 50 tags for a resource.<br>You can tag the Amazon Web Services resources that you manage through WAF: web ACLs, rule groups, IP sets, and regex pattern sets. You can't manage or view tags through the WAF console.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.ListTagsForResource`
- CLI: `aws wafv2 list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `wafv2`)
- IAM actions: `wafv2:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextMarker` | string | no | length 1..256; pattern `\S` | When you request a list of objects with a `Limit` setting, if the number of objects that are still available for retrieval exceeds the limit, WAF returns a `NextMarker` value in the response. To retrieve the next batch of objects, provide the marker from the prior call in your next request. |
| `Limit` | integer | no | range 1..100 | The maximum number of objects that you want WAF to return for this request. If more objects are available, in the response, WAF provides a `NextMarker` value that you can use in a subsequent call to get the next batch of objects. |
| `ResourceARN` | string | yes | length 20..2048; pattern `\S` | The Amazon Resource Name (ARN) of the resource. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextMarker` | string | length 1..256; pattern `\S` | When you request a list of objects with a `Limit` setting, if the number of objects that are still available for retrieval exceeds the limit, WAF returns a `NextMarker` value in the response. To retrieve the next batch of objects, provide the marker from the prior call in your next request. |
| `TagInfoForResource` | [TagInfoForResource](shapes-2.md#taginfoforresource) |  | The collection of tagging definitions for the resource. If you specified a `Limit` in your request, this might not be the full list. |

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception), [`WAFTagOperationException`](shapes-2.md#waftagoperationexception), [`WAFTagOperationInternalErrorException`](shapes-2.md#waftagoperationinternalerrorexception)

### `ListWebACLs`

- Retrieves an array of WebACLSummary objects for the web ACLs that you manage.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.ListWebACLs`
- CLI: `aws wafv2 list-web-acls`
- boto3: `list_web_acls` (client `wafv2`)
- IAM actions: `wafv2:ListWebACLs`

Request (`ListWebACLsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Scope` | [Scope](shapes-2.md#scope) | yes |  | Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use `CLOUDFRONT`.<br>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows:<br>- CLI - Specify the Region when you use the CloudFront scope: `--scope=CLOUDFRONT --region=us-east-1`.<br>- API and SDKs - For all calls, use the Region endpoint us-east-1. |
| `NextMarker` | string | no | length 1..256; pattern `\S` | When you request a list of objects with a `Limit` setting, if the number of objects that are still available for retrieval exceeds the limit, WAF returns a `NextMarker` value in the response. To retrieve the next batch of objects, provide the marker from the prior call in your next request. |
| `Limit` | integer | no | range 1..100 | The maximum number of objects that you want WAF to return for this request. If more objects are available, in the response, WAF provides a `NextMarker` value that you can use in a subsequent call to get the next batch of objects. |

Response (`ListWebACLsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextMarker` | string | length 1..256; pattern `\S` | When you request a list of objects with a `Limit` setting, if the number of objects that are still available for retrieval exceeds the limit, WAF returns a `NextMarker` value in the response. To retrieve the next batch of objects, provide the marker from the prior call in your next request. |
| `WebACLs` | list<[WebACLSummary](shapes-3.md#webaclsummary)> |  | Array of web ACLs. If you specified a `Limit` in your request, this might not be the full list. |

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception)

### `PutLoggingConfiguration`

- Enables the specified LoggingConfiguration, to start logging from a web ACL, according to the configuration provided.<br>If you configure data protection for the web ACL, the protection applies to the data that WAF sends to the logs.<br>Note:<br>This operation completely replaces any mutable specifications that you already have for a logging configuration with the ones that you provide to this call.<br>To modify an existing logging configuration, do the following:<br>- Retrieve it by calling GetLoggingConfiguration<br>- Update its settings as needed<br>- Provide the complete logging configuration specification to this call<br>Note:<br>You can define one logging destination per web ACL.<br>You can access information about the traffic that WAF inspects using the following steps:<br>- Create your logging destination. You can use an Amazon CloudWatch Logs log group, an Amazon Simple Storage Service (Amazon S3) bucket, or an Amazon Kinesis Data Firehose.<br>The name that you give the destination must start with `aws-waf-logs-`. Depending on the type of destination, you might need to configure additional settings or permissions.<br>For configuration requirements and pricing information for each destination type, see [Logging web ACL traffic](https://docs.aws.amazon.com/waf/latest/developerguide/logging.html) in the WAF Developer Guide.<br>- Associate your logging destination to your web ACL using a `PutLoggingConfiguration` request.<br>When you successfully enable logging using a `PutLoggingConfiguration` request, WAF creates an additional role or policy that is required to write logs to the logging destination. For an Amazon CloudWatch Logs log group, WAF creates a resource policy on the log group. For an Amazon S3 bucket, WAF creates a bucket policy. For an Amazon Kinesis Data Firehose, WAF creates a service-linked role.<br>For additional information about web ACL logging, see [Logging web ACL traffic information](https://docs.aws.amazon.com/waf/latest/developerguide/logging.html) in the WAF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.PutLoggingConfiguration`
- CLI: `aws wafv2 put-logging-configuration`
- boto3: `put_logging_configuration` (client `wafv2`)
- IAM actions: `wafv2:PutLoggingConfiguration`

Request (`PutLoggingConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoggingConfiguration` | [LoggingConfiguration](shapes-2.md#loggingconfiguration) | yes |  |  |

Response (`PutLoggingConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LoggingConfiguration` | [LoggingConfiguration](shapes-2.md#loggingconfiguration) |  |  |

Errors: [`WAFFeatureNotIncludedInPricingPlanException`](shapes-2.md#waffeaturenotincludedinpricingplanexception), [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFLimitsExceededException`](shapes-2.md#waflimitsexceededexception), [`WAFLogDestinationPermissionIssueException`](shapes-2.md#waflogdestinationpermissionissueexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception), [`WAFOptimisticLockException`](shapes-2.md#wafoptimisticlockexception), [`WAFServiceLinkedRoleErrorException`](shapes-2.md#wafservicelinkedroleerrorexception)

### `PutManagedRuleSetVersions`

- Defines the versions of your managed rule set that you are offering to the customers. Customers see your offerings as managed rule groups with versioning.<br>Note:<br>This is intended for use only by vendors of managed rule sets. Vendors are Amazon Web Services and Amazon Web Services Marketplace sellers.<br>Vendors, you can use the managed rule set APIs to provide controlled rollout of your versioned managed rule group offerings for your customers. The APIs are `ListManagedRuleSets`, `GetManagedRuleSet`, `PutManagedRuleSetVersions`, and `UpdateManagedRuleSetVersionExpiryDate`.<br>Customers retrieve their managed rule group list by calling ListAvailableManagedRuleGroups. The name that you provide here for your managed rule set is the name the customer sees for the corresponding managed rule group. Customers can retrieve the available versions for a managed rule group by calling ListAvailableManagedRuleGroupVersions. You provide a rule group specification for each version. For each managed rule set, you must specify a version that you recommend using.<br>To initiate the expiration of a managed rule group version, use UpdateManagedRuleSetVersionExpiryDate.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.PutManagedRuleSetVersions`
- CLI: `aws wafv2 put-managed-rule-set-versions`
- boto3: `put_managed_rule_set_versions` (client `wafv2`)
- IAM actions: `wafv2:PutManagedRuleSetVersions`

Request (`PutManagedRuleSetVersionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `^[\w\-]+$` | The name of the managed rule set. You use this, along with the rule set ID, to identify the rule set.<br>This name is assigned to the corresponding managed rule group, which your customers can access and use. |
| `Scope` | [Scope](shapes-2.md#scope) | yes |  | Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use `CLOUDFRONT`.<br>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows:<br>- CLI - Specify the Region when you use the CloudFront scope: `--scope=CLOUDFRONT --region=us-east-1`.<br>- API and SDKs - For all calls, use the Region endpoint us-east-1. |
| `Id` | string | yes | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A unique identifier for the managed rule set. The ID is returned in the responses to commands like `list`. You provide it to operations like `get` and `update`. |
| `LockToken` | string | yes | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A token used for optimistic locking. WAF returns a token to your `get` and `list` requests, to mark the state of the entity at the time of the request. To make changes to the entity associated with the token, you provide the token to operations like `update` and `delete`. WAF uses the token to ensure that no changes have been made to the entity since you last retrieved it. If a change has been made, the update fails with a `WAFOptimisticLockException`. If this happens, perform another `get`, and use the new token returned by that operation. |
| `RecommendedVersion` | string | no | length 1..64; pattern `^[\w#:\.\-/]+$` | The version of the named managed rule group that you'd like your customers to choose, from among your version offerings. |
| `VersionsToPublish` | map<string, [VersionToPublish](shapes-2.md#versiontopublish)> | no |  | The versions of the named managed rule group that you want to offer to your customers. |

Response (`PutManagedRuleSetVersionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextLockToken` | string | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A token used for optimistic locking. WAF returns a token to your `get` and `list` requests, to mark the state of the entity at the time of the request. To make changes to the entity associated with the token, you provide the token to operations like `update` and `delete`. WAF uses the token to ensure that no changes have been made to the entity since you last retrieved it. If a change has been made, the update fails with a `WAFOptimisticLockException`. If this happens, perform another `get`, and use the new token returned by that operation. |

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception), [`WAFOptimisticLockException`](shapes-2.md#wafoptimisticlockexception)

### `PutPermissionPolicy`

- Use this to share a rule group with other accounts.<br>This action attaches an IAM policy to the specified resource. You must be the owner of the rule group to perform this operation.<br>This action is subject to the following restrictions:<br>- You can attach only one policy with each `PutPermissionPolicy` request.<br>- The ARN in the request must be a valid WAF RuleGroup ARN and the rule group must exist in the same Region.<br>- The user making the request must be the owner of the rule group.<br>If a rule group has been shared with your account, you can access it through the call `GetRuleGroup`, and you can reference it in `CreateWebACL` and `UpdateWebACL`. Rule groups that are shared with you don't appear in your WAF console rule groups listing.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.PutPermissionPolicy`
- CLI: `aws wafv2 put-permission-policy`
- boto3: `put_permission_policy` (client `wafv2`)
- IAM actions: `wafv2:PutPermissionPolicy`

Request (`PutPermissionPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 20..2048; pattern `\S` | The Amazon Resource Name (ARN) of the RuleGroup to which you want to attach the policy. |
| `Policy` | string | yes | length 1..395000; pattern `\S` | The policy to attach to the specified rule group.<br>The policy specifications must conform to the following:<br>- The policy must be composed using IAM Policy version 2012-10-17.<br>- The policy must include specifications for `Effect`, `Action`, and `Principal`.<br>- `Effect` must specify `Allow`.<br>- `Action` must specify `wafv2:CreateWebACL`, `wafv2:UpdateWebACL`, and `wafv2:PutFirewallManagerRuleGroups` and may optionally specify `wafv2:GetRuleGroup`. WAF rejects any extra actions or wildcard actions in the policy.<br>- The policy must not include a `Resource` parameter.<br>For more information, see [IAM Policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html). |

Response (`PutPermissionPolicyResponse`):

(no members)

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFInvalidPermissionPolicyException`](shapes-2.md#wafinvalidpermissionpolicyexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/wafv2/service/2019-07-29/wafv2-2019-07-29.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_wafv2.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/wafv2/2019-07-29/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/wafv2/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
