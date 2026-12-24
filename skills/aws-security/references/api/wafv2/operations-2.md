---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/wafv2/service/2019-07-29/wafv2-2019-07-29.json
---

# AWS WAFV2 operations (wafv2) (part 2/2)

## Signature / Usage

Operations of `wafv2` (sdkId `WAFV2`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `TagResource`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AWSWAF_20190729.TagResource
```

## Options / Props

### `TagResource`

- Associates tags with the specified Amazon Web Services resource. Tags are key:value pairs that you can use to categorize and manage your resources, for purposes like billing. For example, you might set the tag key to "customer" and the value to the customer name or ID. You can specify one or more tags to add to each Amazon Web Services resource, up to 50 tags for a resource.<br>You can tag the Amazon Web Services resources that you manage through WAF: web ACLs, rule groups, IP sets, and regex pattern sets. You can't manage or view tags through the WAF console.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.TagResource`
- CLI: `aws wafv2 tag-resource`
- boto3: `tag_resource` (client `wafv2`)
- IAM actions: `wafv2:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 20..2048; pattern `\S` | The Amazon Resource Name (ARN) of the resource. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | yes | length 1.. | An array of key:value pairs to associate with the resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFLimitsExceededException`](shapes-2.md#waflimitsexceededexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception), [`WAFTagOperationException`](shapes-2.md#waftagoperationexception), [`WAFTagOperationInternalErrorException`](shapes-2.md#waftagoperationinternalerrorexception)

### `UntagResource`

- Disassociates tags from an Amazon Web Services resource. Tags are key:value pairs that you can associate with Amazon Web Services resources. For example, the tag key might be "customer" and the tag value might be "companyA." You can specify one or more tags to add to each container. You can add up to 50 tags to each Amazon Web Services resource.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.UntagResource`
- CLI: `aws wafv2 untag-resource`
- boto3: `untag_resource` (client `wafv2`)
- IAM actions: `wafv2:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 20..2048; pattern `\S` | The Amazon Resource Name (ARN) of the resource. |
| `TagKeys` | list<string> | yes | length 1.. | An array of keys identifying the tags to disassociate from the resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception), [`WAFTagOperationException`](shapes-2.md#waftagoperationexception), [`WAFTagOperationInternalErrorException`](shapes-2.md#waftagoperationinternalerrorexception)

### `UpdateIPSet`

- Updates the specified IPSet.<br>Note:<br>This operation completely replaces the mutable specifications that you already have for the IP set with the ones that you provide to this call.<br>To modify an IP set, do the following:<br>- Retrieve it by calling GetIPSet<br>- Update its settings as needed<br>- Provide the complete IP set specification to this call<br>Temporary inconsistencies during updates<br>When you create or change a web ACL or other WAF resources, the changes take a small amount of time to propagate to all areas where the resources are stored. The propagation time can be from a few seconds to a number of minutes.<br>The following are examples of the temporary inconsistencies that you might notice during change propagation:<br>- After you create a web ACL, if you try to associate it with a resource, you might get an exception indicating that the web ACL is unavailable.<br>- After you add a rule group to a web ACL, the new rule group rules might be in effect in one area where the web ACL is used and not in another.<br>- After you change a rule action setting, you might see the old action in some places and the new action in others.<br>- After you add an IP address to an IP set that is in use in a blocking rule, the new address might be blocked in one area while still allowed in another.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.UpdateIPSet`
- CLI: `aws wafv2 update-ip-set`
- boto3: `update_ip_set` (client `wafv2`)
- IAM actions: `wafv2:UpdateIPSet`

Request (`UpdateIPSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `^[\w\-]+$` | The name of the IP set. You cannot change the name of an `IPSet` after you create it. |
| `Scope` | [Scope](shapes-2.md#scope) | yes |  | Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use `CLOUDFRONT`.<br>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows:<br>- CLI - Specify the Region when you use the CloudFront scope: `--scope=CLOUDFRONT --region=us-east-1`.<br>- API and SDKs - For all calls, use the Region endpoint us-east-1. |
| `Id` | string | yes | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A unique identifier for the set. This ID is returned in the responses to create and list commands. You provide it to operations like update and delete. |
| `Description` | string | no | length 1..256; pattern `^[\w+=:#@/\-,\.][\w+=:#@/\-,\.\s]+[\w+=:#@/\-,\.]$` | A description of the IP set that helps with identification. |
| `Addresses` | list<string> | yes |  | Contains an array of strings that specifies zero or more IP addresses or blocks of IP addresses that you want WAF to inspect for in incoming requests. All addresses must be specified using Classless Inter-Domain Routing (CIDR) notation. WAF supports all IPv4 and IPv6 CIDR ranges except for `/0`.<br>Example address strings:<br>- For requests that originated from the IP address 192.0.2.44, specify `192.0.2.44/32`.<br>- For requests that originated from IP addresses from 192.0.2.0 to 192.0.2.255, specify `192.0.2.0/24`.<br>- For requests that originated from the IP address 1111:0000:0000:0000:0000:0000:0000:0111, specify `1111:0000:0000:0000:0000:0000:0000:0111/128`.<br>- For requests that originated from IP addresses 1111:0000:0000:0000:0000:0000:0000:0000 to 1111:0000:0000:0000:ffff:ffff:ffff:ffff, specify `1111:0000:0000:0000:0000:0000:0000:0000/64`.<br>For more information about CIDR notation, see the Wikipedia entry [Classless Inter-Domain Routing](https://en.wikipedia.org/wiki/Classless_Inter-Domain_Routing).<br>Example JSON `Addresses` specifications:<br>- Empty array: `"Addresses": []`<br>- Array with one address: `"Addresses": ["192.0.2.44/32"]`<br>- Array with three addresses: `"Addresses": ["192.0.2.44/32", "192.0.2.0/24", "192.0.0.0/16"]`<br>- INVALID specification: `"Addresses": [""]` INVALID |
| `LockToken` | string | yes | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A token used for optimistic locking. WAF returns a token to your `get` and `list` requests, to mark the state of the entity at the time of the request. To make changes to the entity associated with the token, you provide the token to operations like `update` and `delete`. WAF uses the token to ensure that no changes have been made to the entity since you last retrieved it. If a change has been made, the update fails with a `WAFOptimisticLockException`. If this happens, perform another `get`, and use the new token returned by that operation. |

Response (`UpdateIPSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextLockToken` | string | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A token used for optimistic locking. WAF returns this token to your `update` requests. You use `NextLockToken` in the same manner as you use `LockToken`. |

Errors: [`WAFDuplicateItemException`](shapes-2.md#wafduplicateitemexception), [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFLimitsExceededException`](shapes-2.md#waflimitsexceededexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception), [`WAFOptimisticLockException`](shapes-2.md#wafoptimisticlockexception)

### `UpdateManagedRuleSetVersionExpiryDate`

- Updates the expiration information for your managed rule set. Use this to initiate the expiration of a managed rule group version. After you initiate expiration for a version, WAF excludes it from the response to ListAvailableManagedRuleGroupVersions for the managed rule group.<br>Note:<br>This is intended for use only by vendors of managed rule sets. Vendors are Amazon Web Services and Amazon Web Services Marketplace sellers.<br>Vendors, you can use the managed rule set APIs to provide controlled rollout of your versioned managed rule group offerings for your customers. The APIs are `ListManagedRuleSets`, `GetManagedRuleSet`, `PutManagedRuleSetVersions`, and `UpdateManagedRuleSetVersionExpiryDate`.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.UpdateManagedRuleSetVersionExpiryDate`
- CLI: `aws wafv2 update-managed-rule-set-version-expiry-date`
- boto3: `update_managed_rule_set_version_expiry_date` (client `wafv2`)
- IAM actions: `wafv2:UpdateManagedRuleSetVersionExpiryDate`

Request (`UpdateManagedRuleSetVersionExpiryDateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `^[\w\-]+$` | The name of the managed rule set. You use this, along with the rule set ID, to identify the rule set.<br>This name is assigned to the corresponding managed rule group, which your customers can access and use. |
| `Scope` | [Scope](shapes-2.md#scope) | yes |  | Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use `CLOUDFRONT`.<br>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows:<br>- CLI - Specify the Region when you use the CloudFront scope: `--scope=CLOUDFRONT --region=us-east-1`.<br>- API and SDKs - For all calls, use the Region endpoint us-east-1. |
| `Id` | string | yes | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A unique identifier for the managed rule set. The ID is returned in the responses to commands like `list`. You provide it to operations like `get` and `update`. |
| `LockToken` | string | yes | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A token used for optimistic locking. WAF returns a token to your `get` and `list` requests, to mark the state of the entity at the time of the request. To make changes to the entity associated with the token, you provide the token to operations like `update` and `delete`. WAF uses the token to ensure that no changes have been made to the entity since you last retrieved it. If a change has been made, the update fails with a `WAFOptimisticLockException`. If this happens, perform another `get`, and use the new token returned by that operation. |
| `VersionToExpire` | string | yes | length 1..64; pattern `^[\w#:\.\-/]+$` | The version that you want to remove from your list of offerings for the named managed rule group. |
| `ExpiryTimestamp` | timestamp | yes |  | The time that you want the version to expire.<br>Times are in Coordinated Universal Time (UTC) format. UTC format includes the special designator, Z. For example, "2016-09-27T14:50Z". |

Response (`UpdateManagedRuleSetVersionExpiryDateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ExpiringVersion` | string | length 1..64; pattern `^[\w#:\.\-/]+$` | The version that is set to expire. |
| `ExpiryTimestamp` | timestamp |  | The time that the version will expire.<br>Times are in Coordinated Universal Time (UTC) format. UTC format includes the special designator, Z. For example, "2016-09-27T14:50Z". |
| `NextLockToken` | string | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A token used for optimistic locking. WAF returns a token to your `get` and `list` requests, to mark the state of the entity at the time of the request. To make changes to the entity associated with the token, you provide the token to operations like `update` and `delete`. WAF uses the token to ensure that no changes have been made to the entity since you last retrieved it. If a change has been made, the update fails with a `WAFOptimisticLockException`. If this happens, perform another `get`, and use the new token returned by that operation. |

Errors: [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception), [`WAFOptimisticLockException`](shapes-2.md#wafoptimisticlockexception)

### `UpdateRegexPatternSet`

- Updates the specified RegexPatternSet.<br>Note:<br>This operation completely replaces the mutable specifications that you already have for the regex pattern set with the ones that you provide to this call.<br>To modify a regex pattern set, do the following:<br>- Retrieve it by calling GetRegexPatternSet<br>- Update its settings as needed<br>- Provide the complete regex pattern set specification to this call<br>Temporary inconsistencies during updates<br>When you create or change a web ACL or other WAF resources, the changes take a small amount of time to propagate to all areas where the resources are stored. The propagation time can be from a few seconds to a number of minutes.<br>The following are examples of the temporary inconsistencies that you might notice during change propagation:<br>- After you create a web ACL, if you try to associate it with a resource, you might get an exception indicating that the web ACL is unavailable.<br>- After you add a rule group to a web ACL, the new rule group rules might be in effect in one area where the web ACL is used and not in another.<br>- After you change a rule action setting, you might see the old action in some places and the new action in others.<br>- After you add an IP address to an IP set that is in use in a blocking rule, the new address might be blocked in one area while still allowed in another.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.UpdateRegexPatternSet`
- CLI: `aws wafv2 update-regex-pattern-set`
- boto3: `update_regex_pattern_set` (client `wafv2`)
- IAM actions: `wafv2:UpdateRegexPatternSet`

Request (`UpdateRegexPatternSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `^[\w\-]+$` | The name of the set. You cannot change the name after you create the set. |
| `Scope` | [Scope](shapes-2.md#scope) | yes |  | Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use `CLOUDFRONT`.<br>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows:<br>- CLI - Specify the Region when you use the CloudFront scope: `--scope=CLOUDFRONT --region=us-east-1`.<br>- API and SDKs - For all calls, use the Region endpoint us-east-1. |
| `Id` | string | yes | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A unique identifier for the set. This ID is returned in the responses to create and list commands. You provide it to operations like update and delete. |
| `Description` | string | no | length 1..256; pattern `^[\w+=:#@/\-,\.][\w+=:#@/\-,\.\s]+[\w+=:#@/\-,\.]$` | A description of the set that helps with identification. |
| `RegularExpressionList` | list<[Regex](shapes-2.md#regex)> | yes |  |  |
| `LockToken` | string | yes | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A token used for optimistic locking. WAF returns a token to your `get` and `list` requests, to mark the state of the entity at the time of the request. To make changes to the entity associated with the token, you provide the token to operations like `update` and `delete`. WAF uses the token to ensure that no changes have been made to the entity since you last retrieved it. If a change has been made, the update fails with a `WAFOptimisticLockException`. If this happens, perform another `get`, and use the new token returned by that operation. |

Response (`UpdateRegexPatternSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextLockToken` | string | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A token used for optimistic locking. WAF returns this token to your `update` requests. You use `NextLockToken` in the same manner as you use `LockToken`. |

Errors: [`WAFDuplicateItemException`](shapes-2.md#wafduplicateitemexception), [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFLimitsExceededException`](shapes-2.md#waflimitsexceededexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception), [`WAFOptimisticLockException`](shapes-2.md#wafoptimisticlockexception)

### `UpdateRuleGroup`

- Updates the specified RuleGroup.<br>Note:<br>This operation completely replaces the mutable specifications that you already have for the rule group with the ones that you provide to this call.<br>To modify a rule group, do the following:<br>- Retrieve it by calling GetRuleGroup<br>- Update its settings as needed<br>- Provide the complete rule group specification to this call<br>A rule group defines a collection of rules to inspect and control web requests that you can use in a WebACL. When you create a rule group, you define an immutable capacity limit. If you update a rule group, you must stay within the capacity. This allows others to reuse the rule group with confidence in its capacity requirements.<br>Temporary inconsistencies during updates<br>When you create or change a web ACL or other WAF resources, the changes take a small amount of time to propagate to all areas where the resources are stored. The propagation time can be from a few seconds to a number of minutes.<br>The following are examples of the temporary inconsistencies that you might notice during change propagation:<br>- After you create a web ACL, if you try to associate it with a resource, you might get an exception indicating that the web ACL is unavailable.<br>- After you add a rule group to a web ACL, the new rule group rules might be in effect in one area where the web ACL is used and not in another.<br>- After you change a rule action setting, you might see the old action in some places and the new action in others.<br>- After you add an IP address to an IP set that is in use in a blocking rule, the new address might be blocked in one area while still allowed in another.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.UpdateRuleGroup`
- CLI: `aws wafv2 update-rule-group`
- boto3: `update_rule_group` (client `wafv2`)
- IAM actions: `wafv2:UpdateRuleGroup`

Request (`UpdateRuleGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `^[\w\-]+$` | The name of the rule group. You cannot change the name of a rule group after you create it. |
| `Scope` | [Scope](shapes-2.md#scope) | yes |  | Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use `CLOUDFRONT`.<br>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows:<br>- CLI - Specify the Region when you use the CloudFront scope: `--scope=CLOUDFRONT --region=us-east-1`.<br>- API and SDKs - For all calls, use the Region endpoint us-east-1. |
| `Id` | string | yes | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A unique identifier for the rule group. This ID is returned in the responses to create and list commands. You provide it to operations like update and delete. |
| `Description` | string | no | length 1..256; pattern `^[\w+=:#@/\-,\.][\w+=:#@/\-,\.\s]+[\w+=:#@/\-,\.]$` | A description of the rule group that helps with identification. |
| `Rules` | list<[Rule](shapes-3.md#rule)> | no |  | The Rule statements used to identify the web requests that you want to manage. Each rule includes one top-level statement that WAF uses to identify matching web requests, and parameters that govern how WAF handles them. |
| `VisibilityConfig` | [VisibilityConfig](shapes-2.md#visibilityconfig) | yes |  | Defines and enables Amazon CloudWatch metrics and web request sample collection. |
| `LockToken` | string | yes | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A token used for optimistic locking. WAF returns a token to your `get` and `list` requests, to mark the state of the entity at the time of the request. To make changes to the entity associated with the token, you provide the token to operations like `update` and `delete`. WAF uses the token to ensure that no changes have been made to the entity since you last retrieved it. If a change has been made, the update fails with a `WAFOptimisticLockException`. If this happens, perform another `get`, and use the new token returned by that operation. |
| `CustomResponseBodies` | map<string, [CustomResponseBody](shapes-2.md#customresponsebody)> | no | length 1.. | A map of custom response keys and content bodies. When you create a rule with a block action, you can send a custom response to the web request. You define these for the rule group, and then use them in the rules that you define in the rule group.<br>For information about customizing web requests and responses, see [Customizing web requests and responses in WAF](https://docs.aws.amazon.com/waf/latest/developerguide/waf-custom-request-response.html) in the WAF Developer Guide.<br>For information about the limits on count and size for custom request and response settings, see [WAF quotas](https://docs.aws.amazon.com/waf/latest/developerguide/limits.html) in the WAF Developer Guide. |
| `MonetizationConfig` | [MonetizationConfig](shapes-2.md#monetizationconfig) | no |  | The monetization configuration for the rule group. Provide this when any rule in the rule group uses the `Monetize` action. |

Response (`UpdateRuleGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextLockToken` | string | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A token used for optimistic locking. WAF returns this token to your `update` requests. You use `NextLockToken` in the same manner as you use `LockToken`. |

Errors: [`WAFConfigurationWarningException`](shapes-2.md#wafconfigurationwarningexception), [`WAFDuplicateItemException`](shapes-2.md#wafduplicateitemexception), [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFLimitsExceededException`](shapes-2.md#waflimitsexceededexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception), [`WAFOptimisticLockException`](shapes-2.md#wafoptimisticlockexception), [`WAFSubscriptionNotFoundException`](shapes-2.md#wafsubscriptionnotfoundexception), [`WAFUnavailableEntityException`](shapes-2.md#wafunavailableentityexception)

### `UpdateWebACL`

- Updates the specified WebACL. While updating a web ACL, WAF provides continuous coverage to the resources that you have associated with the web ACL.<br>Note:<br>This operation completely replaces the mutable specifications that you already have for the web ACL with the ones that you provide to this call.<br>To modify a web ACL, do the following:<br>- Retrieve it by calling GetWebACL<br>- Update its settings as needed<br>- Provide the complete web ACL specification to this call<br>A web ACL defines a collection of rules to use to inspect and control web requests. Each rule has a statement that defines what to look for in web requests and an action that WAF applies to requests that match the statement. In the web ACL, you assign a default action to take (allow, block) for any request that does not match any of the rules. The rules in a web ACL can be a combination of the types Rule, RuleGroup, and managed rule group. You can associate a web ACL with one or more Amazon Web Services resources to protect. The resource types include Amazon CloudFront distribution, Amazon API Gateway REST API, Application Load Balancer, Elastic Load Balancing for Envoy proxy, AppSync GraphQL API, Amazon Cognito user pool, App Runner service, Amplify application, Amazon Web Services Amplify Gen 3 application, Amazon Web Services Verified Access instance, and Amazon Bedrock AgentCore Gateway.<br>Temporary inconsistencies during updates<br>When you create or change a web ACL or other WAF resources, the changes take a small amount of time to propagate to all areas where the resources are stored. The propagation time can be from a few seconds to a number of minutes.<br>The following are examples of the temporary inconsistencies that you might notice during change propagation:<br>- After you create a web ACL, if you try to associate it with a resource, you might get an exception indicating that the web ACL is unavailable.<br>- After you add a rule group to a web ACL, the new rule group rules might be in effect in one area where the web ACL is used and not in another.<br>- After you change a rule action setting, you might see the old action in some places and the new action in others.<br>- After you add an IP address to an IP set that is in use in a blocking rule, the new address might be blocked in one area while still allowed in another.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_20190729.UpdateWebACL`
- CLI: `aws wafv2 update-web-acl`
- boto3: `update_web_acl` (client `wafv2`)
- IAM actions: `wafv2:UpdateWebACL`, `iam:PassRole`

Request (`UpdateWebACLRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `^[\w\-]+$` | The name of the web ACL. You cannot change the name of a web ACL after you create it. |
| `Scope` | [Scope](shapes-2.md#scope) | yes |  | Specifies whether this is for a global resource type, such as a Amazon CloudFront distribution. For an Amplify or Amazon Web Services Amplify Gen 3 application, use `CLOUDFRONT`.<br>To work with CloudFront, you must also specify the Region US East (N. Virginia) as follows:<br>- CLI - Specify the Region when you use the CloudFront scope: `--scope=CLOUDFRONT --region=us-east-1`.<br>- API and SDKs - For all calls, use the Region endpoint us-east-1. |
| `Id` | string | yes | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | The unique identifier for the web ACL. This ID is returned in the responses to create and list commands. You provide it to operations like update and delete. |
| `DefaultAction` | [DefaultAction](shapes-1.md#defaultaction) | yes |  | The action to perform if none of the `Rules` contained in the `WebACL` match. |
| `Description` | string | no | length 1..256; pattern `^[\w+=:#@/\-,\.][\w+=:#@/\-,\.\s]+[\w+=:#@/\-,\.]$` | A description of the web ACL that helps with identification. |
| `Rules` | list<[Rule](shapes-3.md#rule)> | no |  | The Rule statements used to identify the web requests that you want to manage. Each rule includes one top-level statement that WAF uses to identify matching web requests, and parameters that govern how WAF handles them. |
| `VisibilityConfig` | [VisibilityConfig](shapes-2.md#visibilityconfig) | yes |  | Defines and enables Amazon CloudWatch metrics and web request sample collection. |
| `DataProtectionConfig` | [DataProtectionConfig](shapes-1.md#dataprotectionconfig) | no |  | Specifies data protection to apply to the web request data for the web ACL. This is a web ACL level data protection option.<br>The data protection that you configure for the web ACL alters the data that's available for any other data collection activity, including your WAF logging destinations, web ACL request sampling, and Amazon Security Lake data collection and management. Your other option for data protection is in the logging configuration, which only affects logging. |
| `LockToken` | string | yes | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A token used for optimistic locking. WAF returns a token to your `get` and `list` requests, to mark the state of the entity at the time of the request. To make changes to the entity associated with the token, you provide the token to operations like `update` and `delete`. WAF uses the token to ensure that no changes have been made to the entity since you last retrieved it. If a change has been made, the update fails with a `WAFOptimisticLockException`. If this happens, perform another `get`, and use the new token returned by that operation. |
| `CustomResponseBodies` | map<string, [CustomResponseBody](shapes-2.md#customresponsebody)> | no | length 1.. | A map of custom response keys and content bodies. When you create a rule with a block action, you can send a custom response to the web request. You define these for the web ACL, and then use them in the rules and default actions that you define in the web ACL.<br>For information about customizing web requests and responses, see [Customizing web requests and responses in WAF](https://docs.aws.amazon.com/waf/latest/developerguide/waf-custom-request-response.html) in the WAF Developer Guide.<br>For information about the limits on count and size for custom request and response settings, see [WAF quotas](https://docs.aws.amazon.com/waf/latest/developerguide/limits.html) in the WAF Developer Guide. |
| `CaptchaConfig` | [CaptchaConfig](shapes-1.md#captchaconfig) | no |  | Specifies how WAF should handle `CAPTCHA` evaluations for rules that don't have their own `CaptchaConfig` settings. If you don't specify this, WAF uses its default settings for `CaptchaConfig`. |
| `ChallengeConfig` | [ChallengeConfig](shapes-1.md#challengeconfig) | no |  | Specifies how WAF should handle challenge evaluations for rules that don't have their own `ChallengeConfig` settings. If you don't specify this, WAF uses its default settings for `ChallengeConfig`. |
| `TokenDomains` | list<string> | no |  | Specifies the domains that WAF should accept in a web request token. This enables the use of tokens across multiple protected websites. When WAF provides a token, it uses the domain of the Amazon Web Services resource that the web ACL is protecting. If you don't specify a list of token domains, WAF accepts tokens only for the domain of the protected resource. With a token domain list, WAF accepts the resource's host domain plus all domains in the token domain list, including their prefixed subdomains.<br>Example JSON: `"TokenDomains": { "mywebsite.com", "myotherwebsite.com" }`<br>Public suffixes aren't allowed. For example, you can't use `gov.au` or `co.uk` as token domains. |
| `AssociationConfig` | [AssociationConfig](shapes-2.md#associationconfig) | no |  | Specifies custom configurations for the associations between the web ACL and protected resources.<br>Use this to customize the maximum size of the request body that your protected resources forward to WAF for inspection. You can customize this setting for Application Load Balancer, CloudFront, API Gateway, Amazon Cognito, App Runner, Verified Access, or Elastic Load Balancing for Envoy resources. The default setting is 8 KB (8,192 bytes) for Application Load Balancer and 16 KB (16,384 bytes) for the other resource types.<br>Note:<br>You are charged additional fees when your protected resources forward body sizes that are larger than the default. For more information, see [WAF Pricing](http://aws.amazon.com/waf/pricing/).<br>For AppSync, the limit is fixed at 8 KB (8,192 bytes).<br>You can also use this to have your CloudFront distributions insert the WAF challenge JavaScript SDK into the HTML responses that they return. For more information, see the `ChallengeJavascriptSdkInjection` setting. |
| `OnSourceDDoSProtectionConfig` | [OnSourceDDoSProtectionConfig](shapes-2.md#onsourceddosprotectionconfig) | no |  | Specifies the type of DDoS protection to apply to web request data for a web ACL. For most scenarios, it is recommended to use the default protection level, `ACTIVE_UNDER_DDOS`. If a web ACL is associated with multiple Application Load Balancers, the changes you make to DDoS protection in that web ACL will apply to all associated Application Load Balancers. |
| `ApplicationConfig` | [ApplicationConfig](shapes-1.md#applicationconfig) | no |  | Configures the ability for the WAF console to store and retrieve application attributes. Application attributes help WAF give recommendations for protection packs.<br>When using `UpdateWebACL`, `ApplicationConfig` follows these rules:<br>- If you omit `ApplicationConfig` from the request, all existing entries in the web ACL are retained.<br>- If you include `ApplicationConfig`, entries must match the existing values exactly. Any attempt to modify existing entries will result in an error. |
| `MonetizationConfig` | [MonetizationConfig](shapes-2.md#monetizationconfig) | no |  | The monetization configuration for the web ACL. Provide this when any rule in the web ACL uses the `Monetize` action. |
| `AnalyticsConfig` | [AnalyticsConfig](shapes-1.md#analyticsconfig) | no |  | Specifies the security analytics configuration for the web ACL. For more information, see AnalyticsConfig. |

Response (`UpdateWebACLResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextLockToken` | string | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A token used for optimistic locking. WAF returns this token to your `update` requests. You use `NextLockToken` in the same manner as you use `LockToken`. |

Errors: [`WAFConfigurationWarningException`](shapes-2.md#wafconfigurationwarningexception), [`WAFDuplicateItemException`](shapes-2.md#wafduplicateitemexception), [`WAFExpiredManagedRuleGroupVersionException`](shapes-2.md#wafexpiredmanagedrulegroupversionexception), [`WAFFeatureNotIncludedInPricingPlanException`](shapes-2.md#waffeaturenotincludedinpricingplanexception), [`WAFInternalErrorException`](shapes-2.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-2.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-2.md#wafinvalidparameterexception), [`WAFInvalidResourceException`](shapes-2.md#wafinvalidresourceexception), [`WAFLimitsExceededException`](shapes-2.md#waflimitsexceededexception), [`WAFNonexistentItemException`](shapes-2.md#wafnonexistentitemexception), [`WAFOptimisticLockException`](shapes-2.md#wafoptimisticlockexception), [`WAFSubscriptionNotFoundException`](shapes-2.md#wafsubscriptionnotfoundexception), [`WAFUnavailableEntityException`](shapes-2.md#wafunavailableentityexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/wafv2/service/2019-07-29/wafv2-2019-07-29.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_wafv2.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/wafv2/2019-07-29/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/wafv2/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
