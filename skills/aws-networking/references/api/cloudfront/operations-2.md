---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudfront/service/2020-05-31/cloudfront-2020-05-31.json
---

# Amazon CloudFront operations (cloudfront) (part 2/4)

## Signature / Usage

Operations of `cloudfront` (sdkId `CloudFront`, protocol `restXml`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `DescribeKeyValueStore`

- Specifies the key value store and its configuration.
- HTTP: `GET /2020-05-31/key-value-store/{Name}` (success 200)
- CLI: `aws cloudfront describe-key-value-store`
- boto3: `describe_key_value_store` (client `cloudfront`)
- IAM actions: `cloudfront:DescribeKeyValueStore`

Request (`DescribeKeyValueStoreRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9-_]{1,64}$` | The name of the key value store. |

Response (`DescribeKeyValueStoreResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `KeyValueStore` | [KeyValueStore](shapes-2.md#keyvaluestore) | payload |  | The resulting key value store. |
| `ETag` | string | header `ETag` |  | The `ETag` of the resulting key value store. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityNotFound`](shapes-1.md#entitynotfound), [`InvalidArgument`](shapes-1.md#invalidargument), [`UnsupportedOperation`](shapes-3.md#unsupportedoperation)

Example from the model (`smithy.api#examples` of `DescribeKeyValueStore`, lines 9368-9385 of the model file, verbatim): To describe a KeyValueStore

```json
          {
            "title": "To describe a KeyValueStore",
            "documentation": "Use the following command to describe a KeyValueStore.",
            "input": {
              "Name": "my-keyvaluestore-name"
            },
            "output": {
              "KeyValueStore": {
                "Name": "my-keyvaluestore-name",
                "Id": "54947df8-0e9e-4471-a2f9-9af509fb5889",
                "Comment": "my-key-valuestore-comment",
                "ARN": "arn:aws:cloudfront::123456789012:key-value-store/54947df8-0e9e-4471-a2f9-9af509fb5889",
                "Status": "READY",
                "LastModifiedTime": "2023-11-07T18:20:33.056Z"
              },
              "ETag": "ETVPDKIKX0DER"
            }
          }
```

### `DisassociateDistributionTenantWebACL`

- Disassociates a distribution tenant from the WAF web ACL.
- HTTP: `PUT /2020-05-31/distribution-tenant/{Id}/disassociate-web-acl` (success 200)
- CLI: `aws cloudfront disassociate-distribution-tenant-web-acl`
- boto3: `disassociate_distribution_tenant_web_acl` (client `cloudfront`)
- IAM actions: `cloudfront:DisassociateDistributionTenantWebACL`

Request (`DisassociateDistributionTenantWebACLRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The ID of the distribution tenant. |
| `IfMatch` | string | header `If-Match` | no |  | The current version of the distribution tenant that you're disassociating from the WAF web ACL. This is the `ETag` value returned in the response to the `GetDistributionTenant` API operation. |

Response (`DisassociateDistributionTenantWebACLResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | body |  | The ID of the distribution tenant. |
| `ETag` | string | header `ETag` |  | The current version of the distribution tenant. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityNotFound`](shapes-1.md#entitynotfound), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`PreconditionFailed`](shapes-2.md#preconditionfailed)

### `DisassociateDistributionWebACL`

- Disassociates a distribution from the WAF web ACL.
- HTTP: `PUT /2020-05-31/distribution/{Id}/disassociate-web-acl` (success 200)
- CLI: `aws cloudfront disassociate-distribution-web-acl`
- boto3: `disassociate_distribution_web_acl` (client `cloudfront`)
- IAM actions: `cloudfront:DisassociateDistributionWebACL`

Request (`DisassociateDistributionWebACLRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The ID of the distribution. |
| `IfMatch` | string | header `If-Match` | no |  | The value of the `ETag` header that you received when retrieving the distribution that you're disassociating from the WAF web ACL. |

Response (`DisassociateDistributionWebACLResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | body |  | The ID of the distribution. |
| `ETag` | string | header `ETag` |  | The current version of the distribution. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityNotFound`](shapes-1.md#entitynotfound), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`PreconditionFailed`](shapes-2.md#preconditionfailed)

### `GetAnycastIpList`

- Gets an Anycast static IP list.
- HTTP: `GET /2020-05-31/anycast-ip-list/{Id}` (success 200)
- CLI: `aws cloudfront get-anycast-ip-list`
- boto3: `get_anycast_ip_list` (client `cloudfront`)
- IAM actions: `cloudfront:GetAnycastIpList`

Request (`GetAnycastIpListRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The ID of the Anycast static IP list. |

Response (`GetAnycastIpListResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AnycastIpList` | [AnycastIpList](shapes-1.md#anycastiplist) | payload |  | The Anycast static IP list details. |
| `ETag` | string | header `ETag` |  | The version identifier for the current version of the Anycast static IP list. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityNotFound`](shapes-1.md#entitynotfound), [`InvalidArgument`](shapes-1.md#invalidargument), [`UnsupportedOperation`](shapes-3.md#unsupportedoperation)

### `GetCachePolicy`

- Gets a cache policy, including the following metadata:<br>- The policy's identifier.<br>- The date and time when the policy was last modified.<br>To get a cache policy, you must provide the policy's identifier. If the cache policy is attached to a distribution's cache behavior, you can get the policy's identifier using `ListDistributions` or `GetDistribution`. If the cache policy is not attached to a cache behavior, you can get the identifier using `ListCachePolicies`.
- HTTP: `GET /2020-05-31/cache-policy/{Id}` (success 200)
- CLI: `aws cloudfront get-cache-policy`
- boto3: `get_cache_policy` (client `cloudfront`)
- IAM actions: `cloudfront:GetCachePolicy`

Request (`GetCachePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The unique identifier for the cache policy. If the cache policy is attached to a distribution's cache behavior, you can get the policy's identifier using `ListDistributions` or `GetDistribution`. If the cache policy is not attached to a cache behavior, you can get the identifier using `ListCachePolicies`. |

Response (`GetCachePolicyResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CachePolicy` | [CachePolicy](shapes-2.md#cachepolicy) | payload |  | The cache policy. |
| `ETag` | string | header `ETag` |  | The current version of the cache policy. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`NoSuchCachePolicy`](shapes-2.md#nosuchcachepolicy)

### `GetCachePolicyConfig`

- Gets a cache policy configuration.<br>To get a cache policy configuration, you must provide the policy's identifier. If the cache policy is attached to a distribution's cache behavior, you can get the policy's identifier using `ListDistributions` or `GetDistribution`. If the cache policy is not attached to a cache behavior, you can get the identifier using `ListCachePolicies`.
- HTTP: `GET /2020-05-31/cache-policy/{Id}/config` (success 200)
- CLI: `aws cloudfront get-cache-policy-config`
- boto3: `get_cache_policy_config` (client `cloudfront`)
- IAM actions: `cloudfront:GetCachePolicyConfig`

Request (`GetCachePolicyConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The unique identifier for the cache policy. If the cache policy is attached to a distribution's cache behavior, you can get the policy's identifier using `ListDistributions` or `GetDistribution`. If the cache policy is not attached to a cache behavior, you can get the identifier using `ListCachePolicies`. |

Response (`GetCachePolicyConfigResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CachePolicyConfig` | [CachePolicyConfig](shapes-2.md#cachepolicyconfig) | payload |  | The cache policy configuration. |
| `ETag` | string | header `ETag` |  | The current version of the cache policy. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`NoSuchCachePolicy`](shapes-2.md#nosuchcachepolicy)

### `GetCloudFrontOriginAccessIdentity`

- Get the information about an origin access identity.
- HTTP: `GET /2020-05-31/origin-access-identity/cloudfront/{Id}` (success 200)
- CLI: `aws cloudfront get-cloud-front-origin-access-identity`
- boto3: `get_cloud_front_origin_access_identity` (client `cloudfront`)
- IAM actions: `cloudfront:GetCloudFrontOriginAccessIdentity`

Request (`GetCloudFrontOriginAccessIdentityRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The identity's ID. |

Response (`GetCloudFrontOriginAccessIdentityResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CloudFrontOriginAccessIdentity` | [CloudFrontOriginAccessIdentity](shapes-1.md#cloudfrontoriginaccessidentity) | payload |  | The origin access identity's information. |
| `ETag` | string | header `ETag` |  | The current version of the origin access identity's information. For example: `E2QWRUHAPOMQZL`. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`NoSuchCloudFrontOriginAccessIdentity`](shapes-2.md#nosuchcloudfrontoriginaccessidentity)

### `GetCloudFrontOriginAccessIdentityConfig`

- Get the configuration information about an origin access identity.
- HTTP: `GET /2020-05-31/origin-access-identity/cloudfront/{Id}/config` (success 200)
- CLI: `aws cloudfront get-cloud-front-origin-access-identity-config`
- boto3: `get_cloud_front_origin_access_identity_config` (client `cloudfront`)
- IAM actions: `cloudfront:GetCloudFrontOriginAccessIdentityConfig`

Request (`GetCloudFrontOriginAccessIdentityConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The identity's ID. |

Response (`GetCloudFrontOriginAccessIdentityConfigResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CloudFrontOriginAccessIdentityConfig` | [CloudFrontOriginAccessIdentityConfig](shapes-1.md#cloudfrontoriginaccessidentityconfig) | payload |  | The origin access identity's configuration information. |
| `ETag` | string | header `ETag` |  | The current version of the configuration. For example: `E2QWRUHAPOMQZL`. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`NoSuchCloudFrontOriginAccessIdentity`](shapes-2.md#nosuchcloudfrontoriginaccessidentity)

### `GetConnectionFunction`

- Gets a connection function.
- HTTP: `GET /2020-05-31/connection-function/{Identifier}` (success 200)
- CLI: `aws cloudfront get-connection-function`
- boto3: `get_connection_function` (client `cloudfront`)
- IAM actions: `cloudfront:GetConnectionFunction`

Request (`GetConnectionFunctionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Identifier` | string | uri | yes |  | The connection function's identifier. |
| `Stage` | [FunctionStage](shapes-1.md#functionstage) | query `Stage` | no |  | The connection function's stage. |

Response (`GetConnectionFunctionResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConnectionFunctionCode` | blob | payload | length 1..40960; sensitive | The connection function's code. |
| `ETag` | string | header `ETag` |  | The version identifier for the current version of the connection function. |
| `ContentType` | string | header `Content-Type` |  | The connection function's content type. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityNotFound`](shapes-1.md#entitynotfound), [`UnsupportedOperation`](shapes-3.md#unsupportedoperation)

### `GetConnectionGroup`

- Gets information about a connection group.
- HTTP: `GET /2020-05-31/connection-group/{Identifier}` (success 200)
- CLI: `aws cloudfront get-connection-group`
- boto3: `get_connection_group` (client `cloudfront`)
- IAM actions: `cloudfront:GetConnectionGroup`

Request (`GetConnectionGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Identifier` | string | uri | yes |  | The ID, name, or Amazon Resource Name (ARN) of the connection group. |

Response (`GetConnectionGroupResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConnectionGroup` | [ConnectionGroup](shapes-3.md#connectiongroup) | payload |  | The connection group that you retrieved. |
| `ETag` | string | header `ETag` |  | The current version of the connection group. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityNotFound`](shapes-1.md#entitynotfound)

### `GetConnectionGroupByRoutingEndpoint`

- Gets information about a connection group by using the endpoint that you specify.
- HTTP: `GET /2020-05-31/connection-group` (success 200)
- CLI: `aws cloudfront get-connection-group-by-routing-endpoint`
- boto3: `get_connection_group_by_routing_endpoint` (client `cloudfront`)
- IAM actions: `cloudfront:GetConnectionGroupByRoutingEndpoint`

Request (`GetConnectionGroupByRoutingEndpointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RoutingEndpoint` | string | query `RoutingEndpoint` | yes |  | The routing endpoint for the target connection group, such as d111111abcdef8.cloudfront.net. |

Response (`GetConnectionGroupByRoutingEndpointResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConnectionGroup` | [ConnectionGroup](shapes-3.md#connectiongroup) | payload |  |  |
| `ETag` | string | header `ETag` |  | The current version of the connection group. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityNotFound`](shapes-1.md#entitynotfound)

### `GetContinuousDeploymentPolicy`

- Gets a continuous deployment policy, including metadata (the policy's identifier and the date and time when the policy was last modified).
- HTTP: `GET /2020-05-31/continuous-deployment-policy/{Id}` (success 200)
- CLI: `aws cloudfront get-continuous-deployment-policy`
- boto3: `get_continuous_deployment_policy` (client `cloudfront`)
- IAM actions: `cloudfront:GetContinuousDeploymentPolicy`

Request (`GetContinuousDeploymentPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The identifier of the continuous deployment policy that you are getting. |

Response (`GetContinuousDeploymentPolicyResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ContinuousDeploymentPolicy` | [ContinuousDeploymentPolicy](shapes-3.md#continuousdeploymentpolicy) | payload |  | A continuous deployment policy. |
| `ETag` | string | header `ETag` |  | The version identifier for the current version of the continuous deployment policy. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`NoSuchContinuousDeploymentPolicy`](shapes-2.md#nosuchcontinuousdeploymentpolicy)

### `GetContinuousDeploymentPolicyConfig`

- Gets configuration information about a continuous deployment policy.
- HTTP: `GET /2020-05-31/continuous-deployment-policy/{Id}/config` (success 200)
- CLI: `aws cloudfront get-continuous-deployment-policy-config`
- boto3: `get_continuous_deployment_policy_config` (client `cloudfront`)
- IAM actions: `cloudfront:GetContinuousDeploymentPolicyConfig`

Request (`GetContinuousDeploymentPolicyConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The identifier of the continuous deployment policy whose configuration you are getting. |

Response (`GetContinuousDeploymentPolicyConfigResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ContinuousDeploymentPolicyConfig` | [ContinuousDeploymentPolicyConfig](shapes-3.md#continuousdeploymentpolicyconfig) | payload |  |  |
| `ETag` | string | header `ETag` |  | The version identifier for the current version of the continuous deployment policy. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`NoSuchContinuousDeploymentPolicy`](shapes-2.md#nosuchcontinuousdeploymentpolicy)

### `GetDistribution`

- Get the information about a distribution.
- HTTP: `GET /2020-05-31/distribution/{Id}` (success 200)
- CLI: `aws cloudfront get-distribution`
- boto3: `get_distribution` (client `cloudfront`)
- IAM actions: `cloudfront:GetDistribution`

Request (`GetDistributionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The distribution's ID. If the ID is empty, an empty distribution configuration is returned. |

Response (`GetDistributionResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Distribution` | [Distribution](shapes-3.md#distribution) | payload |  | The distribution's information. |
| `ETag` | string | header `ETag` |  | The current version of the distribution's information. For example: `E2QWRUHAPOMQZL`. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`NoSuchDistribution`](shapes-2.md#nosuchdistribution)

### `GetDistributionConfig`

- Get the configuration information about a distribution.
- HTTP: `GET /2020-05-31/distribution/{Id}/config` (success 200)
- CLI: `aws cloudfront get-distribution-config`
- boto3: `get_distribution_config` (client `cloudfront`)
- IAM actions: `cloudfront:GetDistributionConfig`

Request (`GetDistributionConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The distribution's ID. If the ID is empty, an empty distribution configuration is returned. |

Response (`GetDistributionConfigResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DistributionConfig` | [DistributionConfig](shapes-3.md#distributionconfig) | payload |  | The distribution's configuration information. |
| `ETag` | string | header `ETag` |  | The current version of the configuration. For example: `E2QWRUHAPOMQZL`. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`NoSuchDistribution`](shapes-2.md#nosuchdistribution)

### `GetDistributionTenant`

- Gets information about a distribution tenant.
- HTTP: `GET /2020-05-31/distribution-tenant/{Identifier}` (success 200)
- CLI: `aws cloudfront get-distribution-tenant`
- boto3: `get_distribution_tenant` (client `cloudfront`)
- IAM actions: `cloudfront:GetDistributionTenant`

Request (`GetDistributionTenantRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Identifier` | string | uri | yes |  | The identifier of the distribution tenant. You can specify the ARN, ID, or name of the distribution tenant. |

Response (`GetDistributionTenantResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DistributionTenant` | [DistributionTenant](shapes-4.md#distributiontenant) | payload |  | The distribution tenant that you retrieved. |
| `ETag` | string | header `ETag` |  | The current version of the distribution tenant. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityNotFound`](shapes-1.md#entitynotfound)

### `GetDistributionTenantByDomain`

- Gets information about a distribution tenant by the associated domain.
- HTTP: `GET /2020-05-31/distribution-tenant` (success 200)
- CLI: `aws cloudfront get-distribution-tenant-by-domain`
- boto3: `get_distribution_tenant_by_domain` (client `cloudfront`)
- IAM actions: `cloudfront:GetDistributionTenantByDomain`

Request (`GetDistributionTenantByDomainRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Domain` | string | query `domain` | yes |  | A domain name associated with the target distribution tenant. |

Response (`GetDistributionTenantByDomainResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DistributionTenant` | [DistributionTenant](shapes-4.md#distributiontenant) | payload |  |  |
| `ETag` | string | header `ETag` |  | The current version of the distribution tenant. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityNotFound`](shapes-1.md#entitynotfound)

### `GetFieldLevelEncryption`

- Get the field-level encryption configuration information.
- HTTP: `GET /2020-05-31/field-level-encryption/{Id}` (success 200)
- CLI: `aws cloudfront get-field-level-encryption`
- boto3: `get_field_level_encryption` (client `cloudfront`)
- IAM actions: `cloudfront:GetFieldLevelEncryption`

Request (`GetFieldLevelEncryptionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | Request the ID for the field-level encryption configuration information. |

Response (`GetFieldLevelEncryptionResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FieldLevelEncryption` | [FieldLevelEncryption](shapes-2.md#fieldlevelencryption) | payload |  | Return the field-level encryption configuration information. |
| `ETag` | string | header `ETag` |  | The current version of the field level encryption configuration. For example: `E2QWRUHAPOMQZL`. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`NoSuchFieldLevelEncryptionConfig`](shapes-2.md#nosuchfieldlevelencryptionconfig)

### `GetFieldLevelEncryptionConfig`

- Get the field-level encryption configuration information.
- HTTP: `GET /2020-05-31/field-level-encryption/{Id}/config` (success 200)
- CLI: `aws cloudfront get-field-level-encryption-config`
- boto3: `get_field_level_encryption_config` (client `cloudfront`)
- IAM actions: `cloudfront:GetFieldLevelEncryptionConfig`

Request (`GetFieldLevelEncryptionConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | Request the ID for the field-level encryption configuration information. |

Response (`GetFieldLevelEncryptionConfigResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FieldLevelEncryptionConfig` | [FieldLevelEncryptionConfig](shapes-2.md#fieldlevelencryptionconfig) | payload |  | Return the field-level encryption configuration information. |
| `ETag` | string | header `ETag` |  | The current version of the field level encryption configuration. For example: `E2QWRUHAPOMQZL`. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`NoSuchFieldLevelEncryptionConfig`](shapes-2.md#nosuchfieldlevelencryptionconfig)

### `GetFieldLevelEncryptionProfile`

- Get the field-level encryption profile information.
- HTTP: `GET /2020-05-31/field-level-encryption-profile/{Id}` (success 200)
- CLI: `aws cloudfront get-field-level-encryption-profile`
- boto3: `get_field_level_encryption_profile` (client `cloudfront`)
- IAM actions: `cloudfront:GetFieldLevelEncryptionProfile`

Request (`GetFieldLevelEncryptionProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | Get the ID for the field-level encryption profile information. |

Response (`GetFieldLevelEncryptionProfileResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FieldLevelEncryptionProfile` | [FieldLevelEncryptionProfile](shapes-1.md#fieldlevelencryptionprofile) | payload |  | Return the field-level encryption profile information. |
| `ETag` | string | header `ETag` |  | The current version of the field level encryption profile. For example: `E2QWRUHAPOMQZL`. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`NoSuchFieldLevelEncryptionProfile`](shapes-2.md#nosuchfieldlevelencryptionprofile)

### `GetFieldLevelEncryptionProfileConfig`

- Get the field-level encryption profile configuration information.
- HTTP: `GET /2020-05-31/field-level-encryption-profile/{Id}/config` (success 200)
- CLI: `aws cloudfront get-field-level-encryption-profile-config`
- boto3: `get_field_level_encryption_profile_config` (client `cloudfront`)
- IAM actions: `cloudfront:GetFieldLevelEncryptionProfileConfig`

Request (`GetFieldLevelEncryptionProfileConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | Get the ID for the field-level encryption profile configuration information. |

Response (`GetFieldLevelEncryptionProfileConfigResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FieldLevelEncryptionProfileConfig` | [FieldLevelEncryptionProfileConfig](shapes-1.md#fieldlevelencryptionprofileconfig) | payload |  | Return the field-level encryption profile configuration information. |
| `ETag` | string | header `ETag` |  | The current version of the field-level encryption profile configuration result. For example: `E2QWRUHAPOMQZL`. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`NoSuchFieldLevelEncryptionProfile`](shapes-2.md#nosuchfieldlevelencryptionprofile)

### `GetFunction`

- Gets the code of a CloudFront function. To get configuration information and metadata about a function, use `DescribeFunction`.<br>To get a function's code, you must provide the function's name and stage. To get these values, you can use `ListFunctions`.
- HTTP: `GET /2020-05-31/function/{Name}` (success 200)
- CLI: `aws cloudfront get-function`
- boto3: `get_function` (client `cloudfront`)
- IAM actions: `cloudfront:GetFunction`

Request (`GetFunctionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9-_]{1,64}$` | The name of the function whose code you are getting. |
| `Stage` | [FunctionStage](shapes-1.md#functionstage) | query `Stage` | no |  | The function's stage, either `DEVELOPMENT` or `LIVE`. |

Response (`GetFunctionResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FunctionCode` | blob | payload | length 1..40960; sensitive | The function code of a CloudFront function. |
| `ETag` | string | header `ETag` |  | The version identifier for the current version of the CloudFront function. |
| `ContentType` | string | header `Content-Type` |  | The content type (media type) of the response. |

Errors: [`NoSuchFunctionExists`](shapes-2.md#nosuchfunctionexists), [`UnsupportedOperation`](shapes-3.md#unsupportedoperation)

### `GetInvalidation`

- Get the information about an invalidation.
- HTTP: `GET /2020-05-31/distribution/{DistributionId}/invalidation/{Id}` (success 200)
- CLI: `aws cloudfront get-invalidation`
- boto3: `get_invalidation` (client `cloudfront`)
- IAM actions: `cloudfront:GetInvalidation`

Request (`GetInvalidationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DistributionId` | string | uri | yes |  | The distribution's ID. |
| `Id` | string | uri | yes |  | The identifier for the invalidation request, for example, `IDFDVBD632BHDS5`. |

Response (`GetInvalidationResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Invalidation` | [Invalidation](shapes-2.md#invalidation) | payload |  | The invalidation's information. For more information, see [Invalidation Complex Type](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/InvalidationDatatype.html). |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`NoSuchDistribution`](shapes-2.md#nosuchdistribution), [`NoSuchInvalidation`](shapes-2.md#nosuchinvalidation)

### `GetInvalidationForDistributionTenant`

- Gets information about a specific invalidation for a distribution tenant.
- HTTP: `GET /2020-05-31/distribution-tenant/{DistributionTenantId}/invalidation/{Id}` (success 200)
- CLI: `aws cloudfront get-invalidation-for-distribution-tenant`
- boto3: `get_invalidation_for_distribution_tenant` (client `cloudfront`)
- IAM actions: `cloudfront:GetInvalidationForDistributionTenant`

Request (`GetInvalidationForDistributionTenantRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DistributionTenantId` | string | uri | yes |  | The ID of the distribution tenant. |
| `Id` | string | uri | yes |  | The ID of the invalidation to retrieve. |

Response (`GetInvalidationForDistributionTenantResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Invalidation` | [Invalidation](shapes-2.md#invalidation) | payload |  |  |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityNotFound`](shapes-1.md#entitynotfound), [`NoSuchInvalidation`](shapes-2.md#nosuchinvalidation)

### `GetKeyGroup`

- Gets a key group, including the date and time when the key group was last modified.<br>To get a key group, you must provide the key group's identifier. If the key group is referenced in a distribution's cache behavior, you can get the key group's identifier using `ListDistributions` or `GetDistribution`. If the key group is not referenced in a cache behavior, you can get the identifier using `ListKeyGroups`.
- HTTP: `GET /2020-05-31/key-group/{Id}` (success 200)
- CLI: `aws cloudfront get-key-group`
- boto3: `get_key_group` (client `cloudfront`)
- IAM actions: `cloudfront:GetKeyGroup`

Request (`GetKeyGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The identifier of the key group that you are getting. To get the identifier, use `ListKeyGroups`. |

Response (`GetKeyGroupResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `KeyGroup` | [KeyGroup](shapes-1.md#keygroup) | payload |  | The key group. |
| `ETag` | string | header `ETag` |  | The identifier for this version of the key group. |

Errors: [`NoSuchResource`](shapes-2.md#nosuchresource)

### `GetKeyGroupConfig`

- Gets a key group configuration.<br>To get a key group configuration, you must provide the key group's identifier. If the key group is referenced in a distribution's cache behavior, you can get the key group's identifier using `ListDistributions` or `GetDistribution`. If the key group is not referenced in a cache behavior, you can get the identifier using `ListKeyGroups`.
- HTTP: `GET /2020-05-31/key-group/{Id}/config` (success 200)
- CLI: `aws cloudfront get-key-group-config`
- boto3: `get_key_group_config` (client `cloudfront`)
- IAM actions: `cloudfront:GetKeyGroupConfig`

Request (`GetKeyGroupConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The identifier of the key group whose configuration you are getting. To get the identifier, use `ListKeyGroups`. |

Response (`GetKeyGroupConfigResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `KeyGroupConfig` | [KeyGroupConfig](shapes-1.md#keygroupconfig) | payload |  | The key group configuration. |
| `ETag` | string | header `ETag` |  | The identifier for this version of the key group. |

Errors: [`NoSuchResource`](shapes-2.md#nosuchresource)

### `GetManagedCertificateDetails`

- Gets details about the CloudFront managed ACM certificate.
- HTTP: `GET /2020-05-31/managed-certificate/{Identifier}` (success 200)
- CLI: `aws cloudfront get-managed-certificate-details`
- boto3: `get_managed_certificate_details` (client `cloudfront`)
- IAM actions: `cloudfront:GetManagedCertificateDetails`

Request (`GetManagedCertificateDetailsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Identifier` | string | uri | yes |  | The identifier of the distribution tenant. You can specify the ARN, ID, or name of the distribution tenant. |

Response (`GetManagedCertificateDetailsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ManagedCertificateDetails` | [ManagedCertificateDetails](shapes-3.md#managedcertificatedetails) | payload |  | Contains details about the CloudFront managed ACM certificate. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityNotFound`](shapes-1.md#entitynotfound)

### `GetMonitoringSubscription`

- Gets information about whether additional CloudWatch metrics are enabled for the specified CloudFront distribution.
- HTTP: `GET /2020-05-31/distributions/{DistributionId}/monitoring-subscription` (success 200)
- CLI: `aws cloudfront get-monitoring-subscription`
- boto3: `get_monitoring_subscription` (client `cloudfront`)
- IAM actions: `cloudfront:GetMonitoringSubscription`

Request (`GetMonitoringSubscriptionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DistributionId` | string | uri | yes |  | The ID of the distribution that you are getting metrics information for. |

Response (`GetMonitoringSubscriptionResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `MonitoringSubscription` | [MonitoringSubscription](shapes-2.md#monitoringsubscription) | payload |  | A monitoring subscription. This structure contains information about whether additional CloudWatch metrics are enabled for a given CloudFront distribution. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`NoSuchDistribution`](shapes-2.md#nosuchdistribution), [`NoSuchMonitoringSubscription`](shapes-2.md#nosuchmonitoringsubscription), [`UnsupportedOperation`](shapes-3.md#unsupportedoperation)

### `GetOriginAccessControl`

- Gets a CloudFront origin access control, including its unique identifier.
- HTTP: `GET /2020-05-31/origin-access-control/{Id}` (success 200)
- CLI: `aws cloudfront get-origin-access-control`
- boto3: `get_origin_access_control` (client `cloudfront`)
- IAM actions: `cloudfront:GetOriginAccessControl`

Request (`GetOriginAccessControlRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The unique identifier of the origin access control. |

Response (`GetOriginAccessControlResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `OriginAccessControl` | [OriginAccessControl](shapes-2.md#originaccesscontrol) | payload |  | Contains an origin access control, including its unique identifier. |
| `ETag` | string | header `ETag` |  | The version identifier for the current version of the origin access control. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`NoSuchOriginAccessControl`](shapes-2.md#nosuchoriginaccesscontrol)

### `GetOriginAccessControlConfig`

- Gets a CloudFront origin access control configuration.
- HTTP: `GET /2020-05-31/origin-access-control/{Id}/config` (success 200)
- CLI: `aws cloudfront get-origin-access-control-config`
- boto3: `get_origin_access_control_config` (client `cloudfront`)
- IAM actions: `cloudfront:GetOriginAccessControlConfig`

Request (`GetOriginAccessControlConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The unique identifier of the origin access control. |

Response (`GetOriginAccessControlConfigResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `OriginAccessControlConfig` | [OriginAccessControlConfig](shapes-2.md#originaccesscontrolconfig) | payload |  | Contains an origin access control configuration. |
| `ETag` | string | header `ETag` |  | The version identifier for the current version of the origin access control. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`NoSuchOriginAccessControl`](shapes-2.md#nosuchoriginaccesscontrol)

### `GetOriginRequestPolicy`

- Gets an origin request policy, including the following metadata:<br>- The policy's identifier.<br>- The date and time when the policy was last modified.<br>To get an origin request policy, you must provide the policy's identifier. If the origin request policy is attached to a distribution's cache behavior, you can get the policy's identifier using `ListDistributions` or `GetDistribution`. If the origin request policy is not attached to a cache behavior, you can get the identifier using `ListOriginRequestPolicies`.
- HTTP: `GET /2020-05-31/origin-request-policy/{Id}` (success 200)
- CLI: `aws cloudfront get-origin-request-policy`
- boto3: `get_origin_request_policy` (client `cloudfront`)
- IAM actions: `cloudfront:GetOriginRequestPolicy`

Request (`GetOriginRequestPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The unique identifier for the origin request policy. If the origin request policy is attached to a distribution's cache behavior, you can get the policy's identifier using `ListDistributions` or `GetDistribution`. If the origin request policy is not attached to a cache behavior, you can get the identifier using `ListOriginRequestPolicies`. |

Response (`GetOriginRequestPolicyResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `OriginRequestPolicy` | [OriginRequestPolicy](shapes-2.md#originrequestpolicy) | payload |  | The origin request policy. |
| `ETag` | string | header `ETag` |  | The current version of the origin request policy. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`NoSuchOriginRequestPolicy`](shapes-2.md#nosuchoriginrequestpolicy)

### `GetOriginRequestPolicyConfig`

- Gets an origin request policy configuration.<br>To get an origin request policy configuration, you must provide the policy's identifier. If the origin request policy is attached to a distribution's cache behavior, you can get the policy's identifier using `ListDistributions` or `GetDistribution`. If the origin request policy is not attached to a cache behavior, you can get the identifier using `ListOriginRequestPolicies`.
- HTTP: `GET /2020-05-31/origin-request-policy/{Id}/config` (success 200)
- CLI: `aws cloudfront get-origin-request-policy-config`
- boto3: `get_origin_request_policy_config` (client `cloudfront`)
- IAM actions: `cloudfront:GetOriginRequestPolicyConfig`

Request (`GetOriginRequestPolicyConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The unique identifier for the origin request policy. If the origin request policy is attached to a distribution's cache behavior, you can get the policy's identifier using `ListDistributions` or `GetDistribution`. If the origin request policy is not attached to a cache behavior, you can get the identifier using `ListOriginRequestPolicies`. |

Response (`GetOriginRequestPolicyConfigResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `OriginRequestPolicyConfig` | [OriginRequestPolicyConfig](shapes-2.md#originrequestpolicyconfig) | payload |  | The origin request policy configuration. |
| `ETag` | string | header `ETag` |  | The current version of the origin request policy. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`NoSuchOriginRequestPolicy`](shapes-2.md#nosuchoriginrequestpolicy)

### `GetPublicKey`

- Gets a public key.
- HTTP: `GET /2020-05-31/public-key/{Id}` (success 200)
- CLI: `aws cloudfront get-public-key`
- boto3: `get_public_key` (client `cloudfront`)
- IAM actions: `cloudfront:GetPublicKey`

Request (`GetPublicKeyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The identifier of the public key you are getting. |

Response (`GetPublicKeyResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PublicKey` | [PublicKey](shapes-2.md#publickey) | payload |  | The public key. |
| `ETag` | string | header `ETag` |  | The identifier for this version of the public key. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`NoSuchPublicKey`](shapes-2.md#nosuchpublickey)

### `GetPublicKeyConfig`

- Gets a public key configuration.
- HTTP: `GET /2020-05-31/public-key/{Id}/config` (success 200)
- CLI: `aws cloudfront get-public-key-config`
- boto3: `get_public_key_config` (client `cloudfront`)
- IAM actions: `cloudfront:GetPublicKeyConfig`

Request (`GetPublicKeyConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The identifier of the public key whose configuration you are getting. |

Response (`GetPublicKeyConfigResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PublicKeyConfig` | [PublicKeyConfig](shapes-2.md#publickeyconfig) | payload |  | A public key configuration. |
| `ETag` | string | header `ETag` |  | The identifier for this version of the public key configuration. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`NoSuchPublicKey`](shapes-2.md#nosuchpublickey)

### `GetRealtimeLogConfig`

- Gets a real-time log configuration.<br>To get a real-time log configuration, you can provide the configuration's name or its Amazon Resource Name (ARN). You must provide at least one. If you provide both, CloudFront uses the name to identify the real-time log configuration to get.
- HTTP: `POST /2020-05-31/get-realtime-log-config` (success 200)
- CLI: `aws cloudfront get-realtime-log-config`
- boto3: `get_realtime_log_config` (client `cloudfront`)
- IAM actions: `cloudfront:GetRealtimeLogConfig`

Request (`GetRealtimeLogConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | no |  | The name of the real-time log configuration to get. |
| `ARN` | string | body | no |  | The Amazon Resource Name (ARN) of the real-time log configuration to get. |

Response (`GetRealtimeLogConfigResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RealtimeLogConfig` | [RealtimeLogConfig](shapes-2.md#realtimelogconfig) | body |  | A real-time log configuration. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`InvalidArgument`](shapes-1.md#invalidargument), [`NoSuchRealtimeLogConfig`](shapes-2.md#nosuchrealtimelogconfig)

### `GetResourcePolicy`

- Retrieves the resource policy for the specified CloudFront resource that you own and have shared.
- HTTP: `POST /2020-05-31/get-resource-policy` (success 200)
- CLI: `aws cloudfront get-resource-policy`
- boto3: `get_resource_policy` (client `cloudfront`)
- IAM actions: `cloudfront:GetResourcePolicy`

Request (`GetResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | body | yes |  | The Amazon Resource Name (ARN) of the CloudFront resource that is associated with the resource policy. |

Response (`GetResourcePolicyResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | body |  | The Amazon Resource Name (ARN) of the CloudFront resource that is associated with the resource policy. |
| `PolicyDocument` | string | body |  | The resource policy in JSON format. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityNotFound`](shapes-1.md#entitynotfound), [`InvalidArgument`](shapes-1.md#invalidargument), [`UnsupportedOperation`](shapes-3.md#unsupportedoperation)

### `GetResponseHeadersPolicy`

- Gets a response headers policy, including metadata (the policy's identifier and the date and time when the policy was last modified).<br>To get a response headers policy, you must provide the policy's identifier. If the response headers policy is attached to a distribution's cache behavior, you can get the policy's identifier using `ListDistributions` or `GetDistribution`. If the response headers policy is not attached to a cache behavior, you can get the identifier using `ListResponseHeadersPolicies`.
- HTTP: `GET /2020-05-31/response-headers-policy/{Id}` (success 200)
- CLI: `aws cloudfront get-response-headers-policy`
- boto3: `get_response_headers_policy` (client `cloudfront`)
- IAM actions: `cloudfront:GetResponseHeadersPolicy`

Request (`GetResponseHeadersPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The identifier for the response headers policy.<br>If the response headers policy is attached to a distribution's cache behavior, you can get the policy's identifier using `ListDistributions` or `GetDistribution`. If the response headers policy is not attached to a cache behavior, you can get the identifier using `ListResponseHeadersPolicies`. |

Response (`GetResponseHeadersPolicyResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ResponseHeadersPolicy` | [ResponseHeadersPolicy](shapes-2.md#responseheaderspolicy) | payload |  | Contains a response headers policy. |
| `ETag` | string | header `ETag` |  | The version identifier for the current version of the response headers policy. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`NoSuchResponseHeadersPolicy`](shapes-2.md#nosuchresponseheaderspolicy)

### `GetResponseHeadersPolicyConfig`

- Gets a response headers policy configuration.<br>To get a response headers policy configuration, you must provide the policy's identifier. If the response headers policy is attached to a distribution's cache behavior, you can get the policy's identifier using `ListDistributions` or `GetDistribution`. If the response headers policy is not attached to a cache behavior, you can get the identifier using `ListResponseHeadersPolicies`.
- HTTP: `GET /2020-05-31/response-headers-policy/{Id}/config` (success 200)
- CLI: `aws cloudfront get-response-headers-policy-config`
- boto3: `get_response_headers_policy_config` (client `cloudfront`)
- IAM actions: `cloudfront:GetResponseHeadersPolicyConfig`

Request (`GetResponseHeadersPolicyConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The identifier for the response headers policy.<br>If the response headers policy is attached to a distribution's cache behavior, you can get the policy's identifier using `ListDistributions` or `GetDistribution`. If the response headers policy is not attached to a cache behavior, you can get the identifier using `ListResponseHeadersPolicies`. |

Response (`GetResponseHeadersPolicyConfigResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ResponseHeadersPolicyConfig` | [ResponseHeadersPolicyConfig](shapes-2.md#responseheaderspolicyconfig) | payload |  | Contains a response headers policy. |
| `ETag` | string | header `ETag` |  | The version identifier for the current version of the response headers policy. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`NoSuchResponseHeadersPolicy`](shapes-2.md#nosuchresponseheaderspolicy)

### `GetStreamingDistribution`

- Gets information about a specified RTMP distribution, including the distribution configuration.
- HTTP: `GET /2020-05-31/streaming-distribution/{Id}` (success 200)
- CLI: `aws cloudfront get-streaming-distribution`
- boto3: `get_streaming_distribution` (client `cloudfront`)
- IAM actions: `cloudfront:GetStreamingDistribution`

Request (`GetStreamingDistributionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The streaming distribution's ID. |

Response (`GetStreamingDistributionResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `StreamingDistribution` | [StreamingDistribution](shapes-3.md#streamingdistribution) | payload |  | The streaming distribution's information. |
| `ETag` | string | header `ETag` |  | The current version of the streaming distribution's information. For example: `E2QWRUHAPOMQZL`. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`NoSuchStreamingDistribution`](shapes-2.md#nosuchstreamingdistribution)

### `GetStreamingDistributionConfig`

- Get the configuration information about a streaming distribution.
- HTTP: `GET /2020-05-31/streaming-distribution/{Id}/config` (success 200)
- CLI: `aws cloudfront get-streaming-distribution-config`
- boto3: `get_streaming_distribution_config` (client `cloudfront`)
- IAM actions: `cloudfront:GetStreamingDistributionConfig`

Request (`GetStreamingDistributionConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The streaming distribution's ID. |

Response (`GetStreamingDistributionConfigResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `StreamingDistributionConfig` | [StreamingDistributionConfig](shapes-3.md#streamingdistributionconfig) | payload |  | The streaming distribution's configuration information. |
| `ETag` | string | header `ETag` |  | The current version of the configuration. For example: `E2QWRUHAPOMQZL`. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`NoSuchStreamingDistribution`](shapes-2.md#nosuchstreamingdistribution)

### `GetTrustStore`

- Gets a trust store.
- HTTP: `GET /2020-05-31/trust-store/{Identifier}` (success 200)
- CLI: `aws cloudfront get-trust-store`
- boto3: `get_trust_store` (client `cloudfront`)
- IAM actions: `cloudfront:GetTrustStore`

Request (`GetTrustStoreRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Identifier` | string | uri | yes |  | The trust store's identifier. |

Response (`GetTrustStoreResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TrustStore` | [TrustStore](shapes-3.md#truststore) | payload |  | The trust store. |
| `ETag` | string | header `ETag` |  | The version identifier for the current version of the trust store. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityNotFound`](shapes-1.md#entitynotfound), [`InvalidArgument`](shapes-1.md#invalidargument)

### `GetVpcOrigin`

- Get the details of an Amazon CloudFront VPC origin.
- HTTP: `GET /2020-05-31/vpc-origin/{Id}` (success 200)
- CLI: `aws cloudfront get-vpc-origin`
- boto3: `get_vpc_origin` (client `cloudfront`)
- IAM actions: `cloudfront:GetVpcOrigin`

Request (`GetVpcOriginRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The VPC origin ID. |

Response (`GetVpcOriginResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `VpcOrigin` | [VpcOrigin](shapes-3.md#vpcorigin) | payload |  | The VPC origin. |
| `ETag` | string | header `ETag` |  | The VPC origin ETag. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityNotFound`](shapes-1.md#entitynotfound), [`InvalidArgument`](shapes-1.md#invalidargument), [`UnsupportedOperation`](shapes-3.md#unsupportedoperation)

Example from the model (`smithy.api#examples` of `GetVpcOrigin`, lines 14223-14253 of the model file, verbatim): To get a VPC origin

```json
          {
            "title": "To get a VPC origin",
            "documentation": "The following command gets a VPC origin:",
            "input": {
              "Id": "vo_BQwjxxQxjCaBcQLzJUFkDM"
            },
            "output": {
              "VpcOrigin": {
                "Status": "Deployed",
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
                "LastModifiedTime": "2024-10-15T17:24:35.188Z",
                "Id": "vo_BQwjxxQxjCaBcQLzJUFkDM",
                "Arn": "arn:aws:cloudfront::123456789012:vpcorigin/vo_BQwjxxQxjCaBcQLzJUFkDM"
              },
              "ETag": "ETVPDKIKX0DER"
            }
          }
```

### `ListAnycastIpLists`

- Lists your Anycast static IP lists.
- HTTP: `GET /2020-05-31/anycast-ip-list` (success 200)
- CLI: `aws cloudfront list-anycast-ip-lists`
- boto3: `list_anycast_ip_lists` (client `cloudfront`)
- IAM actions: `cloudfront:ListAnycastIpLists`

Request (`ListAnycastIpListsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Marker` | string | query `Marker` | no |  | Use this field when paginating results to indicate where to begin in your list. The response includes items in the list that occur after the marker. To get the next page of the list, set this field's value to the value of `NextMarker` from the current page's response. |
| `MaxItems` | integer | query `MaxItems` | no |  | The maximum number of Anycast static IP lists that you want returned in the response. |

Response (`ListAnycastIpListsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AnycastIpLists` | [AnycastIpListCollection](shapes-1.md#anycastiplistcollection) | payload |  | Root level tag for the `AnycastIpLists` parameters. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityNotFound`](shapes-1.md#entitynotfound), [`InvalidArgument`](shapes-1.md#invalidargument), [`UnsupportedOperation`](shapes-3.md#unsupportedoperation)

### `ListCachePolicies`

- Gets a list of cache policies.<br>You can optionally apply a filter to return only the managed policies created by Amazon Web Services, or only the custom policies created in your Amazon Web Services account.<br>You can optionally specify the maximum number of items to receive in the response. If the total number of items in the list exceeds the maximum that you specify, or the default maximum, the response is paginated. To get the next page of items, send a subsequent request that specifies the `NextMarker` value from the current response as the `Marker` value in the subsequent request.
- HTTP: `GET /2020-05-31/cache-policy` (success 200)
- CLI: `aws cloudfront list-cache-policies`
- boto3: `list_cache_policies` (client `cloudfront`)
- IAM actions: `cloudfront:ListCachePolicies`

Request (`ListCachePoliciesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Type` | [CachePolicyType](shapes-1.md#cachepolicytype) | query `Type` | no |  | A filter to return only the specified kinds of cache policies. Valid values are:<br>- `managed` – Returns only the managed policies created by Amazon Web Services.<br>- `custom` – Returns only the custom policies created in your Amazon Web Services account. |
| `Marker` | string | query `Marker` | no |  | Use this field when paginating results to indicate where to begin in your list of cache policies. The response includes cache policies in the list that occur after the marker. To get the next page of the list, set this field's value to the value of `NextMarker` from the current page's response. |
| `MaxItems` | integer | query `MaxItems` | no |  | The maximum number of cache policies that you want in the response. |

Response (`ListCachePoliciesResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CachePolicyList` | [CachePolicyList](shapes-2.md#cachepolicylist) | payload |  | A list of cache policies. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`InvalidArgument`](shapes-1.md#invalidargument), [`NoSuchCachePolicy`](shapes-2.md#nosuchcachepolicy)

### `ListCloudFrontOriginAccessIdentities`

- Lists origin access identities.
- HTTP: `GET /2020-05-31/origin-access-identity/cloudfront` (success 200)
- CLI: `aws cloudfront list-cloud-front-origin-access-identities`
- boto3: `list_cloud_front_origin_access_identities` (client `cloudfront`)
- IAM actions: `cloudfront:ListCloudFrontOriginAccessIdentities`
- Paginated: inputToken `Marker`, outputToken `CloudFrontOriginAccessIdentityList.NextMarker`, items `CloudFrontOriginAccessIdentityList.Items`, pageSize `MaxItems`

Request (`ListCloudFrontOriginAccessIdentitiesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Marker` | string | query `Marker` | no |  | Use this when paginating results to indicate where to begin in your list of origin access identities. The results include identities in the list that occur after the marker. To get the next page of results, set the `Marker` to the value of the `NextMarker` from the current page's response (which is also the ID of the last identity on that page). |
| `MaxItems` | integer | query `MaxItems` | no |  | The maximum number of origin access identities you want in the response body. |

Response (`ListCloudFrontOriginAccessIdentitiesResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CloudFrontOriginAccessIdentityList` | [CloudFrontOriginAccessIdentityList](shapes-1.md#cloudfrontoriginaccessidentitylist) | payload |  | The `CloudFrontOriginAccessIdentityList` type. |

Errors: [`InvalidArgument`](shapes-1.md#invalidargument)

### `ListConflictingAliases`

- Note:<br>The `ListConflictingAliases` API operation only supports standard distributions. To list domain conflicts for both standard distributions and distribution tenants, we recommend that you use the [ListDomainConflicts](https://docs.aws.amazon.com/cloudfront/latest/APIReference/API_ListDomainConflicts.html) API operation instead.<br>Gets a list of aliases that conflict or overlap with the provided alias, and the associated CloudFront standard distribution and Amazon Web Services accounts for each conflicting alias. An alias is commonly known as a custom domain or vanity domain. It can also be called a CNAME or alternate domain name.<br>In the returned list, the standard distribution and account IDs are partially hidden, which allows you to identify the standard distribution and accounts that you own, and helps to protect the information of ones that you don't own.<br>Use this operation to find aliases that are in use in CloudFront that conflict or overlap with the provided alias. For example, if you provide `www.example.com` as input, the returned list can include `www.example.com` and the overlapping wildcard alternate domain name (`*.example.com`), if they exist. If you provide `*.example.com` as input, the returned list can include `*.example.com` and any alternate domain names covered by that wildcard (for example, `www.example.com`, `test.example.com`, `dev.example.com`, and so on), if they exist.<br>To list conflicting aliases, specify the alias to search and the ID of a standard distribution in your account that has an attached TLS certificate that includes the provided alias. For more information, including how to set up the standard distribution and certificate, see [Moving an alternate domain name to a different standard distribution or distribution tenant](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/CNAMEs.html#alternate-domain-names-move) in the Amazon CloudFront Developer Guide.<br>You can optionally specify the maximum number of items to receive in the response. If the total number of items in the list exceeds the maximum that you specify, or the default maximum, the response is paginated. To get the next page of items, send a subsequent request that specifies the `NextMarker` value from the current response as the `Marker` value in the subsequent request.
- HTTP: `GET /2020-05-31/conflicting-alias` (success 200)
- CLI: `aws cloudfront list-conflicting-aliases`
- boto3: `list_conflicting_aliases` (client `cloudfront`)
- IAM actions: `cloudfront:GetDistribution`, `cloudfront:ListConflictingAliases`

Request (`ListConflictingAliasesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DistributionId` | string | query `DistributionId` | yes | length 0..25 | The ID of a standard distribution in your account that has an attached TLS certificate that includes the provided alias. |
| `Alias` | string | query `Alias` | yes | length 0..253 | The alias (also called a CNAME) to search for conflicting aliases. |
| `Marker` | string | query `Marker` | no |  | Use this field when paginating results to indicate where to begin in the list of conflicting aliases. The response includes conflicting aliases in the list that occur after the marker. To get the next page of the list, set this field's value to the value of `NextMarker` from the current page's response. |
| `MaxItems` | integer | query `MaxItems` | no | range ..100 | The maximum number of conflicting aliases that you want in the response. |

Response (`ListConflictingAliasesResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConflictingAliasesList` | [ConflictingAliasesList](shapes-1.md#conflictingaliaseslist) | payload |  | A list of conflicting aliases. |

Errors: [`InvalidArgument`](shapes-1.md#invalidargument), [`NoSuchDistribution`](shapes-2.md#nosuchdistribution)

### `ListConnectionFunctions`

- Lists connection functions.
- HTTP: `POST /2020-05-31/connection-functions` (success 200)
- CLI: `aws cloudfront list-connection-functions`
- boto3: `list_connection_functions` (client `cloudfront`)
- IAM actions: `cloudfront:ListConnectionFunctions`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, items `ConnectionFunctions`, pageSize `MaxItems`

Request (`ListConnectionFunctionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Marker` | string | body | no |  | Use this field when paginating results to indicate where to begin in your list. The response includes items in the list that occur after the marker. To get the next page of the list, set this field's value to the value of `NextMarker` from the current page's response. |
| `MaxItems` | integer | body | no |  | The maximum number of connection functions that you want returned in the response. |
| `Stage` | [FunctionStage](shapes-1.md#functionstage) | body | no |  | The connection function's stage. |

Response (`ListConnectionFunctionsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextMarker` | string | body |  | Indicates the next page of connection functions. To get the next page of the list, use this value in the `Marker` field of your request. |
| `ConnectionFunctions` | list<[ConnectionFunctionSummary](shapes-2.md#connectionfunctionsummary)> | body |  | A list of connection functions. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`InvalidArgument`](shapes-1.md#invalidargument), [`UnsupportedOperation`](shapes-3.md#unsupportedoperation)

### `ListConnectionGroups`

- Lists the connection groups in your Amazon Web Services account.
- HTTP: `POST /2020-05-31/connection-groups` (success 200)
- CLI: `aws cloudfront list-connection-groups`
- boto3: `list_connection_groups` (client `cloudfront`)
- IAM actions: `cloudfront:ListConnectionGroups`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, items `ConnectionGroups`, pageSize `MaxItems`

Request (`ListConnectionGroupsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AssociationFilter` | [ConnectionGroupAssociationFilter](shapes-1.md#connectiongroupassociationfilter) | body | no |  | Filter by associated Anycast IP list ID. |
| `Marker` | string | body | no |  | The marker for the next set of connection groups to retrieve. |
| `MaxItems` | integer | body | no |  | The maximum number of connection groups to return. |

Response (`ListConnectionGroupsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextMarker` | string | body |  | A token used for pagination of results returned in the response. You can use the token from the previous request to define where the current request should begin. |
| `ConnectionGroups` | list<[ConnectionGroupSummary](shapes-3.md#connectiongroupsummary)> | body |  | The list of connection groups that you retrieved. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityNotFound`](shapes-1.md#entitynotfound), [`InvalidArgument`](shapes-1.md#invalidargument)

### `ListContinuousDeploymentPolicies`

- Gets a list of the continuous deployment policies in your Amazon Web Services account.<br>You can optionally specify the maximum number of items to receive in the response. If the total number of items in the list exceeds the maximum that you specify, or the default maximum, the response is paginated. To get the next page of items, send a subsequent request that specifies the `NextMarker` value from the current response as the `Marker` value in the subsequent request.
- HTTP: `GET /2020-05-31/continuous-deployment-policy` (success 200)
- CLI: `aws cloudfront list-continuous-deployment-policies`
- boto3: `list_continuous_deployment_policies` (client `cloudfront`)
- IAM actions: `cloudfront:ListContinuousDeploymentPolicies`

Request (`ListContinuousDeploymentPoliciesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Marker` | string | query `Marker` | no |  | Use this field when paginating results to indicate where to begin in your list of continuous deployment policies. The response includes policies in the list that occur after the marker. To get the next page of the list, set this field's value to the value of `NextMarker` from the current page's response. |
| `MaxItems` | integer | query `MaxItems` | no |  | The maximum number of continuous deployment policies that you want returned in the response. |

Response (`ListContinuousDeploymentPoliciesResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ContinuousDeploymentPolicyList` | [ContinuousDeploymentPolicyList](shapes-3.md#continuousdeploymentpolicylist) | payload |  | A list of continuous deployment policies. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`InvalidArgument`](shapes-1.md#invalidargument), [`NoSuchContinuousDeploymentPolicy`](shapes-2.md#nosuchcontinuousdeploymentpolicy)

### `ListDistributionTenants`

- Lists the distribution tenants in your Amazon Web Services account.
- HTTP: `POST /2020-05-31/distribution-tenants` (success 200)
- CLI: `aws cloudfront list-distribution-tenants`
- boto3: `list_distribution_tenants` (client `cloudfront`)
- IAM actions: `cloudfront:ListDistributionTenants`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, items `DistributionTenantList`, pageSize `MaxItems`

Request (`ListDistributionTenantsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AssociationFilter` | [DistributionTenantAssociationFilter](shapes-1.md#distributiontenantassociationfilter) | body | no |  |  |
| `Marker` | string | body | no |  | The marker for the next set of results. |
| `MaxItems` | integer | body | no |  | The maximum number of distribution tenants to return. |

Response (`ListDistributionTenantsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextMarker` | string | body |  | A token used for pagination of results returned in the response. You can use the token from the previous request to define where the current request should begin. |
| `DistributionTenantList` | list<[DistributionTenantSummary](shapes-4.md#distributiontenantsummary)> | body |  | The list of distribution tenants that you retrieved. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityNotFound`](shapes-1.md#entitynotfound), [`InvalidArgument`](shapes-1.md#invalidargument)

### `ListDistributionTenantsByCustomization`

- Lists distribution tenants by the customization that you specify.<br>You must specify either the `CertificateArn` parameter or `WebACLArn` parameter, but not both in the same request.
- HTTP: `POST /2020-05-31/distribution-tenants-by-customization` (success 200)
- CLI: `aws cloudfront list-distribution-tenants-by-customization`
- boto3: `list_distribution_tenants_by_customization` (client `cloudfront`)
- IAM actions: `cloudfront:ListDistributionTenantsByCustomization`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, items `DistributionTenantList`, pageSize `MaxItems`

Request (`ListDistributionTenantsByCustomizationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `WebACLArn` | string | body | no |  | Filter by the ARN of the associated WAF web ACL. |
| `CertificateArn` | string | body | no |  | Filter by the ARN of the associated ACM certificate. |
| `Marker` | string | body | no |  | The marker for the next set of results. |
| `MaxItems` | integer | body | no |  | The maximum number of distribution tenants to return by the specified customization. |

Response (`ListDistributionTenantsByCustomizationResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextMarker` | string | body |  | A token used for pagination of results returned in the response. You can use the token from the previous request to define where the current request should begin. |
| `DistributionTenantList` | list<[DistributionTenantSummary](shapes-4.md#distributiontenantsummary)> | body |  | A list of distribution tenants with the specified customization. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityNotFound`](shapes-1.md#entitynotfound), [`InvalidArgument`](shapes-1.md#invalidargument)

### `ListDistributions`

- List CloudFront distributions.
- HTTP: `GET /2020-05-31/distribution` (success 200)
- CLI: `aws cloudfront list-distributions`
- boto3: `list_distributions` (client `cloudfront`)
- IAM actions: `cloudfront:ListDistributions`
- Paginated: inputToken `Marker`, outputToken `DistributionList.NextMarker`, items `DistributionList.Items`, pageSize `MaxItems`

Request (`ListDistributionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Marker` | string | query `Marker` | no |  | Use this when paginating results to indicate where to begin in your list of distributions. The results include distributions in the list that occur after the marker. To get the next page of results, set the `Marker` to the value of the `NextMarker` from the current page's response (which is also the ID of the last distribution on that page). |
| `MaxItems` | integer | query `MaxItems` | no |  | The maximum number of distributions you want in the response body. |

Response (`ListDistributionsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DistributionList` | [DistributionList](shapes-3.md#distributionlist) | payload |  | The `DistributionList` type. |

Errors: [`InvalidArgument`](shapes-1.md#invalidargument)

### `ListDistributionsByAnycastIpListId`

- Lists the distributions in your account that are associated with the specified `AnycastIpListId`.
- HTTP: `GET /2020-05-31/distributionsByAnycastIpListId/{AnycastIpListId}` (success 200)
- CLI: `aws cloudfront list-distributions-by-anycast-ip-list-id`
- boto3: `list_distributions_by_anycast_ip_list_id` (client `cloudfront`)
- IAM actions: `cloudfront:ListDistributionsByAnycastIpListId`

Request (`ListDistributionsByAnycastIpListIdRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Marker` | string | query `Marker` | no |  | Use this field when paginating results to indicate where to begin in your list. The response includes items in the list that occur after the marker. To get the next page of the list, set this field's value to the value of `NextMarker` from the current page's response. |
| `MaxItems` | integer | query `MaxItems` | no |  | The maximum number of distributions that you want returned in the response. |
| `AnycastIpListId` | string | uri | yes |  | The ID of the Anycast static IP list. |

Response (`ListDistributionsByAnycastIpListIdResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DistributionList` | [DistributionList](shapes-3.md#distributionlist) | payload |  |  |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityNotFound`](shapes-1.md#entitynotfound), [`InvalidArgument`](shapes-1.md#invalidargument), [`UnsupportedOperation`](shapes-3.md#unsupportedoperation)

### `ListDistributionsByCachePolicyId`

- Gets a list of distribution IDs for distributions that have a cache behavior that's associated with the specified cache policy.<br>You can optionally specify the maximum number of items to receive in the response. If the total number of items in the list exceeds the maximum that you specify, or the default maximum, the response is paginated. To get the next page of items, send a subsequent request that specifies the `NextMarker` value from the current response as the `Marker` value in the subsequent request.
- HTTP: `GET /2020-05-31/distributionsByCachePolicyId/{CachePolicyId}` (success 200)
- CLI: `aws cloudfront list-distributions-by-cache-policy-id`
- boto3: `list_distributions_by_cache_policy_id` (client `cloudfront`)
- IAM actions: `cloudfront:ListDistributionsByCachePolicyId`

Request (`ListDistributionsByCachePolicyIdRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Marker` | string | query `Marker` | no |  | Use this field when paginating results to indicate where to begin in your list of distribution IDs. The response includes distribution IDs in the list that occur after the marker. To get the next page of the list, set this field's value to the value of `NextMarker` from the current page's response. |
| `MaxItems` | integer | query `MaxItems` | no |  | The maximum number of distribution IDs that you want in the response. |
| `CachePolicyId` | string | uri | yes |  | The ID of the cache policy whose associated distribution IDs you want to list. |

Response (`ListDistributionsByCachePolicyIdResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DistributionIdList` | [DistributionIdList](shapes-1.md#distributionidlist) | payload |  | A list of distribution IDs. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`InvalidArgument`](shapes-1.md#invalidargument), [`NoSuchCachePolicy`](shapes-2.md#nosuchcachepolicy)

### `ListDistributionsByConnectionFunction`

- Lists distributions by connection function.
- HTTP: `GET /2020-05-31/distributionsByConnectionFunction` (success 200)
- CLI: `aws cloudfront list-distributions-by-connection-function`
- boto3: `list_distributions_by_connection_function` (client `cloudfront`)
- IAM actions: `cloudfront:ListDistributionsByConnectionFunction`
- Paginated: inputToken `Marker`, outputToken `DistributionList.NextMarker`, items `DistributionList.Items`, pageSize `MaxItems`

Request (`ListDistributionsByConnectionFunctionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Marker` | string | query `Marker` | no |  | Use this field when paginating results to indicate where to begin in your list. The response includes items in the list that occur after the marker. To get the next page of the list, set this field's value to the value of `NextMarker` from the current page's response. |
| `MaxItems` | integer | query `MaxItems` | no |  | The maximum number of distributions that you want returned in the response. |
| `ConnectionFunctionIdentifier` | string | query `ConnectionFunctionIdentifier` | yes |  | The distributions by connection function identifier. |

Response (`ListDistributionsByConnectionFunctionResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DistributionList` | [DistributionList](shapes-3.md#distributionlist) | payload |  |  |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityNotFound`](shapes-1.md#entitynotfound), [`InvalidArgument`](shapes-1.md#invalidargument)

### `ListDistributionsByConnectionMode`

- Lists the distributions by the connection mode that you specify.
- HTTP: `GET /2020-05-31/distributionsByConnectionMode/{ConnectionMode}` (success 200)
- CLI: `aws cloudfront list-distributions-by-connection-mode`
- boto3: `list_distributions_by_connection_mode` (client `cloudfront`)
- IAM actions: `cloudfront:ListDistributionsByConnectionMode`
- Paginated: inputToken `Marker`, outputToken `DistributionList.NextMarker`, items `DistributionList.Items`, pageSize `MaxItems`

Request (`ListDistributionsByConnectionModeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Marker` | string | query `Marker` | no |  | The marker for the next set of distributions to retrieve. |
| `MaxItems` | integer | query `MaxItems` | no |  | The maximum number of distributions to return. |
| `ConnectionMode` | [ConnectionMode](shapes-1.md#connectionmode) | uri | yes |  | This field specifies whether the connection mode is through a standard distribution (direct) or a multi-tenant distribution with distribution tenants (tenant-only). |

Response (`ListDistributionsByConnectionModeResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DistributionList` | [DistributionList](shapes-3.md#distributionlist) | payload |  |  |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`InvalidArgument`](shapes-1.md#invalidargument)

### `ListDistributionsByKeyGroup`

- Gets a list of distribution IDs for distributions that have a cache behavior that references the specified key group.<br>You can optionally specify the maximum number of items to receive in the response. If the total number of items in the list exceeds the maximum that you specify, or the default maximum, the response is paginated. To get the next page of items, send a subsequent request that specifies the `NextMarker` value from the current response as the `Marker` value in the subsequent request.
- HTTP: `GET /2020-05-31/distributionsByKeyGroupId/{KeyGroupId}` (success 200)
- CLI: `aws cloudfront list-distributions-by-key-group`
- boto3: `list_distributions_by_key_group` (client `cloudfront`)
- IAM actions: `cloudfront:ListDistributionsByKeyGroup`

Request (`ListDistributionsByKeyGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Marker` | string | query `Marker` | no |  | Use this field when paginating results to indicate where to begin in your list of distribution IDs. The response includes distribution IDs in the list that occur after the marker. To get the next page of the list, set this field's value to the value of `NextMarker` from the current page's response. |
| `MaxItems` | integer | query `MaxItems` | no |  | The maximum number of distribution IDs that you want in the response. |
| `KeyGroupId` | string | uri | yes |  | The ID of the key group whose associated distribution IDs you are listing. |

Response (`ListDistributionsByKeyGroupResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DistributionIdList` | [DistributionIdList](shapes-1.md#distributionidlist) | payload |  |  |

Errors: [`InvalidArgument`](shapes-1.md#invalidargument), [`NoSuchResource`](shapes-2.md#nosuchresource)

### `ListDistributionsByOriginRequestPolicyId`

- Gets a list of distribution IDs for distributions that have a cache behavior that's associated with the specified origin request policy.<br>You can optionally specify the maximum number of items to receive in the response. If the total number of items in the list exceeds the maximum that you specify, or the default maximum, the response is paginated. To get the next page of items, send a subsequent request that specifies the `NextMarker` value from the current response as the `Marker` value in the subsequent request.
- HTTP: `GET /2020-05-31/distributionsByOriginRequestPolicyId/{OriginRequestPolicyId}` (success 200)
- CLI: `aws cloudfront list-distributions-by-origin-request-policy-id`
- boto3: `list_distributions_by_origin_request_policy_id` (client `cloudfront`)
- IAM actions: `cloudfront:ListDistributionsByOriginRequestPolicyId`

Request (`ListDistributionsByOriginRequestPolicyIdRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Marker` | string | query `Marker` | no |  | Use this field when paginating results to indicate where to begin in your list of distribution IDs. The response includes distribution IDs in the list that occur after the marker. To get the next page of the list, set this field's value to the value of `NextMarker` from the current page's response. |
| `MaxItems` | integer | query `MaxItems` | no |  | The maximum number of distribution IDs that you want in the response. |
| `OriginRequestPolicyId` | string | uri | yes |  | The ID of the origin request policy whose associated distribution IDs you want to list. |

Response (`ListDistributionsByOriginRequestPolicyIdResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DistributionIdList` | [DistributionIdList](shapes-1.md#distributionidlist) | payload |  | A list of distribution IDs. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`InvalidArgument`](shapes-1.md#invalidargument), [`NoSuchOriginRequestPolicy`](shapes-2.md#nosuchoriginrequestpolicy)

### `ListDistributionsByOwnedResource`

- Lists the CloudFront distributions that are associated with the specified resource that you own.
- HTTP: `GET /2020-05-31/distributionsByOwnedResource/{ResourceArn}` (success 200)
- CLI: `aws cloudfront list-distributions-by-owned-resource`
- boto3: `list_distributions_by_owned_resource` (client `cloudfront`)
- IAM actions: not listed in the Service Authorization Reference

Request (`ListDistributionsByOwnedResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes |  | The ARN of the CloudFront resource that you've shared with other Amazon Web Services accounts. |
| `Marker` | string | query `Marker` | no |  | Use this field when paginating results to indicate where to begin in your list of distributions. The response includes distributions in the list that occur after the marker. To get the next page of the list, set this field's value to the value of `NextMarker` from the current page's response. |
| `MaxItems` | integer | query `MaxItems` | no |  | The maximum number of distributions to return. |

Response (`ListDistributionsByOwnedResourceResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DistributionList` | [DistributionIdOwnerList](shapes-1.md#distributionidownerlist) | payload |  | The list of distributions that are using the shared resource. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityNotFound`](shapes-1.md#entitynotfound), [`InvalidArgument`](shapes-1.md#invalidargument), [`UnsupportedOperation`](shapes-3.md#unsupportedoperation)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudfront/service/2020-05-31/cloudfront-2020-05-31.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudfront.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/cloudfront/2020-05-31/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudfront/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
