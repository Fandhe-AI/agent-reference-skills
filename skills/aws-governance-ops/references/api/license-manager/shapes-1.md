---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/license-manager/service/2018-08-01/license-manager-2018-08-01.json
---

# AWS License Manager data types (license-manager)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `license-manager`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/license-manager/service/2018-08-01/license-manager-2018-08-01.json#L3810-L3820 (shape `DigitalSignatureMethod`, lines 3810-3820 of the model file, verbatim):

```json
    "com.amazonaws.licensemanager#DigitalSignatureMethod": {
      "type": "enum",
      "members": {
        "JWT_PS384": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "JWT_PS384"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 401)
- Access to resource denied.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ActivationOverrideBehavior

- Kind: enum

| Value | Description |
|---|---|
| `DISTRIBUTED_GRANTS_ONLY` |  |
| `ALL_GRANTS_PERMITTED_BY_ISSUER` |  |

### AllowedOperation

- Kind: enum

| Value | Description |
|---|---|
| `CreateGrant` |  |
| `CheckoutLicense` |  |
| `CheckoutBorrowLicense` |  |
| `CheckInLicense` |  |
| `ExtendConsumptionLicense` |  |
| `ListPurchasedLicenses` |  |
| `CreateToken` |  |
| `ListReceivedLicenses` |  |

### AndRuleStatement

- Kind: structure
- AND rule statement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MatchingRuleStatements` | list<[MatchingRuleStatement](shapes-1.md#matchingrulestatement)> | no |  | Matching rule statements. |
| `ScriptRuleStatements` | list<[ScriptRuleStatement](shapes-1.md#scriptrulestatement)> | no |  | Script rule statements. |

### Asset

- Kind: structure
- Asset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssetArn` | string | no |  | Amazon Resource Name (ARN) of the asset. |
| `LatestAssetDiscoveryTime` | timestamp | no |  | Latest asset discovery time. |

### AuthorizationException

- Kind: structure (error, client, HTTP 403)
- The Amazon Web Services user account does not have permission to perform the action. Check the IAM policy associated with this account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### AutomatedDiscoveryInformation

- Kind: structure
- Describes automated discovery.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LastRunTime` | timestamp | no |  | Time that automated discovery last ran. |

### BorrowConfiguration

- Kind: structure
- Details about a borrow configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllowEarlyCheckIn` | boolean | yes |  | Indicates whether early check-ins are allowed. |
| `MaxTimeToLiveInMinutes` | integer | yes |  | Maximum time for the borrow configuration, in minutes. |

### CheckoutType

- Kind: enum

| Value | Description |
|---|---|
| `PROVISIONAL` |  |
| `PERPETUAL` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- There was a conflict processing the request. Try your request again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ConsumedLicenseSummary

- Kind: structure
- Details about license consumption.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | [ResourceType](shapes-1.md#resourcetype) | no |  | Resource type of the resource consuming a license. |
| `ConsumedLicenses` | long | no |  | Number of licenses consumed by the resource. |

### ConsumptionConfiguration

- Kind: structure
- Details about a consumption configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RenewType` | [RenewType](shapes-1.md#renewtype) | no |  | Renewal frequency. |
| `ProvisionalConfiguration` | [ProvisionalConfiguration](shapes-1.md#provisionalconfiguration) | no |  | Details about a provisional configuration. |
| `BorrowConfiguration` | [BorrowConfiguration](shapes-1.md#borrowconfiguration) | no |  | Details about a borrow configuration. |

### CrossAccountDiscoveryServiceStatus

- Kind: structure
- Status information for cross-account discovery service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | Status message for cross-account discovery service. |

### CrossRegionDiscoveryStatus

- Kind: structure
- Status information for cross-region discovery.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | map<string, [RegionStatus](shapes-1.md#regionstatus)> | no |  | Map of region status messages for cross-region discovery. |

### DatetimeRange

- Kind: structure
- Describes a time range, in ISO8601-UTC format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Begin` | string | yes | length 0..50; pattern `^(-?(?:[1-9][0-9]*)?[0-9]{4})-(1[0-2]\|0[1-9])-(3[0-1]\|0[1-9]\|[1-2][0-9])T(2[0-3]\|[0-1][0-9]):([0-5][0-9]):([0-5][0-9])(\.[0-9]+)?(Z\|[+-](?:2[ 0-3]\|[0-1][0-9]):[0-5][0-9])+$` | Start of the time range. |
| `End` | string | no | length 0..50; pattern `^(-?(?:[1-9][0-9]*)?[0-9]{4})-(1[0-2]\|0[1-9])-(3[0-1]\|0[1-9]\|[1-2][0-9])T(2[0-3]\|[0-1][0-9]):([0-5][0-9]):([0-5][0-9])(\.[0-9]+)?(Z\|[+-](?:2[ 0-3]\|[0-1][0-9]):[0-5][0-9])+$` | End of the time range. |

### DigitalSignatureMethod

- Kind: enum

| Value | Description |
|---|---|
| `JWT_PS384` |  |

### Entitlement

- Kind: structure
- Describes a resource entitled for use with a license.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | Entitlement name. |
| `Value` | string | no |  | Entitlement resource. Use only if the unit is None. |
| `MaxCount` | long | no |  | Maximum entitlement count. Use if the unit is not None. |
| `Overage` | boolean | no |  | Indicates whether overages are allowed. |
| `Unit` | [EntitlementUnit](shapes-1.md#entitlementunit) | yes |  | Entitlement unit. |
| `AllowCheckIn` | boolean | no |  | Indicates whether check-ins are allowed. |

### EntitlementData

- Kind: structure
- Data associated with an entitlement resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | Entitlement data name. |
| `Value` | string | no |  | Entitlement data value. |
| `Unit` | [EntitlementDataUnit](shapes-1.md#entitlementdataunit) | yes |  | Entitlement data unit. |

### EntitlementDataUnit

- Kind: enum

| Value | Description |
|---|---|
| `Count` |  |
| `None` |  |
| `Seconds` |  |
| `Microseconds` |  |
| `Milliseconds` |  |
| `Bytes` |  |
| `Kilobytes` |  |
| `Megabytes` |  |
| `Gigabytes` |  |
| `Terabytes` |  |
| `Bits` |  |
| `Kilobits` |  |
| `Megabits` |  |
| `Gigabits` |  |
| `Terabits` |  |
| `Percent` |  |
| `Bytes/Second` |  |
| `Kilobytes/Second` |  |
| `Megabytes/Second` |  |
| `Gigabytes/Second` |  |
| `Terabytes/Second` |  |
| `Bits/Second` |  |
| `Kilobits/Second` |  |
| `Megabits/Second` |  |
| `Gigabits/Second` |  |
| `Terabits/Second` |  |
| `Count/Second` |  |

### EntitlementNotAllowedException

- Kind: structure (error, client, HTTP 400)
- The entitlement is not allowed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### EntitlementUnit

- Kind: enum

| Value | Description |
|---|---|
| `Count` |  |
| `None` |  |
| `Seconds` |  |
| `Microseconds` |  |
| `Milliseconds` |  |
| `Bytes` |  |
| `Kilobytes` |  |
| `Megabytes` |  |
| `Gigabytes` |  |
| `Terabytes` |  |
| `Bits` |  |
| `Kilobits` |  |
| `Megabits` |  |
| `Gigabits` |  |
| `Terabits` |  |
| `Percent` |  |
| `Bytes/Second` |  |
| `Kilobytes/Second` |  |
| `Megabytes/Second` |  |
| `Gigabytes/Second` |  |
| `Terabytes/Second` |  |
| `Bits/Second` |  |
| `Kilobits/Second` |  |
| `Megabits/Second` |  |
| `Gigabits/Second` |  |
| `Terabits/Second` |  |
| `Count/Second` |  |

### EntitlementUsage

- Kind: structure
- Usage associated with an entitlement resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | Entitlement usage name. |
| `ConsumedValue` | string | yes |  | Resource usage consumed. |
| `MaxCount` | string | no |  | Maximum entitlement usage count. |
| `Unit` | [EntitlementDataUnit](shapes-1.md#entitlementdataunit) | yes |  | Entitlement usage unit. |

### FailedDependencyException

- Kind: structure (error, client, HTTP 424)
- A dependency required to run the API is missing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `ErrorCode` | string | no |  |  |

### Filter

- Kind: structure
- A filter name and value pair that is used to return more specific results from a describe operation. Filters can be used to match a set of resources by specific criteria, such as tags, attributes, or IDs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | Name of the filter. Filter names are case-sensitive. |
| `Values` | list<string> | no |  | The value of the filter, which is case-sensitive. You can only specify one value for the filter. |

### FilterLimitExceededException

- Kind: structure (error, client, HTTP 400)
- The request uses too many filters or too many filter values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Grant

- Kind: structure
- Describes a grant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GrantArn` | string | yes | length 0..2048; pattern `^arn:aws[a-zA-Z-]*:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | Amazon Resource Name (ARN) of the grant. |
| `GrantName` | string | yes |  | Grant name. |
| `ParentArn` | string | yes | length 0..2048; pattern `^arn:aws[a-zA-Z-]*:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | Parent ARN. |
| `LicenseArn` | string | yes | length 0..2048; pattern `^arn:aws[a-zA-Z-]*:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | License ARN. |
| `GranteePrincipalArn` | string | yes | length 0..2048; pattern `^arn:aws[a-zA-Z-]*:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The grantee principal ARN. |
| `HomeRegion` | string | yes |  | Home Region of the grant. |
| `GrantStatus` | [GrantStatus](shapes-1.md#grantstatus) | yes |  | Grant status. |
| `StatusReason` | string | no | length 0..400; pattern `^[\s\S]+$` | Grant status reason. |
| `Version` | string | yes |  | Grant version. |
| `GrantedOperations` | list<[AllowedOperation](shapes-1.md#allowedoperation)> | yes | length 1..8 | Granted operations. |
| `Options` | [Options](shapes-1.md#options) | no |  | The options specified for the grant. |
| `GrantType` | [GrantType](shapes-1.md#granttype) | no |  | The type of the grant. Valid values:<br>- `BuyerGrant` - Grants the entitlement to use the license.<br>- `DelegateGrant` - Gives the grantee read-only visibility into the licenses and grants distributed to buyers, with no entitlement to use them. |

### GrantStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING_WORKFLOW` |  |
| `PENDING_ACCEPT` |  |
| `REJECTED` |  |
| `ACTIVE` |  |
| `FAILED_WORKFLOW` |  |
| `DELETED` |  |
| `PENDING_DELETE` |  |
| `DISABLED` |  |
| `WORKFLOW_COMPLETED` |  |

### GrantType

- Kind: enum

| Value | Description |
|---|---|
| `BuyerGrant` |  |
| `DelegateGrant` |  |

### GrantedLicense

- Kind: structure
- Describes a license that is granted to a grantee.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LicenseArn` | string | no | length 0..2048; pattern `^arn:aws[a-zA-Z-]*:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | Amazon Resource Name (ARN) of the license. |
| `LicenseName` | string | no |  | License name. |
| `ProductName` | string | no |  | Product name. |
| `ProductSKU` | string | no |  | Product SKU. |
| `Issuer` | [IssuerDetails](shapes-1.md#issuerdetails) | no |  | Granted license issuer. |
| `HomeRegion` | string | no |  | Home Region of the granted license. |
| `Status` | [LicenseStatus](shapes-1.md#licensestatus) | no |  | Granted license status. |
| `Validity` | [DatetimeRange](shapes-1.md#datetimerange) | no |  | Date and time range during which the granted license is valid, in ISO8601-UTC format. |
| `Beneficiary` | string | no |  | Granted license beneficiary. |
| `Entitlements` | list<[Entitlement](shapes-1.md#entitlement)> | no |  | License entitlements. |
| `ConsumptionConfiguration` | [ConsumptionConfiguration](shapes-1.md#consumptionconfiguration) | no |  | Configuration for consumption of the license. |
| `LicenseMetadata` | list<[Metadata](shapes-1.md#metadata)> | no |  | Granted license metadata. |
| `CreateTime` | string | no | length 0..50; pattern `^(-?(?:[1-9][0-9]*)?[0-9]{4})-(1[0-2]\|0[1-9])-(3[0-1]\|0[1-9]\|[1-2][0-9])T(2[0-3]\|[0-1][0-9]):([0-5][0-9]):([0-5][0-9])(\.[0-9]+)?(Z\|[+-](?:2[ 0-3]\|[0-1][0-9]):[0-5][0-9])+$` | Creation time of the granted license. |
| `Version` | string | no |  | Version of the granted license. |
| `ReceivedMetadata` | [ReceivedMetadata](shapes-1.md#receivedmetadata) | no |  | Granted license received metadata. |

### InstanceRuleStatement

- Kind: structure
- Instance rule statement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AndRuleStatement` | [AndRuleStatement](shapes-1.md#andrulestatement) | no |  | AND rule statement. |
| `OrRuleStatement` | [OrRuleStatement](shapes-1.md#orrulestatement) | no |  | OR rule statement. |
| `MatchingRuleStatement` | [MatchingRuleStatement](shapes-1.md#matchingrulestatement) | no |  | Matching rule statement. |
| `ScriptRuleStatement` | [ScriptRuleStatement](shapes-1.md#scriptrulestatement) | no |  | Script rule statement. |

### InvalidParameterValueException

- Kind: structure (error, client, HTTP 400)
- One or more parameter values are not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidResourceStateException

- Kind: structure (error, client, HTTP 400)
- License Manager cannot allocate a license to a resource because of its state.<br>For example, you cannot allocate a license to an instance in the process of shutting down.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InventoryFilter

- Kind: structure
- An inventory filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | Name of the filter. |
| `Condition` | [InventoryFilterCondition](shapes-1.md#inventoryfiltercondition) | yes |  | Condition of the filter. |
| `Value` | string | no |  | Value of the filter. |

### InventoryFilterCondition

- Kind: enum

| Value | Description |
|---|---|
| `EQUALS` |  |
| `NOT_EQUALS` |  |
| `BEGINS_WITH` |  |
| `CONTAINS` |  |

### Issuer

- Kind: structure
- Details about the issuer of a license.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | Issuer name. |
| `SignKey` | string | no |  | Asymmetric KMS key from Key Management Service. The KMS key must have a key usage of sign and verify, and support the RSASSA-PSS SHA-256 signing algorithm. |

### IssuerDetails

- Kind: structure
- Details associated with the issuer of a license.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | Issuer name. |
| `SignKey` | string | no |  | Asymmetric KMS key from Key Management Service. The KMS key must have a key usage of sign and verify, and support the RSASSA-PSS SHA-256 signing algorithm. |
| `KeyFingerprint` | string | no |  | Issuer key fingerprint. |

### License

- Kind: structure
- Software license that is managed in License Manager.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LicenseArn` | string | no | length 0..2048; pattern `^arn:aws[a-zA-Z-]*:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | Amazon Resource Name (ARN) of the license. |
| `LicenseName` | string | no |  | License name. |
| `ProductName` | string | no |  | Product name. |
| `ProductSKU` | string | no |  | Product SKU. |
| `Issuer` | [IssuerDetails](shapes-1.md#issuerdetails) | no |  | License issuer. |
| `HomeRegion` | string | no |  | Home Region of the license. |
| `Status` | [LicenseStatus](shapes-1.md#licensestatus) | no |  | License status. |
| `Validity` | [DatetimeRange](shapes-1.md#datetimerange) | no |  | Date and time range during which the license is valid, in ISO8601-UTC format. |
| `Beneficiary` | string | no |  | License beneficiary. |
| `Entitlements` | list<[Entitlement](shapes-1.md#entitlement)> | no |  | License entitlements. |
| `ConsumptionConfiguration` | [ConsumptionConfiguration](shapes-1.md#consumptionconfiguration) | no |  | Configuration for consumption of the license. |
| `LicenseMetadata` | list<[Metadata](shapes-1.md#metadata)> | no |  | License metadata. |
| `CreateTime` | string | no | length 0..50; pattern `^(-?(?:[1-9][0-9]*)?[0-9]{4})-(1[0-2]\|0[1-9])-(3[0-1]\|0[1-9]\|[1-2][0-9])T(2[0-3]\|[0-1][0-9]):([0-5][0-9]):([0-5][0-9])(\.[0-9]+)?(Z\|[+-](?:2[ 0-3]\|[0-1][0-9]):[0-5][0-9])+$` | License creation time. |
| `Version` | string | no |  | License version. |

### LicenseAssetGroup

- Kind: structure
- License asset group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | License asset group name. |
| `Description` | string | no |  | License asset group description. |
| `LicenseAssetGroupConfigurations` | list<[LicenseAssetGroupConfiguration](shapes-1.md#licenseassetgroupconfiguration)> | no |  | License asset group configurations. |
| `AssociatedLicenseAssetRulesetARNs` | list<string> | yes |  | ARNs of associated license asset rulesets. |
| `Properties` | list<[LicenseAssetGroupProperty](shapes-1.md#licenseassetgroupproperty)> | no |  | License asset group properties. |
| `LicenseAssetGroupArn` | string | yes | length 0..2048; pattern `^arn:aws[a-zA-Z-]*:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | Amazon Resource Name (ARN) of the license asset group. |
| `Status` | [LicenseAssetGroupStatus](shapes-1.md#licenseassetgroupstatus) | yes |  | License asset group status. |
| `StatusMessage` | string | no |  | License asset group status message. |
| `LatestUsageAnalysisTime` | timestamp | no |  | Latest usage analysis time. |
| `LatestResourceDiscoveryTime` | timestamp | no |  | Latest resource discovery time. |

### LicenseAssetGroupConfiguration

- Kind: structure
- License asset group configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UsageDimension` | string | no |  | License Asset Group Configuration Usage dimension. |

### LicenseAssetGroupProperty

- Kind: structure
- License asset group property.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes |  | Property key. |
| `Value` | string | yes |  | Property value. |

### LicenseAssetGroupStatus

- Kind: enum
- License asset group status. Allowed values are<br>- `ACTIVE`<br>- `DISABLED`<br>- `DELETED`

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `DISABLED` |  |
| `DELETED` |  |

### LicenseAssetRule

- Kind: structure
- License asset rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleStatement` | [RuleStatement](shapes-1.md#rulestatement) | yes |  | Rule statement. |

### LicenseAssetRuleset

- Kind: structure
- License asset ruleset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | License asset ruleset name. |
| `Description` | string | no |  | License asset ruleset description. |
| `Rules` | list<[LicenseAssetRule](shapes-1.md#licenseassetrule)> | yes |  | License asset rules. |
| `LicenseAssetRulesetArn` | string | yes | length 0..2048; pattern `^arn:aws[a-zA-Z-]*:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | Amazon Resource Name (ARN) of the license asset ruleset. |

### LicenseConfiguration

- Kind: structure
- A license configuration is an abstraction of a customer license agreement that can be consumed and enforced by License Manager. Components include specifications for the license type (licensing by instance, socket, CPU, or vCPU), allowed tenancy (shared tenancy, Dedicated Instance, Dedicated Host, or all of these), host affinity (how long a VM must be associated with a host), and the number of licenses purchased and used.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LicenseConfigurationId` | string | no |  | Unique ID of the license configuration. |
| `LicenseConfigurationArn` | string | no |  | Amazon Resource Name (ARN) of the license configuration. |
| `Name` | string | no |  | Name of the license configuration. |
| `Description` | string | no |  | Description of the license configuration. |
| `LicenseCountingType` | [LicenseCountingType](shapes-1.md#licensecountingtype) | no |  | Dimension to use to track the license inventory. |
| `LicenseRules` | list<string> | no |  | License rules. |
| `LicenseCount` | long | no |  | Number of licenses managed by the license configuration. |
| `LicenseCountHardLimit` | boolean | no |  | Number of available licenses as a hard limit. |
| `DisassociateWhenNotFound` | boolean | no |  | When true, disassociates a resource when software is uninstalled. |
| `ConsumedLicenses` | long | no |  | Number of licenses consumed. |
| `Status` | string | no |  | Status of the license configuration. |
| `OwnerAccountId` | string | no |  | Account ID of the license configuration's owner. |
| `ConsumedLicenseSummaryList` | list<[ConsumedLicenseSummary](shapes-1.md#consumedlicensesummary)> | no |  | Summaries for licenses consumed by various resources. |
| `ManagedResourceSummaryList` | list<[ManagedResourceSummary](shapes-1.md#managedresourcesummary)> | no |  | Summaries for managed resources. |
| `ProductInformationList` | list<[ProductInformation](shapes-1.md#productinformation)> | no |  | Product information. |
| `AutomatedDiscoveryInformation` | [AutomatedDiscoveryInformation](shapes-1.md#automateddiscoveryinformation) | no |  | Automated discovery information. |
| `LicenseExpiry` | long | no |  | License configuration expiry time in Unix timestamp format. |

### LicenseConfigurationAssociation

- Kind: structure
- Describes an association with a license configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | no |  | Amazon Resource Name (ARN) of the resource. |
| `ResourceType` | [ResourceType](shapes-1.md#resourcetype) | no |  | Type of server resource. |
| `ResourceOwnerId` | string | no |  | ID of the Amazon Web Services account that owns the resource consuming licenses. |
| `AssociationTime` | timestamp | no |  | Time when the license configuration was associated with the resource. |
| `AmiAssociationScope` | string | no |  | Scope of AMI associations. The possible value is `cross-account`. |

### LicenseConfigurationRuleStatement

- Kind: structure
- License configuration rule statement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AndRuleStatement` | [AndRuleStatement](shapes-1.md#andrulestatement) | no |  | AND rule statement. |
| `OrRuleStatement` | [OrRuleStatement](shapes-1.md#orrulestatement) | no |  | OR rule statement. |
| `MatchingRuleStatement` | [MatchingRuleStatement](shapes-1.md#matchingrulestatement) | no |  | Matching rule statement. |

### LicenseConfigurationStatus

- Kind: enum

| Value | Description |
|---|---|
| `AVAILABLE` |  |
| `DISABLED` |  |

### LicenseConfigurationUsage

- Kind: structure
- Details about the usage of a resource associated with a license configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | no |  | Amazon Resource Name (ARN) of the resource. |
| `ResourceType` | [ResourceType](shapes-1.md#resourcetype) | no |  | Type of resource. |
| `ResourceStatus` | string | no |  | Status of the resource. |
| `ResourceOwnerId` | string | no |  | ID of the account that owns the resource. |
| `AssociationTime` | timestamp | no |  | Time when the license configuration was initially associated with the resource. |
| `ConsumedLicenses` | long | no |  | Number of licenses consumed by the resource. |

### LicenseConversionContext

- Kind: structure
- Information about a license type conversion task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UsageOperation` | string | no | length 0..50 | The Usage operation value that corresponds to the license type you are converting your resource from. For more information about which platforms correspond to which usage operation values see [Sample data: usage operation by platform](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/billing-info-fields.html#billing-info) |
| `ProductCodes` | list<[ProductCodeListItem](shapes-1.md#productcodelistitem)> | no |  | Product codes referred to in the license conversion process. |

### LicenseConversionTask

- Kind: structure
- Information about a license type conversion task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LicenseConversionTaskId` | string | no | length 0..50; pattern `^lct-[a-zA-Z0-9]*$` | The ID of the license type conversion task. |
| `ResourceArn` | string | no |  | The Amazon Resource Name (ARN) of the resource associated with the license type conversion task. |
| `SourceLicenseContext` | [LicenseConversionContext](shapes-1.md#licenseconversioncontext) | no |  | Information about the license type this conversion task converted from. |
| `DestinationLicenseContext` | [LicenseConversionContext](shapes-1.md#licenseconversioncontext) | no |  | Information about the license type this conversion task converted to. |
| `Status` | [LicenseConversionTaskStatus](shapes-1.md#licenseconversiontaskstatus) | no |  | The status of the conversion task. |
| `StatusMessage` | string | no |  | The status message for the conversion task. |
| `StartTime` | timestamp | no |  | The time the conversion task was started at. |
| `LicenseConversionTime` | timestamp | no |  | The time the usage operation value of the resource was changed. |
| `EndTime` | timestamp | no |  | The time the conversion task was completed. |

### LicenseConversionTaskStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |

### LicenseCountingType

- Kind: enum

| Value | Description |
|---|---|
| `vCPU` |  |
| `Instance` |  |
| `Core` |  |
| `Socket` |  |

### LicenseDeletionStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING_DELETE` |  |
| `DELETED` |  |

### LicenseOperationFailure

- Kind: structure
- Describes the failure of a license operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | no |  | Amazon Resource Name (ARN) of the resource. |
| `ResourceType` | [ResourceType](shapes-1.md#resourcetype) | no |  | Resource type. |
| `ErrorMessage` | string | no |  | Error message. |
| `FailureTime` | timestamp | no |  | Failure time. |
| `OperationName` | string | no |  | Name of the operation. |
| `ResourceOwnerId` | string | no |  | ID of the Amazon Web Services account that owns the resource. |
| `OperationRequestedBy` | string | no |  | The requester is "License Manager Automated Discovery". |
| `MetadataList` | list<[Metadata](shapes-1.md#metadata)> | no |  | Reserved. |

### LicenseRuleStatement

- Kind: structure
- License rule statement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AndRuleStatement` | [AndRuleStatement](shapes-1.md#andrulestatement) | no |  | AND rule statement. |
| `OrRuleStatement` | [OrRuleStatement](shapes-1.md#orrulestatement) | no |  | OR rule statement. |
| `MatchingRuleStatement` | [MatchingRuleStatement](shapes-1.md#matchingrulestatement) | no |  | Matching rule statement. |

### LicenseSpecification

- Kind: structure
- Details for associating a license configuration with a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LicenseConfigurationArn` | string | yes |  | Amazon Resource Name (ARN) of the license configuration. |
| `AmiAssociationScope` | string | no |  | Scope of AMI associations. The possible value is `cross-account`. |

### LicenseStatus

- Kind: enum

| Value | Description |
|---|---|
| `AVAILABLE` |  |
| `PENDING_AVAILABLE` |  |
| `DEACTIVATED` |  |
| `SUSPENDED` |  |
| `EXPIRED` |  |
| `PENDING_DELETE` |  |
| `DELETED` |  |

### LicenseUsage

- Kind: structure
- Describes the entitlement usage associated with a license.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EntitlementUsages` | list<[EntitlementUsage](shapes-1.md#entitlementusage)> | no |  | License entitlement usages. |

### LicenseUsageException

- Kind: structure (error, client, HTTP 412)
- You do not have enough licenses available to support a new resource launch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ManagedResourceSummary

- Kind: structure
- Summary information about a managed resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | [ResourceType](shapes-1.md#resourcetype) | no |  | Type of resource associated with a license. |
| `AssociationCount` | long | no |  | Number of resources associated with licenses. |

### MatchingRuleStatement

- Kind: structure
- Matching rule statement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyToMatch` | string | yes |  | Key to match.<br>The following keys and are supported when the RuleStatement type is `Instance`:<br>- `Platform` - The name of the platform. Logical operators are `EQUALS` and `NOT_EQUALS`.<br>- `EC2BillingProduct` - The billing product code. Logical operators are `EQUALS` and `NOT_EQUALS`. Possible values are: `windows-server-enterprise` \| `windows-byol` \| `rhel` \| `rhel-byol` \| `rhel-high-availability` \| `ubuntu-pro` \| `suse-linux` \| `sql-server-standard` \| `sql-server-enterprise`.<br>- `MarketPlaceProductCode` - The Marketplace product code. Logical operators are `EQUALS` and `NOT_EQUALS`.<br>- `AMIId` - The ID of the AMI. Logical operators are `EQUALS` and `NOT_EQUALS`.<br>- `InstanceType` - The instance type. Logical operators are `EQUALS` and `NOT_EQUALS`.<br>- `InstanceId` - The ID of the instance. Logical operators are `EQUALS` and `NOT_EQUALS`.<br>- `HostId` - The ID of the host. Logical operators are `EQUALS` and `NOT_EQUALS`.<br>- `AccountId` - The ID of the account. Logical operators are `EQUALS` and `NOT_EQUALS`.<br>The following keys and are supported when the RuleStatement type is `License`:<br>- `LicenseArn` - The ARN of a Managed Entitlement License. Logical operators are `EQUALS` and `NOT_EQUALS`.<br>- `ProductSKU` - The productSKU of the license. Logical operators are `EQUALS` and `NOT_EQUALS`.<br>- `Issuer` - The issuer of the license. Logical operators are `EQUALS` and `NOT_EQUALS`.<br>- `Beneficiary` - The beneficiary of the license. Logical operators are `EQUALS` and `NOT_EQUALS`.<br>- `LicenseStatus` - The status of the license. Logical operators are `EQUALS` and `NOT_EQUALS`.<br>- `HomeRegion` - The home region of the license. Logical operators are `EQUALS` and `NOT_EQUALS`.<br>The following keys and are supported when the RuleStatement type is `License Configuration`:<br>- `LicenseConfigurationArn` - The ARN of a self-managed license configuration. Logical operators are `EQUALS` and `NOT_EQUALS`.<br>- `AccountId` - The account of the license configuration. Logical operators are `EQUALS` and `NOT_EQUALS`. |
| `Constraint` | string | yes |  | Constraint. |
| `ValueToMatch` | list<string> | yes |  | Value to match. |

### Metadata

- Kind: structure
- Describes key/value pairs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The key name. |
| `Value` | string | no |  | The value. |

### NoEntitlementsAllowedException

- Kind: structure (error, client, HTTP 400)
- There are no entitlements found for this license, or the entitlement maximum count is reached.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Options

- Kind: structure
- The options you can specify when you create a grant or a new version of a grant, such as activation override behavior. For more information, see [Granted licenses in License Manager](https://docs.aws.amazon.com/license-manager/latest/userguide/granted-licenses.html) in the License Manager User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActivationOverrideBehavior` | [ActivationOverrideBehavior](shapes-1.md#activationoverridebehavior) | no |  | An activation option for your grant that determines the behavior of activating a grant. Activation options can only be used with granted licenses sourced from the Amazon Web Services Marketplace. Additionally, the operation must activate the grant. For the `CreateGrantVersion` operation, specify `ACTIVE` for the `Status` parameter. For the `CreateGrant` operation, specify `ACTIVE` for the `DesiredStatus` option.<br>- As a license administrator, you can optionally specify an `ActivationOverrideBehavior` when activating a grant.<br>- As a grantor, you can optionally specify an `ActivationOverrideBehavior` when you activate a grant for a grantee account in your organization.<br>- As a grantee, if the grantor creating the distributed grant doesn’t specify an `ActivationOverrideBehavior`, you can optionally specify one when you are activating the grant.<br>DISTRIBUTED_GRANTS_ONLY<br>Use this value to activate a grant without replacing any member account’s active grants for the same product.<br>ALL_GRANTS_PERMITTED_BY_ISSUER<br>Use this value to activate a grant and disable other active grants in any member accounts for the same product. This action will also replace their previously activated grants with this activated grant. |
| `DesiredStatus` | [GrantStatus](shapes-1.md#grantstatus) | no |  | The status of the grant after License Manager creates it. The only supported value is `ACTIVE`. Specify `ACTIVE` to create and activate the grant in one request.<br>You can specify this option only for the `CreateGrant` operation, and only when the grant principal is an organization or an organizational unit (OU). To change the status of an existing grant, use the `Status` parameter of the `CreateGrantVersion` operation. |

### OrRuleStatement

- Kind: structure
- OR rule statement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MatchingRuleStatements` | list<[MatchingRuleStatement](shapes-1.md#matchingrulestatement)> | no |  | Matching rule statements. |
| `ScriptRuleStatements` | list<[ScriptRuleStatement](shapes-1.md#scriptrulestatement)> | no |  | Script rule statements. |

### OrganizationConfiguration

- Kind: structure
- Configuration information for Organizations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnableIntegration` | boolean | yes | model default `false` | Enables Organizations integration. |

### ProductCodeListItem

- Kind: structure
- A list item that contains a product code.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProductCodeId` | string | yes | pattern `^[A-Za-z0-9]{1,25}$` | The product code ID |
| `ProductCodeType` | [ProductCodeType](shapes-1.md#productcodetype) | yes |  | The product code type |

### ProductCodeType

- Kind: enum

| Value | Description |
|---|---|
| `marketplace` |  |

### ProductInformation

- Kind: structure
- Describes product information for a license configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | string | yes |  | Resource type. The possible values are `SSM_MANAGED` \| `RDS`. |
| `ProductInformationFilterList` | list<[ProductInformationFilter](shapes-1.md#productinformationfilter)> | yes |  | A Product information filter consists of a `ProductInformationFilterComparator` which is a logical operator, a `ProductInformationFilterName` which specifies the type of filter being declared, and a `ProductInformationFilterValue` that specifies the value to filter on.<br>Accepted values for `ProductInformationFilterName` are listed here along with descriptions and valid options for `ProductInformationFilterComparator`.<br>The following filters and are supported when the resource type is `SSM_MANAGED`:<br>- `Application Name` - The name of the application. Logical operator is `EQUALS`.<br>- `Application Publisher` - The publisher of the application. Logical operator is `EQUALS`.<br>- `Application Version` - The version of the application. Logical operator is `EQUALS`.<br>- `Platform Name` - The name of the platform. Logical operator is `EQUALS`.<br>- `Platform Type` - The platform type. Logical operator is `EQUALS`.<br>- `Tag:key` - The key of a tag attached to an Amazon Web Services resource you wish to exclude from automated discovery. Logical operator is `NOT_EQUALS`. The key for your tag must be appended to `Tag:` following the example: `Tag:name-of-your-key`. `ProductInformationFilterValue` is optional if you are not using values for the key.<br>- `AccountId` - The 12-digit ID of an Amazon Web Services account you wish to exclude from automated discovery. Logical operator is `NOT_EQUALS`.<br>- `License Included` - The type of license included. Logical operators are `EQUALS` and `NOT_EQUALS`. Possible values are: `sql-server-enterprise` \| `sql-server-standard` \| `sql-server-web` \| `windows-server-datacenter`.<br>The following filters and logical operators are supported when the resource type is `RDS`:<br>- `Engine Edition` - The edition of the database engine. Logical operator is `EQUALS`. Possible values are: `oracle-ee` \| `oracle-se` \| `oracle-se1` \| `oracle-se2` \| `db2-se` \| `db2-ae`.<br>- `License Pack` - The license pack. Logical operator is `EQUALS`. Possible values are: `data guard` \| `diagnostic pack sqlt` \| `tuning pack sqlt` \| `ols` \| `olap`. |

### ProductInformationFilter

- Kind: structure
- Describes product information filters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProductInformationFilterName` | string | yes |  | Filter name. |
| `ProductInformationFilterValue` | list<string> | no |  | Filter value. |
| `ProductInformationFilterComparator` | string | yes |  | Logical operator. |

### ProvisionalConfiguration

- Kind: structure
- Details about a provisional configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxTimeToLiveInMinutes` | integer | yes |  | Maximum time for the provisional configuration, in minutes. |

### RateLimitExceededException

- Kind: structure (error, client, HTTP 429)
- Too many requests have been submitted. Try again after a brief wait.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ReceivedMetadata

- Kind: structure
- Metadata associated with received licenses and grants.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReceivedStatus` | [ReceivedStatus](shapes-1.md#receivedstatus) | no |  | Received status. |
| `ReceivedStatusReason` | string | no | length 0..400; pattern `^[\s\S]+$` | Received status reason. |
| `AllowedOperations` | list<[AllowedOperation](shapes-1.md#allowedoperation)> | no | length 1..8 | Allowed operations. |
| `GrantType` | [GrantType](shapes-1.md#granttype) | no |  | The type of the grant through which the license was received. Valid values:<br>- `BuyerGrant` - Grants you the entitlement to use the license.<br>- `DelegateGrant` - Gives you read-only visibility into the licenses and grants distributed to buyers, with no entitlement to use them. |

### ReceivedStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING_WORKFLOW` |  |
| `PENDING_ACCEPT` |  |
| `REJECTED` |  |
| `ACTIVE` |  |
| `FAILED_WORKFLOW` |  |
| `DELETED` |  |
| `DISABLED` |  |
| `WORKFLOW_COMPLETED` |  |

### RedirectException

- Kind: structure (error, client, HTTP 308)
- This is not the correct Region for the resource. Try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Location` | string | no |  |  |
| `Message` | string | no |  |  |

### RegionStatus

- Kind: structure
- Status information for a specific region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | string | no |  | Status value for the region. |

### RenewType

- Kind: enum

| Value | Description |
|---|---|
| `None` |  |
| `Weekly` |  |
| `Monthly` |  |

### ReportContext

- Kind: structure
- Details of the license configuration that this generator reports on.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `licenseConfigurationArns` | list<string> | no | model default `[]` | Amazon Resource Name (ARN) of the license configuration that this generator reports on. |
| `licenseAssetGroupArns` | list<string> | no |  | Amazon Resource Names (ARNs) of the license asset groups to include in the report. |
| `reportStartDate` | timestamp | no |  | Start date for the report data collection period. |
| `reportEndDate` | timestamp | no |  | End date for the report data collection period. |

### ReportFrequency

- Kind: structure
- Details about how frequently reports are generated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | integer | no |  | Number of times within the frequency period that a report is generated. The only supported value is `1`. |
| `period` | [ReportFrequencyType](shapes-1.md#reportfrequencytype) | no |  | Time period between each report. The period can be daily, weekly, or monthly. |

### ReportFrequencyType

- Kind: enum

| Value | Description |
|---|---|
| `DAY` |  |
| `WEEK` |  |
| `MONTH` |  |
| `ONE_TIME` |  |

### ReportGenerator

- Kind: structure
- Describe the details of a report generator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReportGeneratorName` | string | no |  | Name of the report generator. |
| `ReportType` | list<[ReportType](shapes-1.md#reporttype)> | no |  | Type of reports that are generated. |
| `ReportContext` | [ReportContext](shapes-1.md#reportcontext) | no |  | License configuration type for this generator. |
| `ReportFrequency` | [ReportFrequency](shapes-1.md#reportfrequency) | no |  | Details about how frequently reports are generated. |
| `LicenseManagerReportGeneratorArn` | string | no |  | Amazon Resource Name (ARN) of the report generator. |
| `LastRunStatus` | string | no |  | Status of the last report generation attempt. |
| `LastRunFailureReason` | string | no |  | Failure message for the last report generation attempt. |
| `LastReportGenerationTime` | string | no |  | Time the last report was generated at. |
| `ReportCreatorAccount` | string | no |  | The Amazon Web Services account ID used to create the report generator. |
| `Description` | string | no |  | Description of the report generator. |
| `S3Location` | [S3Location](shapes-1.md#s3location) | no |  | Details of the S3 bucket that report generator reports are published to. |
| `CreateTime` | string | no |  | Time the report was created. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | Tags associated with the report generator. |

### ReportType

- Kind: enum

| Value | Description |
|---|---|
| `LicenseConfigurationSummaryReport` |  |
| `LicenseConfigurationUsageReport` |  |
| `LicenseAssetGroupUsageReport` |  |

### ResourceInventory

- Kind: structure
- Details about a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceId` | string | no |  | ID of the resource. |
| `ResourceType` | [ResourceType](shapes-1.md#resourcetype) | no |  | Type of resource. |
| `ResourceArn` | string | no |  | Amazon Resource Name (ARN) of the resource. |
| `Platform` | string | no |  | Platform of the resource. |
| `PlatformVersion` | string | no |  | Platform version of the resource in the inventory. |
| `ResourceOwningAccountId` | string | no |  | ID of the account that owns the resource. |
| `MarketplaceProductCodes` | list<string> | no |  | List of Marketplace product codes associated with the resource. |
| `UsageOperation` | string | no |  | Usage operation value that corresponds to the license type for billing purposes. |
| `AmiId` | string | no |  | Amazon Machine Image (AMI) ID associated with the resource. |
| `HostId` | string | no |  | Dedicated Host ID where the resource is running. |
| `Region` | string | no |  | Region where the resource is located. |
| `InstanceType` | string | no |  | EC2 instance type of the resource. |

### ResourceLimitExceededException

- Kind: structure (error, client, HTTP 400)
- Your resource limits have been exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 400)
- The resource cannot be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ResourceType

- Kind: enum

| Value | Description |
|---|---|
| `EC2_INSTANCE` |  |
| `EC2_HOST` |  |
| `EC2_AMI` |  |
| `RDS` |  |
| `SYSTEMS_MANAGER_MANAGED_INSTANCE` |  |

### RuleStatement

- Kind: structure
- Rule statement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LicenseConfigurationRuleStatement` | [LicenseConfigurationRuleStatement](shapes-1.md#licenseconfigurationrulestatement) | no |  | License configuration rule statement. |
| `LicenseRuleStatement` | [LicenseRuleStatement](shapes-1.md#licenserulestatement) | no |  | License rule statement. |
| `InstanceRuleStatement` | [InstanceRuleStatement](shapes-1.md#instancerulestatement) | no |  | Instance rule statement. |

### S3Location

- Kind: structure
- Details of the S3 bucket that report generator reports are published to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucket` | string | no |  | Name of the S3 bucket reports are published to. |
| `keyPrefix` | string | no |  | Prefix of the S3 bucket reports are published to. |

### ScriptRuleStatement

- Kind: structure
- Rule statement that uses a script to evaluate license asset conditions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyToMatch` | string | yes |  | Key name to match against in the script rule evaluation. |
| `Script` | string | yes |  | Script code used to evaluate the rule condition. |

### ServerInternalException

- Kind: structure (error, server, HTTP 500)
- The server experienced an internal error. Try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ServiceStatus

- Kind: structure
- Overall service status information for License Manager.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CrossAccountDiscovery` | [CrossAccountDiscoveryServiceStatus](shapes-1.md#crossaccountdiscoveryservicestatus) | no |  | Status of cross-account discovery service. |
| `CrossRegionDiscovery` | [CrossRegionDiscoveryStatus](shapes-1.md#crossregiondiscoverystatus) | no |  | Status of cross-region discovery service. |

### Tag

- Kind: structure
- Details about the tags for a resource. For more information about tagging support in License Manager, see the [TagResource](https://docs.aws.amazon.com/license-manager/latest/APIReference/API_TagResource.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no |  | The tag key. |
| `Value` | string | no |  | The tag value. |

### TokenData

- Kind: structure
- Describes a token.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TokenId` | string | no |  | Token ID. |
| `TokenType` | string | no |  | Type of token generated. The supported value is `REFRESH_TOKEN`. |
| `LicenseArn` | string | no |  | Amazon Resource Name (ARN) of the license. |
| `ExpirationTime` | string | no | length 0..50; pattern `^(-?(?:[1-9][0-9]*)?[0-9]{4})-(1[0-2]\|0[1-9])-(3[0-1]\|0[1-9]\|[1-2][0-9])T(2[0-3]\|[0-1][0-9]):([0-5][0-9]):([0-5][0-9])(\.[0-9]+)?(Z\|[+-](?:2[ 0-3]\|[0-1][0-9]):[0-5][0-9])+$` | Token expiration time, in ISO8601-UTC format. |
| `TokenProperties` | list<string> | no | length 0..3 | Data specified by the caller. |
| `RoleArns` | list<string> | no |  | Amazon Resource Names (ARN) of the roles included in the token. |
| `Status` | string | no |  | Token status. The possible values are `AVAILABLE` and `DELETED`. |

### TokenType

- Kind: enum

| Value | Description |
|---|---|
| `REFRESH_TOKEN` |  |

### UnsupportedDigitalSignatureMethodException

- Kind: structure (error, client, HTTP 400)
- The digital signature method is unsupported. Try your request again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The provided input is not valid. Try your request again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/license-manager/service/2018-08-01/license-manager-2018-08-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
