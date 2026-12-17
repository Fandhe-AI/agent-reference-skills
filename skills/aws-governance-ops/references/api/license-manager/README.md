# AWS License Manager API (license-manager)

| Name | Description | Path |
|---|---|---|
| `AcceptGrant` | Accepts the specified grant. | [operations-1.md](operations-1.md#acceptgrant) |
| `CheckInLicense` | Checks in the specified license. | [operations-1.md](operations-1.md#checkinlicense) |
| `CheckoutBorrowLicense` | Checks out the specified license for offline use. | [operations-1.md](operations-1.md#checkoutborrowlicense) |
| `CheckoutLicense` | Checks out the specified license. | [operations-1.md](operations-1.md#checkoutlicense) |
| `CreateGrant` | Creates a grant for the specified license. | [operations-1.md](operations-1.md#creategrant) |
| `CreateGrantVersion` | Creates a new version of the specified grant. | [operations-1.md](operations-1.md#creategrantversion) |
| `CreateLicense` | Creates a license. | [operations-1.md](operations-1.md#createlicense) |
| `CreateLicenseAssetGroup` | Creates a license asset group. | [operations-1.md](operations-1.md#createlicenseassetgroup) |
| `CreateLicenseAssetRuleset` | Creates a license asset ruleset. | [operations-1.md](operations-1.md#createlicenseassetruleset) |
| `CreateLicenseConfiguration` | Creates a license configuration. | [operations-1.md](operations-1.md#createlicenseconfiguration) |
| `CreateLicenseConversionTaskForResource` | Creates a new license conversion task. | [operations-1.md](operations-1.md#createlicenseconversiontaskforresource) |
| `CreateLicenseManagerReportGenerator` | Creates a report generator. | [operations-1.md](operations-1.md#createlicensemanagerreportgenerator) |
| `CreateLicenseVersion` | Creates a new version of the specified license. | [operations-1.md](operations-1.md#createlicenseversion) |
| `CreateToken` | Creates a long-lived token. | [operations-1.md](operations-1.md#createtoken) |
| `DeleteGrant` | Deletes the specified grant. | [operations-1.md](operations-1.md#deletegrant) |
| `DeleteLicense` | Deletes the specified license. | [operations-1.md](operations-1.md#deletelicense) |
| `DeleteLicenseAssetGroup` | Deletes a license asset group. | [operations-1.md](operations-1.md#deletelicenseassetgroup) |
| `DeleteLicenseAssetRuleset` | Deletes a license asset ruleset. | [operations-1.md](operations-1.md#deletelicenseassetruleset) |
| `DeleteLicenseConfiguration` | Deletes the specified license configuration. | [operations-1.md](operations-1.md#deletelicenseconfiguration) |
| `DeleteLicenseManagerReportGenerator` | Deletes the specified report generator. | [operations-1.md](operations-1.md#deletelicensemanagerreportgenerator) |
| `DeleteToken` | Deletes the specified token. | [operations-1.md](operations-1.md#deletetoken) |
| `ExtendLicenseConsumption` | Extends the expiration date for license consumption. | [operations-1.md](operations-1.md#extendlicenseconsumption) |
| `GetAccessToken` | Gets a temporary access token to use with AssumeRoleWithWebIdentity. | [operations-1.md](operations-1.md#getaccesstoken) |
| `GetGrant` | Gets detailed information about the specified grant. | [operations-1.md](operations-1.md#getgrant) |
| `GetLicense` | Gets detailed information about the specified license. | [operations-1.md](operations-1.md#getlicense) |
| `GetLicenseAssetGroup` | Gets a license asset group. | [operations-1.md](operations-1.md#getlicenseassetgroup) |
| `GetLicenseAssetRuleset` | Gets a license asset ruleset. | [operations-1.md](operations-1.md#getlicenseassetruleset) |
| `GetLicenseConfiguration` | Gets detailed information about the specified license configuration. | [operations-1.md](operations-1.md#getlicenseconfiguration) |
| `GetLicenseConversionTask` | Gets information about the specified license type conversion task. | [operations-1.md](operations-1.md#getlicenseconversiontask) |
| `GetLicenseManagerReportGenerator` | Gets information about the specified report generator. | [operations-1.md](operations-1.md#getlicensemanagerreportgenerator) |
| `GetLicenseUsage` | Gets detailed information about the usage of the specified license. | [operations-1.md](operations-1.md#getlicenseusage) |
| `GetServiceSettings` | Gets the License Manager settings for the current Region. | [operations-1.md](operations-1.md#getservicesettings) |
| `ListAssetsForLicenseAssetGroup` | Lists assets for a license asset group. | [operations-1.md](operations-1.md#listassetsforlicenseassetgroup) |
| `ListAssociationsForLicenseConfiguration` | Lists the resource associations for the specified license configuration. | [operations-1.md](operations-1.md#listassociationsforlicenseconfiguration) |
| `ListDistributedGrants` | Lists the grants distributed for the specified license. | [operations-1.md](operations-1.md#listdistributedgrants) |
| `ListFailuresForLicenseConfigurationOperations` | Lists the license configuration operations that failed. | [operations-1.md](operations-1.md#listfailuresforlicenseconfigurationoperations) |
| `ListLicenseAssetGroups` | Lists license asset groups. | [operations-1.md](operations-1.md#listlicenseassetgroups) |
| `ListLicenseAssetRulesets` | Lists license asset rulesets. | [operations-1.md](operations-1.md#listlicenseassetrulesets) |
| `ListLicenseConfigurations` | Lists the license configurations for your account. | [operations-1.md](operations-1.md#listlicenseconfigurations) |
| `ListLicenseConfigurationsForOrganization` | Lists license configurations for an organization. | [operations-1.md](operations-1.md#listlicenseconfigurationsfororganization) |
| `ListLicenseConversionTasks` | Lists the license type conversion tasks for your account. | [operations-1.md](operations-1.md#listlicenseconversiontasks) |
| `ListLicenseManagerReportGenerators` | Lists the report generators for your account. | [operations-1.md](operations-1.md#listlicensemanagerreportgenerators) |
| `ListLicenseSpecificationsForResource` | Describes the license configurations for the specified resource. | [operations-1.md](operations-1.md#listlicensespecificationsforresource) |
| `ListLicenseVersions` | Lists all versions of the specified license. | [operations-1.md](operations-1.md#listlicenseversions) |
| `ListLicenses` | Lists the licenses for your account. | [operations-1.md](operations-1.md#listlicenses) |
| `ListReceivedGrants` | Lists grants that are received. | [operations-1.md](operations-1.md#listreceivedgrants) |
| `ListReceivedGrantsForOrganization` | Lists the grants received for all accounts in the organization. | [operations-1.md](operations-1.md#listreceivedgrantsfororganization) |
| `ListReceivedLicenses` | Lists received licenses. | [operations-1.md](operations-1.md#listreceivedlicenses) |
| `ListReceivedLicensesForOrganization` | Lists the licenses received for all accounts in the organization. | [operations-1.md](operations-1.md#listreceivedlicensesfororganization) |
| `ListResourceInventory` | Lists resources managed using Systems Manager inventory. | [operations-1.md](operations-1.md#listresourceinventory) |
| `ListTagsForResource` | Lists the tags for the specified resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `ListTokens` | Lists your tokens. | [operations-1.md](operations-1.md#listtokens) |
| `ListUsageForLicenseConfiguration` | Lists all license usage records for a license configuration, displaying license consumption details by resource at a ... | [operations-1.md](operations-1.md#listusageforlicenseconfiguration) |
| `RejectGrant` | Rejects the specified grant. | [operations-1.md](operations-1.md#rejectgrant) |
| `TagResource` | Adds the specified tags to the specified resource. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Removes the specified tags from the specified resource. | [operations-1.md](operations-1.md#untagresource) |
| `UpdateLicenseAssetGroup` | Updates a license asset group. | [operations-2.md](operations-2.md#updatelicenseassetgroup) |
| `UpdateLicenseAssetRuleset` | Updates a license asset ruleset. | [operations-2.md](operations-2.md#updatelicenseassetruleset) |
| `UpdateLicenseConfiguration` | Modifies the attributes of an existing license configuration. | [operations-2.md](operations-2.md#updatelicenseconfiguration) |
| `UpdateLicenseManagerReportGenerator` | Updates a report generator. | [operations-2.md](operations-2.md#updatelicensemanagerreportgenerator) |
| `UpdateLicenseSpecificationsForResource` | Adds or removes the specified license configurations for the specified Amazon Web Services resource. | [operations-2.md](operations-2.md#updatelicensespecificationsforresource) |
| `UpdateServiceSettings` | Updates License Manager settings for the current Region. | [operations-2.md](operations-2.md#updateservicesettings) |
| Data types | Structures, unions, enums and errors referenced by the operations of `license-manager`. | [shapes-1.md](shapes-1.md) |
