---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudfront/service/2020-05-31/cloudfront-2020-05-31.json
---

# Amazon CloudFront operations (cloudfront) (part 3/4)

## Signature / Usage

Operations of `cloudfront` (sdkId `CloudFront`, protocol `restXml`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `ListDistributionsByRealtimeLogConfig`

- Gets a list of distributions that have a cache behavior that's associated with the specified real-time log configuration.<br>You can specify the real-time log configuration by its name or its Amazon Resource Name (ARN). You must provide at least one. If you provide both, CloudFront uses the name to identify the real-time log configuration to list distributions for.<br>You can optionally specify the maximum number of items to receive in the response. If the total number of items in the list exceeds the maximum that you specify, or the default maximum, the response is paginated. To get the next page of items, send a subsequent request that specifies the `NextMarker` value from the current response as the `Marker` value in the subsequent request.
- HTTP: `POST /2020-05-31/distributionsByRealtimeLogConfig` (success 200)
- CLI: `aws cloudfront list-distributions-by-realtime-log-config`
- boto3: `list_distributions_by_realtime_log_config` (client `cloudfront`)
- IAM actions: `cloudfront:ListDistributionsByRealtimeLogConfig`

Request (`ListDistributionsByRealtimeLogConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Marker` | string | body | no |  | Use this field when paginating results to indicate where to begin in your list of distributions. The response includes distributions in the list that occur after the marker. To get the next page of the list, set this field's value to the value of `NextMarker` from the current page's response. |
| `MaxItems` | integer | body | no |  | The maximum number of distributions that you want in the response. |
| `RealtimeLogConfigName` | string | body | no |  | The name of the real-time log configuration whose associated distributions you want to list. |
| `RealtimeLogConfigArn` | string | body | no |  | The Amazon Resource Name (ARN) of the real-time log configuration whose associated distributions you want to list. |

Response (`ListDistributionsByRealtimeLogConfigResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DistributionList` | [DistributionList](shapes-3.md#distributionlist) | payload |  |  |

Errors: [`InvalidArgument`](shapes-1.md#invalidargument)

### `ListDistributionsByResponseHeadersPolicyId`

- Gets a list of distribution IDs for distributions that have a cache behavior that's associated with the specified response headers policy.<br>You can optionally specify the maximum number of items to receive in the response. If the total number of items in the list exceeds the maximum that you specify, or the default maximum, the response is paginated. To get the next page of items, send a subsequent request that specifies the `NextMarker` value from the current response as the `Marker` value in the subsequent request.
- HTTP: `GET /2020-05-31/distributionsByResponseHeadersPolicyId/{ResponseHeadersPolicyId}` (success 200)
- CLI: `aws cloudfront list-distributions-by-response-headers-policy-id`
- boto3: `list_distributions_by_response_headers_policy_id` (client `cloudfront`)
- IAM actions: `cloudfront:ListDistributionsByResponseHeadersPolicyId`

Request (`ListDistributionsByResponseHeadersPolicyIdRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Marker` | string | query `Marker` | no |  | Use this field when paginating results to indicate where to begin in your list of distribution IDs. The response includes distribution IDs in the list that occur after the marker. To get the next page of the list, set this field's value to the value of `NextMarker` from the current page's response. |
| `MaxItems` | integer | query `MaxItems` | no |  | The maximum number of distribution IDs that you want to get in the response. |
| `ResponseHeadersPolicyId` | string | uri | yes |  | The ID of the response headers policy whose associated distribution IDs you want to list. |

Response (`ListDistributionsByResponseHeadersPolicyIdResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DistributionIdList` | [DistributionIdList](shapes-1.md#distributionidlist) | payload |  |  |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`InvalidArgument`](shapes-1.md#invalidargument), [`NoSuchResponseHeadersPolicy`](shapes-2.md#nosuchresponseheaderspolicy)

### `ListDistributionsByTrustStore`

- Lists distributions by trust store.
- HTTP: `GET /2020-05-31/distributionsByTrustStore` (success 200)
- CLI: `aws cloudfront list-distributions-by-trust-store`
- boto3: `list_distributions_by_trust_store` (client `cloudfront`)
- IAM actions: `cloudfront:ListDistributionsByTrustStore`
- Paginated: inputToken `Marker`, outputToken `DistributionList.NextMarker`, items `DistributionList.Items`, pageSize `MaxItems`

Request (`ListDistributionsByTrustStoreRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TrustStoreIdentifier` | string | query `TrustStoreIdentifier` | yes |  | The distributions by trust store identifier. |
| `Marker` | string | query `Marker` | no |  | Use this field when paginating results to indicate where to begin in your list. The response includes items in the list that occur after the marker. To get the next page of the list, set this field's value to the value of `NextMarker` from the current page's response. |
| `MaxItems` | integer | query `MaxItems` | no |  | The maximum number of distributions that you want returned in the response. |

Response (`ListDistributionsByTrustStoreResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DistributionList` | [DistributionList](shapes-3.md#distributionlist) | payload |  |  |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityNotFound`](shapes-1.md#entitynotfound), [`InvalidArgument`](shapes-1.md#invalidargument)

### `ListDistributionsByVpcOriginId`

- List CloudFront distributions by their VPC origin ID.
- HTTP: `GET /2020-05-31/distributionsByVpcOriginId/{VpcOriginId}` (success 200)
- CLI: `aws cloudfront list-distributions-by-vpc-origin-id`
- boto3: `list_distributions_by_vpc_origin_id` (client `cloudfront`)
- IAM actions: `cloudfront:ListDistributionsByVpcOriginId`

Request (`ListDistributionsByVpcOriginIdRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Marker` | string | query `Marker` | no |  | The marker associated with the VPC origin distributions list. |
| `MaxItems` | integer | query `MaxItems` | no |  | The maximum number of items included in the list. |
| `VpcOriginId` | string | uri | yes |  | The VPC origin ID. |

Response (`ListDistributionsByVpcOriginIdResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DistributionIdList` | [DistributionIdList](shapes-1.md#distributionidlist) | payload |  |  |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityNotFound`](shapes-1.md#entitynotfound), [`InvalidArgument`](shapes-1.md#invalidargument), [`UnsupportedOperation`](shapes-3.md#unsupportedoperation)

Example from the model (`smithy.api#examples` of `ListDistributionsByVpcOriginId`, lines 17075-17090 of the model file, verbatim): To list distributions by VPC origin ID

```json
          {
            "title": "To list distributions by VPC origin ID",
            "documentation": "The following command lists distributions by VPC origin ID:",
            "input": {
              "VpcOriginId": "vo_BQwjxxQxjCaBcQLzJUFkDM"
            },
            "output": {
              "DistributionIdList": {
                "Items": [],
                "IsTruncated": false,
                "MaxItems": 100,
                "Quantity": 0,
                "Marker": "a"
              }
            }
          }
```

### `ListDistributionsByWebACLId`

- List the distributions that are associated with a specified WAF web ACL.
- HTTP: `GET /2020-05-31/distributionsByWebACLId/{WebACLId}` (success 200)
- CLI: `aws cloudfront list-distributions-by-web-acl-id`
- boto3: `list_distributions_by_web_acl_id` (client `cloudfront`)
- IAM actions: `cloudfront:ListDistributionsByWebACLId`

Request (`ListDistributionsByWebACLIdRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Marker` | string | query `Marker` | no |  | Use `Marker` and `MaxItems` to control pagination of results. If you have more than `MaxItems` distributions that satisfy the request, the response includes a `NextMarker` element. To get the next page of results, submit another request. For the value of `Marker`, specify the value of `NextMarker` from the last response. (For the first request, omit `Marker`.) |
| `MaxItems` | integer | query `MaxItems` | no |  | The maximum number of distributions that you want CloudFront to return in the response body. The maximum and default values are both 100. |
| `WebACLId` | string | uri | yes |  | The ID of the WAF web ACL that you want to list the associated distributions. If you specify "null" for the ID, the request returns a list of the distributions that aren't associated with a web ACL.<br>For WAFV2, this is the ARN of the web ACL, such as `arn:aws:wafv2:us-east-1:123456789012:global/webacl/ExampleWebACL/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111`.<br>For WAF Classic, this is the ID of the web ACL, such as `a1b2c3d4-5678-90ab-cdef-EXAMPLE11111`. |

Response (`ListDistributionsByWebACLIdResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DistributionList` | [DistributionList](shapes-3.md#distributionlist) | payload |  | The `DistributionList` type. |

Errors: [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidWebACLId`](shapes-1.md#invalidwebaclid)

### `ListDomainConflicts`

- Note:<br>We recommend that you use the `ListDomainConflicts` API operation to check for domain conflicts, as it supports both standard distributions and distribution tenants. [ListConflictingAliases](https://docs.aws.amazon.com/cloudfront/latest/APIReference/API_ListConflictingAliases.html) performs similar checks but only supports standard distributions.<br>Lists existing domain associations that conflict with the domain that you specify.<br>You can use this API operation to identify potential domain conflicts when moving domains between standard distributions and/or distribution tenants. Domain conflicts must be resolved first before they can be moved.<br>For example, if you provide `www.example.com` as input, the returned list can include `www.example.com` and the overlapping wildcard alternate domain name (`*.example.com`), if they exist. If you provide `*.example.com` as input, the returned list can include `*.example.com` and any alternate domain names covered by that wildcard (for example, `www.example.com`, `test.example.com`, `dev.example.com`, and so on), if they exist.<br>To list conflicting domains, specify the following:<br>- The domain to search for<br>- The ID of a standard distribution or distribution tenant in your account that has an attached TLS certificate, which covers the specified domain<br>For more information, including how to set up the standard distribution or distribution tenant, and the certificate, see [Moving an alternate domain name to a different standard distribution or distribution tenant](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/CNAMEs.html#alternate-domain-names-move) in the Amazon CloudFront Developer Guide.<br>You can optionally specify the maximum number of items to receive in the response. If the total number of items in the list exceeds the maximum that you specify, or the default maximum, the response is paginated. To get the next page of items, send a subsequent request that specifies the `NextMarker` value from the current response as the `Marker` value in the subsequent request.
- HTTP: `POST /2020-05-31/domain-conflicts` (success 200)
- CLI: `aws cloudfront list-domain-conflicts`
- boto3: `list_domain_conflicts` (client `cloudfront`)
- IAM actions: `cloudfront:GetDistribution`, `cloudfront:GetDistributionTenant`, `cloudfront:ListDomainConflicts`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, items `DomainConflicts`, pageSize `MaxItems`

Request (`ListDomainConflictsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Domain` | string | body | yes |  | The domain to check for conflicts. |
| `DomainControlValidationResource` | [DistributionResourceId](shapes-1.md#distributionresourceid) | body | yes |  | The distribution resource identifier. This can be the standard distribution or distribution tenant that has a valid certificate, which covers the domain that you specify. |
| `MaxItems` | integer | body | no |  | The maximum number of domain conflicts to return. |
| `Marker` | string | body | no |  | The marker for the next set of domain conflicts. |

Response (`ListDomainConflictsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DomainConflicts` | list<[DomainConflict](shapes-1.md#domainconflict)> | body |  | Contains details about the domain conflicts. |
| `NextMarker` | string | body |  | A token used for pagination of results returned in the response. You can use the token from the previous request to define where the current request should begin. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityNotFound`](shapes-1.md#entitynotfound), [`InvalidArgument`](shapes-1.md#invalidargument)

### `ListFieldLevelEncryptionConfigs`

- List all field-level encryption configurations that have been created in CloudFront for this account.
- HTTP: `GET /2020-05-31/field-level-encryption` (success 200)
- CLI: `aws cloudfront list-field-level-encryption-configs`
- boto3: `list_field_level_encryption_configs` (client `cloudfront`)
- IAM actions: `cloudfront:ListFieldLevelEncryptionConfigs`

Request (`ListFieldLevelEncryptionConfigsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Marker` | string | query `Marker` | no |  | Use this when paginating results to indicate where to begin in your list of configurations. The results include configurations in the list that occur after the marker. To get the next page of results, set the `Marker` to the value of the `NextMarker` from the current page's response (which is also the ID of the last configuration on that page). |
| `MaxItems` | integer | query `MaxItems` | no |  | The maximum number of field-level encryption configurations you want in the response body. |

Response (`ListFieldLevelEncryptionConfigsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FieldLevelEncryptionList` | [FieldLevelEncryptionList](shapes-2.md#fieldlevelencryptionlist) | payload |  | Returns a list of all field-level encryption configurations that have been created in CloudFront for this account. |

Errors: [`InvalidArgument`](shapes-1.md#invalidargument)

### `ListFieldLevelEncryptionProfiles`

- Request a list of field-level encryption profiles that have been created in CloudFront for this account.
- HTTP: `GET /2020-05-31/field-level-encryption-profile` (success 200)
- CLI: `aws cloudfront list-field-level-encryption-profiles`
- boto3: `list_field_level_encryption_profiles` (client `cloudfront`)
- IAM actions: `cloudfront:ListFieldLevelEncryptionProfiles`

Request (`ListFieldLevelEncryptionProfilesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Marker` | string | query `Marker` | no |  | Use this when paginating results to indicate where to begin in your list of profiles. The results include profiles in the list that occur after the marker. To get the next page of results, set the `Marker` to the value of the `NextMarker` from the current page's response (which is also the ID of the last profile on that page). |
| `MaxItems` | integer | query `MaxItems` | no |  | The maximum number of field-level encryption profiles you want in the response body. |

Response (`ListFieldLevelEncryptionProfilesResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FieldLevelEncryptionProfileList` | [FieldLevelEncryptionProfileList](shapes-1.md#fieldlevelencryptionprofilelist) | payload |  | Returns a list of the field-level encryption profiles that have been created in CloudFront for this account. |

Errors: [`InvalidArgument`](shapes-1.md#invalidargument)

### `ListFunctions`

- Gets a list of all CloudFront functions in your Amazon Web Services account.<br>You can optionally apply a filter to return only the functions that are in the specified stage, either `DEVELOPMENT` or `LIVE`.<br>You can optionally specify the maximum number of items to receive in the response. If the total number of items in the list exceeds the maximum that you specify, or the default maximum, the response is paginated. To get the next page of items, send a subsequent request that specifies the `NextMarker` value from the current response as the `Marker` value in the subsequent request.
- HTTP: `GET /2020-05-31/function` (success 200)
- CLI: `aws cloudfront list-functions`
- boto3: `list_functions` (client `cloudfront`)
- IAM actions: `cloudfront:ListFunctions`

Request (`ListFunctionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Marker` | string | query `Marker` | no |  | Use this field when paginating results to indicate where to begin in your list of functions. The response includes functions in the list that occur after the marker. To get the next page of the list, set this field's value to the value of `NextMarker` from the current page's response. |
| `MaxItems` | integer | query `MaxItems` | no |  | The maximum number of functions that you want in the response. |
| `Stage` | [FunctionStage](shapes-1.md#functionstage) | query `Stage` | no |  | An optional filter to return only the functions that are in the specified stage, either `DEVELOPMENT` or `LIVE`. |

Response (`ListFunctionsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FunctionList` | [FunctionList](shapes-2.md#functionlist) | payload |  | A list of CloudFront functions. |

Errors: [`InvalidArgument`](shapes-1.md#invalidargument), [`UnsupportedOperation`](shapes-3.md#unsupportedoperation)

### `ListInvalidations`

- Lists invalidation batches.
- HTTP: `GET /2020-05-31/distribution/{DistributionId}/invalidation` (success 200)
- CLI: `aws cloudfront list-invalidations`
- boto3: `list_invalidations` (client `cloudfront`)
- IAM actions: `cloudfront:ListInvalidations`
- Paginated: inputToken `Marker`, outputToken `InvalidationList.NextMarker`, items `InvalidationList.Items`, pageSize `MaxItems`

Request (`ListInvalidationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DistributionId` | string | uri | yes |  | The distribution's ID. |
| `Marker` | string | query `Marker` | no |  | Use this parameter when paginating results to indicate where to begin in your list of invalidation batches. Because the results are returned in decreasing order from most recent to oldest, the most recent results are on the first page, the second page will contain earlier results, and so on. To get the next page of results, set `Marker` to the value of the `NextMarker` from the current page's response. This value is the same as the ID of the last invalidation batch on that page. |
| `MaxItems` | integer | query `MaxItems` | no |  | The maximum number of invalidation batches that you want in the response body. |

Response (`ListInvalidationsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `InvalidationList` | [InvalidationList](shapes-1.md#invalidationlist) | payload |  | Information about invalidation batches. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`InvalidArgument`](shapes-1.md#invalidargument), [`NoSuchDistribution`](shapes-2.md#nosuchdistribution)

### `ListInvalidationsForDistributionTenant`

- Lists the invalidations for a distribution tenant.
- HTTP: `GET /2020-05-31/distribution-tenant/{Id}/invalidation` (success 200)
- CLI: `aws cloudfront list-invalidations-for-distribution-tenant`
- boto3: `list_invalidations_for_distribution_tenant` (client `cloudfront`)
- IAM actions: `cloudfront:ListInvalidationsForDistributionTenant`
- Paginated: inputToken `Marker`, outputToken `InvalidationList.NextMarker`, items `InvalidationList.Items`, pageSize `MaxItems`

Request (`ListInvalidationsForDistributionTenantRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The ID of the distribution tenant. |
| `Marker` | string | query `Marker` | no |  | Use this parameter when paginating results to indicate where to begin in your list of invalidation batches. Because the results are returned in decreasing order from most recent to oldest, the most recent results are on the first page, the second page will contain earlier results, and so on. To get the next page of results, set `Marker` to the value of the `NextMarker` from the current page's response. This value is the same as the ID of the last invalidation batch on that page. |
| `MaxItems` | integer | query `MaxItems` | no |  | The maximum number of invalidations to return for the distribution tenant. |

Response (`ListInvalidationsForDistributionTenantResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `InvalidationList` | [InvalidationList](shapes-1.md#invalidationlist) | payload |  |  |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityNotFound`](shapes-1.md#entitynotfound), [`InvalidArgument`](shapes-1.md#invalidargument)

### `ListKeyGroups`

- Gets a list of key groups.<br>You can optionally specify the maximum number of items to receive in the response. If the total number of items in the list exceeds the maximum that you specify, or the default maximum, the response is paginated. To get the next page of items, send a subsequent request that specifies the `NextMarker` value from the current response as the `Marker` value in the subsequent request.
- HTTP: `GET /2020-05-31/key-group` (success 200)
- CLI: `aws cloudfront list-key-groups`
- boto3: `list_key_groups` (client `cloudfront`)
- IAM actions: `cloudfront:ListKeyGroups`

Request (`ListKeyGroupsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Marker` | string | query `Marker` | no |  | Use this field when paginating results to indicate where to begin in your list of key groups. The response includes key groups in the list that occur after the marker. To get the next page of the list, set this field's value to the value of `NextMarker` from the current page's response. |
| `MaxItems` | integer | query `MaxItems` | no |  | The maximum number of key groups that you want in the response. |

Response (`ListKeyGroupsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `KeyGroupList` | [KeyGroupList](shapes-1.md#keygrouplist) | payload |  | A list of key groups. |

Errors: [`InvalidArgument`](shapes-1.md#invalidargument)

### `ListKeyValueStores`

- Specifies the key value stores to list.
- HTTP: `GET /2020-05-31/key-value-store` (success 200)
- CLI: `aws cloudfront list-key-value-stores`
- boto3: `list_key_value_stores` (client `cloudfront`)
- IAM actions: `cloudfront:ListKeyValueStores`
- Paginated: inputToken `Marker`, outputToken `KeyValueStoreList.NextMarker`, items `KeyValueStoreList.Items`, pageSize `MaxItems`

Request (`ListKeyValueStoresRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Marker` | string | query `Marker` | no |  | The marker associated with the key value stores list. |
| `MaxItems` | integer | query `MaxItems` | no |  | The maximum number of items in the key value stores list. |
| `Status` | string | query `Status` | no |  | The status of the request for the key value stores list. |

Response (`ListKeyValueStoresResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `KeyValueStoreList` | [KeyValueStoreList](shapes-2.md#keyvaluestorelist) | payload |  | The resulting key value stores list. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`InvalidArgument`](shapes-1.md#invalidargument), [`UnsupportedOperation`](shapes-3.md#unsupportedoperation)

Example from the model (`smithy.api#examples` of `ListKeyValueStores`, lines 17769-17792 of the model file, verbatim): To get a list of KeyValueStores

```json
          {
            "title": "To get a list of KeyValueStores",
            "documentation": "The following command retrieves a list of KeyValueStores with READY status.",
            "input": {
              "Status": "READY"
            },
            "output": {
              "KeyValueStoreList": {
                "NextMarker": "",
                "MaxItems": 100,
                "Quantity": 1,
                "Items": [
                  {
                    "Name": "my-keyvaluestore-name",
                    "Id": "54947df8-0e9e-4471-a2f9-9af509fb5889",
                    "Comment": "",
                    "ARN": "arn:aws:cloudfront::123456789012:key-value-store/54947df8-0e9e-4471-a2f9-9af509fb5889",
                    "Status": "READY",
                    "LastModifiedTime": "2023-11-07T18:45:21.069Z"
                  }
                ]
              }
            }
          }
```

### `ListOriginAccessControls`

- Gets the list of CloudFront origin access controls (OACs) in this Amazon Web Services account.<br>You can optionally specify the maximum number of items to receive in the response. If the total number of items in the list exceeds the maximum that you specify, or the default maximum, the response is paginated. To get the next page of items, send another request that specifies the `NextMarker` value from the current response as the `Marker` value in the next request.<br>Note:<br>If you're not using origin access controls for your Amazon Web Services account, the `ListOriginAccessControls` operation doesn't return the `Items` element in the response.
- HTTP: `GET /2020-05-31/origin-access-control` (success 200)
- CLI: `aws cloudfront list-origin-access-controls`
- boto3: `list_origin_access_controls` (client `cloudfront`)
- IAM actions: `cloudfront:ListOriginAccessControls`
- Paginated: inputToken `Marker`, outputToken `OriginAccessControlList.NextMarker`, items `OriginAccessControlList.Items`, pageSize `MaxItems`

Request (`ListOriginAccessControlsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Marker` | string | query `Marker` | no |  | Use this field when paginating results to indicate where to begin in your list of origin access controls. The response includes the items in the list that occur after the marker. To get the next page of the list, set this field's value to the value of `NextMarker` from the current page's response. |
| `MaxItems` | integer | query `MaxItems` | no |  | The maximum number of origin access controls that you want in the response. |

Response (`ListOriginAccessControlsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `OriginAccessControlList` | [OriginAccessControlList](shapes-2.md#originaccesscontrollist) | payload |  | A list of origin access controls. |

Errors: [`InvalidArgument`](shapes-1.md#invalidargument)

### `ListOriginRequestPolicies`

- Gets a list of origin request policies.<br>You can optionally apply a filter to return only the managed policies created by Amazon Web Services, or only the custom policies created in your Amazon Web Services account.<br>You can optionally specify the maximum number of items to receive in the response. If the total number of items in the list exceeds the maximum that you specify, or the default maximum, the response is paginated. To get the next page of items, send a subsequent request that specifies the `NextMarker` value from the current response as the `Marker` value in the subsequent request.
- HTTP: `GET /2020-05-31/origin-request-policy` (success 200)
- CLI: `aws cloudfront list-origin-request-policies`
- boto3: `list_origin_request_policies` (client `cloudfront`)
- IAM actions: `cloudfront:ListOriginRequestPolicies`

Request (`ListOriginRequestPoliciesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Type` | [OriginRequestPolicyType](shapes-2.md#originrequestpolicytype) | query `Type` | no |  | A filter to return only the specified kinds of origin request policies. Valid values are:<br>- `managed` – Returns only the managed policies created by Amazon Web Services.<br>- `custom` – Returns only the custom policies created in your Amazon Web Services account. |
| `Marker` | string | query `Marker` | no |  | Use this field when paginating results to indicate where to begin in your list of origin request policies. The response includes origin request policies in the list that occur after the marker. To get the next page of the list, set this field's value to the value of `NextMarker` from the current page's response. |
| `MaxItems` | integer | query `MaxItems` | no |  | The maximum number of origin request policies that you want in the response. |

Response (`ListOriginRequestPoliciesResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `OriginRequestPolicyList` | [OriginRequestPolicyList](shapes-2.md#originrequestpolicylist) | payload |  | A list of origin request policies. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`InvalidArgument`](shapes-1.md#invalidargument), [`NoSuchOriginRequestPolicy`](shapes-2.md#nosuchoriginrequestpolicy)

### `ListPublicKeys`

- List all public keys that have been added to CloudFront for this account.
- HTTP: `GET /2020-05-31/public-key` (success 200)
- CLI: `aws cloudfront list-public-keys`
- boto3: `list_public_keys` (client `cloudfront`)
- IAM actions: `cloudfront:ListPublicKeys`
- Paginated: inputToken `Marker`, outputToken `PublicKeyList.NextMarker`, items `PublicKeyList.Items`, pageSize `MaxItems`

Request (`ListPublicKeysRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Marker` | string | query `Marker` | no |  | Use this when paginating results to indicate where to begin in your list of public keys. The results include public keys in the list that occur after the marker. To get the next page of results, set the `Marker` to the value of the `NextMarker` from the current page's response (which is also the ID of the last public key on that page). |
| `MaxItems` | integer | query `MaxItems` | no |  | The maximum number of public keys you want in the response body. |

Response (`ListPublicKeysResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PublicKeyList` | [PublicKeyList](shapes-2.md#publickeylist) | payload |  | Returns a list of all public keys that have been added to CloudFront for this account. |

Errors: [`InvalidArgument`](shapes-1.md#invalidargument)

### `ListRealtimeLogConfigs`

- Gets a list of real-time log configurations.<br>You can optionally specify the maximum number of items to receive in the response. If the total number of items in the list exceeds the maximum that you specify, or the default maximum, the response is paginated. To get the next page of items, send a subsequent request that specifies the `NextMarker` value from the current response as the `Marker` value in the subsequent request.
- HTTP: `GET /2020-05-31/realtime-log-config` (success 200)
- CLI: `aws cloudfront list-realtime-log-configs`
- boto3: `list_realtime_log_configs` (client `cloudfront`)
- IAM actions: `cloudfront:ListRealtimeLogConfigs`

Request (`ListRealtimeLogConfigsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxItems` | integer | query `MaxItems` | no |  | The maximum number of real-time log configurations that you want in the response. |
| `Marker` | string | query `Marker` | no |  | Use this field when paginating results to indicate where to begin in your list of real-time log configurations. The response includes real-time log configurations in the list that occur after the marker. To get the next page of the list, set this field's value to the value of `NextMarker` from the current page's response. |

Response (`ListRealtimeLogConfigsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RealtimeLogConfigs` | [RealtimeLogConfigs](shapes-2.md#realtimelogconfigs) | payload |  | A list of real-time log configurations. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`InvalidArgument`](shapes-1.md#invalidargument), [`NoSuchRealtimeLogConfig`](shapes-2.md#nosuchrealtimelogconfig)

### `ListResponseHeadersPolicies`

- Gets a list of response headers policies.<br>You can optionally apply a filter to get only the managed policies created by Amazon Web Services, or only the custom policies created in your Amazon Web Services account.<br>You can optionally specify the maximum number of items to receive in the response. If the total number of items in the list exceeds the maximum that you specify, or the default maximum, the response is paginated. To get the next page of items, send a subsequent request that specifies the `NextMarker` value from the current response as the `Marker` value in the subsequent request.
- HTTP: `GET /2020-05-31/response-headers-policy` (success 200)
- CLI: `aws cloudfront list-response-headers-policies`
- boto3: `list_response_headers_policies` (client `cloudfront`)
- IAM actions: `cloudfront:ListResponseHeadersPolicies`

Request (`ListResponseHeadersPoliciesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Type` | [ResponseHeadersPolicyType](shapes-2.md#responseheaderspolicytype) | query `Type` | no |  | A filter to get only the specified kind of response headers policies. Valid values are:<br>- `managed` – Gets only the managed policies created by Amazon Web Services.<br>- `custom` – Gets only the custom policies created in your Amazon Web Services account. |
| `Marker` | string | query `Marker` | no |  | Use this field when paginating results to indicate where to begin in your list of response headers policies. The response includes response headers policies in the list that occur after the marker. To get the next page of the list, set this field's value to the value of `NextMarker` from the current page's response. |
| `MaxItems` | integer | query `MaxItems` | no |  | The maximum number of response headers policies that you want to get in the response. |

Response (`ListResponseHeadersPoliciesResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ResponseHeadersPolicyList` | [ResponseHeadersPolicyList](shapes-2.md#responseheaderspolicylist) | payload |  | A list of response headers policies. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`InvalidArgument`](shapes-1.md#invalidargument), [`NoSuchResponseHeadersPolicy`](shapes-2.md#nosuchresponseheaderspolicy)

### `ListStreamingDistributions`

- List streaming distributions.
- HTTP: `GET /2020-05-31/streaming-distribution` (success 200)
- CLI: `aws cloudfront list-streaming-distributions`
- boto3: `list_streaming_distributions` (client `cloudfront`)
- IAM actions: `cloudfront:ListStreamingDistributions`
- Paginated: inputToken `Marker`, outputToken `StreamingDistributionList.NextMarker`, items `StreamingDistributionList.Items`, pageSize `MaxItems`

Request (`ListStreamingDistributionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Marker` | string | query `Marker` | no |  | The value that you provided for the `Marker` request parameter. |
| `MaxItems` | integer | query `MaxItems` | no |  | The value that you provided for the `MaxItems` request parameter. |

Response (`ListStreamingDistributionsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `StreamingDistributionList` | [StreamingDistributionList](shapes-3.md#streamingdistributionlist) | payload |  | The `StreamingDistributionList` type. |

Errors: [`InvalidArgument`](shapes-1.md#invalidargument)

### `ListTagsForResource`

- List tags for a CloudFront resource. For more information, see [Tagging a distribution](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/tagging.html) in the Amazon CloudFront Developer Guide.
- HTTP: `GET /2020-05-31/tagging` (success 200)
- CLI: `aws cloudfront list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `cloudfront`)
- IAM actions: `cloudfront:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Resource` | string | query `Resource` | yes | pattern `^arn:aws(-[a-z]+)*:cloudfront::[0-9]{12}:` | An ARN of a CloudFront resource. |

Response (`ListTagsForResourceResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | [Tags](shapes-3.md#tags) | payload |  | A complex type that contains zero or more `Tag` elements. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidTagging`](shapes-1.md#invalidtagging), [`NoSuchResource`](shapes-2.md#nosuchresource)

### `ListTrustStores`

- Lists trust stores.
- HTTP: `POST /2020-05-31/trust-stores` (success 200)
- CLI: `aws cloudfront list-trust-stores`
- boto3: `list_trust_stores` (client `cloudfront`)
- IAM actions: `cloudfront:ListTrustStores`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, items `TrustStoreList`, pageSize `MaxItems`

Request (`ListTrustStoresRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Marker` | string | body | no |  | Use this field when paginating results to indicate where to begin in your list. The response includes items in the list that occur after the marker. To get the next page of the list, set this field's value to the value of `NextMarker` from the current page's response. |
| `MaxItems` | integer | body | no |  | The maximum number of trust stores that you want returned in the response. |

Response (`ListTrustStoresResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextMarker` | string | body |  | Indicates the next page of trust stores. To get the next page of the list, use this value in the `Marker` field of your request. |
| `TrustStoreList` | list<[TrustStoreSummary](shapes-3.md#truststoresummary)> | body |  | The trust store list. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityNotFound`](shapes-1.md#entitynotfound), [`InvalidArgument`](shapes-1.md#invalidargument)

### `ListVpcOrigins`

- List the CloudFront VPC origins in your account.
- HTTP: `GET /2020-05-31/vpc-origin` (success 200)
- CLI: `aws cloudfront list-vpc-origins`
- boto3: `list_vpc_origins` (client `cloudfront`)
- IAM actions: `cloudfront:ListVpcOrigins`

Request (`ListVpcOriginsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Marker` | string | query `Marker` | no |  | The marker associated with the VPC origins list. |
| `MaxItems` | integer | query `MaxItems` | no |  | The maximum number of items included in the list. |

Response (`ListVpcOriginsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `VpcOriginList` | [VpcOriginList](shapes-4.md#vpcoriginlist) | payload |  | List of VPC origins. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityNotFound`](shapes-1.md#entitynotfound), [`InvalidArgument`](shapes-1.md#invalidargument), [`UnsupportedOperation`](shapes-3.md#unsupportedoperation)

Example from the model (`smithy.api#examples` of `ListVpcOrigins`, lines 18421-18443 of the model file, verbatim): To list VPC origins

```json
          {
            "title": "To list VPC origins",
            "documentation": "The following command lists VPC origins:",
            "output": {
              "VpcOriginList": {
                "Items": [
                  {
                    "Status": "Deployed",
                    "Name": "my-vpcorigin-name",
                    "CreatedTime": "2024-10-15T17:19:42.318Z",
                    "LastModifiedTime": "2024-10-15T17:24:35.188Z",
                    "Id": "vo_BQwjxxQxjCaBcQLzJUFkDM",
                    "Arn": "arn:aws:cloudfront::123456789012:vpcorigin/vo_BQwjxxQxjCaBcQLzJUFkDM",
                    "OriginEndpointArn": "arn:aws:elasticloadbalancing:us-west-2:123456789012:loadbalancer/app/my-alb-us-west-2/e6aa5c7d26415c6d"
                  }
                ],
                "MaxItems": 100,
                "Quantity": 1,
                "Marker": "a",
                "IsTruncated": true
              }
            }
          }
```

### `PublishConnectionFunction`

- Publishes a connection function.
- HTTP: `POST /2020-05-31/connection-function/{Id}/publish` (success 200)
- CLI: `aws cloudfront publish-connection-function`
- boto3: `publish_connection_function` (client `cloudfront`)
- IAM actions: `cloudfront:PublishConnectionFunction`

Request (`PublishConnectionFunctionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes | length 1..64 | The connection function ID. |
| `IfMatch` | string | header `If-Match` | yes |  | The current version (`ETag` value) of the connection function. |

Response (`PublishConnectionFunctionResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConnectionFunctionSummary` | [ConnectionFunctionSummary](shapes-2.md#connectionfunctionsummary) | payload |  | The connection function summary. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityNotFound`](shapes-1.md#entitynotfound), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`PreconditionFailed`](shapes-2.md#preconditionfailed), [`UnsupportedOperation`](shapes-3.md#unsupportedoperation)

### `PublishFunction`

- Publishes a CloudFront function by copying the function code from the `DEVELOPMENT` stage to `LIVE`. This automatically updates all cache behaviors that are using this function to use the newly published copy in the `LIVE` stage.<br>When a function is published to the `LIVE` stage, you can attach the function to a distribution's cache behavior, using the function's Amazon Resource Name (ARN).<br>To publish a function, you must provide the function's name and version (`ETag` value). To get these values, you can use `ListFunctions` and `DescribeFunction`.
- HTTP: `POST /2020-05-31/function/{Name}/publish` (success 200)
- CLI: `aws cloudfront publish-function`
- boto3: `publish_function` (client `cloudfront`)
- IAM actions: `cloudfront:PublishFunction`

Request (`PublishFunctionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9-_]{1,64}$` | The name of the function that you are publishing. |
| `IfMatch` | string | header `If-Match` | yes |  | The current version (`ETag` value) of the function that you are publishing, which you can get using `DescribeFunction`. |

Response (`PublishFunctionResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FunctionSummary` | [FunctionSummary](shapes-2.md#functionsummary) | payload |  | Contains configuration information and metadata about a CloudFront function. |

Errors: [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`NoSuchFunctionExists`](shapes-2.md#nosuchfunctionexists), [`PreconditionFailed`](shapes-2.md#preconditionfailed), [`UnsupportedOperation`](shapes-3.md#unsupportedoperation)

### `PutResourcePolicy`

- Creates a resource control policy for a given CloudFront resource.
- HTTP: `POST /2020-05-31/put-resource-policy` (success 200)
- CLI: `aws cloudfront put-resource-policy`
- boto3: `put_resource_policy` (client `cloudfront`)
- IAM actions: `cloudfront:PutResourcePolicy`

Request (`PutResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | body | yes |  | The Amazon Resource Name (ARN) of the CloudFront resource for which the policy is being created. |
| `PolicyDocument` | string | body | yes |  | The JSON-formatted resource policy to create. |

Response (`PutResourcePolicyResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | body |  | The Amazon Resource Name (ARN) of the CloudFront resource for which the policy was created. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityNotFound`](shapes-1.md#entitynotfound), [`IllegalUpdate`](shapes-1.md#illegalupdate), [`InvalidArgument`](shapes-1.md#invalidargument), [`PreconditionFailed`](shapes-2.md#preconditionfailed), [`UnsupportedOperation`](shapes-3.md#unsupportedoperation)

### `TagResource`

- Add tags to a CloudFront resource. For more information, see [Tagging a distribution](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/tagging.html) in the Amazon CloudFront Developer Guide.
- HTTP: `POST /2020-05-31/tagging?Operation=Tag` (success 204)
- CLI: `aws cloudfront tag-resource`
- boto3: `tag_resource` (client `cloudfront`)
- IAM actions: `cloudfront:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Resource` | string | query `Resource` | yes | pattern `^arn:aws(-[a-z]+)*:cloudfront::[0-9]{12}:` | An ARN of a CloudFront resource. |
| `Tags` | [Tags](shapes-3.md#tags) | payload | yes |  | A complex type that contains zero or more `Tag` elements. |

Response: none

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidTagging`](shapes-1.md#invalidtagging), [`NoSuchResource`](shapes-2.md#nosuchresource)

### `TestConnectionFunction`

- Tests a connection function.
- HTTP: `POST /2020-05-31/connection-function/{Id}/test` (success 200)
- CLI: `aws cloudfront test-connection-function`
- boto3: `test_connection_function` (client `cloudfront`)
- IAM actions: `cloudfront:TestConnectionFunction`

Request (`TestConnectionFunctionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes | length 1..64 | The connection function ID. |
| `IfMatch` | string | header `If-Match` | yes |  | The current version (`ETag` value) of the connection function. |
| `Stage` | [FunctionStage](shapes-1.md#functionstage) | body | no |  | The connection function stage. |
| `ConnectionObject` | blob | body | yes | length 0..40960; sensitive | The connection object. |

Response (`TestConnectionFunctionResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConnectionFunctionTestResult` | [ConnectionFunctionTestResult](shapes-2.md#connectionfunctiontestresult) | payload |  | The connection function test result. |

Errors: [`EntityNotFound`](shapes-1.md#entitynotfound), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`PreconditionFailed`](shapes-2.md#preconditionfailed), [`TestFunctionFailed`](shapes-3.md#testfunctionfailed), [`UnsupportedOperation`](shapes-3.md#unsupportedoperation)

### `TestFunction`

- Tests a CloudFront function.<br>To test a function, you provide an event object that represents an HTTP request or response that your CloudFront distribution could receive in production. CloudFront runs the function, passing it the event object that you provided, and returns the function's result (the modified event object) in the response. The response also contains function logs and error messages, if any exist. For more information about testing functions, see [Testing functions](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/managing-functions.html#test-function) in the Amazon CloudFront Developer Guide.<br>To test a function, you provide the function's name and version (`ETag` value) along with the event object. To get the function's name and version, you can use `ListFunctions` and `DescribeFunction`.
- HTTP: `POST /2020-05-31/function/{Name}/test` (success 200)
- CLI: `aws cloudfront test-function`
- boto3: `test_function` (client `cloudfront`)
- IAM actions: `cloudfront:TestFunction`

Request (`TestFunctionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9-_]{1,64}$` | The name of the function that you are testing. |
| `IfMatch` | string | header `If-Match` | yes |  | The current version (`ETag` value) of the function that you are testing, which you can get using `DescribeFunction`. |
| `Stage` | [FunctionStage](shapes-1.md#functionstage) | body | no |  | The stage of the function that you are testing, either `DEVELOPMENT` or `LIVE`. |
| `EventObject` | blob | body | yes | length 0..40960; sensitive | The event object to test the function with. For more information about the structure of the event object, see [Testing functions](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/managing-functions.html#test-function) in the Amazon CloudFront Developer Guide. |

Response (`TestFunctionResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TestResult` | [TestResult](shapes-3.md#testresult) | payload |  | An object that represents the result of running the function with the provided event object. |

Errors: [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`NoSuchFunctionExists`](shapes-2.md#nosuchfunctionexists), [`TestFunctionFailed`](shapes-3.md#testfunctionfailed), [`UnsupportedOperation`](shapes-3.md#unsupportedoperation)

### `UntagResource`

- Remove tags from a CloudFront resource. For more information, see [Tagging a distribution](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/tagging.html) in the Amazon CloudFront Developer Guide.
- HTTP: `POST /2020-05-31/tagging?Operation=Untag` (success 204)
- CLI: `aws cloudfront untag-resource`
- boto3: `untag_resource` (client `cloudfront`)
- IAM actions: `cloudfront:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Resource` | string | query `Resource` | yes | pattern `^arn:aws(-[a-z]+)*:cloudfront::[0-9]{12}:` | An ARN of a CloudFront resource. |
| `TagKeys` | [TagKeys](shapes-3.md#tagkeys) | payload | yes |  | A complex type that contains zero or more `Tag` key elements. |

Response: none

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidTagging`](shapes-1.md#invalidtagging), [`NoSuchResource`](shapes-2.md#nosuchresource)

### `UpdateAnycastIpList`

- Updates an Anycast static IP list.
- HTTP: `PUT /2020-05-31/anycast-ip-list/{Id}` (success 200)
- CLI: `aws cloudfront update-anycast-ip-list`
- boto3: `update_anycast_ip_list` (client `cloudfront`)
- IAM actions: `cloudfront:UpdateAnycastIpList`

Request (`UpdateAnycastIpListRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The ID of the Anycast static IP list. |
| `IpAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | body | no |  | The IP address type for the Anycast static IP list. You can specify one of the following options:<br>- `ipv4` only<br>- `ipv6` only<br>- `dualstack` - Allocate a list of both IPv4 and IPv6 addresses |
| `IpamCidrConfigs` | list<[IpamCidrConfig](shapes-1.md#ipamcidrconfig)> | body | no |  | A list of IPAM CIDR configurations that specify the IP address ranges and IPAM pool settings for updating the Anycast static IP list. |
| `IfMatch` | string | header `If-Match` | yes |  | The current version (ETag value) of the Anycast static IP list that you are updating. |

Response (`UpdateAnycastIpListResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AnycastIpList` | [AnycastIpList](shapes-1.md#anycastiplist) | payload |  |  |
| `ETag` | string | header `ETag` |  | The current version of the Anycast static IP list. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityNotFound`](shapes-1.md#entitynotfound), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`PreconditionFailed`](shapes-2.md#preconditionfailed), [`UnsupportedOperation`](shapes-3.md#unsupportedoperation)

### `UpdateCachePolicy`

- Updates a cache policy configuration.<br>When you update a cache policy configuration, all the fields are updated with the values provided in the request. You cannot update some fields independent of others. To update a cache policy configuration:<br>- Use `GetCachePolicyConfig` to get the current configuration.<br>- Locally modify the fields in the cache policy configuration that you want to update.<br>- Call `UpdateCachePolicy` by providing the entire cache policy configuration, including the fields that you modified and those that you didn't.<br>Important:<br>If your minimum TTL is greater than 0, CloudFront will cache content for at least the duration specified in the cache policy's minimum TTL, even if the `Cache-Control: no-cache`, `no-store`, or `private` directives are present in the origin headers.
- HTTP: `PUT /2020-05-31/cache-policy/{Id}` (success 200)
- CLI: `aws cloudfront update-cache-policy`
- boto3: `update_cache_policy` (client `cloudfront`)
- IAM actions: `cloudfront:UpdateCachePolicy`

Request (`UpdateCachePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CachePolicyConfig` | [CachePolicyConfig](shapes-2.md#cachepolicyconfig) | payload | yes |  | A cache policy configuration. |
| `Id` | string | uri | yes |  | The unique identifier for the cache policy that you are updating. The identifier is returned in a cache behavior's `CachePolicyId` field in the response to `GetDistributionConfig`. |
| `IfMatch` | string | header `If-Match` | no |  | The version of the cache policy that you are updating. The version is returned in the cache policy's `ETag` field in the response to `GetCachePolicyConfig`. |

Response (`UpdateCachePolicyResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CachePolicy` | [CachePolicy](shapes-2.md#cachepolicy) | payload |  | A cache policy. |
| `ETag` | string | header `ETag` |  | The current version of the cache policy. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`CachePolicyAlreadyExists`](shapes-1.md#cachepolicyalreadyexists), [`IllegalUpdate`](shapes-1.md#illegalupdate), [`InconsistentQuantities`](shapes-1.md#inconsistentquantities), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`NoSuchCachePolicy`](shapes-2.md#nosuchcachepolicy), [`PreconditionFailed`](shapes-2.md#preconditionfailed), [`TooManyCookiesInCachePolicy`](shapes-3.md#toomanycookiesincachepolicy), [`TooManyHeadersInCachePolicy`](shapes-3.md#toomanyheadersincachepolicy), [`TooManyQueryStringsInCachePolicy`](shapes-3.md#toomanyquerystringsincachepolicy)

### `UpdateCloudFrontOriginAccessIdentity`

- Update an origin access identity.
- HTTP: `PUT /2020-05-31/origin-access-identity/cloudfront/{Id}/config` (success 200)
- CLI: `aws cloudfront update-cloud-front-origin-access-identity`
- boto3: `update_cloud_front_origin_access_identity` (client `cloudfront`)
- IAM actions: `cloudfront:UpdateCloudFrontOriginAccessIdentity`

Request (`UpdateCloudFrontOriginAccessIdentityRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CloudFrontOriginAccessIdentityConfig` | [CloudFrontOriginAccessIdentityConfig](shapes-1.md#cloudfrontoriginaccessidentityconfig) | payload | yes |  | The identity's configuration information. |
| `Id` | string | uri | yes |  | The identity's id. |
| `IfMatch` | string | header `If-Match` | no |  | The value of the `ETag` header that you received when retrieving the identity's configuration. For example: `E2QWRUHAPOMQZL`. |

Response (`UpdateCloudFrontOriginAccessIdentityResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CloudFrontOriginAccessIdentity` | [CloudFrontOriginAccessIdentity](shapes-1.md#cloudfrontoriginaccessidentity) | payload |  | The origin access identity's information. |
| `ETag` | string | header `ETag` |  | The current version of the configuration. For example: `E2QWRUHAPOMQZL`. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`IllegalUpdate`](shapes-1.md#illegalupdate), [`InconsistentQuantities`](shapes-1.md#inconsistentquantities), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`MissingBody`](shapes-2.md#missingbody), [`NoSuchCloudFrontOriginAccessIdentity`](shapes-2.md#nosuchcloudfrontoriginaccessidentity), [`PreconditionFailed`](shapes-2.md#preconditionfailed)

### `UpdateConnectionFunction`

- Updates a connection function.
- HTTP: `PUT /2020-05-31/connection-function/{Id}` (success 200)
- CLI: `aws cloudfront update-connection-function`
- boto3: `update_connection_function` (client `cloudfront`)
- IAM actions: `cloudfront:UpdateConnectionFunction`

Request (`UpdateConnectionFunctionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes | length 1..64 | The connection function ID. |
| `IfMatch` | string | header `If-Match` | yes |  | The current version (`ETag` value) of the connection function you are updating. |
| `ConnectionFunctionConfig` | [FunctionConfig](shapes-2.md#functionconfig) | body | yes |  |  |
| `ConnectionFunctionCode` | blob | body | yes | length 1..40960; sensitive | The connection function code. |

Response (`UpdateConnectionFunctionResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConnectionFunctionSummary` | [ConnectionFunctionSummary](shapes-2.md#connectionfunctionsummary) | payload |  | The connection function summary. |
| `ETag` | string | header `ETag` |  | The version identifier for the current version of the connection function. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityNotFound`](shapes-1.md#entitynotfound), [`EntitySizeLimitExceeded`](shapes-1.md#entitysizelimitexceeded), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`PreconditionFailed`](shapes-2.md#preconditionfailed), [`UnsupportedOperation`](shapes-3.md#unsupportedoperation)

### `UpdateConnectionGroup`

- Updates a connection group.
- HTTP: `PUT /2020-05-31/connection-group/{Id}` (success 200)
- CLI: `aws cloudfront update-connection-group`
- boto3: `update_connection_group` (client `cloudfront`)
- IAM actions: `cloudfront:UpdateConnectionGroup`

Request (`UpdateConnectionGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The ID of the connection group. |
| `Ipv6Enabled` | boolean | body | no |  | Enable IPv6 for the connection group. For more information, see [Enable IPv6](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/distribution-web-values-specify.html#DownloadDistValuesEnableIPv6) in the Amazon CloudFront Developer Guide. |
| `IfMatch` | string | header `If-Match` | yes |  | The value of the `ETag` header that you received when retrieving the connection group that you're updating. |
| `AnycastIpListId` | string | body | no |  | The ID of the Anycast static IP list. |
| `Enabled` | boolean | body | no |  | Whether the connection group is enabled. |
| `ViewerFallback` | [ViewerFallback](shapes-3.md#viewerfallback) | body | no |  | The distribution whose certificate CloudFront uses for viewer requests that arrive on the connection group's Anycast static IPs without Server Name Indication (SNI). |

Response (`UpdateConnectionGroupResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConnectionGroup` | [ConnectionGroup](shapes-3.md#connectiongroup) | payload |  | The connection group that you updated. |
| `ETag` | string | header `ETag` |  | The current version of the connection group. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityAlreadyExists`](shapes-1.md#entityalreadyexists), [`EntityLimitExceeded`](shapes-1.md#entitylimitexceeded), [`EntityNotFound`](shapes-1.md#entitynotfound), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`PreconditionFailed`](shapes-2.md#preconditionfailed), [`ResourceInUse`](shapes-2.md#resourceinuse)

### `UpdateContinuousDeploymentPolicy`

- Updates a continuous deployment policy. You can update a continuous deployment policy to enable or disable it, to change the percentage of traffic that it sends to the staging distribution, or to change the staging distribution that it sends traffic to.<br>When you update a continuous deployment policy configuration, all the fields are updated with the values that are provided in the request. You cannot update some fields independent of others. To update a continuous deployment policy configuration:<br>- Use `GetContinuousDeploymentPolicyConfig` to get the current configuration.<br>- Locally modify the fields in the continuous deployment policy configuration that you want to update.<br>- Use `UpdateContinuousDeploymentPolicy`, providing the entire continuous deployment policy configuration, including the fields that you modified and those that you didn't.
- HTTP: `PUT /2020-05-31/continuous-deployment-policy/{Id}` (success 200)
- CLI: `aws cloudfront update-continuous-deployment-policy`
- boto3: `update_continuous_deployment_policy` (client `cloudfront`)
- IAM actions: `cloudfront:UpdateContinuousDeploymentPolicy`

Request (`UpdateContinuousDeploymentPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ContinuousDeploymentPolicyConfig` | [ContinuousDeploymentPolicyConfig](shapes-3.md#continuousdeploymentpolicyconfig) | payload | yes |  | The continuous deployment policy configuration. |
| `Id` | string | uri | yes |  | The identifier of the continuous deployment policy that you are updating. |
| `IfMatch` | string | header `If-Match` | no |  | The current version (`ETag` value) of the continuous deployment policy that you are updating. |

Response (`UpdateContinuousDeploymentPolicyResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ContinuousDeploymentPolicy` | [ContinuousDeploymentPolicy](shapes-3.md#continuousdeploymentpolicy) | payload |  | A continuous deployment policy. |
| `ETag` | string | header `ETag` |  | The version identifier for the current version of the continuous deployment policy. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`InconsistentQuantities`](shapes-1.md#inconsistentquantities), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`NoSuchContinuousDeploymentPolicy`](shapes-2.md#nosuchcontinuousdeploymentpolicy), [`PreconditionFailed`](shapes-2.md#preconditionfailed), [`StagingDistributionInUse`](shapes-3.md#stagingdistributioninuse)

### `UpdateDistribution`

- Updates the configuration for a CloudFront distribution.<br>The update process includes getting the current distribution configuration, updating it to make your changes, and then submitting an `UpdateDistribution` request to make the updates.<br>To update a web distribution using the CloudFront API<br>- Use `GetDistributionConfig` to get the current configuration, including the version identifier (`ETag`).<br>- Update the distribution configuration that was returned in the response. Note the following important requirements and restrictions:<br>- You must copy the `ETag` field value from the response. (You'll use it for the `IfMatch` parameter in your request.) Then, remove the `ETag` field from the distribution configuration.<br>- You can't change the value of `CallerReference`.<br>- Submit an `UpdateDistribution` request, providing the updated distribution configuration. The new configuration replaces the existing configuration. The values that you specify in an `UpdateDistribution` request are not merged into your existing configuration. Make sure to include all fields: the ones that you modified and also the ones that you didn't.
- HTTP: `PUT /2020-05-31/distribution/{Id}/config` (success 200)
- CLI: `aws cloudfront update-distribution`
- boto3: `update_distribution` (client `cloudfront`)
- IAM actions: `cloudfront:GetVpcOrigin`, `cloudfront:UpdateDistribution`

Request (`UpdateDistributionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DistributionConfig` | [DistributionConfig](shapes-3.md#distributionconfig) | payload | yes |  | The distribution's configuration information. |
| `Id` | string | uri | yes |  | The distribution's id. |
| `IfMatch` | string | header `If-Match` | no |  | The value of the `ETag` header that you received when retrieving the distribution's configuration. For example: `E2QWRUHAPOMQZL`. |

Response (`UpdateDistributionResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Distribution` | [Distribution](shapes-3.md#distribution) | payload |  | The distribution's information. |
| `ETag` | string | header `ETag` |  | The current version of the configuration. For example: `E2QWRUHAPOMQZL`. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`CNAMEAlreadyExists`](shapes-1.md#cnamealreadyexists), [`ContinuousDeploymentPolicyInUse`](shapes-1.md#continuousdeploymentpolicyinuse), [`EntityLimitExceeded`](shapes-1.md#entitylimitexceeded), [`EntityNotFound`](shapes-1.md#entitynotfound), [`IllegalFieldLevelEncryptionConfigAssociationWithCacheBehavior`](shapes-1.md#illegalfieldlevelencryptionconfigassociationwithcachebehavior), [`IllegalOriginAccessConfiguration`](shapes-1.md#illegaloriginaccessconfiguration), [`IllegalUpdate`](shapes-1.md#illegalupdate), [`InconsistentQuantities`](shapes-1.md#inconsistentquantities), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidDefaultRootObject`](shapes-1.md#invaliddefaultrootobject), [`InvalidDomainNameForOriginAccessControl`](shapes-1.md#invaliddomainnamefororiginaccesscontrol), [`InvalidErrorCode`](shapes-1.md#invaliderrorcode), [`InvalidForwardCookies`](shapes-1.md#invalidforwardcookies), [`InvalidFunctionAssociation`](shapes-1.md#invalidfunctionassociation), [`InvalidGeoRestrictionParameter`](shapes-1.md#invalidgeorestrictionparameter), [`InvalidHeadersForS3Origin`](shapes-1.md#invalidheadersfors3origin), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`InvalidLambdaFunctionAssociation`](shapes-1.md#invalidlambdafunctionassociation), [`InvalidLocationCode`](shapes-1.md#invalidlocationcode), [`InvalidMinimumProtocolVersion`](shapes-1.md#invalidminimumprotocolversion), [`InvalidOriginAccessControl`](shapes-1.md#invalidoriginaccesscontrol), [`InvalidOriginAccessIdentity`](shapes-1.md#invalidoriginaccessidentity), [`InvalidOriginKeepaliveTimeout`](shapes-1.md#invalidoriginkeepalivetimeout), [`InvalidOriginReadTimeout`](shapes-1.md#invalidoriginreadtimeout), [`InvalidQueryStringParameters`](shapes-1.md#invalidquerystringparameters), [`InvalidRelativePath`](shapes-1.md#invalidrelativepath), [`InvalidRequiredProtocol`](shapes-1.md#invalidrequiredprotocol), [`InvalidResponseCode`](shapes-1.md#invalidresponsecode), [`InvalidTTLOrder`](shapes-1.md#invalidttlorder), [`InvalidViewerCertificate`](shapes-1.md#invalidviewercertificate), [`InvalidWebACLId`](shapes-1.md#invalidwebaclid), [`MissingBody`](shapes-2.md#missingbody), [`NoSuchCachePolicy`](shapes-2.md#nosuchcachepolicy), [`NoSuchContinuousDeploymentPolicy`](shapes-2.md#nosuchcontinuousdeploymentpolicy), [`NoSuchDistribution`](shapes-2.md#nosuchdistribution), [`NoSuchFieldLevelEncryptionConfig`](shapes-2.md#nosuchfieldlevelencryptionconfig), [`NoSuchOrigin`](shapes-2.md#nosuchorigin), [`NoSuchOriginRequestPolicy`](shapes-2.md#nosuchoriginrequestpolicy), [`NoSuchRealtimeLogConfig`](shapes-2.md#nosuchrealtimelogconfig), [`NoSuchResponseHeadersPolicy`](shapes-2.md#nosuchresponseheaderspolicy), [`PreconditionFailed`](shapes-2.md#preconditionfailed), [`RealtimeLogConfigOwnerMismatch`](shapes-2.md#realtimelogconfigownermismatch), [`StagingDistributionInUse`](shapes-3.md#stagingdistributioninuse), [`TooManyCacheBehaviors`](shapes-3.md#toomanycachebehaviors), [`TooManyCertificates`](shapes-3.md#toomanycertificates), [`TooManyCookieNamesInWhiteList`](shapes-3.md#toomanycookienamesinwhitelist), [`TooManyDistributionCNAMEs`](shapes-3.md#toomanydistributioncnames), [`TooManyDistributionsAssociatedToCachePolicy`](shapes-3.md#toomanydistributionsassociatedtocachepolicy), [`TooManyDistributionsAssociatedToFieldLevelEncryptionConfig`](shapes-3.md#toomanydistributionsassociatedtofieldlevelencryptionconfig), [`TooManyDistributionsAssociatedToKeyGroup`](shapes-3.md#toomanydistributionsassociatedtokeygroup), [`TooManyDistributionsAssociatedToOriginAccessControl`](shapes-3.md#toomanydistributionsassociatedtooriginaccesscontrol), [`TooManyDistributionsAssociatedToOriginRequestPolicy`](shapes-3.md#toomanydistributionsassociatedtooriginrequestpolicy), [`TooManyDistributionsAssociatedToResponseHeadersPolicy`](shapes-3.md#toomanydistributionsassociatedtoresponseheaderspolicy), [`TooManyDistributionsWithFunctionAssociations`](shapes-3.md#toomanydistributionswithfunctionassociations), [`TooManyDistributionsWithLambdaAssociations`](shapes-3.md#toomanydistributionswithlambdaassociations), [`TooManyDistributionsWithSingleFunctionARN`](shapes-3.md#toomanydistributionswithsinglefunctionarn), [`TooManyFunctionAssociations`](shapes-3.md#toomanyfunctionassociations), [`TooManyHeadersInForwardedValues`](shapes-3.md#toomanyheadersinforwardedvalues), [`TooManyKeyGroupsAssociatedToDistribution`](shapes-3.md#toomanykeygroupsassociatedtodistribution), [`TooManyLambdaFunctionAssociations`](shapes-3.md#toomanylambdafunctionassociations), [`TooManyOriginCustomHeaders`](shapes-3.md#toomanyorigincustomheaders), [`TooManyOriginGroupsPerDistribution`](shapes-3.md#toomanyorigingroupsperdistribution), [`TooManyOrigins`](shapes-3.md#toomanyorigins), [`TooManyQueryStringParameters`](shapes-3.md#toomanyquerystringparameters), [`TooManyTrustedSigners`](shapes-3.md#toomanytrustedsigners), [`TrustedKeyGroupDoesNotExist`](shapes-3.md#trustedkeygroupdoesnotexist), [`TrustedSignerDoesNotExist`](shapes-3.md#trustedsignerdoesnotexist)

### `UpdateDistributionTenant`

- Updates a distribution tenant.
- HTTP: `PUT /2020-05-31/distribution-tenant/{Id}` (success 200)
- CLI: `aws cloudfront update-distribution-tenant`
- boto3: `update_distribution_tenant` (client `cloudfront`)
- IAM actions: `cloudfront:GetVpcOrigin`, `cloudfront:UpdateDistributionTenant`

Request (`UpdateDistributionTenantRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The ID of the distribution tenant. |
| `DistributionId` | string | body | no |  | The ID for the multi-tenant distribution. |
| `Domains` | list<[DomainItem](shapes-3.md#domainitem)> | body | no |  | The domains to update for the distribution tenant. A domain object can contain only a domain property. You must specify at least one domain. Each distribution tenant can have up to 5 domains. |
| `Customizations` | [Customizations](shapes-4.md#customizations) | body | no |  | Customizations for the distribution tenant. For each distribution tenant, you can specify the geographic restrictions, and the Amazon Resource Names (ARNs) for the ACM certificate and WAF web ACL. These are specific values that you can override or disable from the multi-tenant distribution that was used to create the distribution tenant. |
| `Parameters` | list<[Parameter](shapes-2.md#parameter)> | body | no |  | A list of parameter values to add to the resource. A parameter is specified as a key-value pair. A valid parameter value must exist for any parameter that is marked as required in the multi-tenant distribution. |
| `ConnectionGroupId` | string | body | no |  | The ID of the target connection group. |
| `IfMatch` | string | header `If-Match` | yes |  | The value of the `ETag` header that you received when retrieving the distribution tenant to update. This value is returned in the response of the `GetDistributionTenant` API operation. |
| `ManagedCertificateRequest` | [ManagedCertificateRequest](shapes-3.md#managedcertificaterequest) | body | no |  | An object that contains the CloudFront managed ACM certificate request. |
| `Enabled` | boolean | body | no |  | Indicates whether the distribution tenant should be updated to an enabled state. If you update the distribution tenant and it's not enabled, the distribution tenant won't serve traffic. |
| `OnDomainTakeover` | [OnDomainTakeover](shapes-2.md#ondomaintakeover) | body | no |  | Specifies whether CloudFront moves a domain in this request to this distribution tenant when the domain is already associated with another standard distribution or distribution tenant. Valid values are:<br>- `allow` – CloudFront moves the domain to this distribution tenant when the domain's DNS points to this distribution tenant.<br>- `reject` – CloudFront doesn't move the domain, and the request fails if the domain is associated with another resource. This is the default if you don't specify a value. |

Response (`UpdateDistributionTenantResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DistributionTenant` | [DistributionTenant](shapes-4.md#distributiontenant) | payload |  | The distribution tenant that you're updating. |
| `ETag` | string | header `ETag` |  | The current version of the distribution tenant. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`CNAMEAlreadyExists`](shapes-1.md#cnamealreadyexists), [`EntityAlreadyExists`](shapes-1.md#entityalreadyexists), [`EntityLimitExceeded`](shapes-1.md#entitylimitexceeded), [`EntityNotFound`](shapes-1.md#entitynotfound), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidAssociation`](shapes-1.md#invalidassociation), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`PreconditionFailed`](shapes-2.md#preconditionfailed)

### `UpdateDistributionWithStagingConfig`

- Copies the staging distribution's configuration to its corresponding primary distribution. The primary distribution retains its `Aliases` (also known as alternate domain names or CNAMEs) and `ContinuousDeploymentPolicyId` value, but otherwise its configuration is overwritten to match the staging distribution.<br>You can use this operation in a continuous deployment workflow after you have tested configuration changes on the staging distribution. After using a continuous deployment policy to move a portion of your domain name's traffic to the staging distribution and verifying that it works as intended, you can use this operation to copy the staging distribution's configuration to the primary distribution. This action will disable the continuous deployment policy and move your domain's traffic back to the primary distribution.<br>This API operation requires the following IAM permissions:<br>- [GetDistribution](https://docs.aws.amazon.com/cloudfront/latest/APIReference/API_GetDistribution.html)<br>- [UpdateDistribution](https://docs.aws.amazon.com/cloudfront/latest/APIReference/API_UpdateDistribution.html)
- HTTP: `PUT /2020-05-31/distribution/{Id}/promote-staging-config` (success 200)
- CLI: `aws cloudfront update-distribution-with-staging-config`
- boto3: `update_distribution_with_staging_config` (client `cloudfront`)
- IAM actions: `cloudfront:GetDistribution`, `cloudfront:GetVpcOrigin`, `cloudfront:UpdateDistribution`, `cloudfront:UpdateDistributionWithStagingConfig`

Request (`UpdateDistributionWithStagingConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes |  | The identifier of the primary distribution to which you are copying a staging distribution's configuration. |
| `StagingDistributionId` | string | query `StagingDistributionId` | no |  | The identifier of the staging distribution whose configuration you are copying to the primary distribution. |
| `IfMatch` | string | header `If-Match` | no |  | The current versions (`ETag` values) of both primary and staging distributions. Provide these in the following format:<br>`<primary ETag>, <staging ETag>` |

Response (`UpdateDistributionWithStagingConfigResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Distribution` | [Distribution](shapes-3.md#distribution) | payload |  |  |
| `ETag` | string | header `ETag` |  | The current version of the primary distribution (after it's updated). |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`CNAMEAlreadyExists`](shapes-1.md#cnamealreadyexists), [`EntityLimitExceeded`](shapes-1.md#entitylimitexceeded), [`EntityNotFound`](shapes-1.md#entitynotfound), [`IllegalFieldLevelEncryptionConfigAssociationWithCacheBehavior`](shapes-1.md#illegalfieldlevelencryptionconfigassociationwithcachebehavior), [`IllegalUpdate`](shapes-1.md#illegalupdate), [`InconsistentQuantities`](shapes-1.md#inconsistentquantities), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidDefaultRootObject`](shapes-1.md#invaliddefaultrootobject), [`InvalidErrorCode`](shapes-1.md#invaliderrorcode), [`InvalidForwardCookies`](shapes-1.md#invalidforwardcookies), [`InvalidFunctionAssociation`](shapes-1.md#invalidfunctionassociation), [`InvalidGeoRestrictionParameter`](shapes-1.md#invalidgeorestrictionparameter), [`InvalidHeadersForS3Origin`](shapes-1.md#invalidheadersfors3origin), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`InvalidLambdaFunctionAssociation`](shapes-1.md#invalidlambdafunctionassociation), [`InvalidLocationCode`](shapes-1.md#invalidlocationcode), [`InvalidMinimumProtocolVersion`](shapes-1.md#invalidminimumprotocolversion), [`InvalidOriginAccessControl`](shapes-1.md#invalidoriginaccesscontrol), [`InvalidOriginAccessIdentity`](shapes-1.md#invalidoriginaccessidentity), [`InvalidOriginKeepaliveTimeout`](shapes-1.md#invalidoriginkeepalivetimeout), [`InvalidOriginReadTimeout`](shapes-1.md#invalidoriginreadtimeout), [`InvalidQueryStringParameters`](shapes-1.md#invalidquerystringparameters), [`InvalidRelativePath`](shapes-1.md#invalidrelativepath), [`InvalidRequiredProtocol`](shapes-1.md#invalidrequiredprotocol), [`InvalidResponseCode`](shapes-1.md#invalidresponsecode), [`InvalidTTLOrder`](shapes-1.md#invalidttlorder), [`InvalidViewerCertificate`](shapes-1.md#invalidviewercertificate), [`InvalidWebACLId`](shapes-1.md#invalidwebaclid), [`MissingBody`](shapes-2.md#missingbody), [`NoSuchCachePolicy`](shapes-2.md#nosuchcachepolicy), [`NoSuchDistribution`](shapes-2.md#nosuchdistribution), [`NoSuchFieldLevelEncryptionConfig`](shapes-2.md#nosuchfieldlevelencryptionconfig), [`NoSuchOrigin`](shapes-2.md#nosuchorigin), [`NoSuchOriginRequestPolicy`](shapes-2.md#nosuchoriginrequestpolicy), [`NoSuchRealtimeLogConfig`](shapes-2.md#nosuchrealtimelogconfig), [`NoSuchResponseHeadersPolicy`](shapes-2.md#nosuchresponseheaderspolicy), [`PreconditionFailed`](shapes-2.md#preconditionfailed), [`RealtimeLogConfigOwnerMismatch`](shapes-2.md#realtimelogconfigownermismatch), [`TooManyCacheBehaviors`](shapes-3.md#toomanycachebehaviors), [`TooManyCertificates`](shapes-3.md#toomanycertificates), [`TooManyCookieNamesInWhiteList`](shapes-3.md#toomanycookienamesinwhitelist), [`TooManyDistributionCNAMEs`](shapes-3.md#toomanydistributioncnames), [`TooManyDistributionsAssociatedToCachePolicy`](shapes-3.md#toomanydistributionsassociatedtocachepolicy), [`TooManyDistributionsAssociatedToFieldLevelEncryptionConfig`](shapes-3.md#toomanydistributionsassociatedtofieldlevelencryptionconfig), [`TooManyDistributionsAssociatedToKeyGroup`](shapes-3.md#toomanydistributionsassociatedtokeygroup), [`TooManyDistributionsAssociatedToOriginAccessControl`](shapes-3.md#toomanydistributionsassociatedtooriginaccesscontrol), [`TooManyDistributionsAssociatedToOriginRequestPolicy`](shapes-3.md#toomanydistributionsassociatedtooriginrequestpolicy), [`TooManyDistributionsAssociatedToResponseHeadersPolicy`](shapes-3.md#toomanydistributionsassociatedtoresponseheaderspolicy), [`TooManyDistributionsWithFunctionAssociations`](shapes-3.md#toomanydistributionswithfunctionassociations), [`TooManyDistributionsWithLambdaAssociations`](shapes-3.md#toomanydistributionswithlambdaassociations), [`TooManyDistributionsWithSingleFunctionARN`](shapes-3.md#toomanydistributionswithsinglefunctionarn), [`TooManyFunctionAssociations`](shapes-3.md#toomanyfunctionassociations), [`TooManyHeadersInForwardedValues`](shapes-3.md#toomanyheadersinforwardedvalues), [`TooManyKeyGroupsAssociatedToDistribution`](shapes-3.md#toomanykeygroupsassociatedtodistribution), [`TooManyLambdaFunctionAssociations`](shapes-3.md#toomanylambdafunctionassociations), [`TooManyOriginCustomHeaders`](shapes-3.md#toomanyorigincustomheaders), [`TooManyOriginGroupsPerDistribution`](shapes-3.md#toomanyorigingroupsperdistribution), [`TooManyOrigins`](shapes-3.md#toomanyorigins), [`TooManyQueryStringParameters`](shapes-3.md#toomanyquerystringparameters), [`TooManyTrustedSigners`](shapes-3.md#toomanytrustedsigners), [`TrustedKeyGroupDoesNotExist`](shapes-3.md#trustedkeygroupdoesnotexist), [`TrustedSignerDoesNotExist`](shapes-3.md#trustedsignerdoesnotexist)

### `UpdateDomainAssociation`

- Note:<br>We recommend that you use the `UpdateDomainAssociation` API operation to move a domain association, as it supports both standard distributions and distribution tenants. [AssociateAlias](https://docs.aws.amazon.com/cloudfront/latest/APIReference/API_AssociateAlias.html) performs similar checks but only supports standard distributions.<br>Moves a domain from its current standard distribution or distribution tenant to another one.<br>You must first disable the source distribution (standard distribution or distribution tenant) and then separately call this operation to move the domain to another target distribution (standard distribution or distribution tenant).<br>To use this operation, specify the domain and the ID of the target resource (standard distribution or distribution tenant). For more information, including how to set up the target resource, prerequisites that you must complete, and other restrictions, see [Moving an alternate domain name to a different standard distribution or distribution tenant](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/CNAMEs.html#alternate-domain-names-move) in the Amazon CloudFront Developer Guide.
- HTTP: `POST /2020-05-31/domain-association` (success 200)
- CLI: `aws cloudfront update-domain-association`
- boto3: `update_domain_association` (client `cloudfront`)
- IAM actions: `cloudfront:UpdateDistribution`, `cloudfront:UpdateDistributionTenant`, `cloudfront:UpdateDomainAssociation`

Request (`UpdateDomainAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Domain` | string | body | yes |  | The domain to update. |
| `TargetResource` | [DistributionResourceId](shapes-1.md#distributionresourceid) | body | yes |  | The target standard distribution or distribution tenant resource for the domain. You can specify either `DistributionId` or `DistributionTenantId`, but not both. |
| `IfMatch` | string | header `If-Match` | no |  | The value of the `ETag` identifier for the standard distribution or distribution tenant that will be associated with the domain. |

Response (`UpdateDomainAssociationResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Domain` | string | body |  | The domain that you're moving. |
| `ResourceId` | string | body |  | The intended destination for the domain. |
| `ETag` | string | header `ETag` |  | The current version of the target standard distribution or distribution tenant that was associated with the domain. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityLimitExceeded`](shapes-1.md#entitylimitexceeded), [`EntityNotFound`](shapes-1.md#entitynotfound), [`IllegalUpdate`](shapes-1.md#illegalupdate), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidAssociation`](shapes-1.md#invalidassociation), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`PreconditionFailed`](shapes-2.md#preconditionfailed)

### `UpdateFieldLevelEncryptionConfig`

- Update a field-level encryption configuration.
- HTTP: `PUT /2020-05-31/field-level-encryption/{Id}/config` (success 200)
- CLI: `aws cloudfront update-field-level-encryption-config`
- boto3: `update_field_level_encryption_config` (client `cloudfront`)
- IAM actions: `cloudfront:UpdateFieldLevelEncryptionConfig`

Request (`UpdateFieldLevelEncryptionConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FieldLevelEncryptionConfig` | [FieldLevelEncryptionConfig](shapes-2.md#fieldlevelencryptionconfig) | payload | yes |  | Request to update a field-level encryption configuration. |
| `Id` | string | uri | yes |  | The ID of the configuration you want to update. |
| `IfMatch` | string | header `If-Match` | no |  | The value of the `ETag` header that you received when retrieving the configuration identity to update. For example: `E2QWRUHAPOMQZL`. |

Response (`UpdateFieldLevelEncryptionConfigResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FieldLevelEncryption` | [FieldLevelEncryption](shapes-2.md#fieldlevelencryption) | payload |  | Return the results of updating the configuration. |
| `ETag` | string | header `ETag` |  | The value of the `ETag` header that you received when updating the configuration. For example: `E2QWRUHAPOMQZL`. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`IllegalUpdate`](shapes-1.md#illegalupdate), [`InconsistentQuantities`](shapes-1.md#inconsistentquantities), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`NoSuchFieldLevelEncryptionConfig`](shapes-2.md#nosuchfieldlevelencryptionconfig), [`NoSuchFieldLevelEncryptionProfile`](shapes-2.md#nosuchfieldlevelencryptionprofile), [`PreconditionFailed`](shapes-2.md#preconditionfailed), [`QueryArgProfileEmpty`](shapes-2.md#queryargprofileempty), [`TooManyFieldLevelEncryptionContentTypeProfiles`](shapes-3.md#toomanyfieldlevelencryptioncontenttypeprofiles), [`TooManyFieldLevelEncryptionQueryArgProfiles`](shapes-3.md#toomanyfieldlevelencryptionqueryargprofiles)

### `UpdateFieldLevelEncryptionProfile`

- Update a field-level encryption profile.
- HTTP: `PUT /2020-05-31/field-level-encryption-profile/{Id}/config` (success 200)
- CLI: `aws cloudfront update-field-level-encryption-profile`
- boto3: `update_field_level_encryption_profile` (client `cloudfront`)
- IAM actions: `cloudfront:UpdateFieldLevelEncryptionProfile`

Request (`UpdateFieldLevelEncryptionProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FieldLevelEncryptionProfileConfig` | [FieldLevelEncryptionProfileConfig](shapes-1.md#fieldlevelencryptionprofileconfig) | payload | yes |  | Request to update a field-level encryption profile. |
| `Id` | string | uri | yes |  | The ID of the field-level encryption profile request. |
| `IfMatch` | string | header `If-Match` | no |  | The value of the `ETag` header that you received when retrieving the profile identity to update. For example: `E2QWRUHAPOMQZL`. |

Response (`UpdateFieldLevelEncryptionProfileResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FieldLevelEncryptionProfile` | [FieldLevelEncryptionProfile](shapes-1.md#fieldlevelencryptionprofile) | payload |  | Return the results of updating the profile. |
| `ETag` | string | header `ETag` |  | The result of the field-level encryption profile request. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`FieldLevelEncryptionProfileAlreadyExists`](shapes-1.md#fieldlevelencryptionprofilealreadyexists), [`FieldLevelEncryptionProfileSizeExceeded`](shapes-1.md#fieldlevelencryptionprofilesizeexceeded), [`IllegalUpdate`](shapes-1.md#illegalupdate), [`InconsistentQuantities`](shapes-1.md#inconsistentquantities), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`NoSuchFieldLevelEncryptionProfile`](shapes-2.md#nosuchfieldlevelencryptionprofile), [`NoSuchPublicKey`](shapes-2.md#nosuchpublickey), [`PreconditionFailed`](shapes-2.md#preconditionfailed), [`TooManyFieldLevelEncryptionEncryptionEntities`](shapes-3.md#toomanyfieldlevelencryptionencryptionentities), [`TooManyFieldLevelEncryptionFieldPatterns`](shapes-3.md#toomanyfieldlevelencryptionfieldpatterns)

### `UpdateFunction`

- Updates a CloudFront function.<br>You can update a function's code or the comment that describes the function. You cannot update a function's name.<br>To update a function, you provide the function's name and version (`ETag` value) along with the updated function code. To get the name and version, you can use `ListFunctions` and `DescribeFunction`.
- HTTP: `PUT /2020-05-31/function/{Name}` (success 200)
- CLI: `aws cloudfront update-function`
- boto3: `update_function` (client `cloudfront`)
- IAM actions: `cloudfront:UpdateFunction`

Request (`UpdateFunctionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9-_]{1,64}$` | The name of the function that you are updating. |
| `IfMatch` | string | header `If-Match` | yes |  | The current version (`ETag` value) of the function that you are updating, which you can get using `DescribeFunction`. |
| `FunctionConfig` | [FunctionConfig](shapes-2.md#functionconfig) | body | yes |  | Configuration information about the function. |
| `FunctionCode` | blob | body | yes | length 1..40960; sensitive | The function code. For more information about writing a CloudFront function, see [Writing function code for CloudFront Functions](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/writing-function-code.html) in the Amazon CloudFront Developer Guide. |

Response (`UpdateFunctionResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FunctionSummary` | [FunctionSummary](shapes-2.md#functionsummary) | payload |  | Contains configuration information and metadata about a CloudFront function. |
| `ETag` | string | header `ETtag` |  | The version identifier for the current version of the CloudFront function. |

Errors: [`FunctionSizeLimitExceeded`](shapes-1.md#functionsizelimitexceeded), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`NoSuchFunctionExists`](shapes-2.md#nosuchfunctionexists), [`PreconditionFailed`](shapes-2.md#preconditionfailed), [`UnsupportedOperation`](shapes-3.md#unsupportedoperation)

Example from the model (`smithy.api#examples` of `UpdateFunction`, lines 25465-25510 of the model file, verbatim): To update a function

```json
          {
            "title": "To update a function",
            "documentation": "Use the following command to update a function.",
            "input": {
              "Name": "my-function-name",
              "FunctionConfig": {
                "Comment": "my-changed-comment",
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
              "FunctionCode": "function-code-changed.js",
              "IfMatch": "ETVPDKIKX0DER"
            },
            "output": {
              "FunctionSummary": {
                "Name": "my-function-name",
                "Status": "UNPUBLISHED",
                "FunctionConfig": {
                  "Comment": "my-changed-comment",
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
                  "LastModifiedTime": "2023-11-07T20:01:37.174Z"
                }
              },
              "ETag": "E3UN6WX5RRO2AG"
            }
          }
```

### `UpdateKeyGroup`

- Updates a key group.<br>When you update a key group, all the fields are updated with the values provided in the request. You cannot update some fields independent of others. To update a key group:<br>- Get the current key group with `GetKeyGroup` or `GetKeyGroupConfig`.<br>- Locally modify the fields in the key group that you want to update. For example, add or remove public key IDs.<br>- Call `UpdateKeyGroup` with the entire key group object, including the fields that you modified and those that you didn't.
- HTTP: `PUT /2020-05-31/key-group/{Id}` (success 200)
- CLI: `aws cloudfront update-key-group`
- boto3: `update_key_group` (client `cloudfront`)
- IAM actions: `cloudfront:UpdateKeyGroup`

Request (`UpdateKeyGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `KeyGroupConfig` | [KeyGroupConfig](shapes-1.md#keygroupconfig) | payload | yes |  | The key group configuration. |
| `Id` | string | uri | yes |  | The identifier of the key group that you are updating. |
| `IfMatch` | string | header `If-Match` | no |  | The version of the key group that you are updating. The version is the key group's `ETag` value. |

Response (`UpdateKeyGroupResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `KeyGroup` | [KeyGroup](shapes-1.md#keygroup) | payload |  | The key group that was just updated. |
| `ETag` | string | header `ETag` |  | The identifier for this version of the key group. |

Errors: [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`KeyGroupAlreadyExists`](shapes-1.md#keygroupalreadyexists), [`NoSuchResource`](shapes-2.md#nosuchresource), [`PreconditionFailed`](shapes-2.md#preconditionfailed), [`TooManyPublicKeysInKeyGroup`](shapes-3.md#toomanypublickeysinkeygroup)

### `UpdateKeyValueStore`

- Specifies the key value store to update.
- HTTP: `PUT /2020-05-31/key-value-store/{Name}` (success 200)
- CLI: `aws cloudfront update-key-value-store`
- boto3: `update_key_value_store` (client `cloudfront`)
- IAM actions: `cloudfront:UpdateKeyValueStore`
- Idempotent

Request (`UpdateKeyValueStoreRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9-_]{1,64}$` | The name of the key value store to update. |
| `Comment` | string | body | yes | length 0..128 | The comment of the key value store to update. |
| `IfMatch` | string | header `If-Match` | yes |  | The key value store to update, if a match occurs. |

Response (`UpdateKeyValueStoreResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `KeyValueStore` | [KeyValueStore](shapes-2.md#keyvaluestore) | payload |  | The resulting key value store to update. |
| `ETag` | string | header `ETag` |  | The `ETag` of the resulting key value store. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityNotFound`](shapes-1.md#entitynotfound), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`PreconditionFailed`](shapes-2.md#preconditionfailed), [`UnsupportedOperation`](shapes-3.md#unsupportedoperation)

Example from the model (`smithy.api#examples` of `UpdateKeyValueStore`, lines 25701-25720 of the model file, verbatim): To update a KeyValueStore

```json
          {
            "title": "To update a KeyValueStore",
            "documentation": "Use the following command to update a KeyValueStore.",
            "input": {
              "Name": "my-keyvaluestore-name",
              "Comment": "my-changed-comment",
              "IfMatch": "ETVPDKIKX0DER"
            },
            "output": {
              "KeyValueStore": {
                "Name": "my-keyvaluestore-name",
                "Id": "54947df8-0e9e-4471-a2f9-9af509fb5889",
                "Comment": "my-changed-comment",
                "ARN": "arn:aws:cloudfront::123456789012:key-value-store/54947df8-0e9e-4471-a2f9-9af509fb5889",
                "Status": "READY",
                "LastModifiedTime": "2023-11-07T18:45:21.069Z"
              },
              "ETag": "E3UN6WX5RRO2AG"
            }
          }
```

### `UpdateOriginAccessControl`

- Updates a CloudFront origin access control.
- HTTP: `PUT /2020-05-31/origin-access-control/{Id}/config` (success 200)
- CLI: `aws cloudfront update-origin-access-control`
- boto3: `update_origin_access_control` (client `cloudfront`)
- IAM actions: `cloudfront:UpdateOriginAccessControl`

Request (`UpdateOriginAccessControlRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `OriginAccessControlConfig` | [OriginAccessControlConfig](shapes-2.md#originaccesscontrolconfig) | payload | yes |  | An origin access control. |
| `Id` | string | uri | yes |  | The unique identifier of the origin access control that you are updating. |
| `IfMatch` | string | header `If-Match` | no |  | The current version (`ETag` value) of the origin access control that you are updating. |

Response (`UpdateOriginAccessControlResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `OriginAccessControl` | [OriginAccessControl](shapes-2.md#originaccesscontrol) | payload |  | The origin access control after it has been updated. |
| `ETag` | string | header `ETag` |  | The new version of the origin access control after it has been updated. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`IllegalUpdate`](shapes-1.md#illegalupdate), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`NoSuchOriginAccessControl`](shapes-2.md#nosuchoriginaccesscontrol), [`OriginAccessControlAlreadyExists`](shapes-2.md#originaccesscontrolalreadyexists), [`PreconditionFailed`](shapes-2.md#preconditionfailed)

### `UpdateOriginRequestPolicy`

- Updates an origin request policy configuration.<br>When you update an origin request policy configuration, all the fields are updated with the values provided in the request. You cannot update some fields independent of others. To update an origin request policy configuration:<br>- Use `GetOriginRequestPolicyConfig` to get the current configuration.<br>- Locally modify the fields in the origin request policy configuration that you want to update.<br>- Call `UpdateOriginRequestPolicy` by providing the entire origin request policy configuration, including the fields that you modified and those that you didn't.
- HTTP: `PUT /2020-05-31/origin-request-policy/{Id}` (success 200)
- CLI: `aws cloudfront update-origin-request-policy`
- boto3: `update_origin_request_policy` (client `cloudfront`)
- IAM actions: `cloudfront:UpdateOriginRequestPolicy`

Request (`UpdateOriginRequestPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `OriginRequestPolicyConfig` | [OriginRequestPolicyConfig](shapes-2.md#originrequestpolicyconfig) | payload | yes |  | An origin request policy configuration. |
| `Id` | string | uri | yes |  | The unique identifier for the origin request policy that you are updating. The identifier is returned in a cache behavior's `OriginRequestPolicyId` field in the response to `GetDistributionConfig`. |
| `IfMatch` | string | header `If-Match` | no |  | The version of the origin request policy that you are updating. The version is returned in the origin request policy's `ETag` field in the response to `GetOriginRequestPolicyConfig`. |

Response (`UpdateOriginRequestPolicyResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `OriginRequestPolicy` | [OriginRequestPolicy](shapes-2.md#originrequestpolicy) | payload |  | An origin request policy. |
| `ETag` | string | header `ETag` |  | The current version of the origin request policy. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`IllegalUpdate`](shapes-1.md#illegalupdate), [`InconsistentQuantities`](shapes-1.md#inconsistentquantities), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`NoSuchOriginRequestPolicy`](shapes-2.md#nosuchoriginrequestpolicy), [`OriginRequestPolicyAlreadyExists`](shapes-2.md#originrequestpolicyalreadyexists), [`PreconditionFailed`](shapes-2.md#preconditionfailed), [`TooManyCookiesInOriginRequestPolicy`](shapes-3.md#toomanycookiesinoriginrequestpolicy), [`TooManyHeadersInOriginRequestPolicy`](shapes-3.md#toomanyheadersinoriginrequestpolicy), [`TooManyQueryStringsInOriginRequestPolicy`](shapes-3.md#toomanyquerystringsinoriginrequestpolicy)

### `UpdatePublicKey`

- Update public key information. Note that the only value you can change is the comment.
- HTTP: `PUT /2020-05-31/public-key/{Id}/config` (success 200)
- CLI: `aws cloudfront update-public-key`
- boto3: `update_public_key` (client `cloudfront`)
- IAM actions: `cloudfront:UpdatePublicKey`

Request (`UpdatePublicKeyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PublicKeyConfig` | [PublicKeyConfig](shapes-2.md#publickeyconfig) | payload | yes |  | A public key configuration. |
| `Id` | string | uri | yes |  | The identifier of the public key that you are updating. |
| `IfMatch` | string | header `If-Match` | no |  | The value of the `ETag` header that you received when retrieving the public key to update. For example: `E2QWRUHAPOMQZL`. |

Response (`UpdatePublicKeyResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PublicKey` | [PublicKey](shapes-2.md#publickey) | payload |  | The public key. |
| `ETag` | string | header `ETag` |  | The identifier of the current version of the public key. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`CannotChangeImmutablePublicKeyFields`](shapes-1.md#cannotchangeimmutablepublickeyfields), [`IllegalUpdate`](shapes-1.md#illegalupdate), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`NoSuchPublicKey`](shapes-2.md#nosuchpublickey), [`PreconditionFailed`](shapes-2.md#preconditionfailed)

### `UpdateRealtimeLogConfig`

- Updates a real-time log configuration.<br>When you update a real-time log configuration, all the parameters are updated with the values provided in the request. You cannot update some parameters independent of others. To update a real-time log configuration:<br>- Call `GetRealtimeLogConfig` to get the current real-time log configuration.<br>- Locally modify the parameters in the real-time log configuration that you want to update.<br>- Call this API (`UpdateRealtimeLogConfig`) by providing the entire real-time log configuration, including the parameters that you modified and those that you didn't.<br>You cannot update a real-time log configuration's `Name` or `ARN`.
- HTTP: `PUT /2020-05-31/realtime-log-config` (success 200)
- CLI: `aws cloudfront update-realtime-log-config`
- boto3: `update_realtime_log_config` (client `cloudfront`)
- IAM actions: `cloudfront:UpdateRealtimeLogConfig`, `iam:PassRole`

Request (`UpdateRealtimeLogConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EndPoints` | list<[EndPoint](shapes-2.md#endpoint)> | body | no |  | Contains information about the Amazon Kinesis data stream where you are sending real-time log data. |
| `Fields` | list<string> | body | no |  | A list of fields to include in each real-time log record.<br>For more information about fields, see [Real-time log configuration fields](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/real-time-logs.html#understand-real-time-log-config-fields) in the Amazon CloudFront Developer Guide. |
| `Name` | string | body | no |  | The name for this real-time log configuration. |
| `ARN` | string | body | no |  | The Amazon Resource Name (ARN) for this real-time log configuration. |
| `SamplingRate` | long | body | no |  | The sampling rate for this real-time log configuration. The sampling rate determines the percentage of viewer requests that are represented in the real-time log data. You must provide an integer between 1 and 100, inclusive. |

Response (`UpdateRealtimeLogConfigResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RealtimeLogConfig` | [RealtimeLogConfig](shapes-2.md#realtimelogconfig) | body |  | A real-time log configuration. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`InvalidArgument`](shapes-1.md#invalidargument), [`NoSuchRealtimeLogConfig`](shapes-2.md#nosuchrealtimelogconfig)

### `UpdateResponseHeadersPolicy`

- Updates a response headers policy.<br>When you update a response headers policy, the entire policy is replaced. You cannot update some policy fields independent of others. To update a response headers policy configuration:<br>- Use `GetResponseHeadersPolicyConfig` to get the current policy's configuration.<br>- Modify the fields in the response headers policy configuration that you want to update.<br>- Call `UpdateResponseHeadersPolicy`, providing the entire response headers policy configuration, including the fields that you modified and those that you didn't.
- HTTP: `PUT /2020-05-31/response-headers-policy/{Id}` (success 200)
- CLI: `aws cloudfront update-response-headers-policy`
- boto3: `update_response_headers_policy` (client `cloudfront`)
- IAM actions: `cloudfront:UpdateResponseHeadersPolicy`

Request (`UpdateResponseHeadersPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResponseHeadersPolicyConfig` | [ResponseHeadersPolicyConfig](shapes-2.md#responseheaderspolicyconfig) | payload | yes |  | A response headers policy configuration. |
| `Id` | string | uri | yes |  | The identifier for the response headers policy that you are updating. |
| `IfMatch` | string | header `If-Match` | no |  | The version of the response headers policy that you are updating.<br>The version is returned in the cache policy's `ETag` field in the response to `GetResponseHeadersPolicyConfig`. |

Response (`UpdateResponseHeadersPolicyResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ResponseHeadersPolicy` | [ResponseHeadersPolicy](shapes-2.md#responseheaderspolicy) | payload |  | A response headers policy. |
| `ETag` | string | header `ETag` |  | The current version of the response headers policy. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`IllegalUpdate`](shapes-1.md#illegalupdate), [`InconsistentQuantities`](shapes-1.md#inconsistentquantities), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`NoSuchResponseHeadersPolicy`](shapes-2.md#nosuchresponseheaderspolicy), [`PreconditionFailed`](shapes-2.md#preconditionfailed), [`ResponseHeadersPolicyAlreadyExists`](shapes-2.md#responseheaderspolicyalreadyexists), [`TooLongCSPInResponseHeadersPolicy`](shapes-3.md#toolongcspinresponseheaderspolicy), [`TooManyCustomHeadersInResponseHeadersPolicy`](shapes-3.md#toomanycustomheadersinresponseheaderspolicy), [`TooManyRemoveHeadersInResponseHeadersPolicy`](shapes-3.md#toomanyremoveheadersinresponseheaderspolicy)

### `UpdateStreamingDistribution`

- Update a streaming distribution.
- HTTP: `PUT /2020-05-31/streaming-distribution/{Id}/config` (success 200)
- CLI: `aws cloudfront update-streaming-distribution`
- boto3: `update_streaming_distribution` (client `cloudfront`)
- IAM actions: `cloudfront:UpdateStreamingDistribution`

Request (`UpdateStreamingDistributionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `StreamingDistributionConfig` | [StreamingDistributionConfig](shapes-3.md#streamingdistributionconfig) | payload | yes |  | The streaming distribution's configuration information. |
| `Id` | string | uri | yes |  | The streaming distribution's id. |
| `IfMatch` | string | header `If-Match` | no |  | The value of the `ETag` header that you received when retrieving the streaming distribution's configuration. For example: `E2QWRUHAPOMQZL`. |

Response (`UpdateStreamingDistributionResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `StreamingDistribution` | [StreamingDistribution](shapes-3.md#streamingdistribution) | payload |  | The streaming distribution's information. |
| `ETag` | string | header `ETag` |  | The current version of the configuration. For example: `E2QWRUHAPOMQZL`. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`CNAMEAlreadyExists`](shapes-1.md#cnamealreadyexists), [`IllegalUpdate`](shapes-1.md#illegalupdate), [`InconsistentQuantities`](shapes-1.md#inconsistentquantities), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`InvalidOriginAccessControl`](shapes-1.md#invalidoriginaccesscontrol), [`InvalidOriginAccessIdentity`](shapes-1.md#invalidoriginaccessidentity), [`MissingBody`](shapes-2.md#missingbody), [`NoSuchStreamingDistribution`](shapes-2.md#nosuchstreamingdistribution), [`PreconditionFailed`](shapes-2.md#preconditionfailed), [`TooManyStreamingDistributionCNAMEs`](shapes-3.md#toomanystreamingdistributioncnames), [`TooManyTrustedSigners`](shapes-3.md#toomanytrustedsigners), [`TrustedSignerDoesNotExist`](shapes-3.md#trustedsignerdoesnotexist)

### `UpdateTrustStore`

- Updates a trust store.
- HTTP: `PUT /2020-05-31/trust-store/{Id}` (success 200)
- CLI: `aws cloudfront update-trust-store`
- boto3: `update_trust_store` (client `cloudfront`)
- IAM actions: `cloudfront:UpdateTrustStore`

Request (`UpdateTrustStoreRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes | length 1..64 | The trust store ID. |
| `CaCertificatesBundleSource` | [CaCertificatesBundleSource](shapes-1.md#cacertificatesbundlesource) | payload | no |  | The CA certificates bundle source. |
| `UseClientCertificateOCSPEndpoint` | boolean | header `UseClientCertificateOCSPEndpoint` | no |  | A Boolean that determines whether to use the CA certificate's OCSP endpoint to check certificate revocation status. |
| `IfMatch` | string | header `If-Match` | yes |  | The current version (`ETag` value) of the trust store you are updating. |

Response (`UpdateTrustStoreResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TrustStore` | [TrustStore](shapes-3.md#truststore) | payload |  | The trust store. |
| `ETag` | string | header `ETag` |  | The version identifier for the current version of the trust store. |

Errors: [`AccessDenied`](shapes-1.md#accessdenied), [`EntityNotFound`](shapes-1.md#entitynotfound), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidIfMatchVersion`](shapes-1.md#invalidifmatchversion), [`PreconditionFailed`](shapes-2.md#preconditionfailed)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudfront/service/2020-05-31/cloudfront-2020-05-31.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudfront.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `UpdateDistributionWithStagingConfig`: `cloudfront:UpdateDistributionWithStagingConfig` (linked to https://docs.aws.amazon.com/cloudfront/latest/APIReference/API_UpdateDistributionWithStagingConfig.html) | `UpdateStreamingDistribution`: `cloudfront:UpdateStreamingDistribution` (linked to https://docs.aws.amazon.com/cloudfront/latest/APIReference/API_UpdateStreamingDistribution.html).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/cloudfront/2020-05-31/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudfront/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
