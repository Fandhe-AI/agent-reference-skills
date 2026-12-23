---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudfront/service/2020-05-31/cloudfront-2020-05-31.json
---

# Amazon CloudFront operations (cloudfront) (part 1/4)

## Signature / Usage

Operations of `cloudfront` (sdkId `CloudFront`, protocol `restXml`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `AssociateAlias`

- Note:<br>The `AssociateAlias` API operation only supports standard distributions. To move domains between distribution tenants and/or standard distributions, we recommend that you use the [UpdateDomainAssociation](https://docs.aws.amazon.com/cloudfront/latest/APIReference/API_UpdateDomainAssociation.html) API operation instead.<br>Associates an alias with a CloudFront standard distribution. An alias is commonly known as a custom domain or vanity domain. It can also be called a CNAME or alternate domain name.<br>With this operation, you can move an alias that's already used for a standard distribution to a different standard distribution. This prevents the downtime that could occur if you first remove the alias from one standard distribution and then separately add the alias to another standard distribution.<br>To use this operation, specify the alias and the ID of the target standard distribution.<br>For more information, including how to set up the target standard distribution, prerequisites that you must complete, and other restrictions, see [Moving an alternate domain name to a different standard distribution or distribution tenant](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/CNAMEs.html#alternate-domain-names-move) in the Amazon CloudFront Developer Guide.
- HTTP: `PUT /2020-05-31/distribution/{TargetDistributionId}/associate-alias` (success 200)
- CLI: `aws cloudfront associate-alias`
- boto3: `associate_alias` (client `cloudfront`)
- IAM actions: `cloudfront:AssociateAlias`, `cloudfront:UpdateDistribution`

Request (`AssociateAliasRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TargetDistributionId` | string | uri | yes |  | The ID of the standard distribution that you're associating the alias with. |
| `Alias` | string | query `Alias` | yes |  | The alias (also known as a CNAME) to add to the target standard distribution. |

Response: none

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`IllegalUpdate`](shapes-1.md#illegalupdate), [`InvalidArgument`](shapes-1.md#invalidargument), [`NoSuchDistribution`](shapes-2.md#nosuchdistribution), [`TooManyDistributionCNAMEs`](shapes-3.md#toomanydistributioncnames)

### `AssociateDistributionTenantWebACL`

- Associates the WAF web ACL with a distribution tenant.
- HTTP: `PUT /2020-05-31/distribution-tenant/{Id}/associate-web-acl` (success 200)
- CLI: `aws cloudfront associate-distribution-tenant-web-acl`
- boto3: `associate_distribution_tenant_web_acl` (client `cloudfront`)
- IAM actions: `cloudfront:AssociateDistributionTenantWebACL`

Request (`AssociateDistributionTenantWebACLRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The ID of the distribution tenant. |
| `WebACLArn` | string | body | yes |  | The Amazon Resource Name (ARN) of the WAF web ACL to associate. |
| `IfMatch` | string | header `If-Match` | no |  | The current `ETag` of the distribution tenant. This value is returned in the response of the `GetDistributionTenant` API operation. |

Response (`AssociateDistributionTenantWebACLResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | body |  | The ID of the distribution tenant. |
| `WebACLArn` | string | body |  | The ARN of the WAF web ACL that you associated with the distribution tenant. |
| `ETag` | string | header `ETag` |  | The current version of the distribution tenant. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityLimitExceeded`](shapes-1.md#entitylimitexceeded), [`EntityNotFound`](shapes-1.md#entitynotfound), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`PreconditionFailed`](shapes-2.md#preconditionfailed)

### `AssociateDistributionWebACL`

- Associates the WAF web ACL with a distribution.
- HTTP: `PUT /2020-05-31/distribution/{Id}/associate-web-acl` (success 200)
- CLI: `aws cloudfront associate-distribution-web-acl`
- boto3: `associate_distribution_web_acl` (client `cloudfront`)
- IAM actions: `cloudfront:AssociateDistributionWebACL`, `cloudfront:GetVpcOrigin`

Request (`AssociateDistributionWebACLRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The ID of the distribution. |
| `WebACLArn` | string | body | yes |  | The Amazon Resource Name (ARN) of the WAF web ACL to associate. |
| `IfMatch` | string | header `If-Match` | no |  | The value of the `ETag` header that you received when retrieving the distribution that you're associating with the WAF web ACL. |

Response (`AssociateDistributionWebACLResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | body |  | The ID of the distribution. |
| `WebACLArn` | string | body |  | The ARN of the WAF web ACL that you associated with the distribution. |
| `ETag` | string | header `ETag` |  | The current version of the distribution. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityLimitExceeded`](shapes-1.md#entitylimitexceeded), [`EntityNotFound`](shapes-1.md#entitynotfound), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`PreconditionFailed`](shapes-2.md#preconditionfailed)

### `CopyDistribution`

- Creates a staging distribution using the configuration of the provided primary distribution. A staging distribution is a copy of an existing distribution (called the primary distribution) that you can use in a continuous deployment workflow.<br>After you create a staging distribution, you can use `UpdateDistribution` to modify the staging distribution's configuration. Then you can use `CreateContinuousDeploymentPolicy` to incrementally move traffic to the staging distribution.<br>This API operation requires the following IAM permissions:<br>- [GetDistribution](https://docs.aws.amazon.com/cloudfront/latest/APIReference/API_GetDistribution.html)<br>- [CreateDistribution](https://docs.aws.amazon.com/cloudfront/latest/APIReference/API_CreateDistribution.html)<br>- [CopyDistribution](https://docs.aws.amazon.com/cloudfront/latest/APIReference/API_CopyDistribution.html)
- HTTP: `POST /2020-05-31/distribution/{PrimaryDistributionId}/copy` (success 201)
- CLI: `aws cloudfront copy-distribution`
- boto3: `copy_distribution` (client `cloudfront`)
- IAM actions: `cloudfront:CopyDistribution`, `cloudfront:CreateDistribution`, `cloudfront:GetDistribution`, `cloudfront:GetVpcOrigin`

Request (`CopyDistributionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PrimaryDistributionId` | string | uri | yes |  | The identifier of the primary distribution whose configuration you are copying. To get a distribution ID, use `ListDistributions`. |
| `Staging` | boolean | header `Staging` | no |  | The type of distribution that your primary distribution will be copied to. The only valid value is `True`, indicating that you are copying to a staging distribution. |
| `IfMatch` | string | header `If-Match` | no |  | The version identifier of the primary distribution whose configuration you are copying. This is the `ETag` value returned in the response to `GetDistribution` and `GetDistributionConfig`. |
| `CallerReference` | string | body | yes |  | A value that uniquely identifies a request to create a resource. This helps to prevent CloudFront from creating a duplicate resource if you accidentally resubmit an identical request. |
| `Enabled` | boolean | body | no |  | A Boolean flag to specify the state of the staging distribution when it's created. When you set this value to `True`, the staging distribution is enabled. When you set this value to `False`, the staging distribution is disabled.<br>If you omit this field, the default value is `True`. |

Response (`CopyDistributionResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Distribution` | [Distribution](shapes-3.md#distribution) | payload |  |  |
| `Location` | string | header `Location` |  | The URL of the staging distribution. |
| `ETag` | string | header `ETag` |  | The version identifier for the current version of the staging distribution. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`CNAMEAlreadyExists`](shapes-1.md#cnamealreadyexists), [`DistributionAlreadyExists`](shapes-1.md#distributionalreadyexists), [`IllegalFieldLevelEncryptionConfigAssociationWithCacheBehavior`](shapes-1.md#illegalfieldlevelencryptionconfigassociationwithcachebehavior), [`InconsistentQuantities`](shapes-1.md#inconsistentquantities), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidDefaultRootObject`](shapes-1.md#invaliddefaultrootobject), [`InvalidErrorCode`](shapes-1.md#invaliderrorcode), [`InvalidForwardCookies`](shapes-1.md#invalidforwardcookies), [`InvalidFunctionAssociation`](shapes-1.md#invalidfunctionassociation), [`InvalidGeoRestrictionParameter`](shapes-1.md#invalidgeorestrictionparameter), [`InvalidHeadersForS3Origin`](shapes-1.md#invalidheadersfors3origin), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`InvalidLambdaFunctionAssociation`](shapes-1.md#invalidlambdafunctionassociation), [`InvalidLocationCode`](shapes-1.md#invalidlocationcode), [`InvalidMinimumProtocolVersion`](shapes-1.md#invalidminimumprotocolversion), [`InvalidOrigin`](shapes-1.md#invalidorigin), [`InvalidOriginAccessControl`](shapes-1.md#invalidoriginaccesscontrol), [`InvalidOriginAccessIdentity`](shapes-1.md#invalidoriginaccessidentity), [`InvalidOriginKeepaliveTimeout`](shapes-1.md#invalidoriginkeepalivetimeout), [`InvalidOriginReadTimeout`](shapes-1.md#invalidoriginreadtimeout), [`InvalidProtocolSettings`](shapes-1.md#invalidprotocolsettings), [`InvalidQueryStringParameters`](shapes-1.md#invalidquerystringparameters), [`InvalidRelativePath`](shapes-1.md#invalidrelativepath), [`InvalidRequiredProtocol`](shapes-1.md#invalidrequiredprotocol), [`InvalidResponseCode`](shapes-1.md#invalidresponsecode), [`InvalidTTLOrder`](shapes-1.md#invalidttlorder), [`InvalidViewerCertificate`](shapes-1.md#invalidviewercertificate), [`InvalidWebACLId`](shapes-1.md#invalidwebaclid), [`MissingBody`](shapes-2.md#missingbody), [`NoSuchCachePolicy`](shapes-2.md#nosuchcachepolicy), [`NoSuchDistribution`](shapes-2.md#nosuchdistribution), [`NoSuchFieldLevelEncryptionConfig`](shapes-2.md#nosuchfieldlevelencryptionconfig), [`NoSuchOrigin`](shapes-2.md#nosuchorigin), [`NoSuchOriginRequestPolicy`](shapes-2.md#nosuchoriginrequestpolicy), [`NoSuchRealtimeLogConfig`](shapes-2.md#nosuchrealtimelogconfig), [`NoSuchResponseHeadersPolicy`](shapes-2.md#nosuchresponseheaderspolicy), [`PreconditionFailed`](shapes-2.md#preconditionfailed), [`RealtimeLogConfigOwnerMismatch`](shapes-2.md#realtimelogconfigownermismatch), [`TooManyCacheBehaviors`](shapes-3.md#toomanycachebehaviors), [`TooManyCertificates`](shapes-3.md#toomanycertificates), [`TooManyCookieNamesInWhiteList`](shapes-3.md#toomanycookienamesinwhitelist), [`TooManyDistributionCNAMEs`](shapes-3.md#toomanydistributioncnames), [`TooManyDistributions`](shapes-3.md#toomanydistributions), [`TooManyDistributionsAssociatedToCachePolicy`](shapes-3.md#toomanydistributionsassociatedtocachepolicy), [`TooManyDistributionsAssociatedToFieldLevelEncryptionConfig`](shapes-3.md#toomanydistributionsassociatedtofieldlevelencryptionconfig), [`TooManyDistributionsAssociatedToKeyGroup`](shapes-3.md#toomanydistributionsassociatedtokeygroup), [`TooManyDistributionsAssociatedToOriginAccessControl`](shapes-3.md#toomanydistributionsassociatedtooriginaccesscontrol), [`TooManyDistributionsAssociatedToOriginRequestPolicy`](shapes-3.md#toomanydistributionsassociatedtooriginrequestpolicy), [`TooManyDistributionsAssociatedToResponseHeadersPolicy`](shapes-3.md#toomanydistributionsassociatedtoresponseheaderspolicy), [`TooManyDistributionsWithFunctionAssociations`](shapes-3.md#toomanydistributionswithfunctionassociations), [`TooManyDistributionsWithLambdaAssociations`](shapes-3.md#toomanydistributionswithlambdaassociations), [`TooManyDistributionsWithSingleFunctionARN`](shapes-3.md#toomanydistributionswithsinglefunctionarn), [`TooManyFunctionAssociations`](shapes-3.md#toomanyfunctionassociations), [`TooManyHeadersInForwardedValues`](shapes-3.md#toomanyheadersinforwardedvalues), [`TooManyKeyGroupsAssociatedToDistribution`](shapes-3.md#toomanykeygroupsassociatedtodistribution), [`TooManyLambdaFunctionAssociations`](shapes-3.md#toomanylambdafunctionassociations), [`TooManyOriginCustomHeaders`](shapes-3.md#toomanyorigincustomheaders), [`TooManyOriginGroupsPerDistribution`](shapes-3.md#toomanyorigingroupsperdistribution), [`TooManyOrigins`](shapes-3.md#toomanyorigins), [`TooManyQueryStringParameters`](shapes-3.md#toomanyquerystringparameters), [`TooManyTrustedSigners`](shapes-3.md#toomanytrustedsigners), [`TrustedKeyGroupDoesNotExist`](shapes-3.md#trustedkeygroupdoesnotexist), [`TrustedSignerDoesNotExist`](shapes-3.md#trustedsignerdoesnotexist)

### `CreateAnycastIpList`

- Creates an Anycast static IP list.
- HTTP: `POST /2020-05-31/anycast-ip-list` (success 202)
- CLI: `aws cloudfront create-anycast-ip-list`
- boto3: `create_anycast_ip_list` (client `cloudfront`)
- IAM actions: `cloudfront:CreateAnycastIpList`, `cloudfront:TagResource`

Request (`CreateAnycastIpListRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | length 1..64; pattern `^[a-zA-Z0-9-_]{1,64}$` | Name of the Anycast static IP list. |
| `IpCount` | integer | body | yes |  | The number of static IP addresses that are allocated to the Anycast static IP list. Valid values: 21 or 3. |
| `Tags` | [Tags](shapes-3.md#tags) | body | no |  |  |
| `IpAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | body | no |  | The IP address type for the Anycast static IP list. You can specify one of the following options:<br>- `ipv4` only<br>- `ipv6` only<br>- `dualstack` - Allocate a list of both IPv4 and IPv6 addresses |
| `IpamCidrConfigs` | list<[IpamCidrConfig](shapes-1.md#ipamcidrconfig)> | body | no |  | A list of IPAM CIDR configurations that specify the IP address ranges and IPAM pool settings for creating the Anycast static IP list. |

Response (`CreateAnycastIpListResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AnycastIpList` | [AnycastIpList](shapes-1.md#anycastiplist) | payload |  | A response structure that includes the version identifier (ETag) and the created AnycastIpList structure. |
| `ETag` | string | header `ETag` |  | The version identifier for the current version of the Anycast static IP list. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityAlreadyExists`](shapes-1.md#entityalreadyexists), [`EntityLimitExceeded`](shapes-1.md#entitylimitexceeded), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidTagging`](shapes-1.md#invalidtagging), [`UnsupportedOperation`](shapes-3.md#unsupportedoperation)

### `CreateCachePolicy`

- Creates a cache policy.<br>After you create a cache policy, you can attach it to one or more cache behaviors. When it's attached to a cache behavior, the cache policy determines the following:<br>- The values that CloudFront includes in the cache key. These values can include HTTP headers, cookies, and URL query strings. CloudFront uses the cache key to find an object in its cache that it can return to the viewer.<br>- The default, minimum, and maximum time to live (TTL) values that you want objects to stay in the CloudFront cache.<br>Important:<br>If your minimum TTL is greater than 0, CloudFront will cache content for at least the duration specified in the cache policy's minimum TTL, even if the `Cache-Control: no-cache`, `no-store`, or `private` directives are present in the origin headers.<br>The headers, cookies, and query strings that are included in the cache key are also included in requests that CloudFront sends to the origin. CloudFront sends a request when it can't find an object in its cache that matches the request's cache key. If you want to send values to the origin but not include them in the cache key, use `OriginRequestPolicy`.<br>For more information about cache policies, see [Controlling the cache key](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/controlling-the-cache-key.html) in the Amazon CloudFront Developer Guide.
- HTTP: `POST /2020-05-31/cache-policy` (success 201)
- CLI: `aws cloudfront create-cache-policy`
- boto3: `create_cache_policy` (client `cloudfront`)
- IAM actions: `cloudfront:CreateCachePolicy`

Request (`CreateCachePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CachePolicyConfig` | [CachePolicyConfig](shapes-2.md#cachepolicyconfig) | payload | yes |  | A cache policy configuration. |

Response (`CreateCachePolicyResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CachePolicy` | [CachePolicy](shapes-2.md#cachepolicy) | payload |  | A cache policy. |
| `Location` | string | header `Location` |  | The fully qualified URI of the cache policy just created. |
| `ETag` | string | header `ETag` |  | The current version of the cache policy. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`CachePolicyAlreadyExists`](shapes-1.md#cachepolicyalreadyexists), [`InconsistentQuantities`](shapes-1.md#inconsistentquantities), [`InvalidArgument`](shapes-1.md#invalidargument), [`TooManyCachePolicies`](shapes-3.md#toomanycachepolicies), [`TooManyCookiesInCachePolicy`](shapes-3.md#toomanycookiesincachepolicy), [`TooManyHeadersInCachePolicy`](shapes-3.md#toomanyheadersincachepolicy), [`TooManyQueryStringsInCachePolicy`](shapes-3.md#toomanyquerystringsincachepolicy)

### `CreateCloudFrontOriginAccessIdentity`

- Creates a new origin access identity. If you're using Amazon S3 for your origin, you can use an origin access identity to require users to access your content using a CloudFront URL instead of the Amazon S3 URL. For more information about how to use origin access identities, see [Serving Private Content through CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/PrivateContent.html) in the Amazon CloudFront Developer Guide.
- HTTP: `POST /2020-05-31/origin-access-identity/cloudfront` (success 201)
- CLI: `aws cloudfront create-cloud-front-origin-access-identity`
- boto3: `create_cloud_front_origin_access_identity` (client `cloudfront`)
- IAM actions: `cloudfront:CreateCloudFrontOriginAccessIdentity`

Request (`CreateCloudFrontOriginAccessIdentityRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CloudFrontOriginAccessIdentityConfig` | [CloudFrontOriginAccessIdentityConfig](shapes-1.md#cloudfrontoriginaccessidentityconfig) | payload | yes |  | The current configuration information for the identity. |

Response (`CreateCloudFrontOriginAccessIdentityResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CloudFrontOriginAccessIdentity` | [CloudFrontOriginAccessIdentity](shapes-1.md#cloudfrontoriginaccessidentity) | payload |  | The origin access identity's information. |
| `Location` | string | header `Location` |  | The fully qualified URI of the new origin access identity just created. |
| `ETag` | string | header `ETag` |  | The current version of the origin access identity created. |

Errors: [`CloudFrontOriginAccessIdentityAlreadyExists`](shapes-1.md#cloudfrontoriginaccessidentityalreadyexists), [`InconsistentQuantities`](shapes-1.md#inconsistentquantities), [`InvalidArgument`](shapes-1.md#invalidargument), [`MissingBody`](shapes-2.md#missingbody), [`TooManyCloudFrontOriginAccessIdentities`](shapes-3.md#toomanycloudfrontoriginaccessidentities)

### `CreateConnectionFunction`

- Creates a connection function.
- HTTP: `POST /2020-05-31/connection-function` (success 201)
- CLI: `aws cloudfront create-connection-function`
- boto3: `create_connection_function` (client `cloudfront`)
- IAM actions: `cloudfront:CreateConnectionFunction`, `cloudfront:TagResource`

Request (`CreateConnectionFunctionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | length 1..64; pattern `^[a-zA-Z0-9-_]{1,64}$` | A name for the connection function. |
| `ConnectionFunctionConfig` | [FunctionConfig](shapes-2.md#functionconfig) | body | yes |  |  |
| `ConnectionFunctionCode` | blob | body | yes | length 1..40960; sensitive | The code for the connection function. |
| `Tags` | [Tags](shapes-3.md#tags) | body | no |  |  |

Response (`CreateConnectionFunctionResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConnectionFunctionSummary` | [ConnectionFunctionSummary](shapes-2.md#connectionfunctionsummary) | payload |  | The summary for the connection function. |
| `Location` | string | header `Location` |  | The location of the connection function. |
| `ETag` | string | header `ETag` |  | The version identifier for the current version of the connection function. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityAlreadyExists`](shapes-1.md#entityalreadyexists), [`EntityLimitExceeded`](shapes-1.md#entitylimitexceeded), [`EntitySizeLimitExceeded`](shapes-1.md#entitysizelimitexceeded), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidTagging`](shapes-1.md#invalidtagging), [`UnsupportedOperation`](shapes-3.md#unsupportedoperation)

### `CreateConnectionGroup`

- Creates a connection group.
- HTTP: `POST /2020-05-31/connection-group` (success 201)
- CLI: `aws cloudfront create-connection-group`
- boto3: `create_connection_group` (client `cloudfront`)
- IAM actions: `cloudfront:CreateConnectionGroup`, `cloudfront:TagResource`

Request (`CreateConnectionGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes |  | The name of the connection group. Enter a friendly identifier that is unique within your Amazon Web Services account. This name can't be updated after you create the connection group. |
| `Ipv6Enabled` | boolean | body | no |  | Enable IPv6 for the connection group. The default is `true`. For more information, see [Enable IPv6](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/distribution-web-values-specify.html#DownloadDistValuesEnableIPv6) in the Amazon CloudFront Developer Guide. |
| `Tags` | [Tags](shapes-3.md#tags) | body | no |  |  |
| `AnycastIpListId` | string | body | no |  | The ID of the Anycast static IP list. |
| `Enabled` | boolean | body | no |  | Enable the connection group. |
| `ViewerFallback` | [ViewerFallback](shapes-3.md#viewerfallback) | body | no |  | The distribution whose certificate CloudFront uses for viewer requests that arrive on the connection group's Anycast static IPs without Server Name Indication (SNI). |

Response (`CreateConnectionGroupResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConnectionGroup` | [ConnectionGroup](shapes-3.md#connectiongroup) | payload |  | The connection group that you created. |
| `ETag` | string | header `ETag` |  | The current version of the connection group. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityAlreadyExists`](shapes-1.md#entityalreadyexists), [`EntityLimitExceeded`](shapes-1.md#entitylimitexceeded), [`EntityNotFound`](shapes-1.md#entitynotfound), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidTagging`](shapes-1.md#invalidtagging)

### `CreateContinuousDeploymentPolicy`

- Creates a continuous deployment policy that distributes traffic for a custom domain name to two different CloudFront distributions.<br>To use a continuous deployment policy, first use `CopyDistribution` to create a staging distribution, then use `UpdateDistribution` to modify the staging distribution's configuration.<br>After you create and update a staging distribution, you can use a continuous deployment policy to incrementally move traffic to the staging distribution. This workflow enables you to test changes to a distribution's configuration before moving all of your domain's production traffic to the new configuration.
- HTTP: `POST /2020-05-31/continuous-deployment-policy` (success 201)
- CLI: `aws cloudfront create-continuous-deployment-policy`
- boto3: `create_continuous_deployment_policy` (client `cloudfront`)
- IAM actions: `cloudfront:CreateContinuousDeploymentPolicy`

Request (`CreateContinuousDeploymentPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ContinuousDeploymentPolicyConfig` | [ContinuousDeploymentPolicyConfig](shapes-3.md#continuousdeploymentpolicyconfig) | payload | yes |  | Contains the configuration for a continuous deployment policy. |

Response (`CreateContinuousDeploymentPolicyResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ContinuousDeploymentPolicy` | [ContinuousDeploymentPolicy](shapes-3.md#continuousdeploymentpolicy) | payload |  | A continuous deployment policy. |
| `Location` | string | header `Location` |  | The location of the continuous deployment policy. |
| `ETag` | string | header `ETag` |  | The version identifier for the current version of the continuous deployment policy. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`ContinuousDeploymentPolicyAlreadyExists`](shapes-1.md#continuousdeploymentpolicyalreadyexists), [`InconsistentQuantities`](shapes-1.md#inconsistentquantities), [`InvalidArgument`](shapes-1.md#invalidargument), [`StagingDistributionInUse`](shapes-3.md#stagingdistributioninuse), [`TooManyContinuousDeploymentPolicies`](shapes-3.md#toomanycontinuousdeploymentpolicies)

### `CreateDistribution`

- Creates a CloudFront distribution.
- HTTP: `POST /2020-05-31/distribution` (success 201)
- CLI: `aws cloudfront create-distribution`
- boto3: `create_distribution` (client `cloudfront`)
- IAM actions: `cloudfront:CreateConnectionGroup`, `cloudfront:CreateDistribution`, `cloudfront:GetVpcOrigin`

Request (`CreateDistributionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DistributionConfig` | [DistributionConfig](shapes-3.md#distributionconfig) | payload | yes |  | The distribution's configuration information. |

Response (`CreateDistributionResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Distribution` | [Distribution](shapes-3.md#distribution) | payload |  | The distribution's information. |
| `Location` | string | header `Location` |  | The fully qualified URI of the new distribution resource just created. |
| `ETag` | string | header `ETag` |  | The current version of the distribution created. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`CNAMEAlreadyExists`](shapes-1.md#cnamealreadyexists), [`ContinuousDeploymentPolicyInUse`](shapes-1.md#continuousdeploymentpolicyinuse), [`DistributionAlreadyExists`](shapes-1.md#distributionalreadyexists), [`EntityLimitExceeded`](shapes-1.md#entitylimitexceeded), [`EntityNotFound`](shapes-1.md#entitynotfound), [`IllegalFieldLevelEncryptionConfigAssociationWithCacheBehavior`](shapes-1.md#illegalfieldlevelencryptionconfigassociationwithcachebehavior), [`IllegalOriginAccessConfiguration`](shapes-1.md#illegaloriginaccessconfiguration), [`InconsistentQuantities`](shapes-1.md#inconsistentquantities), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidDefaultRootObject`](shapes-1.md#invaliddefaultrootobject), [`InvalidDomainNameForOriginAccessControl`](shapes-1.md#invaliddomainnamefororiginaccesscontrol), [`InvalidErrorCode`](shapes-1.md#invaliderrorcode), [`InvalidForwardCookies`](shapes-1.md#invalidforwardcookies), [`InvalidFunctionAssociation`](shapes-1.md#invalidfunctionassociation), [`InvalidGeoRestrictionParameter`](shapes-1.md#invalidgeorestrictionparameter), [`InvalidHeadersForS3Origin`](shapes-1.md#invalidheadersfors3origin), [`InvalidLambdaFunctionAssociation`](shapes-1.md#invalidlambdafunctionassociation), [`InvalidLocationCode`](shapes-1.md#invalidlocationcode), [`InvalidMinimumProtocolVersion`](shapes-1.md#invalidminimumprotocolversion), [`InvalidOrigin`](shapes-1.md#invalidorigin), [`InvalidOriginAccessControl`](shapes-1.md#invalidoriginaccesscontrol), [`InvalidOriginAccessIdentity`](shapes-1.md#invalidoriginaccessidentity), [`InvalidOriginKeepaliveTimeout`](shapes-1.md#invalidoriginkeepalivetimeout), [`InvalidOriginReadTimeout`](shapes-1.md#invalidoriginreadtimeout), [`InvalidProtocolSettings`](shapes-1.md#invalidprotocolsettings), [`InvalidQueryStringParameters`](shapes-1.md#invalidquerystringparameters), [`InvalidRelativePath`](shapes-1.md#invalidrelativepath), [`InvalidRequiredProtocol`](shapes-1.md#invalidrequiredprotocol), [`InvalidResponseCode`](shapes-1.md#invalidresponsecode), [`InvalidTTLOrder`](shapes-1.md#invalidttlorder), [`InvalidViewerCertificate`](shapes-1.md#invalidviewercertificate), [`InvalidWebACLId`](shapes-1.md#invalidwebaclid), [`MissingBody`](shapes-2.md#missingbody), [`NoSuchCachePolicy`](shapes-2.md#nosuchcachepolicy), [`NoSuchContinuousDeploymentPolicy`](shapes-2.md#nosuchcontinuousdeploymentpolicy), [`NoSuchFieldLevelEncryptionConfig`](shapes-2.md#nosuchfieldlevelencryptionconfig), [`NoSuchOrigin`](shapes-2.md#nosuchorigin), [`NoSuchOriginRequestPolicy`](shapes-2.md#nosuchoriginrequestpolicy), [`NoSuchRealtimeLogConfig`](shapes-2.md#nosuchrealtimelogconfig), [`NoSuchResponseHeadersPolicy`](shapes-2.md#nosuchresponseheaderspolicy), [`RealtimeLogConfigOwnerMismatch`](shapes-2.md#realtimelogconfigownermismatch), [`TooManyCacheBehaviors`](shapes-3.md#toomanycachebehaviors), [`TooManyCertificates`](shapes-3.md#toomanycertificates), [`TooManyCookieNamesInWhiteList`](shapes-3.md#toomanycookienamesinwhitelist), [`TooManyDistributionCNAMEs`](shapes-3.md#toomanydistributioncnames), [`TooManyDistributions`](shapes-3.md#toomanydistributions), [`TooManyDistributionsAssociatedToCachePolicy`](shapes-3.md#toomanydistributionsassociatedtocachepolicy), [`TooManyDistributionsAssociatedToFieldLevelEncryptionConfig`](shapes-3.md#toomanydistributionsassociatedtofieldlevelencryptionconfig), [`TooManyDistributionsAssociatedToKeyGroup`](shapes-3.md#toomanydistributionsassociatedtokeygroup), [`TooManyDistributionsAssociatedToOriginAccessControl`](shapes-3.md#toomanydistributionsassociatedtooriginaccesscontrol), [`TooManyDistributionsAssociatedToOriginRequestPolicy`](shapes-3.md#toomanydistributionsassociatedtooriginrequestpolicy), [`TooManyDistributionsAssociatedToResponseHeadersPolicy`](shapes-3.md#toomanydistributionsassociatedtoresponseheaderspolicy), [`TooManyDistributionsWithFunctionAssociations`](shapes-3.md#toomanydistributionswithfunctionassociations), [`TooManyDistributionsWithLambdaAssociations`](shapes-3.md#toomanydistributionswithlambdaassociations), [`TooManyDistributionsWithSingleFunctionARN`](shapes-3.md#toomanydistributionswithsinglefunctionarn), [`TooManyFunctionAssociations`](shapes-3.md#toomanyfunctionassociations), [`TooManyHeadersInForwardedValues`](shapes-3.md#toomanyheadersinforwardedvalues), [`TooManyKeyGroupsAssociatedToDistribution`](shapes-3.md#toomanykeygroupsassociatedtodistribution), [`TooManyLambdaFunctionAssociations`](shapes-3.md#toomanylambdafunctionassociations), [`TooManyOriginCustomHeaders`](shapes-3.md#toomanyorigincustomheaders), [`TooManyOriginGroupsPerDistribution`](shapes-3.md#toomanyorigingroupsperdistribution), [`TooManyOrigins`](shapes-3.md#toomanyorigins), [`TooManyQueryStringParameters`](shapes-3.md#toomanyquerystringparameters), [`TooManyTrustedSigners`](shapes-3.md#toomanytrustedsigners), [`TrustedKeyGroupDoesNotExist`](shapes-3.md#trustedkeygroupdoesnotexist), [`TrustedSignerDoesNotExist`](shapes-3.md#trustedsignerdoesnotexist)

### `CreateDistributionTenant`

- Creates a distribution tenant.
- HTTP: `POST /2020-05-31/distribution-tenant` (success 201)
- CLI: `aws cloudfront create-distribution-tenant`
- boto3: `create_distribution_tenant` (client `cloudfront`)
- IAM actions: `cloudfront:CreateDistributionTenant`, `cloudfront:GetVpcOrigin`, `cloudfront:TagResource`

Request (`CreateDistributionTenantRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DistributionId` | string | body | yes |  | The ID of the multi-tenant distribution to use for creating the distribution tenant. |
| `Name` | string | body | yes | pattern `^[a-zA-Z0-9][a-zA-Z0-9-.]{1,126}[a-zA-Z0-9]$` | The name of the distribution tenant. Enter a friendly identifier that is unique within your Amazon Web Services account. This name can't be updated after you create the distribution tenant. |
| `Domains` | list<[DomainItem](shapes-3.md#domainitem)> | body | yes |  | The domains associated with the distribution tenant. You must specify at least one domain in the request. |
| `Tags` | [Tags](shapes-3.md#tags) | body | no |  |  |
| `Customizations` | [Customizations](shapes-4.md#customizations) | body | no |  | Customizations for the distribution tenant. For each distribution tenant, you can specify the geographic restrictions, and the Amazon Resource Names (ARNs) for the ACM certificate and WAF web ACL. These are specific values that you can override or disable from the multi-tenant distribution that was used to create the distribution tenant. |
| `Parameters` | list<[Parameter](shapes-2.md#parameter)> | body | no |  | A list of parameter values to add to the resource. A parameter is specified as a key-value pair. A valid parameter value must exist for any parameter that is marked as required in the multi-tenant distribution. |
| `ConnectionGroupId` | string | body | no |  | The ID of the connection group to associate with the distribution tenant. |
| `ManagedCertificateRequest` | [ManagedCertificateRequest](shapes-3.md#managedcertificaterequest) | body | no |  | The configuration for the CloudFront managed ACM certificate request. |
| `Enabled` | boolean | body | no |  | Indicates whether the distribution tenant should be enabled when created. If the distribution tenant is disabled, the distribution tenant won't serve traffic. |
| `OnDomainTakeover` | [OnDomainTakeover](shapes-2.md#ondomaintakeover) | body | no |  | Specifies whether CloudFront moves a domain in this request to this distribution tenant when the domain is already associated with another standard distribution or distribution tenant. Valid values are:<br>- `allow` – CloudFront moves the domain to this distribution tenant when the domain's DNS points to this distribution tenant.<br>- `reject` – CloudFront doesn't move the domain, and the request fails if the domain is associated with another resource. This is the default if you don't specify a value. |

Response (`CreateDistributionTenantResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DistributionTenant` | [DistributionTenant](shapes-4.md#distributiontenant) | payload |  | The distribution tenant that you created. |
| `ETag` | string | header `ETag` |  | The current version of the distribution tenant. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`CNAMEAlreadyExists`](shapes-1.md#cnamealreadyexists), [`EntityAlreadyExists`](shapes-1.md#entityalreadyexists), [`EntityLimitExceeded`](shapes-1.md#entitylimitexceeded), [`EntityNotFound`](shapes-1.md#entitynotfound), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidAssociation`](shapes-1.md#invalidassociation), [`InvalidTagging`](shapes-1.md#invalidtagging)

### `CreateDistributionWithTags`

- Create a new distribution with tags. This API operation requires the following IAM permissions:<br>- [CreateDistribution](https://docs.aws.amazon.com/cloudfront/latest/APIReference/API_CreateDistribution.html)<br>- [TagResource](https://docs.aws.amazon.com/cloudfront/latest/APIReference/API_TagResource.html)
- HTTP: `POST /2020-05-31/distribution?WithTags` (success 201)
- CLI: `aws cloudfront create-distribution-with-tags`
- boto3: `create_distribution_with_tags` (client `cloudfront`)
- IAM actions: `cloudfront:CreateConnectionGroup`, `cloudfront:CreateDistribution`, `cloudfront:GetVpcOrigin`, `cloudfront:TagResource`

Request (`CreateDistributionWithTagsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DistributionConfigWithTags` | [DistributionConfigWithTags](shapes-3.md#distributionconfigwithtags) | payload | yes |  | The distribution's configuration information. |

Response (`CreateDistributionWithTagsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Distribution` | [Distribution](shapes-3.md#distribution) | payload |  | The distribution's information. |
| `Location` | string | header `Location` |  | The fully qualified URI of the new distribution resource just created. |
| `ETag` | string | header `ETag` |  | The current version of the distribution created. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`CNAMEAlreadyExists`](shapes-1.md#cnamealreadyexists), [`ContinuousDeploymentPolicyInUse`](shapes-1.md#continuousdeploymentpolicyinuse), [`DistributionAlreadyExists`](shapes-1.md#distributionalreadyexists), [`EntityNotFound`](shapes-1.md#entitynotfound), [`IllegalFieldLevelEncryptionConfigAssociationWithCacheBehavior`](shapes-1.md#illegalfieldlevelencryptionconfigassociationwithcachebehavior), [`IllegalOriginAccessConfiguration`](shapes-1.md#illegaloriginaccessconfiguration), [`InconsistentQuantities`](shapes-1.md#inconsistentquantities), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidDefaultRootObject`](shapes-1.md#invaliddefaultrootobject), [`InvalidDomainNameForOriginAccessControl`](shapes-1.md#invaliddomainnamefororiginaccesscontrol), [`InvalidErrorCode`](shapes-1.md#invaliderrorcode), [`InvalidForwardCookies`](shapes-1.md#invalidforwardcookies), [`InvalidFunctionAssociation`](shapes-1.md#invalidfunctionassociation), [`InvalidGeoRestrictionParameter`](shapes-1.md#invalidgeorestrictionparameter), [`InvalidHeadersForS3Origin`](shapes-1.md#invalidheadersfors3origin), [`InvalidLambdaFunctionAssociation`](shapes-1.md#invalidlambdafunctionassociation), [`InvalidLocationCode`](shapes-1.md#invalidlocationcode), [`InvalidMinimumProtocolVersion`](shapes-1.md#invalidminimumprotocolversion), [`InvalidOrigin`](shapes-1.md#invalidorigin), [`InvalidOriginAccessControl`](shapes-1.md#invalidoriginaccesscontrol), [`InvalidOriginAccessIdentity`](shapes-1.md#invalidoriginaccessidentity), [`InvalidOriginKeepaliveTimeout`](shapes-1.md#invalidoriginkeepalivetimeout), [`InvalidOriginReadTimeout`](shapes-1.md#invalidoriginreadtimeout), [`InvalidProtocolSettings`](shapes-1.md#invalidprotocolsettings), [`InvalidQueryStringParameters`](shapes-1.md#invalidquerystringparameters), [`InvalidRelativePath`](shapes-1.md#invalidrelativepath), [`InvalidRequiredProtocol`](shapes-1.md#invalidrequiredprotocol), [`InvalidResponseCode`](shapes-1.md#invalidresponsecode), [`InvalidTagging`](shapes-1.md#invalidtagging), [`InvalidTTLOrder`](shapes-1.md#invalidttlorder), [`InvalidViewerCertificate`](shapes-1.md#invalidviewercertificate), [`InvalidWebACLId`](shapes-1.md#invalidwebaclid), [`MissingBody`](shapes-2.md#missingbody), [`NoSuchCachePolicy`](shapes-2.md#nosuchcachepolicy), [`NoSuchContinuousDeploymentPolicy`](shapes-2.md#nosuchcontinuousdeploymentpolicy), [`NoSuchFieldLevelEncryptionConfig`](shapes-2.md#nosuchfieldlevelencryptionconfig), [`NoSuchOrigin`](shapes-2.md#nosuchorigin), [`NoSuchOriginRequestPolicy`](shapes-2.md#nosuchoriginrequestpolicy), [`NoSuchRealtimeLogConfig`](shapes-2.md#nosuchrealtimelogconfig), [`NoSuchResponseHeadersPolicy`](shapes-2.md#nosuchresponseheaderspolicy), [`RealtimeLogConfigOwnerMismatch`](shapes-2.md#realtimelogconfigownermismatch), [`TooManyCacheBehaviors`](shapes-3.md#toomanycachebehaviors), [`TooManyCertificates`](shapes-3.md#toomanycertificates), [`TooManyCookieNamesInWhiteList`](shapes-3.md#toomanycookienamesinwhitelist), [`TooManyDistributionCNAMEs`](shapes-3.md#toomanydistributioncnames), [`TooManyDistributions`](shapes-3.md#toomanydistributions), [`TooManyDistributionsAssociatedToCachePolicy`](shapes-3.md#toomanydistributionsassociatedtocachepolicy), [`TooManyDistributionsAssociatedToFieldLevelEncryptionConfig`](shapes-3.md#toomanydistributionsassociatedtofieldlevelencryptionconfig), [`TooManyDistributionsAssociatedToKeyGroup`](shapes-3.md#toomanydistributionsassociatedtokeygroup), [`TooManyDistributionsAssociatedToOriginAccessControl`](shapes-3.md#toomanydistributionsassociatedtooriginaccesscontrol), [`TooManyDistributionsAssociatedToOriginRequestPolicy`](shapes-3.md#toomanydistributionsassociatedtooriginrequestpolicy), [`TooManyDistributionsAssociatedToResponseHeadersPolicy`](shapes-3.md#toomanydistributionsassociatedtoresponseheaderspolicy), [`TooManyDistributionsWithFunctionAssociations`](shapes-3.md#toomanydistributionswithfunctionassociations), [`TooManyDistributionsWithLambdaAssociations`](shapes-3.md#toomanydistributionswithlambdaassociations), [`TooManyDistributionsWithSingleFunctionARN`](shapes-3.md#toomanydistributionswithsinglefunctionarn), [`TooManyFunctionAssociations`](shapes-3.md#toomanyfunctionassociations), [`TooManyHeadersInForwardedValues`](shapes-3.md#toomanyheadersinforwardedvalues), [`TooManyKeyGroupsAssociatedToDistribution`](shapes-3.md#toomanykeygroupsassociatedtodistribution), [`TooManyLambdaFunctionAssociations`](shapes-3.md#toomanylambdafunctionassociations), [`TooManyOriginCustomHeaders`](shapes-3.md#toomanyorigincustomheaders), [`TooManyOriginGroupsPerDistribution`](shapes-3.md#toomanyorigingroupsperdistribution), [`TooManyOrigins`](shapes-3.md#toomanyorigins), [`TooManyQueryStringParameters`](shapes-3.md#toomanyquerystringparameters), [`TooManyTrustedSigners`](shapes-3.md#toomanytrustedsigners), [`TrustedKeyGroupDoesNotExist`](shapes-3.md#trustedkeygroupdoesnotexist), [`TrustedSignerDoesNotExist`](shapes-3.md#trustedsignerdoesnotexist)

### `CreateFieldLevelEncryptionConfig`

- Create a new field-level encryption configuration.
- HTTP: `POST /2020-05-31/field-level-encryption` (success 201)
- CLI: `aws cloudfront create-field-level-encryption-config`
- boto3: `create_field_level_encryption_config` (client `cloudfront`)
- IAM actions: `cloudfront:CreateFieldLevelEncryptionConfig`

Request (`CreateFieldLevelEncryptionConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FieldLevelEncryptionConfig` | [FieldLevelEncryptionConfig](shapes-2.md#fieldlevelencryptionconfig) | payload | yes |  | The request to create a new field-level encryption configuration. |

Response (`CreateFieldLevelEncryptionConfigResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FieldLevelEncryption` | [FieldLevelEncryption](shapes-2.md#fieldlevelencryption) | payload |  | Returned when you create a new field-level encryption configuration. |
| `Location` | string | header `Location` |  | The fully qualified URI of the new configuration resource just created. |
| `ETag` | string | header `ETag` |  | The current version of the field level encryption configuration. For example: `E2QWRUHAPOMQZL`. |

Errors: [`FieldLevelEncryptionConfigAlreadyExists`](shapes-1.md#fieldlevelencryptionconfigalreadyexists), [`InconsistentQuantities`](shapes-1.md#inconsistentquantities), [`InvalidArgument`](shapes-1.md#invalidargument), [`NoSuchFieldLevelEncryptionProfile`](shapes-2.md#nosuchfieldlevelencryptionprofile), [`QueryArgProfileEmpty`](shapes-2.md#queryargprofileempty), [`TooManyFieldLevelEncryptionConfigs`](shapes-3.md#toomanyfieldlevelencryptionconfigs), [`TooManyFieldLevelEncryptionContentTypeProfiles`](shapes-3.md#toomanyfieldlevelencryptioncontenttypeprofiles), [`TooManyFieldLevelEncryptionQueryArgProfiles`](shapes-3.md#toomanyfieldlevelencryptionqueryargprofiles)

### `CreateFieldLevelEncryptionProfile`

- Create a field-level encryption profile.
- HTTP: `POST /2020-05-31/field-level-encryption-profile` (success 201)
- CLI: `aws cloudfront create-field-level-encryption-profile`
- boto3: `create_field_level_encryption_profile` (client `cloudfront`)
- IAM actions: `cloudfront:CreateFieldLevelEncryptionProfile`

Request (`CreateFieldLevelEncryptionProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FieldLevelEncryptionProfileConfig` | [FieldLevelEncryptionProfileConfig](shapes-1.md#fieldlevelencryptionprofileconfig) | payload | yes |  | The request to create a field-level encryption profile. |

Response (`CreateFieldLevelEncryptionProfileResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FieldLevelEncryptionProfile` | [FieldLevelEncryptionProfile](shapes-1.md#fieldlevelencryptionprofile) | payload |  | Returned when you create a new field-level encryption profile. |
| `Location` | string | header `Location` |  | The fully qualified URI of the new profile resource just created. |
| `ETag` | string | header `ETag` |  | The current version of the field level encryption profile. For example: `E2QWRUHAPOMQZL`. |

Errors: [`FieldLevelEncryptionProfileAlreadyExists`](shapes-1.md#fieldlevelencryptionprofilealreadyexists), [`FieldLevelEncryptionProfileSizeExceeded`](shapes-1.md#fieldlevelencryptionprofilesizeexceeded), [`InconsistentQuantities`](shapes-1.md#inconsistentquantities), [`InvalidArgument`](shapes-1.md#invalidargument), [`NoSuchPublicKey`](shapes-2.md#nosuchpublickey), [`TooManyFieldLevelEncryptionEncryptionEntities`](shapes-3.md#toomanyfieldlevelencryptionencryptionentities), [`TooManyFieldLevelEncryptionFieldPatterns`](shapes-3.md#toomanyfieldlevelencryptionfieldpatterns), [`TooManyFieldLevelEncryptionProfiles`](shapes-3.md#toomanyfieldlevelencryptionprofiles)

### `CreateFunction`

- Creates a CloudFront function.<br>To create a function, you provide the function code and some configuration information about the function. The response contains an Amazon Resource Name (ARN) that uniquely identifies the function.<br>When you create a function, it's in the `DEVELOPMENT` stage. In this stage, you can test the function with `TestFunction`, and update it with `UpdateFunction`.<br>When you're ready to use your function with a CloudFront distribution, use `PublishFunction` to copy the function from the `DEVELOPMENT` stage to `LIVE`. When it's live, you can attach the function to a distribution's cache behavior, using the function's ARN.
- HTTP: `POST /2020-05-31/function` (success 201)
- CLI: `aws cloudfront create-function`
- boto3: `create_function` (client `cloudfront`)
- IAM actions: `cloudfront:CreateFunction`, `cloudfront:TagResource`

Request (`CreateFunctionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | length 1..64; pattern `^[a-zA-Z0-9-_]{1,64}$` | A name to identify the function. |
| `FunctionConfig` | [FunctionConfig](shapes-2.md#functionconfig) | body | yes |  | Configuration information about the function, including an optional comment and the function's runtime. |
| `FunctionCode` | blob | body | yes | length 1..40960; sensitive | The function code. For more information about writing a CloudFront function, see [Writing function code for CloudFront Functions](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/writing-function-code.html) in the Amazon CloudFront Developer Guide. |
| `Tags` | [Tags](shapes-3.md#tags) | body | no |  |  |

Response (`CreateFunctionResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FunctionSummary` | [FunctionSummary](shapes-2.md#functionsummary) | payload |  | Contains configuration information and metadata about a CloudFront function. |
| `Location` | string | header `Location` |  | The URL of the CloudFront function. Use the URL to manage the function with the CloudFront API. |
| `ETag` | string | header `ETag` |  | The version identifier for the current version of the CloudFront function. |

Errors: [`FunctionAlreadyExists`](shapes-1.md#functionalreadyexists), [`FunctionSizeLimitExceeded`](shapes-1.md#functionsizelimitexceeded), [`InvalidArgument`](shapes-1.md#invalidargument), [`TooManyFunctions`](shapes-3.md#toomanyfunctions), [`UnsupportedOperation`](shapes-3.md#unsupportedoperation)

Example from the model (`smithy.api#examples` of `CreateFunction`, lines 6055-6100 of the model file, verbatim): To create a function

```json
          {
            "title": "To create a function",
            "documentation": "Use the following command to create a function.",
            "input": {
              "Name": "my-function-name",
              "FunctionConfig": {
                "Comment": "my-function-comment",
                "Runtime": "cloudfront-js-2.0",
                "KeyValueStoreAssociations": {
                  "Quantity": 1,
                  "Items": [
                    {
                      "KeyValueStoreARN": "arn:aws:cloudfront::123456789012:key-value-store/54947df8-0e9e-4471-a2f9-9af509fb5889"
                    }
                  ]
                }
              },
              "FunctionCode": "function-code.js"
            },
            "output": {
              "FunctionSummary": {
                "Name": "my-function-name",
                "Status": "UNPUBLISHED",
                "FunctionConfig": {
                  "Comment": "my-function-comment",
                  "Runtime": "cloudfront-js-2.0",
                  "KeyValueStoreAssociations": {
                    "Quantity": 1,
                    "Items": [
                      {
                        "KeyValueStoreARN": "arn:aws:cloudfront::123456789012:key-value-store/54947df8-0e9e-4471-a2f9-9af509fb5889"
                      }
                    ]
                  }
                },
                "FunctionMetadata": {
                  "FunctionARN": "arn:aws:cloudfront::123456789012:function/my-function-name",
                  "Stage": "DEVELOPMENT",
                  "CreatedTime": "2023-11-07T19:53:50.334Z",
                  "LastModifiedTime": "2023-11-07T19:53:50.334Z"
                }
              },
              "Location": "https://cloudfront.amazonaws.com/2020-05-31/function/arn:aws:cloudfront::123456789012:function/my-function-name",
              "ETag": "ETVPDKIKX0DER"
            }
          }
```

### `CreateInvalidation`

- Create a new invalidation. For more information, see [Invalidating files](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Invalidation.html) in the Amazon CloudFront Developer Guide.
- HTTP: `POST /2020-05-31/distribution/{DistributionId}/invalidation` (success 201)
- CLI: `aws cloudfront create-invalidation`
- boto3: `create_invalidation` (client `cloudfront`)
- IAM actions: `cloudfront:CreateInvalidation`

Request (`CreateInvalidationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DistributionId` | string | uri | yes |  | The distribution's id. |
| `InvalidationBatch` | [InvalidationBatch](shapes-2.md#invalidationbatch) | payload | yes |  | The batch information for the invalidation. |

Response (`CreateInvalidationResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Location` | string | header `Location` |  | The fully qualified URI of the distribution and invalidation batch request, including the `Invalidation ID`. |
| `Invalidation` | [Invalidation](shapes-2.md#invalidation) | payload |  | The invalidation's information. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`BatchTooLarge`](shapes-1.md#batchtoolarge), [`InconsistentQuantities`](shapes-1.md#inconsistentquantities), [`InvalidArgument`](shapes-1.md#invalidargument), [`MissingBody`](shapes-2.md#missingbody), [`NoSuchDistribution`](shapes-2.md#nosuchdistribution), [`TooManyInvalidationsInProgress`](shapes-3.md#toomanyinvalidationsinprogress)

### `CreateInvalidationForDistributionTenant`

- Creates an invalidation for a distribution tenant. For more information, see [Invalidating files](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Invalidation.html) in the Amazon CloudFront Developer Guide.
- HTTP: `POST /2020-05-31/distribution-tenant/{Id}/invalidation` (success 201)
- CLI: `aws cloudfront create-invalidation-for-distribution-tenant`
- boto3: `create_invalidation_for_distribution_tenant` (client `cloudfront`)
- IAM actions: `cloudfront:CreateInvalidationForDistributionTenant`

Request (`CreateInvalidationForDistributionTenantRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The ID of the distribution tenant. |
| `InvalidationBatch` | [InvalidationBatch](shapes-2.md#invalidationbatch) | payload | yes |  |  |

Response (`CreateInvalidationForDistributionTenantResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Location` | string | header `Location` |  | The location for the invalidation. |
| `Invalidation` | [Invalidation](shapes-2.md#invalidation) | payload |  |  |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`BatchTooLarge`](shapes-1.md#batchtoolarge), [`EntityNotFound`](shapes-1.md#entitynotfound), [`InconsistentQuantities`](shapes-1.md#inconsistentquantities), [`InvalidArgument`](shapes-1.md#invalidargument), [`MissingBody`](shapes-2.md#missingbody), [`TooManyInvalidationsInProgress`](shapes-3.md#toomanyinvalidationsinprogress)

### `CreateKeyGroup`

- Creates a key group that you can use with [CloudFront signed URLs and signed cookies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/PrivateContent.html).<br>To create a key group, you must specify at least one public key for the key group. After you create a key group, you can reference it from one or more cache behaviors. When you reference a key group in a cache behavior, CloudFront requires signed URLs or signed cookies for all requests that match the cache behavior. The URLs or cookies must be signed with a private key whose corresponding public key is in the key group. The signed URL or cookie contains information about which public key CloudFront should use to verify the signature. For more information, see [Serving private content](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/PrivateContent.html) in the Amazon CloudFront Developer Guide.
- HTTP: `POST /2020-05-31/key-group` (success 201)
- CLI: `aws cloudfront create-key-group`
- boto3: `create_key_group` (client `cloudfront`)
- IAM actions: `cloudfront:CreateKeyGroup`

Request (`CreateKeyGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `KeyGroupConfig` | [KeyGroupConfig](shapes-1.md#keygroupconfig) | payload | yes |  | A key group configuration. |

Response (`CreateKeyGroupResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `KeyGroup` | [KeyGroup](shapes-1.md#keygroup) | payload |  | The key group that was just created. |
| `Location` | string | header `Location` |  | The URL of the key group. |
| `ETag` | string | header `ETag` |  | The identifier for this version of the key group. |

Errors: [`InvalidArgument`](shapes-1.md#invalidargument), [`KeyGroupAlreadyExists`](shapes-1.md#keygroupalreadyexists), [`TooManyKeyGroups`](shapes-3.md#toomanykeygroups), [`TooManyPublicKeysInKeyGroup`](shapes-3.md#toomanypublickeysinkeygroup)

### `CreateKeyValueStore`

- Specifies the key value store resource to add to your account. In your account, the key value store names must be unique. You can also import key value store data in JSON format from an S3 bucket by providing a valid `ImportSource` that you own.
- HTTP: `POST /2020-05-31/key-value-store` (success 201)
- CLI: `aws cloudfront create-key-value-store`
- boto3: `create_key_value_store` (client `cloudfront`)
- IAM actions: `cloudfront:CreateKeyValueStore`, `cloudfront:TagResource`

Request (`CreateKeyValueStoreRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | length 1..64; pattern `^[a-zA-Z0-9-_]{1,64}$` | The name of the key value store. The minimum length is 1 character and the maximum length is 64 characters. |
| `Comment` | string | body | no | length 0..128 | The comment of the key value store. |
| `ImportSource` | [ImportSource](shapes-1.md#importsource) | body | no |  | The S3 bucket that provides the source for the import. The source must be in a valid JSON format. |
| `Tags` | [Tags](shapes-3.md#tags) | body | no |  |  |

Response (`CreateKeyValueStoreResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `KeyValueStore` | [KeyValueStore](shapes-2.md#keyvaluestore) | payload |  | The resulting key value store. |
| `ETag` | string | header `ETag` |  | The `ETag` in the resulting key value store. |
| `Location` | string | header `Location` |  | The location of the resulting key value store. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityAlreadyExists`](shapes-1.md#entityalreadyexists), [`EntityLimitExceeded`](shapes-1.md#entitylimitexceeded), [`EntitySizeLimitExceeded`](shapes-1.md#entitysizelimitexceeded), [`InvalidArgument`](shapes-1.md#invalidargument), [`UnsupportedOperation`](shapes-3.md#unsupportedoperation)

Example from the model (`smithy.api#examples` of `CreateKeyValueStore`, lines 6452-6475 of the model file, verbatim): To create a KeyValueStore

```json
          {
            "title": "To create a KeyValueStore",
            "documentation": "Use the following command to create a KeyValueStore.",
            "input": {
              "Name": "my-keyvaluestore-name",
              "Comment": "my-key-valuestore-comment",
              "ImportSource": {
                "SourceType": "S3",
                "SourceARN": "arn:aws:s3:::amzn-s3-demo-bucket/validJSON.json"
              }
            },
            "output": {
              "KeyValueStore": {
                "Name": "my-keyvaluestore-name",
                "Id": "54947df8-0e9e-4471-a2f9-9af509fb5889",
                "Comment": "my-key-valuestore-comment",
                "ARN": "arn:aws:cloudfront::123456789012:key-value-store/54947df8-0e9e-4471-a2f9-9af509fb5889",
                "Status": "PROVISIONING",
                "LastModifiedTime": "2023-11-07T18:15:52.042Z"
              },
              "ETag": "ETVPDKIKX0DER",
              "Location": "https://cloudfront.amazonaws.com/2020-05-31/key-value-store/arn:aws:cloudfront::123456789012:key-value-store/54947df8-0e9e-4471-a2f9-9af509fb5889"
            }
          }
```

### `CreateMonitoringSubscription`

- Enables or disables additional Amazon CloudWatch metrics for the specified CloudFront distribution. The additional metrics incur an additional cost.<br>For more information, see [Viewing additional CloudFront distribution metrics](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/viewing-cloudfront-metrics.html#monitoring-console.distributions-additional) in the Amazon CloudFront Developer Guide.
- HTTP: `POST /2020-05-31/distributions/{DistributionId}/monitoring-subscription` (success 200)
- CLI: `aws cloudfront create-monitoring-subscription`
- boto3: `create_monitoring_subscription` (client `cloudfront`)
- IAM actions: `cloudfront:CreateMonitoringSubscription`

Request (`CreateMonitoringSubscriptionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DistributionId` | string | uri | yes |  | The ID of the distribution that you are enabling metrics for. |
| `MonitoringSubscription` | [MonitoringSubscription](shapes-2.md#monitoringsubscription) | payload | yes |  | A monitoring subscription. This structure contains information about whether additional CloudWatch metrics are enabled for a given CloudFront distribution. |

Response (`CreateMonitoringSubscriptionResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `MonitoringSubscription` | [MonitoringSubscription](shapes-2.md#monitoringsubscription) | payload |  | A monitoring subscription. This structure contains information about whether additional CloudWatch metrics are enabled for a given CloudFront distribution. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`MonitoringSubscriptionAlreadyExists`](shapes-2.md#monitoringsubscriptionalreadyexists), [`NoSuchDistribution`](shapes-2.md#nosuchdistribution), [`UnsupportedOperation`](shapes-3.md#unsupportedoperation)

### `CreateOriginAccessControl`

- Creates a new origin access control in CloudFront. After you create an origin access control, you can add it to an origin in a CloudFront distribution so that CloudFront sends authenticated (signed) requests to the origin.<br>This makes it possible to block public access to the origin, allowing viewers (users) to access the origin's content only through CloudFront.<br>For more information about using a CloudFront origin access control, see [Restricting access to an Amazon Web Services origin](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-restricting-access-to-origin.html) in the Amazon CloudFront Developer Guide.
- HTTP: `POST /2020-05-31/origin-access-control` (success 201)
- CLI: `aws cloudfront create-origin-access-control`
- boto3: `create_origin_access_control` (client `cloudfront`)
- IAM actions: `cloudfront:CreateOriginAccessControl`

Request (`CreateOriginAccessControlRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `OriginAccessControlConfig` | [OriginAccessControlConfig](shapes-2.md#originaccesscontrolconfig) | payload | yes |  | Contains the origin access control. |

Response (`CreateOriginAccessControlResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `OriginAccessControl` | [OriginAccessControl](shapes-2.md#originaccesscontrol) | payload |  | Contains an origin access control. |
| `Location` | string | header `Location` |  | The URL of the origin access control. |
| `ETag` | string | header `ETag` |  | The version identifier for the current version of the origin access control. |

Errors: [`InvalidArgument`](shapes-1.md#invalidargument), [`OriginAccessControlAlreadyExists`](shapes-2.md#originaccesscontrolalreadyexists), [`TooManyOriginAccessControls`](shapes-3.md#toomanyoriginaccesscontrols)

### `CreateOriginRequestPolicy`

- Creates an origin request policy.<br>After you create an origin request policy, you can attach it to one or more cache behaviors. When it's attached to a cache behavior, the origin request policy determines the values that CloudFront includes in requests that it sends to the origin. Each request that CloudFront sends to the origin includes the following:<br>- The request body and the URL path (without the domain name) from the viewer request.<br>- The headers that CloudFront automatically includes in every origin request, including `Host`, `User-Agent`, and `X-Amz-Cf-Id`.<br>- All HTTP headers, cookies, and URL query strings that are specified in the cache policy or the origin request policy. These can include items from the viewer request and, in the case of headers, additional ones that are added by CloudFront.<br>CloudFront sends a request when it can't find a valid object in its cache that matches the request. If you want to send values to the origin and also include them in the cache key, use `CachePolicy`.<br>For more information about origin request policies, see [Controlling origin requests](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/controlling-origin-requests.html) in the Amazon CloudFront Developer Guide.
- HTTP: `POST /2020-05-31/origin-request-policy` (success 201)
- CLI: `aws cloudfront create-origin-request-policy`
- boto3: `create_origin_request_policy` (client `cloudfront`)
- IAM actions: `cloudfront:CreateOriginRequestPolicy`

Request (`CreateOriginRequestPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `OriginRequestPolicyConfig` | [OriginRequestPolicyConfig](shapes-2.md#originrequestpolicyconfig) | payload | yes |  | An origin request policy configuration. |

Response (`CreateOriginRequestPolicyResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `OriginRequestPolicy` | [OriginRequestPolicy](shapes-2.md#originrequestpolicy) | payload |  | An origin request policy. |
| `Location` | string | header `Location` |  | The fully qualified URI of the origin request policy just created. |
| `ETag` | string | header `ETag` |  | The current version of the origin request policy. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`InconsistentQuantities`](shapes-1.md#inconsistentquantities), [`InvalidArgument`](shapes-1.md#invalidargument), [`OriginRequestPolicyAlreadyExists`](shapes-2.md#originrequestpolicyalreadyexists), [`TooManyCookiesInOriginRequestPolicy`](shapes-3.md#toomanycookiesinoriginrequestpolicy), [`TooManyHeadersInOriginRequestPolicy`](shapes-3.md#toomanyheadersinoriginrequestpolicy), [`TooManyOriginRequestPolicies`](shapes-3.md#toomanyoriginrequestpolicies), [`TooManyQueryStringsInOriginRequestPolicy`](shapes-3.md#toomanyquerystringsinoriginrequestpolicy)

### `CreatePublicKey`

- Uploads a public key to CloudFront that you can use with [signed URLs and signed cookies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/PrivateContent.html), or with [field-level encryption](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/field-level-encryption.html).
- HTTP: `POST /2020-05-31/public-key` (success 201)
- CLI: `aws cloudfront create-public-key`
- boto3: `create_public_key` (client `cloudfront`)
- IAM actions: `cloudfront:CreatePublicKey`

Request (`CreatePublicKeyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PublicKeyConfig` | [PublicKeyConfig](shapes-2.md#publickeyconfig) | payload | yes |  | A CloudFront public key configuration. |

Response (`CreatePublicKeyResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PublicKey` | [PublicKey](shapes-2.md#publickey) | payload |  | The public key. |
| `Location` | string | header `Location` |  | The URL of the public key. |
| `ETag` | string | header `ETag` |  | The identifier for this version of the public key. |

Errors: [`InvalidArgument`](shapes-1.md#invalidargument), [`PublicKeyAlreadyExists`](shapes-2.md#publickeyalreadyexists), [`TooManyPublicKeys`](shapes-3.md#toomanypublickeys)

### `CreateRealtimeLogConfig`

- Creates a real-time log configuration.<br>After you create a real-time log configuration, you can attach it to one or more cache behaviors to send real-time log data to the specified Amazon Kinesis data stream.<br>For more information about real-time log configurations, see [Real-time logs](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/real-time-logs.html) in the Amazon CloudFront Developer Guide.
- HTTP: `POST /2020-05-31/realtime-log-config` (success 201)
- CLI: `aws cloudfront create-realtime-log-config`
- boto3: `create_realtime_log_config` (client `cloudfront`)
- IAM actions: `cloudfront:CreateRealtimeLogConfig`, `iam:PassRole`

Request (`CreateRealtimeLogConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EndPoints` | list<[EndPoint](shapes-2.md#endpoint)> | body | yes |  | Contains information about the Amazon Kinesis data stream where you are sending real-time log data. |
| `Fields` | list<string> | body | yes |  | A list of fields to include in each real-time log record.<br>For more information about fields, see [Real-time log configuration fields](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/real-time-logs.html#understand-real-time-log-config-fields) in the Amazon CloudFront Developer Guide. |
| `Name` | string | body | yes |  | A unique name to identify this real-time log configuration. |
| `SamplingRate` | long | body | yes |  | The sampling rate for this real-time log configuration. You can specify a whole number between 1 and 100 (inclusive) to determine the percentage of viewer requests that are represented in the real-time log data. |

Response (`CreateRealtimeLogConfigResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RealtimeLogConfig` | [RealtimeLogConfig](shapes-2.md#realtimelogconfig) | body |  | A real-time log configuration. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`InvalidArgument`](shapes-1.md#invalidargument), [`RealtimeLogConfigAlreadyExists`](shapes-2.md#realtimelogconfigalreadyexists), [`TooManyRealtimeLogConfigs`](shapes-3.md#toomanyrealtimelogconfigs)

### `CreateResponseHeadersPolicy`

- Creates a response headers policy.<br>A response headers policy contains information about a set of HTTP headers. To create a response headers policy, you provide some metadata about the policy and a set of configurations that specify the headers.<br>After you create a response headers policy, you can use its ID to attach it to one or more cache behaviors in a CloudFront distribution. When it's attached to a cache behavior, the response headers policy affects the HTTP headers that CloudFront includes in HTTP responses to requests that match the cache behavior. CloudFront adds or removes response headers according to the configuration of the response headers policy.<br>For more information, see [Adding or removing HTTP headers in CloudFront responses](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/modifying-response-headers.html) in the Amazon CloudFront Developer Guide.
- HTTP: `POST /2020-05-31/response-headers-policy` (success 201)
- CLI: `aws cloudfront create-response-headers-policy`
- boto3: `create_response_headers_policy` (client `cloudfront`)
- IAM actions: `cloudfront:CreateResponseHeadersPolicy`

Request (`CreateResponseHeadersPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResponseHeadersPolicyConfig` | [ResponseHeadersPolicyConfig](shapes-2.md#responseheaderspolicyconfig) | payload | yes |  | Contains metadata about the response headers policy, and a set of configurations that specify the HTTP headers. |

Response (`CreateResponseHeadersPolicyResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ResponseHeadersPolicy` | [ResponseHeadersPolicy](shapes-2.md#responseheaderspolicy) | payload |  | Contains a response headers policy. |
| `Location` | string | header `Location` |  | The URL of the response headers policy. |
| `ETag` | string | header `ETag` |  | The version identifier for the current version of the response headers policy. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`InconsistentQuantities`](shapes-1.md#inconsistentquantities), [`InvalidArgument`](shapes-1.md#invalidargument), [`ResponseHeadersPolicyAlreadyExists`](shapes-2.md#responseheaderspolicyalreadyexists), [`TooLongCSPInResponseHeadersPolicy`](shapes-3.md#toolongcspinresponseheaderspolicy), [`TooManyCustomHeadersInResponseHeadersPolicy`](shapes-3.md#toomanycustomheadersinresponseheaderspolicy), [`TooManyRemoveHeadersInResponseHeadersPolicy`](shapes-3.md#toomanyremoveheadersinresponseheaderspolicy), [`TooManyResponseHeadersPolicies`](shapes-3.md#toomanyresponseheaderspolicies)

### `CreateStreamingDistribution`

- This API is deprecated. Amazon CloudFront is deprecating real-time messaging protocol (RTMP) distributions on December 31, 2020. For more information, [read the announcement](http://forums.aws.amazon.com/ann.jspa?annID=7356) on the Amazon CloudFront discussion forum.
- HTTP: `POST /2020-05-31/streaming-distribution` (success 201)
- CLI: `aws cloudfront create-streaming-distribution`
- boto3: `create_streaming_distribution` (client `cloudfront`)
- IAM actions: `cloudfront:CreateStreamingDistribution`

Request (`CreateStreamingDistributionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `StreamingDistributionConfig` | [StreamingDistributionConfig](shapes-3.md#streamingdistributionconfig) | payload | yes |  | The streaming distribution's configuration information. |

Response (`CreateStreamingDistributionResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `StreamingDistribution` | [StreamingDistribution](shapes-3.md#streamingdistribution) | payload |  | The streaming distribution's information. |
| `Location` | string | header `Location` |  | The fully qualified URI of the new streaming distribution resource just created. |
| `ETag` | string | header `ETag` |  | The current version of the streaming distribution created. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`CNAMEAlreadyExists`](shapes-1.md#cnamealreadyexists), [`InconsistentQuantities`](shapes-1.md#inconsistentquantities), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidOrigin`](shapes-1.md#invalidorigin), [`InvalidOriginAccessControl`](shapes-1.md#invalidoriginaccesscontrol), [`InvalidOriginAccessIdentity`](shapes-1.md#invalidoriginaccessidentity), [`MissingBody`](shapes-2.md#missingbody), [`StreamingDistributionAlreadyExists`](shapes-3.md#streamingdistributionalreadyexists), [`TooManyStreamingDistributionCNAMEs`](shapes-3.md#toomanystreamingdistributioncnames), [`TooManyStreamingDistributions`](shapes-3.md#toomanystreamingdistributions), [`TooManyTrustedSigners`](shapes-3.md#toomanytrustedsigners), [`TrustedSignerDoesNotExist`](shapes-3.md#trustedsignerdoesnotexist)

### `CreateStreamingDistributionWithTags`

- This API is deprecated. Amazon CloudFront is deprecating real-time messaging protocol (RTMP) distributions on December 31, 2020. For more information, [read the announcement](http://forums.aws.amazon.com/ann.jspa?annID=7356) on the Amazon CloudFront discussion forum.
- HTTP: `POST /2020-05-31/streaming-distribution?WithTags` (success 201)
- CLI: `aws cloudfront create-streaming-distribution-with-tags`
- boto3: `create_streaming_distribution_with_tags` (client `cloudfront`)
- IAM actions: `cloudfront:CreateStreamingDistributionWithTags`

Request (`CreateStreamingDistributionWithTagsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `StreamingDistributionConfigWithTags` | [StreamingDistributionConfigWithTags](shapes-3.md#streamingdistributionconfigwithtags) | payload | yes |  | The streaming distribution's configuration information. |

Response (`CreateStreamingDistributionWithTagsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `StreamingDistribution` | [StreamingDistribution](shapes-3.md#streamingdistribution) | payload |  | The streaming distribution's information. |
| `Location` | string | header `Location` |  | The fully qualified URI of the new streaming distribution resource just created. |
| `ETag` | string | header `ETag` |  | The current version of the distribution created. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`CNAMEAlreadyExists`](shapes-1.md#cnamealreadyexists), [`InconsistentQuantities`](shapes-1.md#inconsistentquantities), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidOrigin`](shapes-1.md#invalidorigin), [`InvalidOriginAccessControl`](shapes-1.md#invalidoriginaccesscontrol), [`InvalidOriginAccessIdentity`](shapes-1.md#invalidoriginaccessidentity), [`InvalidTagging`](shapes-1.md#invalidtagging), [`MissingBody`](shapes-2.md#missingbody), [`StreamingDistributionAlreadyExists`](shapes-3.md#streamingdistributionalreadyexists), [`TooManyStreamingDistributionCNAMEs`](shapes-3.md#toomanystreamingdistributioncnames), [`TooManyStreamingDistributions`](shapes-3.md#toomanystreamingdistributions), [`TooManyTrustedSigners`](shapes-3.md#toomanytrustedsigners), [`TrustedSignerDoesNotExist`](shapes-3.md#trustedsignerdoesnotexist)

### `CreateTrustStore`

- Creates a trust store.
- HTTP: `POST /2020-05-31/trust-store` (success 201)
- CLI: `aws cloudfront create-trust-store`
- boto3: `create_trust_store` (client `cloudfront`)
- IAM actions: `cloudfront:CreateTrustStore`, `cloudfront:TagResource`

Request (`CreateTrustStoreRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes |  | A name for the trust store. |
| `CaCertificatesBundleSource` | [CaCertificatesBundleSource](shapes-1.md#cacertificatesbundlesource) | body | yes |  | The CA certificates bundle source for the trust store. |
| `UseClientCertificateOCSPEndpoint` | boolean | body | no |  | A Boolean that determines whether to use the CA certificate's OCSP endpoint to check certificate revocation status. |
| `Tags` | [Tags](shapes-3.md#tags) | body | no |  |  |

Response (`CreateTrustStoreResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TrustStore` | [TrustStore](shapes-3.md#truststore) | payload |  | The trust store. |
| `ETag` | string | header `ETag` |  | The version identifier for the current version of the trust store. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityAlreadyExists`](shapes-1.md#entityalreadyexists), [`EntityLimitExceeded`](shapes-1.md#entitylimitexceeded), [`EntityNotFound`](shapes-1.md#entitynotfound), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidTagging`](shapes-1.md#invalidtagging)

### `CreateVpcOrigin`

- Create an Amazon CloudFront VPC origin.
- HTTP: `POST /2020-05-31/vpc-origin` (success 202)
- CLI: `aws cloudfront create-vpc-origin`
- boto3: `create_vpc_origin` (client `cloudfront`)
- IAM actions: `cloudfront:CreateVpcOrigin`, `cloudfront:TagResource`

Request (`CreateVpcOriginRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `VpcOriginEndpointConfig` | [VpcOriginEndpointConfig](shapes-3.md#vpcoriginendpointconfig) | body | yes |  | The VPC origin endpoint configuration. |
| `Tags` | [Tags](shapes-3.md#tags) | body | no |  |  |

Response (`CreateVpcOriginResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `VpcOrigin` | [VpcOrigin](shapes-3.md#vpcorigin) | payload |  | The VPC origin. |
| `Location` | string | header `Location` |  | The VPC origin location. |
| `ETag` | string | header `ETag` |  | The VPC origin ETag. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityAlreadyExists`](shapes-1.md#entityalreadyexists), [`EntityLimitExceeded`](shapes-1.md#entitylimitexceeded), [`InconsistentQuantities`](shapes-1.md#inconsistentquantities), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidTagging`](shapes-1.md#invalidtagging), [`UnsupportedOperation`](shapes-3.md#unsupportedoperation)

Example from the model (`smithy.api#examples` of `CreateVpcOrigin`, lines 7360-7404 of the model file, verbatim): To create a VPC origin

```json
          {
            "title": "To create a VPC origin",
            "documentation": "The following command creates a VPC origin:",
            "input": {
              "VpcOriginEndpointConfig": {
                "Name": "my-vpcorigin-name",
                "Arn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/app/my-alb-us-west-2/e6aa5c7d26415c6d",
                "HTTPPort": 80,
                "HTTPSPort": 443,
                "OriginProtocolPolicy": "match-viewer",
                "OriginSslProtocols": {
                  "Quantity": 2,
                  "Items": [
                    "TLSv1.1",
                    "TLSv1.2"
                  ]
                }
              }
            },
            "output": {
              "VpcOrigin": {
                "Status": "Deploying",
                "VpcOriginEndpointConfig": {
                  "Name": "my-vpcorigin-name",
                  "OriginSslProtocols": {
                    "Items": [
                      "TLSv1.1",
                      "TLSv1.2"
                    ],
                    "Quantity": 2
                  },
                  "OriginProtocolPolicy": "match-viewer",
                  "HTTPPort": 80,
                  "HTTPSPort": 443,
                  "Arn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/app/my-alb-us-west-2/e6aa5c7d26415c6d"
                },
                "CreatedTime": "2024-10-15T17:19:42.318Z",
                "LastModifiedTime": "2024-10-15T17:19:42.318Z",
                "Id": "vo_BQwjxxQxjCaBcQLzJUFkDM",
                "Arn": "arn:aws:cloudfront::123456789012:vpcorigin/vo_BQwjxxQxjCaBcQLzJUFkDM"
              },
              "ETag": "E23ZP02F085DFQ",
              "Location": "https://cloudfront.amazonaws.com/2020-05-31/vpc-origin/vo_BQwjxxQxjCaBcQLzJUFkDM"
            }
          }
```

### `DeleteAnycastIpList`

- Deletes an Anycast static IP list.
- HTTP: `DELETE /2020-05-31/anycast-ip-list/{Id}` (success 204)
- CLI: `aws cloudfront delete-anycast-ip-list`
- boto3: `delete_anycast_ip_list` (client `cloudfront`)
- IAM actions: `cloudfront:DeleteAnycastIpList`

Request (`DeleteAnycastIpListRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The ID of the Anycast static IP list. |
| `IfMatch` | string | header `If-Match` | yes |  | The current version (`ETag` value) of the Anycast static IP list that you are deleting. |

Response: none

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`CannotDeleteEntityWhileInUse`](shapes-1.md#cannotdeleteentitywhileinuse), [`EntityNotFound`](shapes-1.md#entitynotfound), [`IllegalDelete`](shapes-1.md#illegaldelete), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`PreconditionFailed`](shapes-2.md#preconditionfailed), [`UnsupportedOperation`](shapes-3.md#unsupportedoperation)

### `DeleteCachePolicy`

- Deletes a cache policy.<br>You cannot delete a cache policy if it's attached to a cache behavior. First update your distributions to remove the cache policy from all cache behaviors, then delete the cache policy.<br>To delete a cache policy, you must provide the policy's identifier and version. To get these values, you can use `ListCachePolicies` or `GetCachePolicy`.
- HTTP: `DELETE /2020-05-31/cache-policy/{Id}` (success 204)
- CLI: `aws cloudfront delete-cache-policy`
- boto3: `delete_cache_policy` (client `cloudfront`)
- IAM actions: `cloudfront:DeleteCachePolicy`

Request (`DeleteCachePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The unique identifier for the cache policy that you are deleting. To get the identifier, you can use `ListCachePolicies`. |
| `IfMatch` | string | header `If-Match` | no |  | The version of the cache policy that you are deleting. The version is the cache policy's `ETag` value, which you can get using `ListCachePolicies`, `GetCachePolicy`, or `GetCachePolicyConfig`. |

Response: none

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`CachePolicyInUse`](shapes-1.md#cachepolicyinuse), [`IllegalDelete`](shapes-1.md#illegaldelete), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`NoSuchCachePolicy`](shapes-2.md#nosuchcachepolicy), [`PreconditionFailed`](shapes-2.md#preconditionfailed)

### `DeleteCloudFrontOriginAccessIdentity`

- Delete an origin access identity.
- HTTP: `DELETE /2020-05-31/origin-access-identity/cloudfront/{Id}` (success 204)
- CLI: `aws cloudfront delete-cloud-front-origin-access-identity`
- boto3: `delete_cloud_front_origin_access_identity` (client `cloudfront`)
- IAM actions: `cloudfront:DeleteCloudFrontOriginAccessIdentity`

Request (`DeleteCloudFrontOriginAccessIdentityRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The origin access identity's ID. |
| `IfMatch` | string | header `If-Match` | no |  | The value of the `ETag` header you received from a previous `GET` or `PUT` request. For example: `E2QWRUHAPOMQZL`. |

Response: none

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`CloudFrontOriginAccessIdentityInUse`](shapes-1.md#cloudfrontoriginaccessidentityinuse), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`NoSuchCloudFrontOriginAccessIdentity`](shapes-2.md#nosuchcloudfrontoriginaccessidentity), [`PreconditionFailed`](shapes-2.md#preconditionfailed)

### `DeleteConnectionFunction`

- Deletes a connection function.
- HTTP: `DELETE /2020-05-31/connection-function/{Id}` (success 204)
- CLI: `aws cloudfront delete-connection-function`
- boto3: `delete_connection_function` (client `cloudfront`)
- IAM actions: `cloudfront:DeleteConnectionFunction`

Request (`DeleteConnectionFunctionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes | length 1..64 | The connection function's ID. |
| `IfMatch` | string | header `If-Match` | yes |  | The current version (`ETag` value) of the connection function you are deleting. |

Response: none

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`CannotDeleteEntityWhileInUse`](shapes-1.md#cannotdeleteentitywhileinuse), [`EntityNotFound`](shapes-1.md#entitynotfound), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`PreconditionFailed`](shapes-2.md#preconditionfailed), [`UnsupportedOperation`](shapes-3.md#unsupportedoperation)

### `DeleteConnectionGroup`

- Deletes a connection group.
- HTTP: `DELETE /2020-05-31/connection-group/{Id}` (success 204)
- CLI: `aws cloudfront delete-connection-group`
- boto3: `delete_connection_group` (client `cloudfront`)
- IAM actions: `cloudfront:DeleteConnectionGroup`

Request (`DeleteConnectionGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The ID of the connection group to delete. |
| `IfMatch` | string | header `If-Match` | yes |  | The value of the `ETag` header that you received when retrieving the connection group to delete. |

Response: none

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`CannotDeleteEntityWhileInUse`](shapes-1.md#cannotdeleteentitywhileinuse), [`EntityNotFound`](shapes-1.md#entitynotfound), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`PreconditionFailed`](shapes-2.md#preconditionfailed), [`ResourceNotDisabled`](shapes-2.md#resourcenotdisabled)

### `DeleteContinuousDeploymentPolicy`

- Deletes a continuous deployment policy.<br>You cannot delete a continuous deployment policy that's attached to a primary distribution. First update your distribution to remove the continuous deployment policy, then you can delete the policy.
- HTTP: `DELETE /2020-05-31/continuous-deployment-policy/{Id}` (success 204)
- CLI: `aws cloudfront delete-continuous-deployment-policy`
- boto3: `delete_continuous_deployment_policy` (client `cloudfront`)
- IAM actions: `cloudfront:DeleteContinuousDeploymentPolicy`

Request (`DeleteContinuousDeploymentPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The identifier of the continuous deployment policy that you are deleting. |
| `IfMatch` | string | header `If-Match` | no |  | The current version (`ETag` value) of the continuous deployment policy that you are deleting. |

Response: none

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`ContinuousDeploymentPolicyInUse`](shapes-1.md#continuousdeploymentpolicyinuse), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`NoSuchContinuousDeploymentPolicy`](shapes-2.md#nosuchcontinuousdeploymentpolicy), [`PreconditionFailed`](shapes-2.md#preconditionfailed)

### `DeleteDistribution`

- Delete a distribution.<br>Important:<br>Before you can delete a distribution, you must disable it, which requires permission to update the distribution. Once deleted, a distribution cannot be recovered.
- HTTP: `DELETE /2020-05-31/distribution/{Id}` (success 204)
- CLI: `aws cloudfront delete-distribution`
- boto3: `delete_distribution` (client `cloudfront`)
- IAM actions: `cloudfront:DeleteDistribution`

Request (`DeleteDistributionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The distribution ID. |
| `IfMatch` | string | header `If-Match` | no |  | The value of the `ETag` header that you received when you disabled the distribution. For example: `E2QWRUHAPOMQZL`. |

Response: none

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`DistributionNotDisabled`](shapes-1.md#distributionnotdisabled), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`NoSuchDistribution`](shapes-2.md#nosuchdistribution), [`PreconditionFailed`](shapes-2.md#preconditionfailed), [`ResourceInUse`](shapes-2.md#resourceinuse)

### `DeleteDistributionTenant`

- Deletes a distribution tenant. If you use this API operation to delete a distribution tenant that is currently enabled, the request will fail.<br>To delete a distribution tenant, you must first disable the distribution tenant by using the `UpdateDistributionTenant` API operation.
- HTTP: `DELETE /2020-05-31/distribution-tenant/{Id}` (success 204)
- CLI: `aws cloudfront delete-distribution-tenant`
- boto3: `delete_distribution_tenant` (client `cloudfront`)
- IAM actions: `cloudfront:DeleteDistributionTenant`

Request (`DeleteDistributionTenantRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The ID of the distribution tenant to delete. |
| `IfMatch` | string | header `If-Match` | yes |  | The value of the `ETag` header that you received when retrieving the distribution tenant. This value is returned in the response of the `GetDistributionTenant` API operation. |

Response: none

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityNotFound`](shapes-1.md#entitynotfound), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`PreconditionFailed`](shapes-2.md#preconditionfailed), [`ResourceNotDisabled`](shapes-2.md#resourcenotdisabled)

### `DeleteFieldLevelEncryptionConfig`

- Remove a field-level encryption configuration.
- HTTP: `DELETE /2020-05-31/field-level-encryption/{Id}` (success 204)
- CLI: `aws cloudfront delete-field-level-encryption-config`
- boto3: `delete_field_level_encryption_config` (client `cloudfront`)
- IAM actions: `cloudfront:DeleteFieldLevelEncryptionConfig`

Request (`DeleteFieldLevelEncryptionConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The ID of the configuration you want to delete from CloudFront. |
| `IfMatch` | string | header `If-Match` | no |  | The value of the `ETag` header that you received when retrieving the configuration identity to delete. For example: `E2QWRUHAPOMQZL`. |

Response: none

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`FieldLevelEncryptionConfigInUse`](shapes-1.md#fieldlevelencryptionconfiginuse), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`NoSuchFieldLevelEncryptionConfig`](shapes-2.md#nosuchfieldlevelencryptionconfig), [`PreconditionFailed`](shapes-2.md#preconditionfailed)

### `DeleteFieldLevelEncryptionProfile`

- Remove a field-level encryption profile.
- HTTP: `DELETE /2020-05-31/field-level-encryption-profile/{Id}` (success 204)
- CLI: `aws cloudfront delete-field-level-encryption-profile`
- boto3: `delete_field_level_encryption_profile` (client `cloudfront`)
- IAM actions: `cloudfront:DeleteFieldLevelEncryptionProfile`

Request (`DeleteFieldLevelEncryptionProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | Request the ID of the profile you want to delete from CloudFront. |
| `IfMatch` | string | header `If-Match` | no |  | The value of the `ETag` header that you received when retrieving the profile to delete. For example: `E2QWRUHAPOMQZL`. |

Response: none

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`FieldLevelEncryptionProfileInUse`](shapes-1.md#fieldlevelencryptionprofileinuse), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`NoSuchFieldLevelEncryptionProfile`](shapes-2.md#nosuchfieldlevelencryptionprofile), [`PreconditionFailed`](shapes-2.md#preconditionfailed)

### `DeleteFunction`

- Deletes a CloudFront function.<br>You cannot delete a function if it's associated with a cache behavior. First, update your distributions to remove the function association from all cache behaviors, then delete the function.<br>To delete a function, you must provide the function's name and version (`ETag` value). To get these values, you can use `ListFunctions` and `DescribeFunction`.
- HTTP: `DELETE /2020-05-31/function/{Name}` (success 204)
- CLI: `aws cloudfront delete-function`
- boto3: `delete_function` (client `cloudfront`)
- IAM actions: `cloudfront:DeleteFunction`

Request (`DeleteFunctionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9-_]{1,64}$` | The name of the function that you are deleting. |
| `IfMatch` | string | header `If-Match` | yes |  | The current version (`ETag` value) of the function that you are deleting, which you can get using `DescribeFunction`. |

Response: none

Errors: [`FunctionInUse`](shapes-1.md#functioninuse), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`NoSuchFunctionExists`](shapes-2.md#nosuchfunctionexists), [`PreconditionFailed`](shapes-2.md#preconditionfailed), [`UnsupportedOperation`](shapes-3.md#unsupportedoperation)

### `DeleteKeyGroup`

- Deletes a key group.<br>You cannot delete a key group that is referenced in a cache behavior. First update your distributions to remove the key group from all cache behaviors, then delete the key group.<br>To delete a key group, you must provide the key group's identifier and version. To get these values, use `ListKeyGroups` followed by `GetKeyGroup` or `GetKeyGroupConfig`.
- HTTP: `DELETE /2020-05-31/key-group/{Id}` (success 204)
- CLI: `aws cloudfront delete-key-group`
- boto3: `delete_key_group` (client `cloudfront`)
- IAM actions: `cloudfront:DeleteKeyGroup`

Request (`DeleteKeyGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The identifier of the key group that you are deleting. To get the identifier, use `ListKeyGroups`. |
| `IfMatch` | string | header `If-Match` | no |  | The version of the key group that you are deleting. The version is the key group's `ETag` value. To get the `ETag`, use `GetKeyGroup` or `GetKeyGroupConfig`. |

Response: none

Errors: [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`NoSuchResource`](shapes-2.md#nosuchresource), [`PreconditionFailed`](shapes-2.md#preconditionfailed), [`ResourceInUse`](shapes-2.md#resourceinuse)

### `DeleteKeyValueStore`

- Specifies the key value store to delete.
- HTTP: `DELETE /2020-05-31/key-value-store/{Name}` (success 204)
- CLI: `aws cloudfront delete-key-value-store`
- boto3: `delete_key_value_store` (client `cloudfront`)
- IAM actions: `cloudfront:DeleteKeyValueStore`
- Idempotent

Request (`DeleteKeyValueStoreRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9-_]{1,64}$` | The name of the key value store. |
| `IfMatch` | string | header `If-Match` | yes |  | The key value store to delete, if a match occurs. |

Response: none

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`CannotDeleteEntityWhileInUse`](shapes-1.md#cannotdeleteentitywhileinuse), [`EntityNotFound`](shapes-1.md#entitynotfound), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`PreconditionFailed`](shapes-2.md#preconditionfailed), [`UnsupportedOperation`](shapes-3.md#unsupportedoperation)

Example from the model (`smithy.api#examples` of `DeleteKeyValueStore`, lines 8523-8530 of the model file, verbatim): To delete a KeyValueStore

```json
          {
            "title": "To delete a KeyValueStore",
            "documentation": "Use the following command to delete a KeyValueStore.",
            "input": {
              "Name": "my-keyvaluestore-name",
              "IfMatch": "ETVPDKIKX0DER"
            }
          }
```

### `DeleteMonitoringSubscription`

- Disables additional CloudWatch metrics for the specified CloudFront distribution.
- HTTP: `DELETE /2020-05-31/distributions/{DistributionId}/monitoring-subscription` (success 200)
- CLI: `aws cloudfront delete-monitoring-subscription`
- boto3: `delete_monitoring_subscription` (client `cloudfront`)
- IAM actions: `cloudfront:DeleteMonitoringSubscription`

Request (`DeleteMonitoringSubscriptionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DistributionId` | string | uri | yes |  | The ID of the distribution that you are disabling metrics for. |

Response (`DeleteMonitoringSubscriptionResult`):

(no members)

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`NoSuchDistribution`](shapes-2.md#nosuchdistribution), [`NoSuchMonitoringSubscription`](shapes-2.md#nosuchmonitoringsubscription), [`UnsupportedOperation`](shapes-3.md#unsupportedoperation)

### `DeleteOriginAccessControl`

- Deletes a CloudFront origin access control.<br>You cannot delete an origin access control if it's in use. First, update all distributions to remove the origin access control from all origins, then delete the origin access control.
- HTTP: `DELETE /2020-05-31/origin-access-control/{Id}` (success 204)
- CLI: `aws cloudfront delete-origin-access-control`
- boto3: `delete_origin_access_control` (client `cloudfront`)
- IAM actions: `cloudfront:DeleteOriginAccessControl`

Request (`DeleteOriginAccessControlRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The unique identifier of the origin access control that you are deleting. |
| `IfMatch` | string | header `If-Match` | no |  | The current version (`ETag` value) of the origin access control that you are deleting. |

Response: none

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`NoSuchOriginAccessControl`](shapes-2.md#nosuchoriginaccesscontrol), [`OriginAccessControlInUse`](shapes-2.md#originaccesscontrolinuse), [`PreconditionFailed`](shapes-2.md#preconditionfailed)

### `DeleteOriginRequestPolicy`

- Deletes an origin request policy.<br>You cannot delete an origin request policy if it's attached to any cache behaviors. First update your distributions to remove the origin request policy from all cache behaviors, then delete the origin request policy.<br>To delete an origin request policy, you must provide the policy's identifier and version. To get the identifier, you can use `ListOriginRequestPolicies` or `GetOriginRequestPolicy`.
- HTTP: `DELETE /2020-05-31/origin-request-policy/{Id}` (success 204)
- CLI: `aws cloudfront delete-origin-request-policy`
- boto3: `delete_origin_request_policy` (client `cloudfront`)
- IAM actions: `cloudfront:DeleteOriginRequestPolicy`

Request (`DeleteOriginRequestPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The unique identifier for the origin request policy that you are deleting. To get the identifier, you can use `ListOriginRequestPolicies`. |
| `IfMatch` | string | header `If-Match` | no |  | The version of the origin request policy that you are deleting. The version is the origin request policy's `ETag` value, which you can get using `ListOriginRequestPolicies`, `GetOriginRequestPolicy`, or `GetOriginRequestPolicyConfig`. |

Response: none

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`IllegalDelete`](shapes-1.md#illegaldelete), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`NoSuchOriginRequestPolicy`](shapes-2.md#nosuchoriginrequestpolicy), [`OriginRequestPolicyInUse`](shapes-2.md#originrequestpolicyinuse), [`PreconditionFailed`](shapes-2.md#preconditionfailed)

### `DeletePublicKey`

- Remove a public key you previously added to CloudFront.
- HTTP: `DELETE /2020-05-31/public-key/{Id}` (success 204)
- CLI: `aws cloudfront delete-public-key`
- boto3: `delete_public_key` (client `cloudfront`)
- IAM actions: `cloudfront:DeletePublicKey`

Request (`DeletePublicKeyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The ID of the public key you want to remove from CloudFront. |
| `IfMatch` | string | header `If-Match` | no |  | The value of the `ETag` header that you received when retrieving the public key identity to delete. For example: `E2QWRUHAPOMQZL`. |

Response: none

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`NoSuchPublicKey`](shapes-2.md#nosuchpublickey), [`PreconditionFailed`](shapes-2.md#preconditionfailed), [`PublicKeyInUse`](shapes-2.md#publickeyinuse)

### `DeleteRealtimeLogConfig`

- Deletes a real-time log configuration.<br>You cannot delete a real-time log configuration if it's attached to a cache behavior. First update your distributions to remove the real-time log configuration from all cache behaviors, then delete the real-time log configuration.<br>To delete a real-time log configuration, you can provide the configuration's name or its Amazon Resource Name (ARN). You must provide at least one. If you provide both, CloudFront uses the name to identify the real-time log configuration to delete.
- HTTP: `POST /2020-05-31/delete-realtime-log-config` (success 204)
- CLI: `aws cloudfront delete-realtime-log-config`
- boto3: `delete_realtime_log_config` (client `cloudfront`)
- IAM actions: `cloudfront:DeleteRealtimeLogConfig`

Request (`DeleteRealtimeLogConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | no |  | The name of the real-time log configuration to delete. |
| `ARN` | string | body | no |  | The Amazon Resource Name (ARN) of the real-time log configuration to delete. |

Response: none

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`InvalidArgument`](shapes-1.md#invalidargument), [`NoSuchRealtimeLogConfig`](shapes-2.md#nosuchrealtimelogconfig), [`RealtimeLogConfigInUse`](shapes-2.md#realtimelogconfiginuse)

### `DeleteResourcePolicy`

- Deletes the resource policy attached to the CloudFront resource.
- HTTP: `POST /2020-05-31/delete-resource-policy` (success 200)
- CLI: `aws cloudfront delete-resource-policy`
- boto3: `delete_resource_policy` (client `cloudfront`)
- IAM actions: `cloudfront:DeleteResourcePolicy`

Request (`DeleteResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | body | yes |  | The Amazon Resource Name (ARN) of the CloudFront resource for which the resource policy should be deleted. |

Response: none

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityNotFound`](shapes-1.md#entitynotfound), [`IllegalDelete`](shapes-1.md#illegaldelete), [`InvalidArgument`](shapes-1.md#invalidargument), [`PreconditionFailed`](shapes-2.md#preconditionfailed), [`UnsupportedOperation`](shapes-3.md#unsupportedoperation)

### `DeleteResponseHeadersPolicy`

- Deletes a response headers policy.<br>You cannot delete a response headers policy if it's attached to a cache behavior. First update your distributions to remove the response headers policy from all cache behaviors, then delete the response headers policy.<br>To delete a response headers policy, you must provide the policy's identifier and version. To get these values, you can use `ListResponseHeadersPolicies` or `GetResponseHeadersPolicy`.
- HTTP: `DELETE /2020-05-31/response-headers-policy/{Id}` (success 204)
- CLI: `aws cloudfront delete-response-headers-policy`
- boto3: `delete_response_headers_policy` (client `cloudfront`)
- IAM actions: `cloudfront:DeleteResponseHeadersPolicy`

Request (`DeleteResponseHeadersPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The identifier for the response headers policy that you are deleting.<br>To get the identifier, you can use `ListResponseHeadersPolicies`. |
| `IfMatch` | string | header `If-Match` | no |  | The version of the response headers policy that you are deleting.<br>The version is the response headers policy's `ETag` value, which you can get using `ListResponseHeadersPolicies`, `GetResponseHeadersPolicy`, or `GetResponseHeadersPolicyConfig`. |

Response: none

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`IllegalDelete`](shapes-1.md#illegaldelete), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`NoSuchResponseHeadersPolicy`](shapes-2.md#nosuchresponseheaderspolicy), [`PreconditionFailed`](shapes-2.md#preconditionfailed), [`ResponseHeadersPolicyInUse`](shapes-2.md#responseheaderspolicyinuse)

### `DeleteStreamingDistribution`

- Delete a streaming distribution. To delete an RTMP distribution using the CloudFront API, perform the following steps.<br>To delete an RTMP distribution using the CloudFront API:<br>- Disable the RTMP distribution.<br>- Submit a `GET Streaming Distribution Config` request to get the current configuration and the `Etag` header for the distribution.<br>- Update the XML document that was returned in the response to your `GET Streaming Distribution Config` request to change the value of `Enabled` to `false`.<br>- Submit a `PUT Streaming Distribution Config` request to update the configuration for your distribution. In the request body, include the XML document that you updated in Step 3. Then set the value of the HTTP `If-Match` header to the value of the `ETag` header that CloudFront returned when you submitted the `GET Streaming Distribution Config` request in Step 2.<br>- Review the response to the `PUT Streaming Distribution Config` request to confirm that the distribution was successfully disabled.<br>- Submit a `GET Streaming Distribution Config` request to confirm that your changes have propagated. When propagation is complete, the value of `Status` is `Deployed`.<br>- Submit a `DELETE Streaming Distribution` request. Set the value of the HTTP `If-Match` header to the value of the `ETag` header that CloudFront returned when you submitted the `GET Streaming Distribution Config` request in Step 2.<br>- Review the response to your `DELETE Streaming Distribution` request to confirm that the distribution was successfully deleted.<br>For information about deleting a distribution using the CloudFront console, see [Deleting a Distribution](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/HowToDeleteDistribution.html) in the Amazon CloudFront Developer Guide.
- HTTP: `DELETE /2020-05-31/streaming-distribution/{Id}` (success 204)
- CLI: `aws cloudfront delete-streaming-distribution`
- boto3: `delete_streaming_distribution` (client `cloudfront`)
- IAM actions: `cloudfront:DeleteStreamingDistribution`

Request (`DeleteStreamingDistributionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The distribution ID. |
| `IfMatch` | string | header `If-Match` | no |  | The value of the `ETag` header that you received when you disabled the streaming distribution. For example: `E2QWRUHAPOMQZL`. |

Response: none

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`NoSuchStreamingDistribution`](shapes-2.md#nosuchstreamingdistribution), [`PreconditionFailed`](shapes-2.md#preconditionfailed), [`StreamingDistributionNotDisabled`](shapes-3.md#streamingdistributionnotdisabled)

### `DeleteTrustStore`

- Deletes a trust store.
- HTTP: `DELETE /2020-05-31/trust-store/{Id}` (success 204)
- CLI: `aws cloudfront delete-trust-store`
- boto3: `delete_trust_store` (client `cloudfront`)
- IAM actions: `cloudfront:DeleteTrustStore`

Request (`DeleteTrustStoreRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes | length 1..64 | The trust store's ID. |
| `IfMatch` | string | header `If-Match` | yes |  | The current version (`ETag` value) of the trust store you are deleting. |

Response: none

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`CannotDeleteEntityWhileInUse`](shapes-1.md#cannotdeleteentitywhileinuse), [`EntityNotFound`](shapes-1.md#entitynotfound), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`PreconditionFailed`](shapes-2.md#preconditionfailed)

### `DeleteVpcOrigin`

- Delete an Amazon CloudFront VPC origin.
- HTTP: `DELETE /2020-05-31/vpc-origin/{Id}` (success 202)
- CLI: `aws cloudfront delete-vpc-origin`
- boto3: `delete_vpc_origin` (client `cloudfront`)
- IAM actions: `cloudfront:DeleteVpcOrigin`

Request (`DeleteVpcOriginRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The VPC origin ID. |
| `IfMatch` | string | header `If-Match` | yes |  | The version identifier of the VPC origin to delete. This is the `ETag` value returned in the response to GetVpcOrigin. |

Response (`DeleteVpcOriginResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `VpcOrigin` | [VpcOrigin](shapes-3.md#vpcorigin) | payload |  | The VPC origin. |
| `ETag` | string | header `ETag` |  | The VPC origin ETag. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`CannotDeleteEntityWhileInUse`](shapes-1.md#cannotdeleteentitywhileinuse), [`EntityNotFound`](shapes-1.md#entitynotfound), [`IllegalDelete`](shapes-1.md#illegaldelete), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`PreconditionFailed`](shapes-2.md#preconditionfailed), [`UnsupportedOperation`](shapes-3.md#unsupportedoperation)

Example from the model (`smithy.api#examples` of `DeleteVpcOrigin`, lines 9111-9142 of the model file, verbatim): To delete a VPC origin

```json
          {
            "title": "To delete a VPC origin",
            "documentation": "The following command deletes a VPC origin:",
            "input": {
              "Id": "vo_BQwjxxQxjCaBcQLzJUFkDM",
              "IfMatch": "E1F83G8C2ARO7P"
            },
            "output": {
              "VpcOrigin": {
                "Status": "Deploying",
                "VpcOriginEndpointConfig": {
                  "Name": "my-vpcorigin-name",
                  "OriginSslProtocols": {
                    "Items": [
                      "TLSv1.1",
                      "TLSv1.2"
                    ],
                    "Quantity": 2
                  },
                  "OriginProtocolPolicy": "match-viewer",
                  "HTTPPort": 80,
                  "HTTPSPort": 443,
                  "Arn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/app/my-alb-us-west-2/e6aa5c7d26415c6d"
                },
                "CreatedTime": "2024-10-15T17:19:42.318Z",
                "LastModifiedTime": "2024-10-15T17:57:08.965Z",
                "Id": "vo_BQwjxxQxjCaBcQLzJUFkDM",
                "Arn": "arn:aws:cloudfront::123456789012:vpcorigin/vo_BQwjxxQxjCaBcQLzJUFkDM"
              },
              "ETag": "E1PA6795UKMFR9"
            }
          }
```

### `DescribeConnectionFunction`

- Describes a connection function.
- HTTP: `GET /2020-05-31/connection-function/{Identifier}/describe` (success 200)
- CLI: `aws cloudfront describe-connection-function`
- boto3: `describe_connection_function` (client `cloudfront`)
- IAM actions: `cloudfront:DescribeConnectionFunction`

Request (`DescribeConnectionFunctionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Identifier` | string | uri | yes |  | The connection function's identifier. |
| `Stage` | [FunctionStage](shapes-1.md#functionstage) | query `Stage` | no |  | The connection function's stage. |

Response (`DescribeConnectionFunctionResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConnectionFunctionSummary` | [ConnectionFunctionSummary](shapes-2.md#connectionfunctionsummary) | payload |  | The connection function's summary. |
| `ETag` | string | header `ETag` |  | The version identifier for the current version of the connection function. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityNotFound`](shapes-1.md#entitynotfound), [`InvalidArgument`](shapes-1.md#invalidargument), [`UnsupportedOperation`](shapes-3.md#unsupportedoperation)

### `DescribeFunction`

- Gets configuration information and metadata about a CloudFront function, but not the function's code. To get a function's code, use `GetFunction`.<br>To get configuration information and metadata about a function, you must provide the function's name and stage. To get these values, you can use `ListFunctions`.
- HTTP: `GET /2020-05-31/function/{Name}/describe` (success 200)
- CLI: `aws cloudfront describe-function`
- boto3: `describe_function` (client `cloudfront`)
- IAM actions: `cloudfront:DescribeFunction`

Request (`DescribeFunctionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9-_]{1,64}$` | The name of the function that you are getting information about. |
| `Stage` | [FunctionStage](shapes-1.md#functionstage) | query `Stage` | no |  | The function's stage, either `DEVELOPMENT` or `LIVE`. |

Response (`DescribeFunctionResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FunctionSummary` | [FunctionSummary](shapes-2.md#functionsummary) | payload |  | Contains configuration information and metadata about a CloudFront function. |
| `ETag` | string | header `ETag` |  | The version identifier for the current version of the CloudFront function. |

Errors: [`NoSuchFunctionExists`](shapes-2.md#nosuchfunctionexists), [`UnsupportedOperation`](shapes-3.md#unsupportedoperation)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudfront/service/2020-05-31/cloudfront-2020-05-31.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: the model description of the operation `CreateStreamingDistribution` says "This API is deprecated. Amazon CloudFront is deprecating real-time messaging protocol (RTMP) distributions on December 31, 2020. For more information, read the announcement on the Amazon CloudFront discussion forum.".
- Deprecated: the model description of the operation `CreateStreamingDistributionWithTags` says "This API is deprecated. Amazon CloudFront is deprecating real-time messaging protocol (RTMP) distributions on December 31, 2020. For more information, read the announcement on the Amazon CloudFront discussion forum.".
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudfront.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `CreateStreamingDistribution`: `cloudfront:CreateStreamingDistribution` (linked to https://docs.aws.amazon.com/cloudfront/latest/APIReference/API_CreateStreamingDistribution.html) | `CreateStreamingDistributionWithTags`: `cloudfront:CreateStreamingDistributionWithTags` (linked to https://docs.aws.amazon.com/cloudfront/latest/APIReference/API_CreateStreamingDistributionWithTags.html).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/cloudfront/2020-05-31/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudfront/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
