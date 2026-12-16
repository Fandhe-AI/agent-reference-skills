---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/waf-regional/service/2016-11-28/waf-regional-2016-11-28.json
---

# AWS WAF Regional operations (waf-regional) (part 2/2)

## Signature / Usage

Operations of `waf-regional` (sdkId `WAF Regional`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `ListRegexMatchSets`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Returns an array of RegexMatchSetSummary objects.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.ListRegexMatchSets`
- CLI: `aws waf-regional list-regex-match-sets`
- boto3: `list_regex_match_sets` (client `waf-regional`)
- IAM actions: `waf-regional:ListRegexMatchSets`

Request (`ListRegexMatchSetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextMarker` | string | no | length 1..1224; pattern `\S` | If you specify a value for `Limit` and you have more `RegexMatchSet` objects than the value of `Limit`, AWS WAF returns a `NextMarker` value in the response that allows you to list another group of `ByteMatchSets`. For the second and subsequent `ListRegexMatchSets` requests, specify the value of `NextMarker` from the previous response to get information about another batch of `RegexMatchSet` objects. |
| `Limit` | integer | no | range 0..100; model default `0` | Specifies the number of `RegexMatchSet` objects that you want AWS WAF to return for this request. If you have more `RegexMatchSet` objects than the number you specify for `Limit`, the response includes a `NextMarker` value that you can use to get another batch of `RegexMatchSet` objects. |

Response (`ListRegexMatchSetsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextMarker` | string | length 1..1224; pattern `\S` | If you have more `RegexMatchSet` objects than the number that you specified for `Limit` in the request, the response includes a `NextMarker` value. To list more `RegexMatchSet` objects, submit another `ListRegexMatchSets` request, and specify the `NextMarker` value from the response in the `NextMarker` value in the next request. |
| `RegexMatchSets` | list<[RegexMatchSetSummary](shapes-1.md#regexmatchsetsummary)> |  | An array of RegexMatchSetSummary objects. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception)

### `ListRegexPatternSets`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Returns an array of RegexPatternSetSummary objects.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.ListRegexPatternSets`
- CLI: `aws waf-regional list-regex-pattern-sets`
- boto3: `list_regex_pattern_sets` (client `waf-regional`)
- IAM actions: `waf-regional:ListRegexPatternSets`

Request (`ListRegexPatternSetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextMarker` | string | no | length 1..1224; pattern `\S` | If you specify a value for `Limit` and you have more `RegexPatternSet` objects than the value of `Limit`, AWS WAF returns a `NextMarker` value in the response that allows you to list another group of `RegexPatternSet` objects. For the second and subsequent `ListRegexPatternSets` requests, specify the value of `NextMarker` from the previous response to get information about another batch of `RegexPatternSet` objects. |
| `Limit` | integer | no | range 0..100; model default `0` | Specifies the number of `RegexPatternSet` objects that you want AWS WAF to return for this request. If you have more `RegexPatternSet` objects than the number you specify for `Limit`, the response includes a `NextMarker` value that you can use to get another batch of `RegexPatternSet` objects. |

Response (`ListRegexPatternSetsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextMarker` | string | length 1..1224; pattern `\S` | If you have more `RegexPatternSet` objects than the number that you specified for `Limit` in the request, the response includes a `NextMarker` value. To list more `RegexPatternSet` objects, submit another `ListRegexPatternSets` request, and specify the `NextMarker` value from the response in the `NextMarker` value in the next request. |
| `RegexPatternSets` | list<[RegexPatternSetSummary](shapes-1.md#regexpatternsetsummary)> |  | An array of RegexPatternSetSummary objects. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception)

### `ListResourcesForWebACL`

- Note:<br>This is AWS WAF Classic Regional documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Returns an array of resources associated with the specified web ACL.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.ListResourcesForWebACL`
- CLI: `aws waf-regional list-resources-for-web-acl`
- boto3: `list_resources_for_web_acl` (client `waf-regional`)
- IAM actions: `waf-regional:ListResourcesForWebACL`

Request (`ListResourcesForWebACLRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WebACLId` | string | yes | length 1..128; pattern `\S` | The unique identifier (ID) of the web ACL for which to list the associated resources. |
| `ResourceType` | [ResourceType](shapes-1.md#resourcetype) | no |  | The type of resource to list, either an application load balancer or Amazon API Gateway. |

Response (`ListResourcesForWebACLResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceArns` | list<string> |  | An array of ARNs (Amazon Resource Names) of the resources associated with the specified web ACL. An array with zero elements is returned if there are no resources associated with the web ACL. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception), [`WAFInvalidParameterException`](shapes-1.md#wafinvalidparameterexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception)

### `ListRuleGroups`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Returns an array of RuleGroup objects.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.ListRuleGroups`
- CLI: `aws waf-regional list-rule-groups`
- boto3: `list_rule_groups` (client `waf-regional`)
- IAM actions: `waf-regional:ListRuleGroups`

Request (`ListRuleGroupsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextMarker` | string | no | length 1..1224; pattern `\S` | If you specify a value for `Limit` and you have more `RuleGroups` than the value of `Limit`, AWS WAF returns a `NextMarker` value in the response that allows you to list another group of `RuleGroups`. For the second and subsequent `ListRuleGroups` requests, specify the value of `NextMarker` from the previous response to get information about another batch of `RuleGroups`. |
| `Limit` | integer | no | range 0..100; model default `0` | Specifies the number of `RuleGroups` that you want AWS WAF to return for this request. If you have more `RuleGroups` than the number that you specify for `Limit`, the response includes a `NextMarker` value that you can use to get another batch of `RuleGroups`. |

Response (`ListRuleGroupsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextMarker` | string | length 1..1224; pattern `\S` | If you have more `RuleGroups` than the number that you specified for `Limit` in the request, the response includes a `NextMarker` value. To list more `RuleGroups`, submit another `ListRuleGroups` request, and specify the `NextMarker` value from the response in the `NextMarker` value in the next request. |
| `RuleGroups` | list<[RuleGroupSummary](shapes-1.md#rulegroupsummary)> |  | An array of RuleGroup objects. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception)

### `ListRules`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Returns an array of RuleSummary objects.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.ListRules`
- CLI: `aws waf-regional list-rules`
- boto3: `list_rules` (client `waf-regional`)
- IAM actions: `waf-regional:ListRules`

Request (`ListRulesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextMarker` | string | no | length 1..1224; pattern `\S` | If you specify a value for `Limit` and you have more `Rules` than the value of `Limit`, AWS WAF returns a `NextMarker` value in the response that allows you to list another group of `Rules`. For the second and subsequent `ListRules` requests, specify the value of `NextMarker` from the previous response to get information about another batch of `Rules`. |
| `Limit` | integer | no | range 0..100; model default `0` | Specifies the number of `Rules` that you want AWS WAF to return for this request. If you have more `Rules` than the number that you specify for `Limit`, the response includes a `NextMarker` value that you can use to get another batch of `Rules`. |

Response (`ListRulesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextMarker` | string | length 1..1224; pattern `\S` | If you have more `Rules` than the number that you specified for `Limit` in the request, the response includes a `NextMarker` value. To list more `Rules`, submit another `ListRules` request, and specify the `NextMarker` value from the response in the `NextMarker` value in the next request. |
| `Rules` | list<[RuleSummary](shapes-1.md#rulesummary)> |  | An array of RuleSummary objects. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception)

Example from the model (`smithy.api#examples` of `ListRules`, lines 8069-8083 of the model file, verbatim): To list rules

```json
          {
            "title": "To list rules",
            "documentation": "The following example returns an array of up to 100 rules.",
            "input": {
              "Limit": 100
            },
            "output": {
              "Rules": [
                {
                  "Name": "WAFByteHeaderRule",
                  "RuleId": "WAFRule-1-Example"
                }
              ]
            }
          }
```

### `ListSizeConstraintSets`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Returns an array of SizeConstraintSetSummary objects.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.ListSizeConstraintSets`
- CLI: `aws waf-regional list-size-constraint-sets`
- boto3: `list_size_constraint_sets` (client `waf-regional`)
- IAM actions: `waf-regional:ListSizeConstraintSets`

Request (`ListSizeConstraintSetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextMarker` | string | no | length 1..1224; pattern `\S` | If you specify a value for `Limit` and you have more `SizeConstraintSets` than the value of `Limit`, AWS WAF returns a `NextMarker` value in the response that allows you to list another group of `SizeConstraintSets`. For the second and subsequent `ListSizeConstraintSets` requests, specify the value of `NextMarker` from the previous response to get information about another batch of `SizeConstraintSets`. |
| `Limit` | integer | no | range 0..100; model default `0` | Specifies the number of `SizeConstraintSet` objects that you want AWS WAF to return for this request. If you have more `SizeConstraintSets` objects than the number you specify for `Limit`, the response includes a `NextMarker` value that you can use to get another batch of `SizeConstraintSet` objects. |

Response (`ListSizeConstraintSetsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextMarker` | string | length 1..1224; pattern `\S` | If you have more `SizeConstraintSet` objects than the number that you specified for `Limit` in the request, the response includes a `NextMarker` value. To list more `SizeConstraintSet` objects, submit another `ListSizeConstraintSets` request, and specify the `NextMarker` value from the response in the `NextMarker` value in the next request. |
| `SizeConstraintSets` | list<[SizeConstraintSetSummary](shapes-1.md#sizeconstraintsetsummary)> |  | An array of SizeConstraintSetSummary objects. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception)

Example from the model (`smithy.api#examples` of `ListSizeConstraintSets`, lines 8162-8176 of the model file, verbatim): To list a size constraint sets

```json
          {
            "title": "To list a size constraint sets",
            "documentation": "The following example returns an array of up to 100 size contraint match sets.",
            "input": {
              "Limit": 100
            },
            "output": {
              "SizeConstraintSets": [
                {
                  "Name": "MySampleSizeConstraintSet",
                  "SizeConstraintSetId": "example1ds3t-46da-4fdb-b8d5-abc321j569j5"
                }
              ]
            }
          }
```

### `ListSqlInjectionMatchSets`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Returns an array of SqlInjectionMatchSet objects.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.ListSqlInjectionMatchSets`
- CLI: `aws waf-regional list-sql-injection-match-sets`
- boto3: `list_sql_injection_match_sets` (client `waf-regional`)
- IAM actions: `waf-regional:ListSqlInjectionMatchSets`

Request (`ListSqlInjectionMatchSetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextMarker` | string | no | length 1..1224; pattern `\S` | If you specify a value for `Limit` and you have more SqlInjectionMatchSet objects than the value of `Limit`, AWS WAF returns a `NextMarker` value in the response that allows you to list another group of `SqlInjectionMatchSets`. For the second and subsequent `ListSqlInjectionMatchSets` requests, specify the value of `NextMarker` from the previous response to get information about another batch of `SqlInjectionMatchSets`. |
| `Limit` | integer | no | range 0..100; model default `0` | Specifies the number of SqlInjectionMatchSet objects that you want AWS WAF to return for this request. If you have more `SqlInjectionMatchSet` objects than the number you specify for `Limit`, the response includes a `NextMarker` value that you can use to get another batch of `Rules`. |

Response (`ListSqlInjectionMatchSetsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextMarker` | string | length 1..1224; pattern `\S` | If you have more SqlInjectionMatchSet objects than the number that you specified for `Limit` in the request, the response includes a `NextMarker` value. To list more `SqlInjectionMatchSet` objects, submit another `ListSqlInjectionMatchSets` request, and specify the `NextMarker` value from the response in the `NextMarker` value in the next request. |
| `SqlInjectionMatchSets` | list<[SqlInjectionMatchSetSummary](shapes-1.md#sqlinjectionmatchsetsummary)> |  | An array of SqlInjectionMatchSetSummary objects. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception)

Example from the model (`smithy.api#examples` of `ListSqlInjectionMatchSets`, lines 8240-8254 of the model file, verbatim): To list SQL injection match sets

```json
          {
            "title": "To list SQL injection match sets",
            "documentation": "The following example returns an array of up to 100 SQL injection match sets.",
            "input": {
              "Limit": 100
            },
            "output": {
              "SqlInjectionMatchSets": [
                {
                  "Name": "MySQLInjectionMatchSet",
                  "SqlInjectionMatchSetId": "example1ds3t-46da-4fdb-b8d5-abc321j569j5"
                }
              ]
            }
          }
```

### `ListSubscribedRuleGroups`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Returns an array of RuleGroup objects that you are subscribed to.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.ListSubscribedRuleGroups`
- CLI: `aws waf-regional list-subscribed-rule-groups`
- boto3: `list_subscribed_rule_groups` (client `waf-regional`)
- IAM actions: `waf-regional:ListSubscribedRuleGroups`

Request (`ListSubscribedRuleGroupsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextMarker` | string | no | length 1..1224; pattern `\S` | If you specify a value for `Limit` and you have more `ByteMatchSets`subscribed rule groups than the value of `Limit`, AWS WAF returns a `NextMarker` value in the response that allows you to list another group of subscribed rule groups. For the second and subsequent `ListSubscribedRuleGroupsRequest` requests, specify the value of `NextMarker` from the previous response to get information about another batch of subscribed rule groups. |
| `Limit` | integer | no | range 0..100; model default `0` | Specifies the number of subscribed rule groups that you want AWS WAF to return for this request. If you have more objects than the number you specify for `Limit`, the response includes a `NextMarker` value that you can use to get another batch of objects. |

Response (`ListSubscribedRuleGroupsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextMarker` | string | length 1..1224; pattern `\S` | If you have more objects than the number that you specified for `Limit` in the request, the response includes a `NextMarker` value. To list more objects, submit another `ListSubscribedRuleGroups` request, and specify the `NextMarker` value from the response in the `NextMarker` value in the next request. |
| `RuleGroups` | list<[SubscribedRuleGroupSummary](shapes-1.md#subscribedrulegroupsummary)> |  | An array of RuleGroup objects. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception)

### `ListTagsForResource`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Retrieves the tags associated with the specified AWS resource. Tags are key:value pairs that you can use to categorize and manage your resources, for purposes like billing. For example, you might set the tag key to "customer" and the value to the customer name or ID. You can specify one or more tags to add to each AWS resource, up to 50 tags for a resource.<br>Tagging is only available through the API, SDKs, and CLI. You can't manage or view tags through the AWS WAF Classic console. You can tag the AWS resources that you manage through AWS WAF Classic: web ACLs, rule groups, and rules.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.ListTagsForResource`
- CLI: `aws waf-regional list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `waf-regional`)
- IAM actions: `waf-regional:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextMarker` | string | no | length 1..1224; pattern `\S` |  |
| `Limit` | integer | no | range 0..100; model default `0` |  |
| `ResourceARN` | string | yes | length 1..1224; pattern `\S` |  |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextMarker` | string | length 1..1224; pattern `\S` |  |
| `TagInfoForResource` | [TagInfoForResource](shapes-1.md#taginfoforresource) |  |  |

Errors: [`WAFBadRequestException`](shapes-1.md#wafbadrequestexception), [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidParameterException`](shapes-1.md#wafinvalidparameterexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception), [`WAFTagOperationException`](shapes-1.md#waftagoperationexception), [`WAFTagOperationInternalErrorException`](shapes-1.md#waftagoperationinternalerrorexception)

### `ListWebACLs`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Returns an array of WebACLSummary objects in the response.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.ListWebACLs`
- CLI: `aws waf-regional list-web-acls`
- boto3: `list_web_acls` (client `waf-regional`)
- IAM actions: `waf-regional:ListWebACLs`

Request (`ListWebACLsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextMarker` | string | no | length 1..1224; pattern `\S` | If you specify a value for `Limit` and you have more `WebACL` objects than the number that you specify for `Limit`, AWS WAF returns a `NextMarker` value in the response that allows you to list another group of `WebACL` objects. For the second and subsequent `ListWebACLs` requests, specify the value of `NextMarker` from the previous response to get information about another batch of `WebACL` objects. |
| `Limit` | integer | no | range 0..100; model default `0` | Specifies the number of `WebACL` objects that you want AWS WAF to return for this request. If you have more `WebACL` objects than the number that you specify for `Limit`, the response includes a `NextMarker` value that you can use to get another batch of `WebACL` objects. |

Response (`ListWebACLsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextMarker` | string | length 1..1224; pattern `\S` | If you have more `WebACL` objects than the number that you specified for `Limit` in the request, the response includes a `NextMarker` value. To list more `WebACL` objects, submit another `ListWebACLs` request, and specify the `NextMarker` value from the response in the `NextMarker` value in the next request. |
| `WebACLs` | list<[WebACLSummary](shapes-1.md#webaclsummary)> |  | An array of WebACLSummary objects. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception)

Example from the model (`smithy.api#examples` of `ListWebACLs`, lines 8461-8475 of the model file, verbatim): To list Web ACLs

```json
          {
            "title": "To list Web ACLs",
            "documentation": "The following example returns an array of up to 100 web ACLs.",
            "input": {
              "Limit": 100
            },
            "output": {
              "WebACLs": [
                {
                  "Name": "WebACLexample",
                  "WebACLId": "webacl-1472061481310"
                }
              ]
            }
          }
```

### `ListXssMatchSets`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Returns an array of XssMatchSet objects.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.ListXssMatchSets`
- CLI: `aws waf-regional list-xss-match-sets`
- boto3: `list_xss_match_sets` (client `waf-regional`)
- IAM actions: `waf-regional:ListXssMatchSets`

Request (`ListXssMatchSetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextMarker` | string | no | length 1..1224; pattern `\S` | If you specify a value for `Limit` and you have more XssMatchSet objects than the value of `Limit`, AWS WAF returns a `NextMarker` value in the response that allows you to list another group of `XssMatchSets`. For the second and subsequent `ListXssMatchSets` requests, specify the value of `NextMarker` from the previous response to get information about another batch of `XssMatchSets`. |
| `Limit` | integer | no | range 0..100; model default `0` | Specifies the number of XssMatchSet objects that you want AWS WAF to return for this request. If you have more `XssMatchSet` objects than the number you specify for `Limit`, the response includes a `NextMarker` value that you can use to get another batch of `Rules`. |

Response (`ListXssMatchSetsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextMarker` | string | length 1..1224; pattern `\S` | If you have more XssMatchSet objects than the number that you specified for `Limit` in the request, the response includes a `NextMarker` value. To list more `XssMatchSet` objects, submit another `ListXssMatchSets` request, and specify the `NextMarker` value from the response in the `NextMarker` value in the next request. |
| `XssMatchSets` | list<[XssMatchSetSummary](shapes-1.md#xssmatchsetsummary)> |  | An array of XssMatchSetSummary objects. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception)

Example from the model (`smithy.api#examples` of `ListXssMatchSets`, lines 8539-8553 of the model file, verbatim): To list XSS match sets

```json
          {
            "title": "To list XSS match sets",
            "documentation": "The following example returns an array of up to 100 XSS match sets.",
            "input": {
              "Limit": 100
            },
            "output": {
              "XssMatchSets": [
                {
                  "Name": "MySampleXssMatchSet",
                  "XssMatchSetId": "example1ds3t-46da-4fdb-b8d5-abc321j569j5"
                }
              ]
            }
          }
```

### `PutLoggingConfiguration`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Associates a LoggingConfiguration with a specified web ACL.<br>You can access information about all traffic that AWS WAF inspects using the following steps:<br>- Create an Amazon Kinesis Data Firehose.<br>Create the data firehose with a PUT source and in the region that you are operating. However, if you are capturing logs for Amazon CloudFront, always create the firehose in US East (N. Virginia).<br>Note:<br>Do not create the data firehose using a `Kinesis stream` as your source.<br>- Associate that firehose to your web ACL using a `PutLoggingConfiguration` request.<br>When you successfully enable logging using a `PutLoggingConfiguration` request, AWS WAF will create a service linked role with the necessary permissions to write logs to the Amazon Kinesis Data Firehose. For more information, see [Logging Web ACL Traffic Information](https://docs.aws.amazon.com/waf/latest/developerguide/logging.html) in the AWS WAF Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.PutLoggingConfiguration`
- CLI: `aws waf-regional put-logging-configuration`
- boto3: `put_logging_configuration` (client `waf-regional`)
- IAM actions: `waf-regional:PutLoggingConfiguration`

Request (`PutLoggingConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoggingConfiguration` | [LoggingConfiguration](shapes-1.md#loggingconfiguration) | yes |  | The Amazon Kinesis Data Firehose that contains the inspected traffic information, the redacted fields details, and the Amazon Resource Name (ARN) of the web ACL to monitor.<br>Note:<br>When specifying `Type` in `RedactedFields`, you must use one of the following values: `URI`, `QUERY_STRING`, `HEADER`, or `METHOD`. |

Response (`PutLoggingConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LoggingConfiguration` | [LoggingConfiguration](shapes-1.md#loggingconfiguration) |  | The LoggingConfiguration that you submitted in the request. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception), [`WAFServiceLinkedRoleErrorException`](shapes-1.md#wafservicelinkedroleerrorexception), [`WAFStaleDataException`](shapes-1.md#wafstaledataexception)

### `PutPermissionPolicy`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Attaches an IAM policy to the specified resource. The only supported use for this action is to share a RuleGroup across accounts.<br>The `PutPermissionPolicy` is subject to the following restrictions:<br>- You can attach only one policy with each `PutPermissionPolicy` request.<br>- The policy must include an `Effect`, `Action` and `Principal`.<br>- `Effect` must specify `Allow`.<br>- The `Action` in the policy must be `waf:UpdateWebACL`, `waf-regional:UpdateWebACL`, `waf:GetRuleGroup` and `waf-regional:GetRuleGroup` . Any extra or wildcard actions in the policy will be rejected.<br>- The policy cannot include a `Resource` parameter.<br>- The ARN in the request must be a valid WAF RuleGroup ARN and the RuleGroup must exist in the same region.<br>- The user making the request must be the owner of the RuleGroup.<br>- Your policy must be composed using IAM Policy version 2012-10-17.<br>For more information, see [IAM Policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html).<br>An example of a valid policy parameter is shown in the Examples section below.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.PutPermissionPolicy`
- CLI: `aws waf-regional put-permission-policy`
- boto3: `put_permission_policy` (client `waf-regional`)
- IAM actions: `waf-regional:PutPermissionPolicy`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `waf:UpdateWebACL`, `waf-regional:UpdateWebACL`, `waf:GetRuleGroup`, `waf-regional:GetRuleGroup`

Request (`PutPermissionPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1224; pattern `\S` | The Amazon Resource Name (ARN) of the RuleGroup to which you want to attach the policy. |
| `Policy` | string | yes | length 1..395000; pattern `\S` | The policy to attach to the specified RuleGroup. |

Response (`PutPermissionPolicyResponse`):

(no members)

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidPermissionPolicyException`](shapes-1.md#wafinvalidpermissionpolicyexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception), [`WAFStaleDataException`](shapes-1.md#wafstaledataexception)

### `TagResource`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Associates tags with the specified AWS resource. Tags are key:value pairs that you can use to categorize and manage your resources, for purposes like billing. For example, you might set the tag key to "customer" and the value to the customer name or ID. You can specify one or more tags to add to each AWS resource, up to 50 tags for a resource.<br>Tagging is only available through the API, SDKs, and CLI. You can't manage or view tags through the AWS WAF Classic console. You can use this action to tag the AWS resources that you manage through AWS WAF Classic: web ACLs, rule groups, and rules.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.TagResource`
- CLI: `aws waf-regional tag-resource`
- boto3: `tag_resource` (client `waf-regional`)
- IAM actions: `waf-regional:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..1224; pattern `\S` |  |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes | length 1.. |  |

Response (`TagResourceResponse`):

(no members)

Errors: [`WAFBadRequestException`](shapes-1.md#wafbadrequestexception), [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidParameterException`](shapes-1.md#wafinvalidparameterexception), [`WAFLimitsExceededException`](shapes-1.md#waflimitsexceededexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception), [`WAFTagOperationException`](shapes-1.md#waftagoperationexception), [`WAFTagOperationInternalErrorException`](shapes-1.md#waftagoperationinternalerrorexception)

### `UntagResource`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.UntagResource`
- CLI: `aws waf-regional untag-resource`
- boto3: `untag_resource` (client `waf-regional`)
- IAM actions: `waf-regional:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..1224; pattern `\S` |  |
| `TagKeys` | list<string> | yes | length 1.. |  |

Response (`UntagResourceResponse`):

(no members)

Errors: [`WAFBadRequestException`](shapes-1.md#wafbadrequestexception), [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidParameterException`](shapes-1.md#wafinvalidparameterexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception), [`WAFTagOperationException`](shapes-1.md#waftagoperationexception), [`WAFTagOperationInternalErrorException`](shapes-1.md#waftagoperationinternalerrorexception)

### `UpdateByteMatchSet`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Inserts or deletes ByteMatchTuple objects (filters) in a ByteMatchSet. For each `ByteMatchTuple` object, you specify the following values:<br>- Whether to insert or delete the object from the array. If you want to change a `ByteMatchSetUpdate` object, you delete the existing object and add a new one.<br>- The part of a web request that you want AWS WAF to inspect, such as a query string or the value of the `User-Agent` header.<br>- The bytes (typically a string that corresponds with ASCII characters) that you want AWS WAF to look for. For more information, including how you specify the values for the AWS WAF API and the AWS CLI or SDKs, see `TargetString` in the ByteMatchTuple data type.<br>- Where to look, such as at the beginning or the end of a query string.<br>- Whether to perform any conversions on the request, such as converting it to lowercase, before inspecting it for the specified string.<br>For example, you can add a `ByteMatchSetUpdate` object that matches web requests in which `User-Agent` headers contain the string `BadBot`. You can then configure AWS WAF to block those requests.<br>To create and configure a `ByteMatchSet`, perform the following steps:<br>- Create a `ByteMatchSet.` For more information, see CreateByteMatchSet.<br>- Use GetChangeToken to get the change token that you provide in the `ChangeToken` parameter of an `UpdateByteMatchSet` request.<br>- Submit an `UpdateByteMatchSet` request to specify the part of the request that you want AWS WAF to inspect (for example, the header or the URI) and the value that you want AWS WAF to watch for.<br>For more information about how to use the AWS WAF API to allow or block HTTP requests, see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/).
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.UpdateByteMatchSet`
- CLI: `aws waf-regional update-byte-match-set`
- boto3: `update_byte_match_set` (client `waf-regional`)
- IAM actions: `waf-regional:UpdateByteMatchSet`

Request (`UpdateByteMatchSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ByteMatchSetId` | string | yes | length 1..128; pattern `\S` | The `ByteMatchSetId` of the ByteMatchSet that you want to update. `ByteMatchSetId` is returned by CreateByteMatchSet and by ListByteMatchSets. |
| `ChangeToken` | string | yes | length 1..128; pattern `\S` | The value returned by the most recent call to GetChangeToken. |
| `Updates` | list<[ByteMatchSetUpdate](shapes-1.md#bytematchsetupdate)> | yes | length 1.. | An array of `ByteMatchSetUpdate` objects that you want to insert into or delete from a ByteMatchSet. For more information, see the applicable data types:<br>- ByteMatchSetUpdate: Contains `Action` and `ByteMatchTuple`<br>- ByteMatchTuple: Contains `FieldToMatch`, `PositionalConstraint`, `TargetString`, and `TextTransformation`<br>- FieldToMatch: Contains `Data` and `Type` |

Response (`UpdateByteMatchSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ChangeToken` | string | length 1..128; pattern `\S` | The `ChangeToken` that you used to submit the `UpdateByteMatchSet` request. You can also use this value to query the status of the request. For more information, see GetChangeTokenStatus. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception), [`WAFInvalidOperationException`](shapes-1.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-1.md#wafinvalidparameterexception), [`WAFLimitsExceededException`](shapes-1.md#waflimitsexceededexception), [`WAFNonexistentContainerException`](shapes-1.md#wafnonexistentcontainerexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception), [`WAFStaleDataException`](shapes-1.md#wafstaledataexception)

### `UpdateGeoMatchSet`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Inserts or deletes GeoMatchConstraint objects in an `GeoMatchSet`. For each `GeoMatchConstraint` object, you specify the following values:<br>- Whether to insert or delete the object from the array. If you want to change an `GeoMatchConstraint` object, you delete the existing object and add a new one.<br>- The `Type`. The only valid value for `Type` is `Country`.<br>- The `Value`, which is a two character code for the country to add to the `GeoMatchConstraint` object. Valid codes are listed in GeoMatchConstraint$Value.<br>To create and configure an `GeoMatchSet`, perform the following steps:<br>- Submit a CreateGeoMatchSet request.<br>- Use GetChangeToken to get the change token that you provide in the `ChangeToken` parameter of an UpdateGeoMatchSet request.<br>- Submit an `UpdateGeoMatchSet` request to specify the country that you want AWS WAF to watch for.<br>When you update an `GeoMatchSet`, you specify the country that you want to add and/or the country that you want to delete. If you want to change a country, you delete the existing country and add the new one.<br>For more information about how to use the AWS WAF API to allow or block HTTP requests, see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/).
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.UpdateGeoMatchSet`
- CLI: `aws waf-regional update-geo-match-set`
- boto3: `update_geo_match_set` (client `waf-regional`)
- IAM actions: `waf-regional:UpdateGeoMatchSet`

Request (`UpdateGeoMatchSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GeoMatchSetId` | string | yes | length 1..128; pattern `\S` | The `GeoMatchSetId` of the GeoMatchSet that you want to update. `GeoMatchSetId` is returned by CreateGeoMatchSet and by ListGeoMatchSets. |
| `ChangeToken` | string | yes | length 1..128; pattern `\S` | The value returned by the most recent call to GetChangeToken. |
| `Updates` | list<[GeoMatchSetUpdate](shapes-1.md#geomatchsetupdate)> | yes | length 1.. | An array of `GeoMatchSetUpdate` objects that you want to insert into or delete from an GeoMatchSet. For more information, see the applicable data types:<br>- GeoMatchSetUpdate: Contains `Action` and `GeoMatchConstraint`<br>- GeoMatchConstraint: Contains `Type` and `Value`<br>You can have only one `Type` and `Value` per `GeoMatchConstraint`. To add multiple countries, include multiple `GeoMatchSetUpdate` objects in your request. |

Response (`UpdateGeoMatchSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ChangeToken` | string | length 1..128; pattern `\S` | The `ChangeToken` that you used to submit the `UpdateGeoMatchSet` request. You can also use this value to query the status of the request. For more information, see GetChangeTokenStatus. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception), [`WAFInvalidOperationException`](shapes-1.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-1.md#wafinvalidparameterexception), [`WAFLimitsExceededException`](shapes-1.md#waflimitsexceededexception), [`WAFNonexistentContainerException`](shapes-1.md#wafnonexistentcontainerexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception), [`WAFReferencedItemException`](shapes-1.md#wafreferenceditemexception), [`WAFStaleDataException`](shapes-1.md#wafstaledataexception)

### `UpdateIPSet`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Inserts or deletes IPSetDescriptor objects in an `IPSet`. For each `IPSetDescriptor` object, you specify the following values:<br>- Whether to insert or delete the object from the array. If you want to change an `IPSetDescriptor` object, you delete the existing object and add a new one.<br>- The IP address version, `IPv4` or `IPv6`.<br>- The IP address in CIDR notation, for example, `192.0.2.0/24` (for the range of IP addresses from `192.0.2.0` to `192.0.2.255`) or `192.0.2.44/32` (for the individual IP address `192.0.2.44`).<br>AWS WAF supports IPv4 address ranges: /8 and any range between /16 through /32. AWS WAF supports IPv6 address ranges: /24, /32, /48, /56, /64, and /128. For more information about CIDR notation, see the Wikipedia entry [Classless Inter-Domain Routing](https://en.wikipedia.org/wiki/Classless_Inter-Domain_Routing).<br>IPv6 addresses can be represented using any of the following formats:<br>- 1111:0000:0000:0000:0000:0000:0000:0111/128<br>- 1111:0:0:0:0:0:0:0111/128<br>- 1111::0111/128<br>- 1111::111/128<br>You use an `IPSet` to specify which web requests you want to allow or block based on the IP addresses that the requests originated from. For example, if you're receiving a lot of requests from one or a small number of IP addresses and you want to block the requests, you can create an `IPSet` that specifies those IP addresses, and then configure AWS WAF to block the requests.<br>To create and configure an `IPSet`, perform the following steps:<br>- Submit a CreateIPSet request.<br>- Use GetChangeToken to get the change token that you provide in the `ChangeToken` parameter of an UpdateIPSet request.<br>- Submit an `UpdateIPSet` request to specify the IP addresses that you want AWS WAF to watch for.<br>When you update an `IPSet`, you specify the IP addresses that you want to add and/or the IP addresses that you want to delete. If you want to change an IP address, you delete the existing IP address and add the new one.<br>You can insert a maximum of 1000 addresses in a single request.<br>For more information about how to use the AWS WAF API to allow or block HTTP requests, see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/).
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.UpdateIPSet`
- CLI: `aws waf-regional update-ip-set`
- boto3: `update_ip_set` (client `waf-regional`)
- IAM actions: `waf-regional:UpdateIPSet`

Request (`UpdateIPSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IPSetId` | string | yes | length 1..128; pattern `\S` | The `IPSetId` of the IPSet that you want to update. `IPSetId` is returned by CreateIPSet and by ListIPSets. |
| `ChangeToken` | string | yes | length 1..128; pattern `\S` | The value returned by the most recent call to GetChangeToken. |
| `Updates` | list<[IPSetUpdate](shapes-1.md#ipsetupdate)> | yes | length 1.. | An array of `IPSetUpdate` objects that you want to insert into or delete from an IPSet. For more information, see the applicable data types:<br>- IPSetUpdate: Contains `Action` and `IPSetDescriptor`<br>- IPSetDescriptor: Contains `Type` and `Value`<br>You can insert a maximum of 1000 addresses in a single request. |

Response (`UpdateIPSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ChangeToken` | string | length 1..128; pattern `\S` | The `ChangeToken` that you used to submit the `UpdateIPSet` request. You can also use this value to query the status of the request. For more information, see GetChangeTokenStatus. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception), [`WAFInvalidOperationException`](shapes-1.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-1.md#wafinvalidparameterexception), [`WAFLimitsExceededException`](shapes-1.md#waflimitsexceededexception), [`WAFNonexistentContainerException`](shapes-1.md#wafnonexistentcontainerexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception), [`WAFReferencedItemException`](shapes-1.md#wafreferenceditemexception), [`WAFStaleDataException`](shapes-1.md#wafstaledataexception)

### `UpdateRateBasedRule`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Inserts or deletes Predicate objects in a rule and updates the `RateLimit` in the rule.<br>Each `Predicate` object identifies a predicate, such as a ByteMatchSet or an IPSet, that specifies the web requests that you want to block or count. The `RateLimit` specifies the number of requests every five minutes that triggers the rule.<br>If you add more than one predicate to a `RateBasedRule`, a request must match all the predicates and exceed the `RateLimit` to be counted or blocked. For example, suppose you add the following to a `RateBasedRule`:<br>- An `IPSet` that matches the IP address `192.0.2.44/32`<br>- A `ByteMatchSet` that matches `BadBot` in the `User-Agent` header<br>Further, you specify a `RateLimit` of 1,000.<br>You then add the `RateBasedRule` to a `WebACL` and specify that you want to block requests that satisfy the rule. For a request to be blocked, it must come from the IP address 192.0.2.44 and the `User-Agent` header in the request must contain the value `BadBot`. Further, requests that match these two conditions much be received at a rate of more than 1,000 every five minutes. If the rate drops below this limit, AWS WAF no longer blocks the requests.<br>As a second example, suppose you want to limit requests to a particular page on your site. To do this, you could add the following to a `RateBasedRule`:<br>- A `ByteMatchSet` with `FieldToMatch` of `URI`<br>- A `PositionalConstraint` of `STARTS_WITH`<br>- A `TargetString` of `login`<br>Further, you specify a `RateLimit` of 1,000.<br>By adding this `RateBasedRule` to a `WebACL`, you could limit requests to your login page without affecting the rest of your site.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.UpdateRateBasedRule`
- CLI: `aws waf-regional update-rate-based-rule`
- boto3: `update_rate_based_rule` (client `waf-regional`)
- IAM actions: `waf-regional:UpdateRateBasedRule`

Request (`UpdateRateBasedRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleId` | string | yes | length 1..128; pattern `\S` | The `RuleId` of the `RateBasedRule` that you want to update. `RuleId` is returned by `CreateRateBasedRule` and by ListRateBasedRules. |
| `ChangeToken` | string | yes | length 1..128; pattern `\S` | The value returned by the most recent call to GetChangeToken. |
| `Updates` | list<[RuleUpdate](shapes-1.md#ruleupdate)> | yes |  | An array of `RuleUpdate` objects that you want to insert into or delete from a RateBasedRule. |
| `RateLimit` | long | yes | range 100..2000000000 | The maximum number of requests, which have an identical value in the field specified by the `RateKey`, allowed in a five-minute period. If the number of requests exceeds the `RateLimit` and the other predicates specified in the rule are also met, AWS WAF triggers the action that is specified for this rule. |

Response (`UpdateRateBasedRuleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ChangeToken` | string | length 1..128; pattern `\S` | The `ChangeToken` that you used to submit the `UpdateRateBasedRule` request. You can also use this value to query the status of the request. For more information, see GetChangeTokenStatus. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception), [`WAFInvalidOperationException`](shapes-1.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-1.md#wafinvalidparameterexception), [`WAFLimitsExceededException`](shapes-1.md#waflimitsexceededexception), [`WAFNonexistentContainerException`](shapes-1.md#wafnonexistentcontainerexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception), [`WAFReferencedItemException`](shapes-1.md#wafreferenceditemexception), [`WAFStaleDataException`](shapes-1.md#wafstaledataexception)

### `UpdateRegexMatchSet`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Inserts or deletes RegexMatchTuple objects (filters) in a RegexMatchSet. For each `RegexMatchSetUpdate` object, you specify the following values:<br>- Whether to insert or delete the object from the array. If you want to change a `RegexMatchSetUpdate` object, you delete the existing object and add a new one.<br>- The part of a web request that you want AWS WAF to inspectupdate, such as a query string or the value of the `User-Agent` header.<br>- The identifier of the pattern (a regular expression) that you want AWS WAF to look for. For more information, see RegexPatternSet.<br>- Whether to perform any conversions on the request, such as converting it to lowercase, before inspecting it for the specified string.<br>For example, you can create a `RegexPatternSet` that matches any requests with `User-Agent` headers that contain the string `B[a@]dB[o0]t`. You can then configure AWS WAF to reject those requests.<br>To create and configure a `RegexMatchSet`, perform the following steps:<br>- Create a `RegexMatchSet.` For more information, see CreateRegexMatchSet.<br>- Use GetChangeToken to get the change token that you provide in the `ChangeToken` parameter of an `UpdateRegexMatchSet` request.<br>- Submit an `UpdateRegexMatchSet` request to specify the part of the request that you want AWS WAF to inspect (for example, the header or the URI) and the identifier of the `RegexPatternSet` that contain the regular expression patters you want AWS WAF to watch for.<br>For more information about how to use the AWS WAF API to allow or block HTTP requests, see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/).
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.UpdateRegexMatchSet`
- CLI: `aws waf-regional update-regex-match-set`
- boto3: `update_regex_match_set` (client `waf-regional`)
- IAM actions: `waf-regional:UpdateRegexMatchSet`

Request (`UpdateRegexMatchSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegexMatchSetId` | string | yes | length 1..128; pattern `\S` | The `RegexMatchSetId` of the RegexMatchSet that you want to update. `RegexMatchSetId` is returned by CreateRegexMatchSet and by ListRegexMatchSets. |
| `Updates` | list<[RegexMatchSetUpdate](shapes-1.md#regexmatchsetupdate)> | yes | length 1.. | An array of `RegexMatchSetUpdate` objects that you want to insert into or delete from a RegexMatchSet. For more information, see RegexMatchTuple. |
| `ChangeToken` | string | yes | length 1..128; pattern `\S` | The value returned by the most recent call to GetChangeToken. |

Response (`UpdateRegexMatchSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ChangeToken` | string | length 1..128; pattern `\S` | The `ChangeToken` that you used to submit the `UpdateRegexMatchSet` request. You can also use this value to query the status of the request. For more information, see GetChangeTokenStatus. |

Errors: [`WAFDisallowedNameException`](shapes-1.md#wafdisallowednameexception), [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception), [`WAFInvalidOperationException`](shapes-1.md#wafinvalidoperationexception), [`WAFLimitsExceededException`](shapes-1.md#waflimitsexceededexception), [`WAFNonexistentContainerException`](shapes-1.md#wafnonexistentcontainerexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception), [`WAFStaleDataException`](shapes-1.md#wafstaledataexception)

### `UpdateRegexPatternSet`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Inserts or deletes `RegexPatternString` objects in a RegexPatternSet. For each `RegexPatternString` object, you specify the following values:<br>- Whether to insert or delete the `RegexPatternString`.<br>- The regular expression pattern that you want to insert or delete. For more information, see RegexPatternSet.<br>For example, you can create a `RegexPatternString` such as `B[a@]dB[o0]t`. AWS WAF will match this `RegexPatternString` to:<br>- BadBot<br>- BadB0t<br>- B@dBot<br>- B@dB0t<br>To create and configure a `RegexPatternSet`, perform the following steps:<br>- Create a `RegexPatternSet.` For more information, see CreateRegexPatternSet.<br>- Use GetChangeToken to get the change token that you provide in the `ChangeToken` parameter of an `UpdateRegexPatternSet` request.<br>- Submit an `UpdateRegexPatternSet` request to specify the regular expression pattern that you want AWS WAF to watch for.<br>For more information about how to use the AWS WAF API to allow or block HTTP requests, see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/).
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.UpdateRegexPatternSet`
- CLI: `aws waf-regional update-regex-pattern-set`
- boto3: `update_regex_pattern_set` (client `waf-regional`)
- IAM actions: `waf-regional:UpdateRegexPatternSet`

Request (`UpdateRegexPatternSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegexPatternSetId` | string | yes | length 1..128; pattern `\S` | The `RegexPatternSetId` of the RegexPatternSet that you want to update. `RegexPatternSetId` is returned by CreateRegexPatternSet and by ListRegexPatternSets. |
| `Updates` | list<[RegexPatternSetUpdate](shapes-1.md#regexpatternsetupdate)> | yes | length 1.. | An array of `RegexPatternSetUpdate` objects that you want to insert into or delete from a RegexPatternSet. |
| `ChangeToken` | string | yes | length 1..128; pattern `\S` | The value returned by the most recent call to GetChangeToken. |

Response (`UpdateRegexPatternSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ChangeToken` | string | length 1..128; pattern `\S` | The `ChangeToken` that you used to submit the `UpdateRegexPatternSet` request. You can also use this value to query the status of the request. For more information, see GetChangeTokenStatus. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception), [`WAFInvalidOperationException`](shapes-1.md#wafinvalidoperationexception), [`WAFInvalidRegexPatternException`](shapes-1.md#wafinvalidregexpatternexception), [`WAFLimitsExceededException`](shapes-1.md#waflimitsexceededexception), [`WAFNonexistentContainerException`](shapes-1.md#wafnonexistentcontainerexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception), [`WAFStaleDataException`](shapes-1.md#wafstaledataexception)

### `UpdateRule`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Inserts or deletes Predicate objects in a `Rule`. Each `Predicate` object identifies a predicate, such as a ByteMatchSet or an IPSet, that specifies the web requests that you want to allow, block, or count. If you add more than one predicate to a `Rule`, a request must match all of the specifications to be allowed, blocked, or counted. For example, suppose that you add the following to a `Rule`:<br>- A `ByteMatchSet` that matches the value `BadBot` in the `User-Agent` header<br>- An `IPSet` that matches the IP address `192.0.2.44`<br>You then add the `Rule` to a `WebACL` and specify that you want to block requests that satisfy the `Rule`. For a request to be blocked, the `User-Agent` header in the request must contain the value `BadBot` and the request must originate from the IP address 192.0.2.44.<br>To create and configure a `Rule`, perform the following steps:<br>- Create and update the predicates that you want to include in the `Rule`.<br>- Create the `Rule`. See CreateRule.<br>- Use `GetChangeToken` to get the change token that you provide in the `ChangeToken` parameter of an UpdateRule request.<br>- Submit an `UpdateRule` request to add predicates to the `Rule`.<br>- Create and update a `WebACL` that contains the `Rule`. See CreateWebACL.<br>If you want to replace one `ByteMatchSet` or `IPSet` with another, you delete the existing one and add the new one.<br>For more information about how to use the AWS WAF API to allow or block HTTP requests, see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/).
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.UpdateRule`
- CLI: `aws waf-regional update-rule`
- boto3: `update_rule` (client `waf-regional`)
- IAM actions: `waf-regional:UpdateRule`

Request (`UpdateRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleId` | string | yes | length 1..128; pattern `\S` | The `RuleId` of the `Rule` that you want to update. `RuleId` is returned by `CreateRule` and by ListRules. |
| `ChangeToken` | string | yes | length 1..128; pattern `\S` | The value returned by the most recent call to GetChangeToken. |
| `Updates` | list<[RuleUpdate](shapes-1.md#ruleupdate)> | yes |  | An array of `RuleUpdate` objects that you want to insert into or delete from a Rule. For more information, see the applicable data types:<br>- RuleUpdate: Contains `Action` and `Predicate`<br>- Predicate: Contains `DataId`, `Negated`, and `Type`<br>- FieldToMatch: Contains `Data` and `Type` |

Response (`UpdateRuleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ChangeToken` | string | length 1..128; pattern `\S` | The `ChangeToken` that you used to submit the `UpdateRule` request. You can also use this value to query the status of the request. For more information, see GetChangeTokenStatus. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception), [`WAFInvalidOperationException`](shapes-1.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-1.md#wafinvalidparameterexception), [`WAFLimitsExceededException`](shapes-1.md#waflimitsexceededexception), [`WAFNonexistentContainerException`](shapes-1.md#wafnonexistentcontainerexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception), [`WAFReferencedItemException`](shapes-1.md#wafreferenceditemexception), [`WAFStaleDataException`](shapes-1.md#wafstaledataexception)

### `UpdateRuleGroup`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Inserts or deletes ActivatedRule objects in a `RuleGroup`.<br>You can only insert `REGULAR` rules into a rule group.<br>You can have a maximum of ten rules per rule group.<br>To create and configure a `RuleGroup`, perform the following steps:<br>- Create and update the `Rules` that you want to include in the `RuleGroup`. See CreateRule.<br>- Use `GetChangeToken` to get the change token that you provide in the `ChangeToken` parameter of an UpdateRuleGroup request.<br>- Submit an `UpdateRuleGroup` request to add `Rules` to the `RuleGroup`.<br>- Create and update a `WebACL` that contains the `RuleGroup`. See CreateWebACL.<br>If you want to replace one `Rule` with another, you delete the existing one and add the new one.<br>For more information about how to use the AWS WAF API to allow or block HTTP requests, see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/).
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.UpdateRuleGroup`
- CLI: `aws waf-regional update-rule-group`
- boto3: `update_rule_group` (client `waf-regional`)
- IAM actions: `waf-regional:UpdateRuleGroup`

Request (`UpdateRuleGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleGroupId` | string | yes | length 1..128; pattern `\S` | The `RuleGroupId` of the RuleGroup that you want to update. `RuleGroupId` is returned by CreateRuleGroup and by ListRuleGroups. |
| `Updates` | list<[RuleGroupUpdate](shapes-1.md#rulegroupupdate)> | yes | length 1.. | An array of `RuleGroupUpdate` objects that you want to insert into or delete from a RuleGroup.<br>You can only insert `REGULAR` rules into a rule group.<br>`ActivatedRule\|OverrideAction` applies only when updating or adding a `RuleGroup` to a `WebACL`. In this case you do not use `ActivatedRule\|Action`. For all other update requests, `ActivatedRule\|Action` is used instead of `ActivatedRule\|OverrideAction`. |
| `ChangeToken` | string | yes | length 1..128; pattern `\S` | The value returned by the most recent call to GetChangeToken. |

Response (`UpdateRuleGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ChangeToken` | string | length 1..128; pattern `\S` | The `ChangeToken` that you used to submit the `UpdateRuleGroup` request. You can also use this value to query the status of the request. For more information, see GetChangeTokenStatus. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-1.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-1.md#wafinvalidparameterexception), [`WAFLimitsExceededException`](shapes-1.md#waflimitsexceededexception), [`WAFNonexistentContainerException`](shapes-1.md#wafnonexistentcontainerexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception), [`WAFStaleDataException`](shapes-1.md#wafstaledataexception)

### `UpdateSizeConstraintSet`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Inserts or deletes SizeConstraint objects (filters) in a SizeConstraintSet. For each `SizeConstraint` object, you specify the following values:<br>- Whether to insert or delete the object from the array. If you want to change a `SizeConstraintSetUpdate` object, you delete the existing object and add a new one.<br>- The part of a web request that you want AWS WAF to evaluate, such as the length of a query string or the length of the `User-Agent` header.<br>- Whether to perform any transformations on the request, such as converting it to lowercase, before checking its length. Note that transformations of the request body are not supported because the AWS resource forwards only the first `8192` bytes of your request to AWS WAF.<br>You can only specify a single type of TextTransformation.<br>- A `ComparisonOperator` used for evaluating the selected part of the request against the specified `Size`, such as equals, greater than, less than, and so on.<br>- The length, in bytes, that you want AWS WAF to watch for in selected part of the request. The length is computed after applying the transformation.<br>For example, you can add a `SizeConstraintSetUpdate` object that matches web requests in which the length of the `User-Agent` header is greater than 100 bytes. You can then configure AWS WAF to block those requests.<br>To create and configure a `SizeConstraintSet`, perform the following steps:<br>- Create a `SizeConstraintSet.` For more information, see CreateSizeConstraintSet.<br>- Use GetChangeToken to get the change token that you provide in the `ChangeToken` parameter of an `UpdateSizeConstraintSet` request.<br>- Submit an `UpdateSizeConstraintSet` request to specify the part of the request that you want AWS WAF to inspect (for example, the header or the URI) and the value that you want AWS WAF to watch for.<br>For more information about how to use the AWS WAF API to allow or block HTTP requests, see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/).
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.UpdateSizeConstraintSet`
- CLI: `aws waf-regional update-size-constraint-set`
- boto3: `update_size_constraint_set` (client `waf-regional`)
- IAM actions: `waf-regional:UpdateSizeConstraintSet`

Request (`UpdateSizeConstraintSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SizeConstraintSetId` | string | yes | length 1..128; pattern `\S` | The `SizeConstraintSetId` of the SizeConstraintSet that you want to update. `SizeConstraintSetId` is returned by CreateSizeConstraintSet and by ListSizeConstraintSets. |
| `ChangeToken` | string | yes | length 1..128; pattern `\S` | The value returned by the most recent call to GetChangeToken. |
| `Updates` | list<[SizeConstraintSetUpdate](shapes-1.md#sizeconstraintsetupdate)> | yes | length 1.. | An array of `SizeConstraintSetUpdate` objects that you want to insert into or delete from a SizeConstraintSet. For more information, see the applicable data types:<br>- SizeConstraintSetUpdate: Contains `Action` and `SizeConstraint`<br>- SizeConstraint: Contains `FieldToMatch`, `TextTransformation`, `ComparisonOperator`, and `Size`<br>- FieldToMatch: Contains `Data` and `Type` |

Response (`UpdateSizeConstraintSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ChangeToken` | string | length 1..128; pattern `\S` | The `ChangeToken` that you used to submit the `UpdateSizeConstraintSet` request. You can also use this value to query the status of the request. For more information, see GetChangeTokenStatus. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception), [`WAFInvalidOperationException`](shapes-1.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-1.md#wafinvalidparameterexception), [`WAFLimitsExceededException`](shapes-1.md#waflimitsexceededexception), [`WAFNonexistentContainerException`](shapes-1.md#wafnonexistentcontainerexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception), [`WAFReferencedItemException`](shapes-1.md#wafreferenceditemexception), [`WAFStaleDataException`](shapes-1.md#wafstaledataexception)

### `UpdateSqlInjectionMatchSet`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Inserts or deletes SqlInjectionMatchTuple objects (filters) in a SqlInjectionMatchSet. For each `SqlInjectionMatchTuple` object, you specify the following values:<br>- `Action`: Whether to insert the object into or delete the object from the array. To change a `SqlInjectionMatchTuple`, you delete the existing object and add a new one.<br>- `FieldToMatch`: The part of web requests that you want AWS WAF to inspect and, if you want AWS WAF to inspect a header or custom query parameter, the name of the header or parameter.<br>- `TextTransformation`: Which text transformation, if any, to perform on the web request before inspecting the request for snippets of malicious SQL code.<br>You can only specify a single type of TextTransformation.<br>You use `SqlInjectionMatchSet` objects to specify which CloudFront requests that you want to allow, block, or count. For example, if you're receiving requests that contain snippets of SQL code in the query string and you want to block the requests, you can create a `SqlInjectionMatchSet` with the applicable settings, and then configure AWS WAF to block the requests.<br>To create and configure a `SqlInjectionMatchSet`, perform the following steps:<br>- Submit a CreateSqlInjectionMatchSet request.<br>- Use GetChangeToken to get the change token that you provide in the `ChangeToken` parameter of an UpdateIPSet request.<br>- Submit an `UpdateSqlInjectionMatchSet` request to specify the parts of web requests that you want AWS WAF to inspect for snippets of SQL code.<br>For more information about how to use the AWS WAF API to allow or block HTTP requests, see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/).
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.UpdateSqlInjectionMatchSet`
- CLI: `aws waf-regional update-sql-injection-match-set`
- boto3: `update_sql_injection_match_set` (client `waf-regional`)
- IAM actions: `waf-regional:UpdateSqlInjectionMatchSet`

Request (`UpdateSqlInjectionMatchSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SqlInjectionMatchSetId` | string | yes | length 1..128; pattern `\S` | The `SqlInjectionMatchSetId` of the `SqlInjectionMatchSet` that you want to update. `SqlInjectionMatchSetId` is returned by CreateSqlInjectionMatchSet and by ListSqlInjectionMatchSets. |
| `ChangeToken` | string | yes | length 1..128; pattern `\S` | The value returned by the most recent call to GetChangeToken. |
| `Updates` | list<[SqlInjectionMatchSetUpdate](shapes-1.md#sqlinjectionmatchsetupdate)> | yes | length 1.. | An array of `SqlInjectionMatchSetUpdate` objects that you want to insert into or delete from a SqlInjectionMatchSet. For more information, see the applicable data types:<br>- SqlInjectionMatchSetUpdate: Contains `Action` and `SqlInjectionMatchTuple`<br>- SqlInjectionMatchTuple: Contains `FieldToMatch` and `TextTransformation`<br>- FieldToMatch: Contains `Data` and `Type` |

Response (`UpdateSqlInjectionMatchSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ChangeToken` | string | length 1..128; pattern `\S` | The `ChangeToken` that you used to submit the `UpdateSqlInjectionMatchSet` request. You can also use this value to query the status of the request. For more information, see GetChangeTokenStatus. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception), [`WAFInvalidOperationException`](shapes-1.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-1.md#wafinvalidparameterexception), [`WAFLimitsExceededException`](shapes-1.md#waflimitsexceededexception), [`WAFNonexistentContainerException`](shapes-1.md#wafnonexistentcontainerexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception), [`WAFStaleDataException`](shapes-1.md#wafstaledataexception)

### `UpdateWebACL`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Inserts or deletes ActivatedRule objects in a `WebACL`. Each `Rule` identifies web requests that you want to allow, block, or count. When you update a `WebACL`, you specify the following values:<br>- A default action for the `WebACL`, either `ALLOW` or `BLOCK`. AWS WAF performs the default action if a request doesn't match the criteria in any of the `Rules` in a `WebACL`.<br>- The `Rules` that you want to add or delete. If you want to replace one `Rule` with another, you delete the existing `Rule` and add the new one.<br>- For each `Rule`, whether you want AWS WAF to allow requests, block requests, or count requests that match the conditions in the `Rule`.<br>- The order in which you want AWS WAF to evaluate the `Rules` in a `WebACL`. If you add more than one `Rule` to a `WebACL`, AWS WAF evaluates each request against the `Rules` in order based on the value of `Priority`. (The `Rule` that has the lowest value for `Priority` is evaluated first.) When a web request matches all the predicates (such as `ByteMatchSets` and `IPSets`) in a `Rule`, AWS WAF immediately takes the corresponding action, allow or block, and doesn't evaluate the request against the remaining `Rules` in the `WebACL`, if any.<br>To create and configure a `WebACL`, perform the following steps:<br>- Create and update the predicates that you want to include in `Rules`. For more information, see CreateByteMatchSet, UpdateByteMatchSet, CreateIPSet, UpdateIPSet, CreateSqlInjectionMatchSet, and UpdateSqlInjectionMatchSet.<br>- Create and update the `Rules` that you want to include in the `WebACL`. For more information, see CreateRule and UpdateRule.<br>- Create a `WebACL`. See CreateWebACL.<br>- Use `GetChangeToken` to get the change token that you provide in the `ChangeToken` parameter of an UpdateWebACL request.<br>- Submit an `UpdateWebACL` request to specify the `Rules` that you want to include in the `WebACL`, to specify the default action, and to associate the `WebACL` with a CloudFront distribution.<br>The `ActivatedRule` can be a rule group. If you specify a rule group as your `ActivatedRule` , you can exclude specific rules from that rule group.<br>If you already have a rule group associated with a web ACL and want to submit an `UpdateWebACL` request to exclude certain rules from that rule group, you must first remove the rule group from the web ACL, the re-insert it again, specifying the excluded rules. For details, see ActivatedRule$ExcludedRules .<br>Be aware that if you try to add a RATE_BASED rule to a web ACL without setting the rule type when first creating the rule, the UpdateWebACL request will fail because the request tries to add a REGULAR rule (the default rule type) with the specified ID, which does not exist.<br>For more information about how to use the AWS WAF API to allow or block HTTP requests, see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/).
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.UpdateWebACL`
- CLI: `aws waf-regional update-web-acl`
- boto3: `update_web_acl` (client `waf-regional`)
- IAM actions: `waf-regional:UpdateWebACL`

Request (`UpdateWebACLRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WebACLId` | string | yes | length 1..128; pattern `\S` | The `WebACLId` of the WebACL that you want to update. `WebACLId` is returned by CreateWebACL and by ListWebACLs. |
| `ChangeToken` | string | yes | length 1..128; pattern `\S` | The value returned by the most recent call to GetChangeToken. |
| `Updates` | list<[WebACLUpdate](shapes-1.md#webaclupdate)> | no |  | An array of updates to make to the WebACL.<br>An array of `WebACLUpdate` objects that you want to insert into or delete from a WebACL. For more information, see the applicable data types:<br>- WebACLUpdate: Contains `Action` and `ActivatedRule`<br>- ActivatedRule: Contains `Action`, `OverrideAction`, `Priority`, `RuleId`, and `Type`. `ActivatedRule\|OverrideAction` applies only when updating or adding a `RuleGroup` to a `WebACL`. In this case, you do not use `ActivatedRule\|Action`. For all other update requests, `ActivatedRule\|Action` is used instead of `ActivatedRule\|OverrideAction`.<br>- WafAction: Contains `Type` |
| `DefaultAction` | [WafAction](shapes-1.md#wafaction) | no |  | A default action for the web ACL, either ALLOW or BLOCK. AWS WAF performs the default action if a request doesn't match the criteria in any of the rules in a web ACL. |

Response (`UpdateWebACLResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ChangeToken` | string | length 1..128; pattern `\S` | The `ChangeToken` that you used to submit the `UpdateWebACL` request. You can also use this value to query the status of the request. For more information, see GetChangeTokenStatus. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception), [`WAFInvalidOperationException`](shapes-1.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-1.md#wafinvalidparameterexception), [`WAFLimitsExceededException`](shapes-1.md#waflimitsexceededexception), [`WAFNonexistentContainerException`](shapes-1.md#wafnonexistentcontainerexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception), [`WAFReferencedItemException`](shapes-1.md#wafreferenceditemexception), [`WAFStaleDataException`](shapes-1.md#wafstaledataexception), [`WAFSubscriptionNotFoundException`](shapes-1.md#wafsubscriptionnotfoundexception)

### `UpdateXssMatchSet`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Inserts or deletes XssMatchTuple objects (filters) in an XssMatchSet. For each `XssMatchTuple` object, you specify the following values:<br>- `Action`: Whether to insert the object into or delete the object from the array. To change an `XssMatchTuple`, you delete the existing object and add a new one.<br>- `FieldToMatch`: The part of web requests that you want AWS WAF to inspect and, if you want AWS WAF to inspect a header or custom query parameter, the name of the header or parameter.<br>- `TextTransformation`: Which text transformation, if any, to perform on the web request before inspecting the request for cross-site scripting attacks.<br>You can only specify a single type of TextTransformation.<br>You use `XssMatchSet` objects to specify which CloudFront requests that you want to allow, block, or count. For example, if you're receiving requests that contain cross-site scripting attacks in the request body and you want to block the requests, you can create an `XssMatchSet` with the applicable settings, and then configure AWS WAF to block the requests.<br>To create and configure an `XssMatchSet`, perform the following steps:<br>- Submit a CreateXssMatchSet request.<br>- Use GetChangeToken to get the change token that you provide in the `ChangeToken` parameter of an UpdateIPSet request.<br>- Submit an `UpdateXssMatchSet` request to specify the parts of web requests that you want AWS WAF to inspect for cross-site scripting attacks.<br>For more information about how to use the AWS WAF API to allow or block HTTP requests, see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/).
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.UpdateXssMatchSet`
- CLI: `aws waf-regional update-xss-match-set`
- boto3: `update_xss_match_set` (client `waf-regional`)
- IAM actions: `waf-regional:UpdateXssMatchSet`

Request (`UpdateXssMatchSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `XssMatchSetId` | string | yes | length 1..128; pattern `\S` | The `XssMatchSetId` of the `XssMatchSet` that you want to update. `XssMatchSetId` is returned by CreateXssMatchSet and by ListXssMatchSets. |
| `ChangeToken` | string | yes | length 1..128; pattern `\S` | The value returned by the most recent call to GetChangeToken. |
| `Updates` | list<[XssMatchSetUpdate](shapes-1.md#xssmatchsetupdate)> | yes | length 1.. | An array of `XssMatchSetUpdate` objects that you want to insert into or delete from an XssMatchSet. For more information, see the applicable data types:<br>- XssMatchSetUpdate: Contains `Action` and `XssMatchTuple`<br>- XssMatchTuple: Contains `FieldToMatch` and `TextTransformation`<br>- FieldToMatch: Contains `Data` and `Type` |

Response (`UpdateXssMatchSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ChangeToken` | string | length 1..128; pattern `\S` | The `ChangeToken` that you used to submit the `UpdateXssMatchSet` request. You can also use this value to query the status of the request. For more information, see GetChangeTokenStatus. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception), [`WAFInvalidOperationException`](shapes-1.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-1.md#wafinvalidparameterexception), [`WAFLimitsExceededException`](shapes-1.md#waflimitsexceededexception), [`WAFNonexistentContainerException`](shapes-1.md#wafnonexistentcontainerexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception), [`WAFStaleDataException`](shapes-1.md#wafstaledataexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/waf-regional/service/2016-11-28/waf-regional-2016-11-28.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_waf-regional.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/waf-regional/2016-11-28/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 7 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/waf-regional/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
