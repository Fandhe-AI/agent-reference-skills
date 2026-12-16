---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/waf-regional/service/2016-11-28/waf-regional-2016-11-28.json
---

# AWS WAF Regional operations (waf-regional) (part 1/2)

## Signature / Usage

Operations of `waf-regional` (sdkId `WAF Regional`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `AssociateWebACL`

- Note:<br>This is AWS WAF Classic Regional documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Associates a web ACL with a resource, either an application load balancer or Amazon API Gateway stage.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.AssociateWebACL`
- CLI: `aws waf-regional associate-web-acl`
- boto3: `associate_web_acl` (client `waf-regional`)
- IAM actions: `waf-regional:AssociateWebACL`, `apigateway:SetWebACL`, `elasticloadbalancing:SetWebAcl`

Request (`AssociateWebACLRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WebACLId` | string | yes | length 1..128; pattern `\S` | A unique identifier (ID) for the web ACL. |
| `ResourceArn` | string | yes | length 1..1224; pattern `\S` | The ARN (Amazon Resource Name) of the resource to be protected, either an application load balancer or Amazon API Gateway stage.<br>The ARN should be in one of the following formats:<br>- For an Application Load Balancer: `arn:aws:elasticloadbalancing:region:account-id:loadbalancer/app/load-balancer-name/load-balancer-id`<br>- For an Amazon API Gateway stage: `arn:aws:apigateway:region::/restapis/api-id/stages/stage-name` |

Response (`AssociateWebACLResponse`):

(no members)

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception), [`WAFInvalidParameterException`](shapes-1.md#wafinvalidparameterexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception), [`WAFUnavailableEntityException`](shapes-1.md#wafunavailableentityexception)

### `CreateByteMatchSet`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Creates a `ByteMatchSet`. You then use UpdateByteMatchSet to identify the part of a web request that you want AWS WAF to inspect, such as the values of the `User-Agent` header or the query string. For example, you can create a `ByteMatchSet` that matches any requests with `User-Agent` headers that contain the string `BadBot`. You can then configure AWS WAF to reject those requests.<br>To create and configure a `ByteMatchSet`, perform the following steps:<br>- Use GetChangeToken to get the change token that you provide in the `ChangeToken` parameter of a `CreateByteMatchSet` request.<br>- Submit a `CreateByteMatchSet` request.<br>- Use `GetChangeToken` to get the change token that you provide in the `ChangeToken` parameter of an `UpdateByteMatchSet` request.<br>- Submit an UpdateByteMatchSet request to specify the part of the request that you want AWS WAF to inspect (for example, the header or the URI) and the value that you want AWS WAF to watch for.<br>For more information about how to use the AWS WAF API to allow or block HTTP requests, see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/).
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.CreateByteMatchSet`
- CLI: `aws waf-regional create-byte-match-set`
- boto3: `create_byte_match_set` (client `waf-regional`)
- IAM actions: `waf-regional:CreateByteMatchSet`

Request (`CreateByteMatchSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `\S` | A friendly name or description of the ByteMatchSet. You can't change `Name` after you create a `ByteMatchSet`. |
| `ChangeToken` | string | yes | length 1..128; pattern `\S` | The value returned by the most recent call to GetChangeToken. |

Response (`CreateByteMatchSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ByteMatchSet` | [ByteMatchSet](shapes-1.md#bytematchset) |  | A ByteMatchSet that contains no `ByteMatchTuple` objects. |
| `ChangeToken` | string | length 1..128; pattern `\S` | The `ChangeToken` that you used to submit the `CreateByteMatchSet` request. You can also use this value to query the status of the request. For more information, see GetChangeTokenStatus. |

Errors: [`WAFDisallowedNameException`](shapes-1.md#wafdisallowednameexception), [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception), [`WAFInvalidParameterException`](shapes-1.md#wafinvalidparameterexception), [`WAFLimitsExceededException`](shapes-1.md#waflimitsexceededexception), [`WAFStaleDataException`](shapes-1.md#wafstaledataexception)

### `CreateGeoMatchSet`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Creates an GeoMatchSet, which you use to specify which web requests you want to allow or block based on the country that the requests originate from. For example, if you're receiving a lot of requests from one or more countries and you want to block the requests, you can create an `GeoMatchSet` that contains those countries and then configure AWS WAF to block the requests.<br>To create and configure a `GeoMatchSet`, perform the following steps:<br>- Use GetChangeToken to get the change token that you provide in the `ChangeToken` parameter of a `CreateGeoMatchSet` request.<br>- Submit a `CreateGeoMatchSet` request.<br>- Use `GetChangeToken` to get the change token that you provide in the `ChangeToken` parameter of an UpdateGeoMatchSet request.<br>- Submit an `UpdateGeoMatchSetSet` request to specify the countries that you want AWS WAF to watch for.<br>For more information about how to use the AWS WAF API to allow or block HTTP requests, see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/).
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.CreateGeoMatchSet`
- CLI: `aws waf-regional create-geo-match-set`
- boto3: `create_geo_match_set` (client `waf-regional`)
- IAM actions: `waf-regional:CreateGeoMatchSet`

Request (`CreateGeoMatchSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `\S` | A friendly name or description of the GeoMatchSet. You can't change `Name` after you create the `GeoMatchSet`. |
| `ChangeToken` | string | yes | length 1..128; pattern `\S` | The value returned by the most recent call to GetChangeToken. |

Response (`CreateGeoMatchSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GeoMatchSet` | [GeoMatchSet](shapes-1.md#geomatchset) |  | The GeoMatchSet returned in the `CreateGeoMatchSet` response. The `GeoMatchSet` contains no `GeoMatchConstraints`. |
| `ChangeToken` | string | length 1..128; pattern `\S` | The `ChangeToken` that you used to submit the `CreateGeoMatchSet` request. You can also use this value to query the status of the request. For more information, see GetChangeTokenStatus. |

Errors: [`WAFDisallowedNameException`](shapes-1.md#wafdisallowednameexception), [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception), [`WAFInvalidParameterException`](shapes-1.md#wafinvalidparameterexception), [`WAFLimitsExceededException`](shapes-1.md#waflimitsexceededexception), [`WAFStaleDataException`](shapes-1.md#wafstaledataexception)

### `CreateIPSet`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Creates an IPSet, which you use to specify which web requests that you want to allow or block based on the IP addresses that the requests originate from. For example, if you're receiving a lot of requests from one or more individual IP addresses or one or more ranges of IP addresses and you want to block the requests, you can create an `IPSet` that contains those IP addresses and then configure AWS WAF to block the requests.<br>To create and configure an `IPSet`, perform the following steps:<br>- Use GetChangeToken to get the change token that you provide in the `ChangeToken` parameter of a `CreateIPSet` request.<br>- Submit a `CreateIPSet` request.<br>- Use `GetChangeToken` to get the change token that you provide in the `ChangeToken` parameter of an UpdateIPSet request.<br>- Submit an `UpdateIPSet` request to specify the IP addresses that you want AWS WAF to watch for.<br>For more information about how to use the AWS WAF API to allow or block HTTP requests, see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/).
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.CreateIPSet`
- CLI: `aws waf-regional create-ip-set`
- boto3: `create_ip_set` (client `waf-regional`)
- IAM actions: `waf-regional:CreateIPSet`

Request (`CreateIPSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `\S` | A friendly name or description of the IPSet. You can't change `Name` after you create the `IPSet`. |
| `ChangeToken` | string | yes | length 1..128; pattern `\S` | The value returned by the most recent call to GetChangeToken. |

Response (`CreateIPSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IPSet` | [IPSet](shapes-1.md#ipset) |  | The IPSet returned in the `CreateIPSet` response. |
| `ChangeToken` | string | length 1..128; pattern `\S` | The `ChangeToken` that you used to submit the `CreateIPSet` request. You can also use this value to query the status of the request. For more information, see GetChangeTokenStatus. |

Errors: [`WAFDisallowedNameException`](shapes-1.md#wafdisallowednameexception), [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception), [`WAFInvalidParameterException`](shapes-1.md#wafinvalidparameterexception), [`WAFLimitsExceededException`](shapes-1.md#waflimitsexceededexception), [`WAFStaleDataException`](shapes-1.md#wafstaledataexception)

### `CreateRateBasedRule`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Creates a RateBasedRule. The `RateBasedRule` contains a `RateLimit`, which specifies the maximum number of requests that AWS WAF allows from a specified IP address in a five-minute period. The `RateBasedRule` also contains the `IPSet` objects, `ByteMatchSet` objects, and other predicates that identify the requests that you want to count or block if these requests exceed the `RateLimit`.<br>If you add more than one predicate to a `RateBasedRule`, a request not only must exceed the `RateLimit`, but it also must match all the conditions to be counted or blocked. For example, suppose you add the following to a `RateBasedRule`:<br>- An `IPSet` that matches the IP address `192.0.2.44/32`<br>- A `ByteMatchSet` that matches `BadBot` in the `User-Agent` header<br>Further, you specify a `RateLimit` of 1,000.<br>You then add the `RateBasedRule` to a `WebACL` and specify that you want to block requests that meet the conditions in the rule. For a request to be blocked, it must come from the IP address 192.0.2.44 and the `User-Agent` header in the request must contain the value `BadBot`. Further, requests that match these two conditions must be received at a rate of more than 1,000 requests every five minutes. If both conditions are met and the rate is exceeded, AWS WAF blocks the requests. If the rate drops below 1,000 for a five-minute period, AWS WAF no longer blocks the requests.<br>As a second example, suppose you want to limit requests to a particular page on your site. To do this, you could add the following to a `RateBasedRule`:<br>- A `ByteMatchSet` with `FieldToMatch` of `URI`<br>- A `PositionalConstraint` of `STARTS_WITH`<br>- A `TargetString` of `login`<br>Further, you specify a `RateLimit` of 1,000.<br>By adding this `RateBasedRule` to a `WebACL`, you could limit requests to your login page without affecting the rest of your site.<br>To create and configure a `RateBasedRule`, perform the following steps:<br>- Create and update the predicates that you want to include in the rule. For more information, see CreateByteMatchSet, CreateIPSet, and CreateSqlInjectionMatchSet.<br>- Use GetChangeToken to get the change token that you provide in the `ChangeToken` parameter of a `CreateRule` request.<br>- Submit a `CreateRateBasedRule` request.<br>- Use `GetChangeToken` to get the change token that you provide in the `ChangeToken` parameter of an UpdateRule request.<br>- Submit an `UpdateRateBasedRule` request to specify the predicates that you want to include in the rule.<br>- Create and update a `WebACL` that contains the `RateBasedRule`. For more information, see CreateWebACL.<br>For more information about how to use the AWS WAF API to allow or block HTTP requests, see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/).
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.CreateRateBasedRule`
- CLI: `aws waf-regional create-rate-based-rule`
- boto3: `create_rate_based_rule` (client `waf-regional`)
- IAM actions: `waf-regional:CreateRateBasedRule`, `waf-regional:TagResource`

Request (`CreateRateBasedRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `\S` | A friendly name or description of the RateBasedRule. You can't change the name of a `RateBasedRule` after you create it. |
| `MetricName` | string | yes | length 1..128; pattern `\S` | A friendly name or description for the metrics for this `RateBasedRule`. The name can contain only alphanumeric characters (A-Z, a-z, 0-9), with maximum length 128 and minimum length one. It can't contain whitespace or metric names reserved for AWS WAF, including "All" and "Default_Action." You can't change the name of the metric after you create the `RateBasedRule`. |
| `RateKey` | [RateKey](shapes-1.md#ratekey) | yes |  | The field that AWS WAF uses to determine if requests are likely arriving from a single source and thus subject to rate monitoring. The only valid value for `RateKey` is `IP`. `IP` indicates that requests that arrive from the same IP address are subject to the `RateLimit` that is specified in the `RateBasedRule`. |
| `RateLimit` | long | yes | range 100..2000000000 | The maximum number of requests, which have an identical value in the field that is specified by `RateKey`, allowed in a five-minute period. If the number of requests exceeds the `RateLimit` and the other predicates specified in the rule are also met, AWS WAF triggers the action that is specified for this rule. |
| `ChangeToken` | string | yes | length 1..128; pattern `\S` | The `ChangeToken` that you used to submit the `CreateRateBasedRule` request. You can also use this value to query the status of the request. For more information, see GetChangeTokenStatus. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1.. |  |

Response (`CreateRateBasedRuleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Rule` | [RateBasedRule](shapes-1.md#ratebasedrule) |  | The RateBasedRule that is returned in the `CreateRateBasedRule` response. |
| `ChangeToken` | string | length 1..128; pattern `\S` | The `ChangeToken` that you used to submit the `CreateRateBasedRule` request. You can also use this value to query the status of the request. For more information, see GetChangeTokenStatus. |

Errors: [`WAFBadRequestException`](shapes-1.md#wafbadrequestexception), [`WAFDisallowedNameException`](shapes-1.md#wafdisallowednameexception), [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidParameterException`](shapes-1.md#wafinvalidparameterexception), [`WAFLimitsExceededException`](shapes-1.md#waflimitsexceededexception), [`WAFStaleDataException`](shapes-1.md#wafstaledataexception), [`WAFTagOperationException`](shapes-1.md#waftagoperationexception), [`WAFTagOperationInternalErrorException`](shapes-1.md#waftagoperationinternalerrorexception)

### `CreateRegexMatchSet`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Creates a RegexMatchSet. You then use UpdateRegexMatchSet to identify the part of a web request that you want AWS WAF to inspect, such as the values of the `User-Agent` header or the query string. For example, you can create a `RegexMatchSet` that contains a `RegexMatchTuple` that looks for any requests with `User-Agent` headers that match a `RegexPatternSet` with pattern `B[a@]dB[o0]t`. You can then configure AWS WAF to reject those requests.<br>To create and configure a `RegexMatchSet`, perform the following steps:<br>- Use GetChangeToken to get the change token that you provide in the `ChangeToken` parameter of a `CreateRegexMatchSet` request.<br>- Submit a `CreateRegexMatchSet` request.<br>- Use `GetChangeToken` to get the change token that you provide in the `ChangeToken` parameter of an `UpdateRegexMatchSet` request.<br>- Submit an UpdateRegexMatchSet request to specify the part of the request that you want AWS WAF to inspect (for example, the header or the URI) and the value, using a `RegexPatternSet`, that you want AWS WAF to watch for.<br>For more information about how to use the AWS WAF API to allow or block HTTP requests, see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/).
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.CreateRegexMatchSet`
- CLI: `aws waf-regional create-regex-match-set`
- boto3: `create_regex_match_set` (client `waf-regional`)
- IAM actions: `waf-regional:CreateRegexMatchSet`

Request (`CreateRegexMatchSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `\S` | A friendly name or description of the RegexMatchSet. You can't change `Name` after you create a `RegexMatchSet`. |
| `ChangeToken` | string | yes | length 1..128; pattern `\S` | The value returned by the most recent call to GetChangeToken. |

Response (`CreateRegexMatchSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RegexMatchSet` | [RegexMatchSet](shapes-1.md#regexmatchset) |  | A RegexMatchSet that contains no `RegexMatchTuple` objects. |
| `ChangeToken` | string | length 1..128; pattern `\S` | The `ChangeToken` that you used to submit the `CreateRegexMatchSet` request. You can also use this value to query the status of the request. For more information, see GetChangeTokenStatus. |

Errors: [`WAFDisallowedNameException`](shapes-1.md#wafdisallowednameexception), [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFLimitsExceededException`](shapes-1.md#waflimitsexceededexception), [`WAFStaleDataException`](shapes-1.md#wafstaledataexception)

### `CreateRegexPatternSet`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Creates a `RegexPatternSet`. You then use UpdateRegexPatternSet to specify the regular expression (regex) pattern that you want AWS WAF to search for, such as `B[a@]dB[o0]t`. You can then configure AWS WAF to reject those requests.<br>To create and configure a `RegexPatternSet`, perform the following steps:<br>- Use GetChangeToken to get the change token that you provide in the `ChangeToken` parameter of a `CreateRegexPatternSet` request.<br>- Submit a `CreateRegexPatternSet` request.<br>- Use `GetChangeToken` to get the change token that you provide in the `ChangeToken` parameter of an `UpdateRegexPatternSet` request.<br>- Submit an UpdateRegexPatternSet request to specify the string that you want AWS WAF to watch for.<br>For more information about how to use the AWS WAF API to allow or block HTTP requests, see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/).
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.CreateRegexPatternSet`
- CLI: `aws waf-regional create-regex-pattern-set`
- boto3: `create_regex_pattern_set` (client `waf-regional`)
- IAM actions: `waf-regional:CreateRegexPatternSet`

Request (`CreateRegexPatternSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `\S` | A friendly name or description of the RegexPatternSet. You can't change `Name` after you create a `RegexPatternSet`. |
| `ChangeToken` | string | yes | length 1..128; pattern `\S` | The value returned by the most recent call to GetChangeToken. |

Response (`CreateRegexPatternSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RegexPatternSet` | [RegexPatternSet](shapes-1.md#regexpatternset) |  | A RegexPatternSet that contains no objects. |
| `ChangeToken` | string | length 1..128; pattern `\S` | The `ChangeToken` that you used to submit the `CreateRegexPatternSet` request. You can also use this value to query the status of the request. For more information, see GetChangeTokenStatus. |

Errors: [`WAFDisallowedNameException`](shapes-1.md#wafdisallowednameexception), [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFLimitsExceededException`](shapes-1.md#waflimitsexceededexception), [`WAFStaleDataException`](shapes-1.md#wafstaledataexception)

### `CreateRule`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Creates a `Rule`, which contains the `IPSet` objects, `ByteMatchSet` objects, and other predicates that identify the requests that you want to block. If you add more than one predicate to a `Rule`, a request must match all of the specifications to be allowed or blocked. For example, suppose that you add the following to a `Rule`:<br>- An `IPSet` that matches the IP address `192.0.2.44/32`<br>- A `ByteMatchSet` that matches `BadBot` in the `User-Agent` header<br>You then add the `Rule` to a `WebACL` and specify that you want to blocks requests that satisfy the `Rule`. For a request to be blocked, it must come from the IP address 192.0.2.44 and the `User-Agent` header in the request must contain the value `BadBot`.<br>To create and configure a `Rule`, perform the following steps:<br>- Create and update the predicates that you want to include in the `Rule`. For more information, see CreateByteMatchSet, CreateIPSet, and CreateSqlInjectionMatchSet.<br>- Use GetChangeToken to get the change token that you provide in the `ChangeToken` parameter of a `CreateRule` request.<br>- Submit a `CreateRule` request.<br>- Use `GetChangeToken` to get the change token that you provide in the `ChangeToken` parameter of an UpdateRule request.<br>- Submit an `UpdateRule` request to specify the predicates that you want to include in the `Rule`.<br>- Create and update a `WebACL` that contains the `Rule`. For more information, see CreateWebACL.<br>For more information about how to use the AWS WAF API to allow or block HTTP requests, see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/).
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.CreateRule`
- CLI: `aws waf-regional create-rule`
- boto3: `create_rule` (client `waf-regional`)
- IAM actions: `waf-regional:CreateRule`, `waf-regional:TagResource`

Request (`CreateRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `\S` | A friendly name or description of the Rule. You can't change the name of a `Rule` after you create it. |
| `MetricName` | string | yes | length 1..128; pattern `\S` | A friendly name or description for the metrics for this `Rule`. The name can contain only alphanumeric characters (A-Z, a-z, 0-9), with maximum length 128 and minimum length one. It can't contain whitespace or metric names reserved for AWS WAF, including "All" and "Default_Action." You can't change the name of the metric after you create the `Rule`. |
| `ChangeToken` | string | yes | length 1..128; pattern `\S` | The value returned by the most recent call to GetChangeToken. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1.. |  |

Response (`CreateRuleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Rule` | [Rule](shapes-1.md#rule) |  | The Rule returned in the `CreateRule` response. |
| `ChangeToken` | string | length 1..128; pattern `\S` | The `ChangeToken` that you used to submit the `CreateRule` request. You can also use this value to query the status of the request. For more information, see GetChangeTokenStatus. |

Errors: [`WAFBadRequestException`](shapes-1.md#wafbadrequestexception), [`WAFDisallowedNameException`](shapes-1.md#wafdisallowednameexception), [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidParameterException`](shapes-1.md#wafinvalidparameterexception), [`WAFLimitsExceededException`](shapes-1.md#waflimitsexceededexception), [`WAFStaleDataException`](shapes-1.md#wafstaledataexception), [`WAFTagOperationException`](shapes-1.md#waftagoperationexception), [`WAFTagOperationInternalErrorException`](shapes-1.md#waftagoperationinternalerrorexception)

### `CreateRuleGroup`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Creates a `RuleGroup`. A rule group is a collection of predefined rules that you add to a web ACL. You use UpdateRuleGroup to add rules to the rule group.<br>Rule groups are subject to the following limits:<br>- Three rule groups per account. You can request an increase to this limit by contacting customer support.<br>- One rule group per web ACL.<br>- Ten rules per rule group.<br>For more information about how to use the AWS WAF API to allow or block HTTP requests, see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/).
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.CreateRuleGroup`
- CLI: `aws waf-regional create-rule-group`
- boto3: `create_rule_group` (client `waf-regional`)
- IAM actions: `waf-regional:CreateRuleGroup`, `waf-regional:TagResource`

Request (`CreateRuleGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `\S` | A friendly name or description of the RuleGroup. You can't change `Name` after you create a `RuleGroup`. |
| `MetricName` | string | yes | length 1..128; pattern `\S` | A friendly name or description for the metrics for this `RuleGroup`. The name can contain only alphanumeric characters (A-Z, a-z, 0-9), with maximum length 128 and minimum length one. It can't contain whitespace or metric names reserved for AWS WAF, including "All" and "Default_Action." You can't change the name of the metric after you create the `RuleGroup`. |
| `ChangeToken` | string | yes | length 1..128; pattern `\S` | The value returned by the most recent call to GetChangeToken. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1.. |  |

Response (`CreateRuleGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RuleGroup` | [RuleGroup](shapes-1.md#rulegroup) |  | An empty RuleGroup. |
| `ChangeToken` | string | length 1..128; pattern `\S` | The `ChangeToken` that you used to submit the `CreateRuleGroup` request. You can also use this value to query the status of the request. For more information, see GetChangeTokenStatus. |

Errors: [`WAFBadRequestException`](shapes-1.md#wafbadrequestexception), [`WAFDisallowedNameException`](shapes-1.md#wafdisallowednameexception), [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFLimitsExceededException`](shapes-1.md#waflimitsexceededexception), [`WAFStaleDataException`](shapes-1.md#wafstaledataexception), [`WAFTagOperationException`](shapes-1.md#waftagoperationexception), [`WAFTagOperationInternalErrorException`](shapes-1.md#waftagoperationinternalerrorexception)

### `CreateSizeConstraintSet`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Creates a `SizeConstraintSet`. You then use UpdateSizeConstraintSet to identify the part of a web request that you want AWS WAF to check for length, such as the length of the `User-Agent` header or the length of the query string. For example, you can create a `SizeConstraintSet` that matches any requests that have a query string that is longer than 100 bytes. You can then configure AWS WAF to reject those requests.<br>To create and configure a `SizeConstraintSet`, perform the following steps:<br>- Use GetChangeToken to get the change token that you provide in the `ChangeToken` parameter of a `CreateSizeConstraintSet` request.<br>- Submit a `CreateSizeConstraintSet` request.<br>- Use `GetChangeToken` to get the change token that you provide in the `ChangeToken` parameter of an `UpdateSizeConstraintSet` request.<br>- Submit an UpdateSizeConstraintSet request to specify the part of the request that you want AWS WAF to inspect (for example, the header or the URI) and the value that you want AWS WAF to watch for.<br>For more information about how to use the AWS WAF API to allow or block HTTP requests, see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/).
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.CreateSizeConstraintSet`
- CLI: `aws waf-regional create-size-constraint-set`
- boto3: `create_size_constraint_set` (client `waf-regional`)
- IAM actions: `waf-regional:CreateSizeConstraintSet`

Request (`CreateSizeConstraintSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `\S` | A friendly name or description of the SizeConstraintSet. You can't change `Name` after you create a `SizeConstraintSet`. |
| `ChangeToken` | string | yes | length 1..128; pattern `\S` | The value returned by the most recent call to GetChangeToken. |

Response (`CreateSizeConstraintSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SizeConstraintSet` | [SizeConstraintSet](shapes-1.md#sizeconstraintset) |  | A SizeConstraintSet that contains no `SizeConstraint` objects. |
| `ChangeToken` | string | length 1..128; pattern `\S` | The `ChangeToken` that you used to submit the `CreateSizeConstraintSet` request. You can also use this value to query the status of the request. For more information, see GetChangeTokenStatus. |

Errors: [`WAFDisallowedNameException`](shapes-1.md#wafdisallowednameexception), [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception), [`WAFInvalidParameterException`](shapes-1.md#wafinvalidparameterexception), [`WAFLimitsExceededException`](shapes-1.md#waflimitsexceededexception), [`WAFStaleDataException`](shapes-1.md#wafstaledataexception)

### `CreateSqlInjectionMatchSet`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Creates a SqlInjectionMatchSet, which you use to allow, block, or count requests that contain snippets of SQL code in a specified part of web requests. AWS WAF searches for character sequences that are likely to be malicious strings.<br>To create and configure a `SqlInjectionMatchSet`, perform the following steps:<br>- Use GetChangeToken to get the change token that you provide in the `ChangeToken` parameter of a `CreateSqlInjectionMatchSet` request.<br>- Submit a `CreateSqlInjectionMatchSet` request.<br>- Use `GetChangeToken` to get the change token that you provide in the `ChangeToken` parameter of an UpdateSqlInjectionMatchSet request.<br>- Submit an UpdateSqlInjectionMatchSet request to specify the parts of web requests in which you want to allow, block, or count malicious SQL code.<br>For more information about how to use the AWS WAF API to allow or block HTTP requests, see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/).
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.CreateSqlInjectionMatchSet`
- CLI: `aws waf-regional create-sql-injection-match-set`
- boto3: `create_sql_injection_match_set` (client `waf-regional`)
- IAM actions: `waf-regional:CreateSqlInjectionMatchSet`

Request (`CreateSqlInjectionMatchSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `\S` | A friendly name or description for the SqlInjectionMatchSet that you're creating. You can't change `Name` after you create the `SqlInjectionMatchSet`. |
| `ChangeToken` | string | yes | length 1..128; pattern `\S` | The value returned by the most recent call to GetChangeToken. |

Response (`CreateSqlInjectionMatchSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SqlInjectionMatchSet` | [SqlInjectionMatchSet](shapes-1.md#sqlinjectionmatchset) |  | A SqlInjectionMatchSet. |
| `ChangeToken` | string | length 1..128; pattern `\S` | The `ChangeToken` that you used to submit the `CreateSqlInjectionMatchSet` request. You can also use this value to query the status of the request. For more information, see GetChangeTokenStatus. |

Errors: [`WAFDisallowedNameException`](shapes-1.md#wafdisallowednameexception), [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception), [`WAFInvalidParameterException`](shapes-1.md#wafinvalidparameterexception), [`WAFLimitsExceededException`](shapes-1.md#waflimitsexceededexception), [`WAFStaleDataException`](shapes-1.md#wafstaledataexception)

### `CreateWebACL`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Creates a `WebACL`, which contains the `Rules` that identify the CloudFront web requests that you want to allow, block, or count. AWS WAF evaluates `Rules` in order based on the value of `Priority` for each `Rule`.<br>You also specify a default action, either `ALLOW` or `BLOCK`. If a web request doesn't match any of the `Rules` in a `WebACL`, AWS WAF responds to the request with the default action.<br>To create and configure a `WebACL`, perform the following steps:<br>- Create and update the `ByteMatchSet` objects and other predicates that you want to include in `Rules`. For more information, see CreateByteMatchSet, UpdateByteMatchSet, CreateIPSet, UpdateIPSet, CreateSqlInjectionMatchSet, and UpdateSqlInjectionMatchSet.<br>- Create and update the `Rules` that you want to include in the `WebACL`. For more information, see CreateRule and UpdateRule.<br>- Use GetChangeToken to get the change token that you provide in the `ChangeToken` parameter of a `CreateWebACL` request.<br>- Submit a `CreateWebACL` request.<br>- Use `GetChangeToken` to get the change token that you provide in the `ChangeToken` parameter of an UpdateWebACL request.<br>- Submit an UpdateWebACL request to specify the `Rules` that you want to include in the `WebACL`, to specify the default action, and to associate the `WebACL` with a CloudFront distribution.<br>For more information about how to use the AWS WAF API, see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/).
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.CreateWebACL`
- CLI: `aws waf-regional create-web-acl`
- boto3: `create_web_acl` (client `waf-regional`)
- IAM actions: `waf-regional:CreateWebACL`, `waf-regional:TagResource`

Request (`CreateWebACLRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `\S` | A friendly name or description of the WebACL. You can't change `Name` after you create the `WebACL`. |
| `MetricName` | string | yes | length 1..128; pattern `\S` | A friendly name or description for the metrics for this `WebACL`.The name can contain only alphanumeric characters (A-Z, a-z, 0-9), with maximum length 128 and minimum length one. It can't contain whitespace or metric names reserved for AWS WAF, including "All" and "Default_Action." You can't change `MetricName` after you create the `WebACL`. |
| `DefaultAction` | [WafAction](shapes-1.md#wafaction) | yes |  | The action that you want AWS WAF to take when a request doesn't match the criteria specified in any of the `Rule` objects that are associated with the `WebACL`. |
| `ChangeToken` | string | yes | length 1..128; pattern `\S` | The value returned by the most recent call to GetChangeToken. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1.. |  |

Response (`CreateWebACLResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WebACL` | [WebACL](shapes-1.md#webacl) |  | The WebACL returned in the `CreateWebACL` response. |
| `ChangeToken` | string | length 1..128; pattern `\S` | The `ChangeToken` that you used to submit the `CreateWebACL` request. You can also use this value to query the status of the request. For more information, see GetChangeTokenStatus. |

Errors: [`WAFBadRequestException`](shapes-1.md#wafbadrequestexception), [`WAFDisallowedNameException`](shapes-1.md#wafdisallowednameexception), [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception), [`WAFInvalidParameterException`](shapes-1.md#wafinvalidparameterexception), [`WAFLimitsExceededException`](shapes-1.md#waflimitsexceededexception), [`WAFStaleDataException`](shapes-1.md#wafstaledataexception), [`WAFTagOperationException`](shapes-1.md#waftagoperationexception), [`WAFTagOperationInternalErrorException`](shapes-1.md#waftagoperationinternalerrorexception)

### `CreateWebACLMigrationStack`

- Creates an AWS CloudFormation WAFV2 template for the specified web ACL in the specified Amazon S3 bucket. Then, in CloudFormation, you create a stack from the template, to create the web ACL and its resources in AWS WAFV2. Use this to migrate your AWS WAF Classic web ACL to the latest version of AWS WAF.<br>This is part of a larger migration procedure for web ACLs from AWS WAF Classic to the latest version of AWS WAF. For the full procedure, including caveats and manual steps to complete the migration and switch over to the new web ACL, see [Migrating your AWS WAF Classic resources to AWS WAF](https://docs.aws.amazon.com/waf/latest/developerguide/waf-migrating-from-classic.html) in the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html).
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.CreateWebACLMigrationStack`
- CLI: `aws waf-regional create-web-acl-migration-stack`
- boto3: `create_web_acl_migration_stack` (client `waf-regional`)
- IAM actions: `waf-regional:CreateWebACLMigrationStack`

Request (`CreateWebACLMigrationStackRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WebACLId` | string | yes | length 1..128; pattern `\S` | The UUID of the WAF Classic web ACL that you want to migrate to WAF v2. |
| `S3BucketName` | string | yes | length 3..63; pattern `^aws-waf-migration-[0-9A-Za-z\.\-_]*$` | The name of the Amazon S3 bucket to store the CloudFormation template in. The S3 bucket must be configured as follows for the migration:<br>- The bucket name must start with `aws-waf-migration-`. For example, `aws-waf-migration-my-web-acl`.<br>- The bucket must be in the Region where you are deploying the template. For example, for a web ACL in us-west-2, you must use an Amazon S3 bucket in us-west-2 and you must deploy the template stack to us-west-2.<br>- The bucket policies must permit the migration process to write data. For listings of the bucket policies, see the Examples section. |
| `IgnoreUnsupportedType` | boolean | yes |  | Indicates whether to exclude entities that can't be migrated or to stop the migration. Set this to true to ignore unsupported entities in the web ACL during the migration. Otherwise, if AWS WAF encounters unsupported entities, it stops the process and throws an exception. |

Response (`CreateWebACLMigrationStackResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `S3ObjectUrl` | string | length 1.. | The URL of the template created in Amazon S3. |

Errors: [`WAFEntityMigrationException`](shapes-1.md#wafentitymigrationexception), [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-1.md#wafinvalidoperationexception), [`WAFInvalidParameterException`](shapes-1.md#wafinvalidparameterexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception)

### `CreateXssMatchSet`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Creates an XssMatchSet, which you use to allow, block, or count requests that contain cross-site scripting attacks in the specified part of web requests. AWS WAF searches for character sequences that are likely to be malicious strings.<br>To create and configure an `XssMatchSet`, perform the following steps:<br>- Use GetChangeToken to get the change token that you provide in the `ChangeToken` parameter of a `CreateXssMatchSet` request.<br>- Submit a `CreateXssMatchSet` request.<br>- Use `GetChangeToken` to get the change token that you provide in the `ChangeToken` parameter of an UpdateXssMatchSet request.<br>- Submit an UpdateXssMatchSet request to specify the parts of web requests in which you want to allow, block, or count cross-site scripting attacks.<br>For more information about how to use the AWS WAF API to allow or block HTTP requests, see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/).
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.CreateXssMatchSet`
- CLI: `aws waf-regional create-xss-match-set`
- boto3: `create_xss_match_set` (client `waf-regional`)
- IAM actions: `waf-regional:CreateXssMatchSet`

Request (`CreateXssMatchSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `\S` | A friendly name or description for the XssMatchSet that you're creating. You can't change `Name` after you create the `XssMatchSet`. |
| `ChangeToken` | string | yes | length 1..128; pattern `\S` | The value returned by the most recent call to GetChangeToken. |

Response (`CreateXssMatchSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `XssMatchSet` | [XssMatchSet](shapes-1.md#xssmatchset) |  | An XssMatchSet. |
| `ChangeToken` | string | length 1..128; pattern `\S` | The `ChangeToken` that you used to submit the `CreateXssMatchSet` request. You can also use this value to query the status of the request. For more information, see GetChangeTokenStatus. |

Errors: [`WAFDisallowedNameException`](shapes-1.md#wafdisallowednameexception), [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception), [`WAFInvalidParameterException`](shapes-1.md#wafinvalidparameterexception), [`WAFLimitsExceededException`](shapes-1.md#waflimitsexceededexception), [`WAFStaleDataException`](shapes-1.md#wafstaledataexception)

### `DeleteByteMatchSet`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Permanently deletes a ByteMatchSet. You can't delete a `ByteMatchSet` if it's still used in any `Rules` or if it still includes any ByteMatchTuple objects (any filters).<br>If you just want to remove a `ByteMatchSet` from a `Rule`, use UpdateRule.<br>To permanently delete a `ByteMatchSet`, perform the following steps:<br>- Update the `ByteMatchSet` to remove filters, if any. For more information, see UpdateByteMatchSet.<br>- Use GetChangeToken to get the change token that you provide in the `ChangeToken` parameter of a `DeleteByteMatchSet` request.<br>- Submit a `DeleteByteMatchSet` request.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.DeleteByteMatchSet`
- CLI: `aws waf-regional delete-byte-match-set`
- boto3: `delete_byte_match_set` (client `waf-regional`)
- IAM actions: `waf-regional:DeleteByteMatchSet`

Request (`DeleteByteMatchSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ByteMatchSetId` | string | yes | length 1..128; pattern `\S` | The `ByteMatchSetId` of the ByteMatchSet that you want to delete. `ByteMatchSetId` is returned by CreateByteMatchSet and by ListByteMatchSets. |
| `ChangeToken` | string | yes | length 1..128; pattern `\S` | The value returned by the most recent call to GetChangeToken. |

Response (`DeleteByteMatchSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ChangeToken` | string | length 1..128; pattern `\S` | The `ChangeToken` that you used to submit the `DeleteByteMatchSet` request. You can also use this value to query the status of the request. For more information, see GetChangeTokenStatus. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception), [`WAFNonEmptyEntityException`](shapes-1.md#wafnonemptyentityexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception), [`WAFReferencedItemException`](shapes-1.md#wafreferenceditemexception), [`WAFStaleDataException`](shapes-1.md#wafstaledataexception)

### `DeleteGeoMatchSet`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Permanently deletes a GeoMatchSet. You can't delete a `GeoMatchSet` if it's still used in any `Rules` or if it still includes any countries.<br>If you just want to remove a `GeoMatchSet` from a `Rule`, use UpdateRule.<br>To permanently delete a `GeoMatchSet` from AWS WAF, perform the following steps:<br>- Update the `GeoMatchSet` to remove any countries. For more information, see UpdateGeoMatchSet.<br>- Use GetChangeToken to get the change token that you provide in the `ChangeToken` parameter of a `DeleteGeoMatchSet` request.<br>- Submit a `DeleteGeoMatchSet` request.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.DeleteGeoMatchSet`
- CLI: `aws waf-regional delete-geo-match-set`
- boto3: `delete_geo_match_set` (client `waf-regional`)
- IAM actions: `waf-regional:DeleteGeoMatchSet`

Request (`DeleteGeoMatchSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GeoMatchSetId` | string | yes | length 1..128; pattern `\S` | The `GeoMatchSetID` of the GeoMatchSet that you want to delete. `GeoMatchSetId` is returned by CreateGeoMatchSet and by ListGeoMatchSets. |
| `ChangeToken` | string | yes | length 1..128; pattern `\S` | The value returned by the most recent call to GetChangeToken. |

Response (`DeleteGeoMatchSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ChangeToken` | string | length 1..128; pattern `\S` | The `ChangeToken` that you used to submit the `DeleteGeoMatchSet` request. You can also use this value to query the status of the request. For more information, see GetChangeTokenStatus. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception), [`WAFNonEmptyEntityException`](shapes-1.md#wafnonemptyentityexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception), [`WAFReferencedItemException`](shapes-1.md#wafreferenceditemexception), [`WAFStaleDataException`](shapes-1.md#wafstaledataexception)

### `DeleteIPSet`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Permanently deletes an IPSet. You can't delete an `IPSet` if it's still used in any `Rules` or if it still includes any IP addresses.<br>If you just want to remove an `IPSet` from a `Rule`, use UpdateRule.<br>To permanently delete an `IPSet` from AWS WAF, perform the following steps:<br>- Update the `IPSet` to remove IP address ranges, if any. For more information, see UpdateIPSet.<br>- Use GetChangeToken to get the change token that you provide in the `ChangeToken` parameter of a `DeleteIPSet` request.<br>- Submit a `DeleteIPSet` request.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.DeleteIPSet`
- CLI: `aws waf-regional delete-ip-set`
- boto3: `delete_ip_set` (client `waf-regional`)
- IAM actions: `waf-regional:DeleteIPSet`

Request (`DeleteIPSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IPSetId` | string | yes | length 1..128; pattern `\S` | The `IPSetId` of the IPSet that you want to delete. `IPSetId` is returned by CreateIPSet and by ListIPSets. |
| `ChangeToken` | string | yes | length 1..128; pattern `\S` | The value returned by the most recent call to GetChangeToken. |

Response (`DeleteIPSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ChangeToken` | string | length 1..128; pattern `\S` | The `ChangeToken` that you used to submit the `DeleteIPSet` request. You can also use this value to query the status of the request. For more information, see GetChangeTokenStatus. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception), [`WAFNonEmptyEntityException`](shapes-1.md#wafnonemptyentityexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception), [`WAFReferencedItemException`](shapes-1.md#wafreferenceditemexception), [`WAFStaleDataException`](shapes-1.md#wafstaledataexception)

### `DeleteLoggingConfiguration`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Permanently deletes the LoggingConfiguration from the specified web ACL.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.DeleteLoggingConfiguration`
- CLI: `aws waf-regional delete-logging-configuration`
- boto3: `delete_logging_configuration` (client `waf-regional`)
- IAM actions: `waf-regional:DeleteLoggingConfiguration`

Request (`DeleteLoggingConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1224; pattern `\S` | The Amazon Resource Name (ARN) of the web ACL from which you want to delete the LoggingConfiguration. |

Response (`DeleteLoggingConfigurationResponse`):

(no members)

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception), [`WAFStaleDataException`](shapes-1.md#wafstaledataexception)

### `DeletePermissionPolicy`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Permanently deletes an IAM policy from the specified RuleGroup.<br>The user making the request must be the owner of the RuleGroup.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.DeletePermissionPolicy`
- CLI: `aws waf-regional delete-permission-policy`
- boto3: `delete_permission_policy` (client `waf-regional`)
- IAM actions: `waf-regional:DeletePermissionPolicy`

Request (`DeletePermissionPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1224; pattern `\S` | The Amazon Resource Name (ARN) of the RuleGroup from which you want to delete the policy.<br>The user making the request must be the owner of the RuleGroup. |

Response (`DeletePermissionPolicyResponse`):

(no members)

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception), [`WAFStaleDataException`](shapes-1.md#wafstaledataexception)

### `DeleteRateBasedRule`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Permanently deletes a RateBasedRule. You can't delete a rule if it's still used in any `WebACL` objects or if it still includes any predicates, such as `ByteMatchSet` objects.<br>If you just want to remove a rule from a `WebACL`, use UpdateWebACL.<br>To permanently delete a `RateBasedRule` from AWS WAF, perform the following steps:<br>- Update the `RateBasedRule` to remove predicates, if any. For more information, see UpdateRateBasedRule.<br>- Use GetChangeToken to get the change token that you provide in the `ChangeToken` parameter of a `DeleteRateBasedRule` request.<br>- Submit a `DeleteRateBasedRule` request.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.DeleteRateBasedRule`
- CLI: `aws waf-regional delete-rate-based-rule`
- boto3: `delete_rate_based_rule` (client `waf-regional`)
- IAM actions: `waf-regional:DeleteRateBasedRule`

Request (`DeleteRateBasedRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleId` | string | yes | length 1..128; pattern `\S` | The `RuleId` of the RateBasedRule that you want to delete. `RuleId` is returned by CreateRateBasedRule and by ListRateBasedRules. |
| `ChangeToken` | string | yes | length 1..128; pattern `\S` | The value returned by the most recent call to GetChangeToken. |

Response (`DeleteRateBasedRuleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ChangeToken` | string | length 1..128; pattern `\S` | The `ChangeToken` that you used to submit the `DeleteRateBasedRule` request. You can also use this value to query the status of the request. For more information, see GetChangeTokenStatus. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception), [`WAFNonEmptyEntityException`](shapes-1.md#wafnonemptyentityexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception), [`WAFReferencedItemException`](shapes-1.md#wafreferenceditemexception), [`WAFStaleDataException`](shapes-1.md#wafstaledataexception), [`WAFTagOperationException`](shapes-1.md#waftagoperationexception), [`WAFTagOperationInternalErrorException`](shapes-1.md#waftagoperationinternalerrorexception)

### `DeleteRegexMatchSet`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Permanently deletes a RegexMatchSet. You can't delete a `RegexMatchSet` if it's still used in any `Rules` or if it still includes any `RegexMatchTuples` objects (any filters).<br>If you just want to remove a `RegexMatchSet` from a `Rule`, use UpdateRule.<br>To permanently delete a `RegexMatchSet`, perform the following steps:<br>- Update the `RegexMatchSet` to remove filters, if any. For more information, see UpdateRegexMatchSet.<br>- Use GetChangeToken to get the change token that you provide in the `ChangeToken` parameter of a `DeleteRegexMatchSet` request.<br>- Submit a `DeleteRegexMatchSet` request.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.DeleteRegexMatchSet`
- CLI: `aws waf-regional delete-regex-match-set`
- boto3: `delete_regex_match_set` (client `waf-regional`)
- IAM actions: `waf-regional:DeleteRegexMatchSet`

Request (`DeleteRegexMatchSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegexMatchSetId` | string | yes | length 1..128; pattern `\S` | The `RegexMatchSetId` of the RegexMatchSet that you want to delete. `RegexMatchSetId` is returned by CreateRegexMatchSet and by ListRegexMatchSets. |
| `ChangeToken` | string | yes | length 1..128; pattern `\S` | The value returned by the most recent call to GetChangeToken. |

Response (`DeleteRegexMatchSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ChangeToken` | string | length 1..128; pattern `\S` | The `ChangeToken` that you used to submit the `DeleteRegexMatchSet` request. You can also use this value to query the status of the request. For more information, see GetChangeTokenStatus. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception), [`WAFNonEmptyEntityException`](shapes-1.md#wafnonemptyentityexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception), [`WAFReferencedItemException`](shapes-1.md#wafreferenceditemexception), [`WAFStaleDataException`](shapes-1.md#wafstaledataexception)

### `DeleteRegexPatternSet`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Permanently deletes a RegexPatternSet. You can't delete a `RegexPatternSet` if it's still used in any `RegexMatchSet` or if the `RegexPatternSet` is not empty.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.DeleteRegexPatternSet`
- CLI: `aws waf-regional delete-regex-pattern-set`
- boto3: `delete_regex_pattern_set` (client `waf-regional`)
- IAM actions: `waf-regional:DeleteRegexPatternSet`

Request (`DeleteRegexPatternSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegexPatternSetId` | string | yes | length 1..128; pattern `\S` | The `RegexPatternSetId` of the RegexPatternSet that you want to delete. `RegexPatternSetId` is returned by CreateRegexPatternSet and by ListRegexPatternSets. |
| `ChangeToken` | string | yes | length 1..128; pattern `\S` | The value returned by the most recent call to GetChangeToken. |

Response (`DeleteRegexPatternSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ChangeToken` | string | length 1..128; pattern `\S` | The `ChangeToken` that you used to submit the `DeleteRegexPatternSet` request. You can also use this value to query the status of the request. For more information, see GetChangeTokenStatus. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception), [`WAFNonEmptyEntityException`](shapes-1.md#wafnonemptyentityexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception), [`WAFReferencedItemException`](shapes-1.md#wafreferenceditemexception), [`WAFStaleDataException`](shapes-1.md#wafstaledataexception)

### `DeleteRule`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Permanently deletes a Rule. You can't delete a `Rule` if it's still used in any `WebACL` objects or if it still includes any predicates, such as `ByteMatchSet` objects.<br>If you just want to remove a `Rule` from a `WebACL`, use UpdateWebACL.<br>To permanently delete a `Rule` from AWS WAF, perform the following steps:<br>- Update the `Rule` to remove predicates, if any. For more information, see UpdateRule.<br>- Use GetChangeToken to get the change token that you provide in the `ChangeToken` parameter of a `DeleteRule` request.<br>- Submit a `DeleteRule` request.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.DeleteRule`
- CLI: `aws waf-regional delete-rule`
- boto3: `delete_rule` (client `waf-regional`)
- IAM actions: `waf-regional:DeleteRule`

Request (`DeleteRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleId` | string | yes | length 1..128; pattern `\S` | The `RuleId` of the Rule that you want to delete. `RuleId` is returned by CreateRule and by ListRules. |
| `ChangeToken` | string | yes | length 1..128; pattern `\S` | The value returned by the most recent call to GetChangeToken. |

Response (`DeleteRuleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ChangeToken` | string | length 1..128; pattern `\S` | The `ChangeToken` that you used to submit the `DeleteRule` request. You can also use this value to query the status of the request. For more information, see GetChangeTokenStatus. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception), [`WAFNonEmptyEntityException`](shapes-1.md#wafnonemptyentityexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception), [`WAFReferencedItemException`](shapes-1.md#wafreferenceditemexception), [`WAFStaleDataException`](shapes-1.md#wafstaledataexception), [`WAFTagOperationException`](shapes-1.md#waftagoperationexception), [`WAFTagOperationInternalErrorException`](shapes-1.md#waftagoperationinternalerrorexception)

### `DeleteRuleGroup`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Permanently deletes a RuleGroup. You can't delete a `RuleGroup` if it's still used in any `WebACL` objects or if it still includes any rules.<br>If you just want to remove a `RuleGroup` from a `WebACL`, use UpdateWebACL.<br>To permanently delete a `RuleGroup` from AWS WAF, perform the following steps:<br>- Update the `RuleGroup` to remove rules, if any. For more information, see UpdateRuleGroup.<br>- Use GetChangeToken to get the change token that you provide in the `ChangeToken` parameter of a `DeleteRuleGroup` request.<br>- Submit a `DeleteRuleGroup` request.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.DeleteRuleGroup`
- CLI: `aws waf-regional delete-rule-group`
- boto3: `delete_rule_group` (client `waf-regional`)
- IAM actions: `waf-regional:DeleteRuleGroup`

Request (`DeleteRuleGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleGroupId` | string | yes | length 1..128; pattern `\S` | The `RuleGroupId` of the RuleGroup that you want to delete. `RuleGroupId` is returned by CreateRuleGroup and by ListRuleGroups. |
| `ChangeToken` | string | yes | length 1..128; pattern `\S` | The value returned by the most recent call to GetChangeToken. |

Response (`DeleteRuleGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ChangeToken` | string | length 1..128; pattern `\S` | The `ChangeToken` that you used to submit the `DeleteRuleGroup` request. You can also use this value to query the status of the request. For more information, see GetChangeTokenStatus. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidOperationException`](shapes-1.md#wafinvalidoperationexception), [`WAFNonEmptyEntityException`](shapes-1.md#wafnonemptyentityexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception), [`WAFReferencedItemException`](shapes-1.md#wafreferenceditemexception), [`WAFStaleDataException`](shapes-1.md#wafstaledataexception), [`WAFTagOperationException`](shapes-1.md#waftagoperationexception), [`WAFTagOperationInternalErrorException`](shapes-1.md#waftagoperationinternalerrorexception)

### `DeleteSizeConstraintSet`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Permanently deletes a SizeConstraintSet. You can't delete a `SizeConstraintSet` if it's still used in any `Rules` or if it still includes any SizeConstraint objects (any filters).<br>If you just want to remove a `SizeConstraintSet` from a `Rule`, use UpdateRule.<br>To permanently delete a `SizeConstraintSet`, perform the following steps:<br>- Update the `SizeConstraintSet` to remove filters, if any. For more information, see UpdateSizeConstraintSet.<br>- Use GetChangeToken to get the change token that you provide in the `ChangeToken` parameter of a `DeleteSizeConstraintSet` request.<br>- Submit a `DeleteSizeConstraintSet` request.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.DeleteSizeConstraintSet`
- CLI: `aws waf-regional delete-size-constraint-set`
- boto3: `delete_size_constraint_set` (client `waf-regional`)
- IAM actions: `waf-regional:DeleteSizeConstraintSet`

Request (`DeleteSizeConstraintSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SizeConstraintSetId` | string | yes | length 1..128; pattern `\S` | The `SizeConstraintSetId` of the SizeConstraintSet that you want to delete. `SizeConstraintSetId` is returned by CreateSizeConstraintSet and by ListSizeConstraintSets. |
| `ChangeToken` | string | yes | length 1..128; pattern `\S` | The value returned by the most recent call to GetChangeToken. |

Response (`DeleteSizeConstraintSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ChangeToken` | string | length 1..128; pattern `\S` | The `ChangeToken` that you used to submit the `DeleteSizeConstraintSet` request. You can also use this value to query the status of the request. For more information, see GetChangeTokenStatus. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception), [`WAFNonEmptyEntityException`](shapes-1.md#wafnonemptyentityexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception), [`WAFReferencedItemException`](shapes-1.md#wafreferenceditemexception), [`WAFStaleDataException`](shapes-1.md#wafstaledataexception)

### `DeleteSqlInjectionMatchSet`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Permanently deletes a SqlInjectionMatchSet. You can't delete a `SqlInjectionMatchSet` if it's still used in any `Rules` or if it still contains any SqlInjectionMatchTuple objects.<br>If you just want to remove a `SqlInjectionMatchSet` from a `Rule`, use UpdateRule.<br>To permanently delete a `SqlInjectionMatchSet` from AWS WAF, perform the following steps:<br>- Update the `SqlInjectionMatchSet` to remove filters, if any. For more information, see UpdateSqlInjectionMatchSet.<br>- Use GetChangeToken to get the change token that you provide in the `ChangeToken` parameter of a `DeleteSqlInjectionMatchSet` request.<br>- Submit a `DeleteSqlInjectionMatchSet` request.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.DeleteSqlInjectionMatchSet`
- CLI: `aws waf-regional delete-sql-injection-match-set`
- boto3: `delete_sql_injection_match_set` (client `waf-regional`)
- IAM actions: `waf-regional:DeleteSqlInjectionMatchSet`

Request (`DeleteSqlInjectionMatchSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SqlInjectionMatchSetId` | string | yes | length 1..128; pattern `\S` | The `SqlInjectionMatchSetId` of the SqlInjectionMatchSet that you want to delete. `SqlInjectionMatchSetId` is returned by CreateSqlInjectionMatchSet and by ListSqlInjectionMatchSets. |
| `ChangeToken` | string | yes | length 1..128; pattern `\S` | The value returned by the most recent call to GetChangeToken. |

Response (`DeleteSqlInjectionMatchSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ChangeToken` | string | length 1..128; pattern `\S` | The `ChangeToken` that you used to submit the `DeleteSqlInjectionMatchSet` request. You can also use this value to query the status of the request. For more information, see GetChangeTokenStatus. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception), [`WAFNonEmptyEntityException`](shapes-1.md#wafnonemptyentityexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception), [`WAFReferencedItemException`](shapes-1.md#wafreferenceditemexception), [`WAFStaleDataException`](shapes-1.md#wafstaledataexception)

### `DeleteWebACL`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Permanently deletes a WebACL. You can't delete a `WebACL` if it still contains any `Rules`.<br>To delete a `WebACL`, perform the following steps:<br>- Update the `WebACL` to remove `Rules`, if any. For more information, see UpdateWebACL.<br>- Use GetChangeToken to get the change token that you provide in the `ChangeToken` parameter of a `DeleteWebACL` request.<br>- Submit a `DeleteWebACL` request.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.DeleteWebACL`
- CLI: `aws waf-regional delete-web-acl`
- boto3: `delete_web_acl` (client `waf-regional`)
- IAM actions: `waf-regional:DeleteWebACL`

Request (`DeleteWebACLRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WebACLId` | string | yes | length 1..128; pattern `\S` | The `WebACLId` of the WebACL that you want to delete. `WebACLId` is returned by CreateWebACL and by ListWebACLs. |
| `ChangeToken` | string | yes | length 1..128; pattern `\S` | The value returned by the most recent call to GetChangeToken. |

Response (`DeleteWebACLResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ChangeToken` | string | length 1..128; pattern `\S` | The `ChangeToken` that you used to submit the `DeleteWebACL` request. You can also use this value to query the status of the request. For more information, see GetChangeTokenStatus. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception), [`WAFNonEmptyEntityException`](shapes-1.md#wafnonemptyentityexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception), [`WAFReferencedItemException`](shapes-1.md#wafreferenceditemexception), [`WAFStaleDataException`](shapes-1.md#wafstaledataexception), [`WAFTagOperationException`](shapes-1.md#waftagoperationexception), [`WAFTagOperationInternalErrorException`](shapes-1.md#waftagoperationinternalerrorexception)

### `DeleteXssMatchSet`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Permanently deletes an XssMatchSet. You can't delete an `XssMatchSet` if it's still used in any `Rules` or if it still contains any XssMatchTuple objects.<br>If you just want to remove an `XssMatchSet` from a `Rule`, use UpdateRule.<br>To permanently delete an `XssMatchSet` from AWS WAF, perform the following steps:<br>- Update the `XssMatchSet` to remove filters, if any. For more information, see UpdateXssMatchSet.<br>- Use GetChangeToken to get the change token that you provide in the `ChangeToken` parameter of a `DeleteXssMatchSet` request.<br>- Submit a `DeleteXssMatchSet` request.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.DeleteXssMatchSet`
- CLI: `aws waf-regional delete-xss-match-set`
- boto3: `delete_xss_match_set` (client `waf-regional`)
- IAM actions: `waf-regional:DeleteXssMatchSet`

Request (`DeleteXssMatchSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `XssMatchSetId` | string | yes | length 1..128; pattern `\S` | The `XssMatchSetId` of the XssMatchSet that you want to delete. `XssMatchSetId` is returned by CreateXssMatchSet and by ListXssMatchSets. |
| `ChangeToken` | string | yes | length 1..128; pattern `\S` | The value returned by the most recent call to GetChangeToken. |

Response (`DeleteXssMatchSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ChangeToken` | string | length 1..128; pattern `\S` | The `ChangeToken` that you used to submit the `DeleteXssMatchSet` request. You can also use this value to query the status of the request. For more information, see GetChangeTokenStatus. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception), [`WAFNonEmptyEntityException`](shapes-1.md#wafnonemptyentityexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception), [`WAFReferencedItemException`](shapes-1.md#wafreferenceditemexception), [`WAFStaleDataException`](shapes-1.md#wafstaledataexception)

### `DisassociateWebACL`

- Note:<br>This is AWS WAF Classic Regional documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Removes a web ACL from the specified resource, either an application load balancer or Amazon API Gateway stage.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.DisassociateWebACL`
- CLI: `aws waf-regional disassociate-web-acl`
- boto3: `disassociate_web_acl` (client `waf-regional`)
- IAM actions: `apigateway:SetWebACL`, `elasticloadbalancing:SetWebAcl`

Request (`DisassociateWebACLRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1224; pattern `\S` | The ARN (Amazon Resource Name) of the resource from which the web ACL is being removed, either an application load balancer or Amazon API Gateway stage.<br>The ARN should be in one of the following formats:<br>- For an Application Load Balancer: `arn:aws:elasticloadbalancing:region:account-id:loadbalancer/app/load-balancer-name/load-balancer-id`<br>- For an Amazon API Gateway stage: `arn:aws:apigateway:region::/restapis/api-id/stages/stage-name` |

Response (`DisassociateWebACLResponse`):

(no members)

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception), [`WAFInvalidParameterException`](shapes-1.md#wafinvalidparameterexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception)

### `GetByteMatchSet`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Returns the ByteMatchSet specified by `ByteMatchSetId`.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.GetByteMatchSet`
- CLI: `aws waf-regional get-byte-match-set`
- boto3: `get_byte_match_set` (client `waf-regional`)
- IAM actions: `waf-regional:GetByteMatchSet`

Request (`GetByteMatchSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ByteMatchSetId` | string | yes | length 1..128; pattern `\S` | The `ByteMatchSetId` of the ByteMatchSet that you want to get. `ByteMatchSetId` is returned by CreateByteMatchSet and by ListByteMatchSets. |

Response (`GetByteMatchSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ByteMatchSet` | [ByteMatchSet](shapes-1.md#bytematchset) |  | Information about the ByteMatchSet that you specified in the `GetByteMatchSet` request. For more information, see the following topics:<br>- ByteMatchSet: Contains `ByteMatchSetId`, `ByteMatchTuples`, and `Name`<br>- `ByteMatchTuples`: Contains an array of ByteMatchTuple objects. Each `ByteMatchTuple` object contains FieldToMatch, `PositionalConstraint`, `TargetString`, and `TextTransformation`<br>- FieldToMatch: Contains `Data` and `Type` |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception)

Example from the model (`smithy.api#examples` of `GetByteMatchSet`, lines 5987-6010 of the model file, verbatim): To get a byte match set

```json
          {
            "title": "To get a byte match set",
            "documentation": "The following example returns the details of a byte match set with the ID exampleIDs3t-46da-4fdb-b8d5-abc321j569j5.",
            "input": {
              "ByteMatchSetId": "exampleIDs3t-46da-4fdb-b8d5-abc321j569j5"
            },
            "output": {
              "ByteMatchSet": {
                "ByteMatchSetId": "exampleIDs3t-46da-4fdb-b8d5-abc321j569j5",
                "ByteMatchTuples": [
                  {
                    "FieldToMatch": {
                      "Data": "referer",
                      "Type": "HEADER"
                    },
                    "PositionalConstraint": "CONTAINS",
                    "TargetString": "badrefer1",
                    "TextTransformation": "NONE"
                  }
                ],
                "Name": "ByteMatchNameExample"
              }
            }
          }
```

### `GetChangeToken`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>When you want to create, update, or delete AWS WAF objects, get a change token and include the change token in the create, update, or delete request. Change tokens ensure that your application doesn't submit conflicting requests to AWS WAF.<br>Each create, update, or delete request must use a unique change token. If your application submits a `GetChangeToken` request and then submits a second `GetChangeToken` request before submitting a create, update, or delete request, the second `GetChangeToken` request returns the same value as the first `GetChangeToken` request.<br>When you use a change token in a create, update, or delete request, the status of the change token changes to `PENDING`, which indicates that AWS WAF is propagating the change to all AWS WAF servers. Use `GetChangeTokenStatus` to determine the status of your change token.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.GetChangeToken`
- CLI: `aws waf-regional get-change-token`
- boto3: `get_change_token` (client `waf-regional`)
- IAM actions: `waf-regional:GetChangeToken`

Request (`GetChangeTokenRequest`):

(no members)

Response (`GetChangeTokenResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ChangeToken` | string | length 1..128; pattern `\S` | The `ChangeToken` that you used in the request. Use this value in a `GetChangeTokenStatus` request to get the current status of the request. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception)

### `GetChangeTokenStatus`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Returns the status of a `ChangeToken` that you got by calling GetChangeToken. `ChangeTokenStatus` is one of the following values:<br>- `PROVISIONED`: You requested the change token by calling `GetChangeToken`, but you haven't used it yet in a call to create, update, or delete an AWS WAF object.<br>- `PENDING`: AWS WAF is propagating the create, update, or delete request to all AWS WAF servers.<br>- `INSYNC`: Propagation is complete.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.GetChangeTokenStatus`
- CLI: `aws waf-regional get-change-token-status`
- boto3: `get_change_token_status` (client `waf-regional`)
- IAM actions: `waf-regional:GetChangeTokenStatus`

Request (`GetChangeTokenStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChangeToken` | string | yes | length 1..128; pattern `\S` | The change token for which you want to get the status. This change token was previously returned in the `GetChangeToken` response. |

Response (`GetChangeTokenStatusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ChangeTokenStatus` | [ChangeTokenStatus](shapes-1.md#changetokenstatus) |  | The status of the change token. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception)

### `GetGeoMatchSet`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Returns the GeoMatchSet that is specified by `GeoMatchSetId`.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.GetGeoMatchSet`
- CLI: `aws waf-regional get-geo-match-set`
- boto3: `get_geo_match_set` (client `waf-regional`)
- IAM actions: `waf-regional:GetGeoMatchSet`

Request (`GetGeoMatchSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GeoMatchSetId` | string | yes | length 1..128; pattern `\S` | The `GeoMatchSetId` of the GeoMatchSet that you want to get. `GeoMatchSetId` is returned by CreateGeoMatchSet and by ListGeoMatchSets. |

Response (`GetGeoMatchSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GeoMatchSet` | [GeoMatchSet](shapes-1.md#geomatchset) |  | Information about the GeoMatchSet that you specified in the `GetGeoMatchSet` request. This includes the `Type`, which for a `GeoMatchContraint` is always `Country`, as well as the `Value`, which is the identifier for a specific country. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception)

### `GetIPSet`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Returns the IPSet that is specified by `IPSetId`.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.GetIPSet`
- CLI: `aws waf-regional get-ip-set`
- boto3: `get_ip_set` (client `waf-regional`)
- IAM actions: `waf-regional:GetIPSet`

Request (`GetIPSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IPSetId` | string | yes | length 1..128; pattern `\S` | The `IPSetId` of the IPSet that you want to get. `IPSetId` is returned by CreateIPSet and by ListIPSets. |

Response (`GetIPSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IPSet` | [IPSet](shapes-1.md#ipset) |  | Information about the IPSet that you specified in the `GetIPSet` request. For more information, see the following topics:<br>- IPSet: Contains `IPSetDescriptors`, `IPSetId`, and `Name`<br>- `IPSetDescriptors`: Contains an array of IPSetDescriptor objects. Each `IPSetDescriptor` object contains `Type` and `Value` |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception)

Example from the model (`smithy.api#examples` of `GetIPSet`, lines 6225-6243 of the model file, verbatim): To get an IP set

```json
          {
            "title": "To get an IP set",
            "documentation": "The following example returns the details of an IP match set with the ID example1ds3t-46da-4fdb-b8d5-abc321j569j5.",
            "input": {
              "IPSetId": "example1ds3t-46da-4fdb-b8d5-abc321j569j5"
            },
            "output": {
              "IPSet": {
                "IPSetDescriptors": [
                  {
                    "Type": "IPV4",
                    "Value": "192.0.2.44/32"
                  }
                ],
                "IPSetId": "example1ds3t-46da-4fdb-b8d5-abc321j569j5",
                "Name": "MyIPSetFriendlyName"
              }
            }
          }
```

### `GetLoggingConfiguration`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Returns the LoggingConfiguration for the specified web ACL.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.GetLoggingConfiguration`
- CLI: `aws waf-regional get-logging-configuration`
- boto3: `get_logging_configuration` (client `waf-regional`)
- IAM actions: `waf-regional:GetLoggingConfiguration`

Request (`GetLoggingConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1224; pattern `\S` | The Amazon Resource Name (ARN) of the web ACL for which you want to get the LoggingConfiguration. |

Response (`GetLoggingConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LoggingConfiguration` | [LoggingConfiguration](shapes-1.md#loggingconfiguration) |  | The LoggingConfiguration for the specified web ACL. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception)

### `GetPermissionPolicy`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Returns the IAM policy attached to the RuleGroup.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.GetPermissionPolicy`
- CLI: `aws waf-regional get-permission-policy`
- boto3: `get_permission_policy` (client `waf-regional`)
- IAM actions: `waf-regional:GetPermissionPolicy`

Request (`GetPermissionPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1224; pattern `\S` | The Amazon Resource Name (ARN) of the RuleGroup for which you want to get the policy. |

Response (`GetPermissionPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Policy` | string | length 1..395000; pattern `\S` | The IAM policy attached to the specified RuleGroup. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception)

### `GetRateBasedRule`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Returns the RateBasedRule that is specified by the `RuleId` that you included in the `GetRateBasedRule` request.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.GetRateBasedRule`
- CLI: `aws waf-regional get-rate-based-rule`
- boto3: `get_rate_based_rule` (client `waf-regional`)
- IAM actions: `waf-regional:GetRateBasedRule`

Request (`GetRateBasedRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleId` | string | yes | length 1..128; pattern `\S` | The `RuleId` of the RateBasedRule that you want to get. `RuleId` is returned by CreateRateBasedRule and by ListRateBasedRules. |

Response (`GetRateBasedRuleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Rule` | [RateBasedRule](shapes-1.md#ratebasedrule) |  | Information about the RateBasedRule that you specified in the `GetRateBasedRule` request. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception)

### `GetRateBasedRuleManagedKeys`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Returns an array of IP addresses currently being blocked by the RateBasedRule that is specified by the `RuleId`. The maximum number of managed keys that will be blocked is 10,000. If more than 10,000 addresses exceed the rate limit, the 10,000 addresses with the highest rates will be blocked.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.GetRateBasedRuleManagedKeys`
- CLI: `aws waf-regional get-rate-based-rule-managed-keys`
- boto3: `get_rate_based_rule_managed_keys` (client `waf-regional`)
- IAM actions: `waf-regional:GetRateBasedRuleManagedKeys`

Request (`GetRateBasedRuleManagedKeysRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleId` | string | yes | length 1..128; pattern `\S` | The `RuleId` of the RateBasedRule for which you want to get a list of `ManagedKeys`. `RuleId` is returned by CreateRateBasedRule and by ListRateBasedRules. |
| `NextMarker` | string | no | length 1..1224; pattern `\S` | A null value and not currently used. Do not include this in your request. |

Response (`GetRateBasedRuleManagedKeysResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ManagedKeys` | list<string> |  | An array of IP addresses that currently are blocked by the specified RateBasedRule. |
| `NextMarker` | string | length 1..1224; pattern `\S` | A null value and not currently used. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception), [`WAFInvalidParameterException`](shapes-1.md#wafinvalidparameterexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception)

### `GetRegexMatchSet`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Returns the RegexMatchSet specified by `RegexMatchSetId`.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.GetRegexMatchSet`
- CLI: `aws waf-regional get-regex-match-set`
- boto3: `get_regex_match_set` (client `waf-regional`)
- IAM actions: `waf-regional:GetRegexMatchSet`

Request (`GetRegexMatchSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegexMatchSetId` | string | yes | length 1..128; pattern `\S` | The `RegexMatchSetId` of the RegexMatchSet that you want to get. `RegexMatchSetId` is returned by CreateRegexMatchSet and by ListRegexMatchSets. |

Response (`GetRegexMatchSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RegexMatchSet` | [RegexMatchSet](shapes-1.md#regexmatchset) |  | Information about the RegexMatchSet that you specified in the `GetRegexMatchSet` request. For more information, see RegexMatchTuple. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception)

### `GetRegexPatternSet`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Returns the RegexPatternSet specified by `RegexPatternSetId`.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.GetRegexPatternSet`
- CLI: `aws waf-regional get-regex-pattern-set`
- boto3: `get_regex_pattern_set` (client `waf-regional`)
- IAM actions: `waf-regional:GetRegexPatternSet`

Request (`GetRegexPatternSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegexPatternSetId` | string | yes | length 1..128; pattern `\S` | The `RegexPatternSetId` of the RegexPatternSet that you want to get. `RegexPatternSetId` is returned by CreateRegexPatternSet and by ListRegexPatternSets. |

Response (`GetRegexPatternSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RegexPatternSet` | [RegexPatternSet](shapes-1.md#regexpatternset) |  | Information about the RegexPatternSet that you specified in the `GetRegexPatternSet` request, including the identifier of the pattern set and the regular expression patterns you want AWS WAF to search for. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception)

### `GetRule`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Returns the Rule that is specified by the `RuleId` that you included in the `GetRule` request.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.GetRule`
- CLI: `aws waf-regional get-rule`
- boto3: `get_rule` (client `waf-regional`)
- IAM actions: `waf-regional:GetRule`

Request (`GetRuleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleId` | string | yes | length 1..128; pattern `\S` | The `RuleId` of the Rule that you want to get. `RuleId` is returned by CreateRule and by ListRules. |

Response (`GetRuleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Rule` | [Rule](shapes-1.md#rule) |  | Information about the Rule that you specified in the `GetRule` request. For more information, see the following topics:<br>- Rule: Contains `MetricName`, `Name`, an array of `Predicate` objects, and `RuleId`<br>- Predicate: Each `Predicate` object contains `DataId`, `Negated`, and `Type` |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception)

Example from the model (`smithy.api#examples` of `GetRule`, lines 6619-6639 of the model file, verbatim): To get a rule

```json
          {
            "title": "To get a rule",
            "documentation": "The following example returns the details of a rule with the ID example1ds3t-46da-4fdb-b8d5-abc321j569j5.",
            "input": {
              "RuleId": "example1ds3t-46da-4fdb-b8d5-abc321j569j5"
            },
            "output": {
              "Rule": {
                "MetricName": "WAFByteHeaderRule",
                "Name": "WAFByteHeaderRule",
                "Predicates": [
                  {
                    "DataId": "MyByteMatchSetID",
                    "Negated": false,
                    "Type": "ByteMatch"
                  }
                ],
                "RuleId": "example1ds3t-46da-4fdb-b8d5-abc321j569j5"
              }
            }
          }
```

### `GetRuleGroup`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Returns the RuleGroup that is specified by the `RuleGroupId` that you included in the `GetRuleGroup` request.<br>To view the rules in a rule group, use ListActivatedRulesInRuleGroup.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.GetRuleGroup`
- CLI: `aws waf-regional get-rule-group`
- boto3: `get_rule_group` (client `waf-regional`)
- IAM actions: `waf-regional:GetRuleGroup`

Request (`GetRuleGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleGroupId` | string | yes | length 1..128; pattern `\S` | The `RuleGroupId` of the RuleGroup that you want to get. `RuleGroupId` is returned by CreateRuleGroup and by ListRuleGroups. |

Response (`GetRuleGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RuleGroup` | [RuleGroup](shapes-1.md#rulegroup) |  | Information about the RuleGroup that you specified in the `GetRuleGroup` request. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception)

### `GetSampledRequests`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Gets detailed information about a specified number of requests--a sample--that AWS WAF randomly selects from among the first 5,000 requests that your AWS resource received during a time range that you choose. You can specify a sample size of up to 500 requests, and you can specify any time range in the previous three hours.<br>`GetSampledRequests` returns a time range, which is usually the time range that you specified. However, if your resource (such as a CloudFront distribution) received 5,000 requests before the specified time range elapsed, `GetSampledRequests` returns an updated time range. This new time range indicates the actual period during which AWS WAF selected the requests in the sample.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.GetSampledRequests`
- CLI: `aws waf-regional get-sampled-requests`
- boto3: `get_sampled_requests` (client `waf-regional`)
- IAM actions: `waf-regional:GetSampledRequests`

Request (`GetSampledRequestsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WebAclId` | string | yes | length 1..128; pattern `\S` | The `WebACLId` of the `WebACL` for which you want `GetSampledRequests` to return a sample of requests. |
| `RuleId` | string | yes | length 1..128; pattern `\S` | `RuleId` is one of three values:<br>- The `RuleId` of the `Rule` or the `RuleGroupId` of the `RuleGroup` for which you want `GetSampledRequests` to return a sample of requests.<br>- `Default_Action`, which causes `GetSampledRequests` to return a sample of the requests that didn't match any of the rules in the specified `WebACL`. |
| `TimeWindow` | [TimeWindow](shapes-1.md#timewindow) | yes |  | The start date and time and the end date and time of the range for which you want `GetSampledRequests` to return a sample of requests. You must specify the times in Coordinated Universal Time (UTC) format. UTC format includes the special designator, `Z`. For example, `"2016-09-27T14:50Z"`. You can specify any time range in the previous three hours. |
| `MaxItems` | long | yes | range 1..500 | The number of requests that you want AWS WAF to return from among the first 5,000 requests that your AWS resource received during the time range. If your resource received fewer requests than the value of `MaxItems`, `GetSampledRequests` returns information about all of them. |

Response (`GetSampledRequestsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SampledRequests` | list<[SampledHTTPRequest](shapes-1.md#sampledhttprequest)> |  | A complex type that contains detailed information about each of the requests in the sample. |
| `PopulationSize` | long | model default `0` | The total number of requests from which `GetSampledRequests` got a sample of `MaxItems` requests. If `PopulationSize` is less than `MaxItems`, the sample includes every request that your AWS resource received during the specified time range. |
| `TimeWindow` | [TimeWindow](shapes-1.md#timewindow) |  | Usually, `TimeWindow` is the time range that you specified in the `GetSampledRequests` request. However, if your AWS resource received more than 5,000 requests during the time range that you specified in the request, `GetSampledRequests` returns the time range for the first 5,000 requests. Times are in Coordinated Universal Time (UTC) format. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception)

### `GetSizeConstraintSet`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Returns the SizeConstraintSet specified by `SizeConstraintSetId`.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.GetSizeConstraintSet`
- CLI: `aws waf-regional get-size-constraint-set`
- boto3: `get_size_constraint_set` (client `waf-regional`)
- IAM actions: `waf-regional:GetSizeConstraintSet`

Request (`GetSizeConstraintSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SizeConstraintSetId` | string | yes | length 1..128; pattern `\S` | The `SizeConstraintSetId` of the SizeConstraintSet that you want to get. `SizeConstraintSetId` is returned by CreateSizeConstraintSet and by ListSizeConstraintSets. |

Response (`GetSizeConstraintSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SizeConstraintSet` | [SizeConstraintSet](shapes-1.md#sizeconstraintset) |  | Information about the SizeConstraintSet that you specified in the `GetSizeConstraintSet` request. For more information, see the following topics:<br>- SizeConstraintSet: Contains `SizeConstraintSetId`, `SizeConstraints`, and `Name`<br>- `SizeConstraints`: Contains an array of SizeConstraint objects. Each `SizeConstraint` object contains FieldToMatch, `TextTransformation`, `ComparisonOperator`, and `Size`<br>- FieldToMatch: Contains `Data` and `Type` |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception)

Example from the model (`smithy.api#examples` of `GetSizeConstraintSet`, lines 6835-6857 of the model file, verbatim): To get a size constraint set

```json
          {
            "title": "To get a size constraint set",
            "documentation": "The following example returns the details of a size constraint match set with the ID example1ds3t-46da-4fdb-b8d5-abc321j569j5.",
            "input": {
              "SizeConstraintSetId": "example1ds3t-46da-4fdb-b8d5-abc321j569j5"
            },
            "output": {
              "SizeConstraintSet": {
                "Name": "MySampleSizeConstraintSet",
                "SizeConstraints": [
                  {
                    "ComparisonOperator": "GT",
                    "FieldToMatch": {
                      "Type": "QUERY_STRING"
                    },
                    "Size": 0,
                    "TextTransformation": "NONE"
                  }
                ],
                "SizeConstraintSetId": "example1ds3t-46da-4fdb-b8d5-abc321j569j5"
              }
            }
          }
```

### `GetSqlInjectionMatchSet`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Returns the SqlInjectionMatchSet that is specified by `SqlInjectionMatchSetId`.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.GetSqlInjectionMatchSet`
- CLI: `aws waf-regional get-sql-injection-match-set`
- boto3: `get_sql_injection_match_set` (client `waf-regional`)
- IAM actions: `waf-regional:GetSqlInjectionMatchSet`

Request (`GetSqlInjectionMatchSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SqlInjectionMatchSetId` | string | yes | length 1..128; pattern `\S` | The `SqlInjectionMatchSetId` of the SqlInjectionMatchSet that you want to get. `SqlInjectionMatchSetId` is returned by CreateSqlInjectionMatchSet and by ListSqlInjectionMatchSets. |

Response (`GetSqlInjectionMatchSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SqlInjectionMatchSet` | [SqlInjectionMatchSet](shapes-1.md#sqlinjectionmatchset) |  | Information about the SqlInjectionMatchSet that you specified in the `GetSqlInjectionMatchSet` request. For more information, see the following topics:<br>- SqlInjectionMatchSet: Contains `Name`, `SqlInjectionMatchSetId`, and an array of `SqlInjectionMatchTuple` objects<br>- SqlInjectionMatchTuple: Each `SqlInjectionMatchTuple` object contains `FieldToMatch` and `TextTransformation`<br>- FieldToMatch: Contains `Data` and `Type` |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception)

Example from the model (`smithy.api#examples` of `GetSqlInjectionMatchSet`, lines 6912-6932 of the model file, verbatim): To get a SQL injection match set

```json
          {
            "title": "To get a SQL injection match set",
            "documentation": "The following example returns the details of a SQL injection match set with the ID example1ds3t-46da-4fdb-b8d5-abc321j569j5.",
            "input": {
              "SqlInjectionMatchSetId": "example1ds3t-46da-4fdb-b8d5-abc321j569j5"
            },
            "output": {
              "SqlInjectionMatchSet": {
                "Name": "MySQLInjectionMatchSet",
                "SqlInjectionMatchSetId": "example1ds3t-46da-4fdb-b8d5-abc321j569j5",
                "SqlInjectionMatchTuples": [
                  {
                    "FieldToMatch": {
                      "Type": "QUERY_STRING"
                    },
                    "TextTransformation": "URL_DECODE"
                  }
                ]
              }
            }
          }
```

### `GetWebACL`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Returns the WebACL that is specified by `WebACLId`.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.GetWebACL`
- CLI: `aws waf-regional get-web-acl`
- boto3: `get_web_acl` (client `waf-regional`)
- IAM actions: `waf-regional:GetWebACL`

Request (`GetWebACLRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WebACLId` | string | yes | length 1..128; pattern `\S` | The `WebACLId` of the WebACL that you want to get. `WebACLId` is returned by CreateWebACL and by ListWebACLs. |

Response (`GetWebACLResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WebACL` | [WebACL](shapes-1.md#webacl) |  | Information about the WebACL that you specified in the `GetWebACL` request. For more information, see the following topics:<br>- WebACL: Contains `DefaultAction`, `MetricName`, `Name`, an array of `Rule` objects, and `WebACLId`<br>- `DefaultAction` (Data type is WafAction): Contains `Type`<br>- `Rules`: Contains an array of `ActivatedRule` objects, which contain `Action`, `Priority`, and `RuleId`<br>- `Action`: Contains `Type` |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception)

Example from the model (`smithy.api#examples` of `GetWebACL`, lines 6989-7014 of the model file, verbatim): To get a web ACL

```json
          {
            "title": "To get a web ACL",
            "documentation": "The following example returns the details of a web ACL with the ID createwebacl-1472061481310.",
            "input": {
              "WebACLId": "createwebacl-1472061481310"
            },
            "output": {
              "WebACL": {
                "DefaultAction": {
                  "Type": "ALLOW"
                },
                "MetricName": "CreateExample",
                "Name": "CreateExample",
                "Rules": [
                  {
                    "Action": {
                      "Type": "ALLOW"
                    },
                    "Priority": 1,
                    "RuleId": "WAFRule-1-Example"
                  }
                ],
                "WebACLId": "createwebacl-1472061481310"
              }
            }
          }
```

### `GetWebACLForResource`

- Note:<br>This is AWS WAF Classic Regional documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Returns the web ACL for the specified resource, either an application load balancer or Amazon API Gateway stage.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.GetWebACLForResource`
- CLI: `aws waf-regional get-web-acl-for-resource`
- boto3: `get_web_acl_for_resource` (client `waf-regional`)
- IAM actions: `waf-regional:GetWebACLForResource`

Request (`GetWebACLForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1224; pattern `\S` | The ARN (Amazon Resource Name) of the resource for which to get the web ACL, either an application load balancer or Amazon API Gateway stage.<br>The ARN should be in one of the following formats:<br>- For an Application Load Balancer: `arn:aws:elasticloadbalancing:region:account-id:loadbalancer/app/load-balancer-name/load-balancer-id`<br>- For an Amazon API Gateway stage: `arn:aws:apigateway:region::/restapis/api-id/stages/stage-name` |

Response (`GetWebACLForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WebACLSummary` | [WebACLSummary](shapes-1.md#webaclsummary) |  | Information about the web ACL that you specified in the `GetWebACLForResource` request. If there is no associated resource, a null WebACLSummary is returned. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception), [`WAFInvalidParameterException`](shapes-1.md#wafinvalidparameterexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception), [`WAFUnavailableEntityException`](shapes-1.md#wafunavailableentityexception)

### `GetXssMatchSet`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Returns the XssMatchSet that is specified by `XssMatchSetId`.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.GetXssMatchSet`
- CLI: `aws waf-regional get-xss-match-set`
- boto3: `get_xss_match_set` (client `waf-regional`)
- IAM actions: `waf-regional:GetXssMatchSet`

Request (`GetXssMatchSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `XssMatchSetId` | string | yes | length 1..128; pattern `\S` | The `XssMatchSetId` of the XssMatchSet that you want to get. `XssMatchSetId` is returned by CreateXssMatchSet and by ListXssMatchSets. |

Response (`GetXssMatchSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `XssMatchSet` | [XssMatchSet](shapes-1.md#xssmatchset) |  | Information about the XssMatchSet that you specified in the `GetXssMatchSet` request. For more information, see the following topics:<br>- XssMatchSet: Contains `Name`, `XssMatchSetId`, and an array of `XssMatchTuple` objects<br>- XssMatchTuple: Each `XssMatchTuple` object contains `FieldToMatch` and `TextTransformation`<br>- FieldToMatch: Contains `Data` and `Type` |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception)

Example from the model (`smithy.api#examples` of `GetXssMatchSet`, lines 7127-7147 of the model file, verbatim): To get an XSS match set

```json
          {
            "title": "To get an XSS match set",
            "documentation": "The following example returns the details of an XSS match set with the ID example1ds3t-46da-4fdb-b8d5-abc321j569j5.",
            "input": {
              "XssMatchSetId": "example1ds3t-46da-4fdb-b8d5-abc321j569j5"
            },
            "output": {
              "XssMatchSet": {
                "Name": "MySampleXssMatchSet",
                "XssMatchSetId": "example1ds3t-46da-4fdb-b8d5-abc321j569j5",
                "XssMatchTuples": [
                  {
                    "FieldToMatch": {
                      "Type": "QUERY_STRING"
                    },
                    "TextTransformation": "URL_DECODE"
                  }
                ]
              }
            }
          }
```

### `ListActivatedRulesInRuleGroup`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Returns an array of ActivatedRule objects.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.ListActivatedRulesInRuleGroup`
- CLI: `aws waf-regional list-activated-rules-in-rule-group`
- boto3: `list_activated_rules_in_rule_group` (client `waf-regional`)
- IAM actions: `waf-regional:ListActivatedRulesInRuleGroup`

Request (`ListActivatedRulesInRuleGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleGroupId` | string | no | length 1..128; pattern `\S` | The `RuleGroupId` of the RuleGroup for which you want to get a list of ActivatedRule objects. |
| `NextMarker` | string | no | length 1..1224; pattern `\S` | If you specify a value for `Limit` and you have more `ActivatedRules` than the value of `Limit`, AWS WAF returns a `NextMarker` value in the response that allows you to list another group of `ActivatedRules`. For the second and subsequent `ListActivatedRulesInRuleGroup` requests, specify the value of `NextMarker` from the previous response to get information about another batch of `ActivatedRules`. |
| `Limit` | integer | no | range 0..100; model default `0` | Specifies the number of `ActivatedRules` that you want AWS WAF to return for this request. If you have more `ActivatedRules` than the number that you specify for `Limit`, the response includes a `NextMarker` value that you can use to get another batch of `ActivatedRules`. |

Response (`ListActivatedRulesInRuleGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextMarker` | string | length 1..1224; pattern `\S` | If you have more `ActivatedRules` than the number that you specified for `Limit` in the request, the response includes a `NextMarker` value. To list more `ActivatedRules`, submit another `ListActivatedRulesInRuleGroup` request, and specify the `NextMarker` value from the response in the `NextMarker` value in the next request. |
| `ActivatedRules` | list<[ActivatedRule](shapes-1.md#activatedrule)> |  | An array of `ActivatedRules` objects. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidParameterException`](shapes-1.md#wafinvalidparameterexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception)

### `ListByteMatchSets`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Returns an array of ByteMatchSetSummary objects.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.ListByteMatchSets`
- CLI: `aws waf-regional list-byte-match-sets`
- boto3: `list_byte_match_sets` (client `waf-regional`)
- IAM actions: `waf-regional:ListByteMatchSets`

Request (`ListByteMatchSetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextMarker` | string | no | length 1..1224; pattern `\S` | If you specify a value for `Limit` and you have more `ByteMatchSets` than the value of `Limit`, AWS WAF returns a `NextMarker` value in the response that allows you to list another group of `ByteMatchSets`. For the second and subsequent `ListByteMatchSets` requests, specify the value of `NextMarker` from the previous response to get information about another batch of `ByteMatchSets`. |
| `Limit` | integer | no | range 0..100; model default `0` | Specifies the number of `ByteMatchSet` objects that you want AWS WAF to return for this request. If you have more `ByteMatchSets` objects than the number you specify for `Limit`, the response includes a `NextMarker` value that you can use to get another batch of `ByteMatchSet` objects. |

Response (`ListByteMatchSetsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextMarker` | string | length 1..1224; pattern `\S` | If you have more `ByteMatchSet` objects than the number that you specified for `Limit` in the request, the response includes a `NextMarker` value. To list more `ByteMatchSet` objects, submit another `ListByteMatchSets` request, and specify the `NextMarker` value from the response in the `NextMarker` value in the next request. |
| `ByteMatchSets` | list<[ByteMatchSetSummary](shapes-1.md#bytematchsetsummary)> |  | An array of ByteMatchSetSummary objects. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception)

### `ListGeoMatchSets`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Returns an array of GeoMatchSetSummary objects in the response.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.ListGeoMatchSets`
- CLI: `aws waf-regional list-geo-match-sets`
- boto3: `list_geo_match_sets` (client `waf-regional`)
- IAM actions: `waf-regional:ListGeoMatchSets`

Request (`ListGeoMatchSetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextMarker` | string | no | length 1..1224; pattern `\S` | If you specify a value for `Limit` and you have more `GeoMatchSet`s than the value of `Limit`, AWS WAF returns a `NextMarker` value in the response that allows you to list another group of `GeoMatchSet` objects. For the second and subsequent `ListGeoMatchSets` requests, specify the value of `NextMarker` from the previous response to get information about another batch of `GeoMatchSet` objects. |
| `Limit` | integer | no | range 0..100; model default `0` | Specifies the number of `GeoMatchSet` objects that you want AWS WAF to return for this request. If you have more `GeoMatchSet` objects than the number you specify for `Limit`, the response includes a `NextMarker` value that you can use to get another batch of `GeoMatchSet` objects. |

Response (`ListGeoMatchSetsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextMarker` | string | length 1..1224; pattern `\S` | If you have more `GeoMatchSet` objects than the number that you specified for `Limit` in the request, the response includes a `NextMarker` value. To list more `GeoMatchSet` objects, submit another `ListGeoMatchSets` request, and specify the `NextMarker` value from the response in the `NextMarker` value in the next request. |
| `GeoMatchSets` | list<[GeoMatchSetSummary](shapes-1.md#geomatchsetsummary)> |  | An array of GeoMatchSetSummary objects. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception)

### `ListIPSets`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Returns an array of IPSetSummary objects in the response.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.ListIPSets`
- CLI: `aws waf-regional list-ip-sets`
- boto3: `list_ip_sets` (client `waf-regional`)
- IAM actions: `waf-regional:ListIPSets`

Request (`ListIPSetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextMarker` | string | no | length 1..1224; pattern `\S` | AWS WAF returns a `NextMarker` value in the response that allows you to list another group of `IPSets`. For the second and subsequent `ListIPSets` requests, specify the value of `NextMarker` from the previous response to get information about another batch of `IPSets`. |
| `Limit` | integer | no | range 0..100; model default `0` | Specifies the number of `IPSet` objects that you want AWS WAF to return for this request. If you have more `IPSet` objects than the number you specify for `Limit`, the response includes a `NextMarker` value that you can use to get another batch of `IPSet` objects. |

Response (`ListIPSetsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextMarker` | string | length 1..1224; pattern `\S` | To list more `IPSet` objects, submit another `ListIPSets` request, and in the next request use the `NextMarker` response value as the `NextMarker` value. |
| `IPSets` | list<[IPSetSummary](shapes-1.md#ipsetsummary)> |  | An array of IPSetSummary objects. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception)

Example from the model (`smithy.api#examples` of `ListIPSets`, lines 7625-7639 of the model file, verbatim): To list IP sets

```json
          {
            "title": "To list IP sets",
            "documentation": "The following example returns an array of up to 100 IP match sets.",
            "input": {
              "Limit": 100
            },
            "output": {
              "IPSets": [
                {
                  "IPSetId": "abcd12f2-46da-4fdb-b8d5-fbd4c466928f",
                  "Name": "MyIPSetFriendlyName"
                }
              ]
            }
          }
```

### `ListLoggingConfigurations`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Returns an array of LoggingConfiguration objects.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.ListLoggingConfigurations`
- CLI: `aws waf-regional list-logging-configurations`
- boto3: `list_logging_configurations` (client `waf-regional`)
- IAM actions: `waf-regional:ListLoggingConfigurations`

Request (`ListLoggingConfigurationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextMarker` | string | no | length 1..1224; pattern `\S` | If you specify a value for `Limit` and you have more `LoggingConfigurations` than the value of `Limit`, AWS WAF returns a `NextMarker` value in the response that allows you to list another group of `LoggingConfigurations`. For the second and subsequent `ListLoggingConfigurations` requests, specify the value of `NextMarker` from the previous response to get information about another batch of `ListLoggingConfigurations`. |
| `Limit` | integer | no | range 0..100; model default `0` | Specifies the number of `LoggingConfigurations` that you want AWS WAF to return for this request. If you have more `LoggingConfigurations` than the number that you specify for `Limit`, the response includes a `NextMarker` value that you can use to get another batch of `LoggingConfigurations`. |

Response (`ListLoggingConfigurationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LoggingConfigurations` | list<[LoggingConfiguration](shapes-1.md#loggingconfiguration)> |  | An array of LoggingConfiguration objects. |
| `NextMarker` | string | length 1..1224; pattern `\S` | If you have more `LoggingConfigurations` than the number that you specified for `Limit` in the request, the response includes a `NextMarker` value. To list more `LoggingConfigurations`, submit another `ListLoggingConfigurations` request, and specify the `NextMarker` value from the response in the `NextMarker` value in the next request. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidParameterException`](shapes-1.md#wafinvalidparameterexception), [`WAFNonexistentItemException`](shapes-1.md#wafnonexistentitemexception)

### `ListRateBasedRules`

- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Returns an array of RuleSummary objects.
- HTTP: `POST /` with `X-Amz-Target: AWSWAF_Regional_20161128.ListRateBasedRules`
- CLI: `aws waf-regional list-rate-based-rules`
- boto3: `list_rate_based_rules` (client `waf-regional`)
- IAM actions: `waf-regional:ListRateBasedRules`

Request (`ListRateBasedRulesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextMarker` | string | no | length 1..1224; pattern `\S` | If you specify a value for `Limit` and you have more `Rules` than the value of `Limit`, AWS WAF returns a `NextMarker` value in the response that allows you to list another group of `Rules`. For the second and subsequent `ListRateBasedRules` requests, specify the value of `NextMarker` from the previous response to get information about another batch of `Rules`. |
| `Limit` | integer | no | range 0..100; model default `0` | Specifies the number of `Rules` that you want AWS WAF to return for this request. If you have more `Rules` than the number that you specify for `Limit`, the response includes a `NextMarker` value that you can use to get another batch of `Rules`. |

Response (`ListRateBasedRulesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextMarker` | string | length 1..1224; pattern `\S` | If you have more `Rules` than the number that you specified for `Limit` in the request, the response includes a `NextMarker` value. To list more `Rules`, submit another `ListRateBasedRules` request, and specify the `NextMarker` value from the response in the `NextMarker` value in the next request. |
| `Rules` | list<[RuleSummary](shapes-1.md#rulesummary)> |  | An array of RuleSummary objects. |

Errors: [`WAFInternalErrorException`](shapes-1.md#wafinternalerrorexception), [`WAFInvalidAccountException`](shapes-1.md#wafinvalidaccountexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/waf-regional/service/2016-11-28/waf-regional-2016-11-28.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_waf-regional.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/waf-regional/2016-11-28/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 15 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/waf-regional/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
