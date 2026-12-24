---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cloudfront/service/2020-05-31/cloudfront-2020-05-31.json
---

# Amazon CloudFront data types (cloudfront) (part 1/4)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `cloudfront`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cloudfront/service/2020-05-31/cloudfront-2020-05-31.json#L11410-L11420 (shape `Format`, lines 11410-11420 of the model file, verbatim):

```json
    "com.amazonaws.cloudfront#Format": {
      "type": "enum",
      "members": {
        "URLEncoded": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "URLEncoded"
          }
        }
      }
    },
```

## Options / Props

### AccessDenied

- Kind: structure (error, client, HTTP 403)
- Access denied.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ActiveTrustedKeyGroups

- Kind: structure
- A list of key groups, and the public keys in each key group, that CloudFront can use to verify the signatures of signed URLs and signed cookies.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes |  | This field is `true` if any of the key groups have public keys that CloudFront can use to verify the signatures of signed URLs and signed cookies. If not, this field is `false`. |
| `Quantity` | integer | yes |  | The number of key groups in the list. |
| `Items` | list<[KGKeyPairIds](shapes-1.md#kgkeypairids)> | no |  | A list of key groups, including the identifiers of the public keys in each key group that CloudFront can use to verify the signatures of signed URLs and signed cookies. |

### AliasICPRecordal

- Kind: structure
- Amazon Web Services services in China customers must file for an Internet Content Provider (ICP) recordal if they want to serve content publicly on an alternate domain name, also known as a CNAME, that they've added to CloudFront. AliasICPRecordal provides the ICP recordal status for CNAMEs associated with distributions. The status is returned in the CloudFront response; you can't configure it yourself.<br>For more information about ICP recordals, see [Signup, Accounts, and Credentials](https://docs.amazonaws.cn/en_us/aws/latest/userguide/accounts-and-credentials.html) in Getting Started with Amazon Web Services services in China.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CNAME` | string | no |  | A domain name associated with a distribution. |
| `ICPRecordalStatus` | [ICPRecordalStatus](shapes-1.md#icprecordalstatus) | no |  | The Internet Content Provider (ICP) recordal status for a CNAME. The ICPRecordalStatus is set to APPROVED for all CNAMEs (aliases) in Amazon Web Services Regions outside of China.<br>The status values returned are the following:<br>- APPROVED indicates that the associated CNAME has a valid ICP recordal number. Multiple CNAMEs can be associated with a distribution, and CNAMEs can correspond to different ICP recordals. To be marked as APPROVED, that is, valid to use with the China Regions, a CNAME must have one ICP recordal number associated with it.<br>- SUSPENDED indicates that the associated CNAME does not have a valid ICP recordal number.<br>- PENDING indicates that CloudFront can't determine the ICP recordal status of the CNAME associated with the distribution because there was an error in trying to determine the status. You can try again to see if the error is resolved in which case CloudFront returns an APPROVED or SUSPENDED status. |

### Aliases

- Kind: structure
- A complex type that contains information about CNAMEs (alternate domain names), if any, for this distribution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Quantity` | integer | yes |  | The number of CNAME aliases, if any, that you want to associate with this distribution. |
| `Items` | list<string> | no |  | A complex type that contains the CNAME aliases, if any, that you want to associate with this distribution. |

### AnycastIpList

- Kind: structure
- An Anycast static IP list. For more information, see [Request Anycast static IPs to use for allowlisting](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/request-static-ips.html) in the Amazon CloudFront Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | The ID of the Anycast static IP list. |
| `Name` | string | yes | length 1..64; pattern `^[a-zA-Z0-9-_]{1,64}$` | The name of the Anycast static IP list. |
| `Status` | string | yes |  | The status of the Anycast static IP list. Valid values: `Deployed`, `Deploying`, or `Failed`. |
| `Arn` | string | yes |  | The Amazon Resource Name (ARN) of the Anycast static IP list. |
| `IpAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | no |  | The IP address type for the Anycast static IP list. |
| `IpamConfig` | [IpamConfig](shapes-1.md#ipamconfig) | no |  | The IPAM configuration for the Anycast static IP list, that contains the quantity and list of IPAM CIDR configurations. |
| `AnycastIps` | list<string> | yes |  | The static IP addresses that are allocated to the Anycast static IP list. |
| `IpCount` | integer | yes |  | The number of IP addresses in the Anycast static IP list. |
| `LastModifiedTime` | timestamp | yes |  | The last time the Anycast static IP list was modified. |

### AnycastIpListCollection

- Kind: structure
- The Anycast static IP list collection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Items` | list<[AnycastIpListSummary](shapes-1.md#anycastiplistsummary)> | no |  | Items in the Anycast static IP list collection. Each item is of the AnycastIpListSummary structure type. |
| `Marker` | string | yes |  | Use this field when paginating results to indicate where to begin in your list. The response includes items in the list that occur after the marker. To get the next page of the list, set this field's value to the value of `NextMarker` from the current page's response. |
| `NextMarker` | string | no |  | Indicates the next page of the Anycast static IP list collection. To get the next page of the list, use this value in the `Marker` field of your request. |
| `MaxItems` | integer | yes |  | The maximum number of Anycast static IP list collections that you want returned in the response. |
| `IsTruncated` | boolean | yes |  | If there are more items in the list collection than are in this response, this value is `true`. |
| `Quantity` | integer | yes |  | The quantity of Anycast static IP lists in the collection. |

### AnycastIpListSummary

- Kind: structure
- An abbreviated version of the AnycastIpList structure. Omits the allocated static IP addresses (AnycastIpList$AnycastIps).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | The ID of the Anycast static IP list. |
| `Name` | string | yes | length 1..64; pattern `^[a-zA-Z0-9-_]{1,64}$` | The name of the Anycast static IP list. |
| `Status` | string | yes |  | The deployment status of the Anycast static IP list. Valid values: Deployed, Deploying, or Failed. |
| `Arn` | string | yes |  | The Amazon Resource Name (ARN) of the Anycast static IP list. |
| `IpCount` | integer | yes |  | The number of IP addresses in the Anycast static IP list. |
| `LastModifiedTime` | timestamp | yes |  | The last time the Anycast static IP list was modified. |
| `IpAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | no |  | The IP address type for the Anycast static IP list. |
| `ETag` | string | no |  | The current version (ETag value) of the Anycast static IP list. |
| `IpamConfig` | [IpamConfig](shapes-1.md#ipamconfig) | no |  | The IPAM configuration for the Anycast static IP list, that contains the quantity and list of IPAM CIDR configurations. |

### BatchTooLarge

- Kind: structure (error, client, HTTP 413)
- Invalidation batch specified is too large.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### CNAMEAlreadyExists

- Kind: structure (error, client, HTTP 409)
- The CNAME specified is already defined for CloudFront.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### CaCertificatesBundleS3Location

- Kind: structure
- The CA certificates bundle location in Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bucket` | string | yes |  | The S3 bucket. |
| `Key` | string | yes |  | The location's key. |
| `Region` | string | yes | length 1..32; pattern `^([a-z]+-){2,3}\d+$` | The location's Region. |
| `Version` | string | no |  | The location's version. |

### CaCertificatesBundleSource

- Kind: union
- A CA certificates bundle source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CaCertificatesBundleS3Location` | [CaCertificatesBundleS3Location](shapes-1.md#cacertificatesbundles3location) | no |  | The CA certificates bundle location in Amazon S3. |

### CachePolicyAlreadyExists

- Kind: structure (error, client, HTTP 409)
- A cache policy with this name already exists. You must provide a unique name. To modify an existing cache policy, use `UpdateCachePolicy`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### CachePolicyCookieBehavior

- Kind: enum

| Value | Description |
|---|---|
| `none` |  |
| `whitelist` |  |
| `allExcept` |  |
| `all` |  |

### CachePolicyCookiesConfig

- Kind: structure
- An object that determines whether any cookies in viewer requests (and if so, which cookies) are included in the cache key and in requests that CloudFront sends to the origin.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CookieBehavior` | [CachePolicyCookieBehavior](shapes-1.md#cachepolicycookiebehavior) | yes |  | Determines whether any cookies in viewer requests are included in the cache key and in requests that CloudFront sends to the origin. Valid values are:<br>- `none` – No cookies in viewer requests are included in the cache key or in requests that CloudFront sends to the origin. Even when this field is set to `none`, any cookies that are listed in an `OriginRequestPolicy` are included in origin requests.<br>- `whitelist` – Only the cookies in viewer requests that are listed in the `CookieNames` type are included in the cache key and in requests that CloudFront sends to the origin.<br>- `allExcept` – All cookies in viewer requests are included in the cache key and in requests that CloudFront sends to the origin, except for those that are listed in the `CookieNames` type, which are not included.<br>- `all` – All cookies in viewer requests are included in the cache key and in requests that CloudFront sends to the origin. |
| `Cookies` | [CookieNames](shapes-1.md#cookienames) | no |  |  |

### CachePolicyHeaderBehavior

- Kind: enum

| Value | Description |
|---|---|
| `none` |  |
| `whitelist` |  |

### CachePolicyHeadersConfig

- Kind: structure
- An object that determines whether any HTTP headers (and if so, which headers) are included in the cache key and in requests that CloudFront sends to the origin.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HeaderBehavior` | [CachePolicyHeaderBehavior](shapes-1.md#cachepolicyheaderbehavior) | yes |  | Determines whether any HTTP headers are included in the cache key and in requests that CloudFront sends to the origin. Valid values are:<br>- `none` – No HTTP headers are included in the cache key or in requests that CloudFront sends to the origin. Even when this field is set to `none`, any headers that are listed in an `OriginRequestPolicy` are included in origin requests.<br>- `whitelist` – Only the HTTP headers that are listed in the `Headers` type are included in the cache key and in requests that CloudFront sends to the origin. |
| `Headers` | [Headers](shapes-1.md#headers) | no |  |  |

### CachePolicyInUse

- Kind: structure (error, client, HTTP 409)
- Cannot delete the cache policy because it is attached to one or more cache behaviors.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### CachePolicyQueryStringBehavior

- Kind: enum

| Value | Description |
|---|---|
| `none` |  |
| `whitelist` |  |
| `allExcept` |  |
| `all` |  |

### CachePolicyType

- Kind: enum

| Value | Description |
|---|---|
| `managed` |  |
| `custom` |  |

### CacheTagConfig

- Kind: structure
- A complex type that specifies the HTTP header name from which CloudFront extracts cache tags from origin responses. When you add `CacheTagConfig` to a distribution, CloudFront reads the specified header from origin responses, parses the comma-separated tag values, and stores them with the cached object. You can then invalidate cached objects by tag using the `CreateInvalidation` API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HeaderName` | string | yes |  | The name of the HTTP header that your origin includes in responses. CloudFront uses this header to extract cache tags. The header value must contain comma-separated tag values (for example, `product:electronics, category:tv, brand:example`). |

### CannotChangeImmutablePublicKeyFields

- Kind: structure (error, client, HTTP 400)
- You can't change the value of a public key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### CannotDeleteEntityWhileInUse

- Kind: structure (error, client, HTTP 409)
- The entity cannot be deleted while it is in use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### CannotUpdateEntityWhileInUse

- Kind: structure (error, client, HTTP 409)
- The entity cannot be updated while it is in use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Certificate

- Kind: structure
- The Certificate Manager (ACM) certificate associated with your distribution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes |  | The Amazon Resource Name (ARN) of the ACM certificate. |

### CertificateSource

- Kind: enum

| Value | Description |
|---|---|
| `cloudfront` |  |
| `iam` |  |
| `acm` |  |

### CertificateTransparencyLoggingPreference

- Kind: enum

| Value | Description |
|---|---|
| `enabled` |  |
| `disabled` |  |

### CloudFrontOriginAccessIdentity

- Kind: structure
- CloudFront origin access identity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | The ID for the origin access identity, for example, `E74FTE3AJFJ256A`. |
| `S3CanonicalUserId` | string | yes |  | The Amazon S3 canonical user ID for the origin access identity, used when giving the origin access identity read permission to an object in Amazon S3. |
| `CloudFrontOriginAccessIdentityConfig` | [CloudFrontOriginAccessIdentityConfig](shapes-1.md#cloudfrontoriginaccessidentityconfig) | no |  | The current configuration information for the identity. |

### CloudFrontOriginAccessIdentityAlreadyExists

- Kind: structure (error, client, HTTP 409)
- If the `CallerReference` is a value you already sent in a previous request to create an identity but the content of the `CloudFrontOriginAccessIdentityConfig` is different from the original request, CloudFront returns a `CloudFrontOriginAccessIdentityAlreadyExists` error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### CloudFrontOriginAccessIdentityConfig

- Kind: structure
- Origin access identity configuration. Send a `GET` request to the `/CloudFront API version/CloudFront/identity ID/config` resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CallerReference` | string | yes |  | A unique value (for example, a date-time stamp) that ensures that the request can't be replayed.<br>If the value of `CallerReference` is new (regardless of the content of the `CloudFrontOriginAccessIdentityConfig` object), a new origin access identity is created.<br>If the `CallerReference` is a value already sent in a previous identity request, and the content of the `CloudFrontOriginAccessIdentityConfig` is identical to the original request (ignoring white space), the response includes the same information returned to the original request.<br>If the `CallerReference` is a value you already sent in a previous request to create an identity, but the content of the `CloudFrontOriginAccessIdentityConfig` is different from the original request, CloudFront returns a `CloudFrontOriginAccessIdentityAlreadyExists` error. |
| `Comment` | string | yes |  | A comment to describe the origin access identity. The comment cannot be longer than 128 characters. |

### CloudFrontOriginAccessIdentityInUse

- Kind: structure (error, client, HTTP 409)
- The Origin Access Identity specified is already in use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### CloudFrontOriginAccessIdentityList

- Kind: structure
- Lists the origin access identities for CloudFront.Send a `GET` request to the `/CloudFront API version/origin-access-identity/cloudfront` resource. The response includes a `CloudFrontOriginAccessIdentityList` element with zero or more `CloudFrontOriginAccessIdentitySummary` child elements. By default, your entire list of origin access identities is returned in one single page. If the list is long, you can paginate it using the `MaxItems` and `Marker` parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Marker` | string | yes |  | Use this when paginating results to indicate where to begin in your list of origin access identities. The results include identities in the list that occur after the marker. To get the next page of results, set the `Marker` to the value of the `NextMarker` from the current page's response (which is also the ID of the last identity on that page). |
| `NextMarker` | string | no |  | If `IsTruncated` is `true`, this element is present and contains the value you can use for the `Marker` request parameter to continue listing your origin access identities where they left off. |
| `MaxItems` | integer | yes |  | The maximum number of origin access identities you want in the response body. |
| `IsTruncated` | boolean | yes |  | A flag that indicates whether more origin access identities remain to be listed. If your results were truncated, you can make a follow-up pagination request using the `Marker` request parameter to retrieve more items in the list. |
| `Quantity` | integer | yes |  | The number of CloudFront origin access identities that were created by the current Amazon Web Services account. |
| `Items` | list<[CloudFrontOriginAccessIdentitySummary](shapes-1.md#cloudfrontoriginaccessidentitysummary)> | no |  | A complex type that contains one `CloudFrontOriginAccessIdentitySummary` element for each origin access identity that was created by the current Amazon Web Services account. |

### CloudFrontOriginAccessIdentitySummary

- Kind: structure
- Summary of the information about a CloudFront origin access identity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | The ID for the origin access identity. For example: `E74FTE3AJFJ256A`. |
| `S3CanonicalUserId` | string | yes |  | The Amazon S3 canonical user ID for the origin access identity, which you use when giving the origin access identity read permission to an object in Amazon S3. |
| `Comment` | string | yes |  | The comment for this origin access identity, as originally specified when created. |

### ConflictingAlias

- Kind: structure
- An alias (also called a CNAME) and the CloudFront standard distribution and Amazon Web Services account ID that it's associated with. The standard distribution and account IDs are partially hidden, which allows you to identify the standard distributions and accounts that you own, and helps to protect the information of ones that you don't own.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Alias` | string | no |  | An alias (also called a CNAME). |
| `DistributionId` | string | no |  | The (partially hidden) ID of the CloudFront standard distribution associated with the alias. |
| `AccountId` | string | no |  | The (partially hidden) ID of the Amazon Web Services account that owns the standard distribution that's associated with the alias. |

### ConflictingAliasesList

- Kind: structure
- A list of aliases (also called CNAMEs) and the CloudFront standard distributions and Amazon Web Services accounts that they are associated with. In the list, the standard distribution and account IDs are partially hidden, which allows you to identify the standard distributions and accounts that you own, but helps to protect the information of ones that you don't own.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextMarker` | string | no |  | If there are more items in the list than are in this response, this element is present. It contains the value that you should use in the `Marker` field of a subsequent request to continue listing conflicting aliases where you left off. |
| `MaxItems` | integer | no |  | The maximum number of conflicting aliases requested. |
| `Quantity` | integer | no |  | The number of conflicting aliases returned in the response. |
| `Items` | list<[ConflictingAlias](shapes-1.md#conflictingalias)> | no |  | Contains the conflicting aliases in the list. |

### ConnectionFunctionAssociation

- Kind: structure
- A connection function association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..64 | The association's ID. |

### ConnectionGroupAssociationFilter

- Kind: structure
- Contains information about what CloudFront resources your connection groups are associated with.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AnycastIpListId` | string | no |  | The ID of the Anycast static IP list. |

### ConnectionMode

- Kind: enum

| Value | Description |
|---|---|
| `direct` |  |
| `tenant-only` |  |

### ContentTypeProfile

- Kind: structure
- A field-level encryption content type profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Format` | [Format](shapes-1.md#format) | yes |  | The format for a field-level encryption content type-profile mapping. |
| `ProfileId` | string | no |  | The profile ID for a field-level encryption content type-profile mapping. |
| `ContentType` | string | yes |  | The content type for a field-level encryption content type-profile mapping. |

### ContentTypeProfileConfig

- Kind: structure
- The configuration for a field-level encryption content type-profile mapping.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ForwardWhenContentTypeIsUnknown` | boolean | yes |  | The setting in a field-level encryption content type-profile mapping that specifies what to do when an unknown content type is provided for the profile. If true, content is forwarded without being encrypted when the content type is unknown. If false (the default), an error is returned when the content type is unknown. |
| `ContentTypeProfiles` | [ContentTypeProfiles](shapes-1.md#contenttypeprofiles) | no |  | The configuration for a field-level encryption content type-profile. |

### ContentTypeProfiles

- Kind: structure
- Field-level encryption content type-profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Quantity` | integer | yes |  | The number of field-level encryption content type-profile mappings. |
| `Items` | list<[ContentTypeProfile](shapes-1.md#contenttypeprofile)> | no |  | Items in a field-level encryption content type-profile mapping. |

### ContinuousDeploymentPolicyAlreadyExists

- Kind: structure (error, client, HTTP 409)
- A continuous deployment policy with this configuration already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ContinuousDeploymentPolicyInUse

- Kind: structure (error, client, HTTP 409)
- You cannot delete a continuous deployment policy that is associated with a primary distribution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ContinuousDeploymentPolicyType

- Kind: enum

| Value | Description |
|---|---|
| `SingleWeight` |  |
| `SingleHeader` |  |

### ContinuousDeploymentSingleHeaderConfig

- Kind: structure
- This configuration determines which HTTP requests are sent to the staging distribution. If the HTTP request contains a header and value that matches what you specify here, the request is sent to the staging distribution. Otherwise the request is sent to the primary distribution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Header` | string | yes |  | The request header name that you want CloudFront to send to your staging distribution. The header must contain the prefix `aws-cf-cd-`. |
| `Value` | string | yes |  | The request header value. |

### CookieNames

- Kind: structure
- Contains a list of cookie names.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Quantity` | integer | yes |  | The number of cookie names in the `Items` list. |
| `Items` | list<string> | no |  | A list of cookie names. |

### CookiePreference

- Kind: structure
- This field is deprecated. We recommend that you use a cache policy or an origin request policy instead of this field.<br>If you want to include cookies in the cache key, use `CookiesConfig` in a cache policy. See `CachePolicy`.<br>If you want to send cookies to the origin but not include them in the cache key, use `CookiesConfig` in an origin request policy. See `OriginRequestPolicy`.<br>A complex type that specifies whether you want CloudFront to forward cookies to the origin and, if so, which ones. For more information about forwarding cookies to the origin, see [Caching Content Based on Cookies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Cookies.html) in the Amazon CloudFront Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Forward` | [ItemSelection](shapes-1.md#itemselection) | yes |  | This field is deprecated. We recommend that you use a cache policy or an origin request policy instead of this field.<br>If you want to include cookies in the cache key, use a cache policy. For more information, see [Creating cache policies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/controlling-the-cache-key.html#cache-key-create-cache-policy) in the Amazon CloudFront Developer Guide.<br>If you want to send cookies to the origin but not include them in the cache key, use origin request policy. For more information, see [Creating origin request policies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/controlling-origin-requests.html#origin-request-create-origin-request-policy) in the Amazon CloudFront Developer Guide.<br>Specifies which cookies to forward to the origin for this cache behavior: all, none, or the list of cookies specified in the `WhitelistedNames` complex type.<br>Amazon S3 doesn't process cookies. When the cache behavior is forwarding requests to an Amazon S3 origin, specify none for the `Forward` element. |
| `WhitelistedNames` | [CookieNames](shapes-1.md#cookienames) | no |  | This field is deprecated. We recommend that you use a cache policy or an origin request policy instead of this field.<br>If you want to include cookies in the cache key, use a cache policy. For more information, see [Creating cache policies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/controlling-the-cache-key.html#cache-key-create-cache-policy) in the Amazon CloudFront Developer Guide.<br>If you want to send cookies to the origin but not include them in the cache key, use an origin request policy. For more information, see [Creating origin request policies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/controlling-origin-requests.html#origin-request-create-origin-request-policy) in the Amazon CloudFront Developer Guide.<br>Required if you specify `whitelist` for the value of `Forward`. A complex type that specifies how many different cookies you want CloudFront to forward to the origin for this cache behavior and, if you want to forward selected cookies, the names of those cookies.<br>If you specify `all` or `none` for the value of `Forward`, omit `WhitelistedNames`. If you change the value of `Forward` from `whitelist` to `all` or `none` and you don't delete the `WhitelistedNames` element and its child elements, CloudFront deletes them automatically.<br>For the current limit on the number of cookie names that you can whitelist for each cache behavior, see [CloudFront Limits](https://docs.aws.amazon.com/general/latest/gr/xrefaws_service_limits.html#limits_cloudfront) in the Amazon Web Services General Reference. |

### CustomErrorResponse

- Kind: structure
- A complex type that controls:<br>- Whether CloudFront replaces HTTP status codes in the 4xx and 5xx range with custom error messages before returning the response to the viewer.<br>- How long CloudFront caches HTTP status codes in the 4xx and 5xx range.<br>For more information about custom error pages, see [Customizing Error Responses](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/custom-error-pages.html) in the Amazon CloudFront Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | integer | yes |  | The HTTP status code for which you want to specify a custom error page and/or a caching duration. |
| `ResponsePagePath` | string | no |  | The path to the custom error page that you want CloudFront to return to a viewer when your origin returns the HTTP status code specified by `ErrorCode`, for example, `/4xx-errors/403-forbidden.html`. If you want to store your objects and your custom error pages in different locations, your distribution must include a cache behavior for which the following is true:<br>- The value of `PathPattern` matches the path to your custom error messages. For example, suppose you saved custom error pages for 4xx errors in an Amazon S3 bucket in a directory named `/4xx-errors`. Your distribution must include a cache behavior for which the path pattern routes requests for your custom error pages to that location, for example, `/4xx-errors/*`.<br>- The value of `TargetOriginId` specifies the value of the `ID` element for the origin that contains your custom error pages.<br>If you specify a value for `ResponsePagePath`, you must also specify a value for `ResponseCode`.<br>We recommend that you store custom error pages in an Amazon S3 bucket. If you store custom error pages on an HTTP server and the server starts to return 5xx errors, CloudFront can't get the files that you want to return to viewers because the origin server is unavailable. |
| `ResponseCode` | string | no |  | The HTTP status code that you want CloudFront to return to the viewer along with the custom error page. There are a variety of reasons that you might want CloudFront to return a status code different from the status code that your origin returned to CloudFront, for example:<br>- Some Internet devices (some firewalls and corporate proxies, for example) intercept HTTP 4xx and 5xx and prevent the response from being returned to the viewer. If you substitute `200`, the response typically won't be intercepted.<br>- If you don't care about distinguishing among different client errors or server errors, you can specify `400` or `500` as the `ResponseCode` for all 4xx or 5xx errors.<br>- You might want to return a `200` status code (OK) and static website so your customers don't know that your website is down.<br>If you specify a value for `ResponseCode`, you must also specify a value for `ResponsePagePath`. |
| `ErrorCachingMinTTL` | long | no |  | The minimum amount of time, in seconds, that you want CloudFront to cache the HTTP status code specified in `ErrorCode`. When this time period has elapsed, CloudFront queries your origin to see whether the problem that caused the error has been resolved and the requested object is now available.<br>For more information, see [Customizing Error Responses](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/custom-error-pages.html) in the Amazon CloudFront Developer Guide. |

### CustomErrorResponses

- Kind: structure
- A complex type that controls:<br>- Whether CloudFront replaces HTTP status codes in the 4xx and 5xx range with custom error messages before returning the response to the viewer.<br>- How long CloudFront caches HTTP status codes in the 4xx and 5xx range.<br>For more information about custom error pages, see [Customizing Error Responses](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/custom-error-pages.html) in the Amazon CloudFront Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Quantity` | integer | yes |  | The number of HTTP status codes for which you want to specify a custom error page and/or a caching duration. If `Quantity` is `0`, you can omit `Items`. |
| `Items` | list<[CustomErrorResponse](shapes-1.md#customerrorresponse)> | no |  | A complex type that contains a `CustomErrorResponse` element for each HTTP status code for which you want to specify a custom error page and/or a caching duration. |

### CustomizationActionType

- Kind: enum

| Value | Description |
|---|---|
| `override` |  |
| `disable` |  |

### DistributionAlreadyExists

- Kind: structure (error, client, HTTP 409)
- The caller reference you attempted to create the distribution with is associated with another distribution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DistributionIdList

- Kind: structure
- A list of distribution IDs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Marker` | string | yes |  | The value provided in the `Marker` request field. |
| `NextMarker` | string | no |  | Contains the value that you should use in the `Marker` field of a subsequent request to continue listing distribution IDs where you left off. |
| `MaxItems` | integer | yes |  | The maximum number of distribution IDs requested. |
| `IsTruncated` | boolean | yes |  | A flag that indicates whether more distribution IDs remain to be listed. If your results were truncated, you can make a subsequent request using the `Marker` request field to retrieve more distribution IDs in the list. |
| `Quantity` | integer | yes |  | The total number of distribution IDs returned in the response. |
| `Items` | list<string> | no |  | Contains the distribution IDs in the list. |

### DistributionIdOwner

- Kind: structure
- A structure that pairs a CloudFront distribution ID with its owning Amazon Web Services account ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DistributionId` | string | yes |  | The ID of the distribution. |
| `OwnerAccountId` | string | yes |  | The ID of the Amazon Web Services account that owns the distribution. |

### DistributionIdOwnerList

- Kind: structure
- The list of distribution IDs and the Amazon Web Services accounts that they belong to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Marker` | string | yes |  | Use this field when paginating results to indicate where to begin in your list of `DistributionIdOwner` objects. The response includes distributions in the list that occur after the marker. To get the next page of the list, set this field's value to the value of `NextMarker` from the current page's response. |
| `NextMarker` | string | no |  | A token used for pagination of results returned in the response. You can use the token from the previous request to define where the current request should begin. |
| `MaxItems` | integer | yes |  | The maximum number of `DistributionIdOwner` objects to return. |
| `IsTruncated` | boolean | yes |  | A flag that indicates whether more `DistributionIdOwner` objects remain to be listed. If your results were truncated, you can make a follow-up pagination request using the `Marker` request parameter to retrieve more results in the list. |
| `Quantity` | integer | yes |  | Specifies the actual number of `DistributionIdOwner` objects included in the list for the current page. |
| `Items` | list<[DistributionIdOwner](shapes-1.md#distributionidowner)> | no |  | The number of `DistributionIdOwner` objects. |

### DistributionNotDisabled

- Kind: structure (error, client, HTTP 409)
- The specified CloudFront distribution is not disabled. You must disable the distribution before you can delete it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DistributionResourceId

- Kind: structure
- The IDs for the distribution resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DistributionId` | string | no |  | The ID of the multi-tenant distribution. |
| `DistributionTenantId` | string | no |  | The ID of the distribution tenant. |

### DistributionResourceType

- Kind: enum

| Value | Description |
|---|---|
| `distribution` |  |
| `distribution-tenant` |  |

### DistributionTenantAssociationFilter

- Kind: structure
- Filter by the associated distribution ID or connection group ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DistributionId` | string | no |  | The distribution ID to filter by. You can find distribution tenants associated with a specific distribution. |
| `ConnectionGroupId` | string | no |  | The ID of the connection group to filter by. You can find distribution tenants associated with a specific connection group. |

### DnsConfiguration

- Kind: structure
- The DNS configuration for your domain names.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Domain` | string | yes |  | The domain name that you're verifying. |
| `Status` | [DnsConfigurationStatus](shapes-1.md#dnsconfigurationstatus) | yes |  | The status of your domain name.<br>- `valid-configuration`: The domain name is correctly configured and points to the correct routing endpoint of the connection group.<br>- `invalid-configuration`: There is either a missing DNS record or the DNS record exists but it's using an incorrect routing endpoint. Update the DNS record to point to the correct routing endpoint.<br>- `unknown-configuration`: CloudFront can't validate your DNS configuration. This status can appear if CloudFront can't verify the DNS record, or the DNS lookup request failed or timed out. |
| `Reason` | string | no |  | Explains the status of the DNS configuration. |

### DnsConfigurationStatus

- Kind: enum

| Value | Description |
|---|---|
| `valid-configuration` |  |
| `invalid-configuration` |  |
| `unknown-configuration` |  |

### DomainConflict

- Kind: structure
- Contains information about the domain conflict. Use this information to determine the affected domain, the related resource, and the affected Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Domain` | string | yes |  | The domain used to find existing conflicts for domain configurations. |
| `ResourceType` | [DistributionResourceType](shapes-1.md#distributionresourcetype) | yes |  | The CloudFront resource type that has a domain conflict. |
| `ResourceId` | string | yes |  | The ID of the resource that has a domain conflict. |
| `AccountId` | string | yes |  | The ID of the Amazon Web Services account for the domain conflict. |

### DomainStatus

- Kind: enum

| Value | Description |
|---|---|
| `active` |  |
| `inactive` |  |

### EncryptionEntities

- Kind: structure
- Complex data type for field-level encryption profiles that includes all of the encryption entities.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Quantity` | integer | yes |  | Number of field pattern items in a field-level encryption content type-profile mapping. |
| `Items` | list<[EncryptionEntity](shapes-1.md#encryptionentity)> | no |  | An array of field patterns in a field-level encryption content type-profile mapping. |

### EncryptionEntity

- Kind: structure
- Complex data type for field-level encryption profiles that includes the encryption key and field pattern specifications.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PublicKeyId` | string | yes |  | The public key associated with a set of field-level encryption patterns, to be used when encrypting the fields that match the patterns. |
| `ProviderId` | string | yes |  | The provider associated with the public key being used for encryption. This value must also be provided with the private key for applications to be able to decrypt data. |
| `FieldPatterns` | [FieldPatterns](shapes-1.md#fieldpatterns) | yes |  | Field patterns in a field-level encryption content type profile specify the fields that you want to be encrypted. You can provide the full field name, or any beginning characters followed by a wildcard (\*). You can't overlap field patterns. For example, you can't have both ABC\* and AB\*. Note that field patterns are case-sensitive. |

### EntityAlreadyExists

- Kind: structure (error, client, HTTP 409)
- The entity already exists. You must provide a unique entity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### EntityLimitExceeded

- Kind: structure (error, client, HTTP 400)
- The entity limit has been exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### EntityNotFound

- Kind: structure (error, client, HTTP 404)
- The entity was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### EntitySizeLimitExceeded

- Kind: structure (error, client, HTTP 413)
- The entity size limit was exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### EventType

- Kind: enum

| Value | Description |
|---|---|
| `viewer-request` |  |
| `viewer-response` |  |
| `origin-request` |  |
| `origin-response` |  |

### FieldLevelEncryptionConfigAlreadyExists

- Kind: structure (error, client, HTTP 409)
- The specified configuration for field-level encryption already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### FieldLevelEncryptionConfigInUse

- Kind: structure (error, client, HTTP 409)
- The specified configuration for field-level encryption is in use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### FieldLevelEncryptionProfile

- Kind: structure
- A complex data type for field-level encryption profiles.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | The ID for a field-level encryption profile configuration which includes a set of profiles that specify certain selected data fields to be encrypted by specific public keys. |
| `LastModifiedTime` | timestamp | yes |  | The last time the field-level encryption profile was updated. |
| `FieldLevelEncryptionProfileConfig` | [FieldLevelEncryptionProfileConfig](shapes-1.md#fieldlevelencryptionprofileconfig) | yes |  | A complex data type that includes the profile name and the encryption entities for the field-level encryption profile. |

### FieldLevelEncryptionProfileAlreadyExists

- Kind: structure (error, client, HTTP 409)
- The specified profile for field-level encryption already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### FieldLevelEncryptionProfileConfig

- Kind: structure
- A complex data type of profiles for the field-level encryption.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | Profile name for the field-level encryption profile. |
| `CallerReference` | string | yes |  | A unique number that ensures that the request can't be replayed. |
| `Comment` | string | no |  | An optional comment for the field-level encryption profile. The comment cannot be longer than 128 characters. |
| `EncryptionEntities` | [EncryptionEntities](shapes-1.md#encryptionentities) | yes |  | A complex data type of encryption entities for the field-level encryption profile that include the public key ID, provider, and field patterns for specifying which fields to encrypt with this key. |

### FieldLevelEncryptionProfileInUse

- Kind: structure (error, client, HTTP 409)
- The specified profile for field-level encryption is in use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### FieldLevelEncryptionProfileList

- Kind: structure
- List of field-level encryption profiles.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextMarker` | string | no |  | If there are more elements to be listed, this element is present and contains the value that you can use for the `Marker` request parameter to continue listing your profiles where you left off. |
| `MaxItems` | integer | yes |  | The maximum number of field-level encryption profiles you want in the response body. |
| `Quantity` | integer | yes |  | The number of field-level encryption profiles. |
| `Items` | list<[FieldLevelEncryptionProfileSummary](shapes-1.md#fieldlevelencryptionprofilesummary)> | no |  | The field-level encryption profile items. |

### FieldLevelEncryptionProfileSizeExceeded

- Kind: structure (error, client, HTTP 400)
- The maximum size of a profile for field-level encryption was exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### FieldLevelEncryptionProfileSummary

- Kind: structure
- The field-level encryption profile summary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | ID for the field-level encryption profile summary. |
| `LastModifiedTime` | timestamp | yes |  | The time when the field-level encryption profile summary was last updated. |
| `Name` | string | yes |  | Name for the field-level encryption profile summary. |
| `EncryptionEntities` | [EncryptionEntities](shapes-1.md#encryptionentities) | yes |  | A complex data type of encryption entities for the field-level encryption profile that include the public key ID, provider, and field patterns for specifying which fields to encrypt with this key. |
| `Comment` | string | no |  | An optional comment for the field-level encryption profile summary. The comment cannot be longer than 128 characters. |

### FieldPatterns

- Kind: structure
- A complex data type that includes the field patterns to match for field-level encryption.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Quantity` | integer | yes |  | The number of field-level encryption field patterns. |
| `Items` | list<string> | no |  | An array of the field-level encryption field patterns. |

### Format

- Kind: enum

| Value | Description |
|---|---|
| `URLEncoded` |  |

### FrameOptionsList

- Kind: enum

| Value | Description |
|---|---|
| `DENY` |  |
| `SAMEORIGIN` |  |

### FunctionAlreadyExists

- Kind: structure (error, client, HTTP 409)
- A function with the same name already exists in this Amazon Web Services account. To create a function, you must provide a unique name. To update an existing function, use `UpdateFunction`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### FunctionAssociation

- Kind: structure
- A CloudFront function that is associated with a cache behavior in a CloudFront distribution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FunctionARN` | string | yes | length 0..111; pattern `^arn:aws(-[a-z]+)*:cloudfront::[0-9]{12}:function\/[a-zA-Z0-9-_]{1,64}$` | The Amazon Resource Name (ARN) of the function. |
| `EventType` | [EventType](shapes-1.md#eventtype) | yes |  | The event type of the function, either `viewer-request` or `viewer-response`. You cannot use origin-facing event types (`origin-request` and `origin-response`) with a CloudFront function. |

### FunctionAssociations

- Kind: structure
- A list of CloudFront functions that are associated with a cache behavior in a CloudFront distribution. Your functions must be published to the `LIVE` stage to associate them with a cache behavior.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Quantity` | integer | yes |  | The number of CloudFront functions in the list. |
| `Items` | list<[FunctionAssociation](shapes-1.md#functionassociation)> | no |  | The CloudFront functions that are associated with a cache behavior in a CloudFront distribution. Your functions must be published to the `LIVE` stage to associate them with a cache behavior. |

### FunctionInUse

- Kind: structure (error, client, HTTP 409)
- Cannot delete the function because it's attached to one or more cache behaviors.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### FunctionMetadata

- Kind: structure
- Contains metadata about a CloudFront function.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FunctionARN` | string | yes |  | The Amazon Resource Name (ARN) of the function. The ARN uniquely identifies the function. |
| `Stage` | [FunctionStage](shapes-1.md#functionstage) | no |  | The stage that the function is in, either `DEVELOPMENT` or `LIVE`.<br>When a function is in the `DEVELOPMENT` stage, you can test the function with `TestFunction`, and update it with `UpdateFunction`.<br>When a function is in the `LIVE` stage, you can attach the function to a distribution's cache behavior, using the function's ARN. |
| `CreatedTime` | timestamp | no |  | The date and time when the function was created. |
| `LastModifiedTime` | timestamp | yes |  | The date and time when the function was most recently updated. |

### FunctionRuntime

- Kind: enum

| Value | Description |
|---|---|
| `cloudfront-js-1.0` |  |
| `cloudfront-js-2.0` |  |

### FunctionSizeLimitExceeded

- Kind: structure (error, client, HTTP 413)
- The function is too large. For more information, see [Quotas](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/cloudfront-limits.html) (formerly known as limits) in the Amazon CloudFront Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### FunctionStage

- Kind: enum

| Value | Description |
|---|---|
| `DEVELOPMENT` |  |
| `LIVE` |  |

### GeoRestriction

- Kind: structure
- A complex type that controls the countries in which your content is distributed. CloudFront determines the location of your users using `MaxMind` GeoIP databases.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RestrictionType` | [GeoRestrictionType](shapes-1.md#georestrictiontype) | yes |  | The method that you want to use to restrict distribution of your content by country:<br>- `none`: No geo restriction is enabled, meaning access to content is not restricted by client geo location.<br>- `blacklist`: The `Location` elements specify the countries in which you don't want CloudFront to distribute your content.<br>- `whitelist`: The `Location` elements specify the countries in which you want CloudFront to distribute your content. |
| `Quantity` | integer | yes |  | When geo restriction is `enabled`, this is the number of countries in your `whitelist` or `blacklist`. Otherwise, when it is not enabled, `Quantity` is `0`, and you can omit `Items`. |
| `Items` | list<string> | no |  | A complex type that contains a `Location` element for each country in which you want CloudFront either to distribute your content (`whitelist`) or not distribute your content (`blacklist`).<br>The `Location` element is a two-letter, uppercase country code for a country that you want to include in your `blacklist` or `whitelist`. Include one `Location` element for each country.<br>CloudFront and `MaxMind` both use `ISO 3166` country codes. For the current list of countries and the corresponding codes, see `ISO 3166-1-alpha-2` code on the International Organization for Standardization website. You can also refer to the country list on the CloudFront console, which includes both country names and codes. |

### GeoRestrictionCustomization

- Kind: structure
- The customizations that you specified for the distribution tenant for geographic restrictions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RestrictionType` | [GeoRestrictionType](shapes-1.md#georestrictiontype) | yes |  | The method that you want to use to restrict distribution of your content by country:<br>- `none`: No geographic restriction is enabled, meaning access to content is not restricted by client geo location.<br>- `blacklist`: The `Location` elements specify the countries in which you don't want CloudFront to distribute your content.<br>- `whitelist`: The `Location` elements specify the countries in which you want CloudFront to distribute your content. |
| `Locations` | list<string> | no |  | The locations for geographic restrictions. |

### GeoRestrictionType

- Kind: enum

| Value | Description |
|---|---|
| `blacklist` |  |
| `whitelist` |  |
| `none` |  |

### GrpcConfig

- Kind: structure
- Amazon CloudFront supports gRPC, an open-source remote procedure call (RPC) framework built on HTTP/2. gRPC offers bi-directional streaming and binary protocol that buffers payloads, making it suitable for applications that require low latency communications.<br>To enable your distribution to handle gRPC requests, you must include HTTP/2 as one of the supported `HTTP` versions and allow `HTTP` methods, including `POST`.<br>For more information, see [Using gRPC with CloudFront distributions](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/distribution-using-grpc.html) in the Amazon CloudFront Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes |  | Enables your CloudFront distribution to receive gRPC requests and to proxy them directly to your origins. |

### Headers

- Kind: structure
- Contains a list of HTTP header names.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Quantity` | integer | yes |  | The number of header names in the `Items` list. |
| `Items` | list<string> | no |  | A list of HTTP header names. |

### HttpVersion

- Kind: enum

| Value | Description |
|---|---|
| `http1.1` |  |
| `http2` |  |
| `http3` |  |
| `http2and3` |  |

### ICPRecordalStatus

- Kind: enum

| Value | Description |
|---|---|
| `APPROVED` |  |
| `SUSPENDED` |  |
| `PENDING` |  |

### IllegalDelete

- Kind: structure (error, client, HTTP 400)
- Deletion is not allowed for this entity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### IllegalFieldLevelEncryptionConfigAssociationWithCacheBehavior

- Kind: structure (error, client, HTTP 400)
- The specified configuration for field-level encryption can't be associated with the specified cache behavior.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### IllegalOriginAccessConfiguration

- Kind: structure (error, client, HTTP 400)
- An origin cannot contain both an origin access control (OAC) and an origin access identity (OAI).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### IllegalUpdate

- Kind: structure (error, client, HTTP 400)
- The update contains modifications that are not allowed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ImportSource

- Kind: structure
- The import source for the key value store.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceType` | [ImportSourceType](shapes-1.md#importsourcetype) | yes |  | The source type of the import source for the key value store. |
| `SourceARN` | string | yes |  | The Amazon Resource Name (ARN) of the import source for the key value store. |

### ImportSourceType

- Kind: enum

| Value | Description |
|---|---|
| `S3` |  |

### InconsistentQuantities

- Kind: structure (error, client, HTTP 400)
- The value of `Quantity` and the size of `Items` don't match.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidArgument

- Kind: structure (error, client, HTTP 400)
- An argument is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidAssociation

- Kind: structure (error, client, HTTP 409)
- The specified CloudFront resource can't be associated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidDefaultRootObject

- Kind: structure (error, client, HTTP 400)
- The default root object file name is too big or contains an invalid character.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidDomainNameForOriginAccessControl

- Kind: structure (error, client, HTTP 400)
- An origin access control is associated with an origin whose domain name is not supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidErrorCode

- Kind: structure (error, client, HTTP 400)
- An invalid error code was specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidForwardCookies

- Kind: structure (error, client, HTTP 400)
- Your request contains forward cookies option which doesn't match with the expectation for the `whitelisted` list of cookie names. Either list of cookie names has been specified when not allowed or list of cookie names is missing when expected.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidFunctionAssociation

- Kind: structure (error, client, HTTP 400)
- A CloudFront function association is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidGeoRestrictionParameter

- Kind: structure (error, client, HTTP 400)
- The specified geo restriction parameter is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidHeadersForS3Origin

- Kind: structure (error, client, HTTP 400)
- The headers specified are not valid for an Amazon S3 origin.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidIfMatchVersion

- Kind: structure (error, client, HTTP 400)
- The `If-Match` version is missing or not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidLambdaFunctionAssociation

- Kind: structure (error, client, HTTP 400)
- The specified Lambda@Edge function association is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidLocationCode

- Kind: structure (error, client, HTTP 400)
- The location code specified is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidMinimumProtocolVersion

- Kind: structure (error, client, HTTP 400)
- The minimum protocol version specified is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidOrigin

- Kind: structure (error, client, HTTP 400)
- The Amazon S3 origin server specified does not refer to a valid Amazon S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidOriginAccessControl

- Kind: structure (error, client, HTTP 400)
- The origin access control is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidOriginAccessIdentity

- Kind: structure (error, client, HTTP 400)
- The origin access identity is not valid or doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidOriginKeepaliveTimeout

- Kind: structure (error, client, HTTP 400)
- The keep alive timeout specified for the origin is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidOriginReadTimeout

- Kind: structure (error, client, HTTP 400)
- The read timeout specified for the origin is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidProtocolSettings

- Kind: structure (error, client, HTTP 400)
- You cannot specify SSLv3 as the minimum protocol version if you only want to support only clients that support Server Name Indication (SNI).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidQueryStringParameters

- Kind: structure (error, client, HTTP 400)
- The query string parameters specified are not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidRelativePath

- Kind: structure (error, client, HTTP 400)
- The relative path is too big, is not URL-encoded, or does not begin with a slash (/).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidRequiredProtocol

- Kind: structure (error, client, HTTP 400)
- This operation requires the HTTPS protocol. Ensure that you specify the HTTPS protocol in your request, or omit the `RequiredProtocols` element from your distribution configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidResponseCode

- Kind: structure (error, client, HTTP 400)
- A response code is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidTTLOrder

- Kind: structure (error, client, HTTP 400)
- The TTL order specified is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidTagging

- Kind: structure (error, client, HTTP 400)
- The tagging specified is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidViewerCertificate

- Kind: structure (error, client, HTTP 400)
- A viewer certificate specified is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidWebACLId

- Kind: structure (error, client, HTTP 400)
- A web ACL ID specified is not valid. To specify a web ACL created using the latest version of WAF, use the ACL ARN, for example `arn:aws:wafv2:us-east-1:123456789012:global/webacl/ExampleWebACL/473e64fd-f30b-4765-81a0-62ad96dd167a`. To specify a web ACL created using WAF Classic, use the ACL ID, for example `473e64fd-f30b-4765-81a0-62ad96dd167a`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidationList

- Kind: structure
- The `InvalidationList` complex type describes the list of invalidation objects. For more information about invalidation, see [Invalidating Objects (Web Distributions Only)](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Invalidation.html) in the Amazon CloudFront Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Marker` | string | yes |  | The value that you provided for the `Marker` request parameter. |
| `NextMarker` | string | no |  | If `IsTruncated` is `true`, this element is present and contains the value that you can use for the `Marker` request parameter to continue listing your invalidation batches where they left off. |
| `MaxItems` | integer | yes |  | The value that you provided for the `MaxItems` request parameter. |
| `IsTruncated` | boolean | yes |  | A flag that indicates whether more invalidation batch requests remain to be listed. If your results were truncated, you can make a follow-up pagination request using the `Marker` request parameter to retrieve more invalidation batches in the list. |
| `Quantity` | integer | yes |  | The number of invalidation batches that were created by the current Amazon Web Services account. |
| `Items` | list<[InvalidationSummary](shapes-1.md#invalidationsummary)> | no |  | A complex type that contains one `InvalidationSummary` element for each invalidation batch created by the current Amazon Web Services account. |

### InvalidationSummary

- Kind: structure
- A summary of an invalidation request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | The unique ID for an invalidation request. |
| `CreateTime` | timestamp | yes |  | The time that an invalidation request was created. |
| `Status` | string | yes |  | The status of an invalidation request. |

### IpAddressType

- Kind: enum

| Value | Description |
|---|---|
| `ipv4` |  |
| `ipv6` |  |
| `dualstack` |  |

### IpamCidrConfig

- Kind: structure
- Configuration for an IPAM CIDR that defines a specific IP address range, IPAM pool, and associated Anycast IP address.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Cidr` | string | yes |  | The CIDR that specifies the IP address range for this IPAM configuration. |
| `IpamPoolArn` | string | yes |  | The Amazon Resource Name (ARN) of the IPAM pool that the CIDR block is assigned to. |
| `AnycastIp` | string | no |  | The specified Anycast IP address allocated from the IPAM pool for this CIDR configuration. |
| `Status` | [IpamCidrStatus](shapes-1.md#ipamcidrstatus) | no |  | The current status of the IPAM CIDR configuration. |

### IpamCidrStatus

- Kind: enum

| Value | Description |
|---|---|
| `provisioned` |  |
| `failed-provision` |  |
| `provisioning` |  |
| `deprovisioned` |  |
| `failed-deprovision` |  |
| `deprovisioning` |  |
| `advertised` |  |
| `failed-advertise` |  |
| `advertising` |  |
| `withdrawn` |  |
| `failed-withdraw` |  |
| `withdrawing` |  |

### IpamConfig

- Kind: structure
- The configuration IPAM settings that includes the quantity of CIDR configurations and the list of IPAM CIDR configurations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Quantity` | integer | yes |  | The number of IPAM CIDR configurations in the `IpamCidrConfigs` list. |
| `IpamCidrConfigs` | list<[IpamCidrConfig](shapes-1.md#ipamcidrconfig)> | yes |  | A list of IPAM CIDR configurations that define the IP address ranges, IPAM pools, and associated Anycast IP addresses. |

### ItemSelection

- Kind: enum

| Value | Description |
|---|---|
| `none` |  |
| `whitelist` |  |
| `all` |  |

### KGKeyPairIds

- Kind: structure
- A list of identifiers for the public keys that CloudFront can use to verify the signatures of signed URLs and signed cookies.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyGroupId` | string | no |  | The identifier of the key group that contains the public keys. |
| `KeyPairIds` | [KeyPairIds](shapes-1.md#keypairids) | no |  |  |

### KeyGroup

- Kind: structure
- A key group.<br>A key group contains a list of public keys that you can use with [CloudFront signed URLs and signed cookies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/PrivateContent.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | The identifier for the key group. |
| `LastModifiedTime` | timestamp | yes |  | The date and time when the key group was last modified. |
| `KeyGroupConfig` | [KeyGroupConfig](shapes-1.md#keygroupconfig) | yes |  | The key group configuration. |

### KeyGroupAlreadyExists

- Kind: structure (error, client, HTTP 409)
- A key group with this name already exists. You must provide a unique name. To modify an existing key group, use `UpdateKeyGroup`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### KeyGroupConfig

- Kind: structure
- A key group configuration.<br>A key group contains a list of public keys that you can use with [CloudFront signed URLs and signed cookies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/PrivateContent.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | A name to identify the key group. |
| `Items` | list<string> | yes |  | A list of the identifiers of the public keys in the key group. |
| `Comment` | string | no |  | A comment to describe the key group. The comment cannot be longer than 128 characters. |

### KeyGroupList

- Kind: structure
- A list of key groups.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextMarker` | string | no |  | If there are more items in the list than are in this response, this element is present. It contains the value that you should use in the `Marker` field of a subsequent request to continue listing key groups. |
| `MaxItems` | integer | yes |  | The maximum number of key groups requested. |
| `Quantity` | integer | yes |  | The number of key groups returned in the response. |
| `Items` | list<[KeyGroupSummary](shapes-1.md#keygroupsummary)> | no |  | A list of key groups. |

### KeyGroupSummary

- Kind: structure
- Contains information about a key group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyGroup` | [KeyGroup](shapes-1.md#keygroup) | yes |  | A key group. |

### KeyPairIds

- Kind: structure
- A list of CloudFront key pair identifiers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Quantity` | integer | yes |  | The number of key pair identifiers in the list. |
| `Items` | list<string> | no |  | A list of CloudFront key pair identifiers. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cloudfront/service/2020-05-31/cloudfront-2020-05-31.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Deprecated: the model description of the data type `CookiePreference` says "This field is deprecated. We recommend that you use a cache policy or an origin request policy instead of this field.".
- Deprecated: members of the data type `CookiePreference`: the model description of `Forward` says "This field is deprecated. We recommend that you use a cache policy or an origin request policy instead of this field."; the model description of `WhitelistedNames` says "This field is deprecated. We recommend that you use a cache policy or an origin request policy instead of this field.".

## Related

- [README](README.md)
