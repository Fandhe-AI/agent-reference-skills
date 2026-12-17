---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/license-manager/service/2018-08-01/license-manager-2018-08-01.json
---

# AWS License Manager operations (license-manager) (part 1/2)

## Signature / Usage

Operations of `license-manager` (sdkId `License Manager`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AcceptGrant`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AWSLicenseManager.AcceptGrant
```

## Options / Props

### `AcceptGrant`

- Accepts the specified grant.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.AcceptGrant`
- CLI: `aws license-manager accept-grant`
- boto3: `accept_grant` (client `license-manager`)
- IAM actions: `license-manager:AcceptGrant`

Request (`AcceptGrantRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GrantArn` | string | yes | length 0..2048; pattern `^arn:aws[a-zA-Z-]*:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | Amazon Resource Name (ARN) of the grant. |

Response (`AcceptGrantResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GrantArn` | string | length 0..2048; pattern `^arn:aws[a-zA-Z-]*:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | Grant ARN. |
| `Status` | [GrantStatus](shapes-1.md#grantstatus) |  | Grant status. |
| `Version` | string |  | Grant version. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ResourceLimitExceededException`](shapes-1.md#resourcelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ValidationException`](shapes-1.md#validationexception)

### `CheckInLicense`

- Checks in the specified license. Check in a license when it is no longer in use.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.CheckInLicense`
- CLI: `aws license-manager check-in-license`
- boto3: `check_in_license` (client `license-manager`)
- IAM actions: `license-manager:CheckInLicense`

Request (`CheckInLicenseRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LicenseConsumptionToken` | string | yes |  | License consumption token. |
| `Beneficiary` | string | no |  | License beneficiary. |

Response (`CheckInLicenseResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`ConflictException`](shapes-1.md#conflictexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ValidationException`](shapes-1.md#validationexception)

### `CheckoutBorrowLicense`

- Checks out the specified license for offline use.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.CheckoutBorrowLicense`
- CLI: `aws license-manager checkout-borrow-license`
- boto3: `checkout_borrow_license` (client `license-manager`)
- IAM actions: `license-manager:CheckoutBorrowLicense`

Request (`CheckoutBorrowLicenseRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LicenseArn` | string | yes | length 0..2048; pattern `^arn:aws[a-zA-Z-]*:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | Amazon Resource Name (ARN) of the license. The license must use the borrow consumption configuration. |
| `Entitlements` | list<[EntitlementData](shapes-1.md#entitlementdata)> | yes |  | License entitlements. Partial checkouts are not supported. |
| `DigitalSignatureMethod` | [DigitalSignatureMethod](shapes-1.md#digitalsignaturemethod) | yes |  | Digital signature method. The possible value is JSON Web Signature (JWS) algorithm PS384. For more information, see [RFC 7518 Digital Signature with RSASSA-PSS](https://tools.ietf.org/html/rfc7518#section-3.5). |
| `NodeId` | string | no |  | Node ID. |
| `CheckoutMetadata` | list<[Metadata](shapes-1.md#metadata)> | no |  | Information about constraints. |
| `ClientToken` | string | yes | length 0..2048; pattern `^\S+$` | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`CheckoutBorrowLicenseResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LicenseArn` | string | length 0..2048; pattern `^arn:aws[a-zA-Z-]*:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | Amazon Resource Name (ARN) of the license. |
| `LicenseConsumptionToken` | string |  | License consumption token. |
| `EntitlementsAllowed` | list<[EntitlementData](shapes-1.md#entitlementdata)> |  | Allowed license entitlements. |
| `NodeId` | string |  | Node ID. |
| `SignedToken` | string | length 4096.. | Signed token. |
| `IssuedAt` | string | length 0..50; pattern `^(-?(?:[1-9][0-9]*)?[0-9]{4})-(1[0-2]\|0[1-9])-(3[0-1]\|0[1-9]\|[1-2][0-9])T(2[0-3]\|[0-1][0-9]):([0-5][0-9]):([0-5][0-9])(\.[0-9]+)?(Z\|[+-](?:2[ 0-3]\|[0-1][0-9]):[0-5][0-9])+$` | Date and time at which the license checkout is issued. |
| `Expiration` | string | length 0..50; pattern `^(-?(?:[1-9][0-9]*)?[0-9]{4})-(1[0-2]\|0[1-9])-(3[0-1]\|0[1-9]\|[1-2][0-9])T(2[0-3]\|[0-1][0-9]):([0-5][0-9]):([0-5][0-9])(\.[0-9]+)?(Z\|[+-](?:2[ 0-3]\|[0-1][0-9]):[0-5][0-9])+$` | Date and time at which the license checkout expires. |
| `CheckoutMetadata` | list<[Metadata](shapes-1.md#metadata)> |  | Information about constraints. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`EntitlementNotAllowedException`](shapes-1.md#entitlementnotallowedexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`NoEntitlementsAllowedException`](shapes-1.md#noentitlementsallowedexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`RedirectException`](shapes-1.md#redirectexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`UnsupportedDigitalSignatureMethodException`](shapes-1.md#unsupporteddigitalsignaturemethodexception), [`ValidationException`](shapes-1.md#validationexception)

### `CheckoutLicense`

- Checks out the specified license.<br>Note:<br>If the account that created the license is the same that is performing the check out, you must specify the account as the beneficiary.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.CheckoutLicense`
- CLI: `aws license-manager checkout-license`
- boto3: `checkout_license` (client `license-manager`)
- IAM actions: `license-manager:CheckoutLicense`

Request (`CheckoutLicenseRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProductSKU` | string | yes |  | Product SKU. |
| `CheckoutType` | [CheckoutType](shapes-1.md#checkouttype) | yes |  | Checkout type. |
| `KeyFingerprint` | string | yes |  | Key fingerprint identifying the license. |
| `Entitlements` | list<[EntitlementData](shapes-1.md#entitlementdata)> | yes |  | License entitlements. |
| `ClientToken` | string | yes | length 0..2048; pattern `^\S+$` | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `Beneficiary` | string | no |  | License beneficiary. |
| `NodeId` | string | no |  | Node ID. |

Response (`CheckoutLicenseResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CheckoutType` | [CheckoutType](shapes-1.md#checkouttype) |  | Checkout type. |
| `LicenseConsumptionToken` | string |  | License consumption token. |
| `EntitlementsAllowed` | list<[EntitlementData](shapes-1.md#entitlementdata)> |  | Allowed license entitlements. |
| `SignedToken` | string | length 4096.. | Signed token. |
| `NodeId` | string |  | Node ID. |
| `IssuedAt` | string | length 0..50; pattern `^(-?(?:[1-9][0-9]*)?[0-9]{4})-(1[0-2]\|0[1-9])-(3[0-1]\|0[1-9]\|[1-2][0-9])T(2[0-3]\|[0-1][0-9]):([0-5][0-9]):([0-5][0-9])(\.[0-9]+)?(Z\|[+-](?:2[ 0-3]\|[0-1][0-9]):[0-5][0-9])+$` | Date and time at which the license checkout is issued. |
| `Expiration` | string | length 0..50; pattern `^(-?(?:[1-9][0-9]*)?[0-9]{4})-(1[0-2]\|0[1-9])-(3[0-1]\|0[1-9]\|[1-2][0-9])T(2[0-3]\|[0-1][0-9]):([0-5][0-9]):([0-5][0-9])(\.[0-9]+)?(Z\|[+-](?:2[ 0-3]\|[0-1][0-9]):[0-5][0-9])+$` | Date and time at which the license checkout expires. |
| `LicenseArn` | string |  | Amazon Resource Name (ARN) of the checkout license. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`NoEntitlementsAllowedException`](shapes-1.md#noentitlementsallowedexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`RedirectException`](shapes-1.md#redirectexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`UnsupportedDigitalSignatureMethodException`](shapes-1.md#unsupporteddigitalsignaturemethodexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateGrant`

- Creates a grant for the specified license. A grant shares the use of license entitlements with a specific Amazon Web Services account, an organization, or an organizational unit (OU). For more information, see [Granted licenses in License Manager](https://docs.aws.amazon.com/license-manager/latest/userguide/granted-licenses.html) in the License Manager User Guide.<br>Set the type of grant with the `GrantType` field:<br>- `BuyerGrant` - The default grant type, created by the seller when a customer subscribes to a product. The seller creates a license for the subscription and a buyer grant for the customer. With a buyer grant, the customer can use, consume, and distribute the license, according to the permissions the seller sets in the product contract.<br>- `DelegateGrant` - A delegate grant gives the grantee read-only visibility into the licenses and grants that you have distributed to buyers for a product. The grantee can monitor that activity on your behalf, and can also listen for the related Amazon EventBridge events. A delegate grant conveys no entitlement to use the licenses, and its only allowed operation is `ListReceivedLicenses`. You must create the delegate grant, and its license, from the same Amazon Web Services account that you used to create those buyer licenses and grants.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.CreateGrant`
- CLI: `aws license-manager create-grant`
- boto3: `create_grant` (client `license-manager`)
- IAM actions: `license-manager:CreateGrant`, `license-manager:TagResource`

Request (`CreateGrantRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | yes | length 0..2048; pattern `^\S+$` | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `GrantName` | string | yes |  | Grant name. |
| `LicenseArn` | string | yes | length 0..2048; pattern `^arn:aws[a-zA-Z-]*:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | Amazon Resource Name (ARN) of the license. |
| `Principals` | list<string> | yes | length 1..1 | The grant principals. You can specify one of the following as an Amazon Resource Name (ARN):<br>- An Amazon Web Services account, which includes only the account specified.<br>- An organizational unit (OU), which includes all accounts in the OU.<br>- An organization, which will include all accounts across your organization. |
| `HomeRegion` | string | yes |  | Home Region of the grant. |
| `AllowedOperations` | list<[AllowedOperation](shapes-1.md#allowedoperation)> | yes | length 1..8 | Allowed operations for the grant. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | Tags to add to the grant. For more information about tagging support in License Manager, see the [TagResource](https://docs.aws.amazon.com/license-manager/latest/APIReference/API_TagResource.html) operation. |
| `GrantType` | [GrantType](shapes-1.md#granttype) | no |  | The type of grant to create. For more information about each type, see the preceding description of this operation. Valid values:<br>- `BuyerGrant` - The default grant type if you don't specify a value. Conveys the entitlement to use the license.<br>- `DelegateGrant` - Gives the grantee read-only visibility into the licenses and grants that you have distributed to buyers, with no entitlement to use them. |
| `Options` | [Options](shapes-1.md#options) | no |  | The options for the grant: the status to set after creation, and how activating the grant affects other active grants for the same product. |

Response (`CreateGrantResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GrantArn` | string | length 0..2048; pattern `^arn:aws[a-zA-Z-]*:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | Grant ARN. |
| `Status` | [GrantStatus](shapes-1.md#grantstatus) |  | Grant status. |
| `Version` | string |  | Grant version. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ResourceLimitExceededException`](shapes-1.md#resourcelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateGrantVersion`

- Creates a new version of the specified grant. For more information, see [Granted licenses in License Manager](https://docs.aws.amazon.com/license-manager/latest/userguide/granted-licenses.html) in the License Manager User Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.CreateGrantVersion`
- CLI: `aws license-manager create-grant-version`
- boto3: `create_grant_version` (client `license-manager`)
- IAM actions: `license-manager:CreateGrantVersion`

Request (`CreateGrantVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientToken` | string | yes | length 0..2048; pattern `^\S+$` | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `GrantArn` | string | yes | length 0..2048; pattern `^arn:aws[a-zA-Z-]*:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | Amazon Resource Name (ARN) of the grant. |
| `GrantName` | string | no |  | Grant name. |
| `AllowedOperations` | list<[AllowedOperation](shapes-1.md#allowedoperation)> | no | length 1..8 | Allowed operations for the grant. |
| `Status` | [GrantStatus](shapes-1.md#grantstatus) | no |  | Grant status. |
| `StatusReason` | string | no | length 0..400; pattern `^[\s\S]+$` | Grant status reason. |
| `SourceVersion` | string | no |  | Current version of the grant. |
| `Options` | [Options](shapes-1.md#options) | no |  | The options specified for the grant. |

Response (`CreateGrantVersionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GrantArn` | string | length 0..2048; pattern `^arn:aws[a-zA-Z-]*:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | Grant ARN. |
| `Status` | [GrantStatus](shapes-1.md#grantstatus) |  | Grant status. |
| `Version` | string |  | New version of the grant. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ResourceLimitExceededException`](shapes-1.md#resourcelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateLicense`

- Creates a license.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.CreateLicense`
- CLI: `aws license-manager create-license`
- boto3: `create_license` (client `license-manager`)
- IAM actions: `license-manager:CreateLicense`, `license-manager:TagResource`

Request (`CreateLicenseRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LicenseName` | string | yes |  | License name. |
| `ProductName` | string | yes |  | Product name. |
| `ProductSKU` | string | yes |  | Product SKU. |
| `Issuer` | [Issuer](shapes-1.md#issuer) | yes |  | License issuer. |
| `HomeRegion` | string | yes |  | Home Region for the license. |
| `Validity` | [DatetimeRange](shapes-1.md#datetimerange) | yes |  | Date and time range during which the license is valid, in ISO8601-UTC format. |
| `Entitlements` | list<[Entitlement](shapes-1.md#entitlement)> | yes |  | License entitlements. |
| `Beneficiary` | string | yes |  | License beneficiary. |
| `ConsumptionConfiguration` | [ConsumptionConfiguration](shapes-1.md#consumptionconfiguration) | yes |  | Configuration for consumption of the license. Choose a provisional configuration for workloads running with continuous connectivity. Choose a borrow configuration for workloads with offline usage. |
| `LicenseMetadata` | list<[Metadata](shapes-1.md#metadata)> | no |  | Information about the license. |
| `ClientToken` | string | yes | length 0..2048; pattern `^\S+$` | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | Tags to add to the license. For more information about tagging support in License Manager, see the [TagResource](https://docs.aws.amazon.com/license-manager/latest/APIReference/API_TagResource.html) operation. |

Response (`CreateLicenseResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LicenseArn` | string | length 0..2048; pattern `^arn:aws[a-zA-Z-]*:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | Amazon Resource Name (ARN) of the license. |
| `Status` | [LicenseStatus](shapes-1.md#licensestatus) |  | License status. |
| `Version` | string |  | License version. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`RedirectException`](shapes-1.md#redirectexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateLicenseAssetGroup`

- Creates a license asset group.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.CreateLicenseAssetGroup`
- CLI: `aws license-manager create-license-asset-group`
- boto3: `create_license_asset_group` (client `license-manager`)
- IAM actions: `license-manager:CreateLicenseAssetGroup`, `license-manager:TagResource`

Request (`CreateLicenseAssetGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 0..128 | License asset group name. |
| `Description` | string | no | length 0..1024 | License asset group description. |
| `LicenseAssetGroupConfigurations` | list<[LicenseAssetGroupConfiguration](shapes-1.md#licenseassetgroupconfiguration)> | yes |  | License asset group configurations. |
| `AssociatedLicenseAssetRulesetARNs` | list<string> | yes |  | ARNs of associated license asset rulesets. |
| `Properties` | list<[LicenseAssetGroupProperty](shapes-1.md#licenseassetgroupproperty)> | no |  | License asset group properties. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | Tags to add to the license asset group. |
| `ClientToken` | string | yes |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`CreateLicenseAssetGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LicenseAssetGroupArn` | string |  | Amazon Resource Name (ARN) of the license asset group. |
| `Status` | string |  | License asset group status. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateLicenseAssetRuleset`

- Creates a license asset ruleset.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.CreateLicenseAssetRuleset`
- CLI: `aws license-manager create-license-asset-ruleset`
- boto3: `create_license_asset_ruleset` (client `license-manager`)
- IAM actions: `license-manager:CreateLicenseAssetRuleset`, `license-manager:TagResource`

Request (`CreateLicenseAssetRulesetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 0..128 | License asset ruleset name. |
| `Description` | string | no | length 0..1024 | License asset ruleset description. |
| `Rules` | list<[LicenseAssetRule](shapes-1.md#licenseassetrule)> | yes |  | License asset rules. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | Tags to add to the license asset ruleset. |
| `ClientToken` | string | yes |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`CreateLicenseAssetRulesetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LicenseAssetRulesetArn` | string |  | Amazon Resource Name (ARN) of the license asset ruleset. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateLicenseConfiguration`

- Creates a license configuration.<br>A license configuration is an abstraction of a customer license agreement that can be consumed and enforced by License Manager. Components include specifications for the license type (licensing by instance, socket, CPU, or vCPU), allowed tenancy (shared tenancy, Dedicated Instance, Dedicated Host, or all of these), license affinity to host (how long a license must be associated with a host), and the number of licenses purchased and used.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.CreateLicenseConfiguration`
- CLI: `aws license-manager create-license-configuration`
- boto3: `create_license_configuration` (client `license-manager`)
- IAM actions: `license-manager:CreateLicenseConfiguration`, `license-manager:TagResource`

Request (`CreateLicenseConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | Name of the license configuration. |
| `Description` | string | no |  | Description of the license configuration. |
| `LicenseCountingType` | [LicenseCountingType](shapes-1.md#licensecountingtype) | yes |  | Dimension used to track the license inventory. |
| `LicenseCount` | long | no |  | Number of licenses managed by the license configuration. |
| `LicenseCountHardLimit` | boolean | no |  | Indicates whether hard or soft license enforcement is used. Exceeding a hard limit blocks the launch of new instances. |
| `LicenseRules` | list<string> | no |  | License rules. The syntax is #name=value (for example, #allowedTenancy=EC2-DedicatedHost). The available rules vary by dimension, as follows.<br>- `Cores` dimension: `allowedTenancy` \| `licenseAffinityToHost` \| `maximumCores` \| `minimumCores`<br>- `Instances` dimension: `allowedTenancy` \| `maximumVcpus` \| `minimumVcpus`<br>- `Sockets` dimension: `allowedTenancy` \| `licenseAffinityToHost` \| `maximumSockets` \| `minimumSockets`<br>- `vCPUs` dimension: `allowedTenancy` \| `honorVcpuOptimization` \| `maximumVcpus` \| `minimumVcpus`<br>The unit for `licenseAffinityToHost` is days and the range is 1 to 180. The possible values for `allowedTenancy` are `EC2-Default`, `EC2-DedicatedHost`, and `EC2-DedicatedInstance`. The possible values for `honorVcpuOptimization` are `True` and `False`. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | Tags to add to the license configuration. |
| `DisassociateWhenNotFound` | boolean | no |  | When true, disassociates a resource when software is uninstalled. |
| `ProductInformationList` | list<[ProductInformation](shapes-1.md#productinformation)> | no |  | Product information. |
| `LicenseExpiry` | long | no |  | License configuration expiry. |

Response (`CreateLicenseConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LicenseConfigurationArn` | string |  | Amazon Resource Name (ARN) of the license configuration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ResourceLimitExceededException`](shapes-1.md#resourcelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception)

### `CreateLicenseConversionTaskForResource`

- Creates a new license conversion task.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.CreateLicenseConversionTaskForResource`
- CLI: `aws license-manager create-license-conversion-task-for-resource`
- boto3: `create_license_conversion_task_for_resource` (client `license-manager`)
- IAM actions: `license-manager:CreateLicenseConversionTaskForResource`

Request (`CreateLicenseConversionTaskForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 0..2048; pattern `^arn:aws[a-zA-Z-]*:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | Amazon Resource Name (ARN) of the resource you are converting the license type for. |
| `SourceLicenseContext` | [LicenseConversionContext](shapes-1.md#licenseconversioncontext) | yes |  | Information that identifies the license type you are converting from. For the structure of the source license, see [Convert a license type using the CLI](https://docs.aws.amazon.com/license-manager/latest/userguide/conversion-procedures.html#conversion-cli) in the License Manager User Guide. |
| `DestinationLicenseContext` | [LicenseConversionContext](shapes-1.md#licenseconversioncontext) | yes |  | Information that identifies the license type you are converting to. For the structure of the destination license, see [Convert a license type using the CLI](https://docs.aws.amazon.com/license-manager/latest/userguide/conversion-procedures.html#conversion-cli) in the License Manager User Guide. |

Response (`CreateLicenseConversionTaskForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LicenseConversionTaskId` | string | length 0..50; pattern `^lct-[a-zA-Z0-9]*$` | The ID of the created license type conversion task. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateLicenseManagerReportGenerator`

- Creates a report generator.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.CreateLicenseManagerReportGenerator`
- CLI: `aws license-manager create-license-manager-report-generator`
- boto3: `create_license_manager_report_generator` (client `license-manager`)
- IAM actions: `license-manager:CreateLicenseManagerReportGenerator`, `license-manager:TagResource`

Request (`CreateLicenseManagerReportGeneratorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReportGeneratorName` | string | yes | length 1..100 | Name of the report generator. |
| `Type` | list<[ReportType](shapes-1.md#reporttype)> | yes |  | Type of reports to generate. The following report types an be generated:<br>- License configuration report - Reports the number and details of consumed licenses for a license configuration.<br>- Resource report - Reports the tracked licenses and resource consumption for a license configuration. |
| `ReportContext` | [ReportContext](shapes-1.md#reportcontext) | yes |  | Defines the type of license configuration the report generator tracks. |
| `ReportFrequency` | [ReportFrequency](shapes-1.md#reportfrequency) | yes |  | Frequency by which reports are generated. Reports can be generated daily, monthly, or weekly. |
| `ClientToken` | string | yes | length 1..36 | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `Description` | string | no |  | Description of the report generator. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | Tags to add to the report generator. |

Response (`CreateLicenseManagerReportGeneratorResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LicenseManagerReportGeneratorArn` | string |  | The Amazon Resource Name (ARN) of the new report generator. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ResourceLimitExceededException`](shapes-1.md#resourcelimitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateLicenseVersion`

- Creates a new version of the specified license.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.CreateLicenseVersion`
- CLI: `aws license-manager create-license-version`
- boto3: `create_license_version` (client `license-manager`)
- IAM actions: `license-manager:CreateLicenseVersion`

Request (`CreateLicenseVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LicenseArn` | string | yes | length 0..2048; pattern `^arn:aws[a-zA-Z-]*:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | Amazon Resource Name (ARN) of the license. |
| `LicenseName` | string | yes |  | License name. |
| `ProductName` | string | yes |  | Product name. |
| `Issuer` | [Issuer](shapes-1.md#issuer) | yes |  | License issuer. |
| `HomeRegion` | string | yes |  | Home Region of the license. |
| `Validity` | [DatetimeRange](shapes-1.md#datetimerange) | yes |  | Date and time range during which the license is valid, in ISO8601-UTC format. |
| `LicenseMetadata` | list<[Metadata](shapes-1.md#metadata)> | no |  | Information about the license. |
| `Entitlements` | list<[Entitlement](shapes-1.md#entitlement)> | yes |  | License entitlements. |
| `ConsumptionConfiguration` | [ConsumptionConfiguration](shapes-1.md#consumptionconfiguration) | yes |  | Configuration for consumption of the license. Choose a provisional configuration for workloads running with continuous connectivity. Choose a borrow configuration for workloads with offline usage. |
| `Status` | [LicenseStatus](shapes-1.md#licensestatus) | yes |  | License status. |
| `ClientToken` | string | yes | length 0..2048; pattern `^\S+$` | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `SourceVersion` | string | no |  | Current version of the license. |
| `ResetUsage` | boolean | no | model default `false` | Specifies whether to reset the license usage for the new license version. If you don't specify a value, the license usage is not reset. |

Response (`CreateLicenseVersionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LicenseArn` | string | length 0..2048; pattern `^arn:aws[a-zA-Z-]*:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | License ARN. |
| `Version` | string |  | New version of the license. |
| `Status` | [LicenseStatus](shapes-1.md#licensestatus) |  | License status. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`ConflictException`](shapes-1.md#conflictexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`RedirectException`](shapes-1.md#redirectexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateToken`

- Creates a long-lived token.<br>A refresh token is a JWT token used to get an access token. With an access token, you can call AssumeRoleWithWebIdentity to get role credentials that you can use to call License Manager to manage the specified license.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.CreateToken`
- CLI: `aws license-manager create-token`
- boto3: `create_token` (client `license-manager`)
- IAM actions: `license-manager:CreateToken`

Request (`CreateTokenRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LicenseArn` | string | yes | length 0..2048; pattern `^arn:aws[a-zA-Z-]*:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | Amazon Resource Name (ARN) of the license. The ARN is mapped to the aud claim of the JWT token. |
| `RoleArns` | list<string> | no |  | Amazon Resource Name (ARN) of the IAM roles to embed in the token. License Manager does not check whether the roles are in use. |
| `ExpirationInDays` | integer | no |  | Token expiration, in days, counted from token creation. The default is 365 days. |
| `TokenProperties` | list<string> | no | length 0..3 | Data specified by the caller to be included in the JWT token. The data is mapped to the amr claim of the JWT token. |
| `ClientToken` | string | yes | length 0..2048; pattern `^\S+$` | Idempotency token, valid for 10 minutes. |

Response (`CreateTokenResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TokenId` | string |  | Token ID. |
| `TokenType` | [TokenType](shapes-1.md#tokentype) |  | Token type. |
| `Token` | string | length 0..4096; pattern `^\S+$` | Refresh token, encoded as a JWT token. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`RedirectException`](shapes-1.md#redirectexception), [`ResourceLimitExceededException`](shapes-1.md#resourcelimitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteGrant`

- Deletes the specified grant.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.DeleteGrant`
- CLI: `aws license-manager delete-grant`
- boto3: `delete_grant` (client `license-manager`)
- IAM actions: `license-manager:DeleteGrant`

Request (`DeleteGrantRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GrantArn` | string | yes | length 0..2048; pattern `^arn:aws[a-zA-Z-]*:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | Amazon Resource Name (ARN) of the grant. |
| `StatusReason` | string | no | length 0..400; pattern `^[\s\S]+$` | The Status reason for the delete request. |
| `Version` | string | yes |  | Current version of the grant. |

Response (`DeleteGrantResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GrantArn` | string | length 0..2048; pattern `^arn:aws[a-zA-Z-]*:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | Grant ARN. |
| `Status` | [GrantStatus](shapes-1.md#grantstatus) |  | Grant status. |
| `Version` | string |  | Grant version. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ResourceLimitExceededException`](shapes-1.md#resourcelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteLicense`

- Deletes the specified license.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.DeleteLicense`
- CLI: `aws license-manager delete-license`
- boto3: `delete_license` (client `license-manager`)
- IAM actions: `license-manager:DeleteLicense`

Request (`DeleteLicenseRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LicenseArn` | string | yes | length 0..2048; pattern `^arn:aws[a-zA-Z-]*:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | Amazon Resource Name (ARN) of the license. |
| `SourceVersion` | string | yes |  | Current version of the license. |

Response (`DeleteLicenseResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Status` | [LicenseDeletionStatus](shapes-1.md#licensedeletionstatus) |  | License status. |
| `DeletionDate` | string | length 0..50; pattern `^(-?(?:[1-9][0-9]*)?[0-9]{4})-(1[0-2]\|0[1-9])-(3[0-1]\|0[1-9]\|[1-2][0-9])T(2[0-3]\|[0-1][0-9]):([0-5][0-9]):([0-5][0-9])(\.[0-9]+)?(Z\|[+-](?:2[ 0-3]\|[0-1][0-9]):[0-5][0-9])+$` | Date when the license is deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`ConflictException`](shapes-1.md#conflictexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`RedirectException`](shapes-1.md#redirectexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteLicenseAssetGroup`

- Deletes a license asset group.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.DeleteLicenseAssetGroup`
- CLI: `aws license-manager delete-license-asset-group`
- boto3: `delete_license_asset_group` (client `license-manager`)
- IAM actions: `license-manager:DeleteLicenseAssetGroup`

Request (`DeleteLicenseAssetGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LicenseAssetGroupArn` | string | yes | length 0..2048; pattern `^arn:aws[a-zA-Z-]*:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | Amazon Resource Name (ARN) of the license asset group. |

Response (`DeleteLicenseAssetGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Status` | [LicenseAssetGroupStatus](shapes-1.md#licenseassetgroupstatus) |  | License asset group status. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteLicenseAssetRuleset`

- Deletes a license asset ruleset.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.DeleteLicenseAssetRuleset`
- CLI: `aws license-manager delete-license-asset-ruleset`
- boto3: `delete_license_asset_ruleset` (client `license-manager`)
- IAM actions: `license-manager:DeleteLicenseAssetRuleset`

Request (`DeleteLicenseAssetRulesetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LicenseAssetRulesetArn` | string | yes | length 0..2048; pattern `^arn:aws[a-zA-Z-]*:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | Amazon Resource Name (ARN) of the license asset ruleset. |

Response (`DeleteLicenseAssetRulesetResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteLicenseConfiguration`

- Deletes the specified license configuration.<br>You cannot delete a license configuration that is in use.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.DeleteLicenseConfiguration`
- CLI: `aws license-manager delete-license-configuration`
- boto3: `delete_license_configuration` (client `license-manager`)
- IAM actions: `license-manager:DeleteLicenseConfiguration`

Request (`DeleteLicenseConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LicenseConfigurationArn` | string | yes |  | ID of the license configuration. |

Response (`DeleteLicenseConfigurationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception)

### `DeleteLicenseManagerReportGenerator`

- Deletes the specified report generator.<br>This action deletes the report generator, which stops it from generating future reports. The action cannot be reversed. It has no effect on the previous reports from this generator.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.DeleteLicenseManagerReportGenerator`
- CLI: `aws license-manager delete-license-manager-report-generator`
- boto3: `delete_license_manager_report_generator` (client `license-manager`)
- IAM actions: `license-manager:DeleteLicenseManagerReportGenerator`

Request (`DeleteLicenseManagerReportGeneratorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LicenseManagerReportGeneratorArn` | string | yes |  | Amazon Resource Name (ARN) of the report generator to be deleted. |

Response (`DeleteLicenseManagerReportGeneratorResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ResourceLimitExceededException`](shapes-1.md#resourcelimitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteToken`

- Deletes the specified token. Must be called in the license home Region.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.DeleteToken`
- CLI: `aws license-manager delete-token`
- boto3: `delete_token` (client `license-manager`)
- IAM actions: `license-manager:DeleteToken`

Request (`DeleteTokenRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TokenId` | string | yes |  | Token ID. |

Response (`DeleteTokenResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`RedirectException`](shapes-1.md#redirectexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ValidationException`](shapes-1.md#validationexception)

### `ExtendLicenseConsumption`

- Extends the expiration date for license consumption.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.ExtendLicenseConsumption`
- CLI: `aws license-manager extend-license-consumption`
- boto3: `extend_license_consumption` (client `license-manager`)
- IAM actions: `license-manager:ExtendLicenseConsumption`

Request (`ExtendLicenseConsumptionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LicenseConsumptionToken` | string | yes |  | License consumption token. |
| `DryRun` | boolean | no | model default `false` | Checks whether you have the required permissions for the action, without actually making the request. Provides an error response if you do not have the required permissions. |

Response (`ExtendLicenseConsumptionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LicenseConsumptionToken` | string |  | License consumption token. |
| `Expiration` | string | length 0..50; pattern `^(-?(?:[1-9][0-9]*)?[0-9]{4})-(1[0-2]\|0[1-9])-(3[0-1]\|0[1-9]\|[1-2][0-9])T(2[0-3]\|[0-1][0-9]):([0-5][0-9]):([0-5][0-9])(\.[0-9]+)?(Z\|[+-](?:2[ 0-3]\|[0-1][0-9]):[0-5][0-9])+$` | Date and time at which the license consumption expires. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetAccessToken`

- Gets a temporary access token to use with AssumeRoleWithWebIdentity. Access tokens are valid for one hour.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.GetAccessToken`
- CLI: `aws license-manager get-access-token`
- boto3: `get_access_token` (client `license-manager`)
- IAM actions: `license-manager:GetAccessToken`

Request (`GetAccessTokenRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Token` | string | yes | length 0..4096; pattern `^\S+$` | Refresh token, encoded as a JWT token. |
| `TokenProperties` | list<string> | no | length 0..3 | Token properties to validate against those present in the JWT token. |

Response (`GetAccessTokenResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AccessToken` | string | length 0..4096; pattern `^\S+$` | Temporary access token. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetGrant`

- Gets detailed information about the specified grant.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.GetGrant`
- CLI: `aws license-manager get-grant`
- boto3: `get_grant` (client `license-manager`)
- IAM actions: `license-manager:GetGrant`

Request (`GetGrantRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GrantArn` | string | yes | length 0..2048; pattern `^arn:aws[a-zA-Z-]*:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | Amazon Resource Name (ARN) of the grant. |
| `Version` | string | no |  | Grant version. |

Response (`GetGrantResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Grant` | [Grant](shapes-1.md#grant) |  | Grant details. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ResourceLimitExceededException`](shapes-1.md#resourcelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetLicense`

- Gets detailed information about the specified license.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.GetLicense`
- CLI: `aws license-manager get-license`
- boto3: `get_license` (client `license-manager`)
- IAM actions: `license-manager:GetLicense`

Request (`GetLicenseRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LicenseArn` | string | yes | length 0..2048; pattern `^arn:aws[a-zA-Z-]*:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | Amazon Resource Name (ARN) of the license. |
| `Version` | string | no |  | License version. |

Response (`GetLicenseResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `License` | [License](shapes-1.md#license) |  | License details. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetLicenseAssetGroup`

- Gets a license asset group.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.GetLicenseAssetGroup`
- CLI: `aws license-manager get-license-asset-group`
- boto3: `get_license_asset_group` (client `license-manager`)
- IAM actions: `license-manager:GetLicenseAssetGroup`

Request (`GetLicenseAssetGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LicenseAssetGroupArn` | string | yes | length 0..2048; pattern `^arn:aws[a-zA-Z-]*:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | Amazon Resource Name (ARN) of the license asset group. |

Response (`GetLicenseAssetGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LicenseAssetGroup` | [LicenseAssetGroup](shapes-1.md#licenseassetgroup) |  | License asset group. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetLicenseAssetRuleset`

- Gets a license asset ruleset.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.GetLicenseAssetRuleset`
- CLI: `aws license-manager get-license-asset-ruleset`
- boto3: `get_license_asset_ruleset` (client `license-manager`)
- IAM actions: `license-manager:GetLicenseAssetRuleset`

Request (`GetLicenseAssetRulesetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LicenseAssetRulesetArn` | string | yes | length 0..2048; pattern `^arn:aws[a-zA-Z-]*:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | Amazon Resource Name (ARN) of the license asset ruleset. |

Response (`GetLicenseAssetRulesetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LicenseAssetRuleset` | [LicenseAssetRuleset](shapes-1.md#licenseassetruleset) |  | License asset ruleset. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetLicenseConfiguration`

- Gets detailed information about the specified license configuration.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.GetLicenseConfiguration`
- CLI: `aws license-manager get-license-configuration`
- boto3: `get_license_configuration` (client `license-manager`)
- IAM actions: `license-manager:GetLicenseConfiguration`

Request (`GetLicenseConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LicenseConfigurationArn` | string | yes |  | Amazon Resource Name (ARN) of the license configuration. |

Response (`GetLicenseConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LicenseConfigurationId` | string |  | Unique ID for the license configuration. |
| `LicenseConfigurationArn` | string |  | Amazon Resource Name (ARN) of the license configuration. |
| `Name` | string |  | Name of the license configuration. |
| `Description` | string |  | Description of the license configuration. |
| `LicenseCountingType` | [LicenseCountingType](shapes-1.md#licensecountingtype) |  | Dimension for which the licenses are counted. |
| `LicenseRules` | list<string> |  | License rules. |
| `LicenseCount` | long |  | Number of available licenses. |
| `LicenseCountHardLimit` | boolean |  | Sets the number of available licenses as a hard limit. |
| `ConsumedLicenses` | long |  | Number of licenses assigned to resources. |
| `Status` | string |  | License configuration status. |
| `OwnerAccountId` | string |  | Account ID of the owner of the license configuration. |
| `ConsumedLicenseSummaryList` | list<[ConsumedLicenseSummary](shapes-1.md#consumedlicensesummary)> |  | Summaries of the licenses consumed by resources. |
| `ManagedResourceSummaryList` | list<[ManagedResourceSummary](shapes-1.md#managedresourcesummary)> |  | Summaries of the managed resources. |
| `Tags` | list<[Tag](shapes-1.md#tag)> |  | Tags for the license configuration. |
| `ProductInformationList` | list<[ProductInformation](shapes-1.md#productinformation)> |  | Product information. |
| `AutomatedDiscoveryInformation` | [AutomatedDiscoveryInformation](shapes-1.md#automateddiscoveryinformation) |  | Automated discovery information. |
| `DisassociateWhenNotFound` | boolean |  | When true, disassociates a resource when software is uninstalled. |
| `LicenseExpiry` | long |  | License Expiry. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception)

### `GetLicenseConversionTask`

- Gets information about the specified license type conversion task.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.GetLicenseConversionTask`
- CLI: `aws license-manager get-license-conversion-task`
- boto3: `get_license_conversion_task` (client `license-manager`)
- IAM actions: `license-manager:GetLicenseConversionTask`

Request (`GetLicenseConversionTaskRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LicenseConversionTaskId` | string | yes | length 0..50; pattern `^lct-[a-zA-Z0-9]*$` | ID of the license type conversion task to retrieve information on. |

Response (`GetLicenseConversionTaskResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LicenseConversionTaskId` | string | length 0..50; pattern `^lct-[a-zA-Z0-9]*$` | ID of the license type conversion task. |
| `ResourceArn` | string |  | Amazon Resource Names (ARN) of the resources the license conversion task is associated with. |
| `SourceLicenseContext` | [LicenseConversionContext](shapes-1.md#licenseconversioncontext) |  | Information about the license type converted from. |
| `DestinationLicenseContext` | [LicenseConversionContext](shapes-1.md#licenseconversioncontext) |  | Information about the license type converted to. |
| `StatusMessage` | string |  | The status message for the conversion task. |
| `Status` | [LicenseConversionTaskStatus](shapes-1.md#licenseconversiontaskstatus) |  | Status of the license type conversion task. |
| `StartTime` | timestamp |  | Time at which the license type conversion task was started . |
| `LicenseConversionTime` | timestamp |  | Amount of time to complete the license type conversion. |
| `EndTime` | timestamp |  | Time at which the license type conversion task was completed. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception)

### `GetLicenseManagerReportGenerator`

- Gets information about the specified report generator.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.GetLicenseManagerReportGenerator`
- CLI: `aws license-manager get-license-manager-report-generator`
- boto3: `get_license_manager_report_generator` (client `license-manager`)
- IAM actions: `license-manager:GetLicenseManagerReportGenerator`

Request (`GetLicenseManagerReportGeneratorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LicenseManagerReportGeneratorArn` | string | yes |  | Amazon Resource Name (ARN) of the report generator. |

Response (`GetLicenseManagerReportGeneratorResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReportGenerator` | [ReportGenerator](shapes-1.md#reportgenerator) |  | A report generator that creates periodic reports about your license configurations. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ResourceLimitExceededException`](shapes-1.md#resourcelimitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetLicenseUsage`

- Gets detailed information about the usage of the specified license.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.GetLicenseUsage`
- CLI: `aws license-manager get-license-usage`
- boto3: `get_license_usage` (client `license-manager`)
- IAM actions: `license-manager:GetLicenseUsage`

Request (`GetLicenseUsageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LicenseArn` | string | yes | length 0..2048; pattern `^arn:aws[a-zA-Z-]*:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | Amazon Resource Name (ARN) of the license. |

Response (`GetLicenseUsageResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LicenseUsage` | [LicenseUsage](shapes-1.md#licenseusage) |  | License usage details. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetServiceSettings`

- Gets the License Manager settings for the current Region.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.GetServiceSettings`
- CLI: `aws license-manager get-service-settings`
- boto3: `get_service_settings` (client `license-manager`)
- IAM actions: `license-manager:GetServiceSettings`

Request (`GetServiceSettingsRequest`):

(no members)

Response (`GetServiceSettingsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `S3BucketArn` | string |  | Regional S3 bucket path for storing reports, license trail event data, discovery data, and so on. |
| `SnsTopicArn` | string |  | SNS topic configured to receive notifications from License Manager. |
| `OrganizationConfiguration` | [OrganizationConfiguration](shapes-1.md#organizationconfiguration) |  | Indicates whether Organizations is integrated with License Manager for cross-account discovery. |
| `EnableCrossAccountsDiscovery` | boolean |  | Indicates whether cross-account discovery is enabled. |
| `LicenseManagerResourceShareArn` | string |  | Amazon Resource Name (ARN) of the resource share. The License Manager management account provides member accounts with access to this share. |
| `CrossRegionDiscoveryHomeRegion` | string |  | Cross region discovery home region. |
| `CrossRegionDiscoverySourceRegions` | list<string> |  | Cross region discovery source regions. |
| `ServiceStatus` | [ServiceStatus](shapes-1.md#servicestatus) |  | Service status. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception)

### `ListAssetsForLicenseAssetGroup`

- Lists assets for a license asset group.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.ListAssetsForLicenseAssetGroup`
- CLI: `aws license-manager list-assets-for-license-asset-group`
- boto3: `list_assets_for_license_asset_group` (client `license-manager`)
- IAM actions: `license-manager:ListAssetsForLicenseAssetGroup`

Request (`ListAssetsForLicenseAssetGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LicenseAssetGroupArn` | string | yes |  | Amazon Resource Name (ARN) of the license asset group. |
| `AssetType` | string | yes |  | Asset type. The possible values are `Instance` \| `License` \| `LicenseConfiguration`. |
| `MaxResults` | integer | no |  | Maximum number of results to return in a single call. |
| `NextToken` | string | no |  | Token for the next set of results. |

Response (`ListAssetsForLicenseAssetGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Assets` | list<[Asset](shapes-1.md#asset)> |  | Assets. |
| `NextToken` | string |  | Token for the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAssociationsForLicenseConfiguration`

- Lists the resource associations for the specified license configuration.<br>Resource associations need not consume licenses from a license configuration. For example, an AMI or a stopped instance might not consume a license (depending on the license rules).
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.ListAssociationsForLicenseConfiguration`
- CLI: `aws license-manager list-associations-for-license-configuration`
- boto3: `list_associations_for_license_configuration` (client `license-manager`)
- IAM actions: `license-manager:ListAssociationsForLicenseConfiguration`

Request (`ListAssociationsForLicenseConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LicenseConfigurationArn` | string | yes |  | Amazon Resource Name (ARN) of a license configuration. |
| `MaxResults` | integer | no |  | Maximum number of results to return in a single call. |
| `NextToken` | string | no |  | Token for the next set of results. |

Response (`ListAssociationsForLicenseConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LicenseConfigurationAssociations` | list<[LicenseConfigurationAssociation](shapes-1.md#licenseconfigurationassociation)> |  | Information about the associations for the license configuration. |
| `NextToken` | string |  | Token for the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`FilterLimitExceededException`](shapes-1.md#filterlimitexceededexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception)

### `ListDistributedGrants`

- Lists the grants distributed for the specified license.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.ListDistributedGrants`
- CLI: `aws license-manager list-distributed-grants`
- boto3: `list_distributed_grants` (client `license-manager`)
- IAM actions: `license-manager:ListDistributedGrants`

Request (`ListDistributedGrantsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GrantArns` | list<string> | no |  | Amazon Resource Names (ARNs) of the grants. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | Filters to scope the results. The following filters are supported:<br>- `LicenseArn`<br>- `GrantStatus`<br>- `GranteePrincipalARN`<br>- `ProductSKU`<br>- `LicenseIssuerName` |
| `NextToken` | string | no |  | Token for the next set of results. |
| `MaxResults` | integer | no | range 1..100 | Maximum number of results to return in a single call. |

Response (`ListDistributedGrantsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Grants` | list<[Grant](shapes-1.md#grant)> |  | Distributed grant details. |
| `NextToken` | string |  | Token for the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ResourceLimitExceededException`](shapes-1.md#resourcelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListFailuresForLicenseConfigurationOperations`

- Lists the license configuration operations that failed.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.ListFailuresForLicenseConfigurationOperations`
- CLI: `aws license-manager list-failures-for-license-configuration-operations`
- boto3: `list_failures_for_license_configuration_operations` (client `license-manager`)
- IAM actions: `license-manager:ListFailuresForLicenseConfigurationOperations`

Request (`ListFailuresForLicenseConfigurationOperationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LicenseConfigurationArn` | string | yes |  | Amazon Resource Name of the license configuration. |
| `MaxResults` | integer | no |  | Maximum number of results to return in a single call. |
| `NextToken` | string | no |  | Token for the next set of results. |

Response (`ListFailuresForLicenseConfigurationOperationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LicenseOperationFailureList` | list<[LicenseOperationFailure](shapes-1.md#licenseoperationfailure)> |  | License configuration operations that failed. |
| `NextToken` | string |  | Token for the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception)

### `ListLicenseAssetGroups`

- Lists license asset groups.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.ListLicenseAssetGroups`
- CLI: `aws license-manager list-license-asset-groups`
- boto3: `list_license_asset_groups` (client `license-manager`)
- IAM actions: `license-manager:ListLicenseAssetGroups`

Request (`ListLicenseAssetGroupsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | Filters to scope the results. Following filters are supported<br>- `LicenseAssetRulesetArn` |
| `MaxResults` | integer | no |  | Maximum number of results to return in a single call. |
| `NextToken` | string | no |  | Token for the next set of results. |

Response (`ListLicenseAssetGroupsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LicenseAssetGroups` | list<[LicenseAssetGroup](shapes-1.md#licenseassetgroup)> |  | License asset groups. |
| `NextToken` | string |  | Token for the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListLicenseAssetRulesets`

- Lists license asset rulesets.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.ListLicenseAssetRulesets`
- CLI: `aws license-manager list-license-asset-rulesets`
- boto3: `list_license_asset_rulesets` (client `license-manager`)
- IAM actions: `license-manager:ListLicenseAssetRulesets`

Request (`ListLicenseAssetRulesetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | Filters to scope the results. Following filters are supported<br>- `Name` |
| `ShowAWSManagedLicenseAssetRulesets` | boolean | no | model default `false` | Specifies whether to show License Manager managed license asset rulesets. |
| `MaxResults` | integer | no |  | Maximum number of results to return in a single call. |
| `NextToken` | string | no |  | Token for the next set of results. |

Response (`ListLicenseAssetRulesetsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LicenseAssetRulesets` | list<[LicenseAssetRuleset](shapes-1.md#licenseassetruleset)> |  | License asset rulesets. |
| `NextToken` | string |  | Token for the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListLicenseConfigurations`

- Lists the license configurations for your account.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.ListLicenseConfigurations`
- CLI: `aws license-manager list-license-configurations`
- boto3: `list_license_configurations` (client `license-manager`)
- IAM actions: `license-manager:ListLicenseConfigurations`

Request (`ListLicenseConfigurationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LicenseConfigurationArns` | list<string> | no |  | Amazon Resource Names (ARN) of the license configurations. |
| `MaxResults` | integer | no |  | Maximum number of results to return in a single call. |
| `NextToken` | string | no |  | Token for the next set of results. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | Filters to scope the results. The following filters and logical operators are supported:<br>- `licenseCountingType` - The dimension for which licenses are counted. Possible values are `vCPU` \| `Instance` \| `Core` \| `Socket`.<br>- `enforceLicenseCount` - A Boolean value that indicates whether hard license enforcement is used.<br>- `usagelimitExceeded` - A Boolean value that indicates whether the available licenses have been exceeded. |

Response (`ListLicenseConfigurationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LicenseConfigurations` | list<[LicenseConfiguration](shapes-1.md#licenseconfiguration)> |  | Information about the license configurations. |
| `NextToken` | string |  | Token for the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`FilterLimitExceededException`](shapes-1.md#filterlimitexceededexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception)

### `ListLicenseConfigurationsForOrganization`

- Lists license configurations for an organization.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.ListLicenseConfigurationsForOrganization`
- CLI: `aws license-manager list-license-configurations-for-organization`
- boto3: `list_license_configurations_for_organization` (client `license-manager`)
- IAM actions: `license-manager:ListLicenseConfigurationsForOrganization`

Request (`ListLicenseConfigurationsForOrganizationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LicenseConfigurationArns` | list<string> | no |  | License configuration ARNs. |
| `MaxResults` | integer | no |  | Maximum number of results to return in a single call. |
| `NextToken` | string | no |  | Token for the next set of results. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | Filters to scope the results. |

Response (`ListLicenseConfigurationsForOrganizationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LicenseConfigurations` | list<[LicenseConfiguration](shapes-1.md#licenseconfiguration)> |  | License configurations. |
| `NextToken` | string |  | Token for the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`FilterLimitExceededException`](shapes-1.md#filterlimitexceededexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception)

### `ListLicenseConversionTasks`

- Lists the license type conversion tasks for your account.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.ListLicenseConversionTasks`
- CLI: `aws license-manager list-license-conversion-tasks`
- boto3: `list_license_conversion_tasks` (client `license-manager`)
- IAM actions: `license-manager:ListLicenseConversionTasks`

Request (`ListLicenseConversionTasksRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no |  | Token for the next set of results. |
| `MaxResults` | integer | no |  | Maximum number of results to return in a single call. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | Filters to scope the results. Valid filters are `ResourceArns` and `Status`. |

Response (`ListLicenseConversionTasksResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LicenseConversionTasks` | list<[LicenseConversionTask](shapes-1.md#licenseconversiontask)> |  | Information about the license configuration tasks for your account. |
| `NextToken` | string |  | Token for the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception)

### `ListLicenseManagerReportGenerators`

- Lists the report generators for your account.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.ListLicenseManagerReportGenerators`
- CLI: `aws license-manager list-license-manager-report-generators`
- boto3: `list_license_manager_report_generators` (client `license-manager`)
- IAM actions: `license-manager:ListLicenseManagerReportGenerators`

Request (`ListLicenseManagerReportGeneratorsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | Filters to scope the results. The following filters are supported:<br>- `LicenseConfigurationArn` |
| `NextToken` | string | no |  | Token for the next set of results. |
| `MaxResults` | integer | no | range 1..100 | Maximum number of results to return in a single call. |

Response (`ListLicenseManagerReportGeneratorsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReportGenerators` | list<[ReportGenerator](shapes-1.md#reportgenerator)> |  | A report generator that creates periodic reports about your license configurations. |
| `NextToken` | string |  | Token for the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ResourceLimitExceededException`](shapes-1.md#resourcelimitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListLicenseSpecificationsForResource`

- Describes the license configurations for the specified resource.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.ListLicenseSpecificationsForResource`
- CLI: `aws license-manager list-license-specifications-for-resource`
- boto3: `list_license_specifications_for_resource` (client `license-manager`)
- IAM actions: `license-manager:ListLicenseSpecificationsForResource`

Request (`ListLicenseSpecificationsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes |  | Amazon Resource Name (ARN) of a resource that has an associated license configuration. |
| `MaxResults` | integer | no |  | Maximum number of results to return in a single call. |
| `NextToken` | string | no |  | Token for the next set of results. |

Response (`ListLicenseSpecificationsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LicenseSpecifications` | list<[LicenseSpecification](shapes-1.md#licensespecification)> |  | License configurations associated with a resource. |
| `NextToken` | string |  | Token for the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception)

### `ListLicenseVersions`

- Lists all versions of the specified license.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.ListLicenseVersions`
- CLI: `aws license-manager list-license-versions`
- boto3: `list_license_versions` (client `license-manager`)
- IAM actions: `license-manager:ListLicenseVersions`

Request (`ListLicenseVersionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LicenseArn` | string | yes | length 0..2048; pattern `^arn:aws[a-zA-Z-]*:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | Amazon Resource Name (ARN) of the license. |
| `NextToken` | string | no |  | Token for the next set of results. |
| `MaxResults` | integer | no | range 1..100 | Maximum number of results to return in a single call. |

Response (`ListLicenseVersionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Licenses` | list<[License](shapes-1.md#license)> |  | License details. |
| `NextToken` | string |  | Token for the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception)

### `ListLicenses`

- Lists the licenses for your account.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.ListLicenses`
- CLI: `aws license-manager list-licenses`
- boto3: `list_licenses` (client `license-manager`)
- IAM actions: `license-manager:ListLicenses`

Request (`ListLicensesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LicenseArns` | list<string> | no |  | Amazon Resource Names (ARNs) of the licenses. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | Filters to scope the results. The following filters are supported:<br>- `Beneficiary`<br>- `ProductSKU`<br>- `Fingerprint`<br>- `Status` |
| `NextToken` | string | no |  | Token for the next set of results. |
| `MaxResults` | integer | no | range 1..100 | Maximum number of results to return in a single call. |

Response (`ListLicensesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Licenses` | list<[License](shapes-1.md#license)> |  | License details. |
| `NextToken` | string |  | Token for the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListReceivedGrants`

- Lists grants that are received. Received grants are grants created while specifying the recipient as this Amazon Web Services account, your organization, or an organizational unit (OU) to which this member account belongs.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.ListReceivedGrants`
- CLI: `aws license-manager list-received-grants`
- boto3: `list_received_grants` (client `license-manager`)
- IAM actions: `license-manager:ListReceivedGrants`

Request (`ListReceivedGrantsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GrantArns` | list<string> | no |  | Amazon Resource Names (ARNs) of the grants. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | Filters to scope the results. The following filters are supported:<br>- `ProductSKU`<br>- `LicenseIssuerName`<br>- `LicenseArn`<br>- `GrantStatus`<br>- `GranterAccountId` |
| `NextToken` | string | no |  | Token for the next set of results. |
| `MaxResults` | integer | no | range 1..100 | Maximum number of results to return in a single call. |

Response (`ListReceivedGrantsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Grants` | list<[Grant](shapes-1.md#grant)> |  | Received grant details. |
| `NextToken` | string |  | Token for the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ResourceLimitExceededException`](shapes-1.md#resourcelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListReceivedGrantsForOrganization`

- Lists the grants received for all accounts in the organization.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.ListReceivedGrantsForOrganization`
- CLI: `aws license-manager list-received-grants-for-organization`
- boto3: `list_received_grants_for_organization` (client `license-manager`)
- IAM actions: `license-manager:ListReceivedGrantsForOrganization`

Request (`ListReceivedGrantsForOrganizationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LicenseArn` | string | yes | length 0..2048; pattern `^arn:aws[a-zA-Z-]*:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | The Amazon Resource Name (ARN) of the received license. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | Filters to scope the results. The following filters are supported:<br>- `ParentArn`<br>- `GranteePrincipalArn` |
| `NextToken` | string | no |  | Token for the next set of results. |
| `MaxResults` | integer | no | range 1..100 | Maximum number of results to return in a single call. |

Response (`ListReceivedGrantsForOrganizationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Grants` | list<[Grant](shapes-1.md#grant)> |  | Lists the grants the organization has received. |
| `NextToken` | string |  | Token for the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ResourceLimitExceededException`](shapes-1.md#resourcelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListReceivedLicenses`

- Lists received licenses.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.ListReceivedLicenses`
- CLI: `aws license-manager list-received-licenses`
- boto3: `list_received_licenses` (client `license-manager`)
- IAM actions: `license-manager:ListReceivedLicenses`

Request (`ListReceivedLicensesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LicenseArns` | list<string> | no |  | Amazon Resource Names (ARNs) of the licenses. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | Filters to scope the results. The following filters are supported:<br>- `ProductSKU`<br>- `Status`<br>- `Fingerprint`<br>- `IssuerName`<br>- `Beneficiary` |
| `NextToken` | string | no |  | Token for the next set of results. |
| `MaxResults` | integer | no | range 1..100 | Maximum number of results to return in a single call. |

Response (`ListReceivedLicensesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Licenses` | list<[GrantedLicense](shapes-1.md#grantedlicense)> |  | Received license details. |
| `NextToken` | string |  | Token for the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ResourceLimitExceededException`](shapes-1.md#resourcelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListReceivedLicensesForOrganization`

- Lists the licenses received for all accounts in the organization.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.ListReceivedLicensesForOrganization`
- CLI: `aws license-manager list-received-licenses-for-organization`
- boto3: `list_received_licenses_for_organization` (client `license-manager`)
- IAM actions: `license-manager:ListReceivedLicensesForOrganization`

Request (`ListReceivedLicensesForOrganizationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | Filters to scope the results. The following filters are supported:<br>- `Beneficiary`<br>- `ProductSKU` |
| `NextToken` | string | no |  | Token for the next set of results. |
| `MaxResults` | integer | no | range 1..100 | Maximum number of results to return in a single call. |

Response (`ListReceivedLicensesForOrganizationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Licenses` | list<[GrantedLicense](shapes-1.md#grantedlicense)> |  | Lists the licenses the organization has received. |
| `NextToken` | string |  | Token for the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ResourceLimitExceededException`](shapes-1.md#resourcelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListResourceInventory`

- Lists resources managed using Systems Manager inventory.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.ListResourceInventory`
- CLI: `aws license-manager list-resource-inventory`
- boto3: `list_resource_inventory` (client `license-manager`)
- IAM actions: `license-manager:ListResourceInventory`

Request (`ListResourceInventoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no |  | Maximum number of results to return in a single call. |
| `NextToken` | string | no |  | Token for the next set of results. |
| `Filters` | list<[InventoryFilter](shapes-1.md#inventoryfilter)> | no |  | Filters to scope the results. The following filters and logical operators are supported:<br>- `account_id` - The ID of the Amazon Web Services account that owns the resource. Logical operators are `EQUALS` \| `NOT_EQUALS`.<br>- `application_name` - The name of the application. Logical operators are `EQUALS` \| `BEGINS_WITH`.<br>- `license_included` - The type of license included. Logical operators are `EQUALS` \| `NOT_EQUALS`. Possible values are `sql-server-enterprise` \| `sql-server-standard` \| `sql-server-web` \| `windows-server-datacenter`.<br>- `platform` - The platform of the resource. Logical operators are `EQUALS` \| `BEGINS_WITH`.<br>- `resource_id` - The ID of the resource. Logical operators are `EQUALS` \| `NOT_EQUALS`.<br>- `tag:<key>` - The key/value combination of a tag assigned to the resource. Logical operators are `EQUALS` (single account) or `EQUALS` \| `NOT_EQUALS` (cross account). |

Response (`ListResourceInventoryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceInventoryList` | list<[ResourceInventory](shapes-1.md#resourceinventory)> |  | Information about the resources. |
| `NextToken` | string |  | Token for the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`FailedDependencyException`](shapes-1.md#faileddependencyexception), [`FilterLimitExceededException`](shapes-1.md#filterlimitexceededexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception)

### `ListTagsForResource`

- Lists the tags for the specified resource. For more information about tagging support in License Manager, see the [TagResource](https://docs.aws.amazon.com/license-manager/latest/APIReference/API_TagResource.html) operation.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.ListTagsForResource`
- CLI: `aws license-manager list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `license-manager`)
- IAM actions: `license-manager:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes |  | Amazon Resource Name (ARN) of the resource. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> |  | Information about the tags. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTokens`

- Lists your tokens.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.ListTokens`
- CLI: `aws license-manager list-tokens`
- boto3: `list_tokens` (client `license-manager`)
- IAM actions: `license-manager:ListTokens`

Request (`ListTokensRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TokenIds` | list<string> | no |  | Token IDs. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | Filters to scope the results. The following filter is supported:<br>- `LicenseArns` |
| `NextToken` | string | no |  | Token for the next set of results. |
| `MaxResults` | integer | no | range 1..100 | Maximum number of results to return in a single call. |

Response (`ListTokensResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tokens` | list<[TokenData](shapes-1.md#tokendata)> |  | Received token details. |
| `NextToken` | string |  | Token for the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListUsageForLicenseConfiguration`

- Lists all license usage records for a license configuration, displaying license consumption details by resource at a selected point in time. Use this action to audit the current license consumption for any license inventory and configuration.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.ListUsageForLicenseConfiguration`
- CLI: `aws license-manager list-usage-for-license-configuration`
- boto3: `list_usage_for_license_configuration` (client `license-manager`)
- IAM actions: `license-manager:ListUsageForLicenseConfiguration`

Request (`ListUsageForLicenseConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LicenseConfigurationArn` | string | yes |  | Amazon Resource Name (ARN) of the license configuration. |
| `MaxResults` | integer | no |  | Maximum number of results to return in a single call. |
| `NextToken` | string | no |  | Token for the next set of results. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no |  | Filters to scope the results. The following filters and logical operators are supported:<br>- `resourceArn` - The ARN of the license configuration resource.<br>- `resourceType` - The resource type (`EC2_INSTANCE` \| `EC2_HOST` \| `EC2_AMI` \| `SYSTEMS_MANAGER_MANAGED_INSTANCE`).<br>- `resourceAccount` - The ID of the account that owns the resource. |

Response (`ListUsageForLicenseConfigurationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LicenseConfigurationUsageList` | list<[LicenseConfigurationUsage](shapes-1.md#licenseconfigurationusage)> |  | Information about the license configurations. |
| `NextToken` | string |  | Token for the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`FilterLimitExceededException`](shapes-1.md#filterlimitexceededexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception)

### `RejectGrant`

- Rejects the specified grant.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.RejectGrant`
- CLI: `aws license-manager reject-grant`
- boto3: `reject_grant` (client `license-manager`)
- IAM actions: `license-manager:RejectGrant`

Request (`RejectGrantRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GrantArn` | string | yes | length 0..2048; pattern `^arn:aws[a-zA-Z-]*:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | Amazon Resource Name (ARN) of the grant. |

Response (`RejectGrantResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GrantArn` | string | length 0..2048; pattern `^arn:aws[a-zA-Z-]*:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | Grant ARN. |
| `Status` | [GrantStatus](shapes-1.md#grantstatus) |  | Grant status. |
| `Version` | string |  | Grant version. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ResourceLimitExceededException`](shapes-1.md#resourcelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Adds the specified tags to the specified resource. The following resources support tagging in License Manager:<br>- Licenses<br>- Grants<br>- License configurations<br>- Report generators
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.TagResource`
- CLI: `aws license-manager tag-resource`
- boto3: `tag_resource` (client `license-manager`)
- IAM actions: `license-manager:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes |  | Amazon Resource Name (ARN) of the resource. The following examples provide an example ARN for each supported resource in License Manager:<br>- Licenses - `arn:aws:license-manager::111122223333:license:l-EXAMPLE2da7646d6861033667f20e895`<br>- Grants - `arn:aws:license-manager::111122223333:grant:g-EXAMPLE7b19f4a0ab73679b0beb52707`<br>- License configurations - `arn:aws:license-manager:us-east-1:111122223333:license-configuration:lic-EXAMPLE6a788d4c8acd4264ff0ecf2ed2d`<br>- Report generators - `arn:aws:license-manager:us-east-1:111122223333:report-generator:r-EXAMPLE825b4a4f8fe5a3e0c88824e5fc6` |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes |  | One or more tags. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes the specified tags from the specified resource.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.UntagResource`
- CLI: `aws license-manager untag-resource`
- boto3: `untag_resource` (client `license-manager`)
- IAM actions: `license-manager:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes |  | Amazon Resource Name (ARN) of the resource. |
| `TagKeys` | list<string> | yes |  | Keys identifying the tags to remove. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/license-manager/service/2018-08-01/license-manager-2018-08-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_license-manager.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/license-manager/2018-08-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/license-manager/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
