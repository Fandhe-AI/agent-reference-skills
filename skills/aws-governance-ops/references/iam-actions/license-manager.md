---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_license-manager.html
---

# AWS License Manager IAM actions, resources and condition keys (`license-manager`)

## Signature / Usage

Use `license-manager:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `license-manager` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/license-manager/latest/userguide/identity-access-management.html (lines 93-113 of its Markdown twin https://docs.aws.amazon.com/license-manager/latest/userguide/identity-access-management.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{ 
    "Version":"2012-10-17",
    "Statement": [ 
        { 
        "Sid": "VisualEditor0", 
        "Effect": "Allow",
        "Action": [
            "license-manager:CreateLicense", 
            "license-manager:ListLicenses", 
            "license-manager:CreateLicenseVersion", 
            "license-manager:ListLicenseVersions", 
            "license-manager:GetLicense", 
            "license-manager:DeleteLicense", 
            "license-manager:CheckoutLicense", 
            "license-manager:CheckInLicense", 
            "kms:GetPublicKey"
        ], 
        "Resource": "*"
        } 
    ] 
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `license-manager:AcceptGrant` | Grants permission to accept a grant | Write | grant\* | `aws:ResourceTag/${TagKey}` |
| `license-manager:CheckInLicense` | Grants permission to check in license entitlements back to pool | Write | not listed | not listed |
| `license-manager:CheckoutBorrowLicense` | Grants permission to check out license entitlements for borrow use case | Write | license\* | `aws:ResourceTag/${TagKey}` |
| `license-manager:CheckoutLicense` | Grants permission to check out license entitlements | Write | not listed | not listed |
| `license-manager:CreateGrant` | Grants permission to create a new grant for license | Write | license\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `license-manager:CreateGrantVersion` | Grants permission to create new version of grant | Write | grant\* | `aws:ResourceTag/${TagKey}` |
| `license-manager:CreateLicense` | Grants permission to create a new license | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `license-manager:CreateLicenseAssetGroup` | Grants permission to create a license asset group | Write | license-asset-ruleset\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `license-manager:CreateLicenseAssetRuleset` | Grants permission to create a license asset ruleset | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `license-manager:CreateLicenseConfiguration` | Grants permission to create a new license configuration | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `license-manager:CreateLicenseConversionTaskForResource` | Grants permission to create a license conversion task for a resource | Write | not listed | not listed |
| `license-manager:CreateLicenseManagerReportGenerator` | Grants permission to create a report generator for supported license manager resources | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `license-manager:CreateLicenseVersion` | Grants permission to create new version of license | Write | license\* | `aws:ResourceTag/${TagKey}` |
| `license-manager:CreateToken` | Grants permission to create a new token for license | Write | license\* | `aws:ResourceTag/${TagKey}` |
| `license-manager:DeleteGrant` | Grants permission to delete a grant | Write | grant\* | `aws:ResourceTag/${TagKey}` |
| `license-manager:DeleteLicense` | Grants permission to delete a license | Write | license\* | `aws:ResourceTag/${TagKey}` |
| `license-manager:DeleteLicenseAssetGroup` | Grants permission to delete a license asset group | Write | license-asset-group\* | `aws:ResourceTag/${TagKey}` |
| `license-manager:DeleteLicenseAssetRuleset` | Grants permission to delete a license asset ruleset | Write | license-asset-ruleset\* | `aws:ResourceTag/${TagKey}` |
| `license-manager:DeleteLicenseConfiguration` | Grants permission to permanently delete a license configuration | Write | license-configuration\* | `aws:ResourceTag/${TagKey}`, `license-manager:ResourceTag/${TagKey}` |
| `license-manager:DeleteLicenseManagerReportGenerator` | Grants permission to delete a report generator | Write | report-generator\* | `aws:ResourceTag/${TagKey}`, `license-manager:ResourceTag/${TagKey}` |
| `license-manager:DeleteToken` | Grants permission to delete token | Write | not listed | not listed |
| `license-manager:ExtendLicenseConsumption` | Grants permission to extend consumption period of already checkout license entitlements | Write | not listed | not listed |
| `license-manager:GetAccessToken` | Grants permission to get access token | Read | not listed | not listed |
| `license-manager:GetGrant` | Grants permission to get a grant | Read | grant\* | `aws:ResourceTag/${TagKey}` |
| `license-manager:GetLicense` | Grants permission to get a license | Read | license\* | `aws:ResourceTag/${TagKey}` |
| `license-manager:GetLicenseAssetGroup` | Grants permission to get a license asset group | Read | license-asset-group\* | `aws:ResourceTag/${TagKey}` |
| `license-manager:GetLicenseAssetRuleset` | Grants permission to get a license asset ruleset | Read | license-asset-ruleset\* | `aws:ResourceTag/${TagKey}` |
| `license-manager:GetLicenseConfiguration` | Grants permission to get a license configuration | Read | license-configuration\* | `aws:ResourceTag/${TagKey}`, `license-manager:ResourceTag/${TagKey}` |
| `license-manager:GetLicenseConversionTask` | Grants permission to retrieve a license conversion task | Read | not listed | not listed |
| `license-manager:GetLicenseManagerReportGenerator` | Grants permission to get a report generator | Read | report-generator\* | `aws:ResourceTag/${TagKey}`, `license-manager:ResourceTag/${TagKey}` |
| `license-manager:GetLicenseUsage` | Grants permission to get a license usage | Read | license\* | `aws:ResourceTag/${TagKey}` |
| `license-manager:GetServiceSettings` | Grants permission to get service settings | List | not listed | not listed |
| `license-manager:ListAssetsForLicenseAssetGroup` | Grants permission to list assets for a license asset group | List | license-asset-group\* | `aws:ResourceTag/${TagKey}` |
| `license-manager:ListAssociationsForLicenseConfiguration` | Grants permission to list associations for a selected license configuration | List | license-configuration\* | `aws:ResourceTag/${TagKey}`, `license-manager:ResourceTag/${TagKey}` |
| `license-manager:ListDistributedGrants` | Grants permission to list distributed grants | List | not listed | not listed |
| `license-manager:ListFailuresForLicenseConfigurationOperations` | Grants permission to list the license configuration operations that failed | List | license-configuration\* | `aws:ResourceTag/${TagKey}`, `license-manager:ResourceTag/${TagKey}` |
| `license-manager:ListLicenseAssetGroups` | Grants permission to list license asset groups | List | license-asset-group | `aws:ResourceTag/${TagKey}` |
| `license-manager:ListLicenseAssetRulesets` | Grants permission to list license asset rulesets | List | license-asset-ruleset | `aws:ResourceTag/${TagKey}` |
| `license-manager:ListLicenseConfigurations` | Grants permission to list license configurations | List | not listed | not listed |
| `license-manager:ListLicenseConfigurationsForOrganization` | Grants permission to list license configurations for organization | List | not listed | not listed |
| `license-manager:ListLicenseConversionTasks` | Grants permission to list license conversion tasks | List | not listed | not listed |
| `license-manager:ListLicenseManagerReportGenerators` | Grants permission to list report generators | List | license-configuration | `aws:ResourceTag/${TagKey}`, `license-manager:ResourceTag/${TagKey}` |
| `license-manager:ListLicenseSpecificationsForResource` | Grants permission to list license specifications associated with a selected resource | List | not listed | not listed |
| `license-manager:ListLicenseVersions` | Grants permission to list license versions | List | license\* | `aws:ResourceTag/${TagKey}` |
| `license-manager:ListLicenses` | Grants permission to list licenses | Read | not listed | not listed |
| `license-manager:ListReceivedGrants` | Grants permission to list received grants | List | not listed | not listed |
| `license-manager:ListReceivedGrantsForOrganization` | Grants permission to list received grants for organization | List | not listed | not listed |
| `license-manager:ListReceivedLicenses` | Grants permission to list received licenses | List | not listed | not listed |
| `license-manager:ListReceivedLicensesForOrganization` | Grants permission to list received licenses for organization | List | not listed | not listed |
| `license-manager:ListResourceInventory` | Grants permission to list resource inventory | List | not listed | not listed |
| `license-manager:ListTagsForResource` | Grants permission to list tags for a selected resource | Read | grant, license, license-asset-group, license-asset-ruleset, license-configuration, report-generator | `aws:ResourceTag/${TagKey}`, `license-manager:ResourceTag/${TagKey}` |
| `license-manager:ListTokens` | Grants permission to list tokens | List | not listed | not listed |
| `license-manager:ListUsageForLicenseConfiguration` | Grants permission to list usage records for selected license configuration | List | license-configuration\* | `aws:ResourceTag/${TagKey}`, `license-manager:ResourceTag/${TagKey}` |
| `license-manager:RejectGrant` | Grants permission to reject a grant | Write | grant\* | `aws:ResourceTag/${TagKey}` |
| `license-manager:TagResource` | Grants permission to tag a selected resource | Tagging, Write | grant, license, license-asset-group, license-asset-ruleset, license-configuration, report-generator | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `license-manager:ResourceTag/${TagKey}` |
| `license-manager:UntagResource` | Grants permission to untag a selected resource | Tagging, Write | grant, license, license-asset-group, license-asset-ruleset, license-configuration, report-generator | `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `license-manager:ResourceTag/${TagKey}` |
| `license-manager:UpdateLicenseAssetGroup` | Grants permission to update a license asset group | Write | license-asset-group\*, license-asset-ruleset\* | `aws:ResourceTag/${TagKey}` |
| `license-manager:UpdateLicenseAssetRuleset` | Grants permission to update a license asset ruleset | Write | license-asset-ruleset\* | `aws:ResourceTag/${TagKey}` |
| `license-manager:UpdateLicenseConfiguration` | Grants permission to update an existing license configuration | Write | license-configuration\* | `aws:ResourceTag/${TagKey}`, `license-manager:ResourceTag/${TagKey}` |
| `license-manager:UpdateLicenseManagerReportGenerator` | Grants permission to update a report generator for supported license manager resources | Write | report-generator\* | `aws:ResourceTag/${TagKey}`, `license-manager:ResourceTag/${TagKey}` |
| `license-manager:UpdateLicenseSpecificationsForResource` | Grants permission to updates license specifications for a selected resource | Write | license-configuration\* | `aws:ResourceTag/${TagKey}`, `license-manager:ResourceTag/${TagKey}` |
| `license-manager:UpdateServiceSettings` | Grants permission to updates service settings | Permissions management, Write | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `grant` | `arn:${Partition}:license-manager::${Account}:grant:${GrantId}` | `aws:ResourceTag/${TagKey}` |
| `license` | `arn:${Partition}:license-manager::${Account}:license:${LicenseId}` | `aws:ResourceTag/${TagKey}` |
| `license-asset-group` | `arn:${Partition}:license-manager:${Region}:${Account}:license-asset-group:${LicenseAssetGroupId}` | `aws:ResourceTag/${TagKey}` |
| `license-asset-ruleset` | `arn:${Partition}:license-manager:${Region}:${Account}:license-asset-ruleset:${LicenseAssetRulesetId}` | `aws:ResourceTag/${TagKey}` |
| `license-configuration` | `arn:${Partition}:license-manager:${Region}:${Account}:license-configuration:${LicenseConfigurationId}` | `aws:ResourceTag/${TagKey}`, `license-manager:ResourceTag/${TagKey}` |
| `report-generator` | `arn:${Partition}:license-manager:${Region}:${Account}:report-generator:${ReportGeneratorId}` | `aws:ResourceTag/${TagKey}`, `license-manager:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by tag keys that are passed in the request | ArrayOfString |
| `license-manager:ResourceTag/${TagKey}` | Filters access by the tag key-value pairs attached to the resource | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AcceptGrant` | not listed | `license-manager:AcceptGrant` |
| `CheckInLicense` | not listed | `license-manager:CheckInLicense` |
| `CheckoutBorrowLicense` | not listed | `license-manager:CheckoutBorrowLicense` |
| `CheckoutLicense` | not listed | `license-manager:CheckoutLicense` |
| `CreateGrant` | not listed | `license-manager:CreateGrant`, `license-manager:TagResource` |
| `CreateGrantVersion` | not listed | `license-manager:CreateGrantVersion` |
| `CreateLicense` | not listed | `license-manager:CreateLicense`, `license-manager:TagResource` |
| `CreateLicenseAssetGroup` | not listed | `license-manager:CreateLicenseAssetGroup`, `license-manager:TagResource` |
| `CreateLicenseAssetRuleset` | not listed | `license-manager:CreateLicenseAssetRuleset`, `license-manager:TagResource` |
| `CreateLicenseConfiguration` | not listed | `license-manager:CreateLicenseConfiguration`, `license-manager:TagResource` |
| `CreateLicenseConversionTaskForResource` | not listed | `license-manager:CreateLicenseConversionTaskForResource` |
| `CreateLicenseManagerReportGenerator` | not listed | `license-manager:CreateLicenseManagerReportGenerator`, `license-manager:TagResource` |
| `CreateLicenseVersion` | not listed | `license-manager:CreateLicenseVersion` |
| `CreateToken` | not listed | `license-manager:CreateToken` |
| `DeleteGrant` | not listed | `license-manager:DeleteGrant` |
| `DeleteLicense` | not listed | `license-manager:DeleteLicense` |
| `DeleteLicenseAssetGroup` | not listed | `license-manager:DeleteLicenseAssetGroup` |
| `DeleteLicenseAssetRuleset` | not listed | `license-manager:DeleteLicenseAssetRuleset` |
| `DeleteLicenseConfiguration` | not listed | `license-manager:DeleteLicenseConfiguration` |
| `DeleteLicenseManagerReportGenerator` | not listed | `license-manager:DeleteLicenseManagerReportGenerator` |
| `DeleteToken` | not listed | `license-manager:DeleteToken` |
| `ExtendLicenseConsumption` | not listed | `license-manager:ExtendLicenseConsumption` |
| `GetAccessToken` | not listed | `license-manager:GetAccessToken` |
| `GetGrant` | not listed | `license-manager:GetGrant` |
| `GetLicense` | not listed | `license-manager:GetLicense` |
| `GetLicenseAssetGroup` | not listed | `license-manager:GetLicenseAssetGroup` |
| `GetLicenseAssetRuleset` | not listed | `license-manager:GetLicenseAssetRuleset` |
| `GetLicenseConfiguration` | not listed | `license-manager:GetLicenseConfiguration` |
| `GetLicenseConversionTask` | not listed | `license-manager:GetLicenseConversionTask` |
| `GetLicenseManagerReportGenerator` | not listed | `license-manager:GetLicenseManagerReportGenerator` |
| `GetLicenseUsage` | not listed | `license-manager:GetLicenseUsage` |
| `GetServiceSettings` | not listed | `license-manager:GetServiceSettings` |
| `ListAssetsForLicenseAssetGroup` | not listed | `license-manager:ListAssetsForLicenseAssetGroup` |
| `ListAssociationsForLicenseConfiguration` | not listed | `license-manager:ListAssociationsForLicenseConfiguration` |
| `ListDistributedGrants` | not listed | `license-manager:ListDistributedGrants` |
| `ListFailuresForLicenseConfigurationOperations` | not listed | `license-manager:ListFailuresForLicenseConfigurationOperations` |
| `ListLicenseAssetGroups` | not listed | `license-manager:ListLicenseAssetGroups` |
| `ListLicenseAssetRulesets` | not listed | `license-manager:ListLicenseAssetRulesets` |
| `ListLicenseConfigurations` | not listed | `license-manager:ListLicenseConfigurations` |
| `ListLicenseConfigurationsForOrganization` | not listed | `license-manager:ListLicenseConfigurationsForOrganization` |
| `ListLicenseConversionTasks` | not listed | `license-manager:ListLicenseConversionTasks` |
| `ListLicenseManagerReportGenerators` | not listed | `license-manager:ListLicenseManagerReportGenerators` |
| `ListLicenseSpecificationsForResource` | not listed | `license-manager:ListLicenseSpecificationsForResource` |
| `ListLicenseVersions` | not listed | `license-manager:ListLicenseVersions` |
| `ListLicenses` | not listed | `license-manager:ListLicenses` |
| `ListReceivedGrants` | not listed | `license-manager:ListReceivedGrants` |
| `ListReceivedGrantsForOrganization` | not listed | `license-manager:ListReceivedGrantsForOrganization` |
| `ListReceivedLicenses` | not listed | `license-manager:ListReceivedLicenses` |
| `ListReceivedLicensesForOrganization` | not listed | `license-manager:ListReceivedLicensesForOrganization` |
| `ListResourceInventory` | not listed | `license-manager:ListResourceInventory` |
| `ListTagsForResource` | not listed | `license-manager:ListTagsForResource` |
| `ListTokens` | not listed | `license-manager:ListTokens` |
| `ListUsageForLicenseConfiguration` | not listed | `license-manager:ListUsageForLicenseConfiguration` |
| `RejectGrant` | not listed | `license-manager:RejectGrant` |
| `TagResource` | not listed | `license-manager:TagResource` |
| `UntagResource` | not listed | `license-manager:UntagResource` |
| `UpdateLicenseAssetGroup` | not listed | `license-manager:UpdateLicenseAssetGroup` |
| `UpdateLicenseAssetRuleset` | not listed | `license-manager:UpdateLicenseAssetRuleset` |
| `UpdateLicenseConfiguration` | not listed | `license-manager:UpdateLicenseConfiguration` |
| `UpdateLicenseManagerReportGenerator` | not listed | `license-manager:UpdateLicenseManagerReportGenerator` |
| `UpdateLicenseSpecificationsForResource` | not listed | `license-manager:UpdateLicenseSpecificationsForResource` |
| `UpdateServiceSettings` | not listed | `license-manager:UpdateServiceSettings` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_license-manager.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/license-manager/latest/userguide/identity-access-management.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/license-manager/latest/userguide/identity-access-management.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
