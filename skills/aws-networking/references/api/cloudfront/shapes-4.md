---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cloudfront/service/2020-05-31/cloudfront-2020-05-31.json
---

# Amazon CloudFront data types (cloudfront) (part 4/4)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `cloudfront`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cloudfront/service/2020-05-31/cloudfront-2020-05-31.json#L27391-L27411 (shape `WebAclCustomization`, lines 27391-27411 of the model file, verbatim):

```json
    "com.amazonaws.cloudfront#WebAclCustomization": {
      "type": "structure",
      "members": {
        "Action": {
          "target": "com.amazonaws.cloudfront#CustomizationActionType",
          "traits": {
            "smithy.api#documentation": "<p>The action for the WAF web ACL customization. You can specify <code>override</code> to specify a separate WAF web ACL for the distribution tenant. If you specify <code>disable</code>, the distribution tenant won't have WAF web ACL protections and won't inherit from the multi-tenant distribution.</p>",
            "smithy.api#required": {}
          }
        },
        "Arn": {
          "target": "com.amazonaws.cloudfront#string",
          "traits": {
            "smithy.api#documentation": "<p>The Amazon Resource Name (ARN) of the WAF web ACL.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The WAF web ACL customization specified for the distribution tenant.</p>"
      }
    },
```

## Options / Props

### Customizations

- Kind: structure
- Customizations for the distribution tenant. For each distribution tenant, you can specify the geographic restrictions, and the Amazon Resource Names (ARNs) for the ACM certificate and WAF web ACL. These are specific values that you can override or disable from the multi-tenant distribution that was used to create the distribution tenant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WebAcl` | [WebAclCustomization](shapes-4.md#webaclcustomization) | no |  | The WAF web ACL. |
| `Certificate` | [Certificate](shapes-1.md#certificate) | no |  | The Certificate Manager (ACM) certificate. |
| `GeoRestrictions` | [GeoRestrictionCustomization](shapes-1.md#georestrictioncustomization) | no |  | The geographic restrictions. |

### DistributionTenant

- Kind: structure
- The distribution tenant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no |  | The ID of the distribution tenant. |
| `DistributionId` | string | no |  | The ID of the multi-tenant distribution. |
| `Name` | string | no |  | The name of the distribution tenant. |
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the distribution tenant. |
| `Domains` | list<[DomainResult](shapes-3.md#domainresult)> | no |  | The domains associated with the distribution tenant. |
| `Tags` | [Tags](shapes-3.md#tags) | no |  |  |
| `Customizations` | [Customizations](shapes-4.md#customizations) | no |  | Customizations for the distribution tenant. For each distribution tenant, you can specify the geographic restrictions, and the Amazon Resource Names (ARNs) for the ACM certificate and WAF web ACL. These are specific values that you can override or disable from the multi-tenant distribution that was used to create the distribution tenant. |
| `Parameters` | list<[Parameter](shapes-2.md#parameter)> | no |  | A list of parameter values to add to the resource. A parameter is specified as a key-value pair. A valid parameter value must exist for any parameter that is marked as required in the multi-tenant distribution. |
| `ConnectionGroupId` | string | no |  | The ID of the connection group for the distribution tenant. If you don't specify a connection group, CloudFront uses the default connection group. |
| `CreatedTime` | timestamp | no |  | The date and time when the distribution tenant was created. |
| `LastModifiedTime` | timestamp | no |  | The date and time when the distribution tenant was updated. |
| `Enabled` | boolean | no |  | Indicates whether the distribution tenant is in an enabled state. If disabled, the distribution tenant won't serve traffic. |
| `Status` | string | no |  | The status of the distribution tenant. |

### DistributionTenantSummary

- Kind: structure
- A summary of the information about a distribution tenant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | The ID of the distribution tenant. |
| `DistributionId` | string | yes |  | The identifier for the multi-tenant distribution. For example: `EDFDVBD632BHDS5`. |
| `Name` | string | yes |  | The name of the distribution tenant. |
| `Arn` | string | yes |  | The Amazon Resource Name (ARN) of the distribution tenant. |
| `Domains` | list<[DomainResult](shapes-3.md#domainresult)> | yes |  | The domains associated with the distribution tenant. |
| `ConnectionGroupId` | string | no |  | The ID of the connection group ID for the distribution tenant. If you don't specify a connection group, CloudFront uses the default connection group. |
| `Customizations` | [Customizations](shapes-4.md#customizations) | no |  | Customizations for the distribution tenant. For each distribution tenant, you can specify the geographic restrictions, and the Amazon Resource Names (ARNs) for the ACM certificate and WAF web ACL. These are specific values that you can override or disable from the multi-tenant distribution that was used to create the distribution tenant. |
| `CreatedTime` | timestamp | yes |  | The date and time when the distribution tenant was created. |
| `LastModifiedTime` | timestamp | yes |  | The date and time when the distribution tenant was updated. |
| `ETag` | string | yes |  | The current version of the distribution tenant. |
| `Enabled` | boolean | no |  | Indicates whether the distribution tenants are in an enabled state. If disabled, the distribution tenant won't service traffic. |
| `Status` | string | no |  | The status of the distribution tenant. |

### StatusReasonCode

- Kind: enum

| Value | Description |
|---|---|
| `domain-control-not-established` |  |
| `http-only-no-covering-certificate` |  |
| `http-only-expired-tenant-certificate` |  |
| `http-only-expired-distribution-certificate` |  |
| `https-distribution-certificate` |  |
| `https-tenant-certificate` |  |
| `not-evaluated` |  |

### VpcOriginList

- Kind: structure
- A list of CloudFront VPC origins.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Marker` | string | yes |  | The marker associated with the VPC origins list. |
| `NextMarker` | string | no |  | The next marker associated with the VPC origins list. |
| `MaxItems` | integer | yes |  | The maximum number of items included in the list. |
| `IsTruncated` | boolean | yes |  | A flag that indicates whether more VPC origins remain to be listed. If your results were truncated, you can make a follow-up pagination request using the `Marker` request parameter to retrieve more VPC origins in the list. |
| `Quantity` | integer | yes |  | The number of VPC origins in the list. |
| `Items` | list<[VpcOriginSummary](shapes-3.md#vpcoriginsummary)> | no |  | The items of the VPC origins list. |

### WebAclCustomization

- Kind: structure
- The WAF web ACL customization specified for the distribution tenant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | [CustomizationActionType](shapes-1.md#customizationactiontype) | yes |  | The action for the WAF web ACL customization. You can specify `override` to specify a separate WAF web ACL for the distribution tenant. If you specify `disable`, the distribution tenant won't have WAF web ACL protections and won't inherit from the multi-tenant distribution. |
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the WAF web ACL. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cloudfront/service/2020-05-31/cloudfront-2020-05-31.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
