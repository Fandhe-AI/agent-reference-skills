---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/elastic-load-balancing-v2/service/2015-12-01/elastic-load-balancing-v2-2015-12-01.json
---

# Elastic Load Balancing data types (elastic-load-balancing-v2) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `elastic-load-balancing-v2`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/elastic-load-balancing-v2/service/2015-12-01/elastic-load-balancing-v2-2015-12-01.json#L1069-L1079 (shape `ClientCertificateIdentityFilterAction`, lines 1069-1079 of the model file, verbatim):

```json
    "com.amazonaws.elasticloadbalancingv2#ClientCertificateIdentityFilterAction": {
      "type": "enum",
      "members": {
        "ACCEPT": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "accept"
          }
        }
      }
    },
```

## Options / Props

### ALPNPolicyNotSupportedException

- Kind: structure (error, client, HTTP 400)
- The specified ALPN policy is not supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Action

- Kind: structure
- Information about an action.<br>Each rule must include exactly one of the following routing actions: `forward`, `fixed-response`, or `redirect`, and it must be the last action to be performed.<br>Optionally, a rule for an HTTPS listener can also include one of the following user authentication actions: `authenticate-oidc`, `authenticate-cognito`, or `jwt-validation`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [ActionTypeEnum](shapes-1.md#actiontypeenum) | yes |  | The type of action. |
| `TargetGroupArn` | string | no |  | The Amazon Resource Name (ARN) of the target group. Specify only when `Type` is `forward` and you want to route to a single target group. To route to multiple target groups, you must use `ForwardConfig` instead. |
| `AuthenticateOidcConfig` | [AuthenticateOidcActionConfig](shapes-1.md#authenticateoidcactionconfig) | no |  | [HTTPS listeners] Information about an identity provider that is compliant with OpenID Connect (OIDC). Specify only when `Type` is `authenticate-oidc`. |
| `AuthenticateCognitoConfig` | [AuthenticateCognitoActionConfig](shapes-1.md#authenticatecognitoactionconfig) | no |  | [HTTPS listeners] Information for using Amazon Cognito to authenticate users. Specify only when `Type` is `authenticate-cognito`. |
| `Order` | integer | no | range 1..50000 | The order for the action. This value is required for rules with multiple actions. The action with the lowest value for order is performed first. |
| `RedirectConfig` | [RedirectActionConfig](shapes-1.md#redirectactionconfig) | no |  | [Application Load Balancer] Information for creating a redirect action. Specify only when `Type` is `redirect`. |
| `FixedResponseConfig` | [FixedResponseActionConfig](shapes-1.md#fixedresponseactionconfig) | no |  | [Application Load Balancer] Information for creating an action that returns a custom HTTP response. Specify only when `Type` is `fixed-response`. |
| `ForwardConfig` | [ForwardActionConfig](shapes-1.md#forwardactionconfig) | no |  | Information for creating an action that distributes requests among multiple target groups. Specify only when `Type` is `forward`.<br>If you specify both `ForwardConfig` and `TargetGroupArn`, you can specify only one target group using `ForwardConfig` and it must be the same target group specified in `TargetGroupArn`. |
| `JwtValidationConfig` | [JwtValidationActionConfig](shapes-1.md#jwtvalidationactionconfig) | no |  | [HTTPS listeners] Information for validating JWT access tokens in client requests. Specify only when `Type` is `jwt-validation`. |

### ActionTypeEnum

- Kind: enum

| Value | Description |
|---|---|
| `forward` |  |
| `authenticate-oidc` |  |
| `authenticate-cognito` |  |
| `redirect` |  |
| `fixed-response` |  |
| `jwt-validation` |  |

### AdministrativeOverride

- Kind: structure
- Information about the override status applied to a target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `State` | [TargetAdministrativeOverrideStateEnum](shapes-1.md#targetadministrativeoverridestateenum) | no |  | The state of the override. |
| `Reason` | [TargetAdministrativeOverrideReasonEnum](shapes-1.md#targetadministrativeoverridereasonenum) | no |  | The reason code for the state. |
| `Description` | string | no |  | A description of the override state that provides additional details. |

### AdvertiseTrustStoreCaNamesEnum

- Kind: enum

| Value | Description |
|---|---|
| `on` |  |
| `off` |  |

### AllocationIdNotFoundException

- Kind: structure (error, client, HTTP 400)
- The specified allocation ID does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### AnomalyDetection

- Kind: structure
- Information about anomaly detection and mitigation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Result` | [AnomalyResultEnum](shapes-1.md#anomalyresultenum) | no |  | The latest anomaly detection result. |
| `MitigationInEffect` | [MitigationInEffectEnum](shapes-1.md#mitigationineffectenum) | no |  | Indicates whether anomaly mitigation is in progress. |

### AnomalyResultEnum

- Kind: enum

| Value | Description |
|---|---|
| `anomalous` |  |
| `normal` |  |

### AuthenticateCognitoActionConditionalBehaviorEnum

- Kind: enum

| Value | Description |
|---|---|
| `deny` |  |
| `allow` |  |
| `authenticate` |  |

### AuthenticateCognitoActionConfig

- Kind: structure
- Request parameters to use when integrating with Amazon Cognito to authenticate users.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserPoolArn` | string | yes |  | The Amazon Resource Name (ARN) of the Amazon Cognito user pool. |
| `UserPoolClientId` | string | yes |  | The ID of the Amazon Cognito user pool client. |
| `UserPoolDomain` | string | yes |  | The domain prefix or fully-qualified domain name of the Amazon Cognito user pool. |
| `SessionCookieName` | string | no |  | The name of the cookie used to maintain session information. The default is AWSELBAuthSessionCookie. |
| `Scope` | string | no |  | The set of user claims to be requested from the IdP. The default is `openid`.<br>To verify which scope values your IdP supports and how to separate multiple values, see the documentation for your IdP. |
| `SessionTimeout` | long | no |  | The maximum duration of the authentication session, in seconds. The default is 604800 seconds (7 days). |
| `AuthenticationRequestExtraParams` | map<string, string> | no |  | The query parameters (up to 10) to include in the redirect request to the authorization endpoint. |
| `OnUnauthenticatedRequest` | [AuthenticateCognitoActionConditionalBehaviorEnum](shapes-1.md#authenticatecognitoactionconditionalbehaviorenum) | no |  | The behavior if the user is not authenticated. The following are possible values:<br>- deny - Return an HTTP 401 Unauthorized error.<br>- allow - Allow the request to be forwarded to the target.<br>- authenticate - Redirect the request to the IdP authorization endpoint. This is the default value. |

### AuthenticateOidcActionConditionalBehaviorEnum

- Kind: enum

| Value | Description |
|---|---|
| `deny` |  |
| `allow` |  |
| `authenticate` |  |

### AuthenticateOidcActionConfig

- Kind: structure
- Request parameters when using an identity provider (IdP) that is compliant with OpenID Connect (OIDC) to authenticate users.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Issuer` | string | yes |  | The OIDC issuer identifier of the IdP. This must be a full URL, including the HTTPS protocol, the domain, and the path. |
| `AuthorizationEndpoint` | string | yes |  | The authorization endpoint of the IdP. This must be a full URL, including the HTTPS protocol, the domain, and the path. |
| `TokenEndpoint` | string | yes |  | The token endpoint of the IdP. This must be a full URL, including the HTTPS protocol, the domain, and the path. |
| `UserInfoEndpoint` | string | yes |  | The user info endpoint of the IdP. This must be a full URL, including the HTTPS protocol, the domain, and the path. |
| `ClientId` | string | yes |  | The OAuth 2.0 client identifier. |
| `ClientSecret` | string | no |  | The OAuth 2.0 client secret. This parameter is required if you are creating a rule. If you are modifying a rule, you can omit this parameter if you set `UseExistingClientSecret` to true. |
| `SessionCookieName` | string | no |  | The name of the cookie used to maintain session information. The default is AWSELBAuthSessionCookie. |
| `Scope` | string | no |  | The set of user claims to be requested from the IdP. The default is `openid`.<br>To verify which scope values your IdP supports and how to separate multiple values, see the documentation for your IdP. |
| `SessionTimeout` | long | no |  | The maximum duration of the authentication session, in seconds. The default is 604800 seconds (7 days). |
| `AuthenticationRequestExtraParams` | map<string, string> | no |  | The query parameters (up to 10) to include in the redirect request to the authorization endpoint. |
| `OnUnauthenticatedRequest` | [AuthenticateOidcActionConditionalBehaviorEnum](shapes-1.md#authenticateoidcactionconditionalbehaviorenum) | no |  | The behavior if the user is not authenticated. The following are possible values:<br>- deny - Return an HTTP 401 Unauthorized error.<br>- allow - Allow the request to be forwarded to the target.<br>- authenticate - Redirect the request to the IdP authorization endpoint. This is the default value. |
| `UseExistingClientSecret` | boolean | no |  | Indicates whether to use the existing client secret when modifying a rule. If you are creating a rule, you can omit this parameter or set it to false. |

### AvailabilityZone

- Kind: structure
- Information about an Availability Zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ZoneName` | string | no |  | The name of the Availability Zone. |
| `SubnetId` | string | no |  | The ID of the subnet. You can specify one subnet per Availability Zone. |
| `OutpostId` | string | no |  | [Application Load Balancers on Outposts] The ID of the Outpost. |
| `LoadBalancerAddresses` | list<[LoadBalancerAddress](shapes-1.md#loadbalanceraddress)> | no |  | [Network Load Balancers] If you need static IP addresses for your load balancer, you can specify one Elastic IP address per Availability Zone when you create an internal-facing load balancer. For internal load balancers, you can specify a private IP address from the IPv4 range of the subnet. |
| `SourceNatIpv6Prefixes` | list<string> | no |  | [Network Load Balancers with UDP listeners] The IPv6 prefixes to use for source NAT. For each subnet, specify an IPv6 prefix (/80 netmask) from the subnet CIDR block or `auto_assigned` to use an IPv6 prefix selected at random from the subnet CIDR block. |

### AvailabilityZoneNotSupportedException

- Kind: structure (error, client, HTTP 400)
- The specified Availability Zone is not supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### CaCertificatesBundleNotFoundException

- Kind: structure (error, client, HTTP 400)
- The specified ca certificate bundle does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### CapacityDecreaseRequestsLimitExceededException

- Kind: structure (error, client, HTTP 400)
- You've exceeded the daily capacity decrease limit for this reservation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### CapacityReservationPendingException

- Kind: structure (error, client, HTTP 400)
- There is a pending capacity reservation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### CapacityReservationStateEnum

- Kind: enum

| Value | Description |
|---|---|
| `provisioned` |  |
| `pending` |  |
| `rebalancing` |  |
| `failed` |  |

### CapacityReservationStatus

- Kind: structure
- The status of a capacity reservation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [CapacityReservationStateEnum](shapes-1.md#capacityreservationstateenum) | no |  | The status code. |
| `Reason` | string | no |  | The reason code for the status. |

### CapacityUnitsLimitExceededException

- Kind: structure (error, client, HTTP 400)
- You've exceeded the capacity units limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Certificate

- Kind: structure
- Information about an SSL server certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateArn` | string | no |  | The Amazon Resource Name (ARN) of the certificate. |
| `IsDefault` | boolean | no |  | Indicates whether the certificate is the default certificate. Do not set this value when specifying a certificate as an input. This value is not included in the output when describing a listener, but is included when describing listener certificates. |

### CertificateNotFoundException

- Kind: structure (error, client, HTTP 400)
- The specified certificate does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Cipher

- Kind: structure
- Information about a cipher used in a policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the cipher. |
| `Priority` | integer | no |  | The priority of the cipher. |

### ClientCertificateIdentityFilter

- Kind: structure
- Describes a client certificate identity filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Field` | [ClientCertificateIdentityFilterField](shapes-1.md#clientcertificateidentityfilterfield) | yes |  | The client certificate field to match. The possible values are:<br>- `subject-cn` – The common name in the certificate subject.<br>- `subject-ou` – The organizational unit in the certificate subject.<br>- `san-dns` – A DNS name in the subject alternative name (SAN).<br>- `san-uri` – A URI in the subject alternative name (SAN).<br>If the client certificate doesn't contain the field, the filter doesn't match. If the field has multiple values, the filter matches if it matches any one of the values. |
| `Action` | [ClientCertificateIdentityFilterAction](shapes-1.md#clientcertificateidentityfilteraction) | yes |  | The action to take when the client certificate matches the filter. The only supported action is `accept`. |
| `MatchType` | [ClientCertificateIdentityFilterMatchType](shapes-1.md#clientcertificateidentityfiltermatchtype) | yes |  | The match type. The possible values are `exact` and `prefix`.<br>For the `subject-cn`, `subject-ou`, and `san-dns` fields, matching is case-insensitive. For the `san-uri` field, the scheme and host are matched case-insensitively, and the rest of the URI is matched case-sensitively. |
| `Value` | string | yes | length 1..256 | The value to match. The value must be 1–256 printable ASCII characters.<br>If the field is `san-uri`, the value must begin with a letter. Before the first colon, the value can contain only letters, digits, plus signs (+), hyphens (-), or periods (.). If the match type is `exact`, the value must contain a colon. For example, `spiffe://example.com/workload` is a valid value. |

### ClientCertificateIdentityFilterAction

- Kind: enum

| Value | Description |
|---|---|
| `accept` |  |

### ClientCertificateIdentityFilterField

- Kind: enum

| Value | Description |
|---|---|
| `subject-cn` |  |
| `subject-ou` |  |
| `san-dns` |  |
| `san-uri` |  |

### ClientCertificateIdentityFilterMatchType

- Kind: enum

| Value | Description |
|---|---|
| `exact` |  |
| `prefix` |  |

### DeleteAssociationSameAccountException

- Kind: structure (error, client, HTTP 400)
- The specified association can't be within the same account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DescribeTargetHealthInputIncludeEnum

- Kind: enum

| Value | Description |
|---|---|
| `AnomalyDetection` |  |
| `All` |  |

### DescribeTrustStoreRevocation

- Kind: structure
- Information about the revocations used by a trust store.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrustStoreArn` | string | no |  | The Amazon Resource Name (ARN) of the trust store. |
| `RevocationId` | long | no |  | The revocation ID of a revocation file in use. |
| `RevocationType` | [RevocationType](shapes-1.md#revocationtype) | no |  | The type of revocation file. |
| `NumberOfRevokedEntries` | long | no |  | The number of revoked certificates. |

### DuplicateListenerException

- Kind: structure (error, client, HTTP 400)
- A listener with the specified port already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DuplicateLoadBalancerNameException

- Kind: structure (error, client, HTTP 400)
- A load balancer with the specified name already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DuplicateTagKeysException

- Kind: structure (error, client, HTTP 400)
- A tag key was specified more than once.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DuplicateTargetGroupNameException

- Kind: structure (error, client, HTTP 400)
- A target group with the specified name already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DuplicateTrustStoreNameException

- Kind: structure (error, client, HTTP 400)
- A trust store with the specified name already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### EnablePrefixForIpv6SourceNatEnum

- Kind: enum

| Value | Description |
|---|---|
| `on` |  |
| `off` |  |

### EnforceSecurityGroupInboundRulesOnPrivateLinkTrafficEnum

- Kind: enum

| Value | Description |
|---|---|
| `on` |  |
| `off` |  |

### FixedResponseActionConfig

- Kind: structure
- Information about an action that returns a custom HTTP response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MessageBody` | string | no | length 0..1024 | The message. |
| `StatusCode` | string | yes | pattern `^(2\|4\|5)\d\d$` | The HTTP response code (2XX, 4XX, or 5XX). |
| `ContentType` | string | no | length 0..32 | The content type.<br>Valid Values: text/plain \| text/css \| text/html \| application/javascript \| application/json |

### ForwardActionConfig

- Kind: structure
- Information about a forward action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetGroups` | list<[TargetGroupTuple](shapes-1.md#targetgrouptuple)> | no |  | The target groups. |
| `TargetGroupStickinessConfig` | [TargetGroupStickinessConfig](shapes-1.md#targetgroupstickinessconfig) | no |  | The target group stickiness for the rule. |

### HealthUnavailableException

- Kind: structure (error, server, HTTP 500)
- The health of the specified targets could not be retrieved due to an internal error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### HostHeaderConditionConfig

- Kind: structure
- Information about a host header condition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Values` | list<string> | no |  | The host names. The maximum length of each string is 128 characters. The comparison is case insensitive. The following wildcard characters are supported: \* (matches 0 or more characters) and ? (matches exactly 1 character). You must include at least one "." character. You can include only alphabetical characters after the final "." character.<br>If you specify multiple strings, the condition is satisfied if one of the strings matches the host name. |
| `RegexValues` | list<string> | no |  | The regular expressions to compare against the host header. The maximum length of each string is 128 characters. |

### HostHeaderRewriteConfig

- Kind: structure
- Information about a host header rewrite transform. This transform matches a pattern in the host header in an HTTP request and replaces it with the specified string.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Rewrites` | list<[RewriteConfig](shapes-1.md#rewriteconfig)> | no |  | The host header rewrite transform. Each transform consists of a regular expression to match and a replacement string. |

### HttpHeaderConditionConfig

- Kind: structure
- Information about an HTTP header condition.<br>There is a set of standard HTTP header fields. You can also define custom HTTP header fields.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HttpHeaderName` | string | no |  | The name of the HTTP header field. The maximum length is 40 characters. The header name is case insensitive. The allowed characters are specified by RFC 7230. Wildcards are not supported.<br>You can't use an HTTP header condition to specify the host header. Instead, use a [host condition](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/load-balancer-listeners.html#host-conditions). |
| `Values` | list<string> | no |  | The strings to compare against the value of the HTTP header. The maximum length of each string is 128 characters. The comparison strings are case insensitive. The following wildcard characters are supported: \* (matches 0 or more characters) and ? (matches exactly 1 character).<br>If the same header appears multiple times in the request, we search them in order until a match is found.<br>If you specify multiple strings, the condition is satisfied if one of the strings matches the value of the HTTP header. To require that all of the strings are a match, create one condition per string. |
| `RegexValues` | list<string> | no |  | The regular expression to compare against the HTTP header. The maximum length of each string is 128 characters. |

### HttpRequestMethodConditionConfig

- Kind: structure
- Information about an HTTP method condition.<br>HTTP defines a set of request methods, also referred to as HTTP verbs. For more information, see the [HTTP Method Registry](https://www.iana.org/assignments/http-methods/http-methods.xhtml). You can also define custom HTTP methods.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Values` | list<string> | no |  | The name of the request method. The maximum length is 40 characters. The allowed characters are A-Z, hyphen (-), and underscore (\_). The comparison is case sensitive. Wildcards are not supported; therefore, the method name must be an exact match.<br>If you specify multiple strings, the condition is satisfied if one of the strings matches the HTTP request method. We recommend that you route GET and HEAD requests in the same way, because the response to a HEAD request may be cached. |

### IncompatibleProtocolsException

- Kind: structure (error, client, HTTP 400)
- The specified configuration is not valid with this protocol.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InsufficientCapacityException

- Kind: structure (error, server, HTTP 500)
- There is insufficient capacity to reserve.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidCaCertificatesBundleException

- Kind: structure (error, client, HTTP 400)
- The specified ca certificate bundle is in an invalid format, or corrupt.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidConfigurationRequestException

- Kind: structure (error, client, HTTP 400)
- The requested configuration is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidLoadBalancerActionException

- Kind: structure (error, client, HTTP 400)
- The requested action is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidRevocationContentException

- Kind: structure (error, client, HTTP 400)
- The provided revocation file is an invalid format, or uses an incorrect algorithm.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidSchemeException

- Kind: structure (error, client, HTTP 400)
- The requested scheme is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidSecurityGroupException

- Kind: structure (error, client, HTTP 400)
- The specified security group does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidSubnetException

- Kind: structure (error, client, HTTP 400)
- The specified subnet is out of available addresses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidTargetException

- Kind: structure (error, client, HTTP 400)
- The specified target does not exist, is not in the same VPC as the target group, or has an unsupported instance type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### IpAddressType

- Kind: enum

| Value | Description |
|---|---|
| `ipv4` |  |
| `dualstack` |  |
| `dualstack-without-public-ipv4` |  |

### IpamPools

- Kind: structure
- An IPAM pool is a collection of IP address CIDRs. IPAM pools enable you to organize your IP addresses according to your routing and security needs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ipv4IpamPoolId` | string | no | length 0..1000; pattern `^(ipam-pool-)[a-zA-Z0-9]+$` | The ID of the IPv4 IPAM pool. |

### JwtValidationActionAdditionalClaim

- Kind: structure
- Information about an additional claim to validate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Format` | [JwtValidationActionAdditionalClaimFormatEnum](shapes-1.md#jwtvalidationactionadditionalclaimformatenum) | yes |  | The format of the claim value. |
| `Name` | string | yes |  | The name of the claim. You can't specify `exp`, `iss`, `nbf`, or `iat` because we validate them by default. |
| `Values` | list<string> | yes |  | The claim value. The maximum size of the list is 10. Each value can be up to 256 characters in length. If the format is `space-separated-values`, the values can't include spaces. |

### JwtValidationActionAdditionalClaimFormatEnum

- Kind: enum

| Value | Description |
|---|---|
| `single-string` |  |
| `string-array` |  |
| `space-separated-values` |  |

### JwtValidationActionConfig

- Kind: structure
- Information about a JSON Web Token (JWT) validation action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JwksEndpoint` | string | yes |  | The JSON Web Key Set (JWKS) endpoint. This endpoint contains JSON Web Keys (JWK) that are used to validate signatures from the provider.<br>This must be a full URL, including the HTTPS protocol, the domain, and the path. The maximum length is 256 characters. |
| `Issuer` | string | yes |  | The issuer of the JWT. The maximum length is 256 characters. |
| `AdditionalClaims` | list<[JwtValidationActionAdditionalClaim](shapes-1.md#jwtvalidationactionadditionalclaim)> | no |  | Additional claims to validate. The maximum size of the list is 10. We validate the `exp`, `iss`, `nbf`, and `iat` claims by default. |

### Limit

- Kind: structure
- Information about an Elastic Load Balancing resource limit for your Amazon Web Services account.<br>For more information, see the following:<br>- [Quotas for your Application Load Balancers](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/load-balancer-limits.html)<br>- [Quotas for your Network Load Balancers](https://docs.aws.amazon.com/elasticloadbalancing/latest/network/load-balancer-limits.html)<br>- [Quotas for your Gateway Load Balancers](https://docs.aws.amazon.com/elasticloadbalancing/latest/gateway/quotas-limits.html)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the limit. |
| `Max` | string | no |  | The maximum value of the limit. |

### Listener

- Kind: structure
- Information about a listener.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ListenerArn` | string | no |  | The Amazon Resource Name (ARN) of the listener. |
| `LoadBalancerArn` | string | no |  | The Amazon Resource Name (ARN) of the load balancer. |
| `Port` | integer | no | range 1..65535 | The port on which the load balancer is listening. |
| `Protocol` | [ProtocolEnum](shapes-1.md#protocolenum) | no |  | The protocol for connections from clients to the load balancer. |
| `Certificates` | list<[Certificate](shapes-1.md#certificate)> | no |  | [HTTPS or TLS listener] The default certificate for the listener. |
| `SslPolicy` | string | no |  | [HTTPS or TLS listener] The security policy that defines which protocols and ciphers are supported. |
| `DefaultActions` | list<[Action](shapes-1.md#action)> | no |  | The default actions for the listener. |
| `AlpnPolicy` | list<string> | no |  | [TLS listener] The name of the Application-Layer Protocol Negotiation (ALPN) policy. |
| `MutualAuthentication` | [MutualAuthenticationAttributes](shapes-1.md#mutualauthenticationattributes) | no |  | The mutual authentication configuration information. |

### ListenerAttribute

- Kind: structure
- Information about a listener attribute.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 0..256; pattern `^[a-zA-Z0-9._]+$` | The name of the attribute.<br>The following attribute is supported by Network Load Balancers, and Gateway Load Balancers.<br>- `tcp.idle_timeout.seconds` - The tcp idle timeout value, in seconds. The valid range is 60-6000 seconds. The default is 350 seconds.<br>The following attribute is only supported by Gateway Load Balancers:<br>- `send_tcp_reset.on_idle_timeout.enabled` – Specifies whether the Gateway Load Balancer sends a TCP Reset to the sender of traffic when a TCP flow's idle timeout expires. This attribute also applies to non-SYN TCP packets received for flows that are not in the flow table. The value is `true` or `false`. The default is `false`.<br>The following attributes are only supported by Application Load Balancers.<br>- `routing.http.request.x_amzn_mtls_clientcert_serial_number.header_name` - Enables you to modify the header name of the X-Amzn-Mtls-Clientcert-Serial-Number HTTP request header.<br>- `routing.http.request.x_amzn_mtls_clientcert_issuer.header_name` - Enables you to modify the header name of the X-Amzn-Mtls-Clientcert-Issuer HTTP request header.<br>- `routing.http.request.x_amzn_mtls_clientcert_subject.header_name` - Enables you to modify the header name of the X-Amzn-Mtls-Clientcert-Subject HTTP request header.<br>- `routing.http.request.x_amzn_mtls_clientcert_validity.header_name` - Enables you to modify the header name of the X-Amzn-Mtls-Clientcert-Validity HTTP request header.<br>- `routing.http.request.x_amzn_mtls_clientcert_leaf.header_name` - Enables you to modify the header name of the X-Amzn-Mtls-Clientcert-Leaf HTTP request header.<br>- `routing.http.request.x_amzn_mtls_clientcert.header_name` - Enables you to modify the header name of the X-Amzn-Mtls-Clientcert HTTP request header.<br>- `routing.http.request.x_amzn_tls_version.header_name` - Enables you to modify the header name of the X-Amzn-Tls-Version HTTP request header.<br>- `routing.http.request.x_amzn_tls_cipher_suite.header_name` - Enables you to modify the header name of the X-Amzn-Tls-Cipher-Suite HTTP request header.<br>- `routing.http.response.server.enabled` - Enables you to allow or remove the HTTP response server header.<br>- `routing.http.response.strict_transport_security.header_value` - Informs browsers that the site should only be accessed using HTTPS, and that any future attempts to access it using HTTP should automatically be converted to HTTPS.<br>- `routing.http.response.access_control_allow_origin.header_value` - Specifies which origins are allowed to access the server.<br>- `routing.http.response.access_control_allow_methods.header_value` - Returns which HTTP methods are allowed when accessing the server from a different origin.<br>- `routing.http.response.access_control_allow_headers.header_value` - Specifies which headers can be used during the request.<br>- `routing.http.response.access_control_allow_credentials.header_value` - Indicates whether the browser should include credentials such as cookies or authentication when making requests.<br>- `routing.http.response.access_control_expose_headers.header_value` - Returns which headers the browser can expose to the requesting client.<br>- `routing.http.response.access_control_max_age.header_value` - Specifies how long the results of a preflight request can be cached, in seconds.<br>- `routing.http.response.content_security_policy.header_value` - Specifies restrictions enforced by the browser to help minimize the risk of certain types of security threats.<br>- `routing.http.response.x_content_type_options.header_value` - Indicates whether the MIME types advertised in the Content-Type headers should be followed and not be changed.<br>- `routing.http.response.x_frame_options.header_value` - Indicates whether the browser is allowed to render a page in a frame, iframe, embed or object. |
| `Value` | string | no |  | The value of the attribute. |

### ListenerNotFoundException

- Kind: structure (error, client, HTTP 400)
- The specified listener does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### LoadBalancer

- Kind: structure
- Information about a load balancer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerArn` | string | no |  | The Amazon Resource Name (ARN) of the load balancer. |
| `DNSName` | string | no |  | The public DNS name of the load balancer. |
| `CanonicalHostedZoneId` | string | no |  | The ID of the Amazon Route 53 hosted zone associated with the load balancer. |
| `CreatedTime` | timestamp | no |  | The date and time the load balancer was created. |
| `LoadBalancerName` | string | no |  | The name of the load balancer. |
| `Scheme` | [LoadBalancerSchemeEnum](shapes-1.md#loadbalancerschemeenum) | no |  | The nodes of an Internet-facing load balancer have public IP addresses. The DNS name of an Internet-facing load balancer is publicly resolvable to the public IP addresses of the nodes. Therefore, Internet-facing load balancers can route requests from clients over the internet.<br>The nodes of an internal load balancer have only private IP addresses. The DNS name of an internal load balancer is publicly resolvable to the private IP addresses of the nodes. Therefore, internal load balancers can route requests only from clients with access to the VPC for the load balancer. |
| `VpcId` | string | no |  | The ID of the VPC for the load balancer. |
| `State` | [LoadBalancerState](shapes-1.md#loadbalancerstate) | no |  | The state of the load balancer. |
| `Type` | [LoadBalancerTypeEnum](shapes-1.md#loadbalancertypeenum) | no |  | The type of load balancer. |
| `AvailabilityZones` | list<[AvailabilityZone](shapes-1.md#availabilityzone)> | no |  | The subnets for the load balancer. |
| `SecurityGroups` | list<string> | no |  | The IDs of the security groups for the load balancer. |
| `IpAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | no |  | The type of IP addresses used for public or private connections by the subnets attached to your load balancer.<br>[Application Load Balancers] The possible values are `ipv4` (IPv4 addresses), `dualstack` (IPv4 and IPv6 addresses), and `dualstack-without-public-ipv4` (public IPv6 addresses and private IPv4 and IPv6 addresses).<br>[Network Load Balancers and Gateway Load Balancers] The possible values are `ipv4` (IPv4 addresses) and `dualstack` (IPv4 and IPv6 addresses). |
| `CustomerOwnedIpv4Pool` | string | no | length 0..256; pattern `^(ipv4pool-coip-)[a-zA-Z0-9]+$` | [Application Load Balancers on Outposts] The ID of the customer-owned address pool. |
| `EnforceSecurityGroupInboundRulesOnPrivateLinkTraffic` | string | no |  | Indicates whether to evaluate inbound security group rules for traffic sent to a Network Load Balancer through Amazon Web Services PrivateLink. |
| `EnablePrefixForIpv6SourceNat` | [EnablePrefixForIpv6SourceNatEnum](shapes-1.md#enableprefixforipv6sourcenatenum) | no |  | [Network Load Balancers with UDP listeners] Indicates whether to use an IPv6 prefix from each subnet for source NAT. The IP address type must be `dualstack`. The default value is `off`. |
| `IpamPools` | [IpamPools](shapes-1.md#ipampools) | no |  | [Application Load Balancers] The IPAM pool in use by the load balancer, if configured. |

### LoadBalancerAddress

- Kind: structure
- Information about a static IP address for a load balancer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IpAddress` | string | no |  | The static IP address. |
| `AllocationId` | string | no |  | [Network Load Balancers] The allocation ID of the Elastic IP address for an internal-facing load balancer. |
| `PrivateIPv4Address` | string | no |  | [Network Load Balancers] The private IPv4 address for an internal load balancer. |
| `IPv6Address` | string | no |  | [Network Load Balancers] The IPv6 address. |

### LoadBalancerAttribute

- Kind: structure
- Information about a load balancer attribute.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 0..256; pattern `^[a-zA-Z0-9._]+$` | The name of the attribute.<br>The following attributes are supported by all load balancers:<br>- `deletion_protection.enabled` - Indicates whether deletion protection is enabled. The value is `true` or `false`. The default is `false`.<br>- `load_balancing.cross_zone.enabled` - Indicates whether cross-zone load balancing is enabled. The possible values are `true` and `false`. The default for Network Load Balancers and Gateway Load Balancers is `false`. The default for Application Load Balancers is `true`, and can't be changed.<br>The following attributes are supported by both Application Load Balancers and Network Load Balancers:<br>- `access_logs.s3.enabled` - Indicates whether access logs are enabled. The value is `true` or `false`. The default is `false`.<br>- `access_logs.s3.bucket` - The name of the S3 bucket for the access logs. This attribute is required if access logs are enabled. The bucket must exist in the same region as the load balancer and have a bucket policy that grants Elastic Load Balancing permissions to write to the bucket.<br>- `access_logs.s3.prefix` - The prefix for the location in the S3 bucket for the access logs.<br>- `ipv6.deny_all_igw_traffic` - Blocks internet gateway (IGW) access to the load balancer. It is set to `false` for internet-facing load balancers and `true` for internal load balancers, preventing unintended access to your internal load balancer through an internet gateway.<br>- `zonal_shift.config.enabled` - Indicates whether zonal shift is enabled. The possible values are `true` and `false`. The default is `false`.<br>The following attributes are supported by only Application Load Balancers:<br>- `idle_timeout.timeout_seconds` - The idle timeout value, in seconds. The valid range is 1-4000 seconds. The default is 60 seconds.<br>- `client_keep_alive.seconds` - The client keep alive value, in seconds. The valid range is 60-604800 seconds. The default is 3600 seconds.<br>- `connection_logs.s3.enabled` - Indicates whether connection logs are enabled. The value is `true` or `false`. The default is `false`.<br>- `connection_logs.s3.bucket` - The name of the S3 bucket for the connection logs. This attribute is required if connection logs are enabled. The bucket must exist in the same region as the load balancer and have a bucket policy that grants Elastic Load Balancing permissions to write to the bucket.<br>- `connection_logs.s3.prefix` - The prefix for the location in the S3 bucket for the connection logs.<br>- `health_check_logs.s3.enabled` - Indicates whether health check logs are enabled. The value is `true` or `false`. The default is `false`.<br>- `health_check_logs.s3.bucket` - The name of the S3 bucket for the health check logs. This attribute is required if health check logs are enabled. The bucket must exist in the same region as the load balancer and have a bucket policy that grants Elastic Load Balancing permissions to write to the bucket.<br>- `health_check_logs.s3.prefix` - The prefix for the location in the S3 bucket for the health check logs.<br>- `routing.http.desync_mitigation_mode` - Determines how the load balancer handles requests that might pose a security risk to your application. The possible values are `monitor`, `defensive`, and `strictest`. The default is `defensive`.<br>- `routing.http.drop_invalid_header_fields.enabled` - Indicates whether HTTP headers with invalid header fields are removed by the load balancer (`true`) or routed to targets (`false`). The default is `false`.<br>- `routing.http.preserve_host_header.enabled` - Indicates whether the Application Load Balancer should preserve the `Host` header in the HTTP request and send it to the target without any change. The possible values are `true` and `false`. The default is `false`.<br>- `routing.http.x_amzn_tls_version_and_cipher_suite.enabled` - Indicates whether the two headers (`x-amzn-tls-version` and `x-amzn-tls-cipher-suite`), which contain information about the negotiated TLS version and cipher suite, are added to the client request before sending it to the target. The `x-amzn-tls-version` header has information about the TLS protocol version negotiated with the client, and the `x-amzn-tls-cipher-suite` header has information about the cipher suite negotiated with the client. Both headers are in OpenSSL format. The possible values for the attribute are `true` and `false`. The default is `false`.<br>- `routing.http.x_amzn_tls_kx.enabled` - Indicates whether the `x-amzn-tls-kx` header, which contains information about the negotiated key exchange group, is added to the client request before sending it to the target. The `x-amzn-tls-kx` header uses IANA TLS Supported Groups registry naming. The possible values for the attribute are `true` and `false`. The default is `false`.<br>- `routing.http.xff_client_port.enabled` - Indicates whether the `X-Forwarded-For` header should preserve the source port that the client used to connect to the load balancer. The possible values are `true` and `false`. The default is `false`.<br>- `routing.http.xff_header_processing.mode` - Enables you to modify, preserve, or remove the `X-Forwarded-For` header in the HTTP request before the Application Load Balancer sends the request to the target. The possible values are `append`, `preserve`, and `remove`. The default is `append`.<br>- If the value is `append`, the Application Load Balancer adds the client IP address (of the last hop) to the `X-Forwarded-For` header in the HTTP request before it sends it to targets.<br>- If the value is `preserve` the Application Load Balancer preserves the `X-Forwarded-For` header in the HTTP request, and sends it to targets without any change.<br>- If the value is `remove`, the Application Load Balancer removes the `X-Forwarded-For` header in the HTTP request before it sends it to targets.<br>- `routing.http2.enabled` - Indicates whether clients can connect to the load balancer using HTTP/2. If `true`, clients can connect using HTTP/2 or HTTP/1.1. However, all client requests are subject to the stricter HTTP/2 header validation rules. For example, message header names must contain only alphanumeric characters and hyphens. If `false`, clients must connect using HTTP/1.1. The default is `true`.<br>- `waf.fail_open.enabled` - Indicates whether to allow a WAF-enabled load balancer to route requests to targets if it is unable to forward the request to Amazon Web Services WAF. The possible values are `true` and `false`. The default is `false`.<br>The following attributes are supported by only Network Load Balancers:<br>- `dns_record.client_routing_policy` - Indicates how traffic is distributed among the load balancer Availability Zones. The possible values are `availability_zone_affinity` with 100 percent zonal affinity, `partial_availability_zone_affinity` with 85 percent zonal affinity, and `any_availability_zone` with 0 percent zonal affinity.<br>- `secondary_ips.auto_assigned.per_subnet` - The number of secondary IP addresses to configure for your load balancer nodes. Use to address port allocation errors if you can't add targets. The valid range is 0 to 7. The default is 0. After you set this value, you can't decrease it. |
| `Value` | string | no | length 0..1024 | The value of the attribute. |

### LoadBalancerNotFoundException

- Kind: structure (error, client, HTTP 400)
- The specified load balancer does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### LoadBalancerSchemeEnum

- Kind: enum

| Value | Description |
|---|---|
| `internet-facing` |  |
| `internal` |  |

### LoadBalancerState

- Kind: structure
- Information about the state of the load balancer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [LoadBalancerStateEnum](shapes-1.md#loadbalancerstateenum) | no |  | The state code. The initial state of the load balancer is `provisioning`. After the load balancer is fully set up and ready to route traffic, its state is `active`. If load balancer is routing traffic but does not have the resources it needs to scale, its state is`active_impaired`. If the load balancer could not be set up, its state is `failed`. |
| `Reason` | string | no |  | A description of the state. |

### LoadBalancerStateEnum

- Kind: enum

| Value | Description |
|---|---|
| `active` |  |
| `provisioning` |  |
| `active_impaired` |  |
| `failed` |  |

### LoadBalancerTypeEnum

- Kind: enum

| Value | Description |
|---|---|
| `application` |  |
| `network` |  |
| `gateway` |  |

### Matcher

- Kind: structure
- The codes to use when checking for a successful response from a target. If the protocol version is gRPC, these are gRPC codes. Otherwise, these are HTTP codes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HttpCode` | string | no |  | For Application Load Balancers, you can specify values between 200 and 499, with the default value being 200. You can specify multiple values (for example, "200,202") or a range of values (for example, "200-299").<br>For Network Load Balancers, you can specify values between 200 and 599, with the default value being 200-399. You can specify multiple values (for example, "200,202") or a range of values (for example, "200-299").<br>For Gateway Load Balancers, this must be "200–399".<br>Note that when using shorthand syntax, some values such as commas need to be escaped. |
| `GrpcCode` | string | no |  | You can specify values between 0 and 99. You can specify multiple values (for example, "0,1") or a range of values (for example, "0-5"). The default value is 12. |

### MinimumLoadBalancerCapacity

- Kind: structure
- The minimum capacity for a load balancer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CapacityUnits` | integer | no |  | The number of capacity units. |

### MitigationInEffectEnum

- Kind: enum

| Value | Description |
|---|---|
| `yes` |  |
| `no` |  |

### MutualAuthenticationAttributes

- Kind: structure
- Information about the mutual authentication attributes of a listener.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Mode` | string | no |  | The client certificate handling method. The default value is `off`.<br>[Application Load Balancers] The possible values are `off`, `passthrough`, and `verify`.<br>[Network Load Balancers] The possible values are `off` and `verify`. |
| `TrustStoreArn` | string | no |  | The Amazon Resource Name (ARN) of the trust store. |
| `IgnoreClientCertificateExpiry` | boolean | no |  | Indicates whether expired client certificates are ignored. |
| `TrustStoreAssociationStatus` | [TrustStoreAssociationStatusEnum](shapes-1.md#truststoreassociationstatusenum) | no |  | Indicates a shared trust stores association status. |
| `AdvertiseTrustStoreCaNames` | [AdvertiseTrustStoreCaNamesEnum](shapes-1.md#advertisetruststorecanamesenum) | no |  | Indicates whether trust store CA certificate names are advertised. |
| `ClientCertificateIdentityFilters` | list<[ClientCertificateIdentityFilter](shapes-1.md#clientcertificateidentityfilter)> | no | length 0..100 | [Network Load Balancers] The client certificate identity filters. The load balancer admits a connection only if the client certificate matches at least one filter. If you don't specify any filters, the load balancer admits every client certificate that passes trust store validation and revocation checks.<br>You can specify filters only when the mode is `verify`. You can specify up to 100 filters per listener. |

### OperationNotPermittedException

- Kind: structure (error, client, HTTP 400)
- This operation is not allowed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### PathPatternConditionConfig

- Kind: structure
- Information about a path pattern condition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Values` | list<string> | no |  | The path patterns to compare against the request URL. The maximum length of each string is 128 characters. The comparison is case sensitive. The following wildcard characters are supported: \* (matches 0 or more characters) and ? (matches exactly 1 character).<br>If you specify multiple strings, the condition is satisfied if one of them matches the request URL. The path pattern is compared only to the path of the URL, not to its query string. To compare against the query string, use a [query string condition](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/load-balancer-listeners.html#query-string-conditions). |
| `RegexValues` | list<string> | no |  | The regular expressions to compare against the request URL. The maximum length of each string is 128 characters. |

### PriorRequestNotCompleteException

- Kind: structure (error, client, HTTP 429)
- This operation is not allowed while a prior request has not been completed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### PriorityInUseException

- Kind: structure (error, client, HTTP 400)
- The specified priority is in use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ProtocolEnum

- Kind: enum

| Value | Description |
|---|---|
| `HTTP` |  |
| `HTTPS` |  |
| `TCP` |  |
| `TLS` |  |
| `UDP` |  |
| `TCP_UDP` |  |
| `GENEVE` |  |
| `QUIC` |  |
| `TCP_QUIC` |  |

### QueryStringConditionConfig

- Kind: structure
- Information about a query string condition.<br>The query string component of a URI starts after the first '?' character and is terminated by either a '#' character or the end of the URI. A typical query string contains key/value pairs separated by '&' characters. The allowed characters are specified by RFC 3986. Any character can be percentage encoded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Values` | list<[QueryStringKeyValuePair](shapes-1.md#querystringkeyvaluepair)> | no |  | The key/value pairs or values to find in the query string. The maximum length of each string is 128 characters. The comparison is case insensitive. The following wildcard characters are supported: \* (matches 0 or more characters) and ? (matches exactly 1 character). To search for a literal '\*' or '?' character in a query string, you must escape these characters in `Values` using a '\' character.<br>If you specify multiple key/value pairs or values, the condition is satisfied if one of them is found in the query string. |

### QueryStringKeyValuePair

- Kind: structure
- Information about a key/value pair.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no |  | The key. You can omit the key. |
| `Value` | string | no |  | The value. |

### RedirectActionConfig

- Kind: structure
- Information about a redirect action.<br>A URI consists of the following components: protocol://hostname:port/path?query. You must modify at least one of the following components to avoid a redirect loop: protocol, hostname, port, or path. Any components that you do not modify retain their original values.<br>You can reuse URI components using the following reserved keywords:<br>- #{protocol}<br>- #{host}<br>- #{port}<br>- #{path} (the leading "/" is removed)<br>- #{query}<br>For example, you can change the path to "/new/#{path}", the hostname to "example.#{host}", or the query to "#{query}&value=xyz".

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Protocol` | string | no | pattern `^(HTTPS?\|#\{protocol\})$` | The protocol. You can specify HTTP, HTTPS, or #{protocol}. You can redirect HTTP to HTTP, HTTP to HTTPS, and HTTPS to HTTPS. You can't redirect HTTPS to HTTP. |
| `Port` | string | no |  | The port. You can specify a value from 1 to 65535 or #{port}. |
| `Host` | string | no | length 1..128 | The hostname. This component is not percent-encoded. The hostname can contain #{host}. |
| `Path` | string | no | length 1..128 | The absolute path, starting with the leading "/". This component is not percent-encoded. The path can contain #{host}, #{path}, and #{port}. |
| `Query` | string | no | length 0..128 | The query parameters, URL-encoded when necessary, but not percent-encoded. Do not include the leading "?", as it is automatically added. You can specify any of the reserved keywords. |
| `StatusCode` | [RedirectActionStatusCodeEnum](shapes-1.md#redirectactionstatuscodeenum) | yes |  | The HTTP redirect code. The redirect is either permanent (HTTP 301) or temporary (HTTP 302). |

### RedirectActionStatusCodeEnum

- Kind: enum

| Value | Description |
|---|---|
| `HTTP_301` |  |
| `HTTP_302` |  |

### RemoveIpamPoolEnum

- Kind: enum

| Value | Description |
|---|---|
| `ipv4` |  |

### ResourceInUseException

- Kind: structure (error, client, HTTP 400)
- A specified resource is in use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 400)
- The specified resource does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### RevocationContent

- Kind: structure
- Information about a revocation file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Bucket` | string | no |  | The Amazon S3 bucket for the revocation file. |
| `S3Key` | string | no |  | The Amazon S3 path for the revocation file. |
| `S3ObjectVersion` | string | no |  | The Amazon S3 object version of the revocation file. |
| `RevocationType` | [RevocationType](shapes-1.md#revocationtype) | no |  | The type of revocation file. |

### RevocationContentNotFoundException

- Kind: structure (error, client, HTTP 400)
- The specified revocation file does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### RevocationIdNotFoundException

- Kind: structure (error, client, HTTP 400)
- The specified revocation ID does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### RevocationType

- Kind: enum

| Value | Description |
|---|---|
| `CRL` |  |

### RewriteConfig

- Kind: structure
- Information about a rewrite transform. This transform matches a pattern and replaces it with the specified string.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Regex` | string | yes |  | The regular expression to match in the input string. The maximum length of the string is 1,024 characters. |
| `Replace` | string | yes |  | The replacement string to use when rewriting the matched input. The maximum length of the string is 1,024 characters. You can specify capture groups in the regular expression (for example, $1 and $2). |

### RuleCondition

- Kind: structure
- Information about a condition for a rule.<br>Each rule can optionally include up to one of each of the following conditions: `http-request-method`, `host-header`, `path-pattern`, and `source-ip`. Each rule can also optionally include one or more of each of the following conditions: `http-header` and `query-string`. Note that the value for a condition can't be empty.<br>For Network Load Balancer listener rules, the only supported condition is `source-ip`. Use `SourceIpConfig` with `IpAddressType` to match on the IP address type of the source traffic (`ipv4` or `ipv6`).<br>For more information, see [Quotas for your Application Load Balancers](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/load-balancer-limits.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Field` | string | no | length 0..64 | The name of the field. The possible values are:<br>- `http-header` – [ALB] Matches on an HTTP header field.<br>- `http-request-method` – [ALB] Matches on the HTTP request method.<br>- `host-header` – [ALB] Matches on the host header.<br>- `path-pattern` – [ALB] Matches on the URL path of the request.<br>- `query-string` – [ALB] Matches on a query string parameter.<br>- `source-ip` – [ALB, NLB] Matches on the source IP address. For ALB, use `SourceIpConfig` with `Values` to specify CIDR ranges. For NLB, use `SourceIpConfig` with `IpAddressType` to match the IP address type (`ipv4` or `ipv6`). |
| `Values` | list<string> | no |  | The condition value. Specify only when `Field` is `host-header` or `path-pattern`. Alternatively, to specify multiple host names or multiple path patterns, use `HostHeaderConfig` or `PathPatternConfig`.<br>If `Field` is `host-header` and you are not using `HostHeaderConfig`, you can specify a single host name (for example, my.example.com) in `Values`. A host name is case insensitive, can be up to 128 characters in length, and can contain any of the following characters.<br>- A-Z, a-z, 0-9<br>- - .<br>- \* (matches 0 or more characters)<br>- ? (matches exactly 1 character)<br>If `Field` is `path-pattern` and you are not using `PathPatternConfig`, you can specify a single path pattern (for example, /img/\*) in `Values`. A path pattern is case-sensitive, can be up to 128 characters in length, and can contain any of the following characters.<br>- A-Z, a-z, 0-9<br>- \_ - . $ / ~ " ' @ : +<br>- & (using &)<br>- \* (matches 0 or more characters)<br>- ? (matches exactly 1 character) |
| `HostHeaderConfig` | [HostHeaderConditionConfig](shapes-1.md#hostheaderconditionconfig) | no |  | Information for a host header condition. Specify only when `Field` is `host-header`. |
| `PathPatternConfig` | [PathPatternConditionConfig](shapes-1.md#pathpatternconditionconfig) | no |  | Information for a path pattern condition. Specify only when `Field` is `path-pattern`. |
| `HttpHeaderConfig` | [HttpHeaderConditionConfig](shapes-1.md#httpheaderconditionconfig) | no |  | Information for an HTTP header condition. Specify only when `Field` is `http-header`. |
| `QueryStringConfig` | [QueryStringConditionConfig](shapes-1.md#querystringconditionconfig) | no |  | Information for a query string condition. Specify only when `Field` is `query-string`. |
| `HttpRequestMethodConfig` | [HttpRequestMethodConditionConfig](shapes-1.md#httprequestmethodconditionconfig) | no |  | Information for an HTTP method condition. Specify only when `Field` is `http-request-method`. |
| `SourceIpConfig` | [SourceIpConditionConfig](shapes-1.md#sourceipconditionconfig) | no |  | Information for a source IP condition. Specify only when `Field` is `source-ip`. |
| `RegexValues` | list<string> | no |  | The regular expressions to match against the condition field. The maximum length of each string is 128 characters. Specify only when `Field` is `http-header`, `host-header`, or `path-pattern`. |

### RuleNotFoundException

- Kind: structure (error, client, HTTP 400)
- The specified rule does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### RulePriorityPair

- Kind: structure
- Information about the priorities for the rules for a listener.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleArn` | string | no |  | The Amazon Resource Name (ARN) of the rule. |
| `Priority` | integer | no | range 1..50000 | The rule priority. |

### SSLPolicyNotFoundException

- Kind: structure (error, client, HTTP 400)
- The specified SSL policy does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### SourceIpAddressTypeEnum

- Kind: enum

| Value | Description |
|---|---|
| `ipv4` |  |
| `ipv6` |  |

### SourceIpConditionConfig

- Kind: structure
- Information about a source IP condition.<br>You can use this condition to route based on the IP address of the source that connects to the load balancer. If a client is behind a proxy, this is the IP address of the proxy not the IP address of the client.<br>For Application Load Balancers, use `Values` to specify CIDR ranges. For Network Load Balancers, use `IpAddressType` to match on the IP address type of the source traffic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Values` | list<string> | no |  | The source IP addresses, in CIDR format. You can use both IPv4 and IPv6 addresses. Wildcards are not supported.<br>If you specify multiple addresses, the condition is satisfied if the source IP address of the request matches one of the CIDR blocks. This condition is not satisfied by the addresses in the X-Forwarded-For header. To search for addresses in the X-Forwarded-For header, use an [HTTP header condition](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/load-balancer-listeners.html#http-header-conditions).<br>The total number of values must be less than, or equal to five. |
| `IpAddressType` | [SourceIpAddressTypeEnum](shapes-1.md#sourceipaddresstypeenum) | no |  | The IP address type for Network Load Balancers.<br>The valid values are:<br>- `ipv4` – IPv4 addresses only.<br>- `ipv6` – IPv6 addresses only. |

### SslPolicy

- Kind: structure
- Information about a policy used for SSL negotiation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SslProtocols` | list<string> | no |  | The protocols. |
| `Ciphers` | list<[Cipher](shapes-1.md#cipher)> | no |  | The ciphers. |
| `Name` | string | no |  | The name of the policy. |
| `SupportedLoadBalancerTypes` | list<string> | no |  | The supported load balancers. |

### SubnetMapping

- Kind: structure
- Information about a subnet mapping.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetId` | string | no |  | The ID of the subnet. |
| `AllocationId` | string | no |  | [Network Load Balancers] The allocation ID of the Elastic IP address for an internet-facing load balancer. |
| `PrivateIPv4Address` | string | no |  | [Network Load Balancers] The private IPv4 address for an internal load balancer. |
| `IPv6Address` | string | no |  | [Network Load Balancers] The IPv6 address. |
| `SourceNatIpv6Prefix` | string | no |  | [Network Load Balancers with UDP listeners] The IPv6 prefix to use for source NAT. Specify an IPv6 prefix (/80 netmask) from the subnet CIDR block or `auto_assigned` to use an IPv6 prefix selected at random from the subnet CIDR block. |

### SubnetNotFoundException

- Kind: structure (error, client, HTTP 400)
- The specified subnet does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Tag

- Kind: structure
- Information about a tag.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The key of the tag. |
| `Value` | string | no | length 0..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The value of the tag. |

### TagDescription

- Kind: structure
- The tags associated with a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | no |  | The Amazon Resource Name (ARN) of the resource. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1.. | Information about the tags. |

### TargetAdministrativeOverrideReasonEnum

- Kind: enum

| Value | Description |
|---|---|
| `AdministrativeOverride.Unknown` |  |
| `AdministrativeOverride.NoOverride` |  |
| `AdministrativeOverride.ZonalShiftActive` |  |
| `AdministrativeOverride.ZonalShiftDelegatedToDns` |  |

### TargetAdministrativeOverrideStateEnum

- Kind: enum

| Value | Description |
|---|---|
| `unknown` |  |
| `no_override` |  |
| `zonal_shift_active` |  |
| `zonal_shift_delegated_to_dns` |  |

### TargetDescription

- Kind: structure
- Information about a target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | The ID of the target. If the target type of the target group is `instance`, specify an instance ID. If the target type is `ip`, specify an IP address. If the target type is `lambda`, specify the ARN of the Lambda function. If the target type is `alb`, specify the ARN of the Application Load Balancer target. |
| `Port` | integer | no | range 1..65535 | The port on which the target is listening. If the target group protocol is GENEVE, the supported port is 6081. If the target type is `alb`, the targeted Application Load Balancer must have at least one listener whose port matches the target group port. This parameter is not used if the target is a Lambda function. |
| `AvailabilityZone` | string | no |  | An Availability Zone or `all`. This determines whether the target receives traffic from the load balancer nodes in the specified Availability Zone or from all enabled Availability Zones for the load balancer.<br>For Application Load Balancer target groups, the specified Availability Zone value is only applicable when cross-zone load balancing is off. Otherwise the parameter is ignored and treated as `all`.<br>This parameter is not supported if the target type of the target group is `instance` or `alb`.<br>If the target type is `ip` and the IP address is in a subnet of the VPC for the target group, the Availability Zone is automatically detected and this parameter is optional. If the IP address is outside the VPC, this parameter is required.<br>For Application Load Balancer target groups with cross-zone load balancing off, if the target type is `ip` and the IP address is outside of the VPC for the target group, this should be an Availability Zone inside the VPC for the target group.<br>If the target type is `lambda`, this parameter is optional and the only supported value is `all`. |
| `QuicServerId` | string | no | length 1..256 | The server ID for the targets. This value is required if the protocol is `QUIC` or `TCP_QUIC` and can't be used with other protocols.<br>The ID consists of the `0x` prefix followed by 16 hexadecimal characters. Any letters must be lowercase. The value must be unique at the listener level. You can't modify the server ID for a registered target. You must deregister the target and then provide a new server ID when you register the target again. |

### TargetGroup

- Kind: structure
- Information about a target group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetGroupArn` | string | no |  | The Amazon Resource Name (ARN) of the target group. |
| `TargetGroupName` | string | no |  | The name of the target group. |
| `Protocol` | [ProtocolEnum](shapes-1.md#protocolenum) | no |  | The protocol to use for routing traffic to the targets. |
| `Port` | integer | no | range 1..65535 | The port on which the targets are listening. This parameter is not used if the target is a Lambda function. |
| `VpcId` | string | no |  | The ID of the VPC for the targets. |
| `HealthCheckProtocol` | [ProtocolEnum](shapes-1.md#protocolenum) | no |  | The protocol to use to connect with the target. The GENEVE, TLS, UDP, and TCP_UDP protocols are not supported for health checks. |
| `HealthCheckPort` | string | no |  | The port to use to connect with the target. |
| `HealthCheckEnabled` | boolean | no |  | Indicates whether health checks are enabled. |
| `HealthCheckIntervalSeconds` | integer | no | range 5..300 | The approximate amount of time, in seconds, between health checks of an individual target. |
| `HealthCheckTimeoutSeconds` | integer | no | range 2..120 | The amount of time, in seconds, during which no response means a failed health check. |
| `HealthyThresholdCount` | integer | no | range 2..10 | The number of consecutive health checks successes required before considering an unhealthy target healthy. |
| `UnhealthyThresholdCount` | integer | no | range 2..10 | The number of consecutive health check failures required before considering the target unhealthy. |
| `HealthCheckPath` | string | no | length 1..1024 | The destination for health checks on the targets. |
| `Matcher` | [Matcher](shapes-1.md#matcher) | no |  | The HTTP or gRPC codes to use when checking for a successful response from a target. |
| `LoadBalancerArns` | list<string> | no |  | The Amazon Resource Name (ARN) of the load balancer that routes traffic to this target group. You can use each target group with only one load balancer. |
| `TargetType` | [TargetTypeEnum](shapes-1.md#targettypeenum) | no |  | The type of target that you must specify when registering targets with this target group. The possible values are `instance` (register targets by instance ID), `ip` (register targets by IP address), `lambda` (register a single Lambda function as a target), or `alb` (register a single Application Load Balancer as a target). |
| `ProtocolVersion` | string | no |  | [HTTP/HTTPS protocol] The protocol version. The possible values are `GRPC`, `HTTP1`, and `HTTP2`. |
| `IpAddressType` | [TargetGroupIpAddressTypeEnum](shapes-1.md#targetgroupipaddresstypeenum) | no |  | The IP address type. The default value is `ipv4`. |
| `TargetControlPort` | integer | no | range 1..65535 | The port on which the target control agent and application load balancer exchange management traffic for the target optimizer feature. |
| `QuicCidEncryption` | [QuicCidEncryption](shapes-2.md#quiccidencryption) | no |  | The QUIC connection ID encryption settings for the target group. This appears only if QUIC connection ID encryption is enabled for the target group. |

### TargetGroupAssociationLimitException

- Kind: structure (error, client, HTTP 400)
- You've reached the limit on the number of load balancers per target group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TargetGroupAttribute

- Kind: structure
- Information about a target group attribute.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 0..256; pattern `^[a-zA-Z0-9._]+$` | The name of the attribute.<br>The following attributes are supported by all load balancers:<br>- `deregistration_delay.timeout_seconds` - The amount of time, in seconds, for Elastic Load Balancing to wait before changing the state of a deregistering target from `draining` to `unused`. The range is 0-3600 seconds. The default value is 300 seconds. If the target is a Lambda function, this attribute is not supported.<br>- `stickiness.enabled` - Indicates whether target stickiness is enabled. The value is `true` or `false`. The default is `false`.<br>- `stickiness.type` - Indicates the type of stickiness. The possible values are:<br>- `lb_cookie` and `app_cookie` for Application Load Balancers.<br>- `source_ip` for Network Load Balancers.<br>- `source_ip_dest_ip` and `source_ip_dest_ip_proto` for Gateway Load Balancers.<br>The following attributes are supported by Application Load Balancers and Network Load Balancers:<br>- `load_balancing.cross_zone.enabled` - Indicates whether cross zone load balancing is enabled. The value is `true`, `false` or `use_load_balancer_configuration`. The default is `use_load_balancer_configuration`.<br>- `target_group_health.dns_failover.minimum_healthy_targets.count` - The minimum number of targets that must be healthy. If the number of healthy targets is below this value, mark the zone as unhealthy in DNS, so that traffic is routed only to healthy zones. The possible values are `off` or an integer from 1 to the maximum number of targets. The default is 1.<br>- `target_group_health.dns_failover.minimum_healthy_targets.percentage` - The minimum percentage of targets that must be healthy. If the percentage of healthy targets is below this value, mark the zone as unhealthy in DNS, so that traffic is routed only to healthy zones. The possible values are `off` or an integer from 1 to 100. The default is `off`.<br>- `target_group_health.unhealthy_state_routing.minimum_healthy_targets.count` - The minimum number of targets that must be healthy. If the number of healthy targets is below this value, send traffic to all targets, including unhealthy targets. The possible values are 1 to the maximum number of targets. The default is 1.<br>- `target_group_health.unhealthy_state_routing.minimum_healthy_targets.percentage` - The minimum percentage of targets that must be healthy. If the percentage of healthy targets is below this value, send traffic to all targets, including unhealthy targets. The possible values are `off` or an integer from 1 to 100. The default is `off`.<br>The following attributes are supported only if the load balancer is an Application Load Balancer and the target is an instance or an IP address:<br>- `load_balancing.algorithm.type` - The load balancing algorithm determines how the load balancer selects targets when routing requests. The value is `round_robin`, `least_outstanding_requests`, or `weighted_random`. The default is `round_robin`.<br>- `load_balancing.algorithm.anomaly_mitigation` - Only available when `load_balancing.algorithm.type` is `weighted_random`. Indicates whether anomaly mitigation is enabled. The value is `on` or `off`. The default is `off`.<br>- `slow_start.duration_seconds` - The time period, in seconds, during which a newly registered target receives an increasing share of the traffic to the target group. After this time period ends, the target receives its full share of traffic. The range is 30-900 seconds (15 minutes). The default is 0 seconds (disabled).<br>- `stickiness.app_cookie.cookie_name` - Indicates the name of the application-based cookie. Names that start with the following prefixes are not allowed: `AWSALB`, `AWSALBAPP`, and `AWSALBTG`; they're reserved for use by the load balancer.<br>- `stickiness.app_cookie.duration_seconds` - The time period, in seconds, during which requests from a client should be routed to the same target. After this time period expires, the application-based cookie is considered stale. The range is 1 second to 1 week (604800 seconds). The default value is 1 day (86400 seconds).<br>- `stickiness.lb_cookie.duration_seconds` - The time period, in seconds, during which requests from a client should be routed to the same target. After this time period expires, the load balancer-generated cookie is considered stale. The range is 1 second to 1 week (604800 seconds). The default value is 1 day (86400 seconds).<br>- `waf.http2.traffic_inspection_behavior` – Specifies when Amazon Web Services WAF inspects HTTP/2 requests. This attribute applies only to target groups that use the `HTTP2` protocol version. The possible values are:<br>- `inspect_immediately` – Inspects each request as soon as data is available. This is the default.<br>- `inspect_after_sufficient_data` – Accumulates HTTP/2 data frames before inspection.<br>- `routing.http2.rst_stream_error_forwarding.enabled` – Specifies whether the load balancer forwards an HTTP/2 or gRPC target's `RST_STREAM` error code to the client, instead of returning an HTTP 502 (Bad Gateway) response. This attribute applies only to target groups that use the `HTTP2` or `GRPC` protocol version. The value is `true` or `false`. The default is `false`.<br>The following attribute is supported only if the load balancer is an Application Load Balancer and the target is a Lambda function:<br>- `lambda.multi_value_headers.enabled` - Indicates whether the request and response headers that are exchanged between the load balancer and the Lambda function include arrays of values or strings. The value is `true` or `false`. The default is `false`. If the value is `false` and the request contains a duplicate header field name or query parameter key, the load balancer uses the last value sent by the client.<br>The following attributes are supported only by Network Load Balancers:<br>- `deregistration_delay.connection_termination.enabled` - Indicates whether the load balancer terminates connections at the end of the deregistration timeout. The value is `true` or `false`. For new UDP/TCP_UDP target groups the default is `true`. Otherwise, the default is `false`.<br>- `preserve_client_ip.enabled` - Indicates whether client IP preservation is enabled. The value is `true` or `false`. The default is disabled if the target group type is IP address and the target group protocol is TCP or TLS. Otherwise, the default is enabled. Client IP preservation can't be disabled for UDP and TCP_UDP target groups.<br>- `proxy_protocol_v2.enabled` - Indicates whether Proxy Protocol version 2 is enabled. The value is `true` or `false`. The default is `false`.<br>- `target_health_state.unhealthy.connection_termination.enabled` - Indicates whether the load balancer terminates connections to unhealthy targets. The value is `true` or `false`. The default is `true`. This attribute can't be enabled for UDP and TCP_UDP target groups.<br>- `target_health_state.unhealthy.draining_interval_seconds` - The amount of time for Elastic Load Balancing to wait before changing the state of an unhealthy target from `unhealthy.draining` to `unhealthy`. The range is 0-360000 seconds. The default value is 0 seconds.<br>Note: This attribute can only be configured when `target_health_state.unhealthy.connection_termination.enabled` is `false`.<br>The following attributes are supported only by Gateway Load Balancers:<br>- `target_failover.on_deregistration` - Indicates how the Gateway Load Balancer handles existing flows when a target is deregistered. The possible values are `rebalance` and `no_rebalance`. The default is `no_rebalance`. The two attributes (`target_failover.on_deregistration` and `target_failover.on_unhealthy`) can't be set independently. The value you set for both attributes must be the same.<br>- `target_failover.on_unhealthy` - Indicates how the Gateway Load Balancer handles existing flows when a target is unhealthy. The possible values are `rebalance` and `no_rebalance`. The default is `no_rebalance`. The two attributes (`target_failover.on_deregistration` and `target_failover.on_unhealthy`) can't be set independently. The value you set for both attributes must be the same.<br>- `send_tcp_reset.on_unhealthy.enabled` – Specifies whether the Gateway Load Balancer sends a TCP Reset to the sender of traffic when a target becomes unhealthy. After sending the reset, the Gateway Load Balancer removes the flow entry from its flow table. The value is `true` or `false`. The default is `false`. This attribute does not apply when `target_failover.on_unhealthy` is set to `rebalance`. This feature requires 5-tuple flow stickiness, which the target group uses by default when `stickiness.enabled` is set to `false`.<br>- `send_tcp_reset.on_deregistration.enabled` – Specifies whether the Gateway Load Balancer sends a TCP Reset to the sender of traffic when a target is deregistered. The reset occurs after the connection drain time has elapsed. The value is `true` or `false`. The default is `false`. This attribute does not apply when `target_failover.on_deregistration` is set to `rebalance`. This feature requires 5-tuple flow stickiness, which the target group uses by default when `stickiness.enabled` is set to `false`. |
| `Value` | string | no |  | The value of the attribute. |

### TargetGroupIpAddressTypeEnum

- Kind: enum

| Value | Description |
|---|---|
| `ipv4` |  |
| `ipv6` |  |

### TargetGroupNotFoundException

- Kind: structure (error, client, HTTP 400)
- The specified target group does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TargetGroupStickinessConfig

- Kind: structure
- Information about the target group stickiness for a rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Indicates whether target group stickiness is enabled. |
| `DurationSeconds` | integer | no |  | [Application Load Balancers] The time period, in seconds, during which requests from a client should be routed to the same target group. The range is 1-604800 seconds (7 days). You must specify this value when enabling target group stickiness. |

### TargetGroupTuple

- Kind: structure
- Information about how traffic will be distributed between multiple target groups in a forward rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetGroupArn` | string | no |  | The Amazon Resource Name (ARN) of the target group. |
| `Weight` | integer | no |  | The weight. The range is 0 to 999. |

### TargetHealth

- Kind: structure
- Information about the current health of a target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `State` | [TargetHealthStateEnum](shapes-1.md#targethealthstateenum) | no |  | The state of the target. |
| `Reason` | [TargetHealthReasonEnum](shapes-1.md#targethealthreasonenum) | no |  | The reason code.<br>If the target state is `healthy`, a reason code is not provided.<br>If the target state is `initial`, the reason code can be one of the following values:<br>- `Elb.RegistrationInProgress` - The target is in the process of being registered with the load balancer.<br>- `Elb.InitialHealthChecking` - The load balancer is still sending the target the minimum number of health checks required to determine its health status.<br>If the target state is `unhealthy`, the reason code can be one of the following values:<br>- `Target.ResponseCodeMismatch` - The health checks did not return an expected HTTP code.<br>- `Target.Timeout` - The health check requests timed out.<br>- `Target.FailedHealthChecks` - The load balancer received an error while establishing a connection to the target or the target response was malformed.<br>- `Elb.InternalError` - The health checks failed due to an internal error.<br>If the target state is `unused`, the reason code can be one of the following values:<br>- `Target.NotRegistered` - The target is not registered with the target group.<br>- `Target.NotInUse` - The target group is not used by any load balancer or the target is in an Availability Zone that is not enabled for its load balancer.<br>- `Target.InvalidState` - The target is in the stopped or terminated state.<br>- `Target.IpUnusable` - The target IP address is reserved for use by a load balancer.<br>If the target state is `draining`, the reason code can be the following value:<br>- `Target.DeregistrationInProgress` - The target is in the process of being deregistered and the deregistration delay period has not expired.<br>If the target state is `unavailable`, the reason code can be the following value:<br>- `Target.HealthCheckDisabled` - Health checks are disabled for the target group.<br>- `Elb.InternalError` - Target health is unavailable due to an internal error. |
| `Description` | string | no |  | A description of the target health that provides additional details. If the state is `healthy`, a description is not provided. |

### TargetHealthDescription

- Kind: structure
- Information about the health of a target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Target` | [TargetDescription](shapes-1.md#targetdescription) | no |  | The description of the target. |
| `HealthCheckPort` | string | no |  | The port to use to connect with the target. |
| `TargetHealth` | [TargetHealth](shapes-1.md#targethealth) | no |  | The health information for the target. |
| `AnomalyDetection` | [AnomalyDetection](shapes-1.md#anomalydetection) | no |  | The anomaly detection result for the target.<br>If no anomalies were detected, the result is `normal`.<br>If anomalies were detected, the result is `anomalous`. |
| `AdministrativeOverride` | [AdministrativeOverride](shapes-1.md#administrativeoverride) | no |  | The administrative override information for the target. |

### TargetHealthReasonEnum

- Kind: enum

| Value | Description |
|---|---|
| `Elb.RegistrationInProgress` |  |
| `Elb.InitialHealthChecking` |  |
| `Target.ResponseCodeMismatch` |  |
| `Target.Timeout` |  |
| `Target.FailedHealthChecks` |  |
| `Target.NotRegistered` |  |
| `Target.NotInUse` |  |
| `Target.DeregistrationInProgress` |  |
| `Target.InvalidState` |  |
| `Target.IpUnusable` |  |
| `Target.HealthCheckDisabled` |  |
| `Elb.InternalError` |  |

### TargetHealthStateEnum

- Kind: enum

| Value | Description |
|---|---|
| `initial` |  |
| `healthy` |  |
| `unhealthy` |  |
| `unhealthy.draining` |  |
| `unused` |  |
| `draining` |  |
| `unavailable` |  |

### TargetTypeEnum

- Kind: enum

| Value | Description |
|---|---|
| `instance` |  |
| `ip` |  |
| `lambda` |  |
| `alb` |  |

### TooManyActionsException

- Kind: structure (error, client, HTTP 400)
- You've reached the limit on the number of actions per rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyCertificatesException

- Kind: structure (error, client, HTTP 400)
- You've reached the limit on the number of certificates per load balancer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyListenersException

- Kind: structure (error, client, HTTP 400)
- You've reached the limit on the number of listeners per load balancer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyLoadBalancersException

- Kind: structure (error, client, HTTP 400)
- You've reached the limit on the number of load balancers for your Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyRegistrationsForTargetIdException

- Kind: structure (error, client, HTTP 400)
- You've reached the limit on the number of times a target can be registered with a load balancer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyRulesException

- Kind: structure (error, client, HTTP 400)
- You've reached the limit on the number of rules per load balancer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyTagsException

- Kind: structure (error, client, HTTP 400)
- You've reached the limit on the number of tags for this resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyTargetGroupsException

- Kind: structure (error, client, HTTP 400)
- You've reached the limit on the number of target groups for your Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyTargetsException

- Kind: structure (error, client, HTTP 400)
- You've reached the limit on the number of targets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyTrustStoreRevocationEntriesException

- Kind: structure (error, client, HTTP 400)
- The specified trust store has too many revocation entries.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyTrustStoresException

- Kind: structure (error, client, HTTP 400)
- You've reached the limit on the number of trust stores for your Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyUniqueTargetGroupsPerLoadBalancerException

- Kind: structure (error, client, HTTP 400)
- You've reached the limit on the number of unique target groups per load balancer across all listeners. If a target group is used by multiple actions for a load balancer, it is counted as only one use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TransformTypeEnum

- Kind: enum

| Value | Description |
|---|---|
| `host-header-rewrite` |  |
| `url-rewrite` |  |

### TrustStoreAssociation

- Kind: structure
- Information about the resources a trust store is associated with.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | no |  | The Amazon Resource Name (ARN) of the resource. |

### TrustStoreAssociationNotFoundException

- Kind: structure (error, client, HTTP 400)
- The specified association does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TrustStoreAssociationStatusEnum

- Kind: enum

| Value | Description |
|---|---|
| `active` |  |
| `removed` |  |

### TrustStoreInUseException

- Kind: structure (error, client, HTTP 400)
- The specified trust store is currently in use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TrustStoreNotFoundException

- Kind: structure (error, client, HTTP 400)
- The specified trust store does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TrustStoreNotReadyException

- Kind: structure (error, client, HTTP 400)
- The specified trust store is not active.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TrustStoreRevocation

- Kind: structure
- Information about a revocation file in use by a trust store.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrustStoreArn` | string | no |  | The Amazon Resource Name (ARN) of the trust store. |
| `RevocationId` | long | no |  | The revocation ID of the revocation file. |
| `RevocationType` | [RevocationType](shapes-1.md#revocationtype) | no |  | The type of revocation file. |
| `NumberOfRevokedEntries` | long | no |  | The number of revoked certificates. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/elastic-load-balancing-v2/service/2015-12-01/elastic-load-balancing-v2-2015-12-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
