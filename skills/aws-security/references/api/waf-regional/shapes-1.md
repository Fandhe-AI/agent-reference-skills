---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/waf-regional/service/2016-11-28/waf-regional-2016-11-28.json
---

# AWS WAF Regional data types (waf-regional)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `waf-regional`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/waf-regional/service/2016-11-28/waf-regional-2016-11-28.json#L11606-L11613 (shape `WAFInvalidAccountException`, lines 11606-11613 of the model file, verbatim):

```json
    "com.amazonaws.wafregional#WAFInvalidAccountException": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>The operation failed because you tried to create, update, or delete an object by using an invalid account identifier.</p>",
        "smithy.api#error": "client"
      }
    },
```

## Options / Props

### ActivatedRule

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>The `ActivatedRule` object in an UpdateWebACL request specifies a `Rule` that you want to insert or delete, the priority of the `Rule` in the `WebACL`, and the action that you want AWS WAF to take when a web request matches the `Rule` (`ALLOW`, `BLOCK`, or `COUNT`).<br>To specify whether to insert or delete a `Rule`, use the `Action` parameter in the WebACLUpdate data type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Priority` | integer | yes |  | Specifies the order in which the `Rules` in a `WebACL` are evaluated. Rules with a lower value for `Priority` are evaluated before `Rules` with a higher value. The value must be a unique integer. If you add multiple `Rules` to a `WebACL`, the values don't need to be consecutive. |
| `RuleId` | string | yes | length 1..128; pattern `\S` | The `RuleId` for a `Rule`. You use `RuleId` to get more information about a `Rule` (see GetRule), update a `Rule` (see UpdateRule), insert a `Rule` into a `WebACL` or delete a one from a `WebACL` (see UpdateWebACL), or delete a `Rule` from AWS WAF (see DeleteRule).<br>`RuleId` is returned by CreateRule and by ListRules. |
| `Action` | [WafAction](shapes-1.md#wafaction) | no |  | Specifies the action that CloudFront or AWS WAF takes when a web request matches the conditions in the `Rule`. Valid values for `Action` include the following:<br>- `ALLOW`: CloudFront responds with the requested object.<br>- `BLOCK`: CloudFront responds with an HTTP 403 (Forbidden) status code.<br>- `COUNT`: AWS WAF increments a counter of requests that match the conditions in the rule and then continues to inspect the web request based on the remaining rules in the web ACL.<br>`ActivatedRule\|OverrideAction` applies only when updating or adding a `RuleGroup` to a `WebACL`. In this case, you do not use `ActivatedRule\|Action`. For all other update requests, `ActivatedRule\|Action` is used instead of `ActivatedRule\|OverrideAction`. |
| `OverrideAction` | [WafOverrideAction](shapes-1.md#wafoverrideaction) | no |  | Use the `OverrideAction` to test your `RuleGroup`.<br>Any rule in a `RuleGroup` can potentially block a request. If you set the `OverrideAction` to `None`, the `RuleGroup` will block a request if any individual rule in the `RuleGroup` matches the request and is configured to block that request. However if you first want to test the `RuleGroup`, set the `OverrideAction` to `Count`. The `RuleGroup` will then override any block action specified by individual rules contained within the group. Instead of blocking matching requests, those requests will be counted. You can view a record of counted requests using GetSampledRequests.<br>`ActivatedRule\|OverrideAction` applies only when updating or adding a `RuleGroup` to a `WebACL`. In this case you do not use `ActivatedRule\|Action`. For all other update requests, `ActivatedRule\|Action` is used instead of `ActivatedRule\|OverrideAction`. |
| `Type` | [WafRuleType](shapes-1.md#wafruletype) | no |  | The rule type, either `REGULAR`, as defined by Rule, `RATE_BASED`, as defined by RateBasedRule, or `GROUP`, as defined by RuleGroup. The default is REGULAR. Although this field is optional, be aware that if you try to add a RATE_BASED rule to a web ACL without setting the type, the UpdateWebACL request will fail because the request tries to add a REGULAR rule with the specified ID, which does not exist. |
| `ExcludedRules` | list<[ExcludedRule](shapes-1.md#excludedrule)> | no |  | An array of rules to exclude from a rule group. This is applicable only when the `ActivatedRule` refers to a `RuleGroup`.<br>Sometimes it is necessary to troubleshoot rule groups that are blocking traffic unexpectedly (false positives). One troubleshooting technique is to identify the specific rule within the rule group that is blocking the legitimate traffic and then disable (exclude) that particular rule. You can exclude rules from both your own rule groups and AWS Marketplace rule groups that have been associated with a web ACL.<br>Specifying `ExcludedRules` does not remove those rules from the rule group. Rather, it changes the action for the rules to `COUNT`. Therefore, requests that match an `ExcludedRule` are counted but not blocked. The `RuleGroup` owner will receive COUNT metrics for each `ExcludedRule`.<br>If you want to exclude rules from a rule group that is already associated with a web ACL, perform the following steps:<br>- Use the AWS WAF logs to identify the IDs of the rules that you want to exclude. For more information about the logs, see [Logging Web ACL Traffic Information](https://docs.aws.amazon.com/waf/latest/developerguide/logging.html).<br>- Submit an UpdateWebACL request that has two actions:<br>- The first action deletes the existing rule group from the web ACL. That is, in the UpdateWebACL request, the first `Updates:Action` should be `DELETE` and `Updates:ActivatedRule:RuleId` should be the rule group that contains the rules that you want to exclude.<br>- The second action inserts the same rule group back in, but specifying the rules to exclude. That is, the second `Updates:Action` should be `INSERT`, `Updates:ActivatedRule:RuleId` should be the rule group that you just removed, and `ExcludedRules` should contain the rules that you want to exclude. |

### ByteMatchSet

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>In a GetByteMatchSet request, `ByteMatchSet` is a complex type that contains the `ByteMatchSetId` and `Name` of a `ByteMatchSet`, and the values that you specified when you updated the `ByteMatchSet`.<br>A complex type that contains `ByteMatchTuple` objects, which specify the parts of web requests that you want AWS WAF to inspect and the values that you want AWS WAF to search for. If a `ByteMatchSet` contains more than one `ByteMatchTuple` object, a request needs to match the settings in only one `ByteMatchTuple` to be considered a match.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ByteMatchSetId` | string | yes | length 1..128; pattern `\S` | The `ByteMatchSetId` for a `ByteMatchSet`. You use `ByteMatchSetId` to get information about a `ByteMatchSet` (see GetByteMatchSet), update a `ByteMatchSet` (see UpdateByteMatchSet), insert a `ByteMatchSet` into a `Rule` or delete one from a `Rule` (see UpdateRule), and delete a `ByteMatchSet` from AWS WAF (see DeleteByteMatchSet).<br>`ByteMatchSetId` is returned by CreateByteMatchSet and by ListByteMatchSets. |
| `Name` | string | no | length 1..128; pattern `\S` | A friendly name or description of the ByteMatchSet. You can't change `Name` after you create a `ByteMatchSet`. |
| `ByteMatchTuples` | list<[ByteMatchTuple](shapes-1.md#bytematchtuple)> | yes |  | Specifies the bytes (typically a string that corresponds with ASCII characters) that you want AWS WAF to search for in web requests, the location in requests that you want AWS WAF to search, and other settings. |

### ByteMatchSetSummary

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Returned by ListByteMatchSets. Each `ByteMatchSetSummary` object includes the `Name` and `ByteMatchSetId` for one ByteMatchSet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ByteMatchSetId` | string | yes | length 1..128; pattern `\S` | The `ByteMatchSetId` for a `ByteMatchSet`. You use `ByteMatchSetId` to get information about a `ByteMatchSet`, update a `ByteMatchSet`, remove a `ByteMatchSet` from a `Rule`, and delete a `ByteMatchSet` from AWS WAF.<br>`ByteMatchSetId` is returned by CreateByteMatchSet and by ListByteMatchSets. |
| `Name` | string | yes | length 1..128; pattern `\S` | A friendly name or description of the ByteMatchSet. You can't change `Name` after you create a `ByteMatchSet`. |

### ByteMatchSetUpdate

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>In an UpdateByteMatchSet request, `ByteMatchSetUpdate` specifies whether to insert or delete a ByteMatchTuple and includes the settings for the `ByteMatchTuple`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | [ChangeAction](shapes-1.md#changeaction) | yes |  | Specifies whether to insert or delete a ByteMatchTuple. |
| `ByteMatchTuple` | [ByteMatchTuple](shapes-1.md#bytematchtuple) | yes |  | Information about the part of a web request that you want AWS WAF to inspect and the value that you want AWS WAF to search for. If you specify `DELETE` for the value of `Action`, the `ByteMatchTuple` values must exactly match the values in the `ByteMatchTuple` that you want to delete from the `ByteMatchSet`. |

### ByteMatchTuple

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>The bytes (typically a string that corresponds with ASCII characters) that you want AWS WAF to search for in web requests, the location in requests that you want AWS WAF to search, and other settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldToMatch` | [FieldToMatch](shapes-1.md#fieldtomatch) | yes |  | The part of a web request that you want AWS WAF to search, such as a specified header or a query string. For more information, see FieldToMatch. |
| `TargetString` | blob | yes |  | The value that you want AWS WAF to search for. AWS WAF searches for the specified string in the part of web requests that you specified in `FieldToMatch`. The maximum length of the value is 50 bytes.<br>Valid values depend on the values that you specified for `FieldToMatch`:<br>- `HEADER`: The value that you want AWS WAF to search for in the request header that you specified in FieldToMatch, for example, the value of the `User-Agent` or `Referer` header.<br>- `METHOD`: The HTTP method, which indicates the type of operation specified in the request. CloudFront supports the following methods: `DELETE`, `GET`, `HEAD`, `OPTIONS`, `PATCH`, `POST`, and `PUT`.<br>- `QUERY_STRING`: The value that you want AWS WAF to search for in the query string, which is the part of a URL that appears after a `?` character.<br>- `URI`: The value that you want AWS WAF to search for in the part of a URL that identifies a resource, for example, `/images/daily-ad.jpg`.<br>- `BODY`: The part of a request that contains any additional data that you want to send to your web server as the HTTP request body, such as data from a form. The request body immediately follows the request headers. Note that only the first `8192` bytes of the request body are forwarded to AWS WAF for inspection. To allow or block requests based on the length of the body, you can create a size constraint set. For more information, see CreateSizeConstraintSet.<br>- `SINGLE_QUERY_ARG`: The parameter in the query string that you will inspect, such as UserName or SalesRegion. The maximum length for `SINGLE_QUERY_ARG` is 30 characters.<br>- `ALL_QUERY_ARGS`: Similar to `SINGLE_QUERY_ARG`, but instead of inspecting a single parameter, AWS WAF inspects all parameters within the query string for the value or regex pattern that you specify in `TargetString`.<br>If `TargetString` includes alphabetic characters A-Z and a-z, note that the value is case sensitive.<br>If you're using the AWS WAF API<br>Specify a base64-encoded version of the value. The maximum length of the value before you base64-encode it is 50 bytes.<br>For example, suppose the value of `Type` is `HEADER` and the value of `Data` is `User-Agent`. If you want to search the `User-Agent` header for the value `BadBot`, you base64-encode `BadBot` using MIME base64-encoding and include the resulting value, `QmFkQm90`, in the value of `TargetString`.<br>If you're using the AWS CLI or one of the AWS SDKs<br>The value that you want AWS WAF to search for. The SDK automatically base64 encodes the value. |
| `TextTransformation` | [TextTransformation](shapes-1.md#texttransformation) | yes |  | Text transformations eliminate some of the unusual formatting that attackers use in web requests in an effort to bypass AWS WAF. If you specify a transformation, AWS WAF performs the transformation on `FieldToMatch` before inspecting it for a match.<br>You can only specify a single type of TextTransformation.<br>CMD_LINE<br>When you're concerned that attackers are injecting an operating system command line command and using unusual formatting to disguise some or all of the command, use this option to perform the following transformations:<br>- Delete the following characters: \ " ' ^<br>- Delete spaces before the following characters: / (<br>- Replace the following characters with a space: , ;<br>- Replace multiple spaces with one space<br>- Convert uppercase letters (A-Z) to lowercase (a-z)<br>COMPRESS_WHITE_SPACE<br>Use this option to replace the following characters with a space character (decimal 32):<br>- \f, formfeed, decimal 12<br>- \t, tab, decimal 9<br>- \n, newline, decimal 10<br>- \r, carriage return, decimal 13<br>- \v, vertical tab, decimal 11<br>- non-breaking space, decimal 160<br>`COMPRESS_WHITE_SPACE` also replaces multiple spaces with one space.<br>HTML_ENTITY_DECODE<br>Use this option to replace HTML-encoded characters with unencoded characters. `HTML_ENTITY_DECODE` performs the following operations:<br>- Replaces `(ampersand)quot;` with `"`<br>- Replaces `(ampersand)nbsp;` with a non-breaking space, decimal 160<br>- Replaces `(ampersand)lt;` with a "less than" symbol<br>- Replaces `(ampersand)gt;` with `>`<br>- Replaces characters that are represented in hexadecimal format, `(ampersand)#xhhhh;`, with the corresponding characters<br>- Replaces characters that are represented in decimal format, `(ampersand)#nnnn;`, with the corresponding characters<br>LOWERCASE<br>Use this option to convert uppercase letters (A-Z) to lowercase (a-z).<br>URL_DECODE<br>Use this option to decode a URL-encoded value.<br>NONE<br>Specify `NONE` if you don't want to perform any text transformations. |
| `PositionalConstraint` | [PositionalConstraint](shapes-1.md#positionalconstraint) | yes |  | Within the portion of a web request that you want to search (for example, in the query string, if any), specify where you want AWS WAF to search. Valid values include the following:<br>CONTAINS<br>The specified part of the web request must include the value of `TargetString`, but the location doesn't matter.<br>CONTAINS_WORD<br>The specified part of the web request must include the value of `TargetString`, and `TargetString` must contain only alphanumeric characters or underscore (A-Z, a-z, 0-9, or \_). In addition, `TargetString` must be a word, which means one of the following:<br>- `TargetString` exactly matches the value of the specified part of the web request, such as the value of a header.<br>- `TargetString` is at the beginning of the specified part of the web request and is followed by a character other than an alphanumeric character or underscore (\_), for example, `BadBot;`.<br>- `TargetString` is at the end of the specified part of the web request and is preceded by a character other than an alphanumeric character or underscore (\_), for example, `;BadBot`.<br>- `TargetString` is in the middle of the specified part of the web request and is preceded and followed by characters other than alphanumeric characters or underscore (\_), for example, `-BadBot;`.<br>EXACTLY<br>The value of the specified part of the web request must exactly match the value of `TargetString`.<br>STARTS_WITH<br>The value of `TargetString` must appear at the beginning of the specified part of the web request.<br>ENDS_WITH<br>The value of `TargetString` must appear at the end of the specified part of the web request. |

### ChangeAction

- Kind: enum

| Value | Description |
|---|---|
| `INSERT` |  |
| `DELETE` |  |

### ChangeTokenStatus

- Kind: enum

| Value | Description |
|---|---|
| `PROVISIONED` |  |
| `PENDING` |  |
| `INSYNC` |  |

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

### ExcludedRule

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>The rule to exclude from a rule group. This is applicable only when the `ActivatedRule` refers to a `RuleGroup`. The rule must belong to the `RuleGroup` that is specified by the `ActivatedRule`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleId` | string | yes | length 1..128; pattern `\S` | The unique identifier for the rule to exclude from the rule group. |

### FieldToMatch

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Specifies where in a web request to look for `TargetString`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [MatchFieldType](shapes-1.md#matchfieldtype) | yes |  | The part of the web request that you want AWS WAF to search for a specified string. Parts of a request that you can search include the following:<br>- `HEADER`: A specified request header, for example, the value of the `User-Agent` or `Referer` header. If you choose `HEADER` for the type, specify the name of the header in `Data`.<br>- `METHOD`: The HTTP method, which indicated the type of operation that the request is asking the origin to perform. Amazon CloudFront supports the following methods: `DELETE`, `GET`, `HEAD`, `OPTIONS`, `PATCH`, `POST`, and `PUT`.<br>- `QUERY_STRING`: A query string, which is the part of a URL that appears after a `?` character, if any.<br>- `URI`: The part of a web request that identifies a resource, for example, `/images/daily-ad.jpg`.<br>- `BODY`: The part of a request that contains any additional data that you want to send to your web server as the HTTP request body, such as data from a form. The request body immediately follows the request headers. Note that only the first `8192` bytes of the request body are forwarded to AWS WAF for inspection. To allow or block requests based on the length of the body, you can create a size constraint set. For more information, see CreateSizeConstraintSet.<br>- `SINGLE_QUERY_ARG`: The parameter in the query string that you will inspect, such as UserName or SalesRegion. The maximum length for `SINGLE_QUERY_ARG` is 30 characters.<br>- `ALL_QUERY_ARGS`: Similar to `SINGLE_QUERY_ARG`, but rather than inspecting a single parameter, AWS WAF will inspect all parameters within the query for the value or regex pattern that you specify in `TargetString`. |
| `Data` | string | no | length 1..128; pattern `\S` | When the value of `Type` is `HEADER`, enter the name of the header that you want AWS WAF to search, for example, `User-Agent` or `Referer`. The name of the header is not case sensitive.<br>When the value of `Type` is `SINGLE_QUERY_ARG`, enter the name of the parameter that you want AWS WAF to search, for example, `UserName` or `SalesRegion`. The parameter name is not case sensitive.<br>If the value of `Type` is any other value, omit `Data`. |

### GeoMatchConstraint

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>The country from which web requests originate that you want AWS WAF to search for.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [GeoMatchConstraintType](shapes-1.md#geomatchconstrainttype) | yes |  | The type of geographical area you want AWS WAF to search for. Currently `Country` is the only valid value. |
| `Value` | [GeoMatchConstraintValue](shapes-1.md#geomatchconstraintvalue) | yes |  | The country that you want AWS WAF to search for. |

### GeoMatchConstraintType

- Kind: enum

| Value | Description |
|---|---|
| `Country` |  |

### GeoMatchConstraintValue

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

### GeoMatchSet

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Contains one or more countries that AWS WAF will search for.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GeoMatchSetId` | string | yes | length 1..128; pattern `\S` | The `GeoMatchSetId` for an `GeoMatchSet`. You use `GeoMatchSetId` to get information about a `GeoMatchSet` (see GeoMatchSet), update a `GeoMatchSet` (see UpdateGeoMatchSet), insert a `GeoMatchSet` into a `Rule` or delete one from a `Rule` (see UpdateRule), and delete a `GeoMatchSet` from AWS WAF (see DeleteGeoMatchSet).<br>`GeoMatchSetId` is returned by CreateGeoMatchSet and by ListGeoMatchSets. |
| `Name` | string | no | length 1..128; pattern `\S` | A friendly name or description of the GeoMatchSet. You can't change the name of an `GeoMatchSet` after you create it. |
| `GeoMatchConstraints` | list<[GeoMatchConstraint](shapes-1.md#geomatchconstraint)> | yes |  | An array of GeoMatchConstraint objects, which contain the country that you want AWS WAF to search for. |

### GeoMatchSetSummary

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Contains the identifier and the name of the `GeoMatchSet`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GeoMatchSetId` | string | yes | length 1..128; pattern `\S` | The `GeoMatchSetId` for an GeoMatchSet. You can use `GeoMatchSetId` in a GetGeoMatchSet request to get detailed information about an GeoMatchSet. |
| `Name` | string | yes | length 1..128; pattern `\S` | A friendly name or description of the GeoMatchSet. You can't change the name of an `GeoMatchSet` after you create it. |

### GeoMatchSetUpdate

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Specifies the type of update to perform to an GeoMatchSet with UpdateGeoMatchSet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | [ChangeAction](shapes-1.md#changeaction) | yes |  | Specifies whether to insert or delete a country with UpdateGeoMatchSet. |
| `GeoMatchConstraint` | [GeoMatchConstraint](shapes-1.md#geomatchconstraint) | yes |  | The country from which web requests originate that you want AWS WAF to search for. |

### HTTPHeader

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>The response from a GetSampledRequests request includes an `HTTPHeader` complex type that appears as `Headers` in the response syntax. `HTTPHeader` contains the names and values of all of the headers that appear in one of the web requests that were returned by `GetSampledRequests`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of one of the headers in the sampled web request. |
| `Value` | string | no |  | The value of one of the headers in the sampled web request. |

### HTTPRequest

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>The response from a GetSampledRequests request includes an `HTTPRequest` complex type that appears as `Request` in the response syntax. `HTTPRequest` contains information about one of the web requests that were returned by `GetSampledRequests`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientIP` | string | no |  | The IP address that the request originated from. If the `WebACL` is associated with a CloudFront distribution, this is the value of one of the following fields in CloudFront access logs:<br>- `c-ip`, if the viewer did not use an HTTP proxy or a load balancer to send the request<br>- `x-forwarded-for`, if the viewer did use an HTTP proxy or a load balancer to send the request |
| `Country` | string | no |  | The two-letter country code for the country that the request originated from. For a current list of country codes, see the Wikipedia entry [ISO 3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2). |
| `URI` | string | no |  | The part of a web request that identifies the resource, for example, `/images/daily-ad.jpg`. |
| `Method` | string | no |  | The HTTP method specified in the sampled web request. CloudFront supports the following methods: `DELETE`, `GET`, `HEAD`, `OPTIONS`, `PATCH`, `POST`, and `PUT`. |
| `HTTPVersion` | string | no |  | The HTTP version specified in the sampled web request, for example, `HTTP/1.1`. |
| `Headers` | list<[HTTPHeader](shapes-1.md#httpheader)> | no |  | A complex type that contains two values for each header in the sampled web request: the name of the header and the value of the header. |

### IPSet

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Contains one or more IP addresses or blocks of IP addresses specified in Classless Inter-Domain Routing (CIDR) notation. AWS WAF supports IPv4 address ranges: /8 and any range between /16 through /32. AWS WAF supports IPv6 address ranges: /24, /32, /48, /56, /64, and /128.<br>To specify an individual IP address, you specify the four-part IP address followed by a `/32`, for example, 192.0.2.0/32. To block a range of IP addresses, you can specify /8 or any range between /16 through /32 (for IPv4) or /24, /32, /48, /56, /64, or /128 (for IPv6). For more information about CIDR notation, see the Wikipedia entry [Classless Inter-Domain Routing](https://en.wikipedia.org/wiki/Classless_Inter-Domain_Routing).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IPSetId` | string | yes | length 1..128; pattern `\S` | The `IPSetId` for an `IPSet`. You use `IPSetId` to get information about an `IPSet` (see GetIPSet), update an `IPSet` (see UpdateIPSet), insert an `IPSet` into a `Rule` or delete one from a `Rule` (see UpdateRule), and delete an `IPSet` from AWS WAF (see DeleteIPSet).<br>`IPSetId` is returned by CreateIPSet and by ListIPSets. |
| `Name` | string | no | length 1..128; pattern `\S` | A friendly name or description of the IPSet. You can't change the name of an `IPSet` after you create it. |
| `IPSetDescriptors` | list<[IPSetDescriptor](shapes-1.md#ipsetdescriptor)> | yes |  | The IP address type (`IPV4` or `IPV6`) and the IP address range (in CIDR notation) that web requests originate from. If the `WebACL` is associated with a CloudFront distribution and the viewer did not use an HTTP proxy or a load balancer to send the request, this is the value of the c-ip field in the CloudFront access logs. |

### IPSetDescriptor

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Specifies the IP address type (`IPV4` or `IPV6`) and the IP address range (in CIDR format) that web requests originate from.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [IPSetDescriptorType](shapes-1.md#ipsetdescriptortype) | yes |  | Specify `IPV4` or `IPV6`. |
| `Value` | string | yes | length 1..50; pattern `\S` | Specify an IPv4 address by using CIDR notation. For example:<br>- To configure AWS WAF to allow, block, or count requests that originated from the IP address 192.0.2.44, specify `192.0.2.44/32`.<br>- To configure AWS WAF to allow, block, or count requests that originated from IP addresses from 192.0.2.0 to 192.0.2.255, specify `192.0.2.0/24`.<br>For more information about CIDR notation, see the Wikipedia entry [Classless Inter-Domain Routing](https://en.wikipedia.org/wiki/Classless_Inter-Domain_Routing).<br>Specify an IPv6 address by using CIDR notation. For example:<br>- To configure AWS WAF to allow, block, or count requests that originated from the IP address 1111:0000:0000:0000:0000:0000:0000:0111, specify `1111:0000:0000:0000:0000:0000:0000:0111/128`.<br>- To configure AWS WAF to allow, block, or count requests that originated from IP addresses 1111:0000:0000:0000:0000:0000:0000:0000 to 1111:0000:0000:0000:ffff:ffff:ffff:ffff, specify `1111:0000:0000:0000:0000:0000:0000:0000/64`. |

### IPSetDescriptorType

- Kind: enum

| Value | Description |
|---|---|
| `IPV4` |  |
| `IPV6` |  |

### IPSetSummary

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Contains the identifier and the name of the `IPSet`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IPSetId` | string | yes | length 1..128; pattern `\S` | The `IPSetId` for an IPSet. You can use `IPSetId` in a GetIPSet request to get detailed information about an IPSet. |
| `Name` | string | yes | length 1..128; pattern `\S` | A friendly name or description of the IPSet. You can't change the name of an `IPSet` after you create it. |

### IPSetUpdate

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Specifies the type of update to perform to an IPSet with UpdateIPSet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | [ChangeAction](shapes-1.md#changeaction) | yes |  | Specifies whether to insert or delete an IP address with UpdateIPSet. |
| `IPSetDescriptor` | [IPSetDescriptor](shapes-1.md#ipsetdescriptor) | yes |  | The IP address type (`IPV4` or `IPV6`) and the IP address range (in CIDR notation) that web requests originate from. |

### LoggingConfiguration

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>The Amazon Kinesis Data Firehose, `RedactedFields` information, and the web ACL Amazon Resource Name (ARN).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1224; pattern `\S` | The Amazon Resource Name (ARN) of the web ACL that you want to associate with `LogDestinationConfigs`. |
| `LogDestinationConfigs` | list<string> | yes | length 1..1 | An array of Amazon Kinesis Data Firehose ARNs. |
| `RedactedFields` | list<[FieldToMatch](shapes-1.md#fieldtomatch)> | no |  | The parts of the request that you want redacted from the logs. For example, if you redact the cookie field, the cookie field in the firehose will be `xxx`. |

### MatchFieldType

- Kind: enum

| Value | Description |
|---|---|
| `URI` |  |
| `QUERY_STRING` |  |
| `HEADER` |  |
| `METHOD` |  |
| `BODY` |  |
| `SINGLE_QUERY_ARG` |  |
| `ALL_QUERY_ARGS` |  |

### MigrationErrorType

- Kind: enum

| Value | Description |
|---|---|
| `ENTITY_NOT_SUPPORTED` |  |
| `ENTITY_NOT_FOUND` |  |
| `S3_BUCKET_NO_PERMISSION` |  |
| `S3_BUCKET_NOT_ACCESSIBLE` |  |
| `S3_BUCKET_NOT_FOUND` |  |
| `S3_BUCKET_INVALID_REGION` |  |
| `S3_INTERNAL_ERROR` |  |

### ParameterExceptionField

- Kind: enum

| Value | Description |
|---|---|
| `CHANGE_ACTION` |  |
| `WAF_ACTION` |  |
| `WAF_OVERRIDE_ACTION` |  |
| `PREDICATE_TYPE` |  |
| `IPSET_TYPE` |  |
| `BYTE_MATCH_FIELD_TYPE` |  |
| `SQL_INJECTION_MATCH_FIELD_TYPE` |  |
| `BYTE_MATCH_TEXT_TRANSFORMATION` |  |
| `BYTE_MATCH_POSITIONAL_CONSTRAINT` |  |
| `SIZE_CONSTRAINT_COMPARISON_OPERATOR` |  |
| `GEO_MATCH_LOCATION_TYPE` |  |
| `GEO_MATCH_LOCATION_VALUE` |  |
| `RATE_KEY` |  |
| `RULE_TYPE` |  |
| `NEXT_MARKER` |  |
| `RESOURCE_ARN` |  |
| `TAGS` |  |
| `TAG_KEYS` |  |

### ParameterExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `INVALID_OPTION` |  |
| `ILLEGAL_COMBINATION` |  |
| `ILLEGAL_ARGUMENT` |  |
| `INVALID_TAG_KEY` |  |

### PositionalConstraint

- Kind: enum

| Value | Description |
|---|---|
| `EXACTLY` |  |
| `STARTS_WITH` |  |
| `ENDS_WITH` |  |
| `CONTAINS` |  |
| `CONTAINS_WORD` |  |

### Predicate

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Specifies the ByteMatchSet, IPSet, SqlInjectionMatchSet, XssMatchSet, RegexMatchSet, GeoMatchSet, and SizeConstraintSet objects that you want to add to a `Rule` and, for each object, indicates whether you want to negate the settings, for example, requests that do NOT originate from the IP address 192.0.2.44.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Negated` | boolean | yes |  | Set `Negated` to `False` if you want AWS WAF to allow, block, or count requests based on the settings in the specified ByteMatchSet, IPSet, SqlInjectionMatchSet, XssMatchSet, RegexMatchSet, GeoMatchSet, or SizeConstraintSet. For example, if an `IPSet` includes the IP address `192.0.2.44`, AWS WAF will allow or block requests based on that IP address.<br>Set `Negated` to `True` if you want AWS WAF to allow or block a request based on the negation of the settings in the ByteMatchSet, IPSet, SqlInjectionMatchSet, XssMatchSet, RegexMatchSet, GeoMatchSet, or SizeConstraintSet. For example, if an `IPSet` includes the IP address `192.0.2.44`, AWS WAF will allow, block, or count requests based on all IP addresses except `192.0.2.44`. |
| `Type` | [PredicateType](shapes-1.md#predicatetype) | yes |  | The type of predicate in a `Rule`, such as `ByteMatch` or `IPSet`. |
| `DataId` | string | yes | length 1..128; pattern `\S` | A unique identifier for a predicate in a `Rule`, such as `ByteMatchSetId` or `IPSetId`. The ID is returned by the corresponding `Create` or `List` command. |

### PredicateType

- Kind: enum

| Value | Description |
|---|---|
| `IPMatch` |  |
| `ByteMatch` |  |
| `SqlInjectionMatch` |  |
| `GeoMatch` |  |
| `SizeConstraint` |  |
| `XssMatch` |  |
| `RegexMatch` |  |

### RateBasedRule

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>A `RateBasedRule` is identical to a regular Rule, with one addition: a `RateBasedRule` counts the number of requests that arrive from a specified IP address every five minutes. For example, based on recent requests that you've seen from an attacker, you might create a `RateBasedRule` that includes the following conditions:<br>- The requests come from 192.0.2.44.<br>- They contain the value `BadBot` in the `User-Agent` header.<br>In the rule, you also define the rate limit as 1,000.<br>Requests that meet both of these conditions and exceed 1,000 requests every five minutes trigger the rule's action (block or count), which is defined in the web ACL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleId` | string | yes | length 1..128; pattern `\S` | A unique identifier for a `RateBasedRule`. You use `RuleId` to get more information about a `RateBasedRule` (see GetRateBasedRule), update a `RateBasedRule` (see UpdateRateBasedRule), insert a `RateBasedRule` into a `WebACL` or delete one from a `WebACL` (see UpdateWebACL), or delete a `RateBasedRule` from AWS WAF (see DeleteRateBasedRule). |
| `Name` | string | no | length 1..128; pattern `\S` | A friendly name or description for a `RateBasedRule`. You can't change the name of a `RateBasedRule` after you create it. |
| `MetricName` | string | no | length 1..128; pattern `\S` | A friendly name or description for the metrics for a `RateBasedRule`. The name can contain only alphanumeric characters (A-Z, a-z, 0-9), with maximum length 128 and minimum length one. It can't contain whitespace or metric names reserved for AWS WAF, including "All" and "Default_Action." You can't change the name of the metric after you create the `RateBasedRule`. |
| `MatchPredicates` | list<[Predicate](shapes-1.md#predicate)> | yes |  | The `Predicates` object contains one `Predicate` element for each ByteMatchSet, IPSet, or SqlInjectionMatchSet object that you want to include in a `RateBasedRule`. |
| `RateKey` | [RateKey](shapes-1.md#ratekey) | yes |  | The field that AWS WAF uses to determine if requests are likely arriving from single source and thus subject to rate monitoring. The only valid value for `RateKey` is `IP`. `IP` indicates that requests arriving from the same IP address are subject to the `RateLimit` that is specified in the `RateBasedRule`. |
| `RateLimit` | long | yes | range 100..2000000000 | The maximum number of requests, which have an identical value in the field specified by the `RateKey`, allowed in a five-minute period. If the number of requests exceeds the `RateLimit` and the other predicates specified in the rule are also met, AWS WAF triggers the action that is specified for this rule. |

### RateKey

- Kind: enum

| Value | Description |
|---|---|
| `IP` |  |

### RegexMatchSet

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>In a GetRegexMatchSet request, `RegexMatchSet` is a complex type that contains the `RegexMatchSetId` and `Name` of a `RegexMatchSet`, and the values that you specified when you updated the `RegexMatchSet`.<br>The values are contained in a `RegexMatchTuple` object, which specify the parts of web requests that you want AWS WAF to inspect and the values that you want AWS WAF to search for. If a `RegexMatchSet` contains more than one `RegexMatchTuple` object, a request needs to match the settings in only one `ByteMatchTuple` to be considered a match.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegexMatchSetId` | string | no | length 1..128; pattern `\S` | The `RegexMatchSetId` for a `RegexMatchSet`. You use `RegexMatchSetId` to get information about a `RegexMatchSet` (see GetRegexMatchSet), update a `RegexMatchSet` (see UpdateRegexMatchSet), insert a `RegexMatchSet` into a `Rule` or delete one from a `Rule` (see UpdateRule), and delete a `RegexMatchSet` from AWS WAF (see DeleteRegexMatchSet).<br>`RegexMatchSetId` is returned by CreateRegexMatchSet and by ListRegexMatchSets. |
| `Name` | string | no | length 1..128; pattern `\S` | A friendly name or description of the RegexMatchSet. You can't change `Name` after you create a `RegexMatchSet`. |
| `RegexMatchTuples` | list<[RegexMatchTuple](shapes-1.md#regexmatchtuple)> | no |  | Contains an array of RegexMatchTuple objects. Each `RegexMatchTuple` object contains:<br>- The part of a web request that you want AWS WAF to inspect, such as a query string or the value of the `User-Agent` header.<br>- The identifier of the pattern (a regular expression) that you want AWS WAF to look for. For more information, see RegexPatternSet.<br>- Whether to perform any conversions on the request, such as converting it to lowercase, before inspecting it for the specified string. |

### RegexMatchSetSummary

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Returned by ListRegexMatchSets. Each `RegexMatchSetSummary` object includes the `Name` and `RegexMatchSetId` for one RegexMatchSet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegexMatchSetId` | string | yes | length 1..128; pattern `\S` | The `RegexMatchSetId` for a `RegexMatchSet`. You use `RegexMatchSetId` to get information about a `RegexMatchSet`, update a `RegexMatchSet`, remove a `RegexMatchSet` from a `Rule`, and delete a `RegexMatchSet` from AWS WAF.<br>`RegexMatchSetId` is returned by CreateRegexMatchSet and by ListRegexMatchSets. |
| `Name` | string | yes | length 1..128; pattern `\S` | A friendly name or description of the RegexMatchSet. You can't change `Name` after you create a `RegexMatchSet`. |

### RegexMatchSetUpdate

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>In an UpdateRegexMatchSet request, `RegexMatchSetUpdate` specifies whether to insert or delete a RegexMatchTuple and includes the settings for the `RegexMatchTuple`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | [ChangeAction](shapes-1.md#changeaction) | yes |  | Specifies whether to insert or delete a RegexMatchTuple. |
| `RegexMatchTuple` | [RegexMatchTuple](shapes-1.md#regexmatchtuple) | yes |  | Information about the part of a web request that you want AWS WAF to inspect and the identifier of the regular expression (regex) pattern that you want AWS WAF to search for. If you specify `DELETE` for the value of `Action`, the `RegexMatchTuple` values must exactly match the values in the `RegexMatchTuple` that you want to delete from the `RegexMatchSet`. |

### RegexMatchTuple

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>The regular expression pattern that you want AWS WAF to search for in web requests, the location in requests that you want AWS WAF to search, and other settings. Each `RegexMatchTuple` object contains:<br>- The part of a web request that you want AWS WAF to inspect, such as a query string or the value of the `User-Agent` header.<br>- The identifier of the pattern (a regular expression) that you want AWS WAF to look for. For more information, see RegexPatternSet.<br>- Whether to perform any conversions on the request, such as converting it to lowercase, before inspecting it for the specified string.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldToMatch` | [FieldToMatch](shapes-1.md#fieldtomatch) | yes |  | Specifies where in a web request to look for the `RegexPatternSet`. |
| `TextTransformation` | [TextTransformation](shapes-1.md#texttransformation) | yes |  | Text transformations eliminate some of the unusual formatting that attackers use in web requests in an effort to bypass AWS WAF. If you specify a transformation, AWS WAF performs the transformation on `RegexPatternSet` before inspecting a request for a match.<br>You can only specify a single type of TextTransformation.<br>CMD_LINE<br>When you're concerned that attackers are injecting an operating system commandline command and using unusual formatting to disguise some or all of the command, use this option to perform the following transformations:<br>- Delete the following characters: \ " ' ^<br>- Delete spaces before the following characters: / (<br>- Replace the following characters with a space: , ;<br>- Replace multiple spaces with one space<br>- Convert uppercase letters (A-Z) to lowercase (a-z)<br>COMPRESS_WHITE_SPACE<br>Use this option to replace the following characters with a space character (decimal 32):<br>- \f, formfeed, decimal 12<br>- \t, tab, decimal 9<br>- \n, newline, decimal 10<br>- \r, carriage return, decimal 13<br>- \v, vertical tab, decimal 11<br>- non-breaking space, decimal 160<br>`COMPRESS_WHITE_SPACE` also replaces multiple spaces with one space.<br>HTML_ENTITY_DECODE<br>Use this option to replace HTML-encoded characters with unencoded characters. `HTML_ENTITY_DECODE` performs the following operations:<br>- Replaces `(ampersand)quot;` with `"`<br>- Replaces `(ampersand)nbsp;` with a non-breaking space, decimal 160<br>- Replaces `(ampersand)lt;` with a "less than" symbol<br>- Replaces `(ampersand)gt;` with `>`<br>- Replaces characters that are represented in hexadecimal format, `(ampersand)#xhhhh;`, with the corresponding characters<br>- Replaces characters that are represented in decimal format, `(ampersand)#nnnn;`, with the corresponding characters<br>LOWERCASE<br>Use this option to convert uppercase letters (A-Z) to lowercase (a-z).<br>URL_DECODE<br>Use this option to decode a URL-encoded value.<br>NONE<br>Specify `NONE` if you don't want to perform any text transformations. |
| `RegexPatternSetId` | string | yes | length 1..128; pattern `\S` | The `RegexPatternSetId` for a `RegexPatternSet`. You use `RegexPatternSetId` to get information about a `RegexPatternSet` (see GetRegexPatternSet), update a `RegexPatternSet` (see UpdateRegexPatternSet), insert a `RegexPatternSet` into a `RegexMatchSet` or delete one from a `RegexMatchSet` (see UpdateRegexMatchSet), and delete an `RegexPatternSet` from AWS WAF (see DeleteRegexPatternSet).<br>`RegexPatternSetId` is returned by CreateRegexPatternSet and by ListRegexPatternSets. |

### RegexPatternSet

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>The `RegexPatternSet` specifies the regular expression (regex) pattern that you want AWS WAF to search for, such as `B[a@]dB[o0]t`. You can then configure AWS WAF to reject those requests.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegexPatternSetId` | string | yes | length 1..128; pattern `\S` | The identifier for the `RegexPatternSet`. You use `RegexPatternSetId` to get information about a `RegexPatternSet`, update a `RegexPatternSet`, remove a `RegexPatternSet` from a `RegexMatchSet`, and delete a `RegexPatternSet` from AWS WAF.<br>`RegexMatchSetId` is returned by CreateRegexPatternSet and by ListRegexPatternSets. |
| `Name` | string | no | length 1..128; pattern `\S` | A friendly name or description of the RegexPatternSet. You can't change `Name` after you create a `RegexPatternSet`. |
| `RegexPatternStrings` | list<string> | yes | length 0..10 | Specifies the regular expression (regex) patterns that you want AWS WAF to search for, such as `B[a@]dB[o0]t`. |

### RegexPatternSetSummary

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Returned by ListRegexPatternSets. Each `RegexPatternSetSummary` object includes the `Name` and `RegexPatternSetId` for one RegexPatternSet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegexPatternSetId` | string | yes | length 1..128; pattern `\S` | The `RegexPatternSetId` for a `RegexPatternSet`. You use `RegexPatternSetId` to get information about a `RegexPatternSet`, update a `RegexPatternSet`, remove a `RegexPatternSet` from a `RegexMatchSet`, and delete a `RegexPatternSet` from AWS WAF.<br>`RegexPatternSetId` is returned by CreateRegexPatternSet and by ListRegexPatternSets. |
| `Name` | string | yes | length 1..128; pattern `\S` | A friendly name or description of the RegexPatternSet. You can't change `Name` after you create a `RegexPatternSet`. |

### RegexPatternSetUpdate

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>In an UpdateRegexPatternSet request, `RegexPatternSetUpdate` specifies whether to insert or delete a `RegexPatternString` and includes the settings for the `RegexPatternString`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | [ChangeAction](shapes-1.md#changeaction) | yes |  | Specifies whether to insert or delete a `RegexPatternString`. |
| `RegexPatternString` | string | yes | length 1..512; pattern `.*` | Specifies the regular expression (regex) pattern that you want AWS WAF to search for, such as `B[a@]dB[o0]t`. |

### ResourceType

- Kind: enum

| Value | Description |
|---|---|
| `APPLICATION_LOAD_BALANCER` |  |
| `API_GATEWAY` |  |

### Rule

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>A combination of ByteMatchSet, IPSet, and/or SqlInjectionMatchSet objects that identify the web requests that you want to allow, block, or count. For example, you might create a `Rule` that includes the following predicates:<br>- An `IPSet` that causes AWS WAF to search for web requests that originate from the IP address `192.0.2.44`<br>- A `ByteMatchSet` that causes AWS WAF to search for web requests for which the value of the `User-Agent` header is `BadBot`.<br>To match the settings in this `Rule`, a request must originate from `192.0.2.44` AND include a `User-Agent` header for which the value is `BadBot`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleId` | string | yes | length 1..128; pattern `\S` | A unique identifier for a `Rule`. You use `RuleId` to get more information about a `Rule` (see GetRule), update a `Rule` (see UpdateRule), insert a `Rule` into a `WebACL` or delete a one from a `WebACL` (see UpdateWebACL), or delete a `Rule` from AWS WAF (see DeleteRule).<br>`RuleId` is returned by CreateRule and by ListRules. |
| `Name` | string | no | length 1..128; pattern `\S` | The friendly name or description for the `Rule`. You can't change the name of a `Rule` after you create it. |
| `MetricName` | string | no | length 1..128; pattern `\S` | A friendly name or description for the metrics for this `Rule`. The name can contain only alphanumeric characters (A-Z, a-z, 0-9), with maximum length 128 and minimum length one. It can't contain whitespace or metric names reserved for AWS WAF, including "All" and "Default_Action." You can't change `MetricName` after you create the `Rule`. |
| `Predicates` | list<[Predicate](shapes-1.md#predicate)> | yes |  | The `Predicates` object contains one `Predicate` element for each ByteMatchSet, IPSet, or SqlInjectionMatchSet object that you want to include in a `Rule`. |

### RuleGroup

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>A collection of predefined rules that you can add to a web ACL.<br>Rule groups are subject to the following limits:<br>- Three rule groups per account. You can request an increase to this limit by contacting customer support.<br>- One rule group per web ACL.<br>- Ten rules per rule group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleGroupId` | string | yes | length 1..128; pattern `\S` | A unique identifier for a `RuleGroup`. You use `RuleGroupId` to get more information about a `RuleGroup` (see GetRuleGroup), update a `RuleGroup` (see UpdateRuleGroup), insert a `RuleGroup` into a `WebACL` or delete a one from a `WebACL` (see UpdateWebACL), or delete a `RuleGroup` from AWS WAF (see DeleteRuleGroup).<br>`RuleGroupId` is returned by CreateRuleGroup and by ListRuleGroups. |
| `Name` | string | no | length 1..128; pattern `\S` | The friendly name or description for the `RuleGroup`. You can't change the name of a `RuleGroup` after you create it. |
| `MetricName` | string | no | length 1..128; pattern `\S` | A friendly name or description for the metrics for this `RuleGroup`. The name can contain only alphanumeric characters (A-Z, a-z, 0-9), with maximum length 128 and minimum length one. It can't contain whitespace or metric names reserved for AWS WAF, including "All" and "Default_Action." You can't change the name of the metric after you create the `RuleGroup`. |

### RuleGroupSummary

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Contains the identifier and the friendly name or description of the `RuleGroup`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleGroupId` | string | yes | length 1..128; pattern `\S` | A unique identifier for a `RuleGroup`. You use `RuleGroupId` to get more information about a `RuleGroup` (see GetRuleGroup), update a `RuleGroup` (see UpdateRuleGroup), insert a `RuleGroup` into a `WebACL` or delete one from a `WebACL` (see UpdateWebACL), or delete a `RuleGroup` from AWS WAF (see DeleteRuleGroup).<br>`RuleGroupId` is returned by CreateRuleGroup and by ListRuleGroups. |
| `Name` | string | yes | length 1..128; pattern `\S` | A friendly name or description of the RuleGroup. You can't change the name of a `RuleGroup` after you create it. |

### RuleGroupUpdate

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Specifies an `ActivatedRule` and indicates whether you want to add it to a `RuleGroup` or delete it from a `RuleGroup`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | [ChangeAction](shapes-1.md#changeaction) | yes |  | Specify `INSERT` to add an `ActivatedRule` to a `RuleGroup`. Use `DELETE` to remove an `ActivatedRule` from a `RuleGroup`. |
| `ActivatedRule` | [ActivatedRule](shapes-1.md#activatedrule) | yes |  | The `ActivatedRule` object specifies a `Rule` that you want to insert or delete, the priority of the `Rule` in the `WebACL`, and the action that you want AWS WAF to take when a web request matches the `Rule` (`ALLOW`, `BLOCK`, or `COUNT`). |

### RuleSummary

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Contains the identifier and the friendly name or description of the `Rule`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleId` | string | yes | length 1..128; pattern `\S` | A unique identifier for a `Rule`. You use `RuleId` to get more information about a `Rule` (see GetRule), update a `Rule` (see UpdateRule), insert a `Rule` into a `WebACL` or delete one from a `WebACL` (see UpdateWebACL), or delete a `Rule` from AWS WAF (see DeleteRule).<br>`RuleId` is returned by CreateRule and by ListRules. |
| `Name` | string | yes | length 1..128; pattern `\S` | A friendly name or description of the Rule. You can't change the name of a `Rule` after you create it. |

### RuleUpdate

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Specifies a `Predicate` (such as an `IPSet`) and indicates whether you want to add it to a `Rule` or delete it from a `Rule`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | [ChangeAction](shapes-1.md#changeaction) | yes |  | Specify `INSERT` to add a `Predicate` to a `Rule`. Use `DELETE` to remove a `Predicate` from a `Rule`. |
| `Predicate` | [Predicate](shapes-1.md#predicate) | yes |  | The ID of the `Predicate` (such as an `IPSet`) that you want to add to a `Rule`. |

### SampledHTTPRequest

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>The response from a GetSampledRequests request includes a `SampledHTTPRequests` complex type that appears as `SampledRequests` in the response syntax. `SampledHTTPRequests` contains one `SampledHTTPRequest` object for each web request that is returned by `GetSampledRequests`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Request` | [HTTPRequest](shapes-1.md#httprequest) | yes |  | A complex type that contains detailed information about the request. |
| `Weight` | long | yes | range 0..; model default `0` | A value that indicates how one result in the response relates proportionally to other results in the response. A result that has a weight of `2` represents roughly twice as many CloudFront web requests as a result that has a weight of `1`. |
| `Timestamp` | timestamp | no |  | The time at which AWS WAF received the request from your AWS resource, in Unix time format (in seconds). |
| `Action` | string | no |  | The action for the `Rule` that the request matched: `ALLOW`, `BLOCK`, or `COUNT`. |
| `RuleWithinRuleGroup` | string | no | length 1..128; pattern `\S` | This value is returned if the `GetSampledRequests` request specifies the ID of a `RuleGroup` rather than the ID of an individual rule. `RuleWithinRuleGroup` is the rule within the specified `RuleGroup` that matched the request listed in the response. |

### SizeConstraint

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Specifies a constraint on the size of a part of the web request. AWS WAF uses the `Size`, `ComparisonOperator`, and `FieldToMatch` to build an expression in the form of "`Size` `ComparisonOperator` size in bytes of `FieldToMatch`". If that expression is true, the `SizeConstraint` is considered to match.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldToMatch` | [FieldToMatch](shapes-1.md#fieldtomatch) | yes |  | Specifies where in a web request to look for the size constraint. |
| `TextTransformation` | [TextTransformation](shapes-1.md#texttransformation) | yes |  | Text transformations eliminate some of the unusual formatting that attackers use in web requests in an effort to bypass AWS WAF. If you specify a transformation, AWS WAF performs the transformation on `FieldToMatch` before inspecting it for a match.<br>You can only specify a single type of TextTransformation.<br>Note that if you choose `BODY` for the value of `Type`, you must choose `NONE` for `TextTransformation` because CloudFront forwards only the first 8192 bytes for inspection.<br>NONE<br>Specify `NONE` if you don't want to perform any text transformations.<br>CMD_LINE<br>When you're concerned that attackers are injecting an operating system command line command and using unusual formatting to disguise some or all of the command, use this option to perform the following transformations:<br>- Delete the following characters: \ " ' ^<br>- Delete spaces before the following characters: / (<br>- Replace the following characters with a space: , ;<br>- Replace multiple spaces with one space<br>- Convert uppercase letters (A-Z) to lowercase (a-z)<br>COMPRESS_WHITE_SPACE<br>Use this option to replace the following characters with a space character (decimal 32):<br>- \f, formfeed, decimal 12<br>- \t, tab, decimal 9<br>- \n, newline, decimal 10<br>- \r, carriage return, decimal 13<br>- \v, vertical tab, decimal 11<br>- non-breaking space, decimal 160<br>`COMPRESS_WHITE_SPACE` also replaces multiple spaces with one space.<br>HTML_ENTITY_DECODE<br>Use this option to replace HTML-encoded characters with unencoded characters. `HTML_ENTITY_DECODE` performs the following operations:<br>- Replaces `(ampersand)quot;` with `"`<br>- Replaces `(ampersand)nbsp;` with a non-breaking space, decimal 160<br>- Replaces `(ampersand)lt;` with a "less than" symbol<br>- Replaces `(ampersand)gt;` with `>`<br>- Replaces characters that are represented in hexadecimal format, `(ampersand)#xhhhh;`, with the corresponding characters<br>- Replaces characters that are represented in decimal format, `(ampersand)#nnnn;`, with the corresponding characters<br>LOWERCASE<br>Use this option to convert uppercase letters (A-Z) to lowercase (a-z).<br>URL_DECODE<br>Use this option to decode a URL-encoded value. |
| `ComparisonOperator` | [ComparisonOperator](shapes-1.md#comparisonoperator) | yes |  | The type of comparison you want AWS WAF to perform. AWS WAF uses this in combination with the provided `Size` and `FieldToMatch` to build an expression in the form of "`Size` `ComparisonOperator` size in bytes of `FieldToMatch`". If that expression is true, the `SizeConstraint` is considered to match.<br>EQ: Used to test if the `Size` is equal to the size of the `FieldToMatch`<br>NE: Used to test if the `Size` is not equal to the size of the `FieldToMatch`<br>LE: Used to test if the `Size` is less than or equal to the size of the `FieldToMatch`<br>LT: Used to test if the `Size` is strictly less than the size of the `FieldToMatch`<br>GE: Used to test if the `Size` is greater than or equal to the size of the `FieldToMatch`<br>GT: Used to test if the `Size` is strictly greater than the size of the `FieldToMatch` |
| `Size` | long | yes | range 0..21474836480; model default `0` | The size in bytes that you want AWS WAF to compare against the size of the specified `FieldToMatch`. AWS WAF uses this in combination with `ComparisonOperator` and `FieldToMatch` to build an expression in the form of "`Size` `ComparisonOperator` size in bytes of `FieldToMatch`". If that expression is true, the `SizeConstraint` is considered to match.<br>Valid values for size are 0 - 21474836480 bytes (0 - 20 GB).<br>If you specify `URI` for the value of `Type`, the / in the URI counts as one character. For example, the URI `/logo.jpg` is nine characters long. |

### SizeConstraintSet

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>A complex type that contains `SizeConstraint` objects, which specify the parts of web requests that you want AWS WAF to inspect the size of. If a `SizeConstraintSet` contains more than one `SizeConstraint` object, a request only needs to match one constraint to be considered a match.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SizeConstraintSetId` | string | yes | length 1..128; pattern `\S` | A unique identifier for a `SizeConstraintSet`. You use `SizeConstraintSetId` to get information about a `SizeConstraintSet` (see GetSizeConstraintSet), update a `SizeConstraintSet` (see UpdateSizeConstraintSet), insert a `SizeConstraintSet` into a `Rule` or delete one from a `Rule` (see UpdateRule), and delete a `SizeConstraintSet` from AWS WAF (see DeleteSizeConstraintSet).<br>`SizeConstraintSetId` is returned by CreateSizeConstraintSet and by ListSizeConstraintSets. |
| `Name` | string | no | length 1..128; pattern `\S` | The name, if any, of the `SizeConstraintSet`. |
| `SizeConstraints` | list<[SizeConstraint](shapes-1.md#sizeconstraint)> | yes |  | Specifies the parts of web requests that you want to inspect the size of. |

### SizeConstraintSetSummary

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>The `Id` and `Name` of a `SizeConstraintSet`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SizeConstraintSetId` | string | yes | length 1..128; pattern `\S` | A unique identifier for a `SizeConstraintSet`. You use `SizeConstraintSetId` to get information about a `SizeConstraintSet` (see GetSizeConstraintSet), update a `SizeConstraintSet` (see UpdateSizeConstraintSet), insert a `SizeConstraintSet` into a `Rule` or delete one from a `Rule` (see UpdateRule), and delete a `SizeConstraintSet` from AWS WAF (see DeleteSizeConstraintSet).<br>`SizeConstraintSetId` is returned by CreateSizeConstraintSet and by ListSizeConstraintSets. |
| `Name` | string | yes | length 1..128; pattern `\S` | The name of the `SizeConstraintSet`, if any. |

### SizeConstraintSetUpdate

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Specifies the part of a web request that you want to inspect the size of and indicates whether you want to add the specification to a SizeConstraintSet or delete it from a `SizeConstraintSet`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | [ChangeAction](shapes-1.md#changeaction) | yes |  | Specify `INSERT` to add a SizeConstraintSetUpdate to a SizeConstraintSet. Use `DELETE` to remove a `SizeConstraintSetUpdate` from a `SizeConstraintSet`. |
| `SizeConstraint` | [SizeConstraint](shapes-1.md#sizeconstraint) | yes |  | Specifies a constraint on the size of a part of the web request. AWS WAF uses the `Size`, `ComparisonOperator`, and `FieldToMatch` to build an expression in the form of "`Size` `ComparisonOperator` size in bytes of `FieldToMatch`". If that expression is true, the `SizeConstraint` is considered to match. |

### SqlInjectionMatchSet

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>A complex type that contains `SqlInjectionMatchTuple` objects, which specify the parts of web requests that you want AWS WAF to inspect for snippets of malicious SQL code and, if you want AWS WAF to inspect a header, the name of the header. If a `SqlInjectionMatchSet` contains more than one `SqlInjectionMatchTuple` object, a request needs to include snippets of SQL code in only one of the specified parts of the request to be considered a match.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SqlInjectionMatchSetId` | string | yes | length 1..128; pattern `\S` | A unique identifier for a `SqlInjectionMatchSet`. You use `SqlInjectionMatchSetId` to get information about a `SqlInjectionMatchSet` (see GetSqlInjectionMatchSet), update a `SqlInjectionMatchSet` (see UpdateSqlInjectionMatchSet), insert a `SqlInjectionMatchSet` into a `Rule` or delete one from a `Rule` (see UpdateRule), and delete a `SqlInjectionMatchSet` from AWS WAF (see DeleteSqlInjectionMatchSet).<br>`SqlInjectionMatchSetId` is returned by CreateSqlInjectionMatchSet and by ListSqlInjectionMatchSets. |
| `Name` | string | no | length 1..128; pattern `\S` | The name, if any, of the `SqlInjectionMatchSet`. |
| `SqlInjectionMatchTuples` | list<[SqlInjectionMatchTuple](shapes-1.md#sqlinjectionmatchtuple)> | yes |  | Specifies the parts of web requests that you want to inspect for snippets of malicious SQL code. |

### SqlInjectionMatchSetSummary

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>The `Id` and `Name` of a `SqlInjectionMatchSet`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SqlInjectionMatchSetId` | string | yes | length 1..128; pattern `\S` | A unique identifier for a `SqlInjectionMatchSet`. You use `SqlInjectionMatchSetId` to get information about a `SqlInjectionMatchSet` (see GetSqlInjectionMatchSet), update a `SqlInjectionMatchSet` (see UpdateSqlInjectionMatchSet), insert a `SqlInjectionMatchSet` into a `Rule` or delete one from a `Rule` (see UpdateRule), and delete a `SqlInjectionMatchSet` from AWS WAF (see DeleteSqlInjectionMatchSet).<br>`SqlInjectionMatchSetId` is returned by CreateSqlInjectionMatchSet and by ListSqlInjectionMatchSets. |
| `Name` | string | yes | length 1..128; pattern `\S` | The name of the `SqlInjectionMatchSet`, if any, specified by `Id`. |

### SqlInjectionMatchSetUpdate

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Specifies the part of a web request that you want to inspect for snippets of malicious SQL code and indicates whether you want to add the specification to a SqlInjectionMatchSet or delete it from a `SqlInjectionMatchSet`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | [ChangeAction](shapes-1.md#changeaction) | yes |  | Specify `INSERT` to add a SqlInjectionMatchSetUpdate to a SqlInjectionMatchSet. Use `DELETE` to remove a `SqlInjectionMatchSetUpdate` from a `SqlInjectionMatchSet`. |
| `SqlInjectionMatchTuple` | [SqlInjectionMatchTuple](shapes-1.md#sqlinjectionmatchtuple) | yes |  | Specifies the part of a web request that you want AWS WAF to inspect for snippets of malicious SQL code and, if you want AWS WAF to inspect a header, the name of the header. |

### SqlInjectionMatchTuple

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Specifies the part of a web request that you want AWS WAF to inspect for snippets of malicious SQL code and, if you want AWS WAF to inspect a header, the name of the header.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldToMatch` | [FieldToMatch](shapes-1.md#fieldtomatch) | yes |  | Specifies where in a web request to look for snippets of malicious SQL code. |
| `TextTransformation` | [TextTransformation](shapes-1.md#texttransformation) | yes |  | Text transformations eliminate some of the unusual formatting that attackers use in web requests in an effort to bypass AWS WAF. If you specify a transformation, AWS WAF performs the transformation on `FieldToMatch` before inspecting it for a match.<br>You can only specify a single type of TextTransformation.<br>CMD_LINE<br>When you're concerned that attackers are injecting an operating system command line command and using unusual formatting to disguise some or all of the command, use this option to perform the following transformations:<br>- Delete the following characters: \ " ' ^<br>- Delete spaces before the following characters: / (<br>- Replace the following characters with a space: , ;<br>- Replace multiple spaces with one space<br>- Convert uppercase letters (A-Z) to lowercase (a-z)<br>COMPRESS_WHITE_SPACE<br>Use this option to replace the following characters with a space character (decimal 32):<br>- \f, formfeed, decimal 12<br>- \t, tab, decimal 9<br>- \n, newline, decimal 10<br>- \r, carriage return, decimal 13<br>- \v, vertical tab, decimal 11<br>- non-breaking space, decimal 160<br>`COMPRESS_WHITE_SPACE` also replaces multiple spaces with one space.<br>HTML_ENTITY_DECODE<br>Use this option to replace HTML-encoded characters with unencoded characters. `HTML_ENTITY_DECODE` performs the following operations:<br>- Replaces `(ampersand)quot;` with `"`<br>- Replaces `(ampersand)nbsp;` with a non-breaking space, decimal 160<br>- Replaces `(ampersand)lt;` with a "less than" symbol<br>- Replaces `(ampersand)gt;` with `>`<br>- Replaces characters that are represented in hexadecimal format, `(ampersand)#xhhhh;`, with the corresponding characters<br>- Replaces characters that are represented in decimal format, `(ampersand)#nnnn;`, with the corresponding characters<br>LOWERCASE<br>Use this option to convert uppercase letters (A-Z) to lowercase (a-z).<br>URL_DECODE<br>Use this option to decode a URL-encoded value.<br>NONE<br>Specify `NONE` if you don't want to perform any text transformations. |

### SubscribedRuleGroupSummary

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>A summary of the rule groups you are subscribed to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleGroupId` | string | yes | length 1..128; pattern `\S` | A unique identifier for a `RuleGroup`. |
| `Name` | string | yes | length 1..128; pattern `\S` | A friendly name or description of the `RuleGroup`. You can't change the name of a `RuleGroup` after you create it. |
| `MetricName` | string | yes | length 1..128; pattern `\S` | A friendly name or description for the metrics for this `RuleGroup`. The name can contain only alphanumeric characters (A-Z, a-z, 0-9), with maximum length 128 and minimum length one. It can't contain whitespace or metric names reserved for AWS WAF, including "All" and "Default_Action." You can't change the name of the metric after you create the `RuleGroup`. |

### Tag

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>A tag associated with an AWS resource. Tags are key:value pairs that you can use to categorize and manage your resources, for purposes like billing. For example, you might set the tag key to "customer" and the value to the customer name or ID. You can specify one or more tags to add to each AWS resource, up to 50 tags for a resource.<br>Tagging is only available through the API, SDKs, and CLI. You can't manage or view tags through the AWS WAF Classic console. You can tag the AWS resources that you manage through AWS WAF Classic: web ACLs, rule groups, and rules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `\S` |  |
| `Value` | string | yes | length 0..256; pattern `.*` |  |

### TagInfoForResource

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Information for a tag associated with an AWS resource. Tags are key:value pairs that you can use to categorize and manage your resources, for purposes like billing. For example, you might set the tag key to "customer" and the value to the customer name or ID. You can specify one or more tags to add to each AWS resource, up to 50 tags for a resource.<br>Tagging is only available through the API, SDKs, and CLI. You can't manage or view tags through the AWS WAF Classic console. You can tag the AWS resources that you manage through AWS WAF Classic: web ACLs, rule groups, and rules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | no | length 1..1224; pattern `\S` |  |
| `TagList` | list<[Tag](shapes-1.md#tag)> | no | length 1.. |  |

### TextTransformation

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `COMPRESS_WHITE_SPACE` |  |
| `HTML_ENTITY_DECODE` |  |
| `LOWERCASE` |  |
| `CMD_LINE` |  |
| `URL_DECODE` |  |

### TimeWindow

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>In a GetSampledRequests request, the `StartTime` and `EndTime` objects specify the time range for which you want AWS WAF to return a sample of web requests.<br>You must specify the times in Coordinated Universal Time (UTC) format. UTC format includes the special designator, `Z`. For example, `"2016-09-27T14:50Z"`.<br>In a GetSampledRequests response, the `StartTime` and `EndTime` objects specify the time range for which AWS WAF actually returned a sample of web requests. AWS WAF gets the specified number of requests from among the first 5,000 requests that your AWS resource receives during the specified time period. If your resource receives more than 5,000 requests during that period, AWS WAF stops sampling after the 5,000th request. In that case, `EndTime` is the time that AWS WAF received the 5,000th request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartTime` | timestamp | yes |  | The beginning of the time range from which you want `GetSampledRequests` to return a sample of the requests that your AWS resource received. You must specify the date and time in Coordinated Universal Time (UTC) format. UTC format includes the special designator, `Z`. For example, `"2016-09-27T14:50Z"`. You can specify any time range in the previous three hours. |
| `EndTime` | timestamp | yes |  | The end of the time range from which you want `GetSampledRequests` to return a sample of the requests that your AWS resource received. You must specify the date and time in Coordinated Universal Time (UTC) format. UTC format includes the special designator, `Z`. For example, `"2016-09-27T14:50Z"`. You can specify any time range in the previous three hours. |

### WAFBadRequestException

- Kind: structure (error, client)
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### WAFDisallowedNameException

- Kind: structure (error, client)
- The name specified is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### WAFEntityMigrationException

- Kind: structure (error, client)
- The operation failed due to a problem with the migration. The failure cause is provided in the exception, in the `MigrationErrorType`:<br>- `ENTITY_NOT_SUPPORTED` - The web ACL has an unsupported entity but the `IgnoreUnsupportedType` is not set to true.<br>- `ENTITY_NOT_FOUND` - The web ACL doesn't exist.<br>- `S3_BUCKET_NO_PERMISSION` - You don't have permission to perform the `PutObject` action to the specified Amazon S3 bucket.<br>- `S3_BUCKET_NOT_ACCESSIBLE` - The bucket policy doesn't allow AWS WAF to perform the `PutObject` action in the bucket.<br>- `S3_BUCKET_NOT_FOUND` - The S3 bucket doesn't exist.<br>- `S3_BUCKET_INVALID_REGION` - The S3 bucket is not in the same Region as the web ACL.<br>- `S3_INTERNAL_ERROR` - AWS WAF failed to create the template in the S3 bucket for another reason.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `MigrationErrorType` | [MigrationErrorType](shapes-1.md#migrationerrortype) | no |  |  |
| `MigrationErrorReason` | string | no |  |  |

### WAFInternalErrorException

- Kind: structure (error, server)
- The operation failed because of a system problem, even though the request was valid. Retry your request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### WAFInvalidAccountException

- Kind: structure (error, client)
- The operation failed because you tried to create, update, or delete an object by using an invalid account identifier.

(no members)

### WAFInvalidOperationException

- Kind: structure (error, client)
- The operation failed because there was nothing to do. For example:<br>- You tried to remove a `Rule` from a `WebACL`, but the `Rule` isn't in the specified `WebACL`.<br>- You tried to remove an IP address from an `IPSet`, but the IP address isn't in the specified `IPSet`.<br>- You tried to remove a `ByteMatchTuple` from a `ByteMatchSet`, but the `ByteMatchTuple` isn't in the specified `WebACL`.<br>- You tried to add a `Rule` to a `WebACL`, but the `Rule` already exists in the specified `WebACL`.<br>- You tried to add a `ByteMatchTuple` to a `ByteMatchSet`, but the `ByteMatchTuple` already exists in the specified `WebACL`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### WAFInvalidParameterException

- Kind: structure (error, client)
- The operation failed because AWS WAF didn't recognize a parameter in the request. For example:<br>- You specified an invalid parameter name.<br>- You specified an invalid value.<br>- You tried to update an object (`ByteMatchSet`, `IPSet`, `Rule`, or `WebACL`) using an action other than `INSERT` or `DELETE`.<br>- You tried to create a `WebACL` with a `DefaultAction` `Type` other than `ALLOW`, `BLOCK`, or `COUNT`.<br>- You tried to create a `RateBasedRule` with a `RateKey` value other than `IP`.<br>- You tried to update a `WebACL` with a `WafAction` `Type` other than `ALLOW`, `BLOCK`, or `COUNT`.<br>- You tried to update a `ByteMatchSet` with a `FieldToMatch` `Type` other than HEADER, METHOD, QUERY_STRING, URI, or BODY.<br>- You tried to update a `ByteMatchSet` with a `Field` of `HEADER` but no value for `Data`.<br>- Your request references an ARN that is malformed, or corresponds to a resource with which a web ACL cannot be associated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `field` | [ParameterExceptionField](shapes-1.md#parameterexceptionfield) | no |  |  |
| `parameter` | string | no | length 1.. |  |
| `reason` | [ParameterExceptionReason](shapes-1.md#parameterexceptionreason) | no |  |  |

### WAFInvalidPermissionPolicyException

- Kind: structure (error, client)
- The operation failed because the specified policy is not in the proper format.<br>The policy is subject to the following restrictions:<br>- You can attach only one policy with each `PutPermissionPolicy` request.<br>- The policy must include an `Effect`, `Action` and `Principal`.<br>- `Effect` must specify `Allow`.<br>- The `Action` in the policy must be `waf:UpdateWebACL`, `waf-regional:UpdateWebACL`, `waf:GetRuleGroup` and `waf-regional:GetRuleGroup` . Any extra or wildcard actions in the policy will be rejected.<br>- The policy cannot include a `Resource` parameter.<br>- The ARN in the request must be a valid WAF RuleGroup ARN and the RuleGroup must exist in the same region.<br>- The user making the request must be the owner of the RuleGroup.<br>- Your policy must be composed using IAM Policy version 2012-10-17.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### WAFInvalidRegexPatternException

- Kind: structure (error, client)
- The regular expression (regex) you specified in `RegexPatternString` is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### WAFLimitsExceededException

- Kind: structure (error, client)
- The operation exceeds a resource limit, for example, the maximum number of `WebACL` objects that you can create for an AWS account. For more information, see [Limits](https://docs.aws.amazon.com/waf/latest/developerguide/limits.html) in the AWS WAF Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### WAFNonEmptyEntityException

- Kind: structure (error, client)
- The operation failed because you tried to delete an object that isn't empty. For example:<br>- You tried to delete a `WebACL` that still contains one or more `Rule` objects.<br>- You tried to delete a `Rule` that still contains one or more `ByteMatchSet` objects or other predicates.<br>- You tried to delete a `ByteMatchSet` that contains one or more `ByteMatchTuple` objects.<br>- You tried to delete an `IPSet` that references one or more IP addresses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### WAFNonexistentContainerException

- Kind: structure (error, client)
- The operation failed because you tried to add an object to or delete an object from another object that doesn't exist. For example:<br>- You tried to add a `Rule` to or delete a `Rule` from a `WebACL` that doesn't exist.<br>- You tried to add a `ByteMatchSet` to or delete a `ByteMatchSet` from a `Rule` that doesn't exist.<br>- You tried to add an IP address to or delete an IP address from an `IPSet` that doesn't exist.<br>- You tried to add a `ByteMatchTuple` to or delete a `ByteMatchTuple` from a `ByteMatchSet` that doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### WAFNonexistentItemException

- Kind: structure (error, client)
- The operation failed because the referenced object doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### WAFReferencedItemException

- Kind: structure (error, client)
- The operation failed because you tried to delete an object that is still in use. For example:<br>- You tried to delete a `ByteMatchSet` that is still referenced by a `Rule`.<br>- You tried to delete a `Rule` that is still referenced by a `WebACL`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### WAFServiceLinkedRoleErrorException

- Kind: structure (error, client)
- AWS WAF is not able to access the service linked role. This can be caused by a previous `PutLoggingConfiguration` request, which can lock the service linked role for about 20 seconds. Please try your request again. The service linked role can also be locked by a previous `DeleteServiceLinkedRole` request, which can lock the role for 15 minutes or more. If you recently made a `DeleteServiceLinkedRole`, wait at least 15 minutes and try the request again. If you receive this same exception again, you will have to wait additional time until the role is unlocked.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### WAFStaleDataException

- Kind: structure (error, client)
- The operation failed because you tried to create, update, or delete an object by using a change token that has already been used.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### WAFSubscriptionNotFoundException

- Kind: structure (error, client)
- The specified subscription does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### WAFTagOperationException

- Kind: structure (error, client)
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### WAFTagOperationInternalErrorException

- Kind: structure (error, server)
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### WAFUnavailableEntityException

- Kind: structure (error, client)
- The operation failed because the entity referenced is temporarily unavailable. Retry your request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### WafAction

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>For the action that is associated with a rule in a `WebACL`, specifies the action that you want AWS WAF to perform when a web request matches all of the conditions in a rule. For the default action in a `WebACL`, specifies the action that you want AWS WAF to take when a web request doesn't match all of the conditions in any of the rules in a `WebACL`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [WafActionType](shapes-1.md#wafactiontype) | yes |  | Specifies how you want AWS WAF to respond to requests that match the settings in a `Rule`. Valid settings include the following:<br>- `ALLOW`: AWS WAF allows requests<br>- `BLOCK`: AWS WAF blocks requests<br>- `COUNT`: AWS WAF increments a counter of the requests that match all of the conditions in the rule. AWS WAF then continues to inspect the web request based on the remaining rules in the web ACL. You can't specify `COUNT` for the default action for a `WebACL`. |

### WafActionType

- Kind: enum

| Value | Description |
|---|---|
| `BLOCK` |  |
| `ALLOW` |  |
| `COUNT` |  |

### WafOverrideAction

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>The action to take if any rule within the `RuleGroup` matches a request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [WafOverrideActionType](shapes-1.md#wafoverrideactiontype) | yes |  | `COUNT` overrides the action specified by the individual rule within a `RuleGroup` . If set to `NONE`, the rule's action will take place. |

### WafOverrideActionType

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `COUNT` |  |

### WafRuleType

- Kind: enum

| Value | Description |
|---|---|
| `REGULAR` |  |
| `RATE_BASED` |  |
| `GROUP` |  |

### WebACL

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Contains the `Rules` that identify the requests that you want to allow, block, or count. In a `WebACL`, you also specify a default action (`ALLOW` or `BLOCK`), and the action for each `Rule` that you add to a `WebACL`, for example, block requests from specified IP addresses or block requests from specified referrers. You also associate the `WebACL` with a CloudFront distribution to identify the requests that you want AWS WAF to filter. If you add more than one `Rule` to a `WebACL`, a request needs to match only one of the specifications to be allowed, blocked, or counted. For more information, see UpdateWebACL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WebACLId` | string | yes | length 1..128; pattern `\S` | A unique identifier for a `WebACL`. You use `WebACLId` to get information about a `WebACL` (see GetWebACL), update a `WebACL` (see UpdateWebACL), and delete a `WebACL` from AWS WAF (see DeleteWebACL).<br>`WebACLId` is returned by CreateWebACL and by ListWebACLs. |
| `Name` | string | no | length 1..128; pattern `\S` | A friendly name or description of the `WebACL`. You can't change the name of a `WebACL` after you create it. |
| `MetricName` | string | no | length 1..128; pattern `\S` | A friendly name or description for the metrics for this `WebACL`. The name can contain only alphanumeric characters (A-Z, a-z, 0-9), with maximum length 128 and minimum length one. It can't contain whitespace or metric names reserved for AWS WAF, including "All" and "Default_Action." You can't change `MetricName` after you create the `WebACL`. |
| `DefaultAction` | [WafAction](shapes-1.md#wafaction) | yes |  | The action to perform if none of the `Rules` contained in the `WebACL` match. The action is specified by the WafAction object. |
| `Rules` | list<[ActivatedRule](shapes-1.md#activatedrule)> | yes |  | An array that contains the action for each `Rule` in a `WebACL`, the priority of the `Rule`, and the ID of the `Rule`. |
| `WebACLArn` | string | no | length 1..1224; pattern `\S` | Tha Amazon Resource Name (ARN) of the web ACL. |

### WebACLSummary

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Contains the identifier and the name or description of the WebACL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WebACLId` | string | yes | length 1..128; pattern `\S` | A unique identifier for a `WebACL`. You use `WebACLId` to get information about a `WebACL` (see GetWebACL), update a `WebACL` (see UpdateWebACL), and delete a `WebACL` from AWS WAF (see DeleteWebACL).<br>`WebACLId` is returned by CreateWebACL and by ListWebACLs. |
| `Name` | string | yes | length 1..128; pattern `\S` | A friendly name or description of the WebACL. You can't change the name of a `WebACL` after you create it. |

### WebACLUpdate

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Specifies whether to insert a `Rule` into or delete a `Rule` from a `WebACL`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | [ChangeAction](shapes-1.md#changeaction) | yes |  | Specifies whether to insert a `Rule` into or delete a `Rule` from a `WebACL`. |
| `ActivatedRule` | [ActivatedRule](shapes-1.md#activatedrule) | yes |  | The `ActivatedRule` object in an UpdateWebACL request specifies a `Rule` that you want to insert or delete, the priority of the `Rule` in the `WebACL`, and the action that you want AWS WAF to take when a web request matches the `Rule` (`ALLOW`, `BLOCK`, or `COUNT`). |

### XssMatchSet

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>A complex type that contains `XssMatchTuple` objects, which specify the parts of web requests that you want AWS WAF to inspect for cross-site scripting attacks and, if you want AWS WAF to inspect a header, the name of the header. If a `XssMatchSet` contains more than one `XssMatchTuple` object, a request needs to include cross-site scripting attacks in only one of the specified parts of the request to be considered a match.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `XssMatchSetId` | string | yes | length 1..128; pattern `\S` | A unique identifier for an `XssMatchSet`. You use `XssMatchSetId` to get information about an `XssMatchSet` (see GetXssMatchSet), update an `XssMatchSet` (see UpdateXssMatchSet), insert an `XssMatchSet` into a `Rule` or delete one from a `Rule` (see UpdateRule), and delete an `XssMatchSet` from AWS WAF (see DeleteXssMatchSet).<br>`XssMatchSetId` is returned by CreateXssMatchSet and by ListXssMatchSets. |
| `Name` | string | no | length 1..128; pattern `\S` | The name, if any, of the `XssMatchSet`. |
| `XssMatchTuples` | list<[XssMatchTuple](shapes-1.md#xssmatchtuple)> | yes |  | Specifies the parts of web requests that you want to inspect for cross-site scripting attacks. |

### XssMatchSetSummary

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>The `Id` and `Name` of an `XssMatchSet`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `XssMatchSetId` | string | yes | length 1..128; pattern `\S` | A unique identifier for an `XssMatchSet`. You use `XssMatchSetId` to get information about a `XssMatchSet` (see GetXssMatchSet), update an `XssMatchSet` (see UpdateXssMatchSet), insert an `XssMatchSet` into a `Rule` or delete one from a `Rule` (see UpdateRule), and delete an `XssMatchSet` from AWS WAF (see DeleteXssMatchSet).<br>`XssMatchSetId` is returned by CreateXssMatchSet and by ListXssMatchSets. |
| `Name` | string | yes | length 1..128; pattern `\S` | The name of the `XssMatchSet`, if any, specified by `Id`. |

### XssMatchSetUpdate

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Specifies the part of a web request that you want to inspect for cross-site scripting attacks and indicates whether you want to add the specification to an XssMatchSet or delete it from an `XssMatchSet`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | [ChangeAction](shapes-1.md#changeaction) | yes |  | Specify `INSERT` to add an XssMatchSetUpdate to an XssMatchSet. Use `DELETE` to remove an `XssMatchSetUpdate` from an `XssMatchSet`. |
| `XssMatchTuple` | [XssMatchTuple](shapes-1.md#xssmatchtuple) | yes |  | Specifies the part of a web request that you want AWS WAF to inspect for cross-site scripting attacks and, if you want AWS WAF to inspect a header, the name of the header. |

### XssMatchTuple

- Kind: structure
- Note:<br>This is AWS WAF Classic documentation. For more information, see [AWS WAF Classic](https://docs.aws.amazon.com/waf/latest/developerguide/classic-waf-chapter.html) in the developer guide.<br>For the latest version of AWS WAF, use the AWS WAFV2 API and see the [AWS WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html). With the latest version, AWS WAF has a single set of endpoints for regional and global use.<br>Specifies the part of a web request that you want AWS WAF to inspect for cross-site scripting attacks and, if you want AWS WAF to inspect a header, the name of the header.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldToMatch` | [FieldToMatch](shapes-1.md#fieldtomatch) | yes |  | Specifies where in a web request to look for cross-site scripting attacks. |
| `TextTransformation` | [TextTransformation](shapes-1.md#texttransformation) | yes |  | Text transformations eliminate some of the unusual formatting that attackers use in web requests in an effort to bypass AWS WAF. If you specify a transformation, AWS WAF performs the transformation on `FieldToMatch` before inspecting it for a match.<br>You can only specify a single type of TextTransformation.<br>CMD_LINE<br>When you're concerned that attackers are injecting an operating system command line command and using unusual formatting to disguise some or all of the command, use this option to perform the following transformations:<br>- Delete the following characters: \ " ' ^<br>- Delete spaces before the following characters: / (<br>- Replace the following characters with a space: , ;<br>- Replace multiple spaces with one space<br>- Convert uppercase letters (A-Z) to lowercase (a-z)<br>COMPRESS_WHITE_SPACE<br>Use this option to replace the following characters with a space character (decimal 32):<br>- \f, formfeed, decimal 12<br>- \t, tab, decimal 9<br>- \n, newline, decimal 10<br>- \r, carriage return, decimal 13<br>- \v, vertical tab, decimal 11<br>- non-breaking space, decimal 160<br>`COMPRESS_WHITE_SPACE` also replaces multiple spaces with one space.<br>HTML_ENTITY_DECODE<br>Use this option to replace HTML-encoded characters with unencoded characters. `HTML_ENTITY_DECODE` performs the following operations:<br>- Replaces `(ampersand)quot;` with `"`<br>- Replaces `(ampersand)nbsp;` with a non-breaking space, decimal 160<br>- Replaces `(ampersand)lt;` with a "less than" symbol<br>- Replaces `(ampersand)gt;` with `>`<br>- Replaces characters that are represented in hexadecimal format, `(ampersand)#xhhhh;`, with the corresponding characters<br>- Replaces characters that are represented in decimal format, `(ampersand)#nnnn;`, with the corresponding characters<br>LOWERCASE<br>Use this option to convert uppercase letters (A-Z) to lowercase (a-z).<br>URL_DECODE<br>Use this option to decode a URL-encoded value.<br>NONE<br>Specify `NONE` if you don't want to perform any text transformations. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/waf-regional/service/2016-11-28/waf-regional-2016-11-28.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
