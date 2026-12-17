---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/license-manager/service/2018-08-01/license-manager-2018-08-01.json
---

# AWS License Manager operations (license-manager) (part 2/2)

## Signature / Usage

Operations of `license-manager` (sdkId `License Manager`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `UpdateLicenseAssetGroup`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AWSLicenseManager.UpdateLicenseAssetGroup
```

## Options / Props

### `UpdateLicenseAssetGroup`

- Updates a license asset group.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.UpdateLicenseAssetGroup`
- CLI: `aws license-manager update-license-asset-group`
- boto3: `update_license_asset_group` (client `license-manager`)
- IAM actions: `license-manager:UpdateLicenseAssetGroup`

Request (`UpdateLicenseAssetGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 0..128 | License asset group name. |
| `Description` | string | no | length 0..1024 | License asset group description. |
| `LicenseAssetGroupConfigurations` | list<[LicenseAssetGroupConfiguration](shapes-1.md#licenseassetgroupconfiguration)> | no |  | License asset group configurations. |
| `AssociatedLicenseAssetRulesetARNs` | list<string> | yes |  | ARNs of associated license asset rulesets. |
| `Properties` | list<[LicenseAssetGroupProperty](shapes-1.md#licenseassetgroupproperty)> | no |  | License asset group properties. |
| `LicenseAssetGroupArn` | string | yes | length 0..2048; pattern `^arn:aws[a-zA-Z-]*:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | Amazon Resource Name (ARN) of the license asset group. |
| `Status` | [LicenseAssetGroupStatus](shapes-1.md#licenseassetgroupstatus) | no |  | License asset group status. The possible values are `ACTIVE` \| `DISABLED`. |
| `ClientToken` | string | yes |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`UpdateLicenseAssetGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LicenseAssetGroupArn` | string |  | Amazon Resource Name (ARN) of the license asset group. |
| `Status` | string |  | License asset group status. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateLicenseAssetRuleset`

- Updates a license asset ruleset.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.UpdateLicenseAssetRuleset`
- CLI: `aws license-manager update-license-asset-ruleset`
- boto3: `update_license_asset_ruleset` (client `license-manager`)
- IAM actions: `license-manager:UpdateLicenseAssetRuleset`

Request (`UpdateLicenseAssetRulesetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 0..128 | License asset ruleset name. |
| `Description` | string | no | length 0..1024 | License asset ruleset description. |
| `Rules` | list<[LicenseAssetRule](shapes-1.md#licenseassetrule)> | yes |  | License asset rules. |
| `LicenseAssetRulesetArn` | string | yes | length 0..2048; pattern `^arn:aws[a-zA-Z-]*:[A-Za-z0-9][A-Za-z0-9_/.-]{0,62}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9_/.-]{0,63}:[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,1023}$` | Amazon Resource Name (ARN) of the license asset ruleset. |
| `ClientToken` | string | yes |  | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`UpdateLicenseAssetRulesetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LicenseAssetRulesetArn` | string |  | Amazon Resource Name (ARN) of the license asset ruleset. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateLicenseConfiguration`

- Modifies the attributes of an existing license configuration.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.UpdateLicenseConfiguration`
- CLI: `aws license-manager update-license-configuration`
- boto3: `update_license_configuration` (client `license-manager`)
- IAM actions: `license-manager:UpdateLicenseConfiguration`

Request (`UpdateLicenseConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LicenseConfigurationArn` | string | yes |  | Amazon Resource Name (ARN) of the license configuration. |
| `LicenseConfigurationStatus` | [LicenseConfigurationStatus](shapes-1.md#licenseconfigurationstatus) | no |  | New status of the license configuration. |
| `LicenseRules` | list<string> | no |  | New license rule. The only rule that you can add after you create a license configuration is licenseAffinityToHost. |
| `LicenseCount` | long | no |  | New number of licenses managed by the license configuration. |
| `LicenseCountHardLimit` | boolean | no |  | New hard limit of the number of available licenses. |
| `Name` | string | no |  | New name of the license configuration. |
| `Description` | string | no |  | New description of the license configuration. |
| `ProductInformationList` | list<[ProductInformation](shapes-1.md#productinformation)> | no |  | New product information. |
| `DisassociateWhenNotFound` | boolean | no |  | When true, disassociates a resource when software is uninstalled. |
| `LicenseExpiry` | long | no |  | License configuration expiry time. |

Response (`UpdateLicenseConfigurationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`ConflictException`](shapes-1.md#conflictexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ResourceLimitExceededException`](shapes-1.md#resourcelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception)

### `UpdateLicenseManagerReportGenerator`

- Updates a report generator.<br>After you make changes to a report generator, it starts generating new reports within 60 minutes of being updated.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.UpdateLicenseManagerReportGenerator`
- CLI: `aws license-manager update-license-manager-report-generator`
- boto3: `update_license_manager_report_generator` (client `license-manager`)
- IAM actions: `license-manager:UpdateLicenseManagerReportGenerator`

Request (`UpdateLicenseManagerReportGeneratorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LicenseManagerReportGeneratorArn` | string | yes |  | Amazon Resource Name (ARN) of the report generator to update. |
| `ReportGeneratorName` | string | yes | length 1..100 | Name of the report generator. |
| `Type` | list<[ReportType](shapes-1.md#reporttype)> | yes |  | Type of reports to generate. The following report types are supported:<br>- License configuration report - Reports the number and details of consumed licenses for a license configuration.<br>- Resource report - Reports the tracked licenses and resource consumption for a license configuration. |
| `ReportContext` | [ReportContext](shapes-1.md#reportcontext) | yes |  | The report context. |
| `ReportFrequency` | [ReportFrequency](shapes-1.md#reportfrequency) | yes |  | Frequency by which reports are generated. |
| `ClientToken` | string | yes | length 1..36 | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `Description` | string | no |  | Description of the report generator. |

Response (`UpdateLicenseManagerReportGeneratorResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ResourceLimitExceededException`](shapes-1.md#resourcelimitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateLicenseSpecificationsForResource`

- Adds or removes the specified license configurations for the specified Amazon Web Services resource.<br>You can update the license specifications of AMIs, instances, and hosts. You cannot update the license specifications for launch templates and CloudFormation templates, as they send license configurations to the operation that creates the resource.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.UpdateLicenseSpecificationsForResource`
- CLI: `aws license-manager update-license-specifications-for-resource`
- boto3: `update_license_specifications_for_resource` (client `license-manager`)
- IAM actions: `license-manager:UpdateLicenseSpecificationsForResource`

Request (`UpdateLicenseSpecificationsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes |  | Amazon Resource Name (ARN) of the Amazon Web Services resource. |
| `AddLicenseSpecifications` | list<[LicenseSpecification](shapes-1.md#licensespecification)> | no |  | ARNs of the license configurations to add. |
| `RemoveLicenseSpecifications` | list<[LicenseSpecification](shapes-1.md#licensespecification)> | no |  | ARNs of the license configurations to remove. |

Response (`UpdateLicenseSpecificationsForResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`ConflictException`](shapes-1.md#conflictexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`InvalidResourceStateException`](shapes-1.md#invalidresourcestateexception), [`LicenseUsageException`](shapes-1.md#licenseusageexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception)

### `UpdateServiceSettings`

- Updates License Manager settings for the current Region.
- HTTP: `POST /` with `X-Amz-Target: AWSLicenseManager.UpdateServiceSettings`
- CLI: `aws license-manager update-service-settings`
- boto3: `update_service_settings` (client `license-manager`)
- IAM actions: `license-manager:UpdateServiceSettings`

Request (`UpdateServiceSettingsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3BucketArn` | string | no |  | Amazon Resource Name (ARN) of the Amazon S3 bucket where the License Manager information is stored. |
| `SnsTopicArn` | string | no |  | Amazon Resource Name (ARN) of the Amazon SNS topic used for License Manager alerts. |
| `OrganizationConfiguration` | [OrganizationConfiguration](shapes-1.md#organizationconfiguration) | no |  | Enables integration with Organizations for cross-account discovery. |
| `EnableCrossAccountsDiscovery` | boolean | no |  | Activates cross-account discovery. |
| `EnabledDiscoverySourceRegions` | list<string> | no |  | Cross region discovery enabled source regions. |

Response (`UpdateServiceSettingsResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AuthorizationException`](shapes-1.md#authorizationexception), [`ConflictException`](shapes-1.md#conflictexception), [`InvalidParameterValueException`](shapes-1.md#invalidparametervalueexception), [`RateLimitExceededException`](shapes-1.md#ratelimitexceededexception), [`ServerInternalException`](shapes-1.md#serverinternalexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/license-manager/service/2018-08-01/license-manager-2018-08-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_license-manager.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/license-manager/2018-08-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/license-manager/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
