---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/wafv2/service/2019-07-29/wafv2-2019-07-29.json
---

# AWS WAFV2 data types (wafv2) (part 2/3)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `wafv2`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/wafv2/service/2019-07-29/wafv2-2019-07-29.json#L12078-L12084 (shape `NoneAction`, lines 12078-12084 of the model file, verbatim):

```json
    "com.amazonaws.wafv2#NoneAction": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>Specifies that WAF should do nothing. This is used for the\n            <code>OverrideAction</code> setting on a <a>Rule</a> when the rule uses a\n         rule group reference statement. </p>\n         <p>This is used in the context of other settings, for example to specify values for <a>RuleAction</a> and web ACL <a>DefaultAction</a>. </p>\n         <p>JSON specification: <code>\"None\": {}</code>\n         </p>"
      }
    },
```

## Options / Props

### AWSManagedRulesACFPRuleSet

- Kind: structure
- Details for your use of the account creation fraud prevention managed rule group, `AWSManagedRulesACFPRuleSet`. This configuration is used in `ManagedRuleGroupConfig`.<br>For additional information about this and the other intelligent threat mitigation rule groups, see [Intelligent threat mitigation in WAF](https://docs.aws.amazon.com/waf/latest/developerguide/waf-managed-protections) and [Amazon Web Services Managed Rules rule groups list](https://docs.aws.amazon.com/waf/latest/developerguide/aws-managed-rule-groups-list) in the WAF Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationPath` | string | yes | length 1..256; pattern `\S` | The path of the account creation endpoint for your application. This is the page on your website that accepts the completed registration form for a new user. This page must accept `POST` requests.<br>For example, for the URL `https://example.com/web/newaccount`, you would provide the path `/web/newaccount`. Account creation page paths that start with the path that you provide are considered a match. For example `/web/newaccount` matches the account creation paths `/web/newaccount`, `/web/newaccount/`, `/web/newaccountPage`, and `/web/newaccount/thisPage`, but doesn't match the path `/home/web/newaccount` or `/website/newaccount`. |
| `RegistrationPagePath` | string | yes | length 1..256; pattern `\S` | The path of the account registration endpoint for your application. This is the page on your website that presents the registration form to new users.<br>Note:<br>This page must accept `GET` text/html requests.<br>For example, for the URL `https://example.com/web/registration`, you would provide the path `/web/registration`. Registration page paths that start with the path that you provide are considered a match. For example `/web/registration` matches the registration paths `/web/registration`, `/web/registration/`, `/web/registrationPage`, and `/web/registration/thisPage`, but doesn't match the path `/home/web/registration` or `/website/registration`. |
| `RequestInspection` | [RequestInspectionACFP](shapes-2.md#requestinspectionacfp) | yes |  | The criteria for inspecting account creation requests, used by the ACFP rule group to validate and track account creation attempts. |
| `ResponseInspection` | [ResponseInspection](shapes-2.md#responseinspection) | no |  | The criteria for inspecting responses to account creation requests, used by the ACFP rule group to track account creation success rates.<br>Note:<br>Response inspection is available only in web ACLs that protect Amazon CloudFront distributions.<br>The ACFP rule group evaluates the responses that your protected resources send back to client account creation attempts, keeping count of successful and failed attempts from each IP address and client session. Using this information, the rule group labels and mitigates requests from client sessions and IP addresses that have had too many successful account creation attempts in a short amount of time. |
| `EnableRegexInPath` | boolean | no | model default `false` | Allow the use of regular expressions in the registration page path and the account creation path. |

### AWSManagedRulesATPRuleSet

- Kind: structure
- Details for your use of the account takeover prevention managed rule group, `AWSManagedRulesATPRuleSet`. This configuration is used in `ManagedRuleGroupConfig`.<br>For additional information about this and the other intelligent threat mitigation rule groups, see [Intelligent threat mitigation in WAF](https://docs.aws.amazon.com/waf/latest/developerguide/waf-managed-protections) and [Amazon Web Services Managed Rules rule groups list](https://docs.aws.amazon.com/waf/latest/developerguide/aws-managed-rule-groups-list) in the WAF Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoginPath` | string | yes |  | The path of the login endpoint for your application. For example, for the URL `https://example.com/web/login`, you would provide the path `/web/login`. Login paths that start with the path that you provide are considered a match. For example `/web/login` matches the login paths `/web/login`, `/web/login/`, `/web/loginPage`, and `/web/login/thisPage`, but doesn't match the login path `/home/web/login` or `/website/login`.<br>The rule group inspects only HTTP `POST` requests to your specified login endpoint. |
| `RequestInspection` | [RequestInspection](shapes-2.md#requestinspection) | no |  | The criteria for inspecting login requests, used by the ATP rule group to validate credentials usage. |
| `ResponseInspection` | [ResponseInspection](shapes-2.md#responseinspection) | no |  | The criteria for inspecting responses to login requests, used by the ATP rule group to track login failure rates.<br>Note:<br>Response inspection is available only in web ACLs that protect Amazon CloudFront distributions.<br>The ATP rule group evaluates the responses that your protected resources send back to client login attempts, keeping count of successful and failed attempts for each IP address and client session. Using this information, the rule group labels and mitigates requests from client sessions and IP addresses that have had too many failed login attempts in a short amount of time. |
| `EnableRegexInPath` | boolean | no | model default `false` | Allow the use of regular expressions in the login page path. |

### AWSManagedRulesAntiDDoSRuleSet

- Kind: structure
- Configures the use of the anti-DDoS managed rule group, `AWSManagedRulesAntiDDoSRuleSet`. This configuration is used in `ManagedRuleGroupConfig`.<br>The configuration that you provide here determines whether and how the rules in the rule group are used.<br>For additional information about this and the other intelligent threat mitigation rule groups, see [Intelligent threat mitigation in WAF](https://docs.aws.amazon.com/waf/latest/developerguide/waf-managed-protections) and [Amazon Web Services Managed Rules rule groups list](https://docs.aws.amazon.com/waf/latest/developerguide/aws-managed-rule-groups-list) in the WAF Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientSideActionConfig` | [ClientSideActionConfig](shapes-2.md#clientsideactionconfig) | yes |  | Configures the request handling that's applied by the managed rule group rules `ChallengeAllDuringEvent` and `ChallengeDDoSRequests` during a distributed denial of service (DDoS) attack. |
| `SensitivityToBlock` | [SensitivityToAct](shapes-2.md#sensitivitytoact) | no |  | The sensitivity that the rule group rule `DDoSRequests` uses when matching against the DDoS suspicion labeling on a request. The managed rule group adds the labeling during DDoS events, before the `DDoSRequests` rule runs.<br>The higher the sensitivity, the more levels of labeling that the rule matches:<br>- Low sensitivity is less sensitive, causing the rule to match only on the most likely participants in an attack, which are the requests with the high suspicion label `awswaf:managed:aws:anti-ddos:high-suspicion-ddos-request`.<br>- Medium sensitivity causes the rule to match on the medium and high suspicion labels.<br>- High sensitivity causes the rule to match on all of the suspicion labels: low, medium, and high.<br>Default: `LOW` |

### AssociationConfig

- Kind: structure
- Specifies custom configurations for the associations between the web ACL and protected resources.<br>Use this to customize the maximum size of the request body that your protected resources forward to WAF for inspection. You can customize this setting for Application Load Balancer, CloudFront, API Gateway, Amazon Cognito, App Runner, Verified Access, or Elastic Load Balancing for Envoy resources. The default setting is 8 KB (8,192 bytes) for Application Load Balancer and 16 KB (16,384 bytes) for the other resource types.<br>Note:<br>You are charged additional fees when your protected resources forward body sizes that are larger than the default. For more information, see [WAF Pricing](http://aws.amazon.com/waf/pricing/).<br>For AppSync, the limit is fixed at 8 KB (8,192 bytes).<br>You can also use this to have your CloudFront distributions insert the WAF challenge JavaScript SDK into the HTML responses that they return. For more information, see the `ChallengeJavascriptSdkInjection` setting.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RequestBody` | map<[AssociatedResourceType](shapes-1.md#associatedresourcetype), [RequestBodyAssociatedResourceTypeConfig](shapes-2.md#requestbodyassociatedresourcetypeconfig)> | no |  | Customizes the maximum size of the request body that your protected Application Load Balancer, CloudFront, API Gateway, Amazon Cognito, App Runner, Verified Access, and Elastic Load Balancing for Envoy resources forward to WAF for inspection. The default size is 8 KB (8,192 bytes) for Application Load Balancer and 16 KB (16,384 bytes) for the other resource types. You can change the setting for any of the available resource types.<br>Note:<br>You are charged additional fees when your protected resources forward body sizes that are larger than the default. For more information, see [WAF Pricing](http://aws.amazon.com/waf/pricing/).<br>Example JSON: `{ "API_GATEWAY": "KB_48", "APP_RUNNER_SERVICE": "KB_32", "APPLICATION_LOAD_BALANCER": "KB_16" }`<br>For AppSync, the limit is fixed at 8 KB (8,192 bytes). |
| `ChallengeJavascriptSdkInjection` | map<[AssociatedResourceType](shapes-1.md#associatedresourcetype), [ChallengeJavascriptSdkInjectionConfig](shapes-1.md#challengejavascriptsdkinjectionconfig)> | no | length 1.. | Specifies the CloudFront distributions that insert the WAF challenge JavaScript SDK into the HTML responses that they return. When you enable this setting for a distribution, you do not add the SDK to your web pages yourself.<br>You can configure this setting only for CloudFront distributions, using the `CLOUDFRONT` map key. WAF rejects any other resource type, and the setting is not available for regional resources. To configure it, use the CloudFront scope.<br>Your web ACL must also contain at least one of the following qualifying managed rule groups. WAF Bot Control qualifies only at the `TARGETED` inspection level, not at `COMMON`:<br>- The WAF Bot Control managed rule group `AWSManagedRulesBotControlRuleSet`, with the inspection level set to `TARGETED`.<br>- The WAF Fraud Control account takeover prevention (ATP) managed rule group `AWSManagedRulesATPRuleSet`.<br>- The WAF Fraud Control account creation fraud prevention (ACFP) managed rule group `AWSManagedRulesACFPRuleSet`.<br>If you remove the last qualifying managed rule group from the web ACL, or lower the WAF Bot Control inspection level from `TARGETED` to `COMMON`, you must remove this setting in the same update. Otherwise, WAF rejects the update.<br>Example JSON: `{ "CLOUDFRONT": {} }`<br>If you omit this setting, CloudFront does not insert the SDK. When you omit it from a web ACL that previously used it, cached HTML that already contains the SDK is still served until it expires, or until you invalidate the cache for that distribution. For more information, see [Automatic SDK integration for CloudFront distributions](https://docs.aws.amazon.com/waf/latest/developerguide/waf-challenge-javascript-sdk-injection.html) in the WAF Developer Guide. |

### Body

- Kind: structure
- Inspect the body of the web request. The body immediately follows the request headers.<br>This is used to indicate the web request component to inspect, in the FieldToMatch specification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OversizeHandling` | [OversizeHandling](shapes-2.md#oversizehandling) | no |  | What WAF should do if the body is larger than WAF can inspect.<br>WAF does not support inspecting the entire contents of the web request body if the body exceeds the limit for the resource type. When a web request body is larger than the limit, the underlying host service only forwards the contents that are within the limit to WAF for inspection.<br>- For AppSync, the limit is fixed at 8 KB (8,192 bytes).<br>- For Application Load Balancer, the default limit is 8 KB (8,192 bytes), and you can change the limit in the web ACL `AssociationConfig`.<br>- For CloudFront, API Gateway, Amazon Cognito, App Runner, Verified Access, and Elastic Load Balancing for Envoy, the default limit is 16 KB (16,384 bytes), and you can increase the limit for each resource type in the web ACL `AssociationConfig`, for additional processing fees.<br>- For Amplify, use the CloudFront limit.<br>The options for oversize handling are the following:<br>- `CONTINUE` - Inspect the available body contents normally, according to the rule inspection criteria.<br>- `MATCH` - Treat the web request as matching the rule statement. WAF applies the rule action to the request.<br>- `NO_MATCH` - Treat the web request as not matching the rule statement.<br>You can combine the `MATCH` or `NO_MATCH` settings for oversize handling with your rule and web ACL action settings, so that you block any request whose body is over the limit.<br>Default: `CONTINUE` |

### ByteMatchStatement

- Kind: structure
- A rule statement that defines a string match search for WAF to apply to web requests. The byte match statement provides the bytes to search for, the location in requests that you want WAF to search, and other settings. The bytes to search for are typically a string that corresponds with ASCII characters. In the WAF console and the developer guide, this is called a string match statement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SearchString` | blob | yes |  | A string value that you want WAF to search for. WAF searches only in the part of web requests that you designate for inspection in FieldToMatch. The maximum length of the value is 200 bytes.<br>Valid values depend on the component that you specify for inspection in `FieldToMatch`:<br>- `Method`: The HTTP method that you want WAF to search for. This indicates the type of operation specified in the request.<br>- `UriPath`: The value that you want WAF to search for in the URI path, for example, `/images/daily-ad.jpg`.<br>- `JA3Fingerprint`: Available for use with Amazon CloudFront distributions, Application Load Balancers, and Elastic Load Balancing for Envoy proxies. Match against the request's JA3 fingerprint. The JA3 fingerprint is a 32-character hash derived from the TLS Client Hello of an incoming request. This fingerprint serves as a unique identifier for the client's TLS configuration. You can use this choice with a `ByteMatchStatement`, `RegexMatchStatement`, `RegexPatternSetReferenceStatement`, or `SizeConstraintStatement`. You can't use it with `SqliMatchStatement` or `XssMatchStatement`.<br>You can obtain the JA3 fingerprint for client requests from the web ACL logs. If WAF is able to calculate the fingerprint, it includes it in the logs. For information about the logging fields, see [Log fields](https://docs.aws.amazon.com/waf/latest/developerguide/logging-fields.html) in the WAF Developer Guide.<br>- `HeaderOrder`: The list of header names to match for. WAF creates a string that contains the ordered list of header names, from the headers in the web request, and then matches against that string.<br>If `SearchString` includes alphabetic characters A-Z and a-z, note that the value is case sensitive.<br>If you're using the WAF API<br>Specify a base64-encoded version of the value. The maximum length of the value before you base64-encode it is 200 bytes.<br>For example, suppose the value of `Type` is `HEADER` and the value of `Data` is `User-Agent`. If you want to search the `User-Agent` header for the value `BadBot`, you base64-encode `BadBot` using MIME base64-encoding and include the resulting value, `QmFkQm90`, in the value of `SearchString`.<br>If you're using the CLI or one of the Amazon Web Services SDKs<br>The value that you want WAF to search for. The SDK automatically base64 encodes the value. |
| `FieldToMatch` | [FieldToMatch](shapes-2.md#fieldtomatch) | yes |  | The part of the web request that you want WAF to inspect. |
| `TextTransformations` | list<[TextTransformation](shapes-2.md#texttransformation)> | yes | length 1.. | Text transformations eliminate some of the unusual formatting that attackers use in web requests in an effort to bypass detection. Text transformations are used in rule match statements, to transform the `FieldToMatch` request component before inspecting it, and they're used in rate-based rule statements, to transform request components before using them as custom aggregation keys. If you specify one or more transformations to apply, WAF performs all transformations on the specified content, starting from the lowest priority setting, and then uses the transformed component contents. |
| `PreParseTextTransformations` | list<[PreParseTextTransformation](shapes-2.md#preparsetexttransformation)> | no |  | Pre-parse text transformations normalize the raw query string before WAF parses it into individual query arguments. They are applied before the standard text transformations. Pre-parse text transformations are only supported when `FieldToMatch` is `SingleQueryArgument` or `AllQueryArguments`. You can specify up to 10 pre-parse text transformations per rule statement. |
| `PositionalConstraint` | [PositionalConstraint](shapes-2.md#positionalconstraint) | yes |  | The area within the portion of the web request that you want WAF to search for `SearchString`. Valid values include the following:<br>CONTAINS<br>The specified part of the web request must include the value of `SearchString`, but the location doesn't matter.<br>CONTAINS_WORD<br>The specified part of the web request must include the value of `SearchString`, and `SearchString` must contain only alphanumeric characters or underscore (A-Z, a-z, 0-9, or \_). In addition, `SearchString` must be a word, which means that both of the following are true:<br>- `SearchString` is at the beginning of the specified part of the web request or is preceded by a character other than an alphanumeric character or underscore (\_). Examples include the value of a header and `;BadBot`.<br>- `SearchString` is at the end of the specified part of the web request or is followed by a character other than an alphanumeric character or underscore (\_), for example, `BadBot;` and `-BadBot;`.<br>EXACTLY<br>The value of the specified part of the web request must exactly match the value of `SearchString`.<br>STARTS_WITH<br>The value of `SearchString` must appear at the beginning of the specified part of the web request.<br>ENDS_WITH<br>The value of `SearchString` must appear at the end of the specified part of the web request. |

### ClientSideAction

- Kind: structure
- This is part of the `AWSManagedRulesAntiDDoSRuleSet` `ClientSideActionConfig` configuration in `ManagedRuleGroupConfig`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UsageOfAction` | [UsageOfAction](shapes-2.md#usageofaction) | yes |  | Determines whether to use the `AWSManagedRulesAntiDDoSRuleSet` rules `ChallengeAllDuringEvent` and `ChallengeDDoSRequests` in the rule group evaluation and the related label `awswaf:managed:aws:anti-ddos:challengeable-request`.<br>- If usage is enabled:<br>- The managed rule group adds the label `awswaf:managed:aws:anti-ddos:challengeable-request` to any web request that does not match the regular expressions provided in the `ClientSideAction` setting `ExemptUriRegularExpressions`.<br>- The two rules are evaluated against web requests for protected resources that are experiencing a DDoS attack. The two rules only apply their action to matching requests that have the label `awswaf:managed:aws:anti-ddos:challengeable-request`.<br>- If usage is disabled:<br>- The managed rule group doesn't add the label `awswaf:managed:aws:anti-ddos:challengeable-request` to any web requests.<br>- The two rules are not evaluated.<br>- None of the other `ClientSideAction` settings have any effect.<br>Note:<br>This setting only enables or disables the use of the two anti-DDOS rules `ChallengeAllDuringEvent` and `ChallengeDDoSRequests` in the anti-DDoS managed rule group.<br>This setting doesn't alter the action setting in the two rules. To override the actions used by the rules `ChallengeAllDuringEvent` and `ChallengeDDoSRequests`, enable this setting, and then override the rule actions in the usual way, in your managed rule group configuration. |
| `Sensitivity` | [SensitivityToAct](shapes-2.md#sensitivitytoact) | no |  | The sensitivity that the rule group rule `ChallengeDDoSRequests` uses when matching against the DDoS suspicion labeling on a request. The managed rule group adds the labeling during DDoS events, before the `ChallengeDDoSRequests` rule runs.<br>The higher the sensitivity, the more levels of labeling that the rule matches:<br>- Low sensitivity is less sensitive, causing the rule to match only on the most likely participants in an attack, which are the requests with the high suspicion label `awswaf:managed:aws:anti-ddos:high-suspicion-ddos-request`.<br>- Medium sensitivity causes the rule to match on the medium and high suspicion labels.<br>- High sensitivity causes the rule to match on all of the suspicion labels: low, medium, and high.<br>Default: `HIGH` |
| `ExemptUriRegularExpressions` | list<[Regex](shapes-2.md#regex)> | no |  | The regular expression to match against the request's host followed by its normalized URI path, used to identify requests that can't handle a silent browser challenge. When the `ClientSideAction` setting `UsageOfAction` is enabled, the managed rule group uses this setting to determine which requests to label with `awswaf:managed:aws:anti-ddos:challengeable-request`. If `UsageOfAction` is disabled, this setting has no effect and the managed rule group doesn't add the label to any requests.<br>WAF matches against the host immediately followed by the normalized URI path and doesn't include the scheme, the query string, or the fragment. For example, `www.example.com/api/orders`. Because the match begins with the host, a pattern anchored to the start of the path, such as `^/api/`, never matches. WAF normalizes the path first, removing empty segments (including a trailing slash) and single-dot (`.`) segments and resolving double-dot (`..`) segments, so `/api/` is evaluated as `/api`. Only `GET` requests are challengeable.<br>The anti-DDoS managed rule group doesn't evaluate the rules `ChallengeDDoSRequests` or `ChallengeAllDuringEvent` for web requests that match this regex. This is true regardless of whether you override the rule action for either of the rules in your web ACL configuration.<br>Amazon Web Services recommends using a regular expression.<br>This setting is required if `UsageOfAction` is set to `ENABLED`. If required, you can provide between 1 and 5 regex objects in the array of settings.<br>Amazon Web Services recommends starting with the following setting. Review and update it for your application's needs:<br>`\/api(\/\|$)\|\.(acc\|avi\|css\|gif\|jpe?g\|js\|mp[34]\|ogg\|otf\|pdf\|png\|tiff?\|ttf\|webm\|webp\|woff2?)$` |

### ClientSideActionConfig

- Kind: structure
- This is part of the configuration for the managed rules `AWSManagedRulesAntiDDoSRuleSet` in `ManagedRuleGroupConfig`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Challenge` | [ClientSideAction](shapes-2.md#clientsideaction) | yes |  | Configuration for the use of the `AWSManagedRulesAntiDDoSRuleSet` rules `ChallengeAllDuringEvent` and `ChallengeDDoSRequests`.<br>Note:<br>This setting isn't related to the configuration of the `Challenge` action itself. It only configures the use of the two anti-DDoS rules named here.<br>You can enable or disable the use of these rules, and you can configure how to use them when they are enabled. |

### Cookies

- Kind: structure
- Inspect the cookies in the web request. You can specify the parts of the cookies to inspect and you can narrow the set of cookies to inspect by including or excluding specific keys.<br>This is used to indicate the web request component to inspect, in the FieldToMatch specification.<br>Example JSON: `"Cookies": { "MatchPattern": { "All": {} }, "MatchScope": "KEY", "OversizeHandling": "MATCH" }`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MatchPattern` | [CookieMatchPattern](shapes-1.md#cookiematchpattern) | yes |  | The filter to use to identify the subset of cookies to inspect in a web request.<br>You must specify exactly one setting: either `All`, `IncludedCookies`, or `ExcludedCookies`.<br>Example JSON: `"MatchPattern": { "IncludedCookies": [ "session-id-time", "session-id" ] }` |
| `MatchScope` | [MapMatchScope](shapes-1.md#mapmatchscope) | yes |  | The parts of the cookies to inspect with the rule inspection criteria. If you specify `ALL`, WAF inspects both keys and values.<br>`All` does not require a match to be found in the keys and a match to be found in the values. It requires a match to be found in the keys or the values or both. To require a match in the keys and in the values, use a logical `AND` statement to combine two match rules, one that inspects the keys and another that inspects the values. |
| `OversizeHandling` | [OversizeHandling](shapes-2.md#oversizehandling) | yes |  | What WAF should do if the cookies of the request are more numerous or larger than WAF can inspect. WAF does not support inspecting the entire contents of request cookies when they exceed 8 KB (8192 bytes) or 200 total cookies. The underlying host service forwards a maximum of 200 cookies and at most 8 KB of cookie contents to WAF.<br>The options for oversize handling are the following:<br>- `CONTINUE` - Inspect the available cookies normally, according to the rule inspection criteria.<br>- `MATCH` - Treat the web request as matching the rule statement. WAF applies the rule action to the request.<br>- `NO_MATCH` - Treat the web request as not matching the rule statement. |

### CryptoConfig

- Kind: structure
- The cryptocurrency payment configuration for AI bot monetization. Contains the list of blockchain payment networks where you receive payments.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PaymentNetworks` | list<[PaymentNetwork](shapes-2.md#paymentnetwork)> | yes | length 1..2 | The blockchain payment networks configured to receive payments. You can specify 1 to 2 networks. All networks must be in the same environment-either all production networks (Base, Solana) or all test networks (Base Sepolia, Solana Devnet). |

### CustomResponseBody

- Kind: structure
- The response body to use in a custom response to a web request. This is referenced by key from CustomResponse `CustomResponseBodyKey`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContentType` | [ResponseContentType](shapes-2.md#responsecontenttype) | yes |  | The type of content in the payload that you are defining in the `Content` string. |
| `Content` | string | yes | length 1..10240; pattern `^[\s\S]*$` | The payload of the custom response.<br>You can use JSON escape strings in JSON content. To do this, you must specify JSON content in the `ContentType` setting.<br>For information about the limits on count and size for custom request and response settings, see [WAF quotas](https://docs.aws.amazon.com/waf/latest/developerguide/limits.html) in the WAF Developer Guide. |

### EventActorDetail

- Kind: structure
- The details of an event actor, returned by GetEventActor.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Summary` | [EventActorDetailSummary](shapes-1.md#eventactordetailsummary) | yes |  | The latest observed attributes of the event actor. |
| `Events` | list<[RelatedEvent](shapes-2.md#relatedevent)> | no | length 0..20 | The API security events that the event actor is associated with. The list contains up to 20 events. |
| `Changes` | list<[EventActorChange](shapes-1.md#eventactorchange)> | no | length 0..20 | The history of changes to the network attributes of the event actor, ordered from oldest to newest. The list contains up to 20 entries. |

### FieldToMatch

- Kind: structure
- Specifies a web request component to be used in a rule match statement or in a logging configuration.<br>- In a rule statement, this is the part of the web request that you want WAF to inspect. Include the single `FieldToMatch` type that you want to inspect, with additional specifications as needed, according to the type. You specify a single request component in `FieldToMatch` for each rule statement that requires it. To inspect more than one component of the web request, create a separate rule statement for each component.<br>Example JSON for a `QueryString` field to match:<br>`"FieldToMatch": { "QueryString": {} }`<br>Example JSON for a `Method` field to match specification:<br>`"FieldToMatch": { "Method": { "Name": "DELETE" } }`<br>- In a logging configuration, this is used in the `RedactedFields` property to specify a field to redact from the logging records. For this use case, note the following:<br>- Even though all `FieldToMatch` settings are available, the only valid settings for field redaction are `UriPath`, `QueryString`, `SingleHeader`, and `Method`.<br>- In this documentation, the descriptions of the individual fields talk about specifying the web request component to inspect, but for field redaction, you are specifying the component type to redact from the logs.<br>- If you have request sampling enabled, the redacted fields configuration for logging has no impact on sampling. You can only exclude fields from request sampling by disabling sampling in the web ACL visibility configuration or by configuring data protection for the web ACL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SingleHeader` | [SingleHeader](shapes-2.md#singleheader) | no |  | Inspect a single header. Provide the name of the header to inspect, for example, `User-Agent` or `Referer`. This setting isn't case sensitive.<br>Example JSON: `"SingleHeader": { "Name": "haystack" }`<br>Alternately, you can filter and inspect all headers with the `Headers` `FieldToMatch` setting. |
| `SingleQueryArgument` | [SingleQueryArgument](shapes-2.md#singlequeryargument) | no |  | Inspect a single query argument. Provide the name of the query argument to inspect, such as UserName or SalesRegion. The name can be up to 30 characters long and isn't case sensitive.<br>Example JSON: `"SingleQueryArgument": { "Name": "myArgument" }` |
| `AllQueryArguments` | [AllQueryArguments](shapes-1.md#allqueryarguments) | no |  | Inspect all query arguments. |
| `UriPath` | [UriPath](shapes-2.md#uripath) | no |  | Inspect the request URI path. This is the part of the web request that identifies a resource, for example, `/images/daily-ad.jpg`. |
| `QueryString` | [QueryString](shapes-2.md#querystring) | no |  | Inspect the query string. This is the part of a URL that appears after a `?` character, if any. |
| `Body` | [Body](shapes-2.md#body) | no |  | Inspect the request body as plain text. The request body immediately follows the request headers. This is the part of a request that contains any additional data that you want to send to your web server as the HTTP request body, such as data from a form.<br>WAF does not support inspecting the entire contents of the web request body if the body exceeds the limit for the resource type. When a web request body is larger than the limit, the underlying host service only forwards the contents that are within the limit to WAF for inspection.<br>- For AppSync, the limit is fixed at 8 KB (8,192 bytes).<br>- For Application Load Balancer, the default limit is 8 KB (8,192 bytes), and you can change the limit in the web ACL `AssociationConfig`.<br>- For CloudFront, API Gateway, Amazon Cognito, App Runner, Verified Access, and Elastic Load Balancing for Envoy, the default limit is 16 KB (16,384 bytes), and you can increase the limit for each resource type in the web ACL `AssociationConfig`, for additional processing fees.<br>- For Amplify, use the CloudFront limit.<br>For information about how to handle oversized request bodies, see the `Body` object configuration. |
| `Method` | [Method](shapes-1.md#method) | no |  | Inspect the HTTP method. The method indicates the type of operation that the request is asking the origin to perform. |
| `JsonBody` | [JsonBody](shapes-2.md#jsonbody) | no |  | Inspect the request body as JSON. The request body immediately follows the request headers. This is the part of a request that contains any additional data that you want to send to your web server as the HTTP request body, such as data from a form.<br>WAF does not support inspecting the entire contents of the web request body if the body exceeds the limit for the resource type. When a web request body is larger than the limit, the underlying host service only forwards the contents that are within the limit to WAF for inspection.<br>- For AppSync, the limit is fixed at 8 KB (8,192 bytes).<br>- For Application Load Balancer, the default limit is 8 KB (8,192 bytes), and you can change the limit in the web ACL `AssociationConfig`.<br>- For CloudFront, API Gateway, Amazon Cognito, App Runner, Verified Access, and Elastic Load Balancing for Envoy, the default limit is 16 KB (16,384 bytes), and you can increase the limit for each resource type in the web ACL `AssociationConfig`, for additional processing fees.<br>- For Amplify, use the CloudFront limit.<br>For information about how to handle oversized request bodies, see the `JsonBody` object configuration. |
| `Headers` | [Headers](shapes-2.md#headers) | no |  | Inspect the request headers. You must configure scope and pattern matching filters in the `Headers` object, to define the set of headers to and the parts of the headers that WAF inspects.<br>Only the first 8 KB (8192 bytes) of a request's headers and only the first 200 headers are forwarded to WAF for inspection by the underlying host service. You must configure how to handle any oversize header content in the `Headers` object. WAF applies the pattern matching filters to the headers that it receives from the underlying host service. |
| `Cookies` | [Cookies](shapes-2.md#cookies) | no |  | Inspect the request cookies. You must configure scope and pattern matching filters in the `Cookies` object, to define the set of cookies and the parts of the cookies that WAF inspects.<br>Only the first 8 KB (8192 bytes) of a request's cookies and only the first 200 cookies are forwarded to WAF for inspection by the underlying host service. You must configure how to handle any oversize cookie content in the `Cookies` object. WAF applies the pattern matching filters to the cookies that it receives from the underlying host service. |
| `HeaderOrder` | [HeaderOrder](shapes-2.md#headerorder) | no |  | Inspect a string containing the list of the request's header names, ordered as they appear in the web request that WAF receives for inspection. WAF generates the string and then uses that as the field to match component in its inspection. WAF separates the header names in the string using colons and no added spaces, for example `host:user-agent:accept:authorization:referer`. |
| `JA3Fingerprint` | [JA3Fingerprint](shapes-1.md#ja3fingerprint) | no |  | Available for use with Amazon CloudFront distributions, Application Load Balancers, and Elastic Load Balancing for Envoy proxies. Match against the request's JA3 fingerprint. The JA3 fingerprint is a 32-character hash derived from the TLS Client Hello of an incoming request. This fingerprint serves as a unique identifier for the client's TLS configuration. WAF calculates and logs this fingerprint for each request that has enough TLS Client Hello information for the calculation. Almost all web requests include this information.<br>Note:<br>You can use this choice with a `ByteMatchStatement`, `RegexMatchStatement`, `RegexPatternSetReferenceStatement`, or `SizeConstraintStatement`. You can't use it with `SqliMatchStatement` or `XssMatchStatement`.<br>You can obtain the JA3 fingerprint for client requests from the web ACL logs. If WAF is able to calculate the fingerprint, it includes it in the logs. For information about the logging fields, see [Log fields](https://docs.aws.amazon.com/waf/latest/developerguide/logging-fields.html) in the WAF Developer Guide.<br>Provide the JA3 fingerprint string from the logs in your string match statement specification, to match with any future requests that have the same TLS configuration. To match a group of TLS configurations with a single pattern, use a regex statement. |
| `JA4Fingerprint` | [JA4Fingerprint](shapes-1.md#ja4fingerprint) | no |  | Available for use with Amazon CloudFront distributions, Application Load Balancers, and Elastic Load Balancing for Envoy proxies. Match against the request's JA4 fingerprint. The JA4 fingerprint is a 36-character hash derived from the TLS Client Hello of an incoming request. This fingerprint serves as a unique identifier for the client's TLS configuration. WAF calculates and logs this fingerprint for each request that has enough TLS Client Hello information for the calculation. Almost all web requests include this information.<br>Note:<br>You can use this choice with a `ByteMatchStatement`, `RegexMatchStatement`, `RegexPatternSetReferenceStatement`, or `SizeConstraintStatement`. You can't use it with `SqliMatchStatement` or `XssMatchStatement`.<br>You can obtain the JA4 fingerprint for client requests from the web ACL logs. If WAF is able to calculate the fingerprint, it includes it in the logs. For information about the logging fields, see [Log fields](https://docs.aws.amazon.com/waf/latest/developerguide/logging-fields.html) in the WAF Developer Guide.<br>Provide the JA4 fingerprint string from the logs in your string match statement specification, to match with any future requests that have the same TLS configuration. To match a group of TLS configurations with a single pattern, use a regex statement. |
| `UriFragment` | [UriFragment](shapes-2.md#urifragment) | no |  | Inspect fragments of the request URI. You must configure scope and pattern matching filters in the `UriFragment` object, to define the fragment of a URI that WAF inspects.<br>Only the first 8 KB (8192 bytes) of a request's URI fragments and only the first 200 URI fragments are forwarded to WAF for inspection by the underlying host service. You must configure how to handle any oversize URI fragment content in the `UriFragment` object. WAF applies the pattern matching filters to the cookies that it receives from the underlying host service. |

### HeaderOrder

- Kind: structure
- Inspect a string containing the list of the request's header names, ordered as they appear in the web request that WAF receives for inspection. WAF generates the string and then uses that as the field to match component in its inspection. WAF separates the header names in the string using colons and no added spaces, for example `host:user-agent:accept:authorization:referer`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OversizeHandling` | [OversizeHandling](shapes-2.md#oversizehandling) | yes |  | What WAF should do if the headers determined by your match scope are more numerous or larger than WAF can inspect. WAF does not support inspecting the entire contents of request headers when they exceed 8 KB (8192 bytes) or 200 total headers. The underlying host service forwards a maximum of 200 headers and at most 8 KB of header contents to WAF.<br>The options for oversize handling are the following:<br>- `CONTINUE` - Inspect the available headers normally, according to the rule inspection criteria.<br>- `MATCH` - Treat the web request as matching the rule statement. WAF applies the rule action to the request.<br>- `NO_MATCH` - Treat the web request as not matching the rule statement. |

### Headers

- Kind: structure
- Inspect all headers in the web request. You can specify the parts of the headers to inspect and you can narrow the set of headers to inspect by including or excluding specific keys.<br>This is used to indicate the web request component to inspect, in the FieldToMatch specification.<br>If you want to inspect just the value of a single header, use the `SingleHeader` `FieldToMatch` setting instead.<br>Example JSON: `"Headers": { "MatchPattern": { "All": {} }, "MatchScope": "KEY", "OversizeHandling": "MATCH" }`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MatchPattern` | [HeaderMatchPattern](shapes-1.md#headermatchpattern) | yes |  | The filter to use to identify the subset of headers to inspect in a web request.<br>You must specify exactly one setting: either `All`, `IncludedHeaders`, or `ExcludedHeaders`.<br>Example JSON: `"MatchPattern": { "ExcludedHeaders": [ "KeyToExclude1", "KeyToExclude2" ] }` |
| `MatchScope` | [MapMatchScope](shapes-1.md#mapmatchscope) | yes |  | The parts of the headers to match with the rule inspection criteria. If you specify `ALL`, WAF inspects both keys and values.<br>`All` does not require a match to be found in the keys and a match to be found in the values. It requires a match to be found in the keys or the values or both. To require a match in the keys and in the values, use a logical `AND` statement to combine two match rules, one that inspects the keys and another that inspects the values. |
| `OversizeHandling` | [OversizeHandling](shapes-2.md#oversizehandling) | yes |  | What WAF should do if the headers determined by your match scope are more numerous or larger than WAF can inspect. WAF does not support inspecting the entire contents of request headers when they exceed 8 KB (8192 bytes) or 200 total headers. The underlying host service forwards a maximum of 200 headers and at most 8 KB of header contents to WAF.<br>The options for oversize handling are the following:<br>- `CONTINUE` - Inspect the available headers normally, according to the rule inspection criteria.<br>- `MATCH` - Treat the web request as matching the rule statement. WAF applies the rule action to the request.<br>- `NO_MATCH` - Treat the web request as not matching the rule statement. |

### JsonBody

- Kind: structure
- Inspect the body of the web request as JSON. The body immediately follows the request headers.<br>This is used to indicate the web request component to inspect, in the FieldToMatch specification.<br>Use the specifications in this object to indicate which parts of the JSON body to inspect using the rule's inspection criteria. WAF inspects only the parts of the JSON that result from the matches that you indicate.<br>Example JSON: `"JsonBody": { "MatchPattern": { "All": {} }, "MatchScope": "ALL" }`<br>For additional information about this request component option, see [JSON body](https://docs.aws.amazon.com/waf/latest/developerguide/waf-rule-statement-fields-list.html#waf-rule-statement-request-component-json-body) in the WAF Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MatchPattern` | [JsonMatchPattern](shapes-1.md#jsonmatchpattern) | yes |  | The patterns to look for in the JSON body. WAF inspects the results of these pattern matches against the rule inspection criteria. |
| `MatchScope` | [JsonMatchScope](shapes-1.md#jsonmatchscope) | yes |  | The parts of the JSON to match against using the `MatchPattern`. If you specify `ALL`, WAF matches against keys and values.<br>`All` does not require a match to be found in the keys and a match to be found in the values. It requires a match to be found in the keys or the values or both. To require a match in the keys and in the values, use a logical `AND` statement to combine two match rules, one that inspects the keys and another that inspects the values. |
| `InvalidFallbackBehavior` | [BodyParsingFallbackBehavior](shapes-1.md#bodyparsingfallbackbehavior) | no |  | What WAF should do if it fails to completely parse the JSON body. The options are the following:<br>- `EVALUATE_AS_STRING` - Inspect the body as plain text. WAF applies the text transformations and inspection criteria that you defined for the JSON inspection to the body text string.<br>- `MATCH` - Treat the web request as matching the rule statement. WAF applies the rule action to the request.<br>- `NO_MATCH` - Treat the web request as not matching the rule statement.<br>If you don't provide this setting, WAF parses and evaluates the content only up to the first parsing failure that it encounters.<br>Note:<br>WAF parsing doesn't fully validate the input JSON string, so parsing can succeed even for invalid JSON. When parsing succeeds, WAF doesn't apply the fallback behavior. For more information, see [JSON body](https://docs.aws.amazon.com/waf/latest/developerguide/waf-rule-statement-fields-list.html#waf-rule-statement-request-component-json-body) in the WAF Developer Guide. |
| `OversizeHandling` | [OversizeHandling](shapes-2.md#oversizehandling) | no |  | What WAF should do if the body is larger than WAF can inspect.<br>WAF does not support inspecting the entire contents of the web request body if the body exceeds the limit for the resource type. When a web request body is larger than the limit, the underlying host service only forwards the contents that are within the limit to WAF for inspection.<br>- For AppSync, the limit is fixed at 8 KB (8,192 bytes).<br>- For Application Load Balancer, the default limit is 8 KB (8,192 bytes), and you can change the limit in the web ACL `AssociationConfig`.<br>- For CloudFront, API Gateway, Amazon Cognito, App Runner, Verified Access, and Elastic Load Balancing for Envoy, the default limit is 16 KB (16,384 bytes), and you can increase the limit for each resource type in the web ACL `AssociationConfig`, for additional processing fees.<br>- For Amplify, use the CloudFront limit.<br>The options for oversize handling are the following:<br>- `CONTINUE` - Inspect the available body contents normally, according to the rule inspection criteria.<br>- `MATCH` - Treat the web request as matching the rule statement. WAF applies the rule action to the request.<br>- `NO_MATCH` - Treat the web request as not matching the rule statement.<br>You can combine the `MATCH` or `NO_MATCH` settings for oversize handling with your rule and web ACL action settings, so that you block any request whose body is over the limit.<br>Default: `CONTINUE` |

### LoggingConfiguration

- Kind: structure
- Defines an association between logging destinations and a web ACL resource, for logging from WAF. As part of the association, you can specify parts of the standard logging fields to keep out of the logs and you can specify filters so that you log only a subset of the logging records.<br>If you configure data protection for the web ACL, the protection applies to the data that WAF sends to the logs.<br>Note:<br>You can define one logging destination per web ACL.<br>You can access information about the traffic that WAF inspects using the following steps:<br>- Create your logging destination. You can use an Amazon CloudWatch Logs log group, an Amazon Simple Storage Service (Amazon S3) bucket, or an Amazon Kinesis Data Firehose.<br>The name that you give the destination must start with `aws-waf-logs-`. Depending on the type of destination, you might need to configure additional settings or permissions.<br>For configuration requirements and pricing information for each destination type, see [Logging web ACL traffic](https://docs.aws.amazon.com/waf/latest/developerguide/logging.html) in the WAF Developer Guide.<br>- Associate your logging destination to your web ACL using a `PutLoggingConfiguration` request.<br>When you successfully enable logging using a `PutLoggingConfiguration` request, WAF creates an additional role or policy that is required to write logs to the logging destination. For an Amazon CloudWatch Logs log group, WAF creates a resource policy on the log group. For an Amazon S3 bucket, WAF creates a bucket policy. For an Amazon Kinesis Data Firehose, WAF creates a service-linked role.<br>For additional information about web ACL logging, see [Logging web ACL traffic information](https://docs.aws.amazon.com/waf/latest/developerguide/logging.html) in the WAF Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 20..2048; pattern `\S` | The Amazon Resource Name (ARN) of the web ACL that you want to associate with `LogDestinationConfigs`. |
| `LogDestinationConfigs` | list<string> | yes | length 1..100 | The logging destination configuration that you want to associate with the web ACL.<br>Note:<br>You can associate one logging destination to a web ACL. |
| `RedactedFields` | list<[FieldToMatch](shapes-2.md#fieldtomatch)> | no | length 0..100 | The parts of the request that you want to keep out of the logs.<br>For example, if you redact the `SingleHeader` field, the `HEADER` field in the logs will be `REDACTED` for all rules that use the `SingleHeader` `FieldToMatch` setting.<br>If you configure data protection for the web ACL, the protection applies to the data that WAF sends to the logs.<br>Redaction applies only to the component that's specified in the rule's `FieldToMatch` setting, so the `SingleHeader` redaction doesn't apply to rules that use the `Headers` `FieldToMatch`.<br>Note:<br>You can specify only the following fields for redaction: `UriPath`, `QueryString`, `SingleHeader`, and `Method`.<br>Note:<br>This setting has no impact on request sampling. You can only exclude fields from request sampling by disabling sampling in the web ACL visibility configuration or by configuring data protection for the web ACL. |
| `ManagedByFirewallManager` | boolean | no | model default `false` | Indicates whether the logging configuration was created by Firewall Manager, as part of an WAF policy configuration. If true, only Firewall Manager can modify or delete the configuration.<br>The logging configuration can be created by Firewall Manager for use with any web ACL that Firewall Manager is using for an WAF policy. Web ACLs that Firewall Manager creates and uses have their `ManagedByFirewallManager` property set to true. Web ACLs that were created by a customer account and then retrofitted by Firewall Manager for use by a policy have their `RetrofittedByFirewallManager` property set to true. For either case, any corresponding logging configuration will indicate `ManagedByFirewallManager`. |
| `LoggingFilter` | [LoggingFilter](shapes-1.md#loggingfilter) | no |  | Filtering that specifies which web requests are kept in the logs and which are dropped. You can filter on the rule action and on the web request labels that were applied by matching rules during web ACL evaluation. |
| `LogType` | [LogType](shapes-1.md#logtype) | no |  | Used to distinguish between various logging options. Currently, there is one option.<br>Default: `WAF_LOGS` |
| `LogScope` | [LogScope](shapes-1.md#logscope) | no |  | The owner of the logging configuration, which must be set to `CUSTOMER` for the configurations that you manage.<br>The log scope `SECURITY_LAKE` indicates a configuration that is managed through Amazon Security Lake. You can use Security Lake to collect log and event data from various sources for normalization, analysis, and management. For information, see [Collecting data from Amazon Web Services services](https://docs.aws.amazon.com/security-lake/latest/userguide/internal-sources.html) in the Amazon Security Lake user guide.<br>The log scope `CLOUDWATCH_TELEMETRY_RULE_MANAGED` indicates a configuration that is managed through Amazon CloudWatch Logs for telemetry data collection and analysis. For information, see [What is Amazon CloudWatch Logs ?](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/WhatIsCloudWatchLogs.html) in the Amazon CloudWatch Logs user guide.<br>Default: `CUSTOMER` |

### ManagedRuleGroupConfig

- Kind: structure
- Additional information that's used by a managed rule group. Many managed rule groups don't require this.<br>The rule groups used for intelligent threat mitigation require additional configuration:<br>- Use the `AWSManagedRulesACFPRuleSet` configuration object to configure the account creation fraud prevention managed rule group. The configuration includes the registration and sign-up pages of your application and the locations in the account creation request payload of data, such as the user email and phone number fields.<br>- Use the `AWSManagedRulesAISecurityRuleSet` configuration object to configure the AI security managed rule group. The configuration specifies whether the rule group uses Amazon Bedrock Guardrails to inspect web requests, or web requests and responses, and the IAM role that WAF uses to call Amazon Bedrock Guardrails.<br>- Use the `AWSManagedRulesAntiDDoSRuleSet` configuration object to configure the anti-DDoS managed rule group. The configuration includes the sensitivity levels to use in the rules that typically block and challenge requests that might be participating in DDoS attacks and the specification to use to indicate whether a request can handle a silent browser challenge.<br>- Use the `AWSManagedRulesATPRuleSet` configuration object to configure the account takeover prevention managed rule group. The configuration includes the sign-in page of your application and the locations in the login request payload of data such as the username and password.<br>- Use the `AWSManagedRulesBotControlRuleSet` configuration object to configure the protection level that you want the Bot Control rule group to use.<br>For example specifications, see the examples section of CreateWebACL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoginPath` | string | no | length 1..256; pattern `\S`; deprecated: Deprecated. Use AWSManagedRulesATPRuleSet LoginPath | Note:<br>Instead of this setting, provide your configuration under `AWSManagedRulesATPRuleSet`. |
| `PayloadType` | [PayloadType](shapes-2.md#payloadtype) | no | deprecated: Deprecated. Use AWSManagedRulesATPRuleSet RequestInspection PayloadType | Note:<br>Instead of this setting, provide your configuration under the request inspection configuration for `AWSManagedRulesATPRuleSet` or `AWSManagedRulesACFPRuleSet`. |
| `UsernameField` | [UsernameField](shapes-2.md#usernamefield) | no | deprecated: Deprecated. Use AWSManagedRulesATPRuleSet RequestInspection UsernameField | Note:<br>Instead of this setting, provide your configuration under the request inspection configuration for `AWSManagedRulesATPRuleSet` or `AWSManagedRulesACFPRuleSet`. |
| `PasswordField` | [PasswordField](shapes-2.md#passwordfield) | no | deprecated: Deprecated. Use AWSManagedRulesATPRuleSet RequestInspection PasswordField | Note:<br>Instead of this setting, provide your configuration under the request inspection configuration for `AWSManagedRulesATPRuleSet` or `AWSManagedRulesACFPRuleSet`. |
| `AWSManagedRulesBotControlRuleSet` | [AWSManagedRulesBotControlRuleSet](shapes-1.md#awsmanagedrulesbotcontrolruleset) | no |  | Additional configuration for using the Bot Control managed rule group. Use this to specify the inspection level that you want to use. For information about using the Bot Control managed rule group, see [WAF Bot Control rule group](https://docs.aws.amazon.com/waf/latest/developerguide/aws-managed-rule-groups-bot.html) and [WAF Bot Control](https://docs.aws.amazon.com/waf/latest/developerguide/waf-bot-control.html) in the WAF Developer Guide. |
| `AWSManagedRulesATPRuleSet` | [AWSManagedRulesATPRuleSet](shapes-2.md#awsmanagedrulesatpruleset) | no |  | Additional configuration for using the account takeover prevention (ATP) managed rule group, `AWSManagedRulesATPRuleSet`. Use this to provide login request information to the rule group. For web ACLs that protect CloudFront distributions, use this to also provide the information about how your distribution responds to login requests.<br>This configuration replaces the individual configuration fields in `ManagedRuleGroupConfig` and provides additional feature configuration.<br>For information about using the ATP managed rule group, see [WAF Fraud Control account takeover prevention (ATP) rule group](https://docs.aws.amazon.com/waf/latest/developerguide/aws-managed-rule-groups-atp.html) and [WAF Fraud Control account takeover prevention (ATP)](https://docs.aws.amazon.com/waf/latest/developerguide/waf-atp.html) in the WAF Developer Guide. |
| `AWSManagedRulesACFPRuleSet` | [AWSManagedRulesACFPRuleSet](shapes-2.md#awsmanagedrulesacfpruleset) | no |  | Additional configuration for using the account creation fraud prevention (ACFP) managed rule group, `AWSManagedRulesACFPRuleSet`. Use this to provide account creation request information to the rule group. For web ACLs that protect CloudFront distributions, use this to also provide the information about how your distribution responds to account creation requests.<br>For information about using the ACFP managed rule group, see [WAF Fraud Control account creation fraud prevention (ACFP) rule group](https://docs.aws.amazon.com/waf/latest/developerguide/aws-managed-rule-groups-acfp.html) and [WAF Fraud Control account creation fraud prevention (ACFP)](https://docs.aws.amazon.com/waf/latest/developerguide/waf-acfp.html) in the WAF Developer Guide. |
| `AWSManagedRulesAntiDDoSRuleSet` | [AWSManagedRulesAntiDDoSRuleSet](shapes-2.md#awsmanagedrulesantiddosruleset) | no |  | Additional configuration for using the anti-DDoS managed rule group, `AWSManagedRulesAntiDDoSRuleSet`. Use this to configure anti-DDoS behavior for the rule group.<br>For information about using the anti-DDoS managed rule group, see [WAF Anti-DDoS rule group](https://docs.aws.amazon.com/waf/latest/developerguide/aws-managed-rule-groups-anti-ddos.html) and [Distributed Denial of Service (DDoS) prevention](https://docs.aws.amazon.com/waf/latest/developerguide/waf-anti-ddos.html) in the WAF Developer Guide. |
| `AWSManagedRulesAISecurityRuleSet` | [AWSManagedRulesAISecurityRuleSet](shapes-1.md#awsmanagedrulesaisecurityruleset) | no |  | Additional configuration for using the AI security managed rule group, `AWSManagedRulesAISecurityRuleSet`. Use this to specify whether the rule group uses Amazon Bedrock Guardrails to inspect web requests, or web requests and responses.<br>For information about the Amazon Web Services Managed Rules rule groups, see [Amazon Web Services Managed Rules rule groups list](https://docs.aws.amazon.com/waf/latest/developerguide/aws-managed-rule-groups-list) in the WAF Developer Guide. |

### MobileSdkRelease

- Kind: structure
- Information for a release of the mobile SDK, including release notes and tags.<br>The mobile SDK is not generally available. Customers who have access to the mobile SDK can use it to establish and manage WAF tokens for use in HTTP(S) requests from a mobile device to WAF. For more information, see [WAF client application integration](https://docs.aws.amazon.com/waf/latest/developerguide/waf-application-integration.html) in the WAF Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReleaseVersion` | string | no | length 1..64; pattern `^[\w#:\.\-/]+$` | The release version. |
| `Timestamp` | timestamp | no |  | The timestamp of the release. |
| `ReleaseNotes` | string | no |  | Notes describing the release. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1.. | Tags that are associated with the release. |

### MonetizationConfig

- Kind: structure
- The monetization configuration for a web ACL or rule group. Specifies the payment settlement options (self-managed crypto wallets in `CryptoConfig`, a connected account in `ConnectedAccountConfigs`, or both) and the currency mode for artificial intelligence (AI) bot monetization. You must provide this configuration when any rule in the web ACL or rule group uses the `Monetize` action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CryptoConfig` | [CryptoConfig](shapes-2.md#cryptoconfig) | no |  | The cryptocurrency payment configuration, including the blockchain networks and wallet addresses where you receive payments. |
| `ConnectedAccountConfigs` | list<[ConnectedAccountConfig](shapes-1.md#connectedaccountconfig)> | no | length 1..1 | The connected account configurations for settling AI bot payments through a connected account with a supported third-party payment provider (Stripe), as an alternative to the self-managed wallets in `CryptoConfig`. You can provide `CryptoConfig`, `ConnectedAccountConfigs`, or both; however, a given blockchain network (chain) can be used by only one of them. Currently supports exactly one connected account. |
| `CurrencyMode` | [CurrencyMode](shapes-1.md#currencymode) | no |  | Specifies whether the configuration uses real or test currency. If not specified, defaults to `REAL`. Connected account configurations support production settlement only; `TEST` is not supported when `ConnectedAccountConfigs` is present.<br>Valid values:<br>- `REAL` - Settle payments in USDC on production blockchain networks (Base, Solana).<br>- `TEST` - Settle on testnet networks (Base Sepolia, Solana Devnet) with tokens that have no monetary value. |

### MonetizationFilter

- Kind: structure
- A filter for narrowing monetization statistics and settlement record results. Specify a filter name and one or more values to match.<br>Filter behavior:<br>- Multiple values within one filter: OR (match any)<br>- Multiple filters: AND (all must match)<br>- No duplicate filter names allowed (rejected with error)<br>- Duplicate values within a filter are silently deduplicated<br>- If no `CurrencyMode` filter is specified, defaults to `REAL`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128 | The filter name. Format: Key is a string, Value is a list of strings.<br>Enum-restricted (invalid values rejected):<br>- `CurrencyMode`: `REAL`, `TEST`<br>- `ChainName`: `BASE`, `SOLANA`, `BASE_SEPOLIA`, `SOLANA_DEVNET`<br>- `SettlementStatus`: `SETTLED`, `PENDING`, `FAILED`, `SERVICE_ERROR`, `SKIPPED_ORIGIN_ERROR`, `DUPLICATE`<br>- `HttpSourceName`: `CF`, `ALB`, `APIGW`, `APPRUNNER`, `COGNITO`, `VERIFIED_ACCESS`<br>ARN-validated:<br>- `WebACLArn`: valid WAFv2 web ACL ARN<br>Free-text (any string up to 256 chars):<br>- `SourceName`: The name of the bot. Populated from Bot Control verified bot labels.<br>- `SourceCategory`: The category classification of the bot. From Bot Control categorization.<br>- `Intent`: The declared intent of the bot request.<br>- `Organization`: The organization operating the bot.<br>- `UriPathPrefix`: The URI path of the request that was monetized.<br>- `RequestId`: The WAF request ID associated with the transaction. Matches the requestId in WAF logs. Pattern: `^[a-zA-Z0-9:._\-=+/]+$`<br>- `TransactionId`: The blockchain transaction identifier. Pattern: `^[a-zA-Z0-9:._\-=+/]+$`<br>- `TerminatingRuleName`: The name of the WAF rule that triggered the Monetize action.<br>- `PayerAddress`: The blockchain wallet address of the paying client. Pattern: `^[a-zA-Z0-9:._\-=+/]+$`<br>- `HttpSourceId`: The identifier of the Amazon Web Services resource associated with the web ACL (for example, CloudFront distribution ID). |
| `Values` | list<string> | yes | length 1..20 | The values to filter on. Specify as a list of strings. Results match any of the specified values (OR logic). Duplicate values are silently deduplicated. Maximum: 20 values per filter. |

### MonetizeAction

- Kind: structure
- Specifies the monetize action settings for a rule. When WAF applies this action, it returns an HTTP 402 Payment Required response containing pricing information that the requesting client uses to complete payment and gain access to the resource. This is a terminating action-if the client does not complete the 402 payment flow, the request is blocked. This action is available only for web ACLs associated with Amazon CloudFront distributions. You must configure a `MonetizationConfig` on the web ACL or rule group before adding rules that use this action. You cannot use the Monetize action for rate-based rules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PriceMultiplier` | string | no | length 1..3; pattern `^([1-9][0-9]?\|100)$` | An integer multiplier applied to the base price defined in the web ACL's `MonetizationConfig`. The effective price for the request is the base price multiplied by this value. Specify as a string. Valid values: 1 to 100. |

### NoneAction

- Kind: structure
- Specifies that WAF should do nothing. This is used for the `OverrideAction` setting on a Rule when the rule uses a rule group reference statement.<br>This is used in the context of other settings, for example to specify values for RuleAction and web ACL DefaultAction.<br>JSON specification: `"None": {}`

(no members)

### OnSourceDDoSProtectionConfig

- Kind: structure
- Configures the level of DDoS protection that applies to web ACLs associated with Application Load Balancers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ALBLowReputationMode` | [LowReputationMode](shapes-1.md#lowreputationmode) | yes |  | The level of DDoS protection that applies to web ACLs associated with Application Load Balancers. `ACTIVE_UNDER_DDOS` protection is enabled by default whenever a web ACL is associated with an Application Load Balancer. In the event that an Application Load Balancer experiences high-load conditions or suspected DDoS attacks, the `ACTIVE_UNDER_DDOS` protection automatically rate limits traffic from known low reputation sources without disrupting Application Load Balancer availability. `ALWAYS_ON` protection provides constant, always-on monitoring of known low reputation sources for suspected DDoS attacks. While this provides a higher level of protection, there may be potential impacts on legitimate traffic. |

### OverrideAction

- Kind: structure
- The action to use in the place of the action that results from the rule group evaluation. Set the override action to none to leave the result of the rule group alone. Set it to count to override the result to count only.<br>You can only use this for rule statements that reference a rule group, like `RuleGroupReferenceStatement` and `ManagedRuleGroupStatement`.<br>Note:<br>This option is usually set to none. It does not affect how the rules in the rule group are evaluated. If you want the rules in the rule group to only count matches, do not use this and instead use the rule action override option, with `Count` action, in your rule group reference statement settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Count` | [CountAction](shapes-1.md#countaction) | no |  | Override the rule group evaluation result to count only.<br>Note:<br>This option is usually set to none. It does not affect how the rules in the rule group are evaluated. If you want the rules in the rule group to only count matches, do not use this and instead use the rule action override option, with `Count` action, in your rule group reference statement settings. |
| `None` | [NoneAction](shapes-2.md#noneaction) | no |  | Don't override the rule group evaluation result. This is the most common setting. |

### OversizeHandling

- Kind: enum

| Value | Description |
|---|---|
| `CONTINUE` |  |
| `MATCH` |  |
| `NO_MATCH` |  |

### ParameterExceptionField

- Kind: enum

| Value | Description |
|---|---|
| `WEB_ACL` |  |
| `RULE_GROUP` |  |
| `REGEX_PATTERN_SET` |  |
| `IP_SET` |  |
| `MANAGED_RULE_SET` |  |
| `RULE` |  |
| `EXCLUDED_RULE` |  |
| `STATEMENT` |  |
| `BYTE_MATCH_STATEMENT` |  |
| `SQLI_MATCH_STATEMENT` |  |
| `XSS_MATCH_STATEMENT` |  |
| `SIZE_CONSTRAINT_STATEMENT` |  |
| `GEO_MATCH_STATEMENT` |  |
| `RATE_BASED_STATEMENT` |  |
| `RULE_GROUP_REFERENCE_STATEMENT` |  |
| `REGEX_PATTERN_REFERENCE_STATEMENT` |  |
| `IP_SET_REFERENCE_STATEMENT` |  |
| `MANAGED_RULE_SET_STATEMENT` |  |
| `LABEL_MATCH_STATEMENT` |  |
| `AND_STATEMENT` |  |
| `OR_STATEMENT` |  |
| `NOT_STATEMENT` |  |
| `IP_ADDRESS` |  |
| `IP_ADDRESS_VERSION` |  |
| `FIELD_TO_MATCH` |  |
| `TEXT_TRANSFORMATION` |  |
| `SINGLE_QUERY_ARGUMENT` |  |
| `SINGLE_HEADER` |  |
| `DEFAULT_ACTION` |  |
| `RULE_ACTION` |  |
| `ENTITY_LIMIT` |  |
| `OVERRIDE_ACTION` |  |
| `SCOPE_VALUE` |  |
| `RESOURCE_ARN` |  |
| `RESOURCE_TYPE` |  |
| `TAGS` |  |
| `TAG_KEYS` |  |
| `METRIC_NAME` |  |
| `FIREWALL_MANAGER_STATEMENT` |  |
| `FALLBACK_BEHAVIOR` |  |
| `POSITION` |  |
| `FORWARDED_IP_CONFIG` |  |
| `IP_SET_FORWARDED_IP_CONFIG` |  |
| `HEADER_NAME` |  |
| `CUSTOM_REQUEST_HANDLING` |  |
| `RESPONSE_CONTENT_TYPE` |  |
| `CUSTOM_RESPONSE` |  |
| `CUSTOM_RESPONSE_BODY` |  |
| `JSON_MATCH_PATTERN` |  |
| `JSON_MATCH_SCOPE` |  |
| `BODY_PARSING_FALLBACK_BEHAVIOR` |  |
| `LOGGING_FILTER` |  |
| `FILTER_CONDITION` |  |
| `EXPIRE_TIMESTAMP` |  |
| `CHANGE_PROPAGATION_STATUS` |  |
| `ASSOCIABLE_RESOURCE` |  |
| `LOG_DESTINATION` |  |
| `MANAGED_RULE_GROUP_CONFIG` |  |
| `PAYLOAD_TYPE` |  |
| `HEADER_MATCH_PATTERN` |  |
| `COOKIE_MATCH_PATTERN` |  |
| `MAP_MATCH_SCOPE` |  |
| `OVERSIZE_HANDLING` |  |
| `CHALLENGE_CONFIG` |  |
| `TOKEN_DOMAIN` |  |
| `ATP_RULE_SET_RESPONSE_INSPECTION` |  |
| `ASSOCIATED_RESOURCE_TYPE` |  |
| `SCOPE_DOWN` |  |
| `CUSTOM_KEYS` |  |
| `ACP_RULE_SET_RESPONSE_INSPECTION` |  |
| `DATA_PROTECTION_CONFIG` |  |
| `LOW_REPUTATION_MODE` |  |
| `MONETIZATION_CONFIG` |  |
| `WALLET_ADDRESS` |  |
| `PRICE_AMOUNT` |  |
| `PAYMENT_NETWORK` |  |
| `PRE_PARSE_TEXT_TRANSFORMATION` |  |
| `CHALLENGE_JAVASCRIPT_SDK_INJECTION_CONFIG` |  |
| `BEDROCK_GUARDRAILS` |  |
| `ROLE_ARN` |  |

### PasswordField

- Kind: structure
- The name of the field in the request payload that contains your customer's password.<br>This data type is used in the `RequestInspection` and `RequestInspectionACFP` data types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | yes | length 1..512; pattern `\S` | The name of the password field.<br>How you specify this depends on the request inspection payload type.<br>- For JSON payloads, specify the field name in JSON pointer syntax. For information about the JSON Pointer syntax, see the Internet Engineering Task Force (IETF) documentation [JavaScript Object Notation (JSON) Pointer](https://tools.ietf.org/html/rfc6901).<br>For example, for the JSON payload `{ "form": { "password": "THE_PASSWORD" } }`, the password field specification is `/form/password`.<br>- For form encoded payload types, use the HTML form names.<br>For example, for an HTML form with the input element named `password1`, the password field specification is `password1`. |

### PathStatistics

- Kind: structure
- Statistics about bot traffic to a specific URI path, including the path, request count, percentage of total traffic, and the top bots accessing that path.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Source` | [FilterSource](shapes-1.md#filtersource) | no |  | Information about the bot filter that was applied to generate these statistics. This field is only populated when you filter by bot category, organization, or name. |
| `Path` | string | yes | length 1..512 | The URI path. For example, `/api/` or `/api/v1/users`. |
| `RequestCount` | long | yes | range 0..; model default `0` | The number of requests to this path within the specified time window. |
| `Percentage` | double | yes | range 0.0..100.0; model default `0` | The percentage of total requests that were made to this path. |
| `TopBots` | list<[BotStatistics](shapes-1.md#botstatistics)> | no |  | The list of top bots accessing this path, ordered by request count. The number of bots included is determined by the `NumberOfTopTrafficBotsPerPath` parameter in the request. |

### PayloadType

- Kind: enum

| Value | Description |
|---|---|
| `JSON` |  |
| `FORM_ENCODED` |  |

### PaymentNetwork

- Kind: structure
- A blockchain payment network configuration for receiving AI bot monetization payments. Specifies the blockchain chain, your wallet address on that chain, and the price per request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Chain` | [BlockchainChain](shapes-1.md#blockchainchain) | yes |  | The blockchain network for receiving payments. Production networks: `BASE` (Base mainnet), `SOLANA` (Solana mainnet). Test networks: `BASE_SEPOLIA` (Base Sepolia testnet), `SOLANA_DEVNET` (Solana Devnet). |
| `WalletAddress` | string | yes | length 26..44; pattern `\S` | Your wallet address on the specified blockchain where payments are sent. For EVM chains (Base, Base Sepolia), provide a valid Ethereum address (42 characters including 0x prefix). For Solana chains, provide a valid Base58-encoded public key (32-44 characters).<br>For EVM addresses, WAF performs EIP-55 checksum validation for typo detection when the address uses a mix of lower and upper case letters. You can bypass this validation by providing the address in all lowercase or all uppercase. |
| `Prices` | list<[Price](shapes-2.md#price)> | yes | length 1..1 | The price configuration for this payment network. Currently supports a single price entry in USDC. |

### PhoneNumberField

- Kind: structure
- The name of a field in the request payload that contains part or all of your customer's primary phone number.<br>This data type is used in the `RequestInspectionACFP` data type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | yes | length 1..512; pattern `\S` | The name of a single primary phone number field.<br>How you specify the phone number fields depends on the request inspection payload type.<br>- For JSON payloads, specify the field identifiers in JSON pointer syntax. For information about the JSON Pointer syntax, see the Internet Engineering Task Force (IETF) documentation [JavaScript Object Notation (JSON) Pointer](https://tools.ietf.org/html/rfc6901).<br>For example, for the JSON payload `{ "form": { "primaryphoneline1": "THE_PHONE1", "primaryphoneline2": "THE_PHONE2", "primaryphoneline3": "THE_PHONE3" } }`, the phone number field identifiers are `/form/primaryphoneline1`, `/form/primaryphoneline2`, and `/form/primaryphoneline3`.<br>- For form encoded payload types, use the HTML form names.<br>For example, for an HTML form with input elements named `primaryphoneline1`, `primaryphoneline2`, and `primaryphoneline3`, the phone number field identifiers are `primaryphoneline1`, `primaryphoneline2`, and `primaryphoneline3`. |

### Platform

- Kind: enum

| Value | Description |
|---|---|
| `IOS` |  |
| `ANDROID` |  |

### PositionalConstraint

- Kind: enum

| Value | Description |
|---|---|
| `EXACTLY` |  |
| `STARTS_WITH` |  |
| `ENDS_WITH` |  |
| `CONTAINS` |  |
| `CONTAINS_WORD` |  |

### PreParseTextTransformation

- Kind: structure
- A pre-parse text transformation that normalizes the raw query string before WAF parses it into individual query arguments. Pre-parse text transformations are only supported when `FieldToMatch` is `SingleQueryArgument` or `AllQueryArguments`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Priority` | integer | yes | range 0..; model default `0` | Sets the relative processing order for the pre-parse text transformations that you define. WAF processes all transformations, from lowest priority value to highest, before inspecting the transformed content. |
| `Type` | [PreParseTextTransformationType](shapes-2.md#preparsetexttransformationtype) | yes |  | The type of pre-parse text transformation to apply to the raw query string. |

### PreParseTextTransformationType

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `URL_DECODE` |  |
| `URL_DECODE_UNI` |  |
| `COMBINE_DUPLICATE_QUERY_ARGS_BY_COMMA` |  |
| `REPLACE_SEMICOLONS_WITH_AMPERSANDS` |  |

### Price

- Kind: structure
- The price per request for a payment network, specifying the amount and cryptocurrency.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Amount` | string | yes | length 1..13; pattern `^([1-9][0-9]*(\.[0-9]{1,3})?\|0\.([1-9][0-9]{0,2}\|0[1-9][0-9]?\|00[1-9]))$` | The price per request as a decimal string in the specified currency. Minimum: 0.001. Maximum: 999999999.999. Supports up to 3 decimal places. |
| `Currency` | [CryptoCurrency](shapes-1.md#cryptocurrency) | yes |  | The cryptocurrency for payment. Currently only `USDC` is supported. |

### QueryString

- Kind: structure
- Inspect the query string of the web request. This is the part of a URL that appears after a `?` character, if any.<br>This is used in the FieldToMatch specification for some web request component types.<br>JSON specification: `"QueryString": {}`

(no members)

### RankingSortBy

- Kind: enum

| Value | Description |
|---|---|
| `REVENUE` |  |
| `PERCENTAGE` |  |
| `NAME` |  |

### RankingStatisticType

- Kind: enum

| Value | Description |
|---|---|
| `TOP_SOURCES_BY_REVENUE` |  |
| `TOP_PATHS_BY_REVENUE` |  |

### RateBasedStatementAggregateKeyType

- Kind: enum

| Value | Description |
|---|---|
| `IP` |  |
| `FORWARDED_IP` |  |
| `CUSTOM_KEYS` |  |
| `CONSTANT` |  |

### RateBasedStatementCustomKey

- Kind: structure
- Specifies a single custom aggregate key for a rate-base rule.<br>Note:<br>Web requests that are missing any of the components specified in the aggregation keys are omitted from the rate-based rule evaluation and handling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Header` | [RateLimitHeader](shapes-2.md#ratelimitheader) | no |  | Use the value of a header in the request as an aggregate key. Each distinct value in the header contributes to the aggregation instance. If you use a single header as your custom key, then each value fully defines an aggregation instance. |
| `Cookie` | [RateLimitCookie](shapes-2.md#ratelimitcookie) | no |  | Use the value of a cookie in the request as an aggregate key. Each distinct value in the cookie contributes to the aggregation instance. If you use a single cookie as your custom key, then each value fully defines an aggregation instance. |
| `QueryArgument` | [RateLimitQueryArgument](shapes-2.md#ratelimitqueryargument) | no |  | Use the specified query argument as an aggregate key. Each distinct value for the named query argument contributes to the aggregation instance. If you use a single query argument as your custom key, then each value fully defines an aggregation instance. |
| `QueryString` | [RateLimitQueryString](shapes-2.md#ratelimitquerystring) | no |  | Use the request's query string as an aggregate key. Each distinct string contributes to the aggregation instance. If you use just the query string as your custom key, then each string fully defines an aggregation instance. |
| `HTTPMethod` | [RateLimitHTTPMethod](shapes-2.md#ratelimithttpmethod) | no |  | Use the request's HTTP method as an aggregate key. Each distinct HTTP method contributes to the aggregation instance. If you use just the HTTP method as your custom key, then each method fully defines an aggregation instance. |
| `ForwardedIP` | [RateLimitForwardedIP](shapes-2.md#ratelimitforwardedip) | no |  | Use the first IP address in an HTTP header as an aggregate key. Each distinct forwarded IP address contributes to the aggregation instance.<br>When you specify an IP or forwarded IP in the custom key settings, you must also specify at least one other key to use. You can aggregate on only the forwarded IP address by specifying `FORWARDED_IP` in your rate-based statement's `AggregateKeyType`.<br>With this option, you must specify the header to use in the rate-based rule's `ForwardedIPConfig` property. |
| `IP` | [RateLimitIP](shapes-2.md#ratelimitip) | no |  | Use the request's originating IP address as an aggregate key. Each distinct IP address contributes to the aggregation instance.<br>When you specify an IP or forwarded IP in the custom key settings, you must also specify at least one other key to use. You can aggregate on only the IP address by specifying `IP` in your rate-based statement's `AggregateKeyType`. |
| `LabelNamespace` | [RateLimitLabelNamespace](shapes-2.md#ratelimitlabelnamespace) | no |  | Use the specified label namespace as an aggregate key. Each distinct fully qualified label name that has the specified label namespace contributes to the aggregation instance. If you use just one label namespace as your custom key, then each label name fully defines an aggregation instance.<br>This uses only labels that have been added to the request by rules that are evaluated before this rate-based rule in the web ACL.<br>For information about label namespaces and names, see [Label syntax and naming requirements](https://docs.aws.amazon.com/waf/latest/developerguide/waf-rule-label-requirements.html) in the WAF Developer Guide. |
| `UriPath` | [RateLimitUriPath](shapes-2.md#ratelimituripath) | no |  | Use the request's URI path as an aggregate key. Each distinct URI path contributes to the aggregation instance. If you use just the URI path as your custom key, then each URI path fully defines an aggregation instance. |
| `JA3Fingerprint` | [RateLimitJA3Fingerprint](shapes-2.md#ratelimitja3fingerprint) | no |  | Use the request's JA3 fingerprint as an aggregate key. If you use a single JA3 fingerprint as your custom key, then each value fully defines an aggregation instance. |
| `JA4Fingerprint` | [RateLimitJA4Fingerprint](shapes-2.md#ratelimitja4fingerprint) | no |  | Use the request's JA4 fingerprint as an aggregate key. If you use a single JA4 fingerprint as your custom key, then each value fully defines an aggregation instance. |
| `ASN` | [RateLimitAsn](shapes-2.md#ratelimitasn) | no |  | Use an Autonomous System Number (ASN) derived from the request's originating or forwarded IP address as an aggregate key. Each distinct ASN contributes to the aggregation instance. |

### RateBasedStatementManagedKeysIPSet

- Kind: structure
- The set of IP addresses that are currently blocked for a RateBasedStatement. This is only available for rate-based rules that aggregate on just the IP address, with the `AggregateKeyType` set to `IP` or `FORWARDED_IP`.<br>A rate-based rule applies its rule action to requests from IP addresses that are in the rule's managed keys list and that match the rule's scope-down statement. When a rule has no scope-down statement, it applies the action to all requests from the IP addresses that are in the list. The rule applies its rule action to rate limit the matching requests. The action is usually Block but it can be any valid rule action except for Allow.<br>The maximum number of IP addresses that can be rate limited by a single rate-based rule instance is 10,000. If more than 10,000 addresses exceed the rate limit, WAF limits those with the highest rates.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IPAddressVersion` | [IPAddressVersion](shapes-1.md#ipaddressversion) | no |  | The version of the IP addresses, either `IPV4` or `IPV6`. |
| `Addresses` | list<string> | no |  | The IP addresses that are currently blocked. |

### RateLimitAsn

- Kind: structure
- Specifies an Autonomous System Number (ASN) derived from the request's originating or forwarded IP address as an aggregate key for a rate-based rule. Each distinct ASN contributes to the aggregation instance. If you use a single ASN as your custom key, then each ASN fully defines an aggregation instance.

(no members)

### RateLimitCookie

- Kind: structure
- Specifies a cookie as an aggregate key for a rate-based rule. Each distinct value in the cookie contributes to the aggregation instance. If you use a single cookie as your custom key, then each value fully defines an aggregation instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..64; pattern `\S` | The name of the cookie to use. |
| `TextTransformations` | list<[TextTransformation](shapes-2.md#texttransformation)> | yes | length 1.. | Text transformations eliminate some of the unusual formatting that attackers use in web requests in an effort to bypass detection. Text transformations are used in rule match statements, to transform the `FieldToMatch` request component before inspecting it, and they're used in rate-based rule statements, to transform request components before using them as custom aggregation keys. If you specify one or more transformations to apply, WAF performs all transformations on the specified content, starting from the lowest priority setting, and then uses the transformed component contents. |

### RateLimitForwardedIP

- Kind: structure
- Specifies the first IP address in an HTTP header as an aggregate key for a rate-based rule. Each distinct forwarded IP address contributes to the aggregation instance.<br>This setting is used only in the `RateBasedStatementCustomKey` specification of a rate-based rule statement. When you specify an IP or forwarded IP in the custom key settings, you must also specify at least one other key to use. You can aggregate on only the forwarded IP address by specifying `FORWARDED_IP` in your rate-based statement's `AggregateKeyType`.<br>This data type supports using the forwarded IP address in the web request aggregation for a rate-based rule, in `RateBasedStatementCustomKey`. The JSON specification for using the forwarded IP address doesn't explicitly use this data type.<br>JSON specification: `"ForwardedIP": {}`<br>When you use this specification, you must also configure the forwarded IP address in the rate-based statement's `ForwardedIPConfig`.

(no members)

### RateLimitHTTPMethod

- Kind: structure
- Specifies the request's HTTP method as an aggregate key for a rate-based rule. Each distinct HTTP method contributes to the aggregation instance. If you use just the HTTP method as your custom key, then each method fully defines an aggregation instance.<br>JSON specification: `"RateLimitHTTPMethod": {}`

(no members)

### RateLimitHeader

- Kind: structure
- Specifies a header as an aggregate key for a rate-based rule. Each distinct value in the header contributes to the aggregation instance. If you use a single header as your custom key, then each value fully defines an aggregation instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..64; pattern `\S` | The name of the header to use. |
| `TextTransformations` | list<[TextTransformation](shapes-2.md#texttransformation)> | yes | length 1.. | Text transformations eliminate some of the unusual formatting that attackers use in web requests in an effort to bypass detection. Text transformations are used in rule match statements, to transform the `FieldToMatch` request component before inspecting it, and they're used in rate-based rule statements, to transform request components before using them as custom aggregation keys. If you specify one or more transformations to apply, WAF performs all transformations on the specified content, starting from the lowest priority setting, and then uses the transformed component contents. |

### RateLimitIP

- Kind: structure
- Specifies the IP address in the web request as an aggregate key for a rate-based rule. Each distinct IP address contributes to the aggregation instance.<br>This setting is used only in the `RateBasedStatementCustomKey` specification of a rate-based rule statement. To use this in the custom key settings, you must specify at least one other key to use, along with the IP address. To aggregate on only the IP address, in your rate-based statement's `AggregateKeyType`, specify `IP`.<br>JSON specification: `"RateLimitIP": {}`

(no members)

### RateLimitJA3Fingerprint

- Kind: structure
- Use the request's JA3 fingerprint derived from the TLS Client Hello of an incoming request as an aggregate key. If you use a single JA3 fingerprint as your custom key, then each value fully defines an aggregation instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FallbackBehavior` | [FallbackBehavior](shapes-1.md#fallbackbehavior) | yes |  | The match status to assign to the web request if there is insufficient TSL Client Hello information to compute the JA3 fingerprint.<br>You can specify the following fallback behaviors:<br>- `MATCH` - Treat the web request as matching the rule statement. WAF applies the rule action to the request.<br>- `NO_MATCH` - Treat the web request as not matching the rule statement. |

### RateLimitJA4Fingerprint

- Kind: structure
- Use the request's JA4 fingerprint derived from the TLS Client Hello of an incoming request as an aggregate key. If you use a single JA4 fingerprint as your custom key, then each value fully defines an aggregation instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FallbackBehavior` | [FallbackBehavior](shapes-1.md#fallbackbehavior) | yes |  | The match status to assign to the web request if there is insufficient TSL Client Hello information to compute the JA4 fingerprint.<br>You can specify the following fallback behaviors:<br>- `MATCH` - Treat the web request as matching the rule statement. WAF applies the rule action to the request.<br>- `NO_MATCH` - Treat the web request as not matching the rule statement. |

### RateLimitLabelNamespace

- Kind: structure
- Specifies a label namespace to use as an aggregate key for a rate-based rule. Each distinct fully qualified label name that has the specified label namespace contributes to the aggregation instance. If you use just one label namespace as your custom key, then each label name fully defines an aggregation instance.<br>This uses only labels that have been added to the request by rules that are evaluated before this rate-based rule in the web ACL.<br>For information about label namespaces and names, see [Label syntax and naming requirements](https://docs.aws.amazon.com/waf/latest/developerguide/waf-rule-label-requirements.html) in the WAF Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Namespace` | string | yes | length 1..1024; pattern `^[0-9A-Za-z_\-:]+:$` | The namespace to use for aggregation. |

### RateLimitQueryArgument

- Kind: structure
- Specifies a query argument in the request as an aggregate key for a rate-based rule. Each distinct value for the named query argument contributes to the aggregation instance. If you use a single query argument as your custom key, then each value fully defines an aggregation instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..64; pattern `\S` | The name of the query argument to use. |
| `TextTransformations` | list<[TextTransformation](shapes-2.md#texttransformation)> | yes | length 1.. | Text transformations eliminate some of the unusual formatting that attackers use in web requests in an effort to bypass detection. Text transformations are used in rule match statements, to transform the `FieldToMatch` request component before inspecting it, and they're used in rate-based rule statements, to transform request components before using them as custom aggregation keys. If you specify one or more transformations to apply, WAF performs all transformations on the specified content, starting from the lowest priority setting, and then uses the transformed component contents. |

### RateLimitQueryString

- Kind: structure
- Specifies the request's query string as an aggregate key for a rate-based rule. Each distinct string contributes to the aggregation instance. If you use just the query string as your custom key, then each string fully defines an aggregation instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TextTransformations` | list<[TextTransformation](shapes-2.md#texttransformation)> | yes | length 1.. | Text transformations eliminate some of the unusual formatting that attackers use in web requests in an effort to bypass detection. Text transformations are used in rule match statements, to transform the `FieldToMatch` request component before inspecting it, and they're used in rate-based rule statements, to transform request components before using them as custom aggregation keys. If you specify one or more transformations to apply, WAF performs all transformations on the specified content, starting from the lowest priority setting, and then uses the transformed component contents. |

### RateLimitUriPath

- Kind: structure
- Specifies the request's URI path as an aggregate key for a rate-based rule. Each distinct URI path contributes to the aggregation instance. If you use just the URI path as your custom key, then each URI path fully defines an aggregation instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TextTransformations` | list<[TextTransformation](shapes-2.md#texttransformation)> | yes | length 1.. | Text transformations eliminate some of the unusual formatting that attackers use in web requests in an effort to bypass detection. Text transformations are used in rule match statements, to transform the `FieldToMatch` request component before inspecting it, and they're used in rate-based rule statements, to transform request components before using them as custom aggregation keys. If you specify one or more transformations to apply, WAF performs all transformations on the specified content, starting from the lowest priority setting, and then uses the transformed component contents. |

### Regex

- Kind: structure
- A single regular expression. This is used in a RegexPatternSet and also in the configuration for the Amazon Web Services Managed Rules rule group `AWSManagedRulesAntiDDoSRuleSet`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegexString` | string | no | length 1..512; pattern `.*` | The string representing the regular expression. WAF enforces a quota on the maximum number of characters in a regex pattern. For the current limit, see [WAF quotas](https://docs.aws.amazon.com/waf/latest/developerguide/limits.html) in the WAF Developer Guide. |

### RegexMatchStatement

- Kind: structure
- A rule statement used to search web request components for a match against a single regular expression.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegexString` | string | yes | length 1..512; pattern `.*` | The string representing the regular expression. WAF enforces a quota on the maximum number of characters in a regex pattern. For the current limit, see [WAF quotas](https://docs.aws.amazon.com/waf/latest/developerguide/limits.html) in the WAF Developer Guide. |
| `FieldToMatch` | [FieldToMatch](shapes-2.md#fieldtomatch) | yes |  | The part of the web request that you want WAF to inspect. |
| `TextTransformations` | list<[TextTransformation](shapes-2.md#texttransformation)> | yes | length 1.. | Text transformations eliminate some of the unusual formatting that attackers use in web requests in an effort to bypass detection. Text transformations are used in rule match statements, to transform the `FieldToMatch` request component before inspecting it, and they're used in rate-based rule statements, to transform request components before using them as custom aggregation keys. If you specify one or more transformations to apply, WAF performs all transformations on the specified content, starting from the lowest priority setting, and then uses the transformed component contents. |
| `PreParseTextTransformations` | list<[PreParseTextTransformation](shapes-2.md#preparsetexttransformation)> | no |  | Pre-parse text transformations normalize the raw query string before WAF parses it into individual query arguments. They are applied before the standard text transformations. Pre-parse text transformations are only supported when `FieldToMatch` is `SingleQueryArgument` or `AllQueryArguments`. You can specify up to 10 pre-parse text transformations per rule statement. |

### RegexPatternSet

- Kind: structure
- Contains one or more regular expressions.<br>WAF assigns an ARN to each `RegexPatternSet` that you create. To use a set in a rule, you provide the ARN to the Rule statement RegexPatternSetReferenceStatement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..128; pattern `^[\w\-]+$` | The name of the set. You cannot change the name after you create the set. |
| `Id` | string | no | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A unique identifier for the set. This ID is returned in the responses to create and list commands. You provide it to operations like update and delete. |
| `ARN` | string | no | length 20..2048; pattern `\S` | The Amazon Resource Name (ARN) of the entity. |
| `Description` | string | no | length 1..256; pattern `^[\w+=:#@/\-,\.][\w+=:#@/\-,\.\s]+[\w+=:#@/\-,\.]$` | A description of the set that helps with identification. |
| `RegularExpressionList` | list<[Regex](shapes-2.md#regex)> | no |  | The regular expression patterns in the set. |

### RegexPatternSetReferenceStatement

- Kind: structure
- A rule statement used to search web request components for matches with regular expressions. To use this, create a RegexPatternSet that specifies the expressions that you want to detect, then use the ARN of that set in this statement. A web request matches the pattern set rule statement if the request component matches any of the patterns in the set. To create a regex pattern set, see CreateRegexPatternSet.<br>Each regex pattern set rule statement references a regex pattern set. You create and maintain the set independent of your rules. This allows you to use the single set in multiple rules. When you update the referenced set, WAF automatically updates all rules that reference it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ARN` | string | yes | length 20..2048; pattern `\S` | The Amazon Resource Name (ARN) of the RegexPatternSet that this statement references. |
| `FieldToMatch` | [FieldToMatch](shapes-2.md#fieldtomatch) | yes |  | The part of the web request that you want WAF to inspect. |
| `TextTransformations` | list<[TextTransformation](shapes-2.md#texttransformation)> | yes | length 1.. | Text transformations eliminate some of the unusual formatting that attackers use in web requests in an effort to bypass detection. Text transformations are used in rule match statements, to transform the `FieldToMatch` request component before inspecting it, and they're used in rate-based rule statements, to transform request components before using them as custom aggregation keys. If you specify one or more transformations to apply, WAF performs all transformations on the specified content, starting from the lowest priority setting, and then uses the transformed component contents. |
| `PreParseTextTransformations` | list<[PreParseTextTransformation](shapes-2.md#preparsetexttransformation)> | no |  | Pre-parse text transformations normalize the raw query string before WAF parses it into individual query arguments. They are applied before the standard text transformations. Pre-parse text transformations are only supported when `FieldToMatch` is `SingleQueryArgument` or `AllQueryArguments`. You can specify up to 10 pre-parse text transformations per rule statement. |

### RegexPatternSetSummary

- Kind: structure
- High-level information about a RegexPatternSet, returned by operations like create and list. This provides information like the ID, that you can use to retrieve and manage a `RegexPatternSet`, and the ARN, that you provide to the RegexPatternSetReferenceStatement to use the pattern set in a Rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..128; pattern `^[\w\-]+$` | The name of the data type instance. You cannot change the name after you create the instance. |
| `Id` | string | no | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A unique identifier for the set. This ID is returned in the responses to create and list commands. You provide it to operations like update and delete. |
| `Description` | string | no | length 1..256; pattern `^[\w+=:#@/\-,\.][\w+=:#@/\-,\.\s]+[\w+=:#@/\-,\.]$` | A description of the set that helps with identification. |
| `LockToken` | string | no | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A token used for optimistic locking. WAF returns a token to your `get` and `list` requests, to mark the state of the entity at the time of the request. To make changes to the entity associated with the token, you provide the token to operations like `update` and `delete`. WAF uses the token to ensure that no changes have been made to the entity since you last retrieved it. If a change has been made, the update fails with a `WAFOptimisticLockException`. If this happens, perform another `get`, and use the new token returned by that operation. |
| `ARN` | string | no | length 20..2048; pattern `\S` | The Amazon Resource Name (ARN) of the entity. |

### RelatedEvent

- Kind: structure
- An API security event that an event actor is associated with.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EventId` | string | no | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | The unique identifier of the event. You provide this to GetEvent to retrieve the details of the event. |
| `StartTime` | timestamp | no |  | The time when the event started. |
| `Label` | string | no | length 1..1024; pattern `^[0-9A-Za-z_\-:]+$` | The fully qualified name of the label that WAF assigned to the event. |
| `Category` | string | no | length 1..128; pattern `\S` | The API security threat category of the event. For example, `API2:2023`. |
| `Confidence` | [Confidence](shapes-1.md#confidence) | no |  | The confidence level of the event detection: `LOW`, `MEDIUM`, or `HIGH`. |
| `ApiPatterns` | list<[ApiPattern](shapes-1.md#apipattern)> | no | length 0..20 | The API patterns that the event involves. |

### ReleaseSummary

- Kind: structure
- High level information for an SDK release.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReleaseVersion` | string | no | length 1..64; pattern `^[\w#:\.\-/]+$` | The release version. |
| `Timestamp` | timestamp | no |  | The timestamp of the release. |

### RequestBodyAssociatedResourceTypeConfig

- Kind: structure
- Customizes the maximum size of the request body that your protected Application Load Balancer, CloudFront, API Gateway, Amazon Cognito, App Runner, Verified Access, and Elastic Load Balancing for Envoy resources forward to WAF for inspection. The default size is 8 KB (8,192 bytes) for Application Load Balancer and 16 KB (16,384 bytes) for the other resource types. You can change the setting for any of the available resource types.<br>Note:<br>You are charged additional fees when your protected resources forward body sizes that are larger than the default. For more information, see [WAF Pricing](http://aws.amazon.com/waf/pricing/).<br>Example JSON: `{ "API_GATEWAY": "KB_48", "APP_RUNNER_SERVICE": "KB_32", "APPLICATION_LOAD_BALANCER": "KB_16" }`<br>For AppSync, the limit is fixed at 8 KB (8,192 bytes).<br>This is used in the `AssociationConfig` of the web ACL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultSizeInspectionLimit` | [SizeInspectionLimit](shapes-2.md#sizeinspectionlimit) | yes |  | Specifies the maximum size of the web request body component that an associated Application Load Balancer, CloudFront, API Gateway, Amazon Cognito, App Runner, Verified Access, or Elastic Load Balancing for Envoy resource should send to WAF for inspection. This applies to statements in the web ACL that inspect the body or JSON body.<br>You can specify `KB_8` only for Application Load Balancer, with the `APPLICATION_LOAD_BALANCER` resource type.<br>Default: `8 KB (8,192 bytes)` for Application Load Balancer and `16 KB (16,384 bytes)` for the other resource types |

### RequestInspection

- Kind: structure
- The criteria for inspecting login requests, used by the ATP rule group to validate credentials usage.<br>This is part of the `AWSManagedRulesATPRuleSet` configuration in `ManagedRuleGroupConfig`.<br>In these settings, you specify how your application accepts login attempts by providing the request payload type and the names of the fields within the request body where the username and password are provided.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PayloadType` | [PayloadType](shapes-2.md#payloadtype) | yes |  | The payload type for your login endpoint, either JSON or form encoded. |
| `UsernameField` | [UsernameField](shapes-2.md#usernamefield) | yes |  | The name of the field in the request payload that contains your customer's username.<br>How you specify this depends on the request inspection payload type.<br>- For JSON payloads, specify the field name in JSON pointer syntax. For information about the JSON Pointer syntax, see the Internet Engineering Task Force (IETF) documentation [JavaScript Object Notation (JSON) Pointer](https://tools.ietf.org/html/rfc6901).<br>For example, for the JSON payload `{ "form": { "username": "THE_USERNAME" } }`, the username field specification is `/form/username`.<br>- For form encoded payload types, use the HTML form names.<br>For example, for an HTML form with the input element named `username1`, the username field specification is `username1` |
| `PasswordField` | [PasswordField](shapes-2.md#passwordfield) | yes |  | The name of the field in the request payload that contains your customer's password.<br>How you specify this depends on the request inspection payload type.<br>- For JSON payloads, specify the field name in JSON pointer syntax. For information about the JSON Pointer syntax, see the Internet Engineering Task Force (IETF) documentation [JavaScript Object Notation (JSON) Pointer](https://tools.ietf.org/html/rfc6901).<br>For example, for the JSON payload `{ "form": { "password": "THE_PASSWORD" } }`, the password field specification is `/form/password`.<br>- For form encoded payload types, use the HTML form names.<br>For example, for an HTML form with the input element named `password1`, the password field specification is `password1`. |

### RequestInspectionACFP

- Kind: structure
- The criteria for inspecting account creation requests, used by the ACFP rule group to validate and track account creation attempts.<br>This is part of the `AWSManagedRulesACFPRuleSet` configuration in `ManagedRuleGroupConfig`.<br>In these settings, you specify how your application accepts account creation attempts by providing the request payload type and the names of the fields within the request body where the username, password, email, and primary address and phone number fields are provided.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PayloadType` | [PayloadType](shapes-2.md#payloadtype) | yes |  | The payload type for your account creation endpoint, either JSON or form encoded. |
| `UsernameField` | [UsernameField](shapes-2.md#usernamefield) | no |  | The name of the field in the request payload that contains your customer's username.<br>How you specify this depends on the request inspection payload type.<br>- For JSON payloads, specify the field name in JSON pointer syntax. For information about the JSON Pointer syntax, see the Internet Engineering Task Force (IETF) documentation [JavaScript Object Notation (JSON) Pointer](https://tools.ietf.org/html/rfc6901).<br>For example, for the JSON payload `{ "form": { "username": "THE_USERNAME" } }`, the username field specification is `/form/username`.<br>- For form encoded payload types, use the HTML form names.<br>For example, for an HTML form with the input element named `username1`, the username field specification is `username1` |
| `PasswordField` | [PasswordField](shapes-2.md#passwordfield) | no |  | The name of the field in the request payload that contains your customer's password.<br>How you specify this depends on the request inspection payload type.<br>- For JSON payloads, specify the field name in JSON pointer syntax. For information about the JSON Pointer syntax, see the Internet Engineering Task Force (IETF) documentation [JavaScript Object Notation (JSON) Pointer](https://tools.ietf.org/html/rfc6901).<br>For example, for the JSON payload `{ "form": { "password": "THE_PASSWORD" } }`, the password field specification is `/form/password`.<br>- For form encoded payload types, use the HTML form names.<br>For example, for an HTML form with the input element named `password1`, the password field specification is `password1`. |
| `EmailField` | [EmailField](shapes-1.md#emailfield) | no |  | The name of the field in the request payload that contains your customer's email.<br>How you specify this depends on the request inspection payload type.<br>- For JSON payloads, specify the field name in JSON pointer syntax. For information about the JSON Pointer syntax, see the Internet Engineering Task Force (IETF) documentation [JavaScript Object Notation (JSON) Pointer](https://tools.ietf.org/html/rfc6901).<br>For example, for the JSON payload `{ "form": { "email": "THE_EMAIL" } }`, the email field specification is `/form/email`.<br>- For form encoded payload types, use the HTML form names.<br>For example, for an HTML form with the input element named `email1`, the email field specification is `email1`. |
| `PhoneNumberFields` | list<[PhoneNumberField](shapes-2.md#phonenumberfield)> | no |  | The names of the fields in the request payload that contain your customer's primary phone number.<br>Order the phone number fields in the array exactly as they are ordered in the request payload.<br>How you specify the phone number fields depends on the request inspection payload type.<br>- For JSON payloads, specify the field identifiers in JSON pointer syntax. For information about the JSON Pointer syntax, see the Internet Engineering Task Force (IETF) documentation [JavaScript Object Notation (JSON) Pointer](https://tools.ietf.org/html/rfc6901).<br>For example, for the JSON payload `{ "form": { "primaryphoneline1": "THE_PHONE1", "primaryphoneline2": "THE_PHONE2", "primaryphoneline3": "THE_PHONE3" } }`, the phone number field identifiers are `/form/primaryphoneline1`, `/form/primaryphoneline2`, and `/form/primaryphoneline3`.<br>- For form encoded payload types, use the HTML form names.<br>For example, for an HTML form with input elements named `primaryphoneline1`, `primaryphoneline2`, and `primaryphoneline3`, the phone number field identifiers are `primaryphoneline1`, `primaryphoneline2`, and `primaryphoneline3`. |
| `AddressFields` | list<[AddressField](shapes-1.md#addressfield)> | no |  | The names of the fields in the request payload that contain your customer's primary physical address.<br>Order the address fields in the array exactly as they are ordered in the request payload.<br>How you specify the address fields depends on the request inspection payload type.<br>- For JSON payloads, specify the field identifiers in JSON pointer syntax. For information about the JSON Pointer syntax, see the Internet Engineering Task Force (IETF) documentation [JavaScript Object Notation (JSON) Pointer](https://tools.ietf.org/html/rfc6901).<br>For example, for the JSON payload `{ "form": { "primaryaddressline1": "THE_ADDRESS1", "primaryaddressline2": "THE_ADDRESS2", "primaryaddressline3": "THE_ADDRESS3" } }`, the address field idenfiers are `/form/primaryaddressline1`, `/form/primaryaddressline2`, and `/form/primaryaddressline3`.<br>- For form encoded payload types, use the HTML form names.<br>For example, for an HTML form with input elements named `primaryaddressline1`, `primaryaddressline2`, and `primaryaddressline3`, the address fields identifiers are `primaryaddressline1`, `primaryaddressline2`, and `primaryaddressline3`. |

### ResourceType

- Kind: enum

| Value | Description |
|---|---|
| `APPLICATION_LOAD_BALANCER` |  |
| `API_GATEWAY` |  |
| `APPSYNC` |  |
| `COGNITO_USER_POOL` |  |
| `APP_RUNNER_SERVICE` |  |
| `VERIFIED_ACCESS_INSTANCE` |  |
| `AMPLIFY` |  |
| `AMPLIFY_GEN_3` |  |
| `ELB_PROXY` |  |
| `AGENTCORE_GATEWAY` |  |

### ResponseContentType

- Kind: enum

| Value | Description |
|---|---|
| `TEXT_PLAIN` |  |
| `TEXT_HTML` |  |
| `APPLICATION_JSON` |  |

### ResponseInspection

- Kind: structure
- The criteria for inspecting responses to login requests and account creation requests, used by the ATP and ACFP rule groups to track login and account creation success and failure rates.<br>Note:<br>Response inspection is available only in web ACLs that protect Amazon CloudFront distributions.<br>The rule groups evaluates the responses that your protected resources send back to client login and account creation attempts, keeping count of successful and failed attempts from each IP address and client session. Using this information, the rule group labels and mitigates requests from client sessions and IP addresses with too much suspicious activity in a short amount of time.<br>This is part of the `AWSManagedRulesATPRuleSet` and `AWSManagedRulesACFPRuleSet` configurations in `ManagedRuleGroupConfig`.<br>Enable response inspection by configuring exactly one component of the response to inspect, for example, `Header` or `StatusCode`. You can't configure more than one component for inspection. If you don't configure any of the response inspection options, response inspection is disabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StatusCode` | [ResponseInspectionStatusCode](shapes-2.md#responseinspectionstatuscode) | no |  | Configures inspection of the response status code for success and failure indicators. |
| `Header` | [ResponseInspectionHeader](shapes-2.md#responseinspectionheader) | no |  | Configures inspection of the response header for success and failure indicators. |
| `BodyContains` | [ResponseInspectionBodyContains](shapes-2.md#responseinspectionbodycontains) | no |  | Configures inspection of the response body for success and failure indicators. WAF can inspect the first 65,536 bytes (64 KB) of the response body. |
| `Json` | [ResponseInspectionJson](shapes-2.md#responseinspectionjson) | no |  | Configures inspection of the response JSON for success and failure indicators. WAF can inspect the first 65,536 bytes (64 KB) of the response JSON. |

### ResponseInspectionBodyContains

- Kind: structure
- Configures inspection of the response body. WAF can inspect the first 65,536 bytes (64 KB) of the response body. This is part of the `ResponseInspection` configuration for `AWSManagedRulesATPRuleSet` and `AWSManagedRulesACFPRuleSet`.<br>Note:<br>Response inspection is available only in web ACLs that protect Amazon CloudFront distributions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SuccessStrings` | list<string> | yes | length 1..5 | Strings in the body of the response that indicate a successful login or account creation attempt. To be counted as a success, the string can be anywhere in the body and must be an exact match, including case. Each string must be unique among the success and failure strings.<br>JSON examples: `"SuccessStrings": [ "Login successful" ]` and `"SuccessStrings": [ "Account creation successful", "Welcome to our site!" ]` |
| `FailureStrings` | list<string> | yes | length 1..5 | Strings in the body of the response that indicate a failed login or account creation attempt. To be counted as a failure, the string can be anywhere in the body and must be an exact match, including case. Each string must be unique among the success and failure strings.<br>JSON example: `"FailureStrings": [ "Request failed" ]` |

### ResponseInspectionHeader

- Kind: structure
- Configures inspection of the response header. This is part of the `ResponseInspection` configuration for `AWSManagedRulesATPRuleSet` and `AWSManagedRulesACFPRuleSet`.<br>Note:<br>Response inspection is available only in web ACLs that protect Amazon CloudFront distributions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..200; pattern `\S` | The name of the header to match against. The name must be an exact match, including case.<br>JSON example: `"Name": [ "RequestResult" ]` |
| `SuccessValues` | list<string> | yes | length 1..3 | Values in the response header with the specified name that indicate a successful login or account creation attempt. To be counted as a success, the value must be an exact match, including case. Each value must be unique among the success and failure values.<br>JSON examples: `"SuccessValues": [ "LoginPassed", "Successful login" ]` and `"SuccessValues": [ "AccountCreated", "Successful account creation" ]` |
| `FailureValues` | list<string> | yes | length 1..3 | Values in the response header with the specified name that indicate a failed login or account creation attempt. To be counted as a failure, the value must be an exact match, including case. Each value must be unique among the success and failure values.<br>JSON examples: `"FailureValues": [ "LoginFailed", "Failed login" ]` and `"FailureValues": [ "AccountCreationFailed" ]` |

### ResponseInspectionJson

- Kind: structure
- Configures inspection of the response JSON. WAF can inspect the first 65,536 bytes (64 KB) of the response JSON. This is part of the `ResponseInspection` configuration for `AWSManagedRulesATPRuleSet` and `AWSManagedRulesACFPRuleSet`.<br>Note:<br>Response inspection is available only in web ACLs that protect Amazon CloudFront distributions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | yes | length 1..512; pattern `\S` | The identifier for the value to match against in the JSON. The identifier must be an exact match, including case.<br>JSON examples: `"Identifier": [ "/login/success" ]` and `"Identifier": [ "/sign-up/success" ]` |
| `SuccessValues` | list<string> | yes | length 1..5 | Values for the specified identifier in the response JSON that indicate a successful login or account creation attempt. To be counted as a success, the value must be an exact match, including case. Each value must be unique among the success and failure values.<br>JSON example: `"SuccessValues": [ "True", "Succeeded" ]` |
| `FailureValues` | list<string> | yes | length 1..5 | Values for the specified identifier in the response JSON that indicate a failed login or account creation attempt. To be counted as a failure, the value must be an exact match, including case. Each value must be unique among the success and failure values.<br>JSON example: `"FailureValues": [ "False", "Failed" ]` |

### ResponseInspectionStatusCode

- Kind: structure
- Configures inspection of the response status code. This is part of the `ResponseInspection` configuration for `AWSManagedRulesATPRuleSet` and `AWSManagedRulesACFPRuleSet`.<br>Note:<br>Response inspection is available only in web ACLs that protect Amazon CloudFront distributions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SuccessCodes` | list<integer> | yes | length 1..10 | Status codes in the response that indicate a successful login or account creation attempt. To be counted as a success, the response status code must match one of these. Each code must be unique among the success and failure status codes.<br>JSON example: `"SuccessCodes": [ 200, 201 ]` |
| `FailureCodes` | list<integer> | yes | length 1..10 | Status codes in the response that indicate a failed login or account creation attempt. To be counted as a failure, the response status code must match one of these. Each code must be unique among the success and failure status codes.<br>JSON example: `"FailureCodes": [ 400, 404 ]` |

### RevenueBreakdown

- Kind: structure
- A summary of AI bot monetization revenue, including total revenue, revenue by verification tier, and request counts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TotalAmount` | string | no |  | The total revenue amount in the specified currency. |
| `VerifiedAmount` | string | no |  | The revenue amount from verified AI bots. |
| `UnverifiedAmount` | string | no |  | The revenue amount from unverified AI bots. |
| `Currency` | [Currency](shapes-1.md#currency) | no |  | The currency of the revenue amounts. |
| `TotalSettled` | long | no | range 0..; model default `0` | The total number of successfully settled payment transactions. |
| `TotalMonetizeServed` | long | no | range 0..; model default `0` | The total number of HTTP 402 Payment Required responses served to AI agents. |

### RevenuePathStatistics

- Kind: structure
- Revenue statistics for a single content path, including the path, revenue amount, and request count.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Path` | string | yes | length 1..512 | The URI path. |
| `Percentage` | double | yes | range 0.0..100.0; model default `0` | The percentage of total revenue from this path. |
| `Amount` | string | yes |  | The total revenue amount from this path in the specified currency. |
| `RequestCount` | long | yes | range 0..; model default `0` | The number of monetized requests to this path. |

### RuleAction

- Kind: structure
- The action that WAF should take on a web request when it matches a rule's statement. Settings at the web ACL level can override the rule action setting.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Block` | [BlockAction](shapes-1.md#blockaction) | no |  | Instructs WAF to block the web request. |
| `Allow` | [AllowAction](shapes-1.md#allowaction) | no |  | Instructs WAF to allow the web request. |
| `Count` | [CountAction](shapes-1.md#countaction) | no |  | Instructs WAF to count the web request and then continue evaluating the request using the remaining rules in the web ACL. |
| `Captcha` | [CaptchaAction](shapes-1.md#captchaaction) | no |  | Instructs WAF to run a `CAPTCHA` check against the web request. |
| `Challenge` | [ChallengeAction](shapes-1.md#challengeaction) | no |  | Instructs WAF to run a `Challenge` check against the web request. |
| `Monetize` | [MonetizeAction](shapes-2.md#monetizeaction) | no |  | Instructs WAF to return an HTTP 402 Payment Required response with a price manifest. The requesting client can complete payment and resubmit the request to gain access. This is a terminating action-requests that do not complete payment are blocked. This action is available only for web ACLs associated with Amazon CloudFront distributions and requires a `MonetizationConfig` on the web ACL. |

### RuleActionOverride

- Kind: structure
- Action setting to use in the place of a rule action that is configured inside the rule group. You specify one override for each rule whose action you want to change.<br>Note:<br>Verify the rule names in your overrides carefully. With managed rule groups, WAF silently ignores any override that uses an invalid rule name. With customer-owned rule groups, invalid rule names in your overrides will cause web ACL updates to fail. An invalid rule name is any name that doesn't exactly match the case-sensitive name of an existing rule in the rule group.<br>You can use overrides for testing, for example you can override all of rule actions to `Count` and then monitor the resulting count metrics to understand how the rule group would handle your web traffic. You can also permanently override some or all actions, to modify how the rule group manages your web traffic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `^[\w\-]+$` | The name of the rule to override.<br>Note:<br>Verify the rule names in your overrides carefully. With managed rule groups, WAF silently ignores any override that uses an invalid rule name. With customer-owned rule groups, invalid rule names in your overrides will cause web ACL updates to fail. An invalid rule name is any name that doesn't exactly match the case-sensitive name of an existing rule in the rule group. |
| `ActionToUse` | [RuleAction](shapes-2.md#ruleaction) | yes |  | The override action to use, in place of the configured action of the rule in the rule group. |

### RuleGroupReferenceStatement

- Kind: structure
- A rule statement used to run the rules that are defined in a RuleGroup. To use this, create a rule group with your rules, then provide the ARN of the rule group in this statement.<br>You cannot nest a `RuleGroupReferenceStatement`, for example for use inside a `NotStatement` or `OrStatement`. You cannot use a rule group reference statement inside another rule group. You can only reference a rule group as a top-level statement within a rule that you define in a web ACL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ARN` | string | yes | length 20..2048; pattern `\S` | The Amazon Resource Name (ARN) of the entity. |
| `ExcludedRules` | list<[ExcludedRule](shapes-1.md#excludedrule)> | no | length 0..100 | Rules in the referenced rule group whose actions are set to `Count`.<br>Note:<br>Instead of this option, use `RuleActionOverrides`. It accepts any valid action setting, including `Count`. |
| `RuleActionOverrides` | list<[RuleActionOverride](shapes-2.md#ruleactionoverride)> | no | length 0..100 | Action settings to use in the place of the rule actions that are configured inside the rule group. You specify one override for each rule whose action you want to change.<br>Note:<br>Verify the rule names in your overrides carefully. With managed rule groups, WAF silently ignores any override that uses an invalid rule name. With customer-owned rule groups, invalid rule names in your overrides will cause web ACL updates to fail. An invalid rule name is any name that doesn't exactly match the case-sensitive name of an existing rule in the rule group.<br>You can use overrides for testing, for example you can override all of rule actions to `Count` and then monitor the resulting count metrics to understand how the rule group would handle your web traffic. You can also permanently override some or all actions, to modify how the rule group manages your web traffic. |

### RuleGroupSummary

- Kind: structure
- High-level information about a RuleGroup, returned by operations like create and list. This provides information like the ID, that you can use to retrieve and manage a `RuleGroup`, and the ARN, that you provide to the RuleGroupReferenceStatement to use the rule group in a Rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..128; pattern `^[\w\-]+$` | The name of the data type instance. You cannot change the name after you create the instance. |
| `Id` | string | no | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A unique identifier for the rule group. This ID is returned in the responses to create and list commands. You provide it to operations like update and delete. |
| `Description` | string | no | length 1..256; pattern `^[\w+=:#@/\-,\.][\w+=:#@/\-,\.\s]+[\w+=:#@/\-,\.]$` | A description of the rule group that helps with identification. |
| `LockToken` | string | no | length 1..36; pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | A token used for optimistic locking. WAF returns a token to your `get` and `list` requests, to mark the state of the entity at the time of the request. To make changes to the entity associated with the token, you provide the token to operations like `update` and `delete`. WAF uses the token to ensure that no changes have been made to the entity since you last retrieved it. If a change has been made, the update fails with a `WAFOptimisticLockException`. If this happens, perform another `get`, and use the new token returned by that operation. |
| `ARN` | string | no | length 20..2048; pattern `\S` | The Amazon Resource Name (ARN) of the entity. |

### RuleSummary

- Kind: structure
- High-level information about a Rule, returned by operations like DescribeManagedRuleGroup. This provides information like the ID, that you can use to retrieve and manage a `RuleGroup`, and the ARN, that you provide to the RuleGroupReferenceStatement to use the rule group in a Rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..128; pattern `^[\w\-]+$` | The name of the rule. |
| `Action` | [RuleAction](shapes-2.md#ruleaction) | no |  | The action that WAF should take on a web request when it matches a rule's statement. Settings at the web ACL level can override the rule action setting. |

### SampledHTTPRequest

- Kind: structure
- Represents a single sampled web request. The response from GetSampledRequests includes a `SampledHTTPRequests` complex type that appears as `SampledRequests` in the response syntax. `SampledHTTPRequests` contains an array of `SampledHTTPRequest` objects.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Request` | [HTTPRequest](shapes-1.md#httprequest) | yes |  | A complex type that contains detailed information about the request. |
| `Weight` | long | yes | range 0..; model default `0` | A value that indicates how one result in the response relates proportionally to other results in the response. For example, a result that has a weight of `2` represents roughly twice as many web requests as a result that has a weight of `1`. |
| `Timestamp` | timestamp | no |  | The time at which WAF received the request from your Amazon Web Services resource, in Unix time format (in seconds). |
| `Action` | string | no |  | The action that WAF applied to the request. |
| `RuleNameWithinRuleGroup` | string | no | length 1..128; pattern `^[\w\-]+$` | The name of the `Rule` that the request matched. For managed rule groups, the format for this name is `<vendor name>#<managed rule group name>#<rule name>`. For your own rule groups, the format for this name is `<rule group name>#<rule name>`. If the rule is not in a rule group, this field is absent. |
| `RequestHeadersInserted` | list<[HTTPHeader](shapes-1.md#httpheader)> | no |  | Custom request headers inserted by WAF into the request, according to the custom request configuration for the matching rule action. |
| `ResponseCodeSent` | integer | no | range 200..599 | The response code that was sent for the request. |
| `Labels` | list<[Label](shapes-1.md#label)> | no |  | Labels applied to the web request by matching rules. WAF applies fully qualified labels to matching web requests. A fully qualified label is the concatenation of a label namespace and a rule label. The rule's rule group or web ACL defines the label namespace.<br>For example, `awswaf:111122223333:myRuleGroup:testRules:testNS1:testNS2:labelNameA` or `awswaf:managed:aws:managed-rule-set:header:encoding:utf8`. |
| `CaptchaResponse` | [CaptchaResponse](shapes-1.md#captcharesponse) | no |  | The `CAPTCHA` response for the request. |
| `ChallengeResponse` | [ChallengeResponse](shapes-1.md#challengeresponse) | no |  | The `Challenge` response for the request. |
| `OverriddenAction` | string | no |  | Used only for rule group rules that have a rule action override in place in the web ACL. This is the action that the rule group rule is configured for, and not the action that was applied to the request. The action that WAF applied is the `Action` value. |

### Scope

- Kind: enum

| Value | Description |
|---|---|
| `CLOUDFRONT` |  |
| `REGIONAL` |  |

### SensitivityLevel

- Kind: enum

| Value | Description |
|---|---|
| `LOW` |  |
| `HIGH` |  |

### SensitivityToAct

- Kind: enum

| Value | Description |
|---|---|
| `LOW` |  |
| `MEDIUM` |  |
| `HIGH` |  |

### SettlementRecord

- Kind: structure
- A single settlement transaction record for AI bot monetization. Contains details about the payment including timestamp, amount, status, and the parties involved.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Timestamp` | timestamp | yes |  | The timestamp when the settlement was recorded. |
| `PayerAddress` | string | no | length 1..256; pattern `^[a-zA-Z0-9:._\-=+/]+$` | The blockchain wallet address of the paying AI agent. |
| `WalletAddress` | string | no | length 1..256; pattern `^[a-zA-Z0-9:._\-=+/]+$` | Your receiving wallet address. |
| `Status` | [SettlementStatus](shapes-2.md#settlementstatus) | yes |  | The status of the settlement. Possible values:<br>- `SETTLED` - The payment was successfully settled on the blockchain and the transfer from the payer's wallet to the publisher's wallet is confirmed. The `TransactionId` field contains the on-chain transaction hash. Content is served to the client.<br>- `PENDING` - The blockchain transaction has been submitted but not yet confirmed on-chain. This is a transient state that automatically resolves to either `SETTLED` or `FAILED`. No action is required. While pending, content is not served and the API returns a 402 response. Clients can retry the request.<br>- `FAILED` - The payment settlement was attempted but failed. Possible causes include insufficient funds, an expired payment authorization, or a reverted blockchain transaction. The `failureReason` field contains a machine-readable error code. Content is not served.<br>- `SERVICE_ERROR` - Settlement could not be completed due to an internal service issue or an issue with the payment network. Content is not served. The client's payment authorization remains valid and the request can be retried.<br>- `SKIPPED_ORIGIN_ERROR` - The origin returned a non-2xx response, so settlement was intentionally skipped. The client is not charged.<br>- `DUPLICATE` - A prior request with the same payment payload has already been settled. This status typically appears when a previous attempt timed out but the payment was ultimately processed. The client is not charged again. |
| `Amount` | string | yes |  | The payment amount in the specified currency. |
| `Currency` | [Currency](shapes-1.md#currency) | no |  | The currency of the payment amount. |
| `Network` | string | no | length 1..256; pattern `^[a-zA-Z0-9:._\-=+/]+$` | The blockchain network on which the settlement occurred. |
| `TransactionId` | string | no | length 1..256 | The blockchain transaction identifier. You can use this to verify the transaction on a blockchain explorer. |
| `RequestId` | string | no | length 1..256; pattern `^[a-zA-Z0-9:._\-=+/]+$` | The WAF request ID associated with this settlement. |
| `SourceName` | string | no | length 1..256; pattern `\S` | The name of the AI bot that made the payment. |
| `Organization` | string | no | length 1..256; pattern `\S` | The organization associated with the AI bot. |
| `SourceCategory` | string | no | length 1..256; pattern `\S` | The category of the AI bot source. |
| `Intent` | string | no | length 1..256; pattern `\S` | The declared intent of the AI bot request. |
| `Verified` | boolean | no | model default `false` | Whether the AI bot's identity was verified. |
| `ContentPath` | string | no | length 1..256; pattern `\S` | The content path that was accessed. |
| `WebAclArn` | string | no | length 20..2048; pattern `\S` | The ARN of the web ACL that processed the request. |
| `RequestTimestamp` | timestamp | no |  | The timestamp of the original web request. |

### SettlementSortBy

- Kind: enum

| Value | Description |
|---|---|
| `TIMESTAMP` |  |
| `AMOUNT` |  |
| `NAME` |  |
| `STATUS` |  |

### SettlementStatus

- Kind: enum

| Value | Description |
|---|---|
| `SETTLED` |  |
| `PENDING` |  |
| `FAILED` |  |
| `SERVICE_ERROR` |  |
| `SKIPPED_ORIGIN_ERROR` |  |
| `DUPLICATE` |  |

### SingleHeader

- Kind: structure
- Inspect one of the headers in the web request, identified by name, for example, `User-Agent` or `Referer`. The name isn't case sensitive.<br>You can filter and inspect all headers with the `FieldToMatch` setting `Headers`.<br>This is used to indicate the web request component to inspect, in the FieldToMatch specification.<br>Example JSON: `"SingleHeader": { "Name": "haystack" }`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..64; pattern `\S` | The name of the query header to inspect. |

### SingleQueryArgument

- Kind: structure
- Inspect one query argument in the web request, identified by name, for example UserName or SalesRegion. The name isn't case sensitive.<br>This is used to indicate the web request component to inspect, in the FieldToMatch specification.<br>Example JSON: `"SingleQueryArgument": { "Name": "myArgument" }`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..64; pattern `\S` | The name of the query argument to inspect. |

### SizeConstraintStatement

- Kind: structure
- A rule statement that compares a number of bytes against the size of a request component, using a comparison operator, such as greater than (>) or less than (\<). For example, you can use a size constraint statement to look for query strings that are longer than 100 bytes.<br>If you configure WAF to inspect the request body, WAF inspects only the number of bytes in the body up to the limit for the web ACL and protected resource type. If you know that the request body for your web requests should never exceed the inspection limit, you can use a size constraint statement to block requests that have a larger request body size. For more information about the inspection limits, see `Body` and `JsonBody` settings for the `FieldToMatch` data type.<br>If you choose URI for the value of Part of the request to filter on, the slash (/) in the URI counts as one character. For example, the URI `/logo.jpg` is nine characters long.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldToMatch` | [FieldToMatch](shapes-2.md#fieldtomatch) | yes |  | The part of the web request that you want WAF to inspect. |
| `ComparisonOperator` | [ComparisonOperator](shapes-1.md#comparisonoperator) | yes |  | The operator to use to compare the request part to the size setting. |
| `Size` | long | yes | range 0..21474836480; model default `0` | The size, in byte, to compare to the request part, after any transformations. |
| `TextTransformations` | list<[TextTransformation](shapes-2.md#texttransformation)> | yes | length 1.. | Text transformations eliminate some of the unusual formatting that attackers use in web requests in an effort to bypass detection. Text transformations are used in rule match statements, to transform the `FieldToMatch` request component before inspecting it, and they're used in rate-based rule statements, to transform request components before using them as custom aggregation keys. If you specify one or more transformations to apply, WAF performs all transformations on the specified content, starting from the lowest priority setting, and then uses the transformed component contents. |
| `PreParseTextTransformations` | list<[PreParseTextTransformation](shapes-2.md#preparsetexttransformation)> | no |  | Pre-parse text transformations normalize the raw query string before WAF parses it into individual query arguments. They are applied before the standard text transformations. Pre-parse text transformations are only supported when `FieldToMatch` is `SingleQueryArgument` or `AllQueryArguments`. You can specify up to 10 pre-parse text transformations per rule statement. |

### SizeInspectionLimit

- Kind: enum

| Value | Description |
|---|---|
| `KB_8` |  |
| `KB_16` |  |
| `KB_32` |  |
| `KB_48` |  |
| `KB_64` |  |

### SortOrder

- Kind: enum

| Value | Description |
|---|---|
| `ASC` |  |
| `DESC` |  |

### SourceStatistics

- Kind: structure
- Revenue statistics for a single AI bot source, including the bot name, revenue amount, request count, and verification status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceName` | string | yes | length 1..256; pattern `\S` | The name of the AI bot. |
| `Percentage` | double | yes | range 0.0..100.0; model default `0` | The percentage of total revenue from this source. |
| `Amount` | string | yes |  | The total revenue amount from this source in the specified currency. |
| `RequestCount` | long | yes | range 0..; model default `0` | The number of monetized requests from this source. |
| `SourceCategory` | string | no | length 1..256; pattern `\S` | The category of this AI bot source. |
| `Intent` | string | no | length 1..256; pattern `\S` | The declared intent of the AI bot (for example, summarize, index, or train). |
| `Organization` | string | no | length 1..256; pattern `\S` | The organization associated with the AI bot. |
| `Verified` | boolean | no | model default `false` | Indicates whether the AI bot's identity was verified — for example, through a cryptographically signed request (Web Bot Auth) or another published verification method. This value is meaningful only when GroupBy is NAME, where each result represents a single, identifiable bot. For all other GroupBy values (CATEGORY, INTENT, ORGANIZATION, or WEBACL), a result aggregates multiple bots that may have different verification states, so Verified is always returned as false and should be ignored. Type and required-ness are unchanged (Boolean, optional). |
| `GroupByValue` | string | no | length 1..256; pattern `\S` | The value for the group-by dimension, when grouping is applied. |

### SqliMatchStatement

- Kind: structure
- A rule statement that inspects for malicious SQL code. Attackers insert malicious SQL code into web requests to do things like modify your database or extract data from it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldToMatch` | [FieldToMatch](shapes-2.md#fieldtomatch) | yes |  | The part of the web request that you want WAF to inspect. |
| `TextTransformations` | list<[TextTransformation](shapes-2.md#texttransformation)> | yes | length 1.. | Text transformations eliminate some of the unusual formatting that attackers use in web requests in an effort to bypass detection. Text transformations are used in rule match statements, to transform the `FieldToMatch` request component before inspecting it, and they're used in rate-based rule statements, to transform request components before using them as custom aggregation keys. If you specify one or more transformations to apply, WAF performs all transformations on the specified content, starting from the lowest priority setting, and then uses the transformed component contents. |
| `PreParseTextTransformations` | list<[PreParseTextTransformation](shapes-2.md#preparsetexttransformation)> | no |  | Pre-parse text transformations normalize the raw query string before WAF parses it into individual query arguments. They are applied before the standard text transformations. Pre-parse text transformations are only supported when `FieldToMatch` is `SingleQueryArgument` or `AllQueryArguments`. You can specify up to 10 pre-parse text transformations per rule statement. |
| `SensitivityLevel` | [SensitivityLevel](shapes-2.md#sensitivitylevel) | no |  | The sensitivity that you want WAF to use to inspect for SQL injection attacks.<br>`HIGH` detects more attacks, but might generate more false positives, especially if your web requests frequently contain unusual strings. For information about identifying and mitigating false positives, see [Testing and tuning](https://docs.aws.amazon.com/waf/latest/developerguide/web-acl-testing.html) in the WAF Developer Guide.<br>`LOW` is generally a better choice for resources that already have other protections against SQL injection attacks or that have a low tolerance for false positives.<br>Default: `LOW` |

### Tag

- Kind: structure
- A tag associated with an Amazon Web Services resource. Tags are key:value pairs that you can use to categorize and manage your resources, for purposes like billing or other management. Typically, the tag key represents a category, such as "environment", and the tag value represents a specific value within that category, such as "test," "development," or "production". Or you might set the tag key to "customer" and the value to the customer name or ID. You can specify one or more tags to add to each Amazon Web Services resource, up to 50 tags for a resource.<br>You can tag the Amazon Web Services resources that you manage through WAF: web ACLs, rule groups, IP sets, and regex pattern sets. You can't manage or view tags through the WAF console.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | Part of the key:value pair that defines a tag. You can use a tag key to describe a category of information, such as "customer." Tag keys are case-sensitive. |
| `Value` | string | yes | length 0..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | Part of the key:value pair that defines a tag. You can use a tag value to describe a specific value within a category, such as "companyA" or "companyB." Tag values are case-sensitive. |

### TagInfoForResource

- Kind: structure
- The collection of tagging definitions for an Amazon Web Services resource. Tags are key:value pairs that you can use to categorize and manage your resources, for purposes like billing or other management. Typically, the tag key represents a category, such as "environment", and the tag value represents a specific value within that category, such as "test," "development," or "production". Or you might set the tag key to "customer" and the value to the customer name or ID. You can specify one or more tags to add to each Amazon Web Services resource, up to 50 tags for a resource.<br>You can tag the Amazon Web Services resources that you manage through WAF: web ACLs, rule groups, IP sets, and regex pattern sets. You can't manage or view tags through the WAF console.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | no | length 20..2048; pattern `\S` | The Amazon Resource Name (ARN) of the resource. |
| `TagList` | list<[Tag](shapes-2.md#tag)> | no | length 1.. | The array of Tag objects defined for the resource. |

### TextTransformation

- Kind: structure
- Text transformations eliminate some of the unusual formatting that attackers use in web requests in an effort to bypass detection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Priority` | integer | yes | range 0..; model default `0` | Sets the relative processing order for multiple transformations. WAF processes all transformations, from lowest priority to highest, before inspecting the transformed content. The priorities don't need to be consecutive, but they must all be different. |
| `Type` | [TextTransformationType](shapes-2.md#texttransformationtype) | yes |  | For detailed descriptions of each of the transformation types, see [Text transformations](https://docs.aws.amazon.com/waf/latest/developerguide/waf-rule-statement-transformation.html) in the WAF Developer Guide. |

### TextTransformationType

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `COMPRESS_WHITE_SPACE` |  |
| `HTML_ENTITY_DECODE` |  |
| `LOWERCASE` |  |
| `CMD_LINE` |  |
| `URL_DECODE` |  |
| `BASE64_DECODE` |  |
| `HEX_DECODE` |  |
| `MD5` |  |
| `REPLACE_COMMENTS` |  |
| `ESCAPE_SEQ_DECODE` |  |
| `SQL_HEX_DECODE` |  |
| `CSS_DECODE` |  |
| `JS_DECODE` |  |
| `NORMALIZE_PATH` |  |
| `NORMALIZE_PATH_WIN` |  |
| `REMOVE_NULLS` |  |
| `REPLACE_NULLS` |  |
| `BASE64_DECODE_EXT` |  |
| `URL_DECODE_UNI` |  |
| `UTF8_TO_UNICODE` |  |
| `REMOVE_WHITESPACE` |  |
| `TRIM` |  |
| `TRIM_LEFT` |  |
| `TRIM_RIGHT` |  |
| `REMOVE_COMMENTS_CHAR` |  |
| `UPPERCASE` |  |
| `CMD_LINE_WIN` |  |
| `CMD_LINE_UNIX` |  |
| `JS_DECODE_EXT` |  |
| `SHA256` |  |

### TimeSeriesStatisticType

- Kind: enum

| Value | Description |
|---|---|
| `DATE_HISTOGRAM` |  |
| `PAYMENT_TRAFFIC` |  |

### TimeWindow

- Kind: structure
- In a GetSampledRequests request, the `StartTime` and `EndTime` objects specify the time range for which you want WAF to return a sample of web requests.<br>You must specify the times in Coordinated Universal Time (UTC) format. UTC format includes the special designator, `Z`. For example, `"2016-09-27T14:50Z"`. You can specify any time range in the previous three hours.<br>In a GetSampledRequests response, the `StartTime` and `EndTime` objects specify the time range for which WAF actually returned a sample of web requests. WAF gets the specified number of requests from among the first 5,000 requests that your Amazon Web Services resource receives during the specified time period. If your resource receives more than 5,000 requests during that period, WAF stops sampling after the 5,000th request. In that case, `EndTime` is the time that WAF received the 5,000th request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartTime` | timestamp | yes |  | The beginning of the time range from which you want `GetSampledRequests` to return a sample of the requests that your Amazon Web Services resource received. You must specify the times in Coordinated Universal Time (UTC) format. UTC format includes the special designator, `Z`. For example, `"2016-09-27T14:50Z"`. You can specify any time range in the previous three hours. |
| `EndTime` | timestamp | yes |  | The end of the time range from which you want `GetSampledRequests` to return a sample of the requests that your Amazon Web Services resource received. You must specify the times in Coordinated Universal Time (UTC) format. UTC format includes the special designator, `Z`. For example, `"2016-09-27T14:50Z"`. You can specify any time range in the previous three hours. |

### UriFragment

- Kind: structure
- Inspect fragments of the request URI. You can specify the parts of the URI fragment to inspect and you can narrow the set of URI fragments to inspect by including or excluding specific keys.<br>This is used to indicate the web request component to inspect, in the FieldToMatch specification.<br>Example JSON: `"UriFragment": { "MatchPattern": { "All": {} }, "MatchScope": "KEY", "OversizeHandling": "MATCH" }`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FallbackBehavior` | [FallbackBehavior](shapes-1.md#fallbackbehavior) | no |  | What WAF should do if it fails to completely parse the JSON body. The options are the following:<br>- `EVALUATE_AS_STRING` - Inspect the body as plain text. WAF applies the text transformations and inspection criteria that you defined for the JSON inspection to the body text string.<br>- `MATCH` - Treat the web request as matching the rule statement. WAF applies the rule action to the request.<br>- `NO_MATCH` - Treat the web request as not matching the rule statement.<br>If you don't provide this setting, WAF parses and evaluates the content only up to the first parsing failure that it encounters.<br>Example JSON: `{ "UriFragment": { "FallbackBehavior": "MATCH"} }`<br>Note:<br>WAF parsing doesn't fully validate the input JSON string, so parsing can succeed even for invalid JSON. When parsing succeeds, WAF doesn't apply the fallback behavior. For more information, see [JSON body](https://docs.aws.amazon.com/waf/latest/developerguide/waf-rule-statement-fields-list.html#waf-rule-statement-request-component-json-body) in the WAF Developer Guide. |

### UriPath

- Kind: structure
- Inspect the path component of the URI of the web request. This is the part of the web request that identifies a resource. For example, `/images/daily-ad.jpg`.<br>This is used in the FieldToMatch specification for some web request component types.<br>JSON specification: `"UriPath": {}`

(no members)

### UsageOfAction

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### UsernameField

- Kind: structure
- The name of the field in the request payload that contains your customer's username.<br>This data type is used in the `RequestInspection` and `RequestInspectionACFP` data types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | yes | length 1..512; pattern `\S` | The name of the username field.<br>How you specify this depends on the request inspection payload type.<br>- For JSON payloads, specify the field name in JSON pointer syntax. For information about the JSON Pointer syntax, see the Internet Engineering Task Force (IETF) documentation [JavaScript Object Notation (JSON) Pointer](https://tools.ietf.org/html/rfc6901).<br>For example, for the JSON payload `{ "form": { "username": "THE_USERNAME" } }`, the username field specification is `/form/username`.<br>- For form encoded payload types, use the HTML form names.<br>For example, for an HTML form with the input element named `username1`, the username field specification is `username1` |

### VersionToPublish

- Kind: structure
- A version of the named managed rule group, that the rule group's vendor publishes for use by customers.<br>Note:<br>This is intended for use only by vendors of managed rule sets. Vendors are Amazon Web Services and Amazon Web Services Marketplace sellers.<br>Vendors, you can use the managed rule set APIs to provide controlled rollout of your versioned managed rule group offerings for your customers. The APIs are `ListManagedRuleSets`, `GetManagedRuleSet`, `PutManagedRuleSetVersions`, and `UpdateManagedRuleSetVersionExpiryDate`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociatedRuleGroupArn` | string | no | length 20..2048; pattern `\S` | The Amazon Resource Name (ARN) of the vendor's rule group that's used in the published managed rule group version. |
| `ForecastedLifetime` | integer | no | range 1.. | The amount of time the vendor expects this version of the managed rule group to last, in days. |

### VisibilityConfig

- Kind: structure
- Defines and enables Amazon CloudWatch metrics and web request sample collection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SampledRequestsEnabled` | boolean | yes | model default `false` | Indicates whether WAF should store a sampling of the web requests that match the rules. You can view the sampled requests through the WAF console.<br>If you configure data protection for the web ACL, the protection applies to the web ACL's sampled web request data.<br>Note:<br>Request sampling doesn't provide a field redaction option, and any field redaction that you specify in your logging configuration doesn't affect sampling. You can only exclude fields from request sampling by disabling sampling in the web ACL visibility configuration or by configuring data protection for the web ACL. |
| `CloudWatchMetricsEnabled` | boolean | yes | model default `false` | Indicates whether the associated resource sends metrics to Amazon CloudWatch. For the list of available metrics, see [WAF Metrics](https://docs.aws.amazon.com/waf/latest/developerguide/monitoring-cloudwatch.html#waf-metrics) in the WAF Developer Guide.<br>For web ACLs, the metrics are for web requests that have the web ACL default action applied. WAF applies the default action to web requests that pass the inspection of all rules in the web ACL without being either allowed or blocked. For more information, see [The web ACL default action](https://docs.aws.amazon.com/waf/latest/developerguide/web-acl-default-action.html) in the WAF Developer Guide. |
| `MetricName` | string | yes | length 1..255; pattern `^[\w#:\.\-/]+$` | A name of the Amazon CloudWatch metric dimension. The name can contain only the characters: A-Z, a-z, 0-9, - (hyphen), and \_ (underscore). The name can be from one to 128 characters long. It can't contain whitespace or metric names that are reserved for WAF, for example `All` and `Default_Action`. |

### WAFAssociatedItemException

- Kind: structure (error, client)
- WAF couldn’t perform the operation because your resource is being used by another resource or it’s associated with another resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### WAFConfigurationWarningException

- Kind: structure (error, client)
- The operation failed because you are inspecting the web request body, headers, or cookies without specifying how to handle oversize components. Rules that inspect the body must either provide an `OversizeHandling` configuration or they must be preceded by a `SizeConstraintStatement` that blocks the body content from being too large. Rules that inspect the headers or cookies must provide an `OversizeHandling` configuration.<br>Provide the handling configuration and retry your operation.<br>Alternately, you can suppress this warning by adding the following tag to the resource that you provide to this operation: `Tag` (key:`WAF:OversizeFieldsHandlingConstraintOptOut`, value:`true`).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### WAFDuplicateItemException

- Kind: structure (error, client)
- WAF couldn’t perform the operation because the resource that you tried to save is a duplicate of an existing one.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### WAFExpiredManagedRuleGroupVersionException

- Kind: structure (error, client)
- The operation failed because the specified version for the managed rule group has expired. You can retrieve the available versions for the managed rule group by calling ListAvailableManagedRuleGroupVersions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### WAFFeatureNotIncludedInPricingPlanException

- Kind: structure (error, client)
- The operation failed because the specified WAF feature isn't supported by the CloudFront pricing plan associated with the web ACL.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `DisallowedFeatures` | list<[DisallowedFeature](shapes-1.md#disallowedfeature)> | no | length 1.. | The names of the disallowed WAF features. |

### WAFInternalErrorException

- Kind: structure (error, server)
- Your request is valid, but WAF couldn’t perform the operation because of a system problem. Retry your request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### WAFInvalidOperationException

- Kind: structure (error, client)
- The operation isn't valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### WAFInvalidParameterException

- Kind: structure (error, client)
- The operation failed because WAF didn't recognize a parameter in the request. For example:<br>- You specified a parameter name or value that isn't valid.<br>- Your nested statement isn't valid. You might have tried to nest a statement that can’t be nested.<br>- You tried to update a `WebACL` with a `DefaultAction` that isn't among the types available at DefaultAction.<br>- Your request references an ARN that is malformed, or corresponds to a resource with which a web ACL can't be associated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `Field` | [ParameterExceptionField](shapes-2.md#parameterexceptionfield) | no |  | The settings where the invalid parameter was found. |
| `Parameter` | string | no | length 1.. | The invalid parameter that resulted in the exception. |
| `Reason` | string | no |  | Additional information about the exception. |

### WAFInvalidPermissionPolicyException

- Kind: structure (error, client)
- The operation failed because the specified policy isn't in the proper format.<br>The policy specifications must conform to the following:<br>- The policy must be composed using IAM Policy version 2012-10-17.<br>- The policy must include specifications for `Effect`, `Action`, and `Principal`.<br>- `Effect` must specify `Allow`.<br>- `Action` must specify `wafv2:CreateWebACL`, `wafv2:UpdateWebACL`, and `wafv2:PutFirewallManagerRuleGroups` and may optionally specify `wafv2:GetRuleGroup`. WAF rejects any extra actions or wildcard actions in the policy.<br>- The policy must not include a `Resource` parameter.<br>For more information, see [IAM Policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### WAFInvalidResourceException

- Kind: structure (error, client)
- WAF couldn’t perform the operation because the resource that you requested isn’t valid. Check the resource, and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### WAFLimitsExceededException

- Kind: structure (error, client)
- WAF couldn’t perform the operation because you exceeded your resource limit. For example, the maximum number of `WebACL` objects that you can create for an Amazon Web Services account. For more information, see [WAF quotas](https://docs.aws.amazon.com/waf/latest/developerguide/limits.html) in the WAF Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `SourceType` | string | no |  | Source type for the exception. |

### WAFLogDestinationPermissionIssueException

- Kind: structure (error, client)
- The operation failed because you don't have the permissions that your logging configuration requires. For information, see [Logging web ACL traffic information](https://docs.aws.amazon.com/waf/latest/developerguide/logging.html) in the WAF Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### WAFNonexistentItemException

- Kind: structure (error, client)
- WAF couldn’t perform the operation because your resource doesn't exist. If you've just created a resource that you're using in this operation, you might just need to wait a few minutes. It can take from a few seconds to a number of minutes for changes to propagate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### WAFOptimisticLockException

- Kind: structure (error, client)
- WAF couldn’t save your changes because you tried to update or delete a resource that has changed since you last retrieved it. Get the resource again, make any changes you need to make to the new copy, and retry your operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### WAFServiceLinkedRoleErrorException

- Kind: structure (error, client)
- WAF is not able to access the service linked role. This can be caused by a previous `PutLoggingConfiguration` request, which can lock the service linked role for about 20 seconds. Please try your request again. The service linked role can also be locked by a previous `DeleteServiceLinkedRole` request, which can lock the role for 15 minutes or more. If you recently made a call to `DeleteServiceLinkedRole`, wait at least 15 minutes and try the request again. If you receive this same exception again, you will have to wait additional time until the role is unlocked.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### WAFSubscriptionNotFoundException

- Kind: structure (error, client)
- You tried to use a managed rule group that's available by subscription, but you aren't subscribed to it yet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### WAFTagOperationException

- Kind: structure (error, client)
- An error occurred during the tagging operation. Retry your request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### WAFTagOperationInternalErrorException

- Kind: structure (error, server)
- WAF couldn’t perform your tagging operation because of an internal error. Retry your request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### WAFUnavailableEntityException

- Kind: structure (error, client)
- WAF couldn’t retrieve a resource that you specified for this operation. If you've just created a resource that you're using in this operation, you might just need to wait a few minutes. It can take from a few seconds to a number of minutes for changes to propagate. Verify the resource specifications in your request parameters and then retry the operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### WAFUnsupportedAggregateKeyTypeException

- Kind: structure (error, client)
- The rule that you've named doesn't aggregate solely on the IP address or solely on the forwarded IP address. This call is only available for rate-based rules with an `AggregateKeyType` setting of `IP` or `FORWARDED_IP`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/wafv2/service/2019-07-29/wafv2-2019-07-29.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Deprecated: members of the data type `ManagedRuleGroupConfig`: `LoginPath` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Deprecated. Use AWSManagedRulesATPRuleSet LoginPath"); `PayloadType` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Deprecated. Use AWSManagedRulesATPRuleSet RequestInspection PayloadType"); `UsernameField` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Deprecated. Use AWSManagedRulesATPRuleSet RequestInspection UsernameField"); `PasswordField` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Deprecated. Use AWSManagedRulesATPRuleSet RequestInspection PasswordField").

## Related

- [README](README.md)
