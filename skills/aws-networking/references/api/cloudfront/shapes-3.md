---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cloudfront/service/2020-05-31/cloudfront-2020-05-31.json
---

# Amazon CloudFront data types (cloudfront) (part 3/4)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `cloudfront`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cloudfront/service/2020-05-31/cloudfront-2020-05-31.json#L22173-L22185 (shape `StagingDistributionInUse`, lines 22173-22185 of the model file, verbatim):

```json
    "com.amazonaws.cloudfront#StagingDistributionInUse": {
      "type": "structure",
      "members": {
        "Message": {
          "target": "com.amazonaws.cloudfront#string"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>A continuous deployment policy for this staging distribution already exists.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 409
      }
    },
```

## Options / Props

### ActiveTrustedSigners

- Kind: structure
- A list of Amazon Web Services accounts and the active CloudFront key pairs in each account that CloudFront can use to verify the signatures of signed URLs and signed cookies.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes |  | This field is `true` if any of the Amazon Web Services accounts in the list are configured as trusted signers. If not, this field is `false`. |
| `Quantity` | integer | yes |  | The number of Amazon Web Services accounts in the list. |
| `Items` | list<[Signer](shapes-3.md#signer)> | no |  | A list of Amazon Web Services accounts and the identifiers of active CloudFront key pairs in each account that CloudFront can use to verify the signatures of signed URLs and signed cookies. |

### CacheBehavior

- Kind: structure
- A complex type that describes how CloudFront processes requests.<br>You must create at least as many cache behaviors (including the default cache behavior) as you have origins if you want CloudFront to serve objects from all of the origins. Each cache behavior specifies the one origin from which you want CloudFront to get objects. If you have two origins and only the default cache behavior, the default cache behavior will cause CloudFront to get objects from one of the origins, but the other origin is never used.<br>For the current quota (formerly known as limit) on the number of cache behaviors that you can add to a distribution, see [Quotas](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/cloudfront-limits.html) in the Amazon CloudFront Developer Guide.<br>If you don't want to specify any cache behaviors, include only an empty `CacheBehaviors` element. Don't specify an empty individual `CacheBehavior` element, because this is invalid. For more information, see [CacheBehaviors](https://docs.aws.amazon.com/cloudfront/latest/APIReference/API_CacheBehaviors.html).<br>To delete all cache behaviors in an existing distribution, update the distribution configuration and include only an empty `CacheBehaviors` element.<br>To add, change, or remove one or more cache behaviors, update the distribution configuration and specify all of the cache behaviors that you want to include in the updated distribution.<br>Important:<br>If your minimum TTL is greater than 0, CloudFront will cache content for at least the duration specified in the cache policy's minimum TTL, even if the `Cache-Control: no-cache`, `no-store`, or `private` directives are present in the origin headers.<br>For more information about cache behaviors, see [Cache Behavior Settings](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/distribution-web-values-specify.html#DownloadDistValuesCacheBehavior) in the Amazon CloudFront Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PathPattern` | string | yes |  | The pattern (for example, `images/*.jpg`) that specifies which requests to apply the behavior to. When CloudFront receives a viewer request, the requested path is compared with path patterns in the order in which cache behaviors are listed in the distribution.<br>Note:<br>You can optionally include a slash (`/`) at the beginning of the path pattern. For example, `/images/*.jpg`. CloudFront behavior is the same with or without the leading `/`.<br>The path pattern for the default cache behavior is `*` and cannot be changed. If the request for an object does not match the path pattern for any cache behaviors, CloudFront applies the behavior in the default cache behavior.<br>For more information, see [Path Pattern](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/distribution-web-values-specify.html#DownloadDistValuesPathPattern) in the Amazon CloudFront Developer Guide. |
| `TargetOriginId` | string | yes |  | The value of `ID` for the origin that you want CloudFront to route requests to when they match this cache behavior. |
| `TrustedSigners` | [TrustedSigners](shapes-3.md#trustedsigners) | no |  | Important:<br>We recommend using `TrustedKeyGroups` instead of `TrustedSigners`.<br>Note:<br>This field only supports standard distributions. You can't specify this field for multi-tenant distributions. For more information, see [Unsupported features for SaaS Manager for Amazon CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/distribution-config-options.html#unsupported-saas) in the Amazon CloudFront Developer Guide.<br>A list of Amazon Web Services account IDs whose public keys CloudFront can use to validate signed URLs or signed cookies.<br>When a cache behavior contains trusted signers, CloudFront requires signed URLs or signed cookies for all requests that match the cache behavior. The URLs or cookies must be signed with the private key of a CloudFront key pair in the trusted signer's Amazon Web Services account. The signed URL or cookie contains information about which public key CloudFront should use to verify the signature. For more information, see [Serving private content](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/PrivateContent.html) in the Amazon CloudFront Developer Guide. |
| `TrustedKeyGroups` | [TrustedKeyGroups](shapes-3.md#trustedkeygroups) | no |  | A list of key groups that CloudFront can use to validate signed URLs or signed cookies.<br>When a cache behavior contains trusted key groups, CloudFront requires signed URLs or signed cookies for all requests that match the cache behavior. The URLs or cookies must be signed with a private key whose corresponding public key is in the key group. The signed URL or cookie contains information about which public key CloudFront should use to verify the signature. For more information, see [Serving private content](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/PrivateContent.html) in the Amazon CloudFront Developer Guide. |
| `ViewerProtocolPolicy` | [ViewerProtocolPolicy](shapes-3.md#viewerprotocolpolicy) | yes |  | The protocol that viewers can use to access the files in the origin specified by `TargetOriginId` when a request matches the path pattern in `PathPattern`. You can specify the following options:<br>- `allow-all`: Viewers can use HTTP or HTTPS.<br>- `redirect-to-https`: If a viewer submits an HTTP request, CloudFront returns an HTTP status code of 301 (Moved Permanently) to the viewer along with the HTTPS URL. The viewer then resubmits the request using the new URL.<br>- `https-only`: If a viewer sends an HTTP request, CloudFront returns an HTTP status code of 403 (Forbidden).<br>For more information about requiring the HTTPS protocol, see [Requiring HTTPS Between Viewers and CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/using-https-viewers-to-cloudfront.html) in the Amazon CloudFront Developer Guide.<br>Note:<br>The only way to guarantee that viewers retrieve an object that was fetched from the origin using HTTPS is never to use any other protocol to fetch the object. If you have recently changed from HTTP to HTTPS, we recommend that you clear your objects' cache because cached objects are protocol agnostic. That means that an edge location will return an object from the cache regardless of whether the current request protocol matches the protocol used previously. For more information, see [Managing Cache Expiration](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Expiration.html) in the Amazon CloudFront Developer Guide. |
| `AllowedMethods` | [AllowedMethods](shapes-2.md#allowedmethods) | no |  |  |
| `SmoothStreaming` | boolean | no |  | Note:<br>This field only supports standard distributions. You can't specify this field for multi-tenant distributions. For more information, see [Unsupported features for SaaS Manager for Amazon CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/distribution-config-options.html#unsupported-saas) in the Amazon CloudFront Developer Guide.<br>Indicates whether you want to distribute media files in the Microsoft Smooth Streaming format using the origin that is associated with this cache behavior. If so, specify `true`; if not, specify `false`. If you specify `true` for `SmoothStreaming`, you can still distribute other content using this cache behavior if the content matches the value of `PathPattern`. |
| `Compress` | boolean | no |  | Whether you want CloudFront to automatically compress certain files for this cache behavior. If so, specify true; if not, specify false. For more information, see [Serving Compressed Files](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/ServingCompressedFiles.html) in the Amazon CloudFront Developer Guide. |
| `LambdaFunctionAssociations` | [LambdaFunctionAssociations](shapes-2.md#lambdafunctionassociations) | no |  | A complex type that contains zero or more Lambda@Edge function associations for a cache behavior. |
| `FunctionAssociations` | [FunctionAssociations](shapes-1.md#functionassociations) | no |  | A list of CloudFront functions that are associated with this cache behavior. CloudFront functions must be published to the `LIVE` stage to associate them with a cache behavior. |
| `FieldLevelEncryptionId` | string | no |  | The value of `ID` for the field-level encryption configuration that you want CloudFront to use for encrypting specific fields of data for this cache behavior. |
| `RealtimeLogConfigArn` | string | no |  | The Amazon Resource Name (ARN) of the real-time log configuration that is attached to this cache behavior. For more information, see [Real-time logs](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/real-time-logs.html) in the Amazon CloudFront Developer Guide. |
| `CachePolicyId` | string | no |  | The unique identifier of the cache policy that is attached to this cache behavior. For more information, see [Creating cache policies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/controlling-the-cache-key.html#cache-key-create-cache-policy) or [Using the managed cache policies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/using-managed-cache-policies.html) in the Amazon CloudFront Developer Guide.<br>A `CacheBehavior` must include either a `CachePolicyId` or `ForwardedValues`. We recommend that you use a `CachePolicyId`. |
| `OriginRequestPolicyId` | string | no |  | The unique identifier of the origin request policy that is attached to this cache behavior. For more information, see [Creating origin request policies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/controlling-origin-requests.html#origin-request-create-origin-request-policy) or [Using the managed origin request policies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/using-managed-origin-request-policies.html) in the Amazon CloudFront Developer Guide. |
| `ResponseHeadersPolicyId` | string | no |  | The identifier for a response headers policy. |
| `GrpcConfig` | [GrpcConfig](shapes-1.md#grpcconfig) | no |  | The gRPC configuration for your cache behavior. |
| `ForwardedValues` | [ForwardedValues](shapes-2.md#forwardedvalues) | no | deprecated | This field is deprecated. We recommend that you use a cache policy or an origin request policy instead of this field. For more information, see [Working with policies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/working-with-policies.html) in the Amazon CloudFront Developer Guide.<br>If you want to include values in the cache key, use a cache policy. For more information, see [Creating cache policies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/controlling-the-cache-key.html#cache-key-create-cache-policy) or [Using the managed cache policies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/using-managed-cache-policies.html) in the Amazon CloudFront Developer Guide.<br>If you want to send values to the origin but not include them in the cache key, use an origin request policy. For more information, see [Creating origin request policies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/controlling-origin-requests.html#origin-request-create-origin-request-policy) or [Using the managed origin request policies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/using-managed-origin-request-policies.html) in the Amazon CloudFront Developer Guide.<br>A `CacheBehavior` must include either a `CachePolicyId` or `ForwardedValues`. We recommend that you use a `CachePolicyId`.<br>A complex type that specifies how CloudFront handles query strings, cookies, and HTTP headers. |
| `MinTTL` | long | no | deprecated | Note:<br>This field only supports standard distributions. You can't specify this field for multi-tenant distributions. For more information, see [Unsupported features for SaaS Manager for Amazon CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/distribution-config-options.html#unsupported-saas) in the Amazon CloudFront Developer Guide.<br>This field is deprecated. We recommend that you use the `MinTTL` field in a cache policy instead of this field. For more information, see [Creating cache policies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/controlling-the-cache-key.html#cache-key-create-cache-policy) or [Using the managed cache policies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/using-managed-cache-policies.html) in the Amazon CloudFront Developer Guide.<br>The minimum amount of time that you want objects to stay in CloudFront caches before CloudFront forwards another request to your origin to determine whether the object has been updated. For more information, see [Managing How Long Content Stays in an Edge Cache (Expiration)](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Expiration.html) in the Amazon CloudFront Developer Guide.<br>You must specify `0` for `MinTTL` if you configure CloudFront to forward all headers to your origin (under `Headers`, if you specify `1` for `Quantity` and `*` for `Name`). |
| `DefaultTTL` | long | no | deprecated | Note:<br>This field only supports standard distributions. You can't specify this field for multi-tenant distributions. For more information, see [Unsupported features for SaaS Manager for Amazon CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/distribution-config-options.html#unsupported-saas) in the Amazon CloudFront Developer Guide.<br>This field is deprecated. We recommend that you use the `DefaultTTL` field in a cache policy instead of this field. For more information, see [Creating cache policies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/controlling-the-cache-key.html#cache-key-create-cache-policy) or [Using the managed cache policies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/using-managed-cache-policies.html) in the Amazon CloudFront Developer Guide.<br>The default amount of time that you want objects to stay in CloudFront caches before CloudFront forwards another request to your origin to determine whether the object has been updated. The value that you specify applies only when your origin does not add HTTP headers such as `Cache-Control max-age`, `Cache-Control s-maxage`, and `Expires` to objects. For more information, see [Managing How Long Content Stays in an Edge Cache (Expiration)](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Expiration.html) in the Amazon CloudFront Developer Guide. |
| `MaxTTL` | long | no | deprecated | Note:<br>This field only supports standard distributions. You can't specify this field for multi-tenant distributions. For more information, see [Unsupported features for SaaS Manager for Amazon CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/distribution-config-options.html#unsupported-saas) in the Amazon CloudFront Developer Guide.<br>This field is deprecated. We recommend that you use the `MaxTTL` field in a cache policy instead of this field. For more information, see [Creating cache policies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/controlling-the-cache-key.html#cache-key-create-cache-policy) or [Using the managed cache policies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/using-managed-cache-policies.html) in the Amazon CloudFront Developer Guide.<br>The maximum amount of time that you want objects to stay in CloudFront caches before CloudFront forwards another request to your origin to determine whether the object has been updated. The value that you specify applies only when your origin adds HTTP headers such as `Cache-Control max-age`, `Cache-Control s-maxage`, and `Expires` to objects. For more information, see [Managing How Long Content Stays in an Edge Cache (Expiration)](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Expiration.html) in the Amazon CloudFront Developer Guide. |

### CacheBehaviors

- Kind: structure
- A complex type that contains zero or more `CacheBehavior` elements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Quantity` | integer | yes |  | The number of cache behaviors for this distribution. |
| `Items` | list<[CacheBehavior](shapes-3.md#cachebehavior)> | no |  | Optional: A complex type that contains cache behaviors for this distribution. If `Quantity` is `0`, you can omit `Items`. |

### ConnectionGroup

- Kind: structure
- The connection group for your distribution tenants. When you first create a distribution tenant and you don't specify a connection group, CloudFront will automatically create a default connection group for you. When you create a new distribution tenant and don't specify a connection group, the default one will be associated with your distribution tenant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no |  | The ID of the connection group. |
| `Name` | string | no |  | The name of the connection group. |
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the connection group. |
| `CreatedTime` | timestamp | no |  | The date and time when the connection group was created. |
| `LastModifiedTime` | timestamp | no |  | The date and time when the connection group was updated. |
| `Tags` | [Tags](shapes-3.md#tags) | no |  |  |
| `Ipv6Enabled` | boolean | no |  | IPv6 is enabled for the connection group. |
| `RoutingEndpoint` | string | no |  | The routing endpoint (also known as the DNS name) that is assigned to the connection group, such as d111111abcdef8.cloudfront.net. |
| `AnycastIpListId` | string | no |  | The ID of the Anycast static IP list. |
| `Status` | string | no |  | The status of the connection group. |
| `Enabled` | boolean | no |  | Whether the connection group is enabled. |
| `IsDefault` | boolean | no |  | Whether the connection group is the default connection group for the distribution tenants. |
| `ViewerFallback` | [ViewerFallback](shapes-3.md#viewerfallback) | no |  | The distribution whose certificate CloudFront uses for viewer requests that arrive on the connection group's Anycast static IPs without Server Name Indication (SNI). |

### ConnectionGroupSummary

- Kind: structure
- A summary that contains details about your connection groups.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | The ID of the connection group. |
| `Name` | string | yes |  | The name of the connection group. |
| `Arn` | string | yes |  | The Amazon Resource Name (ARN) of the connection group. |
| `RoutingEndpoint` | string | yes |  | The routing endpoint (also known as the DNS name) that is assigned to the connection group, such as d111111abcdef8.cloudfront.net. |
| `CreatedTime` | timestamp | yes |  | The date and time when the connection group was created. |
| `LastModifiedTime` | timestamp | yes |  | The date and time when the connection group was updated. |
| `ETag` | string | yes |  | The current version of the connection group. |
| `AnycastIpListId` | string | no |  | The ID of the Anycast static IP list. |
| `Enabled` | boolean | no |  | Whether the connection group is enabled |
| `Status` | string | no |  | The status of the connection group. |
| `IsDefault` | boolean | no |  | Whether the connection group is the default connection group for the distribution tenants. |
| `ViewerFallback` | [ViewerFallback](shapes-3.md#viewerfallback) | no |  | The distribution whose certificate CloudFront uses for viewer requests that arrive on the connection group's Anycast static IPs without Server Name Indication (SNI). |

### ContinuousDeploymentPolicy

- Kind: structure
- A continuous deployment policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | The identifier of the continuous deployment policy. |
| `LastModifiedTime` | timestamp | yes |  | The date and time the continuous deployment policy was last modified. |
| `ContinuousDeploymentPolicyConfig` | [ContinuousDeploymentPolicyConfig](shapes-3.md#continuousdeploymentpolicyconfig) | yes |  |  |

### ContinuousDeploymentPolicyConfig

- Kind: structure
- Contains the configuration for a continuous deployment policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StagingDistributionDnsNames` | [StagingDistributionDnsNames](shapes-3.md#stagingdistributiondnsnames) | yes |  | The CloudFront domain name of the staging distribution. For example: `d111111abcdef8.cloudfront.net`. |
| `Enabled` | boolean | yes |  | A Boolean that indicates whether this continuous deployment policy is enabled (in effect). When this value is `true`, this policy is enabled and in effect. When this value is `false`, this policy is not enabled and has no effect. |
| `TrafficConfig` | [TrafficConfig](shapes-3.md#trafficconfig) | no |  | Contains the parameters for routing production traffic from your primary to staging distributions. |

### ContinuousDeploymentPolicyList

- Kind: structure
- Contains a list of continuous deployment policies.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextMarker` | string | no |  | Indicates the next page of continuous deployment policies. To get the next page of the list, use this value in the `Marker` field of your request. |
| `MaxItems` | integer | yes |  | The maximum number of continuous deployment policies that were specified in your request. |
| `Quantity` | integer | yes |  | The total number of continuous deployment policies in your Amazon Web Services account, regardless of the `MaxItems` value. |
| `Items` | list<[ContinuousDeploymentPolicySummary](shapes-3.md#continuousdeploymentpolicysummary)> | no |  | A list of continuous deployment policy items. |

### ContinuousDeploymentPolicySummary

- Kind: structure
- A summary of the information about your continuous deployment policies.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContinuousDeploymentPolicy` | [ContinuousDeploymentPolicy](shapes-3.md#continuousdeploymentpolicy) | yes |  | The continuous deployment policy. |

### ContinuousDeploymentSingleWeightConfig

- Kind: structure
- Contains the percentage of traffic to send to a staging distribution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Weight` | float | yes |  | The percentage of traffic to send to a staging distribution, expressed as a decimal number between 0 and 0.15. For example, a value of 0.10 means 10% of traffic is sent to the staging distribution. |
| `SessionStickinessConfig` | [SessionStickinessConfig](shapes-3.md#sessionstickinessconfig) | no |  |  |

### CustomOriginConfig

- Kind: structure
- A custom origin. A custom origin is any origin that is not an Amazon S3 bucket, with one exception. An Amazon S3 bucket that is [configured with static website hosting](https://docs.aws.amazon.com/AmazonS3/latest/dev/WebsiteHosting.html) is a custom origin.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HTTPPort` | integer | yes |  | The HTTP port that CloudFront uses to connect to the origin. Specify the HTTP port that the origin listens on. |
| `HTTPSPort` | integer | yes |  | The HTTPS port that CloudFront uses to connect to the origin. Specify the HTTPS port that the origin listens on. |
| `OriginProtocolPolicy` | [OriginProtocolPolicy](shapes-2.md#originprotocolpolicy) | yes |  | Specifies the protocol (HTTP or HTTPS) that CloudFront uses to connect to the origin. Valid values are:<br>- `http-only` – CloudFront always uses HTTP to connect to the origin.<br>- `match-viewer` – CloudFront connects to the origin using the same protocol that the viewer used to connect to CloudFront.<br>- `https-only` – CloudFront always uses HTTPS to connect to the origin. |
| `OriginSslProtocols` | [OriginSslProtocols](shapes-3.md#originsslprotocols) | no |  | Specifies the minimum SSL/TLS protocol that CloudFront uses when connecting to your origin over HTTPS. Valid values include `SSLv3`, `TLSv1`, `TLSv1.1`, and `TLSv1.2`.<br>For more information, see [Minimum Origin SSL Protocol](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/DownloadDistValuesOrigin.html#DownloadDistValuesOriginSSLProtocols) in the Amazon CloudFront Developer Guide. |
| `OriginReadTimeout` | integer | no |  | Specifies how long, in seconds, CloudFront waits for a response from the origin. This is also known as the origin response timeout. The minimum timeout is 1 second, the maximum is 120 seconds, and the default (if you don't specify otherwise) is 30 seconds.<br>For more information, see [Response timeout](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/DownloadDistValuesOrigin.html#DownloadDistValuesOriginResponseTimeout) in the Amazon CloudFront Developer Guide. |
| `OriginKeepaliveTimeout` | integer | no |  | Specifies how long, in seconds, CloudFront persists its connection to the origin. The minimum timeout is 1 second, the maximum is 300 seconds, and the default (if you don't specify otherwise) is 5 seconds.<br>For more information, see [Keep-alive timeout (custom origins only)](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/DownloadDistValuesOrigin.html#DownloadDistValuesOriginKeepaliveTimeout) in the Amazon CloudFront Developer Guide. |
| `IpAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | no |  | Specifies which IP protocol CloudFront uses when connecting to your origin. If your origin uses both IPv4 and IPv6 protocols, you can choose `dualstack` to help optimize reliability. |
| `OriginMtlsConfig` | [OriginMtlsConfig](shapes-2.md#originmtlsconfig) | no |  | Configures mutual TLS authentication between CloudFront and your origin server. |
| `OriginHttpVersion` | [OriginHttpVersion](shapes-2.md#originhttpversion) | no |  | The HTTP version that CloudFront uses for connections to your custom origin. Valid values are `http1.1` and `http2`. With `http2`, CloudFront negotiates HTTP/2 with the origin and falls back to HTTP/1.1 if the origin doesn't support HTTP/2. CloudFront uses HTTP/2 only over TLS 1.2 or later. If you don't specify a value, CloudFront uses HTTP/1.1. |

### DefaultCacheBehavior

- Kind: structure
- A complex type that describes the default cache behavior if you don't specify a `CacheBehavior` element or if request URLs don't match any of the values of `PathPattern` in `CacheBehavior` elements. You must create exactly one default cache behavior.<br>Important:<br>If your minimum TTL is greater than 0, CloudFront will cache content for at least the duration specified in the cache policy's minimum TTL, even if the `Cache-Control: no-cache`, `no-store`, or `private` directives are present in the origin headers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetOriginId` | string | yes |  | The value of `ID` for the origin that you want CloudFront to route requests to when they use the default cache behavior. |
| `TrustedSigners` | [TrustedSigners](shapes-3.md#trustedsigners) | no |  | Important:<br>We recommend using `TrustedKeyGroups` instead of `TrustedSigners`.<br>Note:<br>This field only supports standard distributions. You can't specify this field for multi-tenant distributions. For more information, see [Unsupported features for SaaS Manager for Amazon CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/distribution-config-options.html#unsupported-saas) in the Amazon CloudFront Developer Guide.<br>A list of Amazon Web Services account IDs whose public keys CloudFront can use to validate signed URLs or signed cookies.<br>When a cache behavior contains trusted signers, CloudFront requires signed URLs or signed cookies for all requests that match the cache behavior. The URLs or cookies must be signed with the private key of a CloudFront key pair in a trusted signer's Amazon Web Services account. The signed URL or cookie contains information about which public key CloudFront should use to verify the signature. For more information, see [Serving private content](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/PrivateContent.html) in the Amazon CloudFront Developer Guide. |
| `TrustedKeyGroups` | [TrustedKeyGroups](shapes-3.md#trustedkeygroups) | no |  | A list of key groups that CloudFront can use to validate signed URLs or signed cookies.<br>When a cache behavior contains trusted key groups, CloudFront requires signed URLs or signed cookies for all requests that match the cache behavior. The URLs or cookies must be signed with a private key whose corresponding public key is in the key group. The signed URL or cookie contains information about which public key CloudFront should use to verify the signature. For more information, see [Serving private content](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/PrivateContent.html) in the Amazon CloudFront Developer Guide. |
| `ViewerProtocolPolicy` | [ViewerProtocolPolicy](shapes-3.md#viewerprotocolpolicy) | yes |  | The protocol that viewers can use to access the files in the origin specified by `TargetOriginId` when a request matches the path pattern in `PathPattern`. You can specify the following options:<br>- `allow-all`: Viewers can use HTTP or HTTPS.<br>- `redirect-to-https`: If a viewer submits an HTTP request, CloudFront returns an HTTP status code of 301 (Moved Permanently) to the viewer along with the HTTPS URL. The viewer then resubmits the request using the new URL.<br>- `https-only`: If a viewer sends an HTTP request, CloudFront returns an HTTP status code of 403 (Forbidden).<br>For more information about requiring the HTTPS protocol, see [Requiring HTTPS Between Viewers and CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/using-https-viewers-to-cloudfront.html) in the Amazon CloudFront Developer Guide.<br>Note:<br>The only way to guarantee that viewers retrieve an object that was fetched from the origin using HTTPS is never to use any other protocol to fetch the object. If you have recently changed from HTTP to HTTPS, we recommend that you clear your objects' cache because cached objects are protocol agnostic. That means that an edge location will return an object from the cache regardless of whether the current request protocol matches the protocol used previously. For more information, see [Managing Cache Expiration](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Expiration.html) in the Amazon CloudFront Developer Guide. |
| `AllowedMethods` | [AllowedMethods](shapes-2.md#allowedmethods) | no |  |  |
| `SmoothStreaming` | boolean | no |  | Note:<br>This field only supports standard distributions. You can't specify this field for multi-tenant distributions. For more information, see [Unsupported features for SaaS Manager for Amazon CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/distribution-config-options.html#unsupported-saas) in the Amazon CloudFront Developer Guide.<br>Indicates whether you want to distribute media files in the Microsoft Smooth Streaming format using the origin that is associated with this cache behavior. If so, specify `true`; if not, specify `false`. If you specify `true` for `SmoothStreaming`, you can still distribute other content using this cache behavior if the content matches the value of `PathPattern`. |
| `Compress` | boolean | no |  | Whether you want CloudFront to automatically compress certain files for this cache behavior. If so, specify `true`; if not, specify `false`. For more information, see [Serving Compressed Files](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/ServingCompressedFiles.html) in the Amazon CloudFront Developer Guide. |
| `LambdaFunctionAssociations` | [LambdaFunctionAssociations](shapes-2.md#lambdafunctionassociations) | no |  | A complex type that contains zero or more Lambda@Edge function associations for a cache behavior. |
| `FunctionAssociations` | [FunctionAssociations](shapes-1.md#functionassociations) | no |  | A list of CloudFront functions that are associated with this cache behavior. Your functions must be published to the `LIVE` stage to associate them with a cache behavior. |
| `FieldLevelEncryptionId` | string | no |  | The value of `ID` for the field-level encryption configuration that you want CloudFront to use for encrypting specific fields of data for the default cache behavior. |
| `RealtimeLogConfigArn` | string | no |  | The Amazon Resource Name (ARN) of the real-time log configuration that is attached to this cache behavior. For more information, see [Real-time logs](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/real-time-logs.html) in the Amazon CloudFront Developer Guide. |
| `CachePolicyId` | string | no |  | The unique identifier of the cache policy that is attached to the default cache behavior. For more information, see [Creating cache policies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/controlling-the-cache-key.html#cache-key-create-cache-policy) or [Using the managed cache policies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/using-managed-cache-policies.html) in the Amazon CloudFront Developer Guide.<br>A `DefaultCacheBehavior` must include either a `CachePolicyId` or `ForwardedValues`. We recommend that you use a `CachePolicyId`. |
| `OriginRequestPolicyId` | string | no |  | The unique identifier of the origin request policy that is attached to the default cache behavior. For more information, see [Creating origin request policies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/controlling-origin-requests.html#origin-request-create-origin-request-policy) or [Using the managed origin request policies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/using-managed-origin-request-policies.html) in the Amazon CloudFront Developer Guide. |
| `ResponseHeadersPolicyId` | string | no |  | The identifier for a response headers policy. |
| `GrpcConfig` | [GrpcConfig](shapes-1.md#grpcconfig) | no |  | The gRPC configuration for your cache behavior. |
| `ForwardedValues` | [ForwardedValues](shapes-2.md#forwardedvalues) | no | deprecated | This field is deprecated. We recommend that you use a cache policy or an origin request policy instead of this field. For more information, see [Working with policies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/working-with-policies.html) in the Amazon CloudFront Developer Guide.<br>If you want to include values in the cache key, use a cache policy. For more information, see [Creating cache policies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/controlling-the-cache-key.html#cache-key-create-cache-policy) or [Using the managed cache policies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/using-managed-cache-policies.html) in the Amazon CloudFront Developer Guide.<br>If you want to send values to the origin but not include them in the cache key, use an origin request policy. For more information, see [Creating origin request policies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/controlling-origin-requests.html#origin-request-create-origin-request-policy) or [Using the managed origin request policies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/using-managed-origin-request-policies.html) in the Amazon CloudFront Developer Guide.<br>A `DefaultCacheBehavior` must include either a `CachePolicyId` or `ForwardedValues`. We recommend that you use a `CachePolicyId`.<br>A complex type that specifies how CloudFront handles query strings, cookies, and HTTP headers. |
| `MinTTL` | long | no | deprecated | Note:<br>This field only supports standard distributions. You can't specify this field for multi-tenant distributions. For more information, see [Unsupported features for SaaS Manager for Amazon CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/distribution-config-options.html#unsupported-saas) in the Amazon CloudFront Developer Guide.<br>This field is deprecated. We recommend that you use the `MinTTL` field in a cache policy instead of this field. For more information, see [Creating cache policies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/controlling-the-cache-key.html#cache-key-create-cache-policy) or [Using the managed cache policies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/using-managed-cache-policies.html) in the Amazon CloudFront Developer Guide.<br>The minimum amount of time that you want objects to stay in CloudFront caches before CloudFront forwards another request to your origin to determine whether the object has been updated. For more information, see [Managing How Long Content Stays in an Edge Cache (Expiration)](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Expiration.html) in the Amazon CloudFront Developer Guide.<br>You must specify `0` for `MinTTL` if you configure CloudFront to forward all headers to your origin (under `Headers`, if you specify `1` for `Quantity` and `*` for `Name`). |
| `DefaultTTL` | long | no | deprecated | Note:<br>This field only supports standard distributions. You can't specify this field for multi-tenant distributions. For more information, see [Unsupported features for SaaS Manager for Amazon CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/distribution-config-options.html#unsupported-saas) in the Amazon CloudFront Developer Guide.<br>This field is deprecated. We recommend that you use the `DefaultTTL` field in a cache policy instead of this field. For more information, see [Creating cache policies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/controlling-the-cache-key.html#cache-key-create-cache-policy) or [Using the managed cache policies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/using-managed-cache-policies.html) in the Amazon CloudFront Developer Guide.<br>The default amount of time that you want objects to stay in CloudFront caches before CloudFront forwards another request to your origin to determine whether the object has been updated. The value that you specify applies only when your origin does not add HTTP headers such as `Cache-Control max-age`, `Cache-Control s-maxage`, and `Expires` to objects. For more information, see [Managing How Long Content Stays in an Edge Cache (Expiration)](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Expiration.html) in the Amazon CloudFront Developer Guide. |
| `MaxTTL` | long | no | deprecated | Note:<br>This field only supports standard distributions. You can't specify this field for multi-tenant distributions. For more information, see [Unsupported features for SaaS Manager for Amazon CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/distribution-config-options.html#unsupported-saas) in the Amazon CloudFront Developer Guide.<br>This field is deprecated. We recommend that you use the `MaxTTL` field in a cache policy instead of this field. For more information, see [Creating cache policies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/controlling-the-cache-key.html#cache-key-create-cache-policy) or [Using the managed cache policies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/using-managed-cache-policies.html) in the Amazon CloudFront Developer Guide.<br>The maximum amount of time that you want objects to stay in CloudFront caches before CloudFront forwards another request to your origin to determine whether the object has been updated. The value that you specify applies only when your origin adds HTTP headers such as `Cache-Control max-age`, `Cache-Control s-maxage`, and `Expires` to objects. For more information, see [Managing How Long Content Stays in an Edge Cache (Expiration)](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Expiration.html) in the Amazon CloudFront Developer Guide. |

### Distribution

- Kind: structure
- A distribution tells CloudFront where you want content to be delivered from, and the details about how to track and manage content delivery.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | The distribution's identifier. For example: `E1U5RQF7T870K0`. |
| `ARN` | string | yes |  | The distribution's Amazon Resource Name (ARN). |
| `Status` | string | yes |  | The distribution's status. When the status is `Deployed`, the distribution's information is fully propagated to all CloudFront edge locations. |
| `LastModifiedTime` | timestamp | yes |  | The date and time when the distribution was last modified. |
| `InProgressInvalidationBatches` | integer | yes |  | The number of invalidation batches currently in progress. |
| `DomainName` | string | yes |  | The distribution's CloudFront domain name. For example: `d111111abcdef8.cloudfront.net`. |
| `ActiveTrustedSigners` | [ActiveTrustedSigners](shapes-3.md#activetrustedsigners) | no |  | Important:<br>We recommend using `TrustedKeyGroups` instead of `TrustedSigners`.<br>This field contains a list of Amazon Web Services account IDs and the active CloudFront key pairs in each account that CloudFront can use to verify the signatures of signed URLs or signed cookies. |
| `ActiveTrustedKeyGroups` | [ActiveTrustedKeyGroups](shapes-1.md#activetrustedkeygroups) | no |  | This field contains a list of key groups and the public keys in each key group that CloudFront can use to verify the signatures of signed URLs or signed cookies. |
| `DistributionConfig` | [DistributionConfig](shapes-3.md#distributionconfig) | yes |  | The distribution's configuration. |
| `AliasICPRecordals` | list<[AliasICPRecordal](shapes-1.md#aliasicprecordal)> | no |  | Amazon Web Services services in China customers must file for an Internet Content Provider (ICP) recordal if they want to serve content publicly on an alternate domain name, also known as a CNAME, that they've added to CloudFront. AliasICPRecordal provides the ICP recordal status for CNAMEs associated with distributions.<br>For more information about ICP recordals, see [Signup, Accounts, and Credentials](https://docs.amazonaws.cn/en_us/aws/latest/userguide/accounts-and-credentials.html) in Getting Started with Amazon Web Services services in China. |

### DistributionConfig

- Kind: structure
- A distribution configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CallerReference` | string | yes |  | A unique value (for example, a date-time stamp) that ensures that the request can't be replayed.<br>If the value of `CallerReference` is new (regardless of the content of the `DistributionConfig` object), CloudFront creates a new distribution.<br>If `CallerReference` is a value that you already sent in a previous request to create a distribution, CloudFront returns a `DistributionAlreadyExists` error. |
| `Aliases` | [Aliases](shapes-1.md#aliases) | no |  | Note:<br>This field only supports standard distributions. You can't specify this field for multi-tenant distributions. For more information, see [Unsupported features for SaaS Manager for Amazon CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/distribution-config-options.html#unsupported-saas) in the Amazon CloudFront Developer Guide.<br>A complex type that contains information about CNAMEs (alternate domain names), if any, for this distribution. |
| `DefaultRootObject` | string | no |  | When a viewer requests the root URL for your distribution, the default root object is the object that you want CloudFront to request from your origin. For example, if your root URL is `https://www.example.com`, you can specify CloudFront to return the `index.html` file as the default root object. You can specify a default root object so that viewers see a specific file or object, instead of another object in your distribution (for example, `https://www.example.com/product-description.html`). A default root object avoids exposing the contents of your distribution.<br>You can specify the object name or a path to the object name (for example, `index.html` or `exampleFolderName/index.html`). Your string can't begin with a forward slash (`/`). Only specify the object name or the path to the object.<br>If you don't want to specify a default root object when you create a distribution, include an empty `DefaultRootObject` element.<br>To delete the default root object from an existing distribution, update the distribution configuration and include an empty `DefaultRootObject` element.<br>To replace the default root object, update the distribution configuration and specify the new object.<br>For more information about the default root object, see [Specify a default root object](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/DefaultRootObject.html) in the Amazon CloudFront Developer Guide. |
| `Origins` | [Origins](shapes-3.md#origins) | yes |  | A complex type that contains information about origins for this distribution. |
| `OriginGroups` | [OriginGroups](shapes-3.md#origingroups) | no |  | A complex type that contains information about origin groups for this distribution. |
| `DefaultCacheBehavior` | [DefaultCacheBehavior](shapes-3.md#defaultcachebehavior) | yes |  | A complex type that describes the default cache behavior if you don't specify a `CacheBehavior` element or if files don't match any of the values of `PathPattern` in `CacheBehavior` elements. You must create exactly one default cache behavior. |
| `CacheBehaviors` | [CacheBehaviors](shapes-3.md#cachebehaviors) | no |  | A complex type that contains zero or more `CacheBehavior` elements. |
| `CustomErrorResponses` | [CustomErrorResponses](shapes-1.md#customerrorresponses) | no |  | A complex type that controls the following:<br>- Whether CloudFront replaces HTTP status codes in the 4xx and 5xx range with custom error messages before returning the response to the viewer.<br>- How long CloudFront caches HTTP status codes in the 4xx and 5xx range.<br>For more information about custom error pages, see [Customizing Error Responses](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/custom-error-pages.html) in the Amazon CloudFront Developer Guide. |
| `Comment` | string | yes | sensitive | A comment to describe the distribution. The comment cannot be longer than 128 characters. |
| `Logging` | [LoggingConfig](shapes-2.md#loggingconfig) | no |  | A complex type that controls whether access logs are written for the distribution.<br>For more information about logging, see [Access Logs](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/AccessLogs.html) in the Amazon CloudFront Developer Guide. |
| `PriceClass` | [PriceClass](shapes-2.md#priceclass) | no |  | Note:<br>This field only supports standard distributions. You can't specify this field for multi-tenant distributions. For more information, see [Unsupported features for SaaS Manager for Amazon CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/distribution-config-options.html#unsupported-saas) in the Amazon CloudFront Developer Guide.<br>The price class that corresponds with the maximum price that you want to pay for CloudFront service. If you specify `PriceClass_All`, CloudFront responds to requests for your objects from all CloudFront edge locations.<br>If you specify a price class other than `PriceClass_All`, CloudFront serves your objects from the CloudFront edge location that has the lowest latency among the edge locations in your price class. Viewers who are in or near regions that are excluded from your specified price class may encounter slower performance.<br>For more information about price classes, see [Choosing the Price Class for a CloudFront Distribution](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/PriceClass.html) in the Amazon CloudFront Developer Guide. For information about CloudFront pricing, including how price classes (such as Price Class 100) map to CloudFront regions, see [Amazon CloudFront Pricing](http://aws.amazon.com/cloudfront/pricing/). |
| `Enabled` | boolean | yes |  | From this field, you can enable or disable the selected distribution. |
| `ViewerCertificate` | [ViewerCertificate](shapes-3.md#viewercertificate) | no |  | A complex type that determines the distribution's SSL/TLS configuration for communicating with viewers. |
| `Restrictions` | [Restrictions](shapes-3.md#restrictions) | no |  | A complex type that identifies ways in which you want to restrict distribution of your content. |
| `WebACLId` | string | no |  | Note:<br>Multi-tenant distributions only support WAF V2 web ACLs.<br>A unique identifier that specifies the WAF web ACL, if any, to associate with this distribution. To specify a web ACL created using the latest version of WAF, use the ACL ARN, for example `arn:aws:wafv2:us-east-1:123456789012:global/webacl/ExampleWebACL/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111`. To specify a web ACL created using WAF Classic, use the ACL ID, for example `a1b2c3d4-5678-90ab-cdef-EXAMPLE11111`.<br>WAF is a web application firewall that lets you monitor the HTTP and HTTPS requests that are forwarded to CloudFront, and lets you control access to your content. Based on conditions that you specify, such as the IP addresses that requests originate from or the values of query strings, CloudFront responds to requests either with the requested content or with an HTTP 403 status code (Forbidden). You can also configure CloudFront to return a custom error page when a request is blocked. For more information about WAF, see the [WAF Developer Guide](https://docs.aws.amazon.com/waf/latest/developerguide/what-is-aws-waf.html). |
| `HttpVersion` | [HttpVersion](shapes-1.md#httpversion) | no |  | (Optional) Specify the HTTP version(s) that you want viewers to use to communicate with CloudFront. The default value for new web distributions is `http2`. Viewers that don't support HTTP/2 automatically use an earlier HTTP version.<br>For viewers and CloudFront to use HTTP/2, viewers must support TLSv1.2 or later, and must support Server Name Indication (SNI).<br>For viewers and CloudFront to use HTTP/3, viewers must support TLSv1.3 and Server Name Indication (SNI). CloudFront supports HTTP/3 connection migration to allow the viewer to switch networks without losing connection. For more information about connection migration, see [Connection Migration](https://www.rfc-editor.org/rfc/rfc9000.html#name-connection-migration) at RFC 9000. For more information about supported TLSv1.3 ciphers, see [Supported protocols and ciphers between viewers and CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/secure-connections-supported-viewer-protocols-ciphers.html). |
| `IsIPV6Enabled` | boolean | no |  | Note:<br>To use this field for a multi-tenant distribution, use a connection group instead. For more information, see [ConnectionGroup](https://docs.aws.amazon.com/cloudfront/latest/APIReference/API_ConnectionGroup.html).<br>If you want CloudFront to respond to IPv6 DNS requests with an IPv6 address for your distribution, specify `true`. If you specify `false`, CloudFront responds to IPv6 DNS requests with the DNS response code `NOERROR` and with no IP addresses. This allows viewers to submit a second request, for an IPv4 address for your distribution.<br>In general, you should enable IPv6 if you have users on IPv6 networks who want to access your content. However, if you're using signed URLs or signed cookies to restrict access to your content, and if you're using a custom policy that includes the `IpAddress` parameter to restrict the IP addresses that can access your content, don't enable IPv6. If you want to restrict access to some content by IP address and not restrict access to other content (or restrict access but not by IP address), you can create two distributions. For more information, see [Creating a Signed URL Using a Custom Policy](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-creating-signed-url-custom-policy.html) in the Amazon CloudFront Developer Guide.<br>If you're using an Route 53 Amazon Web Services Integration alias resource record set to route traffic to your CloudFront distribution, you need to create a second alias resource record set when both of the following are true:<br>- You enable IPv6 for the distribution<br>- You're using alternate domain names in the URLs for your objects<br>For more information, see [Routing Traffic to an Amazon CloudFront Web Distribution by Using Your Domain Name](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-to-cloudfront-distribution.html) in the Route 53 Amazon Web Services Integration Developer Guide.<br>If you created a CNAME resource record set, either with Route 53 Amazon Web Services Integration or with another DNS service, you don't need to make any changes. A CNAME record will route traffic to your distribution regardless of the IP address format of the viewer request. |
| `ContinuousDeploymentPolicyId` | string | no |  | Note:<br>This field only supports standard distributions. You can't specify this field for multi-tenant distributions. For more information, see [Unsupported features for SaaS Manager for Amazon CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/distribution-config-options.html#unsupported-saas) in the Amazon CloudFront Developer Guide.<br>The identifier of a continuous deployment policy. For more information, see `CreateContinuousDeploymentPolicy`. |
| `Staging` | boolean | no |  | Note:<br>This field only supports standard distributions. You can't specify this field for multi-tenant distributions. For more information, see [Unsupported features for SaaS Manager for Amazon CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/distribution-config-options.html#unsupported-saas) in the Amazon CloudFront Developer Guide.<br>A Boolean that indicates whether this is a staging distribution. When this value is `true`, this is a staging distribution. When this value is `false`, this is not a staging distribution. |
| `AnycastIpListId` | string | no |  | Note:<br>To use this field for a multi-tenant distribution, use a connection group instead. For more information, see [ConnectionGroup](https://docs.aws.amazon.com/cloudfront/latest/APIReference/API_ConnectionGroup.html).<br>ID of the Anycast static IP list that is associated with the distribution. |
| `TenantConfig` | [TenantConfig](shapes-3.md#tenantconfig) | no |  | Note:<br>This field only supports multi-tenant distributions. You can't specify this field for standard distributions. For more information, see [Unsupported features for SaaS Manager for Amazon CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/distribution-config-options.html#unsupported-saas) in the Amazon CloudFront Developer Guide.<br>A distribution tenant configuration. |
| `ConnectionMode` | [ConnectionMode](shapes-1.md#connectionmode) | no |  | This field specifies whether the connection mode is through a standard distribution (direct) or a multi-tenant distribution with distribution tenants (tenant-only). |
| `ViewerMtlsConfig` | [ViewerMtlsConfig](shapes-3.md#viewermtlsconfig) | no |  | The distribution's viewer mTLS configuration. |
| `ConnectionFunctionAssociation` | [ConnectionFunctionAssociation](shapes-1.md#connectionfunctionassociation) | no |  | The distribution's connection function association. |
| `CacheTagConfig` | [CacheTagConfig](shapes-1.md#cachetagconfig) | no |  | Configuration for cache tag extraction from origin responses. When specified, CloudFront reads the header named in `HeaderName` from origin responses and stores the comma-separated values as cache tags on the object.<br>Distributions without `CacheTagConfig` do not extract tags. When `CacheTagConfig` is removed from a distribution via `UpdateDistribution`, CloudFront stops extracting tags from origin responses.<br>Note:<br>Changing the `HeaderName` on an existing distribution does not retroactively affect previously cached objects. Tag-based invalidations will not apply to objects already cached using a previous header. To ensure tag invalidations function after updating the header name, use path-based invalidations to recache all objects that use cache tags. |

### DistributionConfigWithTags

- Kind: structure
- A distribution Configuration and a list of tags to be associated with the distribution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DistributionConfig` | [DistributionConfig](shapes-3.md#distributionconfig) | yes |  | A distribution configuration. |
| `Tags` | [Tags](shapes-3.md#tags) | yes |  | A complex type that contains zero or more `Tag` elements. |

### DistributionList

- Kind: structure
- A distribution list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Marker` | string | yes |  | The value you provided for the `Marker` request parameter. |
| `NextMarker` | string | no |  | If `IsTruncated` is `true`, this element is present and contains the value you can use for the `Marker` request parameter to continue listing your distributions where they left off. |
| `MaxItems` | integer | yes |  | The value you provided for the `MaxItems` request parameter. |
| `IsTruncated` | boolean | yes |  | A flag that indicates whether more distributions remain to be listed. If your results were truncated, you can make a follow-up pagination request using the `Marker` request parameter to retrieve more distributions in the list. |
| `Quantity` | integer | yes |  | The number of distributions that were created by the current Amazon Web Services account. |
| `Items` | list<[DistributionSummary](shapes-3.md#distributionsummary)> | no |  | A complex type that contains one `DistributionSummary` element for each distribution that was created by the current Amazon Web Services account. |

### DistributionSummary

- Kind: structure
- A summary of the information about a CloudFront distribution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | The identifier for the distribution. For example: `EDFDVBD632BHDS5`. |
| `ARN` | string | yes |  | The ARN (Amazon Resource Name) for the distribution. For example: `arn:aws:cloudfront::123456789012:distribution/EDFDVBD632BHDS5`, where `123456789012` is your Amazon Web Services account ID. |
| `ETag` | string | no |  | The current version of the distribution. |
| `Status` | string | yes |  | The current status of the distribution. When the status is `Deployed`, the distribution's information is propagated to all CloudFront edge locations. |
| `LastModifiedTime` | timestamp | yes |  | The date and time the distribution was last modified. |
| `DomainName` | string | yes |  | The domain name that corresponds to the distribution, for example, `d111111abcdef8.cloudfront.net`. |
| `Aliases` | [Aliases](shapes-1.md#aliases) | yes |  | A complex type that contains information about CNAMEs (alternate domain names), if any, for this distribution. |
| `Origins` | [Origins](shapes-3.md#origins) | yes |  | A complex type that contains information about origins for this distribution. |
| `OriginGroups` | [OriginGroups](shapes-3.md#origingroups) | no |  | A complex type that contains information about origin groups for this distribution. |
| `DefaultCacheBehavior` | [DefaultCacheBehavior](shapes-3.md#defaultcachebehavior) | yes |  | A complex type that describes the default cache behavior if you don't specify a `CacheBehavior` element or if files don't match any of the values of `PathPattern` in `CacheBehavior` elements. You must create exactly one default cache behavior. |
| `CacheBehaviors` | [CacheBehaviors](shapes-3.md#cachebehaviors) | yes |  | A complex type that contains zero or more `CacheBehavior` elements. |
| `CustomErrorResponses` | [CustomErrorResponses](shapes-1.md#customerrorresponses) | yes |  | A complex type that contains zero or more `CustomErrorResponses` elements. |
| `Comment` | string | yes | sensitive | The comment originally specified when this distribution was created. |
| `PriceClass` | [PriceClass](shapes-2.md#priceclass) | yes |  | Note:<br>This field only supports standard distributions. You can't specify this field for multi-tenant distributions. For more information, see [Unsupported features for SaaS Manager for Amazon CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/distribution-config-options.html#unsupported-saas) in the Amazon CloudFront Developer Guide.<br>A complex type that contains information about price class for this streaming distribution. |
| `Enabled` | boolean | yes |  | Whether the distribution is enabled to accept user requests for content. |
| `ViewerCertificate` | [ViewerCertificate](shapes-3.md#viewercertificate) | yes |  | A complex type that determines the distribution's SSL/TLS configuration for communicating with viewers. |
| `Restrictions` | [Restrictions](shapes-3.md#restrictions) | yes |  | A complex type that identifies ways in which you want to restrict distribution of your content. |
| `WebACLId` | string | yes |  | The Web ACL Id (if any) associated with the distribution. |
| `HttpVersion` | [HttpVersion](shapes-1.md#httpversion) | yes |  | Specify the maximum HTTP version that you want viewers to use to communicate with CloudFront. The default value for new web distributions is `http2`. Viewers that don't support `HTTP/2` will automatically use an earlier version. |
| `IsIPV6Enabled` | boolean | yes |  | Whether CloudFront responds to IPv6 DNS requests with an IPv6 address for your distribution. |
| `AliasICPRecordals` | list<[AliasICPRecordal](shapes-1.md#aliasicprecordal)> | no |  | Amazon Web Services services in China customers must file for an Internet Content Provider (ICP) recordal if they want to serve content publicly on an alternate domain name, also known as a CNAME, that they've added to CloudFront. AliasICPRecordal provides the ICP recordal status for CNAMEs associated with distributions.<br>For more information about ICP recordals, see [Signup, Accounts, and Credentials](https://docs.amazonaws.cn/en_us/aws/latest/userguide/accounts-and-credentials.html) in Getting Started with Amazon Web Services services in China. |
| `Staging` | boolean | yes |  | A Boolean that indicates whether this is a staging distribution. When this value is `true`, this is a staging distribution. When this value is `false`, this is not a staging distribution. |
| `ConnectionMode` | [ConnectionMode](shapes-1.md#connectionmode) | no |  | This field specifies whether the connection mode is through a standard distribution (direct) or a multi-tenant distribution with distribution tenants (tenant-only). |
| `AnycastIpListId` | string | no |  | ID of the Anycast static IP list that is associated with the distribution. |
| `ViewerMtlsConfig` | [ViewerMtlsConfig](shapes-3.md#viewermtlsconfig) | no |  | The distribution's viewer mTLS configuration. |
| `ConnectionFunctionAssociation` | [ConnectionFunctionAssociation](shapes-1.md#connectionfunctionassociation) | no |  | The distribution's connection function association. |

### DomainItem

- Kind: structure
- The domain for the specified distribution tenant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Domain` | string | yes |  | The domain name. |
| `ServeOn` | [ServeOn](shapes-3.md#serveon) | no |  | Specifies which requests for this domain CloudFront routes to the distribution tenant. Valid values are:<br>- `any` – CloudFront routes requests for this domain to the distribution tenant regardless of the IP address that they arrive on. This is the default if you don't specify a value.<br>- `anycast-ip-list-only` – CloudFront routes requests for this domain to the distribution tenant only when they arrive on the Anycast static IPs of the distribution tenant's connection group. CloudFront treats requests that arrive on other IP addresses as requests for an unknown domain. |

### DomainResult

- Kind: structure
- The details about the domain result.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Domain` | string | yes |  | The specified domain. |
| `Status` | [DomainStatus](shapes-1.md#domainstatus) | no |  | Whether the domain is active or inactive. |
| `StatusReasonCode` | [StatusReasonCode](shapes-4.md#statusreasoncode) | no |  | The reason for the domain's status. CloudFront evaluates the reason when the distribution tenant is created or updated. Valid values are:<br>- `https-tenant-certificate` – The domain is active, and a valid certificate on the distribution tenant covers it. CloudFront uses that certificate for HTTPS requests for the domain.<br>- `https-distribution-certificate` – The domain is active, and a valid certificate on the multi-tenant distribution covers it. The distribution tenant doesn't have a valid certificate that covers the domain. CloudFront uses the multi-tenant distribution's certificate for HTTPS requests for the domain.<br>- `http-only-expired-tenant-certificate` – The domain is active, but the certificate on the distribution tenant that covers it has expired, and no valid certificate on the multi-tenant distribution covers it. CloudFront serves the domain only over HTTP, and only if the cache behaviors of the multi-tenant distribution allow HTTP.<br>- `http-only-expired-distribution-certificate` – The domain is active, but the certificate on the multi-tenant distribution that covers it has expired, and no certificate on the distribution tenant covers it. CloudFront serves the domain only over HTTP, and only if the cache behaviors of the multi-tenant distribution allow HTTP.<br>- `http-only-no-covering-certificate` – The domain is active, but no certificate on the distribution tenant or the multi-tenant distribution covers it. CloudFront serves the domain only over HTTP, and only if the cache behaviors of the multi-tenant distribution allow HTTP.<br>- `domain-control-not-established` – The domain is inactive because CloudFront couldn't validate that you control it. CloudFront doesn't respond to viewer requests for the domain.<br>- `not-evaluated` – CloudFront hasn't evaluated a reason for the domain's status. For example, the distribution tenant hasn't been updated since CloudFront started to report status reasons. |
| `StatusReason` | string | no |  | Explains the reason for the domain's status. |
| `ServeOn` | [ServeOn](shapes-3.md#serveon) | no |  | Specifies which requests for this domain CloudFront routes to the distribution tenant. Valid values are:<br>- `any` – CloudFront routes requests for this domain to the distribution tenant regardless of the IP address that they arrive on. This is the default if you don't specify a value.<br>- `anycast-ip-list-only` – CloudFront routes requests for this domain to the distribution tenant only when they arrive on the Anycast static IPs of the distribution tenant's connection group. CloudFront treats requests that arrive on other IP addresses as requests for an unknown domain. |

### ManagedCertificateDetails

- Kind: structure
- Contains details about the CloudFront managed ACM certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateArn` | string | no |  | The ARN of the CloudFront managed ACM certificate. |
| `CertificateStatus` | [ManagedCertificateStatus](shapes-2.md#managedcertificatestatus) | no |  | The status of the CloudFront managed ACM certificate.<br>Note:<br>Your distribution tenant will be updated with the latest certificate status. When calling the [UpdateDistributionTenant](https://docs.aws.amazon.com/cloudfront/latest/APIReference/API_UpdateDistributionTenant.html) operation, use the latest value for the `ETag`. |
| `ValidationTokenHost` | [ValidationTokenHost](shapes-3.md#validationtokenhost) | no |  | Contains details about the validation token host of the specified CloudFront managed ACM certificate.<br>- For `cloudfront`, CloudFront will automatically serve the validation token. Choose this mode if you can point the domain's DNS to CloudFront immediately.<br>- For `self-hosted`, you serve the validation token from your existing infrastructure. Choose this mode when you need to maintain current traffic flow while your certificate is being issued. You can place the validation token at the well-known path on your existing web server, wait for ACM to validate and issue the certificate, and then update your DNS to point to CloudFront.<br>Note:<br>This setting only affects the initial certificate request. Once the DNS points to CloudFront, all future certificate renewals are automatically handled through CloudFront. |
| `ValidationTokenDetails` | list<[ValidationTokenDetail](shapes-3.md#validationtokendetail)> | no |  | Contains details about the validation token of the specified CloudFront managed ACM certificate. |

### ManagedCertificateRequest

- Kind: structure
- An object that represents the request for the Amazon CloudFront managed ACM certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ValidationTokenHost` | [ValidationTokenHost](shapes-3.md#validationtokenhost) | yes |  | Specify how the HTTP validation token will be served when requesting the CloudFront managed ACM certificate.<br>- For `cloudfront`, CloudFront will automatically serve the validation token. Choose this mode if you can point the domain's DNS to CloudFront immediately.<br>- For `self-hosted`, you serve the validation token from your existing infrastructure. Choose this mode when you need to maintain current traffic flow while your certificate is being issued. You can place the validation token at the well-known path on your existing web server, wait for ACM to validate and issue the certificate, and then update your DNS to point to CloudFront. |
| `PrimaryDomainName` | string | no |  | The primary domain name associated with the CloudFront managed ACM certificate. |
| `CertificateTransparencyLoggingPreference` | [CertificateTransparencyLoggingPreference](shapes-1.md#certificatetransparencyloggingpreference) | no |  | You can opt out of certificate transparency logging by specifying the `disabled` option. Opt in by specifying `enabled`. For more information, see [Certificate Transparency Logging](https://docs.aws.amazon.com/acm/latest/userguide/acm-concepts.html#concept-transparency) in the Certificate Manager User Guide. |

### Origin

- Kind: structure
- An origin.<br>An origin is the location where content is stored, and from which CloudFront gets content to serve to viewers. To specify an origin:<br>- Use `S3OriginConfig` to specify an Amazon S3 bucket that is not configured with static website hosting.<br>- Use `VpcOriginConfig` to specify a VPC origin.<br>- Use `CustomOriginConfig` to specify all other kinds of origins, including:<br>- An Amazon S3 bucket that is configured with static website hosting<br>- An Elastic Load Balancing load balancer<br>- An Elemental MediaPackage endpoint<br>- An Elemental MediaStore container<br>- Any other HTTP server, running on an Amazon EC2 instance or any other kind of host<br>For the current maximum number of origins that you can specify per distribution, see [General Quotas on Web Distributions](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/cloudfront-limits.html#limits-web-distributions) in the Amazon CloudFront Developer Guide (quotas were formerly referred to as limits).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | A unique identifier for the origin. This value must be unique within the distribution.<br>Use this value to specify the `TargetOriginId` in a `CacheBehavior` or `DefaultCacheBehavior`. |
| `DomainName` | string | yes |  | The domain name for the origin.<br>For more information, see [Origin Domain Name](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/distribution-web-values-specify.html#DownloadDistValuesDomainName) in the Amazon CloudFront Developer Guide. |
| `OriginPath` | string | no |  | An optional path that CloudFront appends to the origin domain name when CloudFront requests content from the origin.<br>For more information, see [Origin Path](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/distribution-web-values-specify.html#DownloadDistValuesOriginPath) in the Amazon CloudFront Developer Guide. |
| `CustomHeaders` | [CustomHeaders](shapes-2.md#customheaders) | no |  | A list of HTTP header names and values that CloudFront adds to the requests that it sends to the origin.<br>For more information, see [Adding Custom Headers to Origin Requests](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/add-origin-custom-headers.html) in the Amazon CloudFront Developer Guide. |
| `S3OriginConfig` | [S3OriginConfig](shapes-3.md#s3originconfig) | no |  | Use this type to specify an origin that is an Amazon S3 bucket that is not configured with static website hosting. To specify any other type of origin, including an Amazon S3 bucket that is configured with static website hosting, use the `CustomOriginConfig` type instead. |
| `CustomOriginConfig` | [CustomOriginConfig](shapes-3.md#customoriginconfig) | no |  | Use this type to specify an origin that is not an Amazon S3 bucket, with one exception. If the Amazon S3 bucket is configured with static website hosting, use this type. If the Amazon S3 bucket is not configured with static website hosting, use the `S3OriginConfig` type instead. |
| `VpcOriginConfig` | [VpcOriginConfig](shapes-3.md#vpcoriginconfig) | no |  | The VPC origin configuration. |
| `ConnectionAttempts` | integer | no |  | The number of times that CloudFront attempts to connect to the origin. The minimum number is 1, the maximum is 3, and the default (if you don't specify otherwise) is 3.<br>For a custom origin (including an Amazon S3 bucket that's configured with static website hosting), this value also specifies the number of times that CloudFront attempts to get a response from the origin, in the case of an [Origin Response Timeout](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/distribution-web-values-specify.html#DownloadDistValuesOriginResponseTimeout).<br>For more information, see [Origin Connection Attempts](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/distribution-web-values-specify.html#origin-connection-attempts) in the Amazon CloudFront Developer Guide. |
| `ConnectionTimeout` | integer | no |  | The number of seconds that CloudFront waits when trying to establish a connection to the origin. The minimum timeout is 1 second, the maximum is 10 seconds, and the default (if you don't specify otherwise) is 10 seconds.<br>For more information, see [Origin Connection Timeout](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/distribution-web-values-specify.html#origin-connection-timeout) in the Amazon CloudFront Developer Guide. |
| `ResponseCompletionTimeout` | integer | no |  | The time (in seconds) that a request from CloudFront to the origin can stay open and wait for a response. If the complete response isn't received from the origin by this time, CloudFront ends the connection.<br>The value for `ResponseCompletionTimeout` must be equal to or greater than the value for `OriginReadTimeout`. If you don't set a value for `ResponseCompletionTimeout`, CloudFront doesn't enforce a maximum value.<br>For more information, see [Response completion timeout](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/DownloadDistValuesOrigin.html#response-completion-timeout) in the Amazon CloudFront Developer Guide. |
| `OriginShield` | [OriginShield](shapes-2.md#originshield) | no |  | CloudFront Origin Shield. Using Origin Shield can help reduce the load on your origin.<br>For more information, see [Using Origin Shield](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/origin-shield.html) in the Amazon CloudFront Developer Guide. |
| `OriginAccessControlId` | string | no |  | The unique identifier of an origin access control for this origin.<br>For more information, see [Restricting access to an Amazon S3 origin](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-restricting-access-to-s3.html) in the Amazon CloudFront Developer Guide. |

### OriginGroup

- Kind: structure
- An origin group includes two origins (a primary origin and a secondary origin to failover to) and a failover criteria that you specify. You create an origin group to support origin failover in CloudFront. When you create or update a distribution, you can specify the origin group instead of a single origin, and CloudFront will failover from the primary origin to the secondary origin under the failover conditions that you've chosen.<br>Optionally, you can choose selection criteria for your origin group to specify how your origins are selected when your distribution routes viewer requests.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | The origin group's ID. |
| `FailoverCriteria` | [OriginGroupFailoverCriteria](shapes-3.md#origingroupfailovercriteria) | yes |  | A complex type that contains information about the failover criteria for an origin group. |
| `Members` | [OriginGroupMembers](shapes-2.md#origingroupmembers) | yes |  | A complex type that contains information about the origins in an origin group. |
| `SelectionCriteria` | [OriginGroupSelectionCriteria](shapes-2.md#origingroupselectioncriteria) | no |  | The selection criteria for the origin group. For more information, see [Create an origin group](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/high_availability_origin_failover.html#concept_origin_groups.creating) in the Amazon CloudFront Developer Guide. |

### OriginGroupFailoverCriteria

- Kind: structure
- A complex data type that includes information about the failover criteria for an origin group, including the status codes for which CloudFront will failover from the primary origin to the second origin.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StatusCodes` | [StatusCodes](shapes-3.md#statuscodes) | yes |  | The status codes that, when returned from the primary origin, will trigger CloudFront to failover to the second origin. |

### OriginGroups

- Kind: structure
- A complex data type for the origin groups specified for a distribution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Quantity` | integer | yes |  | The number of origin groups. |
| `Items` | list<[OriginGroup](shapes-3.md#origingroup)> | no |  | The items (origin groups) in a distribution. |

### OriginSslProtocols

- Kind: structure
- A complex type that contains information about the SSL/TLS protocols that CloudFront can use when establishing an HTTPS connection with your origin.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Quantity` | integer | yes |  | The number of SSL/TLS protocols that you want to allow CloudFront to use when establishing an HTTPS connection with this origin. |
| `Items` | list<[SslProtocol](shapes-3.md#sslprotocol)> | yes |  | A list that contains allowed SSL/TLS protocols for this distribution. |

### Origins

- Kind: structure
- Contains information about the origins for this distribution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Quantity` | integer | yes |  | The number of origins for this distribution. |
| `Items` | list<[Origin](shapes-3.md#origin)> | yes | length 1.. | A list of origins. |

### ParameterDefinition

- Kind: structure
- A list of parameter values to add to the resource. A parameter is specified as a key-value pair. A valid parameter value must exist for any parameter that is marked as required in the multi-tenant distribution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `^[a-zA-Z0-9-_]+$` | The name of the parameter. |
| `Definition` | [ParameterDefinitionSchema](shapes-3.md#parameterdefinitionschema) | yes |  | The value that you assigned to the parameter. |

### ParameterDefinitionSchema

- Kind: structure
- An object that contains information about the parameter definition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StringSchema` | [StringSchemaConfig](shapes-3.md#stringschemaconfig) | no |  | An object that contains information about the string schema. |

### Restrictions

- Kind: structure
- A complex type that identifies ways in which you want to restrict distribution of your content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GeoRestriction` | [GeoRestriction](shapes-1.md#georestriction) | yes |  | A complex type that controls the countries in which your content is distributed. CloudFront determines the location of your users using `MaxMind` GeoIP databases. |

### S3Origin

- Kind: structure
- A complex type that contains information about the Amazon S3 bucket from which you want CloudFront to get your media files for distribution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes |  | The DNS name of the Amazon S3 origin. |
| `OriginAccessIdentity` | string | yes |  | The CloudFront origin access identity to associate with the distribution. Use an origin access identity to configure the distribution so that end users can only access objects in an Amazon S3 bucket through CloudFront.<br>If you want end users to be able to access objects using either the CloudFront URL or the Amazon S3 URL, specify an empty `OriginAccessIdentity` element.<br>To delete the origin access identity from an existing distribution, update the distribution configuration and include an empty `OriginAccessIdentity` element.<br>To replace the origin access identity, update the distribution configuration and specify the new origin access identity.<br>For more information, see [Using an Origin Access Identity to Restrict Access to Your Amazon S3 Content](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-restricting-access-to-s3.html) in the Amazon CloudFront Developer Guide. |

### S3OriginConfig

- Kind: structure
- A complex type that contains information about the Amazon S3 origin. If the origin is a custom origin or an S3 bucket that is configured as a website endpoint, use the `CustomOriginConfig` element instead.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OriginAccessIdentity` | string | yes | model default `""` | Note:<br>If you're using origin access control (OAC) instead of origin access identity, specify an empty `OriginAccessIdentity` element. For more information, see [Restricting access to an Amazon Web Services](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-restricting-access-to-origin.html) in the Amazon CloudFront Developer Guide.<br>The CloudFront origin access identity to associate with the origin. Use an origin access identity to configure the origin so that viewers can only access objects in an Amazon S3 bucket through CloudFront. The format of the value is:<br>`origin-access-identity/cloudfront/ID-of-origin-access-identity`<br>The `ID-of-origin-access-identity` is the value that CloudFront returned in the `ID` element when you created the origin access identity.<br>If you want viewers to be able to access objects using either the CloudFront URL or the Amazon S3 URL, specify an empty `OriginAccessIdentity` element.<br>To delete the origin access identity from an existing distribution, update the distribution configuration and include an empty `OriginAccessIdentity` element.<br>To replace the origin access identity, update the distribution configuration and specify the new origin access identity.<br>For more information about the origin access identity, see [Serving Private Content through CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/PrivateContent.html) in the Amazon CloudFront Developer Guide. |
| `OriginReadTimeout` | integer | no |  | Specifies how long, in seconds, CloudFront waits for a response from the origin. This is also known as the origin response timeout. The minimum timeout is 1 second, the maximum is 120 seconds, and the default (if you don't specify otherwise) is 30 seconds.<br>For more information, see [Response timeout](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/DownloadDistValuesOrigin.html#DownloadDistValuesOriginResponseTimeout) in the Amazon CloudFront Developer Guide. |

### SSLSupportMethod

- Kind: enum

| Value | Description |
|---|---|
| `sni-only` |  |
| `vip` |  |
| `static-ip` |  |

### ServeOn

- Kind: enum

| Value | Description |
|---|---|
| `any` |  |
| `anycast-ip-list-only` |  |

### SessionStickinessConfig

- Kind: structure
- Session stickiness provides the ability to define multiple requests from a single viewer as a single session. This prevents the potentially inconsistent experience of sending some of a given user's requests to your staging distribution, while others are sent to your primary distribution. Define the session duration using TTL values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdleTTL` | integer | yes |  | The amount of time after which you want sessions to cease if no requests are received. Allowed values are 300–3600 seconds (5–60 minutes).<br>The value must be less than or equal to `MaximumTTL`. |
| `MaximumTTL` | integer | yes |  | The maximum amount of time to consider requests from the viewer as being part of the same session. Allowed values are 300–3600 seconds (5–60 minutes).<br>The value must be greater than or equal to `IdleTTL`. |

### Signer

- Kind: structure
- A list of Amazon Web Services accounts and the active CloudFront key pairs in each account that CloudFront can use to verify the signatures of signed URLs and signed cookies.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AwsAccountNumber` | string | no |  | An Amazon Web Services account number that contains active CloudFront key pairs that CloudFront can use to verify the signatures of signed URLs and signed cookies. If the Amazon Web Services account that owns the key pairs is the same account that owns the CloudFront distribution, the value of this field is `self`. |
| `KeyPairIds` | [KeyPairIds](shapes-1.md#keypairids) | no |  | A list of CloudFront key pair identifiers. |

### SslProtocol

- Kind: enum

| Value | Description |
|---|---|
| `SSLv3` |  |
| `TLSv1` |  |
| `TLSv1.1` |  |
| `TLSv1.2` |  |

### StagingDistributionDnsNames

- Kind: structure
- The CloudFront domain name of the staging distribution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Quantity` | integer | yes |  | The number of CloudFront domain names in your staging distribution. |
| `Items` | list<string> | no |  | The CloudFront domain name of the staging distribution. |

### StagingDistributionInUse

- Kind: structure (error, client, HTTP 409)
- A continuous deployment policy for this staging distribution already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### StatusCodes

- Kind: structure
- A complex data type for the status codes that you specify that, when returned by a primary origin, trigger CloudFront to failover to a second origin.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Quantity` | integer | yes |  | The number of status codes. |
| `Items` | list<integer> | yes | length 1.. | The items (status codes) for an origin group. |

### StreamingDistribution

- Kind: structure
- A streaming distribution tells CloudFront where you want RTMP content to be delivered from, and the details about how to track and manage content delivery.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | The identifier for the RTMP distribution. For example: `EGTXBD79EXAMPLE`. |
| `ARN` | string | yes |  | The ARN (Amazon Resource Name) for the distribution. For example: `arn:aws:cloudfront::123456789012:distribution/EDFDVBD632BHDS5`, where `123456789012` is your Amazon Web Services account ID. |
| `Status` | string | yes |  | The current status of the RTMP distribution. When the status is `Deployed`, the distribution's information is propagated to all CloudFront edge locations. |
| `LastModifiedTime` | timestamp | no |  | The date and time that the distribution was last modified. |
| `DomainName` | string | yes |  | The domain name that corresponds to the streaming distribution, for example, `s5c39gqb8ow64r.cloudfront.net`. |
| `ActiveTrustedSigners` | [ActiveTrustedSigners](shapes-3.md#activetrustedsigners) | yes |  | A complex type that lists the Amazon Web Services accounts, if any, that you included in the `TrustedSigners` complex type for this distribution. These are the accounts that you want to allow to create signed URLs for private content.<br>The `Signer` complex type lists the Amazon Web Services account number of the trusted signer or `self` if the signer is the Amazon Web Services account that created the distribution. The `Signer` element also includes the IDs of any active CloudFront key pairs that are associated with the trusted signer's Amazon Web Services account. If no `KeyPairId` element appears for a `Signer`, that signer can't create signed URLs.<br>For more information, see [Serving Private Content through CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/PrivateContent.html) in the Amazon CloudFront Developer Guide. |
| `StreamingDistributionConfig` | [StreamingDistributionConfig](shapes-3.md#streamingdistributionconfig) | yes |  | The current configuration information for the RTMP distribution. |

### StreamingDistributionAlreadyExists

- Kind: structure (error, client, HTTP 409)
- The caller reference you attempted to create the streaming distribution with is associated with another distribution

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### StreamingDistributionConfig

- Kind: structure
- The RTMP distribution's configuration information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CallerReference` | string | yes |  | A unique value (for example, a date-time stamp) that ensures that the request can't be replayed.<br>If the value of `CallerReference` is new (regardless of the content of the `StreamingDistributionConfig` object), CloudFront creates a new distribution.<br>If `CallerReference` is a value that you already sent in a previous request to create a distribution, CloudFront returns a `DistributionAlreadyExists` error. |
| `S3Origin` | [S3Origin](shapes-3.md#s3origin) | yes |  | A complex type that contains information about the Amazon S3 bucket from which you want CloudFront to get your media files for distribution. |
| `Aliases` | [Aliases](shapes-1.md#aliases) | no |  | A complex type that contains information about CNAMEs (alternate domain names), if any, for this streaming distribution. |
| `Comment` | string | yes |  | Any comments you want to include about the streaming distribution. |
| `Logging` | [StreamingLoggingConfig](shapes-3.md#streamingloggingconfig) | no |  | A complex type that controls whether access logs are written for the streaming distribution. |
| `TrustedSigners` | [TrustedSigners](shapes-3.md#trustedsigners) | yes |  | A complex type that specifies any Amazon Web Services accounts that you want to permit to create signed URLs for private content. If you want the distribution to use signed URLs, include this element; if you want the distribution to use public URLs, remove this element. For more information, see [Serving Private Content through CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/PrivateContent.html) in the Amazon CloudFront Developer Guide. |
| `PriceClass` | [PriceClass](shapes-2.md#priceclass) | no |  | A complex type that contains information about price class for this streaming distribution. |
| `Enabled` | boolean | yes |  | Whether the streaming distribution is enabled to accept user requests for content. |

### StreamingDistributionConfigWithTags

- Kind: structure
- A streaming distribution Configuration and a list of tags to be associated with the streaming distribution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamingDistributionConfig` | [StreamingDistributionConfig](shapes-3.md#streamingdistributionconfig) | yes |  | A streaming distribution Configuration. |
| `Tags` | [Tags](shapes-3.md#tags) | yes |  | A complex type that contains zero or more `Tag` elements. |

### StreamingDistributionList

- Kind: structure
- A streaming distribution list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Marker` | string | yes |  | The value you provided for the `Marker` request parameter. |
| `NextMarker` | string | no |  | If `IsTruncated` is `true`, this element is present and contains the value you can use for the `Marker` request parameter to continue listing your RTMP distributions where they left off. |
| `MaxItems` | integer | yes |  | The value you provided for the `MaxItems` request parameter. |
| `IsTruncated` | boolean | yes |  | A flag that indicates whether more streaming distributions remain to be listed. If your results were truncated, you can make a follow-up pagination request using the `Marker` request parameter to retrieve more distributions in the list. |
| `Quantity` | integer | yes |  | The number of streaming distributions that were created by the current Amazon Web Services account. |
| `Items` | list<[StreamingDistributionSummary](shapes-3.md#streamingdistributionsummary)> | no |  | A complex type that contains one `StreamingDistributionSummary` element for each distribution that was created by the current Amazon Web Services account. |

### StreamingDistributionNotDisabled

- Kind: structure (error, client, HTTP 409)
- The specified CloudFront distribution is not disabled. You must disable the distribution before you can delete it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### StreamingDistributionSummary

- Kind: structure
- A summary of the information for a CloudFront streaming distribution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | The identifier for the distribution, for example, `EDFDVBD632BHDS5`. |
| `ARN` | string | yes |  | The ARN (Amazon Resource Name) for the streaming distribution. For example: `arn:aws:cloudfront::123456789012:streaming-distribution/EDFDVBD632BHDS5`, where `123456789012` is your Amazon Web Services account ID. |
| `Status` | string | yes |  | Indicates the current status of the distribution. When the status is `Deployed`, the distribution's information is fully propagated throughout the Amazon CloudFront system. |
| `LastModifiedTime` | timestamp | yes |  | The date and time the distribution was last modified. |
| `DomainName` | string | yes |  | The domain name corresponding to the distribution, for example, `d111111abcdef8.cloudfront.net`. |
| `S3Origin` | [S3Origin](shapes-3.md#s3origin) | yes |  | A complex type that contains information about the Amazon S3 bucket from which you want CloudFront to get your media files for distribution. |
| `Aliases` | [Aliases](shapes-1.md#aliases) | yes |  | A complex type that contains information about CNAMEs (alternate domain names), if any, for this streaming distribution. |
| `TrustedSigners` | [TrustedSigners](shapes-3.md#trustedsigners) | yes |  | A complex type that specifies the Amazon Web Services accounts, if any, that you want to allow to create signed URLs for private content. If you want to require signed URLs in requests for objects in the target origin that match the `PathPattern` for this cache behavior, specify `true` for `Enabled`, and specify the applicable values for `Quantity` and `Items`.If you don't want to require signed URLs in requests for objects that match `PathPattern`, specify `false` for `Enabled` and `0` for `Quantity`. Omit `Items`. To add, change, or remove one or more trusted signers, change `Enabled` to `true` (if it's currently `false`), change `Quantity` as applicable, and specify all of the trusted signers that you want to include in the updated distribution.<br>For more information, see [Serving Private Content through CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/PrivateContent.html) in the Amazon CloudFront Developer Guide. |
| `Comment` | string | yes |  | The comment originally specified when this distribution was created. |
| `PriceClass` | [PriceClass](shapes-2.md#priceclass) | yes |  | A complex type that contains information about price class for this streaming distribution. |
| `Enabled` | boolean | yes |  | Whether the distribution is enabled to accept end user requests for content. |

### StreamingLoggingConfig

- Kind: structure
- A complex type that controls whether access logs are written for this streaming distribution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes |  | Specifies whether you want CloudFront to save access logs to an Amazon S3 bucket. If you don't want to enable logging when you create a streaming distribution or if you want to disable logging for an existing streaming distribution, specify `false` for `Enabled`, and specify `empty Bucket` and `Prefix` elements. If you specify `false` for `Enabled` but you specify values for `Bucket` and `Prefix`, the values are automatically deleted. |
| `Bucket` | string | yes |  | The Amazon S3 bucket to store the access logs in, for example, `amzn-s3-demo-bucket.s3.amazonaws.com`. |
| `Prefix` | string | yes |  | An optional string that you want CloudFront to prefix to the access log filenames for this streaming distribution, for example, `myprefix/`. If you want to enable logging, but you don't want to specify a prefix, you still must include an empty `Prefix` element in the `Logging` element. |

### StringSchemaConfig

- Kind: structure
- The configuration for a string schema.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Comment` | string | no | sensitive | A comment to describe the parameter. |
| `DefaultValue` | string | no | length 1..256 | The default value of the parameter. |
| `Required` | boolean | yes |  | Whether the defined parameter is required. |

### Tag

- Kind: structure
- A complex type that contains `Tag` key and `Tag` value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | A string that contains `Tag` key.<br>The string length should be between 1 and 128 characters. Valid characters include `a-z`, `A-Z`, `0-9`, space, and the special characters `_ - . : / = + @`. |
| `Value` | string | no | length 0..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | A string that contains an optional `Tag` value.<br>The string length should be between 0 and 256 characters. Valid characters include `a-z`, `A-Z`, `0-9`, space, and the special characters `_ - . : / = + @`. |

### TagKeys

- Kind: structure
- A complex type that contains zero or more `Tag` elements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Items` | list<string> | no |  | A complex type that contains `Tag` key elements. |

### Tags

- Kind: structure
- A complex type that contains zero or more `Tag` elements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Items` | list<[Tag](shapes-3.md#tag)> | no |  | A complex type that contains `Tag` elements. |

### TenantConfig

- Kind: structure
- Note:<br>This field only supports multi-tenant distributions. You can't specify this field for standard distributions. For more information, see [Unsupported features for SaaS Manager for Amazon CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/distribution-config-options.html#unsupported-saas) in the Amazon CloudFront Developer Guide.<br>The configuration for a distribution tenant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterDefinitions` | list<[ParameterDefinition](shapes-3.md#parameterdefinition)> | no |  | The parameters that you specify for a distribution tenant. |

### TestFunctionFailed

- Kind: structure (error, server, HTTP 500)
- The CloudFront function failed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TestResult

- Kind: structure
- Contains the result of testing a CloudFront function with `TestFunction`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FunctionSummary` | [FunctionSummary](shapes-2.md#functionsummary) | no |  | Contains configuration information and metadata about the CloudFront function that was tested. |
| `ComputeUtilization` | string | no |  | The amount of time that the function took to run as a percentage of the maximum allowed time. For example, a compute utilization of 35 means that the function completed in 35% of the maximum allowed time. |
| `FunctionExecutionLogs` | list<string> | no | sensitive | Contains the log lines that the function wrote (if any) when running the test. |
| `FunctionErrorMessage` | string | no | sensitive | If the result of testing the function was an error, this field contains the error message. |
| `FunctionOutput` | string | no | sensitive | The event object returned by the function. For more information about the structure of the event object, see [Event object structure](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/functions-event-structure.html) in the Amazon CloudFront Developer Guide. |

### TooLongCSPInResponseHeadersPolicy

- Kind: structure (error, client, HTTP 400)
- The length of the `Content-Security-Policy` header value in the response headers policy exceeds the maximum.<br>For more information, see [Quotas](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/cloudfront-limits.html) (formerly known as limits) in the Amazon CloudFront Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyCacheBehaviors

- Kind: structure (error, client, HTTP 400)
- You cannot create more cache behaviors for the distribution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyCachePolicies

- Kind: structure (error, client, HTTP 400)
- You have reached the maximum number of cache policies for this Amazon Web Services account. For more information, see [Quotas](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/cloudfront-limits.html) (formerly known as limits) in the Amazon CloudFront Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyCertificates

- Kind: structure (error, client, HTTP 400)
- You cannot create anymore custom SSL/TLS certificates.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyCloudFrontOriginAccessIdentities

- Kind: structure (error, client, HTTP 400)
- Processing your request would cause you to exceed the maximum number of origin access identities allowed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyContinuousDeploymentPolicies

- Kind: structure (error, client, HTTP 400)
- You have reached the maximum number of continuous deployment policies for this Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyCookieNamesInWhiteList

- Kind: structure (error, client, HTTP 400)
- Your request contains more cookie names in the whitelist than are allowed per cache behavior.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyCookiesInCachePolicy

- Kind: structure (error, client, HTTP 400)
- The number of cookies in the cache policy exceeds the maximum. For more information, see [Quotas](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/cloudfront-limits.html) (formerly known as limits) in the Amazon CloudFront Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyCookiesInOriginRequestPolicy

- Kind: structure (error, client, HTTP 400)
- The number of cookies in the origin request policy exceeds the maximum. For more information, see [Quotas](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/cloudfront-limits.html) (formerly known as limits) in the Amazon CloudFront Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyCustomHeadersInResponseHeadersPolicy

- Kind: structure (error, client, HTTP 400)
- The number of custom headers in the response headers policy exceeds the maximum.<br>For more information, see [Quotas](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/cloudfront-limits.html) (formerly known as limits) in the Amazon CloudFront Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyDistributionCNAMEs

- Kind: structure (error, client, HTTP 400)
- Your request contains more CNAMEs than are allowed per distribution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyDistributions

- Kind: structure (error, client, HTTP 400)
- Processing your request would cause you to exceed the maximum number of distributions allowed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyDistributionsAssociatedToCachePolicy

- Kind: structure (error, client, HTTP 400)
- The maximum number of distributions have been associated with the specified cache policy. For more information, see [Quotas](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/cloudfront-limits.html) (formerly known as limits) in the Amazon CloudFront Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyDistributionsAssociatedToFieldLevelEncryptionConfig

- Kind: structure (error, client, HTTP 400)
- The maximum number of distributions have been associated with the specified configuration for field-level encryption.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyDistributionsAssociatedToKeyGroup

- Kind: structure (error, client, HTTP 400)
- The number of distributions that reference this key group is more than the maximum allowed. For more information, see [Quotas](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/cloudfront-limits.html) (formerly known as limits) in the Amazon CloudFront Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyDistributionsAssociatedToOriginAccessControl

- Kind: structure (error, client, HTTP 400)
- The maximum number of distributions have been associated with the specified origin access control.<br>For more information, see [Quotas](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/cloudfront-limits.html) (formerly known as limits) in the Amazon CloudFront Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyDistributionsAssociatedToOriginRequestPolicy

- Kind: structure (error, client, HTTP 400)
- The maximum number of distributions have been associated with the specified origin request policy. For more information, see [Quotas](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/cloudfront-limits.html) (formerly known as limits) in the Amazon CloudFront Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyDistributionsAssociatedToResponseHeadersPolicy

- Kind: structure (error, client, HTTP 400)
- The maximum number of distributions have been associated with the specified response headers policy.<br>For more information, see [Quotas](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/cloudfront-limits.html) (formerly known as limits) in the Amazon CloudFront Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyDistributionsWithFunctionAssociations

- Kind: structure (error, client, HTTP 400)
- You have reached the maximum number of distributions that are associated with a CloudFront function. For more information, see [Quotas](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/cloudfront-limits.html) (formerly known as limits) in the Amazon CloudFront Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyDistributionsWithLambdaAssociations

- Kind: structure (error, client, HTTP 400)
- Processing your request would cause the maximum number of distributions with Lambda@Edge function associations per owner to be exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyDistributionsWithSingleFunctionARN

- Kind: structure (error, client, HTTP 400)
- The maximum number of distributions have been associated with the specified Lambda@Edge function.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyFieldLevelEncryptionConfigs

- Kind: structure (error, client, HTTP 400)
- The maximum number of configurations for field-level encryption have been created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyFieldLevelEncryptionContentTypeProfiles

- Kind: structure (error, client, HTTP 400)
- The maximum number of content type profiles for field-level encryption have been created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyFieldLevelEncryptionEncryptionEntities

- Kind: structure (error, client, HTTP 400)
- The maximum number of encryption entities for field-level encryption have been created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyFieldLevelEncryptionFieldPatterns

- Kind: structure (error, client, HTTP 400)
- The maximum number of field patterns for field-level encryption have been created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyFieldLevelEncryptionProfiles

- Kind: structure (error, client, HTTP 400)
- The maximum number of profiles for field-level encryption have been created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyFieldLevelEncryptionQueryArgProfiles

- Kind: structure (error, client, HTTP 400)
- The maximum number of query arg profiles for field-level encryption have been created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyFunctionAssociations

- Kind: structure (error, client, HTTP 400)
- You have reached the maximum number of CloudFront function associations for this distribution. For more information, see [Quotas](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/cloudfront-limits.html) (formerly known as limits) in the Amazon CloudFront Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyFunctions

- Kind: structure (error, client, HTTP 400)
- You have reached the maximum number of CloudFront functions for this Amazon Web Services account. For more information, see [Quotas](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/cloudfront-limits.html) (formerly known as limits) in the Amazon CloudFront Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyHeadersInCachePolicy

- Kind: structure (error, client, HTTP 400)
- The number of headers in the cache policy exceeds the maximum. For more information, see [Quotas](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/cloudfront-limits.html) (formerly known as limits) in the Amazon CloudFront Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyHeadersInForwardedValues

- Kind: structure (error, client, HTTP 400)
- Your request contains too many headers in forwarded values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyHeadersInOriginRequestPolicy

- Kind: structure (error, client, HTTP 400)
- The number of headers in the origin request policy exceeds the maximum. For more information, see [Quotas](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/cloudfront-limits.html) (formerly known as limits) in the Amazon CloudFront Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyInvalidationsInProgress

- Kind: structure (error, client, HTTP 400)
- You have exceeded the maximum number of allowable InProgress invalidation batch requests, or invalidation objects.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyKeyGroups

- Kind: structure (error, client, HTTP 400)
- You have reached the maximum number of key groups for this Amazon Web Services account. For more information, see [Quotas](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/cloudfront-limits.html) (formerly known as limits) in the Amazon CloudFront Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyKeyGroupsAssociatedToDistribution

- Kind: structure (error, client, HTTP 400)
- The number of key groups referenced by this distribution is more than the maximum allowed. For more information, see [Quotas](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/cloudfront-limits.html) (formerly known as limits) in the Amazon CloudFront Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyLambdaFunctionAssociations

- Kind: structure (error, client, HTTP 400)
- Your request contains more Lambda@Edge function associations than are allowed per distribution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyOriginAccessControls

- Kind: structure (error, client, HTTP 400)
- The number of origin access controls in your Amazon Web Services account exceeds the maximum allowed.<br>For more information, see [Quotas](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/cloudfront-limits.html) (formerly known as limits) in the Amazon CloudFront Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyOriginCustomHeaders

- Kind: structure (error, client, HTTP 400)
- Your request contains too many origin custom headers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyOriginGroupsPerDistribution

- Kind: structure (error, client, HTTP 400)
- Processing your request would cause you to exceed the maximum number of origin groups allowed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyOriginRequestPolicies

- Kind: structure (error, client, HTTP 400)
- You have reached the maximum number of origin request policies for this Amazon Web Services account. For more information, see [Quotas](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/cloudfront-limits.html) (formerly known as limits) in the Amazon CloudFront Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyOrigins

- Kind: structure (error, client, HTTP 400)
- You cannot create more origins for the distribution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyPublicKeys

- Kind: structure (error, client, HTTP 400)
- The maximum number of public keys for field-level encryption have been created. To create a new public key, delete one of the existing keys.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyPublicKeysInKeyGroup

- Kind: structure (error, client, HTTP 400)
- The number of public keys in this key group is more than the maximum allowed. For more information, see [Quotas](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/cloudfront-limits.html) (formerly known as limits) in the Amazon CloudFront Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyQueryStringParameters

- Kind: structure (error, client, HTTP 400)
- Your request contains too many query string parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyQueryStringsInCachePolicy

- Kind: structure (error, client, HTTP 400)
- The number of query strings in the cache policy exceeds the maximum. For more information, see [Quotas](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/cloudfront-limits.html) (formerly known as limits) in the Amazon CloudFront Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyQueryStringsInOriginRequestPolicy

- Kind: structure (error, client, HTTP 400)
- The number of query strings in the origin request policy exceeds the maximum. For more information, see [Quotas](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/cloudfront-limits.html) (formerly known as limits) in the Amazon CloudFront Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyRealtimeLogConfigs

- Kind: structure (error, client, HTTP 400)
- You have reached the maximum number of real-time log configurations for this Amazon Web Services account. For more information, see [Quotas](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/cloudfront-limits.html) (formerly known as limits) in the Amazon CloudFront Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyRemoveHeadersInResponseHeadersPolicy

- Kind: structure (error, client, HTTP 400)
- The number of headers in `RemoveHeadersConfig` in the response headers policy exceeds the maximum.<br>For more information, see [Quotas](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/cloudfront-limits.html) (formerly known as limits) in the Amazon CloudFront Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyResponseHeadersPolicies

- Kind: structure (error, client, HTTP 400)
- You have reached the maximum number of response headers policies for this Amazon Web Services account.<br>For more information, see [Quotas](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/cloudfront-limits.html) (formerly known as limits) in the Amazon CloudFront Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyStreamingDistributionCNAMEs

- Kind: structure (error, client, HTTP 400)
- Your request contains more CNAMEs than are allowed per distribution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyStreamingDistributions

- Kind: structure (error, client, HTTP 400)
- Processing your request would cause you to exceed the maximum number of streaming distributions allowed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyTrustedSigners

- Kind: structure (error, client, HTTP 400)
- Your request contains more trusted signers than are allowed per distribution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TrafficConfig

- Kind: structure
- The traffic configuration of your continuous deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SingleWeightConfig` | [ContinuousDeploymentSingleWeightConfig](shapes-3.md#continuousdeploymentsingleweightconfig) | no |  | Contains the percentage of traffic to send to the staging distribution. |
| `SingleHeaderConfig` | [ContinuousDeploymentSingleHeaderConfig](shapes-1.md#continuousdeploymentsingleheaderconfig) | no |  | Determines which HTTP requests are sent to the staging distribution. |
| `Type` | [ContinuousDeploymentPolicyType](shapes-1.md#continuousdeploymentpolicytype) | yes |  | The type of traffic configuration. |

### TrustStore

- Kind: structure
- A trust store.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no |  | The trust store's ID. |
| `Arn` | string | no |  | The trust store's Amazon Resource Name (ARN). |
| `Name` | string | no |  | The trust store's name. |
| `Status` | [TrustStoreStatus](shapes-3.md#truststorestatus) | no |  | The trust store's status. |
| `NumberOfCaCertificates` | integer | no |  | The trust store's number of CA certificates. |
| `LastModifiedTime` | timestamp | no |  | The trust store's last modified time. |
| `Reason` | string | no |  | The trust store's reason. |
| `UseClientCertificateOCSPEndpoint` | boolean | no |  | A boolean. When true, performs real-time certificate revocation checks by querying the OCSP endpoint specified within the client certificate. |

### TrustStoreConfig

- Kind: structure
- A trust store configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrustStoreId` | string | yes |  | The trust store ID. |
| `AdvertiseTrustStoreCaNames` | boolean | no |  | The configuration to use to advertise trust store CA names. |
| `IgnoreCertificateExpiry` | boolean | no |  | The configuration to use to ignore certificate expiration. |

### TrustStoreStatus

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `active` |  |
| `failed` |  |

### TrustStoreSummary

- Kind: structure
- A trust store summary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | The trust store's ID. |
| `Arn` | string | yes |  | The trust store's Amazon Resource Name (ARN). |
| `Name` | string | yes |  | The trust store's name. |
| `Status` | [TrustStoreStatus](shapes-3.md#truststorestatus) | yes |  | The trust store's status. |
| `NumberOfCaCertificates` | integer | yes |  | The trust store's number of CA certificates. |
| `LastModifiedTime` | timestamp | yes |  | The trust store's last modified time. |
| `Reason` | string | no |  | The trust store's reason. |
| `ETag` | string | yes |  | The version identifier for the current version of the trust store. |

### TrustedKeyGroupDoesNotExist

- Kind: structure (error, client, HTTP 400)
- The specified key group does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TrustedKeyGroups

- Kind: structure
- A list of key groups whose public keys CloudFront can use to verify the signatures of signed URLs and signed cookies.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes |  | This field is `true` if any of the key groups in the list have public keys that CloudFront can use to verify the signatures of signed URLs and signed cookies. If not, this field is `false`. |
| `Quantity` | integer | yes |  | The number of key groups in the list. |
| `Items` | list<string> | no |  | A list of key groups identifiers. |

### TrustedSignerDoesNotExist

- Kind: structure (error, client, HTTP 400)
- One or more of your trusted signers don't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TrustedSigners

- Kind: structure
- A list of Amazon Web Services accounts whose public keys CloudFront can use to verify the signatures of signed URLs and signed cookies.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes |  | This field is `true` if any of the Amazon Web Services accounts in the list are configured as trusted signers. If not, this field is `false`. |
| `Quantity` | integer | yes |  | The number of Amazon Web Services accounts in the list. |
| `Items` | list<string> | no |  | A list of Amazon Web Services account identifiers. |

### UnsupportedOperation

- Kind: structure (error, client, HTTP 400)
- This operation is not supported in this Amazon Web Services Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ValidationTokenDetail

- Kind: structure
- Contains details about the validation token.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Domain` | string | yes |  | The domain name. |
| `RedirectTo` | string | no |  | The domain to redirect to. |
| `RedirectFrom` | string | no |  | The domain to redirect from. |

### ValidationTokenHost

- Kind: enum

| Value | Description |
|---|---|
| `cloudfront` |  |
| `self-hosted` |  |

### ViewerCertificate

- Kind: structure
- A complex type that determines the distribution's SSL/TLS configuration for communicating with viewers.<br>If the distribution doesn't use `Aliases` (also known as alternate domain names or CNAMEs)—that is, if the distribution uses the CloudFront domain name such as `d111111abcdef8.cloudfront.net`—set `CloudFrontDefaultCertificate` to `true` and leave all other fields empty.<br>If the distribution uses `Aliases` (alternate domain names or CNAMEs), use the fields in this type to specify the following settings:<br>- Which viewers the distribution accepts HTTPS connections from: only viewers that support [server name indication (SNI)](https://en.wikipedia.org/wiki/Server_Name_Indication) (recommended), or all viewers including those that don't support SNI.<br>- To accept HTTPS connections from only viewers that support SNI, set `SSLSupportMethod` to `sni-only`. This is recommended. Most browsers and clients support SNI.<br>- To accept HTTPS connections from all viewers, including those that don't support SNI, set `SSLSupportMethod` to `vip`. This is not recommended, and results in additional monthly charges from CloudFront.<br>- The minimum SSL/TLS protocol version that the distribution can use to communicate with viewers. To specify a minimum version, choose a value for `MinimumProtocolVersion`. For more information, see [Security Policy](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/distribution-web-values-specify.html#DownloadDistValues-security-policy) in the Amazon CloudFront Developer Guide.<br>- The location of the SSL/TLS certificate, [Certificate Manager (ACM)](https://docs.aws.amazon.com/acm/latest/userguide/acm-overview.html) (recommended) or [Identity and Access Management (IAM)](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_server-certs.html). You specify the location by setting a value in one of the following fields (not both):<br>- `ACMCertificateArn`<br>- `IAMCertificateId`<br>All distributions support HTTPS connections from viewers. To require viewers to use HTTPS only, or to redirect them from HTTP to HTTPS, use `ViewerProtocolPolicy` in the `CacheBehavior` or `DefaultCacheBehavior`. To specify how CloudFront should use SSL/TLS to communicate with your custom origin, use `CustomOriginConfig`.<br>For more information, see [Using HTTPS with CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/using-https.html) and [Using Alternate Domain Names and HTTPS](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/using-https-alternate-domain-names.html) in the Amazon CloudFront Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudFrontDefaultCertificate` | boolean | no |  | If the distribution uses the CloudFront domain name such as `d111111abcdef8.cloudfront.net`, set this field to `true`.<br>If the distribution uses `Aliases` (alternate domain names or CNAMEs), set this field to `false` and specify values for the following fields:<br>- `ACMCertificateArn` or `IAMCertificateId` (specify a value for one, not both)<br>- `MinimumProtocolVersion`<br>- `SSLSupportMethod` |
| `IAMCertificateId` | string | no | length ..32 | Note:<br>This field only supports standard distributions. You can't specify this field for multi-tenant distributions. For more information, see [Unsupported features for SaaS Manager for Amazon CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/distribution-config-options.html#unsupported-saas) in the Amazon CloudFront Developer Guide.<br>If the distribution uses `Aliases` (alternate domain names or CNAMEs) and the SSL/TLS certificate is stored in [Identity and Access Management (IAM)](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_server-certs.html), provide the ID of the IAM certificate.<br>If you specify an IAM certificate ID, you must also specify values for `MinimumProtocolVersion` and `SSLSupportMethod`. |
| `ACMCertificateArn` | string | no |  | If the distribution uses `Aliases` (alternate domain names or CNAMEs) and the SSL/TLS certificate is stored in [Certificate Manager (ACM)](https://docs.aws.amazon.com/acm/latest/userguide/acm-overview.html), provide the Amazon Resource Name (ARN) of the ACM certificate. CloudFront only supports ACM certificates in the US East (N. Virginia) Region (`us-east-1`).<br>If you specify an ACM certificate ARN, you must also specify values for `MinimumProtocolVersion` and `SSLSupportMethod`. |
| `SSLSupportMethod` | [SSLSupportMethod](shapes-3.md#sslsupportmethod) | no |  | If the distribution uses `Aliases` (alternate domain names or CNAMEs), specify which viewers the distribution accepts HTTPS connections from.<br>- `sni-only` – The distribution accepts HTTPS connections from only viewers that support [server name indication (SNI)](https://en.wikipedia.org/wiki/Server_Name_Indication). This is recommended. Most browsers and clients support SNI.<br>- `vip` – The distribution accepts HTTPS connections from all viewers including those that don't support SNI. This is not recommended, and results in additional monthly charges from CloudFront.<br>- `static-ip` - Do not specify this value unless your distribution has been enabled for this feature by the CloudFront team. If you have a use case that requires static IP addresses for a distribution, contact CloudFront through the [Amazon Web Services Support Center](https://console.aws.amazon.com/support/home).<br>If the distribution uses the CloudFront domain name such as `d111111abcdef8.cloudfront.net`, don't set a value for this field. |
| `MinimumProtocolVersion` | [MinimumProtocolVersion](shapes-2.md#minimumprotocolversion) | no |  | If the distribution uses `Aliases` (alternate domain names or CNAMEs), specify the security policy that you want CloudFront to use for HTTPS connections with viewers. The security policy determines two settings:<br>- The minimum SSL/TLS protocol that CloudFront can use to communicate with viewers.<br>- The ciphers that CloudFront can use to encrypt the content that it returns to viewers.<br>For more information, see [Security Policy](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/distribution-web-values-specify.html#DownloadDistValues-security-policy) and [Supported Protocols and Ciphers Between Viewers and CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/secure-connections-supported-viewer-protocols-ciphers.html#secure-connections-supported-ciphers) in the Amazon CloudFront Developer Guide.<br>Note:<br>On the CloudFront console, this setting is called Security Policy.<br>When you're using SNI only (you set `SSLSupportMethod` to `sni-only`), you must specify `TLSv1` or higher.<br>If the distribution uses the CloudFront domain name such as `d111111abcdef8.cloudfront.net` (you set `CloudFrontDefaultCertificate` to `true`), CloudFront automatically sets the security policy to `TLSv1` regardless of the value that you set here. |
| `Certificate` | string | no | deprecated | This field is deprecated. Use one of the following fields instead:<br>- `ACMCertificateArn`<br>- `IAMCertificateId`<br>- `CloudFrontDefaultCertificate` |
| `CertificateSource` | [CertificateSource](shapes-1.md#certificatesource) | no | deprecated | This field is deprecated. Use one of the following fields instead:<br>- `ACMCertificateArn`<br>- `IAMCertificateId`<br>- `CloudFrontDefaultCertificate` |

### ViewerFallback

- Kind: structure
- The distribution whose certificate CloudFront uses for viewer requests that arrive on the connection group's Anycast static IPs without Server Name Indication (SNI). You can specify one distribution per Anycast static IP list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DistributionId` | string | no |  | The ID of the distribution whose certificate CloudFront uses to establish TLS connections for viewer requests that don't include SNI. |

### ViewerMtlsConfig

- Kind: structure
- A viewer mTLS configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Mode` | [ViewerMtlsMode](shapes-3.md#viewermtlsmode) | no | model default `"required"` | The viewer mTLS mode. |
| `TrustStoreConfig` | [TrustStoreConfig](shapes-3.md#truststoreconfig) | no |  | The trust store configuration associated with the viewer mTLS configuration. |

### ViewerMtlsMode

- Kind: enum

| Value | Description |
|---|---|
| `required` |  |
| `optional` |  |
| `passthrough` |  |

### ViewerProtocolPolicy

- Kind: enum

| Value | Description |
|---|---|
| `allow-all` |  |
| `https-only` |  |
| `redirect-to-https` |  |

### VpcIpAddressType

- Kind: enum
- IP address type supported for VPC Origins. IPv6-only is not supported for VPC Origins.

| Value | Description |
|---|---|
| `ipv4` |  |
| `dualstack` |  |

### VpcOrigin

- Kind: structure
- An Amazon CloudFront VPC origin.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | The VPC origin ID. |
| `Arn` | string | yes |  | The VPC origin ARN. |
| `AccountId` | string | no |  | The account ID of the Amazon Web Services account that owns the VPC origin. |
| `Status` | string | yes |  | The VPC origin status. |
| `CreatedTime` | timestamp | yes |  | The VPC origin created time. |
| `LastModifiedTime` | timestamp | yes |  | The VPC origin last modified time. |
| `VpcOriginEndpointConfig` | [VpcOriginEndpointConfig](shapes-3.md#vpcoriginendpointconfig) | yes |  | The VPC origin endpoint configuration. |

### VpcOriginConfig

- Kind: structure
- An Amazon CloudFront VPC origin configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcOriginId` | string | yes |  | The VPC origin ID. |
| `OwnerAccountId` | string | no |  | The account ID of the Amazon Web Services account that owns the VPC origin. |
| `OriginReadTimeout` | integer | no |  | Specifies how long, in seconds, CloudFront waits for a response from the origin. This is also known as the origin response timeout. The minimum timeout is 1 second, the maximum is 120 seconds, and the default (if you don't specify otherwise) is 30 seconds.<br>For more information, see [Response timeout](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/DownloadDistValuesOrigin.html#DownloadDistValuesOriginResponseTimeout) in the Amazon CloudFront Developer Guide. |
| `OriginKeepaliveTimeout` | integer | no |  | Specifies how long, in seconds, CloudFront persists its connection to the origin. The minimum timeout is 1 second, the maximum is 300 seconds, and the default (if you don't specify otherwise) is 5 seconds.<br>For more information, see [Keep-alive timeout (custom origins only)](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/DownloadDistValuesOrigin.html#DownloadDistValuesOriginKeepaliveTimeout) in the Amazon CloudFront Developer Guide. |
| `OriginHttpVersion` | [OriginHttpVersion](shapes-2.md#originhttpversion) | no |  | The HTTP version that CloudFront uses for connections to your VPC origin. Valid values are `http1.1` and `http2`. With `http2`, CloudFront negotiates HTTP/2 with the origin and falls back to HTTP/1.1 if the origin doesn't support HTTP/2. CloudFront uses HTTP/2 only over TLS 1.2 or later. If you don't specify a value, CloudFront uses HTTP/1.1. |

### VpcOriginEndpointConfig

- Kind: structure
- An Amazon CloudFront VPC origin endpoint configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | The name of the CloudFront VPC origin endpoint configuration. |
| `Arn` | string | yes |  | The ARN of the CloudFront VPC origin endpoint configuration. |
| `HTTPPort` | integer | yes |  | The HTTP port for the CloudFront VPC origin endpoint configuration. The default value is `80`. |
| `HTTPSPort` | integer | yes |  | The HTTPS port of the CloudFront VPC origin endpoint configuration. The default value is `443`. |
| `OriginProtocolPolicy` | [OriginProtocolPolicy](shapes-2.md#originprotocolpolicy) | yes |  | The origin protocol policy for the CloudFront VPC origin endpoint configuration. |
| `OriginSslProtocols` | [OriginSslProtocols](shapes-3.md#originsslprotocols) | no |  |  |
| `IpAddressType` | [VpcIpAddressType](shapes-3.md#vpcipaddresstype) | no |  | The IP address type of the CloudFront VPC origin endpoint configuration. Valid values are `ipv4` and `dualstack`. IPv6-only is not supported for VPC origins. |

### VpcOriginSummary

- Kind: structure
- A summary of the CloudFront VPC origin.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | The VPC origin summary ID. |
| `Name` | string | yes |  | The VPC origin summary name. |
| `Status` | string | yes |  | The VPC origin summary status. |
| `CreatedTime` | timestamp | yes |  | The VPC origin summary created time. |
| `LastModifiedTime` | timestamp | yes |  | The VPC origin summary last modified time. |
| `Arn` | string | yes |  | The VPC origin summary ARN. |
| `AccountId` | string | no |  | The account ID of the Amazon Web Services account that owns the VPC origin. |
| `OriginEndpointArn` | string | yes |  | The VPC origin summary origin endpoint ARN. |
| `IpAddressType` | [VpcIpAddressType](shapes-3.md#vpcipaddresstype) | no |  | The IP address type of the CloudFront VPC origin. Valid values are `ipv4` and `dualstack`. IPv6-only is not supported for VPC origins. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cloudfront/service/2020-05-31/cloudfront-2020-05-31.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Deprecated: members of the data type `CacheBehavior`: `ForwardedValues` is marked deprecated in the Smithy model (`smithy.api#deprecated`, no message); `MinTTL` is marked deprecated in the Smithy model (`smithy.api#deprecated`, no message); `DefaultTTL` is marked deprecated in the Smithy model (`smithy.api#deprecated`, no message); `MaxTTL` is marked deprecated in the Smithy model (`smithy.api#deprecated`, no message).
- Deprecated: members of the data type `DefaultCacheBehavior`: `ForwardedValues` is marked deprecated in the Smithy model (`smithy.api#deprecated`, no message); `MinTTL` is marked deprecated in the Smithy model (`smithy.api#deprecated`, no message); `DefaultTTL` is marked deprecated in the Smithy model (`smithy.api#deprecated`, no message); `MaxTTL` is marked deprecated in the Smithy model (`smithy.api#deprecated`, no message).
- Deprecated: members of the data type `ViewerCertificate`: `Certificate` is marked deprecated in the Smithy model (`smithy.api#deprecated`, no message); `CertificateSource` is marked deprecated in the Smithy model (`smithy.api#deprecated`, no message).

## Related

- [README](README.md)
