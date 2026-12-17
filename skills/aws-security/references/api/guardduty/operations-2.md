---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/guardduty/service/2017-11-28/guardduty-2017-11-28.json
---

# Amazon GuardDuty operations (guardduty) (part 2/2)

## Signature / Usage

Operations of `guardduty` (sdkId `GuardDuty`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `GetTrustedEntitySet`, built from the `smithy.api#http` trait; no values or body.

```http
GET /detector/{DetectorId}/trustedentityset/{TrustedEntitySetId} HTTP/1.1
```

## Options / Props

### `GetTrustedEntitySet`

- Retrieves the trusted entity set associated with the specified `trustedEntitySetId`.
- HTTP: `GET /detector/{DetectorId}/trustedentityset/{TrustedEntitySetId}` (success 200)
- CLI: `aws guardduty get-trusted-entity-set`
- boto3: `get_trusted_entity_set` (client `guardduty`)
- IAM actions: `guardduty:GetTrustedEntitySet`

Request (`GetTrustedEntitySetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the GuardDuty detector associated with this trusted entity set. |
| `TrustedEntitySetId` | string | uri | yes |  | The unique ID that helps GuardDuty identify the trusted entity set. |

Response (`GetTrustedEntitySetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 1..300 | The name of the threat entity set associated with the specified `trustedEntitySetId`. |
| `Format` | [TrustedEntitySetFormat](shapes-4.md#trustedentitysetformat) | body | length 1..300 | The format of the file that contains the trusted entity set. |
| `Location` | string | body | length 1..300 | The URI of the file that contains the trusted entity set. |
| `ExpectedBucketOwner` | string | body | length 12..12; pattern `^[0-9]+$` | The Amazon Web Services account ID that owns the Amazon S3 bucket specified in the location parameter. |
| `Status` | [TrustedEntitySetStatus](shapes-4.md#trustedentitysetstatus) | body | length 1..300 | The status of the associated trusted entity set. |
| `Tags` | map<string, string> | body | length 1..200 | The tags associated with trusted entity set resource. |
| `CreatedAt` | timestamp | body |  | The timestamp when the associated trusted entity set was created. |
| `UpdatedAt` | timestamp | body |  | The timestamp when the associated trusted entity set was updated. |
| `ErrorDetails` | string | body |  | The error details when the status is shown as `ERROR`. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `GetUsageStatistics`

- Lists Amazon GuardDuty usage statistics over the last 30 days for the specified detector ID. For newly enabled detectors or data sources, the cost returned will include only the usage so far under 30 days. This may differ from the cost metrics in the console, which project usage over 30 days to provide a monthly cost estimate. For more information, see [Understanding How Usage Costs are Calculated](https://docs.aws.amazon.com/guardduty/latest/ug/monitoring_costs.html#usage-calculations).
- HTTP: `POST /detector/{DetectorId}/usage/statistics` (success 200)
- CLI: `aws guardduty get-usage-statistics`
- boto3: `get_usage_statistics` (client `guardduty`)
- IAM actions: `guardduty:GetUsageStatistics`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`GetUsageStatisticsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The ID of the detector that specifies the GuardDuty service whose usage statistics you want to retrieve.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `UsageStatisticType` | [UsageStatisticType](shapes-4.md#usagestatistictype) | body | yes |  | The type of usage statistics to retrieve. |
| `UsageCriteria` | [UsageCriteria](shapes-4.md#usagecriteria) | body | yes |  | Represents the criteria used for querying usage. |
| `Unit` | string | body | no |  | The currency unit you would like to view your usage statistics in. Current valid values are USD. |
| `MaxResults` | integer | body | no | range 1..50 | The maximum number of results to return in the response. |
| `NextToken` | string | body | no |  | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request to a list action. For subsequent calls, use the NextToken value returned from the previous request to continue listing results after the first page. |

Response (`GetUsageStatisticsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `UsageStatistics` | [UsageStatistics](shapes-4.md#usagestatistics) | body |  | The usage statistics object. If a UsageStatisticType was provided, the objects representing other types will be null. |
| `NextToken` | string | body |  | The pagination parameter to be used on the next list operation to retrieve more items. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `InviteMembers`

- Invites Amazon Web Services accounts to become members of an organization administered by the Amazon Web Services account that invokes this API. If you are using Amazon Web Services Organizations to manage your GuardDuty environment, this step is not needed. For more information, see [Managing accounts with organizations](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_organizations.html).<br>To invite Amazon Web Services accounts, the first step is to ensure that GuardDuty has been enabled in the potential member accounts. You can now invoke this API to add accounts by invitation. The invited accounts can either accept or decline the invitation from their GuardDuty accounts. Each invited Amazon Web Services account can choose to accept the invitation from only one Amazon Web Services account. For more information, see [Managing GuardDuty accounts by invitation](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_invitations.html).<br>After the invite has been accepted and you choose to disassociate a member account (by using [DisassociateMembers](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_DisassociateMembers.html)) from your account, the details of the member account obtained by invoking [CreateMembers](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_CreateMembers.html), including the associated email addresses, will be retained. This is done so that you can invoke InviteMembers without the need to invoke [CreateMembers](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_CreateMembers.html) again. To remove the details associated with a member account, you must also invoke [DeleteMembers](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_DeleteMembers.html).<br>If you disassociate a member account that was added by invitation, the member account details obtained from this API, including the associated email addresses, will be retained. This is done so that the delegated administrator can invoke the [InviteMembers](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_InviteMembers.html) API without the need to invoke the CreateMembers API again. To remove the details associated with a member account, the delegated administrator must invoke the [DeleteMembers](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_DeleteMembers.html) API.<br>When the member accounts added through Organizations are later disassociated, you (administrator) can't invite them by calling the InviteMembers API. You can create an association with these member accounts again only by calling the CreateMembers API.
- HTTP: `POST /detector/{DetectorId}/member/invite` (success 200)
- CLI: `aws guardduty invite-members`
- boto3: `invite_members` (client `guardduty`)
- IAM actions: `guardduty:InviteMembers`

Request (`InviteMembersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the detector of the GuardDuty account with which you want to invite members.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `AccountIds` | list<string> | body | yes | length 1..50 | A list of account IDs of the accounts that you want to invite to GuardDuty as members. |
| `DisableEmailNotification` | boolean | body | no |  | A Boolean value that specifies whether you want to disable email notification to the accounts that you are inviting to GuardDuty as members. |
| `Message` | string | body | no |  | The invitation message that you want to send to the accounts that you're inviting to GuardDuty as members. |

Response (`InviteMembersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `UnprocessedAccounts` | list<[UnprocessedAccount](shapes-4.md#unprocessedaccount)> | body | length 0..50 | A list of objects that contain the unprocessed account and a result string that explains why it was unprocessed. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `ListCoverage`

- Lists coverage details for your GuardDuty account. If you're a GuardDuty administrator, you can retrieve all resources associated with the active member accounts in your organization.<br>Make sure the accounts have Runtime Monitoring enabled and GuardDuty agent running on their resources.
- HTTP: `POST /detector/{DetectorId}/coverage` (success 200)
- CLI: `aws guardduty list-coverage`
- boto3: `list_coverage` (client `guardduty`)
- IAM actions: `guardduty:ListCoverage`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Resources`, pageSize `MaxResults`

Request (`ListCoverageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the detector whose coverage details you want to retrieve.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `NextToken` | string | body | no |  | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request to a list action. For subsequent calls, use the NextToken value returned from the previous request to continue listing results after the first page. |
| `MaxResults` | integer | body | no | range 1..50 | The maximum number of results to return in the response. |
| `FilterCriteria` | [CoverageFilterCriteria](shapes-1.md#coveragefiltercriteria) | body | no |  | Represents the criteria used to filter the coverage details. |
| `SortCriteria` | [CoverageSortCriteria](shapes-2.md#coveragesortcriteria) | body | no |  | Represents the criteria used to sort the coverage details. |

Response (`ListCoverageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Resources` | list<[CoverageResource](shapes-3.md#coverageresource)> | body |  | A list of resources and their attributes providing cluster details. |
| `NextToken` | string | body |  | The pagination parameter to be used on the next list operation to retrieve more items. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `ListCustomDetectionRuleAssociations`

- Returns all custom detection rule associations for your account. You can filter by rule ID and mode.
- HTTP: `GET /custom-detection-rule/association` (success 200)
- CLI: `aws guardduty list-custom-detection-rule-associations`
- boto3: `list_custom_detection_rule_associations` (client `guardduty`)
- IAM actions: `guardduty:ListCustomDetectionRuleAssociations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `RuleAssociations`, pageSize `MaxResults`
- Read-only

Request (`ListCustomDetectionRuleAssociationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single page. Minimum value of 1, maximum value of 100. |
| `NextToken` | string | query `nextToken` | no |  | A pagination token from a previous response. Use this token to retrieve the next page of results. |
| `RuleId` | string | query `ruleId` | no | length 1..100; pattern `^[a-z0-9]+(-[a-z0-9]+)*$` | The unique identifier for the custom detection rule to filter associations by. |
| `Mode` | [AssociationMode](shapes-1.md#associationmode) | query `mode` | no |  | The rule execution mode to filter associations by. |

Response (`ListCustomDetectionRuleAssociationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RuleAssociations` | list<[AssociationSummary](shapes-1.md#associationsummary)> | body |  | A list of custom detection rule association summaries. |
| `NextToken` | string | body |  | A pagination token to retrieve the next page of results. If this field is empty, there are no additional results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `ListCustomDetectionRuleOrgConfigurations`

- Returns all organization-level configurations for custom detection rules. You can filter the results by status.
- HTTP: `GET /custom-detection-rule/org-configuration` (success 200)
- CLI: `aws guardduty list-custom-detection-rule-org-configurations`
- boto3: `list_custom_detection_rule_org_configurations` (client `guardduty`)
- IAM actions: `guardduty:ListCustomDetectionRuleOrgConfigurations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Configurations`, pageSize `MaxResults`
- Read-only

Request (`ListCustomDetectionRuleOrgConfigurationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single page. Minimum value of 1, maximum value of 100. |
| `NextToken` | string | query `nextToken` | no |  | A pagination token from a previous response. Use this token to retrieve the next page of results. |
| `Status` | [DetectionRuleConfigurationStatus](shapes-1.md#detectionruleconfigurationstatus) | query `status` | no |  | The configuration status to filter by. |

Response (`ListCustomDetectionRuleOrgConfigurationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Configurations` | list<[DetectionRuleOrgConfigurationSummary](shapes-1.md#detectionruleorgconfigurationsummary)> | body |  | A list of organization configurations for custom detection rules. |
| `NextToken` | string | body |  | A pagination token to retrieve the next page of results. If this field is empty, there are no additional results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `ListCustomDetectionRules`

- Returns all available custom detection rules in GuardDuty. You can filter the results by data source, severity, tactic, technique, and service.
- HTTP: `POST /custom-detection-rule/rule` (success 200)
- CLI: `aws guardduty list-custom-detection-rules`
- boto3: `list_custom_detection_rules` (client `guardduty`)
- IAM actions: `guardduty:ListCustomDetectionRules`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Rules`, pageSize `MaxResults`
- Read-only

Request (`ListCustomDetectionRulesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of results to return in a single page. Minimum value of 1, maximum value of 100. |
| `NextToken` | string | body | no |  | A pagination token from a previous response. Use this token to retrieve the next page of results. |
| `Filters` | list<[DetectionRuleFilter](shapes-1.md#detectionrulefilter)> | body | no | length 0..100 | A list of filter criteria to apply when listing custom detection rules. |

Response (`ListCustomDetectionRulesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Rules` | list<[RuleSummary](shapes-3.md#rulesummary)> | body |  | A list of custom detection rule summaries. |
| `NextToken` | string | body |  | A pagination token to retrieve the next page of results. If this field is empty, there are no additional results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `ListDetectors`

- Lists detectorIds of all the existing Amazon GuardDuty detector resources.
- HTTP: `GET /detector` (success 200)
- CLI: `aws guardduty list-detectors`
- boto3: `list_detectors` (client `guardduty`)
- IAM actions: `guardduty:ListDetectors`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `DetectorIds`, pageSize `MaxResults`

Request (`ListDetectorsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..50 | You can use this parameter to indicate the maximum number of items that you want in the response. The default value is 50. The maximum value is 50. |
| `NextToken` | string | query `nextToken` | no |  | You can use this parameter when paginating results. Set the value of this parameter to null on your first call to the list action. For subsequent calls to the action, fill nextToken in the request with the value of NextToken from the previous response to continue listing data. |

Response (`ListDetectorsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DetectorIds` | list<string> | body | length 0..50 | A list of detector IDs. |
| `NextToken` | string | body |  | The pagination parameter to be used on the next list operation to retrieve more items. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `ListFilters`

- Returns a paginated list of the current filters.
- HTTP: `GET /detector/{DetectorId}/filter` (success 200)
- CLI: `aws guardduty list-filters`
- boto3: `list_filters` (client `guardduty`)
- IAM actions: `guardduty:ListFilters`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `FilterNames`, pageSize `MaxResults`

Request (`ListFiltersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the detector that is associated with the filter.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `MaxResults` | integer | query `maxResults` | no | range 1..50 | You can use this parameter to indicate the maximum number of items that you want in the response. The default value is 50. The maximum value is 50. |
| `NextToken` | string | query `nextToken` | no |  | You can use this parameter when paginating results. Set the value of this parameter to null on your first call to the list action. For subsequent calls to the action, fill nextToken in the request with the value of NextToken from the previous response to continue listing data. |

Response (`ListFiltersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FilterNames` | list<string> | body | length 0..50 | A list of filter names. |
| `NextToken` | string | body |  | The pagination parameter to be used on the next list operation to retrieve more items. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `ListFindings`

- Lists GuardDuty findings for the specified detector ID.<br>There might be regional differences because some flags might not be available in all the Regions where GuardDuty is currently supported. For more information, see [Regions and endpoints](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_regions.html).
- HTTP: `POST /detector/{DetectorId}/findings` (success 200)
- CLI: `aws guardduty list-findings`
- boto3: `list_findings` (client `guardduty`)
- IAM actions: `guardduty:ListFindings`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `FindingIds`, pageSize `MaxResults`

Request (`ListFindingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The ID of the detector that specifies the GuardDuty service whose findings you want to list.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `FindingCriteria` | [FindingCriteria](shapes-1.md#findingcriteria) | body | no |  | Represents the criteria used for querying findings. Valid values include:<br>- JSON field name<br>- accountId<br>- region<br>- confidence<br>- id<br>- resource.accessKeyDetails.accessKeyId<br>- resource.accessKeyDetails.principalId<br>- resource.accessKeyDetails.userName<br>- resource.accessKeyDetails.userType<br>- resource.instanceDetails.iamInstanceProfile.id<br>- resource.instanceDetails.imageId<br>- resource.instanceDetails.instanceId<br>- resource.instanceDetails.networkInterfaces.ipv6Addresses<br>- resource.instanceDetails.networkInterfaces.privateIpAddresses.privateIpAddress<br>- resource.instanceDetails.networkInterfaces.publicDnsName<br>- resource.instanceDetails.networkInterfaces.publicIp<br>- resource.instanceDetails.networkInterfaces.securityGroups.groupId<br>- resource.instanceDetails.networkInterfaces.securityGroups.groupName<br>- resource.instanceDetails.networkInterfaces.subnetId<br>- resource.instanceDetails.networkInterfaces.vpcId<br>- resource.instanceDetails.tags.key<br>- resource.instanceDetails.tags.value<br>- resource.resourceType<br>- service.action.actionType<br>- service.action.awsApiCallAction.api<br>- service.action.awsApiCallAction.callerType<br>- service.action.awsApiCallAction.remoteIpDetails.city.cityName<br>- service.action.awsApiCallAction.remoteIpDetails.country.countryName<br>- service.action.awsApiCallAction.remoteIpDetails.ipAddressV4<br>- service.action.awsApiCallAction.remoteIpDetails.organization.asn<br>- service.action.awsApiCallAction.remoteIpDetails.organization.asnOrg<br>- service.action.awsApiCallAction.serviceName<br>- service.action.dnsRequestAction.domain<br>- service.action.dnsRequestAction.domainWithSuffix<br>- service.action.networkConnectionAction.blocked<br>- service.action.networkConnectionAction.connectionDirection<br>- service.action.networkConnectionAction.localPortDetails.port<br>- service.action.networkConnectionAction.protocol<br>- service.action.networkConnectionAction.remoteIpDetails.country.countryName<br>- service.action.networkConnectionAction.remoteIpDetails.ipAddressV4<br>- service.action.networkConnectionAction.remoteIpDetails.organization.asn<br>- service.action.networkConnectionAction.remoteIpDetails.organization.asnOrg<br>- service.action.networkConnectionAction.remotePortDetails.port<br>- service.additionalInfo.threatListName<br>- service.archived<br>When this attribute is set to 'true', only archived findings are listed. When it's set to 'false', only unarchived findings are listed. When this attribute is not set, all existing findings are listed.<br>- service.ebsVolumeScanDetails.scanId<br>- service.resourceRole<br>- severity<br>- type<br>- updatedAt<br>Type: Timestamp in Unix Epoch millisecond format: 1486685375000 |
| `SortCriteria` | [SortCriteria](shapes-4.md#sortcriteria) | body | no |  | Represents the criteria used for sorting findings. |
| `MaxResults` | integer | body | no | range 1..50 | You can use this parameter to indicate the maximum number of items you want in the response. The default value is 50. The maximum value is 50. |
| `NextToken` | string | body | no |  | You can use this parameter when paginating results. Set the value of this parameter to null on your first call to the list action. For subsequent calls to the action, fill nextToken in the request with the value of NextToken from the previous response to continue listing data. |

Response (`ListFindingsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FindingIds` | list<string> | body | length 0..50 | The IDs of the findings that you're listing. |
| `NextToken` | string | body |  | The pagination parameter to be used on the next list operation to retrieve more items. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `ListIPSets`

- Lists the IPSets of the GuardDuty service specified by the detector ID. If you use this operation from a member account, the IPSets returned are the IPSets from the associated administrator account.
- HTTP: `GET /detector/{DetectorId}/ipset` (success 200)
- CLI: `aws guardduty list-ip-sets`
- boto3: `list_ip_sets` (client `guardduty`)
- IAM actions: `guardduty:ListIPSets`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `IpSetIds`, pageSize `MaxResults`

Request (`ListIPSetsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the detector that is associated with IPSet.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `MaxResults` | integer | query `maxResults` | no | range 1..50 | You can use this parameter to indicate the maximum number of items you want in the response. The default value is 50. The maximum value is 50. |
| `NextToken` | string | query `nextToken` | no |  | You can use this parameter when paginating results. Set the value of this parameter to null on your first call to the list action. For subsequent calls to the action, fill nextToken in the request with the value of NextToken from the previous response to continue listing data. |

Response (`ListIPSetsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IpSetIds` | list<string> | body | length 0..50 | The IDs of the IPSet resources. |
| `NextToken` | string | body |  | The pagination parameter to be used on the next list operation to retrieve more items. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `ListInvestigationRecords`

- This API is currently available as a preview. This feature is available in the following Amazon Web Services Regions: US East (N. Virginia), US East (Ohio), US West (Oregon), Canada (Central), Europe (Frankfurt), Europe (Ireland), Europe (London), Europe (Paris), Europe (Stockholm), and Asia Pacific (Tokyo).<br>Returns the records for a specific GuardDuty investigation. Each record is one step in the reasoning that GuardDuty followed to reach the results of the investigation.<br>An administrator account can list the records of any investigation within the organization. Member accounts can only list the records of investigations that belong to them.
- HTTP: `POST /detector/{DetectorId}/investigation/records` (success 200)
- CLI: `aws guardduty list-investigation-records`
- boto3: `list_investigation_records` (client `guardduty`)
- IAM actions: `guardduty:ListInvestigationRecords`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Records`, pageSize `MaxResults`

Request (`ListInvestigationRecordsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the GuardDuty detector associated with the investigation.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `InvestigationId` | string | body | yes | length 1..64; pattern `^[a-fA-F0-9\-]+$` | The unique identifier of the investigation whose records you want to list. |
| `RecordTypes` | list<[RecordType](shapes-3.md#recordtype)> | body | no | length 1..10 | The types of records to return. Possible values are `UPDATE`, `FETCH`, `OBSERVATION`, `ANALYSIS`, and `METADATA`. If you don't specify this parameter, GuardDuty returns records of all types. |
| `MaxResults` | integer | body | no | range 1..50 | The maximum number of records to return in a single response. Valid values are 1 to 50. The default value is 20. A response can contain fewer records than this value, or no records, and still include a `NextToken`. |
| `NextToken` | string | body | no | length 1..2048; pattern `^[a-zA-Z0-9+/=_\-]+$` | You can use this parameter when paginating results. Set the value of this parameter to null on your first call to the list action. For subsequent calls to the action, fill nextToken in the request with the value of NextToken from the previous response to continue listing data. Use the same `InvestigationId` and `RecordTypes` values that you used in the previous request.<br>If you specify this parameter for an investigation whose status isn't `COMPLETED`, the operation returns a `BadRequestException`. A `NextToken` expires 24 hours after it's returned. |

Response (`ListInvestigationRecordsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `InvestigationId` | string | body | length 1..64; pattern `^[a-fA-F0-9\-]+$` | The unique identifier of the investigation. |
| `Status` | [InvestigationStatus](shapes-2.md#investigationstatus) | body | length 1..300 | The current status of the investigation. Possible values are `RUNNING`, `COMPLETED`, and `FAILED`. Records are returned only when the status is `COMPLETED`. If the status is `RUNNING` or `FAILED`, the response contains an empty list of records and no `NextToken`. |
| `Records` | list<[InvestigationRecord](shapes-4.md#investigationrecord)> | body | length 0..50 | The records for the investigation, in the order that GuardDuty created them, oldest first. This list can contain fewer records than `MaxResults`, or no records, even when more records are available. To check for more records, use `NextToken`. |
| `NextToken` | string | body | length 1..2048; pattern `^[a-zA-Z0-9+/=_\-]+$` | The pagination parameter to be used on the next list operation to retrieve more items. If this value is absent, there are no more records to retrieve. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception)

### `ListInvestigations`

- This API is currently available as a preview. This feature is available in the following Amazon Web Services Regions: US East (N. Virginia), US East (Ohio), US West (Oregon), Canada (Central), Europe (Frankfurt), Europe (Ireland), Europe (London), Europe (Paris), Europe (Stockholm), and Asia Pacific (Tokyo).<br>Returns a list of investigations associated with the specified GuardDuty detector. You can filter the investigations by status, risk level, confidence, finding ID, and investigation type, and sort them by start time, end time, status, risk level, or confidence.<br>An administrator account sees all investigations across the organization. Member accounts see only the investigations that belong to them.
- HTTP: `POST /detector/{DetectorId}/investigation/list` (success 200)
- CLI: `aws guardduty list-investigations`
- boto3: `list_investigations` (client `guardduty`)
- IAM actions: `guardduty:ListInvestigations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Investigations`, pageSize `MaxResults`

Request (`ListInvestigationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the GuardDuty detector whose investigations you want to list.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `FilterCriteria` | [InvestigationFilterCriteria](shapes-2.md#investigationfiltercriteria) | body | no |  | The criteria used to filter investigations. GuardDuty returns only the investigations that match all of the specified criteria. |
| `SortCriteria` | [InvestigationSortCriteria](shapes-2.md#investigationsortcriteria) | body | no |  | Represents the criteria used for sorting investigations. |
| `MaxResults` | integer | body | no | range 1..50 | You can use this parameter to indicate the maximum number of items you want in the response. The default value is 50. |
| `NextToken` | string | body | no | length 1..2048; pattern `^[a-zA-Z0-9+/=_\-]+$` | You can use this parameter when paginating results. Set the value of this parameter to null on your first call to the list action. For subsequent calls to the action, fill nextToken in the request with the value of NextToken from the previous response to continue listing data. |

Response (`ListInvestigationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Investigations` | list<[InvestigationSummary](shapes-3.md#investigationsummary)> | body | length 0..50 | A list of investigation summaries associated with the specified detector. |
| `NextToken` | string | body | length 1..2048; pattern `^[a-zA-Z0-9+/=_\-]+$` | The pagination parameter to be used on the next list operation to retrieve more items. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `ListInvitations`

- Lists all GuardDuty membership invitations that were sent to the current Amazon Web Services account.
- HTTP: `GET /invitation` (success 200)
- CLI: `aws guardduty list-invitations`
- boto3: `list_invitations` (client `guardduty`)
- IAM actions: `guardduty:ListInvitations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Invitations`, pageSize `MaxResults`

Request (`ListInvitationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..50 | You can use this parameter to indicate the maximum number of items that you want in the response. The default value is 50. The maximum value is 50. |
| `NextToken` | string | query `nextToken` | no |  | You can use this parameter when paginating results. Set the value of this parameter to null on your first call to the list action. For subsequent calls to the action, fill nextToken in the request with the value of NextToken from the previous response to continue listing data. |

Response (`ListInvitationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Invitations` | list<[Invitation](shapes-2.md#invitation)> | body | length 0..50 | A list of invitation descriptions. |
| `NextToken` | string | body |  | The pagination parameter to be used on the next list operation to retrieve more items. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `ListMalwareProtectionPlans`

- Lists the Malware Protection plan IDs associated with the protected resources in your Amazon Web Services account.
- HTTP: `GET /malware-protection-plan` (success 200)
- CLI: `aws guardduty list-malware-protection-plans`
- boto3: `list_malware_protection_plans` (client `guardduty`)
- IAM actions: `guardduty:ListMalwareProtectionPlans`

Request (`ListMalwareProtectionPlansRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `nextToken` | no |  | You can use this parameter when paginating results. Set the value of this parameter to null on your first call to the list action. For subsequent calls to the action, fill nextToken in the request with the value of `NextToken` from the previous response to continue listing data. The default page size is 100 plans. |

Response (`ListMalwareProtectionPlansResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `MalwareProtectionPlans` | list<[MalwareProtectionPlanSummary](shapes-2.md#malwareprotectionplansummary)> | body |  | A list of unique identifiers associated with each Malware Protection plan. |
| `NextToken` | string | body |  | You can use this parameter when paginating results. Set the value of this parameter to null on your first call to the list action. For subsequent calls to the action, fill nextToken in the request with the value of `NextToken` from the previous response to continue listing data. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `ListMalwareScans`

- Returns a list of malware scans. Each member account can view the malware scans for their own accounts. An administrator can view the malware scans for all of its members' accounts.
- HTTP: `POST /malware-scan` (success 200)
- CLI: `aws guardduty list-malware-scans`
- boto3: `list_malware_scans` (client `guardduty`)
- IAM actions: `guardduty:ListMalwareScans`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Scans`, pageSize `MaxResults`

Request (`ListMalwareScansRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..50 | You can use this parameter to indicate the maximum number of items that you want in the response. The default value is 50. The maximum value is 50. |
| `NextToken` | string | query `nextToken` | no |  | You can use this parameter when paginating results. Set the value of this parameter to null on your first call to the list action. For subsequent calls to the action, fill nextToken in the request with the value of NextToken from the previous response to continue listing results. |
| `FilterCriteria` | [ListMalwareScansFilterCriteria](shapes-2.md#listmalwarescansfiltercriteria) | body | no |  | Represents the criteria used to filter the malware scan entries. |
| `SortCriteria` | [SortCriteria](shapes-4.md#sortcriteria) | body | no |  | Represents the criteria used for sorting malware scan entries. |

Response (`ListMalwareScansResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Scans` | list<[MalwareScan](shapes-3.md#malwarescan)> | body |  | The list of malware scans associated with the provided input parameters. |
| `NextToken` | string | body |  | The pagination parameter to be used on the next list operation to retrieve more scans. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `ListMembers`

- Lists details about all member accounts for the current GuardDuty administrator account.
- HTTP: `GET /detector/{DetectorId}/member` (success 200)
- CLI: `aws guardduty list-members`
- boto3: `list_members` (client `guardduty`)
- IAM actions: `guardduty:ListMembers`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Members`, pageSize `MaxResults`

Request (`ListMembersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the detector that is associated with the member.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `MaxResults` | integer | query `maxResults` | no | range 1..50 | You can use this parameter to indicate the maximum number of items you want in the response. The default value is 50. The maximum value is 50. |
| `NextToken` | string | query `nextToken` | no |  | You can use this parameter when paginating results. Set the value of this parameter to null on your first call to the list action. For subsequent calls to the action, fill nextToken in the request with the value of NextToken from the previous response to continue listing data. |
| `OnlyAssociated` | string | query `onlyAssociated` | no |  | Specifies whether to only return associated members or to return all members (including members who haven't been invited yet or have been disassociated). Member accounts must have been previously associated with the GuardDuty administrator account using [`Create Members`](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_CreateMembers.html). |

Response (`ListMembersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Members` | list<[Member](shapes-2.md#member)> | body | length 0..50 | A list of members.<br>Note:<br>The values for `email` and `invitedAt` are available only if the member accounts are added by invitation. |
| `NextToken` | string | body |  | The pagination parameter to be used on the next list operation to retrieve more items. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `ListOrganizationAdminAccounts`

- Lists the accounts designated as GuardDuty delegated administrators. Only the organization's management account can run this API operation.
- HTTP: `GET /admin` (success 200)
- CLI: `aws guardduty list-organization-admin-accounts`
- boto3: `list_organization_admin_accounts` (client `guardduty`)
- IAM actions: `guardduty:ListOrganizationAdminAccounts`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AdminAccounts`, pageSize `MaxResults`

Request (`ListOrganizationAdminAccountsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of results to return in the response. |
| `NextToken` | string | query `nextToken` | no |  | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request to a list action. For subsequent calls, use the `NextToken` value returned from the previous request to continue listing results after the first page. |

Response (`ListOrganizationAdminAccountsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AdminAccounts` | list<[AdminAccount](shapes-1.md#adminaccount)> | body | length 0..1 | A list of accounts configured as GuardDuty delegated administrators. |
| `NextToken` | string | body |  | The pagination parameter to be used on the next list operation to retrieve more items. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `ListPublishingDestinations`

- Returns a list of publishing destinations associated with the specified `detectorId`.
- HTTP: `GET /detector/{DetectorId}/publishingDestination` (success 200)
- CLI: `aws guardduty list-publishing-destinations`
- boto3: `list_publishing_destinations` (client `guardduty`)
- IAM actions: `guardduty:ListPublishingDestinations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListPublishingDestinationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The detector ID for which you want to retrieve the publishing destination.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `MaxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of results to return in the response. |
| `NextToken` | string | query `nextToken` | no |  | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request to a list action. For subsequent calls, use the `NextToken` value returned from the previous request to continue listing results after the first page. |

Response (`ListPublishingDestinationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Destinations` | list<[Destination](shapes-3.md#destination)> | body |  | A `Destinations` object that includes information about each publishing destination returned. |
| `NextToken` | string | body |  | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request to a list action. For subsequent calls, use the `NextToken` value returned from the previous request to continue listing results after the first page. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `ListTagsForResource`

- Lists tags for a resource. Tagging is currently supported for detectors, finding filters, IP sets, threat intel sets, and publishing destination, with a limit of 50 tags per resource. When invoked, this operation returns all assigned tags for a given resource.
- HTTP: `GET /tags/{ResourceArn}` (success 200)
- CLI: `aws guardduty list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `guardduty`)
- IAM actions: `guardduty:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | pattern `^arn:[A-Za-z_.-]{1,20}:guardduty:[A-Za-z0-9_/.-]{0,63}:\d+:detector/[A-Za-z0-9_/.-]{32,264}$` | The Amazon Resource Name (ARN) for the given GuardDuty resource. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | map<string, string> | body | length 1..200 | The tags associated with the resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `ListThreatEntitySets`

- Lists the threat entity sets associated with the specified GuardDuty detector ID. If you use this operation from a member account, the threat entity sets that are returned as a response, belong to the administrator account.
- HTTP: `GET /detector/{DetectorId}/threatentityset` (success 200)
- CLI: `aws guardduty list-threat-entity-sets`
- boto3: `list_threat_entity_sets` (client `guardduty`)
- IAM actions: `guardduty:ListThreatEntitySets`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ThreatEntitySetIds`, pageSize `MaxResults`

Request (`ListThreatEntitySetsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the GuardDuty detector that is associated with this threat entity set.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `MaxResults` | integer | query `maxResults` | no | range 1..50 | You can use this parameter to indicate the maximum number of items you want in the response. The default value is 50. |
| `NextToken` | string | query `nextToken` | no |  | You can use this parameter when paginating results. Set the value of this parameter to null on your first call to the list action. For subsequent calls to the action, fill nextToken in the request with the value of NextToken from the previous response to continue listing data. |

Response (`ListThreatEntitySetsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ThreatEntitySetIds` | list<string> | body | length 0..50 | The IDs of the threat entity set resources. |
| `NextToken` | string | body |  | The pagination parameter to be used on the next list operation to retrieve more items. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `ListThreatIntelSets`

- Lists the ThreatIntelSets of the GuardDuty service specified by the detector ID. If you use this operation from a member account, the ThreatIntelSets associated with the administrator account are returned.
- HTTP: `GET /detector/{DetectorId}/threatintelset` (success 200)
- CLI: `aws guardduty list-threat-intel-sets`
- boto3: `list_threat_intel_sets` (client `guardduty`)
- IAM actions: `guardduty:ListThreatIntelSets`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ThreatIntelSetIds`, pageSize `MaxResults`

Request (`ListThreatIntelSetsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the detector that is associated with the threatIntelSet.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `MaxResults` | integer | query `maxResults` | no | range 1..50 | You can use this parameter to indicate the maximum number of items that you want in the response. The default value is 50. The maximum value is 50. |
| `NextToken` | string | query `nextToken` | no |  | You can use this parameter to paginate results in the response. Set the value of this parameter to null on your first call to the list action. For subsequent calls to the action, fill nextToken in the request with the value of NextToken from the previous response to continue listing data. |

Response (`ListThreatIntelSetsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ThreatIntelSetIds` | list<string> | body | length 0..50 | The IDs of the ThreatIntelSet resources. |
| `NextToken` | string | body |  | The pagination parameter to be used on the next list operation to retrieve more items. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `ListTrustedEntitySets`

- Lists the trusted entity sets associated with the specified GuardDuty detector ID. If you use this operation from a member account, the trusted entity sets that are returned as a response, belong to the administrator account.
- HTTP: `GET /detector/{DetectorId}/trustedentityset` (success 200)
- CLI: `aws guardduty list-trusted-entity-sets`
- boto3: `list_trusted_entity_sets` (client `guardduty`)
- IAM actions: `guardduty:ListTrustedEntitySets`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TrustedEntitySetIds`, pageSize `MaxResults`

Request (`ListTrustedEntitySetsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the GuardDuty detector that is associated with this threat entity set.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `MaxResults` | integer | query `maxResults` | no | range 1..50 | You can use this parameter to indicate the maximum number of items you want in the response. The default value is 50. |
| `NextToken` | string | query `nextToken` | no |  | You can use this parameter when paginating results. Set the value of this parameter to null on your first call to the list action. For subsequent calls to the action, fill nextToken in the request with the value of NextToken from the previous response to continue listing data. |

Response (`ListTrustedEntitySetsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TrustedEntitySetIds` | list<string> | body | length 0..50 | The IDs of the trusted entity set resources. |
| `NextToken` | string | body |  | The pagination parameter to be used on the next list operation to retrieve more items. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `SendObjectMalwareScan`

- Initiates a malware scan for a specific S3 object. This API allows you to perform on-demand malware scanning of individual objects in S3 buckets that have Malware Protection for S3 enabled.<br>When you use this API, the Amazon Web Services service terms for GuardDuty Malware Protection apply. For more information, see [Amazon Web Services service terms for GuardDuty Malware Protection](http://aws.amazon.com/service-terms/#87.\_Amazon_GuardDuty).
- HTTP: `POST /object-malware-scan/send` (success 200)
- CLI: `aws guardduty send-object-malware-scan`
- boto3: `send_object_malware_scan` (client `guardduty`)
- IAM actions: `guardduty:SendObjectMalwareScan`

Request (`SendObjectMalwareScanRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `S3Object` | [S3ObjectForSendObjectMalwareScan](shapes-3.md#s3objectforsendobjectmalwarescan) | body | no |  | The S3 object information for the object you want to scan. The bucket must have a Malware Protection plan configured to use this API. |

Response (`SendObjectMalwareScanResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `StartMalwareScan`

- Initiates the malware scan. Invoking this API will automatically create the [Service-linked role](https://docs.aws.amazon.com/guardduty/latest/ug/slr-permissions-malware-protection.html) in the corresponding account if the resourceArn belongs to an EC2 instance.<br>When the malware scan starts, you can use the associated scan ID to track the status of the scan. For more information, see [ListMalwareScans](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListMalwareScans.html) and [GetMalwareScan](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_GetMalwareScan.html).<br>When you use this API, the Amazon Web Services service terms for GuardDuty Malware Protection apply. For more information, see [Amazon Web Services service terms for GuardDuty Malware Protection](http://aws.amazon.com/service-terms/#87.\_Amazon_GuardDuty).
- HTTP: `POST /malware-scan/start` (success 200)
- CLI: `aws guardduty start-malware-scan`
- boto3: `start_malware_scan` (client `guardduty`)
- IAM actions: `guardduty:StartMalwareScan`, `iam:PassRole`

Request (`StartMalwareScanRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | body | yes | pattern `^arn:[A-Za-z-]+:[A-Za-z0-9]+:[A-Za-z0-9-]+:\d+:(([A-Za-z0-9-]+)[:\/])?[A-Za-z0-9:-]*$` | Amazon Resource Name (ARN) of the resource for which you invoked the API. |
| `ClientToken` | string | body | no | length 0..64 | The idempotency token for the create request. |
| `ScanConfiguration` | [StartMalwareScanConfiguration](shapes-4.md#startmalwarescanconfiguration) | body | no |  | Contains information about the configuration to be used for the malware scan. |

Response (`StartMalwareScanResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ScanId` | string | body | length 1..200 | A unique identifier that gets generated when you invoke the API without any error. Each malware scan has a corresponding scan ID. Using this scan ID, you can monitor the status of your malware scan. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `StartMonitoringMembers`

- Turns on GuardDuty monitoring of the specified member accounts. Use this operation to restart monitoring of accounts that you stopped monitoring with the [StopMonitoringMembers](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_StopMonitoringMembers.html) operation.
- HTTP: `POST /detector/{DetectorId}/member/start` (success 200)
- CLI: `aws guardduty start-monitoring-members`
- boto3: `start_monitoring_members` (client `guardduty`)
- IAM actions: `guardduty:StartMonitoringMembers`

Request (`StartMonitoringMembersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the detector of the GuardDuty administrator account associated with the member accounts to monitor.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `AccountIds` | list<string> | body | yes | length 1..50 | A list of account IDs of the GuardDuty member accounts to start monitoring. |

Response (`StartMonitoringMembersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `UnprocessedAccounts` | list<[UnprocessedAccount](shapes-4.md#unprocessedaccount)> | body | length 0..50 | A list of objects that contain the unprocessed account and a result string that explains why it was unprocessed. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `StopMonitoringMembers`

- Stops GuardDuty monitoring for the specified member accounts. Use the `StartMonitoringMembers` operation to restart monitoring for those accounts.<br>With `autoEnableOrganizationMembers` configuration for your organization set to `ALL`, you'll receive an error if you attempt to stop monitoring the member accounts in your organization.
- HTTP: `POST /detector/{DetectorId}/member/stop` (success 200)
- CLI: `aws guardduty stop-monitoring-members`
- boto3: `stop_monitoring_members` (client `guardduty`)
- IAM actions: `guardduty:StopMonitoringMembers`

Request (`StopMonitoringMembersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the detector associated with the GuardDuty administrator account that is monitoring member accounts.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `AccountIds` | list<string> | body | yes | length 1..50 | A list of account IDs for the member accounts to stop monitoring. |

Response (`StopMonitoringMembersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `UnprocessedAccounts` | list<[UnprocessedAccount](shapes-4.md#unprocessedaccount)> | body | length 0..50 | A list of objects that contain an accountId for each account that could not be processed, and a result string that indicates why the account was not processed. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `TagResource`

- Adds tags to a resource.
- HTTP: `POST /tags/{ResourceArn}` (success 204)
- CLI: `aws guardduty tag-resource`
- boto3: `tag_resource` (client `guardduty`)
- IAM actions: `guardduty:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | pattern `^arn:[A-Za-z_.-]{1,20}:guardduty:[A-Za-z0-9_/.-]{0,63}:\d+:detector/[A-Za-z0-9_/.-]{32,264}$` | The Amazon Resource Name (ARN) for the GuardDuty resource to apply a tag to. |
| `Tags` | map<string, string> | body | yes | length 1..200 | The tags to be added to a resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `UnarchiveFindings`

- Unarchives GuardDuty findings specified by the `findingIds`.
- HTTP: `POST /detector/{DetectorId}/findings/unarchive` (success 200)
- CLI: `aws guardduty unarchive-findings`
- boto3: `unarchive_findings` (client `guardduty`)
- IAM actions: `guardduty:UnarchiveFindings`

Request (`UnarchiveFindingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The ID of the detector associated with the findings to unarchive.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `FindingIds` | list<string> | body | yes | length 0..50 | The IDs of the findings to unarchive. |

Response (`UnarchiveFindingsResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `UntagResource`

- Removes tags from a resource.
- HTTP: `DELETE /tags/{ResourceArn}` (success 204)
- CLI: `aws guardduty untag-resource`
- boto3: `untag_resource` (client `guardduty`)
- IAM actions: `guardduty:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | pattern `^arn:[A-Za-z_.-]{1,20}:guardduty:[A-Za-z0-9_/.-]{0,63}:\d+:detector/[A-Za-z0-9_/.-]{32,264}$` | The Amazon Resource Name (ARN) for the resource to remove tags from. |
| `TagKeys` | list<string> | query `tagKeys` | yes | length 1..200 | The tag keys to remove from the resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `UpdateCustomDetectionRuleAssociation`

- Updates the mode of an existing custom detection rule association.
- HTTP: `PUT /custom-detection-rule/rule/{RuleId}/association/{AssociationId}` (success 200)
- CLI: `aws guardduty update-custom-detection-rule-association`
- boto3: `update_custom_detection_rule_association` (client `guardduty`)
- IAM actions: `guardduty:UpdateCustomDetectionRuleAssociation`
- Idempotent

Request (`UpdateCustomDetectionRuleAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RuleId` | string | uri | yes | length 1..100; pattern `^[a-z0-9]+(-[a-z0-9]+)*$` | The unique identifier for the custom detection rule. |
| `AssociationId` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9_-]{1,64}$` | The unique identifier for the association to update. |
| `Mode` | [AssociationMode](shapes-1.md#associationmode) | body | yes |  | The rule execution mode. Valid values: `LIVE` \| `DRY_RUN`. |

Response (`UpdateCustomDetectionRuleAssociationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception)

### `UpdateCustomDetectionRuleOrgConfiguration`

- Updates the organization-level configuration for a custom detection rule, including the mode and include/exclude account lists.
- HTTP: `PUT /custom-detection-rule/org-configuration/{RuleId}` (success 200)
- CLI: `aws guardduty update-custom-detection-rule-org-configuration`
- boto3: `update_custom_detection_rule_org_configuration` (client `guardduty`)
- IAM actions: `guardduty:UpdateCustomDetectionRuleOrgConfiguration`
- Idempotent

Request (`UpdateCustomDetectionRuleOrgConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `RuleId` | string | uri | yes | length 1..100; pattern `^[a-z0-9]+(-[a-z0-9]+)*$` | The unique identifier for the custom detection rule. |
| `Mode` | [AssociationMode](shapes-1.md#associationmode) | body | yes |  | The execution mode of the organization configuration. Valid values: `LIVE` \| `DRY_RUN`. |
| `IncludeAccountIds` | list<string> | body | no | length 0..50000 | The account IDs to include in the organization configuration. Mutually exclusive with `ExcludeAccountIds`. |
| `ExcludeAccountIds` | list<string> | body | no | length 0..50000 | The account IDs to exclude from the organization configuration. Mutually exclusive with `IncludeAccountIds`. |

Response (`UpdateCustomDetectionRuleOrgConfigurationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception)

### `UpdateDetector`

- Updates the GuardDuty detector specified by the detector ID.<br>Specifying both EKS Runtime Monitoring (`EKS_RUNTIME_MONITORING`) and Runtime Monitoring (`RUNTIME_MONITORING`) will cause an error. You can add only one of these two features because Runtime Monitoring already includes the threat detection for Amazon EKS resources. For more information, see [Runtime Monitoring](https://docs.aws.amazon.com/guardduty/latest/ug/runtime-monitoring.html).<br>There might be regional differences because some data sources might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more information, see [Regions and endpoints](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_regions.html).
- HTTP: `POST /detector/{DetectorId}` (success 200)
- CLI: `aws guardduty update-detector`
- boto3: `update_detector` (client `guardduty`)
- IAM actions: `guardduty:UpdateDetector`

Request (`UpdateDetectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the detector to update.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `Enable` | boolean | body | no |  | Specifies whether the detector is enabled or not enabled. |
| `FindingPublishingFrequency` | [FindingPublishingFrequency](shapes-1.md#findingpublishingfrequency) | body | no |  | An enum value that specifies how frequently findings are exported, such as to CloudWatch Events. |
| `DataSources` | [DataSourceConfigurations](shapes-3.md#datasourceconfigurations) | body | no | deprecated: This parameter is deprecated, use Features instead | Describes which data sources will be updated.<br>There might be regional differences because some data sources might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more information, see [Regions and endpoints](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_regions.html). |
| `Features` | list<[DetectorFeatureConfiguration](shapes-1.md#detectorfeatureconfiguration)> | body | no |  | Provides the features that will be updated for the detector. |

Response (`UpdateDetectorResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `UpdateFilter`

- Updates the filter specified by the filter name.
- HTTP: `POST /detector/{DetectorId}/filter/{FilterName}` (success 200)
- CLI: `aws guardduty update-filter`
- boto3: `update_filter` (client `guardduty`)
- IAM actions: `guardduty:UpdateFilter`

Request (`UpdateFilterRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the detector that specifies the GuardDuty service where you want to update a filter.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `FilterName` | string | uri | yes |  | The name of the filter. |
| `Description` | string | body | no | length 0..512 | The description of the filter. Valid characters include alphanumeric characters, and special characters such as hyphen, period, colon, underscore, parentheses (`{ }`, `[ ]`, and `( )`), forward slash, horizontal tab, vertical tab, newline, form feed, return, and whitespace. |
| `Action` | [FilterAction](shapes-1.md#filteraction) | body | no | length 1..300 | Specifies the action that is to be applied to the findings that match the filter.<br>Default: NOOP |
| `Rank` | integer | body | no | range 1..100 | Specifies the position of the filter in the list of current filters. Also specifies the order in which this filter is applied to the findings. |
| `FindingCriteria` | [FindingCriteria](shapes-1.md#findingcriteria) | body | no |  | Represents the criteria to be used in the filter for querying findings. The following fields are available for filtering:<br>- accountId<br>- arn<br>- associatedAttackSequenceArn<br>- confidence<br>- createdAt<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- id<br>- partition<br>- region<br>- resource.accessKeyDetails.accessKeyId<br>- resource.accessKeyDetails.principalId<br>- resource.accessKeyDetails.userIdentity.accessKeyId<br>- resource.accessKeyDetails.userIdentity.accountId<br>- resource.accessKeyDetails.userIdentity.arn<br>- resource.accessKeyDetails.userIdentity.principalId<br>- resource.accessKeyDetails.userIdentity.sessionContext.attributes.mfaAuthenticated<br>- resource.accessKeyDetails.userIdentity.sessionContext.ec2RoleDelivery<br>- resource.accessKeyDetails.userIdentity.sessionContext.invokedBy<br>- resource.accessKeyDetails.userIdentity.sessionContext.sessionIssuer.accountId<br>- resource.accessKeyDetails.userIdentity.sessionContext.sessionIssuer.arn<br>- resource.accessKeyDetails.userIdentity.sessionContext.sessionIssuer.principalId<br>- resource.accessKeyDetails.userIdentity.sessionContext.sessionIssuer.type<br>- resource.accessKeyDetails.userIdentity.sessionContext.sessionIssuer.userName<br>- resource.accessKeyDetails.userIdentity.sessionContext.sourceIdentity<br>- resource.accessKeyDetails.userIdentity.sessionContext.webIdFederationData.attributes<br>- resource.accessKeyDetails.userIdentity.sessionContext.webIdFederationData.federatedProvider<br>- resource.accessKeyDetails.userIdentity.type<br>- resource.accessKeyDetails.userIdentity.userName<br>- resource.accessKeyDetails.userName<br>- resource.accessKeyDetails.userType<br>- resource.bedrockGuardrailDetails.guardrailArn<br>- resource.bedrockGuardrailDetails.guardrailVersion<br>- resource.containerDetails.containerRuntime<br>- resource.containerDetails.id<br>- resource.containerDetails.image<br>- resource.containerDetails.imagePrefix<br>- resource.containerDetails.name<br>- resource.containerDetails.securityContext.allowPrivilegeEscalation<br>- resource.containerDetails.securityContext.privileged<br>- resource.containerDetails.volumeMounts.mountPath<br>- resource.containerDetails.volumeMounts.name<br>- resource.ebsSnapshotDetails.snapshotArn<br>- resource.ebsVolumeDetails.scannedVolumeDetails.deviceName<br>- resource.ebsVolumeDetails.scannedVolumeDetails.encryptionType<br>- resource.ebsVolumeDetails.scannedVolumeDetails.kmsKeyArn<br>- resource.ebsVolumeDetails.scannedVolumeDetails.snapshotArn<br>- resource.ebsVolumeDetails.scannedVolumeDetails.volumeArn<br>- resource.ebsVolumeDetails.scannedVolumeDetails.volumeSizeInGB<br>- resource.ebsVolumeDetails.scannedVolumeDetails.volumeType<br>- resource.ebsVolumeDetails.skippedVolumeDetails.deviceName<br>- resource.ebsVolumeDetails.skippedVolumeDetails.encryptionType<br>- resource.ebsVolumeDetails.skippedVolumeDetails.kmsKeyArn<br>- resource.ebsVolumeDetails.skippedVolumeDetails.snapshotArn<br>- resource.ebsVolumeDetails.skippedVolumeDetails.volumeArn<br>- resource.ebsVolumeDetails.skippedVolumeDetails.volumeSizeInGB<br>- resource.ebsVolumeDetails.skippedVolumeDetails.volumeType<br>- resource.ec2ImageDetails.imageArn<br>- resource.ecsClusterDetails.activeServicesCount<br>- resource.ecsClusterDetails.arn<br>- resource.ecsClusterDetails.name<br>- resource.ecsClusterDetails.registeredContainerInstancesCount<br>- resource.ecsClusterDetails.runningTasksCount<br>- resource.ecsClusterDetails.status<br>- resource.ecsClusterDetails.tags.key<br>- resource.ecsClusterDetails.tags.value<br>- resource.ecsClusterDetails.taskDetails.arn<br>- resource.ecsClusterDetails.taskDetails.containers.containerRuntime<br>- resource.ecsClusterDetails.taskDetails.containers.id<br>- resource.ecsClusterDetails.taskDetails.containers.image<br>- resource.ecsClusterDetails.taskDetails.containers.imagePrefix<br>- resource.ecsClusterDetails.taskDetails.containers.name<br>- resource.ecsClusterDetails.taskDetails.containers.securityContext.allowPrivilegeEscalation<br>- resource.ecsClusterDetails.taskDetails.containers.securityContext.privileged<br>- resource.ecsClusterDetails.taskDetails.containers.volumeMounts.mountPath<br>- resource.ecsClusterDetails.taskDetails.containers.volumeMounts.name<br>- resource.ecsClusterDetails.taskDetails.createdAt<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- resource.ecsClusterDetails.taskDetails.definitionArn<br>- resource.ecsClusterDetails.taskDetails.group<br>- resource.ecsClusterDetails.taskDetails.launchType<br>- resource.ecsClusterDetails.taskDetails.startedAt<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- resource.ecsClusterDetails.taskDetails.startedBy<br>- resource.ecsClusterDetails.taskDetails.tags.key<br>- resource.ecsClusterDetails.taskDetails.tags.value<br>- resource.ecsClusterDetails.taskDetails.version<br>- resource.ecsClusterDetails.taskDetails.volumes.hostPath.path<br>- resource.ecsClusterDetails.taskDetails.volumes.name<br>- resource.eksClusterDetails.arn<br>- resource.eksClusterDetails.createdAt<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- resource.eksClusterDetails.name<br>- resource.eksClusterDetails.status<br>- resource.eksClusterDetails.tags.key<br>- resource.eksClusterDetails.tags.value<br>- resource.eksClusterDetails.vpcId<br>- resource.instanceDetails.availabilityZone<br>- resource.instanceDetails.iamInstanceProfile.arn<br>- resource.instanceDetails.iamInstanceProfile.id<br>- resource.instanceDetails.imageDescription<br>- resource.instanceDetails.imageId<br>- resource.instanceDetails.instanceId<br>- resource.instanceDetails.instanceState<br>- resource.instanceDetails.instanceType<br>- resource.instanceDetails.launchTime<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- resource.instanceDetails.networkInterfaces.ipv6Addresses<br>- resource.instanceDetails.networkInterfaces.networkInterfaceId<br>- resource.instanceDetails.networkInterfaces.privateDnsName<br>- resource.instanceDetails.networkInterfaces.privateIpAddress<br>- resource.instanceDetails.networkInterfaces.privateIpAddresses.privateDnsName<br>- resource.instanceDetails.networkInterfaces.privateIpAddresses.privateIpAddress<br>- resource.instanceDetails.networkInterfaces.publicDnsName<br>- resource.instanceDetails.networkInterfaces.publicIp<br>- resource.instanceDetails.networkInterfaces.securityGroups.groupId<br>- resource.instanceDetails.networkInterfaces.securityGroups.groupName<br>- resource.instanceDetails.networkInterfaces.subnetId<br>- resource.instanceDetails.networkInterfaces.vpcId<br>- resource.instanceDetails.outpostArn<br>- resource.instanceDetails.platform<br>- resource.instanceDetails.productCodes.productCodeId<br>- resource.instanceDetails.productCodes.productCodeType<br>- resource.instanceDetails.tags.key<br>- resource.instanceDetails.tags.value<br>- resource.kubernetesDetails.kubernetesUserDetails.groups<br>- resource.kubernetesDetails.kubernetesUserDetails.impersonatedUser.groups<br>- resource.kubernetesDetails.kubernetesUserDetails.impersonatedUser.username<br>- resource.kubernetesDetails.kubernetesUserDetails.sessionName<br>- resource.kubernetesDetails.kubernetesUserDetails.uid<br>- resource.kubernetesDetails.kubernetesUserDetails.username<br>- resource.kubernetesDetails.kubernetesWorkloadDetails.containers.containerRuntime<br>- resource.kubernetesDetails.kubernetesWorkloadDetails.containers.id<br>- resource.kubernetesDetails.kubernetesWorkloadDetails.containers.image<br>- resource.kubernetesDetails.kubernetesWorkloadDetails.containers.imagePrefix<br>- resource.kubernetesDetails.kubernetesWorkloadDetails.containers.name<br>- resource.kubernetesDetails.kubernetesWorkloadDetails.containers.securityContext.allowPrivilegeEscalation<br>- resource.kubernetesDetails.kubernetesWorkloadDetails.containers.securityContext.privileged<br>- resource.kubernetesDetails.kubernetesWorkloadDetails.containers.volumeMounts.mountPath<br>- resource.kubernetesDetails.kubernetesWorkloadDetails.containers.volumeMounts.name<br>- resource.kubernetesDetails.kubernetesWorkloadDetails.hostIpc<br>- resource.kubernetesDetails.kubernetesWorkloadDetails.hostNetwork<br>- resource.kubernetesDetails.kubernetesWorkloadDetails.hostPid<br>- resource.kubernetesDetails.kubernetesWorkloadDetails.name<br>- resource.kubernetesDetails.kubernetesWorkloadDetails.namespace<br>- resource.kubernetesDetails.kubernetesWorkloadDetails.serviceAccountName<br>- resource.kubernetesDetails.kubernetesWorkloadDetails.type<br>- resource.kubernetesDetails.kubernetesWorkloadDetails.uid<br>- resource.kubernetesDetails.kubernetesWorkloadDetails.volumes.hostPath.path<br>- resource.kubernetesDetails.kubernetesWorkloadDetails.volumes.name<br>- resource.lambdaDetails.description<br>- resource.lambdaDetails.functionArn<br>- resource.lambdaDetails.functionName<br>- resource.lambdaDetails.functionVersion<br>- resource.lambdaDetails.lastModifiedAt<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- resource.lambdaDetails.revisionId<br>- resource.lambdaDetails.role<br>- resource.lambdaDetails.tags.key<br>- resource.lambdaDetails.tags.value<br>- resource.lambdaDetails.vpcConfig.securityGroups.groupId<br>- resource.lambdaDetails.vpcConfig.securityGroups.groupName<br>- resource.lambdaDetails.vpcConfig.subnetIds<br>- resource.lambdaDetails.vpcConfig.vpcId<br>- resource.rdsDbInstanceDetails.dbClusterIdentifier<br>- resource.rdsDbInstanceDetails.dbInstanceArn<br>- resource.rdsDbInstanceDetails.dbInstanceIdentifier<br>- resource.rdsDbInstanceDetails.dbSecurityGroups.name<br>- resource.rdsDbInstanceDetails.dbSecurityGroups.status<br>- resource.rdsDbInstanceDetails.dbiResourceId<br>- resource.rdsDbInstanceDetails.engine<br>- resource.rdsDbInstanceDetails.engineVersion<br>- resource.rdsDbInstanceDetails.iamDatabaseAuthenticationEnabled<br>- resource.rdsDbInstanceDetails.publiclyAccessible<br>- resource.rdsDbInstanceDetails.vpcId<br>- resource.rdsDbInstanceDetails.vpcSecurityGroups.status<br>- resource.rdsDbInstanceDetails.vpcSecurityGroups.vpcSecurityGroupId<br>- resource.rdsDbUserDetails.application<br>- resource.rdsDbUserDetails.authMethod<br>- resource.rdsDbUserDetails.database<br>- resource.rdsDbUserDetails.ssl<br>- resource.rdsDbUserDetails.user<br>- resource.rdsLimitlessDbDetails.dbClusterIdentifier<br>- resource.rdsLimitlessDbDetails.dbShardGroupArn<br>- resource.rdsLimitlessDbDetails.dbShardGroupIdentifier<br>- resource.rdsLimitlessDbDetails.dbShardGroupResourceId<br>- resource.rdsLimitlessDbDetails.engine<br>- resource.rdsLimitlessDbDetails.engineVersion<br>- resource.rdsLimitlessDbDetails.tags.key<br>- resource.rdsLimitlessDbDetails.tags.value<br>- resource.recoveryPointDetails.backupVaultName<br>- resource.recoveryPointDetails.recoveryPointArn<br>- resource.resourceType<br>- resource.s3BucketDetails.arn<br>- resource.s3BucketDetails.createdAt<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- resource.s3BucketDetails.defaultServerSideEncryption.encryptionType<br>- resource.s3BucketDetails.defaultServerSideEncryption.kmsMasterKeyArn<br>- resource.s3BucketDetails.name<br>- resource.s3BucketDetails.owner.id<br>- resource.s3BucketDetails.publicAccess.effectivePermission<br>- resource.s3BucketDetails.publicAccess.permissionConfiguration.accountLevelPermissions.blockPublicAccess.blockPublicAcls<br>- resource.s3BucketDetails.publicAccess.permissionConfiguration.accountLevelPermissions.blockPublicAccess.blockPublicPolicy<br>- resource.s3BucketDetails.publicAccess.permissionConfiguration.accountLevelPermissions.blockPublicAccess.ignorePublicAcls<br>- resource.s3BucketDetails.publicAccess.permissionConfiguration.accountLevelPermissions.blockPublicAccess.restrictPublicBuckets<br>- resource.s3BucketDetails.publicAccess.permissionConfiguration.bucketLevelPermissions.accessControlList.allowsPublicReadAccess<br>- resource.s3BucketDetails.publicAccess.permissionConfiguration.bucketLevelPermissions.accessControlList.allowsPublicWriteAccess<br>- resource.s3BucketDetails.publicAccess.permissionConfiguration.bucketLevelPermissions.blockPublicAccess.blockPublicAcls<br>- resource.s3BucketDetails.publicAccess.permissionConfiguration.bucketLevelPermissions.blockPublicAccess.blockPublicPolicy<br>- resource.s3BucketDetails.publicAccess.permissionConfiguration.bucketLevelPermissions.blockPublicAccess.ignorePublicAcls<br>- resource.s3BucketDetails.publicAccess.permissionConfiguration.bucketLevelPermissions.blockPublicAccess.restrictPublicBuckets<br>- resource.s3BucketDetails.publicAccess.permissionConfiguration.bucketLevelPermissions.bucketPolicy.allowsPublicReadAccess<br>- resource.s3BucketDetails.publicAccess.permissionConfiguration.bucketLevelPermissions.bucketPolicy.allowsPublicWriteAccess<br>- resource.s3BucketDetails.s3ObjectDetails.eTag<br>- resource.s3BucketDetails.s3ObjectDetails.hash<br>- resource.s3BucketDetails.s3ObjectDetails.key<br>- resource.s3BucketDetails.s3ObjectDetails.objectArn<br>- resource.s3BucketDetails.s3ObjectDetails.versionId<br>- resource.s3BucketDetails.tags.key<br>- resource.s3BucketDetails.tags.value<br>- resource.s3BucketDetails.type<br>- schemaVersion<br>- service.action.actionType<br>- service.action.awsApiCallAction.api<br>- service.action.awsApiCallAction.callerType<br>- service.action.awsApiCallAction.domainDetails.domain<br>- service.action.awsApiCallAction.errorCode<br>- service.action.awsApiCallAction.remoteAccountDetails.accountId<br>- service.action.awsApiCallAction.remoteAccountDetails.affiliated<br>- service.action.awsApiCallAction.remoteAccountDetails.awsServiceName<br>- service.action.awsApiCallAction.remoteIpDetails.city.cityName<br>- service.action.awsApiCallAction.remoteIpDetails.country.countryCode<br>- service.action.awsApiCallAction.remoteIpDetails.country.countryName<br>- service.action.awsApiCallAction.remoteIpDetails.geoLocation.lat<br>- service.action.awsApiCallAction.remoteIpDetails.geoLocation.lon<br>- service.action.awsApiCallAction.remoteIpDetails.ipAddressV4<br>- service.action.awsApiCallAction.remoteIpDetails.ipAddressV6<br>- service.action.awsApiCallAction.remoteIpDetails.organization.asn<br>- service.action.awsApiCallAction.remoteIpDetails.organization.asnOrg<br>- service.action.awsApiCallAction.remoteIpDetails.organization.isp<br>- service.action.awsApiCallAction.remoteIpDetails.organization.org<br>- service.action.awsApiCallAction.serviceName<br>- service.action.awsApiCallAction.userAgent<br>- service.action.dnsRequestAction.blocked<br>- service.action.dnsRequestAction.domain<br>- service.action.dnsRequestAction.domainWithSuffix<br>- service.action.dnsRequestAction.protocol<br>- service.action.dnsRequestAction.vpcOwnerAccountId<br>- service.action.kubernetesApiCallAction.namespace<br>- service.action.kubernetesApiCallAction.parameters<br>- service.action.kubernetesApiCallAction.remoteIpDetails.city.cityName<br>- service.action.kubernetesApiCallAction.remoteIpDetails.country.countryCode<br>- service.action.kubernetesApiCallAction.remoteIpDetails.country.countryName<br>- service.action.kubernetesApiCallAction.remoteIpDetails.geoLocation.lat<br>- service.action.kubernetesApiCallAction.remoteIpDetails.geoLocation.lon<br>- service.action.kubernetesApiCallAction.remoteIpDetails.ipAddressV4<br>- service.action.kubernetesApiCallAction.remoteIpDetails.ipAddressV6<br>- service.action.kubernetesApiCallAction.remoteIpDetails.organization.asn<br>- service.action.kubernetesApiCallAction.remoteIpDetails.organization.asnOrg<br>- service.action.kubernetesApiCallAction.remoteIpDetails.organization.isp<br>- service.action.kubernetesApiCallAction.remoteIpDetails.organization.org<br>- service.action.kubernetesApiCallAction.requestUri<br>- service.action.kubernetesApiCallAction.resource<br>- service.action.kubernetesApiCallAction.resourceName<br>- service.action.kubernetesApiCallAction.sourceIPs<br>- service.action.kubernetesApiCallAction.statusCode<br>- service.action.kubernetesApiCallAction.subresource<br>- service.action.kubernetesApiCallAction.userAgent<br>- service.action.kubernetesApiCallAction.verb<br>- service.action.kubernetesPermissionCheckedDetails.allowed<br>- service.action.kubernetesPermissionCheckedDetails.namespace<br>- service.action.kubernetesPermissionCheckedDetails.resource<br>- service.action.kubernetesPermissionCheckedDetails.verb<br>- service.action.kubernetesRoleBindingDetails.kind<br>- service.action.kubernetesRoleBindingDetails.name<br>- service.action.kubernetesRoleBindingDetails.roleRefKind<br>- service.action.kubernetesRoleBindingDetails.roleRefName<br>- service.action.kubernetesRoleBindingDetails.uid<br>- service.action.kubernetesRoleDetails.kind<br>- service.action.kubernetesRoleDetails.name<br>- service.action.kubernetesRoleDetails.uid<br>- service.action.networkConnectionAction.blocked<br>- service.action.networkConnectionAction.connectionDirection<br>- service.action.networkConnectionAction.localIpDetails.ipAddressV4<br>- service.action.networkConnectionAction.localIpDetails.ipAddressV6<br>- service.action.networkConnectionAction.localNetworkInterface<br>- service.action.networkConnectionAction.localPortDetails.port<br>- service.action.networkConnectionAction.localPortDetails.portName<br>- service.action.networkConnectionAction.protocol<br>- service.action.networkConnectionAction.remoteIpDetails.city.cityName<br>- service.action.networkConnectionAction.remoteIpDetails.country.countryCode<br>- service.action.networkConnectionAction.remoteIpDetails.country.countryName<br>- service.action.networkConnectionAction.remoteIpDetails.geoLocation.lat<br>- service.action.networkConnectionAction.remoteIpDetails.geoLocation.lon<br>- service.action.networkConnectionAction.remoteIpDetails.ipAddressV4<br>- service.action.networkConnectionAction.remoteIpDetails.ipAddressV6<br>- service.action.networkConnectionAction.remoteIpDetails.organization.asn<br>- service.action.networkConnectionAction.remoteIpDetails.organization.asnOrg<br>- service.action.networkConnectionAction.remoteIpDetails.organization.isp<br>- service.action.networkConnectionAction.remoteIpDetails.organization.org<br>- service.action.networkConnectionAction.remotePortDetails.port<br>- service.action.networkConnectionAction.remotePortDetails.portName<br>- service.action.portProbeAction.blocked<br>- service.action.portProbeAction.portProbeDetails.localIpDetails.ipAddressV4<br>- service.action.portProbeAction.portProbeDetails.localIpDetails.ipAddressV6<br>- service.action.portProbeAction.portProbeDetails.localPortDetails.port<br>- service.action.portProbeAction.portProbeDetails.localPortDetails.portName<br>- service.action.portProbeAction.portProbeDetails.remoteIpDetails.city.cityName<br>- service.action.portProbeAction.portProbeDetails.remoteIpDetails.country.countryCode<br>- service.action.portProbeAction.portProbeDetails.remoteIpDetails.country.countryName<br>- service.action.portProbeAction.portProbeDetails.remoteIpDetails.geoLocation.lat<br>- service.action.portProbeAction.portProbeDetails.remoteIpDetails.geoLocation.lon<br>- service.action.portProbeAction.portProbeDetails.remoteIpDetails.ipAddressV4<br>- service.action.portProbeAction.portProbeDetails.remoteIpDetails.ipAddressV6<br>- service.action.portProbeAction.portProbeDetails.remoteIpDetails.organization.asn<br>- service.action.portProbeAction.portProbeDetails.remoteIpDetails.organization.asnOrg<br>- service.action.portProbeAction.portProbeDetails.remoteIpDetails.organization.isp<br>- service.action.portProbeAction.portProbeDetails.remoteIpDetails.organization.org<br>- service.action.rdsLoginAttemptAction.loginAttributes.application<br>- service.action.rdsLoginAttemptAction.loginAttributes.failedLoginAttempts<br>- service.action.rdsLoginAttemptAction.loginAttributes.successfulLoginAttempts<br>- service.action.rdsLoginAttemptAction.loginAttributes.user<br>- service.action.rdsLoginAttemptAction.remoteIpDetails.city.cityName<br>- service.action.rdsLoginAttemptAction.remoteIpDetails.country.countryCode<br>- service.action.rdsLoginAttemptAction.remoteIpDetails.country.countryName<br>- service.action.rdsLoginAttemptAction.remoteIpDetails.geoLocation.lat<br>- service.action.rdsLoginAttemptAction.remoteIpDetails.geoLocation.lon<br>- service.action.rdsLoginAttemptAction.remoteIpDetails.ipAddressV4<br>- service.action.rdsLoginAttemptAction.remoteIpDetails.ipAddressV6<br>- service.action.rdsLoginAttemptAction.remoteIpDetails.organization.asn<br>- service.action.rdsLoginAttemptAction.remoteIpDetails.organization.asnOrg<br>- service.action.rdsLoginAttemptAction.remoteIpDetails.organization.isp<br>- service.action.rdsLoginAttemptAction.remoteIpDetails.organization.org<br>- service.additionalInfo.agentDetails.agentId<br>- service.additionalInfo.agentDetails.agentVersion<br>- service.additionalInfo.anomalies.anomalousAPIs<br>- service.additionalInfo.authenticationMethod<br>- service.additionalInfo.averagePacketSizeIn<br>- service.additionalInfo.averagePacketSizeOut<br>- service.additionalInfo.context<br>- service.additionalInfo.domain<br>- service.additionalInfo.inBytes<br>- service.additionalInfo.localNetworkInterfaceOwner<br>- service.additionalInfo.localPort<br>- service.additionalInfo.outBytes<br>- service.additionalInfo.packetsIn<br>- service.additionalInfo.packetsOut<br>- service.additionalInfo.policyArn<br>- service.additionalInfo.policyName<br>- service.additionalInfo.remotePort<br>- service.additionalInfo.sample<br>- service.additionalInfo.scannedPort<br>- service.additionalInfo.threatFileSha256<br>- service.additionalInfo.threatListName<br>- service.additionalInfo.threatName<br>- service.additionalInfo.totalBytesIn<br>- service.additionalInfo.totalBytesOut<br>- service.additionalInfo.type<br>- service.additionalInfo.unusual.asnOrg<br>- service.additionalInfo.unusual.port<br>- service.additionalInfo.unusualProtocol<br>- service.additionalInfo.userAgent.fullUserAgent<br>- service.additionalInfo.userAgent.userAgentCategory<br>- service.additionalInfo.value<br>- service.additionalInfo.vpcOwnerAccountId<br>- service.archived<br>- service.count<br>- service.detection.sequence.actors.id<br>- service.detection.sequence.actors.process.name<br>- service.detection.sequence.actors.process.path<br>- service.detection.sequence.actors.process.sha256<br>- service.detection.sequence.actors.session.createdTime<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- service.detection.sequence.actors.session.issuer<br>- service.detection.sequence.actors.session.mfaStatus<br>- service.detection.sequence.actors.session.uid<br>- service.detection.sequence.actors.user.account.account<br>- service.detection.sequence.actors.user.account.uid<br>- service.detection.sequence.actors.user.credentialUid<br>- service.detection.sequence.actors.user.name<br>- service.detection.sequence.actors.user.type<br>- service.detection.sequence.actors.user.uid<br>- service.detection.sequence.additionalSequenceTypes<br>- service.detection.sequence.description<br>- service.detection.sequence.endpoints.autonomousSystem.name<br>- service.detection.sequence.endpoints.autonomousSystem.number<br>- service.detection.sequence.endpoints.connection.direction<br>- service.detection.sequence.endpoints.domain<br>- service.detection.sequence.endpoints.id<br>- service.detection.sequence.endpoints.ip<br>- service.detection.sequence.endpoints.location.city<br>- service.detection.sequence.endpoints.location.country<br>- service.detection.sequence.endpoints.location.lat<br>- service.detection.sequence.endpoints.location.lon<br>- service.detection.sequence.endpoints.port<br>- service.detection.sequence.resources.accountId<br>- service.detection.sequence.resources.cloudPartition<br>- service.detection.sequence.resources.data.accessKey.principalId<br>- service.detection.sequence.resources.data.accessKey.userName<br>- service.detection.sequence.resources.data.accessKey.userType<br>- service.detection.sequence.resources.data.autoscalingAutoScalingGroup.ec2InstanceUids<br>- service.detection.sequence.resources.data.cloudformationStack.ec2InstanceUids<br>- service.detection.sequence.resources.data.container.image<br>- service.detection.sequence.resources.data.container.imageUid<br>- service.detection.sequence.resources.data.ec2Image.ec2InstanceUids<br>- service.detection.sequence.resources.data.ec2Instance.availabilityZone<br>- service.detection.sequence.resources.data.ec2Instance.ec2NetworkInterfaceUids<br>- service.detection.sequence.resources.data.ec2Instance.iamInstanceProfile.arn<br>- service.detection.sequence.resources.data.ec2Instance.iamInstanceProfile.id<br>- service.detection.sequence.resources.data.ec2Instance.imageDescription<br>- service.detection.sequence.resources.data.ec2Instance.instanceState<br>- service.detection.sequence.resources.data.ec2Instance.instanceType<br>- service.detection.sequence.resources.data.ec2Instance.outpostArn<br>- service.detection.sequence.resources.data.ec2Instance.platform<br>- service.detection.sequence.resources.data.ec2Instance.productCodes.productCodeId<br>- service.detection.sequence.resources.data.ec2Instance.productCodes.productCodeType<br>- service.detection.sequence.resources.data.ec2LaunchTemplate.ec2InstanceUids<br>- service.detection.sequence.resources.data.ec2LaunchTemplate.version<br>- service.detection.sequence.resources.data.ec2NetworkInterface.ipv6Addresses<br>- service.detection.sequence.resources.data.ec2NetworkInterface.privateIpAddresses.privateDnsName<br>- service.detection.sequence.resources.data.ec2NetworkInterface.privateIpAddresses.privateIpAddress<br>- service.detection.sequence.resources.data.ec2NetworkInterface.publicIp<br>- service.detection.sequence.resources.data.ec2NetworkInterface.securityGroups.groupId<br>- service.detection.sequence.resources.data.ec2NetworkInterface.securityGroups.groupName<br>- service.detection.sequence.resources.data.ec2NetworkInterface.subNetId<br>- service.detection.sequence.resources.data.ec2NetworkInterface.vpcId<br>- service.detection.sequence.resources.data.ec2Vpc.ec2InstanceUids<br>- service.detection.sequence.resources.data.ecsCluster.ec2InstanceUids<br>- service.detection.sequence.resources.data.ecsCluster.status<br>- service.detection.sequence.resources.data.ecsTask.containerUids<br>- service.detection.sequence.resources.data.ecsTask.createdAt<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- service.detection.sequence.resources.data.ecsTask.launchType<br>- service.detection.sequence.resources.data.ecsTask.taskDefinitionArn<br>- service.detection.sequence.resources.data.eksCluster.arn<br>- service.detection.sequence.resources.data.eksCluster.createdAt<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- service.detection.sequence.resources.data.eksCluster.ec2InstanceUids<br>- service.detection.sequence.resources.data.eksCluster.status<br>- service.detection.sequence.resources.data.eksCluster.vpcId<br>- service.detection.sequence.resources.data.iamInstanceProfile.ec2InstanceUids<br>- service.detection.sequence.resources.data.iamInstanceProfile.id<br>- service.detection.sequence.resources.data.kubernetesWorkload.containerUids<br>- service.detection.sequence.resources.data.kubernetesWorkload.namespace<br>- service.detection.sequence.resources.data.kubernetesWorkload.type<br>- service.detection.sequence.resources.data.s3Bucket.accountPublicAccess.publicAclAccess<br>- service.detection.sequence.resources.data.s3Bucket.accountPublicAccess.publicAclIgnoreBehavior<br>- service.detection.sequence.resources.data.s3Bucket.accountPublicAccess.publicBucketRestrictBehavior<br>- service.detection.sequence.resources.data.s3Bucket.accountPublicAccess.publicPolicyAccess<br>- service.detection.sequence.resources.data.s3Bucket.bucketPublicAccess.publicAclAccess<br>- service.detection.sequence.resources.data.s3Bucket.bucketPublicAccess.publicAclIgnoreBehavior<br>- service.detection.sequence.resources.data.s3Bucket.bucketPublicAccess.publicBucketRestrictBehavior<br>- service.detection.sequence.resources.data.s3Bucket.bucketPublicAccess.publicPolicyAccess<br>- service.detection.sequence.resources.data.s3Bucket.createdAt<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- service.detection.sequence.resources.data.s3Bucket.effectivePermission<br>- service.detection.sequence.resources.data.s3Bucket.encryptionKeyArn<br>- service.detection.sequence.resources.data.s3Bucket.encryptionType<br>- service.detection.sequence.resources.data.s3Bucket.ownerId<br>- service.detection.sequence.resources.data.s3Bucket.publicReadAccess<br>- service.detection.sequence.resources.data.s3Bucket.publicWriteAccess<br>- service.detection.sequence.resources.data.s3Bucket.s3ObjectUids<br>- service.detection.sequence.resources.data.s3Object.eTag<br>- service.detection.sequence.resources.data.s3Object.key<br>- service.detection.sequence.resources.data.s3Object.versionId<br>- service.detection.sequence.resources.name<br>- service.detection.sequence.resources.region<br>- service.detection.sequence.resources.resourceType<br>- service.detection.sequence.resources.service<br>- service.detection.sequence.resources.tags.key<br>- service.detection.sequence.resources.tags.value<br>- service.detection.sequence.resources.uid<br>- service.detection.sequence.sequenceIndicators.key<br>- service.detection.sequence.sequenceIndicators.title<br>- service.detection.sequence.sequenceIndicators.values<br>- service.detection.sequence.signals.actorIds<br>- service.detection.sequence.signals.count<br>- service.detection.sequence.signals.createdAt<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- service.detection.sequence.signals.description<br>- service.detection.sequence.signals.endpointIds<br>- service.detection.sequence.signals.firstSeenAt<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- service.detection.sequence.signals.lastSeenAt<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- service.detection.sequence.signals.name<br>- service.detection.sequence.signals.resourceUids<br>- service.detection.sequence.signals.severity<br>- service.detection.sequence.signals.signalIndicators.key<br>- service.detection.sequence.signals.signalIndicators.title<br>- service.detection.sequence.signals.signalIndicators.values<br>- service.detection.sequence.signals.type<br>- service.detection.sequence.signals.uid<br>- service.detection.sequence.signals.updatedAt<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- service.detection.sequence.uid<br>- service.detectorId<br>- service.ebsVolumeScanDetails.scanCompletedAt<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- service.ebsVolumeScanDetails.scanDetections.highestSeverityThreatDetails.count<br>- service.ebsVolumeScanDetails.scanDetections.highestSeverityThreatDetails.severity<br>- service.ebsVolumeScanDetails.scanDetections.highestSeverityThreatDetails.threatName<br>- service.ebsVolumeScanDetails.scanDetections.scannedItemCount.files<br>- service.ebsVolumeScanDetails.scanDetections.scannedItemCount.totalGb<br>- service.ebsVolumeScanDetails.scanDetections.scannedItemCount.volumes<br>- service.ebsVolumeScanDetails.scanDetections.threatDetectedByName.itemCount<br>- service.ebsVolumeScanDetails.scanDetections.threatDetectedByName.shortened<br>- service.ebsVolumeScanDetails.scanDetections.threatDetectedByName.threatNames.filePaths.fileName<br>- service.ebsVolumeScanDetails.scanDetections.threatDetectedByName.threatNames.filePaths.filePath<br>- service.ebsVolumeScanDetails.scanDetections.threatDetectedByName.threatNames.filePaths.hash<br>- service.ebsVolumeScanDetails.scanDetections.threatDetectedByName.threatNames.filePaths.volumeArn<br>- service.ebsVolumeScanDetails.scanDetections.threatDetectedByName.threatNames.itemCount<br>- service.ebsVolumeScanDetails.scanDetections.threatDetectedByName.threatNames.name<br>- service.ebsVolumeScanDetails.scanDetections.threatDetectedByName.threatNames.severity<br>- service.ebsVolumeScanDetails.scanDetections.threatDetectedByName.uniqueThreatNameCount<br>- service.ebsVolumeScanDetails.scanDetections.threatsDetectedItemCount.files<br>- service.ebsVolumeScanDetails.scanId<br>- service.ebsVolumeScanDetails.scanStartedAt<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- service.ebsVolumeScanDetails.scanType<br>- service.ebsVolumeScanDetails.sources<br>- service.ebsVolumeScanDetails.triggerFindingId<br>- service.eventFirstSeen<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- service.eventLastSeen<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- service.evidence.threatIntelligenceDetails.threatFileSha256<br>- service.evidence.threatIntelligenceDetails.threatListName<br>- service.evidence.threatIntelligenceDetails.threatNames<br>- service.featureName<br>- service.malwareScanDetails.scanCategory<br>- service.malwareScanDetails.scanConfiguration.incrementalScanDetails.baselineResourceArn<br>- service.malwareScanDetails.scanConfiguration.triggerType<br>- service.malwareScanDetails.scanId<br>- service.malwareScanDetails.scanType<br>- service.malwareScanDetails.threats.count<br>- service.malwareScanDetails.threats.hash<br>- service.malwareScanDetails.threats.itemDetails.additionalInfo.deviceName<br>- service.malwareScanDetails.threats.itemDetails.additionalInfo.versionId<br>- service.malwareScanDetails.threats.itemDetails.hash<br>- service.malwareScanDetails.threats.itemDetails.itemPath<br>- service.malwareScanDetails.threats.itemDetails.resourceArn<br>- service.malwareScanDetails.threats.itemPaths.hash<br>- service.malwareScanDetails.threats.itemPaths.nestedItemPath<br>- service.malwareScanDetails.threats.name<br>- service.malwareScanDetails.threats.source<br>- service.malwareScanDetails.uniqueThreatCount<br>- service.resourceRole<br>- service.runtimeDetails.context.addressFamily<br>- service.runtimeDetails.context.commandLineExample<br>- service.runtimeDetails.context.fileOperation<br>- service.runtimeDetails.context.filePath<br>- service.runtimeDetails.context.fileSystemType<br>- service.runtimeDetails.context.flags<br>- service.runtimeDetails.context.ianaProtocolNumber<br>- service.runtimeDetails.context.ldPreloadValue<br>- service.runtimeDetails.context.libraryPath<br>- service.runtimeDetails.context.memoryRegions<br>- service.runtimeDetails.context.modifiedAt<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- service.runtimeDetails.context.modifyingProcess.euid<br>- service.runtimeDetails.context.modifyingProcess.executablePath<br>- service.runtimeDetails.context.modifyingProcess.executableSha256<br>- service.runtimeDetails.context.modifyingProcess.lineage.euid<br>- service.runtimeDetails.context.modifyingProcess.lineage.executablePath<br>- service.runtimeDetails.context.modifyingProcess.lineage.name<br>- service.runtimeDetails.context.modifyingProcess.lineage.namespacePid<br>- service.runtimeDetails.context.modifyingProcess.lineage.parentUuid<br>- service.runtimeDetails.context.modifyingProcess.lineage.pid<br>- service.runtimeDetails.context.modifyingProcess.lineage.startTime<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- service.runtimeDetails.context.modifyingProcess.lineage.userId<br>- service.runtimeDetails.context.modifyingProcess.lineage.uuid<br>- service.runtimeDetails.context.modifyingProcess.name<br>- service.runtimeDetails.context.modifyingProcess.namespacePid<br>- service.runtimeDetails.context.modifyingProcess.parentUuid<br>- service.runtimeDetails.context.modifyingProcess.pid<br>- service.runtimeDetails.context.modifyingProcess.pwd<br>- service.runtimeDetails.context.modifyingProcess.startTime<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- service.runtimeDetails.context.modifyingProcess.user<br>- service.runtimeDetails.context.modifyingProcess.userId<br>- service.runtimeDetails.context.modifyingProcess.uuid<br>- service.runtimeDetails.context.moduleFilePath<br>- service.runtimeDetails.context.moduleName<br>- service.runtimeDetails.context.moduleSha256<br>- service.runtimeDetails.context.mountSource<br>- service.runtimeDetails.context.mountTarget<br>- service.runtimeDetails.context.relatedFilePaths<br>- service.runtimeDetails.context.releaseAgentPath<br>- service.runtimeDetails.context.runcBinaryPath<br>- service.runtimeDetails.context.scriptPath<br>- service.runtimeDetails.context.serviceName<br>- service.runtimeDetails.context.shellHistoryFilePath<br>- service.runtimeDetails.context.socketPath<br>- service.runtimeDetails.context.targetProcess.euid<br>- service.runtimeDetails.context.targetProcess.executablePath<br>- service.runtimeDetails.context.targetProcess.executableSha256<br>- service.runtimeDetails.context.targetProcess.lineage.euid<br>- service.runtimeDetails.context.targetProcess.lineage.executablePath<br>- service.runtimeDetails.context.targetProcess.lineage.name<br>- service.runtimeDetails.context.targetProcess.lineage.namespacePid<br>- service.runtimeDetails.context.targetProcess.lineage.parentUuid<br>- service.runtimeDetails.context.targetProcess.lineage.pid<br>- service.runtimeDetails.context.targetProcess.lineage.startTime<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- service.runtimeDetails.context.targetProcess.lineage.userId<br>- service.runtimeDetails.context.targetProcess.lineage.uuid<br>- service.runtimeDetails.context.targetProcess.name<br>- service.runtimeDetails.context.targetProcess.namespacePid<br>- service.runtimeDetails.context.targetProcess.parentUuid<br>- service.runtimeDetails.context.targetProcess.pid<br>- service.runtimeDetails.context.targetProcess.pwd<br>- service.runtimeDetails.context.targetProcess.startTime<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- service.runtimeDetails.context.targetProcess.user<br>- service.runtimeDetails.context.targetProcess.userId<br>- service.runtimeDetails.context.targetProcess.uuid<br>- service.runtimeDetails.context.threatFilePath<br>- service.runtimeDetails.context.toolCategory<br>- service.runtimeDetails.context.toolName<br>- service.runtimeDetails.process.euid<br>- service.runtimeDetails.process.executablePath<br>- service.runtimeDetails.process.executableSha256<br>- service.runtimeDetails.process.lineage.euid<br>- service.runtimeDetails.process.lineage.executablePath<br>- service.runtimeDetails.process.lineage.name<br>- service.runtimeDetails.process.lineage.namespacePid<br>- service.runtimeDetails.process.lineage.parentUuid<br>- service.runtimeDetails.process.lineage.pid<br>- service.runtimeDetails.process.lineage.startTime<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- service.runtimeDetails.process.lineage.userId<br>- service.runtimeDetails.process.lineage.uuid<br>- service.runtimeDetails.process.name<br>- service.runtimeDetails.process.namespacePid<br>- service.runtimeDetails.process.parentUuid<br>- service.runtimeDetails.process.pid<br>- service.runtimeDetails.process.pwd<br>- service.runtimeDetails.process.startTime<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000<br>- service.runtimeDetails.process.user<br>- service.runtimeDetails.process.userId<br>- service.runtimeDetails.process.uuid<br>- service.serviceName<br>- service.userFeedback<br>- severity<br>To configure severity based filters, use the following for the [FindingCriteria](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_FindingCriteria.html) condition:<br>- Low: `["1", "2", "3"]`<br>- Medium: `["4", "5", "6"]`<br>- High: `["7", "8"]`<br>- Critical: `["9", "10"]`<br>For more information, see [Findings severity levels](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_findings-severity.html) in the Amazon GuardDuty User Guide.<br>- type<br>- updatedAt<br>Type: Timestamp in Unix Epoch millisecond format. Ex: 1486685375000 |

Response (`UpdateFilterResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 3..64 | The name of the filter. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `UpdateFindingsFeedback`

- Marks the specified GuardDuty findings as useful or not useful.
- HTTP: `POST /detector/{DetectorId}/findings/feedback` (success 200)
- CLI: `aws guardduty update-findings-feedback`
- boto3: `update_findings_feedback` (client `guardduty`)
- IAM actions: `guardduty:UpdateFindingsFeedback`

Request (`UpdateFindingsFeedbackRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The ID of the detector that is associated with the findings for which you want to update the feedback.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `FindingIds` | list<string> | body | yes | length 0..50 | The IDs of the findings that you want to mark as useful or not useful. |
| `Feedback` | [Feedback](shapes-1.md#feedback) | body | yes |  | The feedback for the finding. |
| `Comments` | string | body | no | sensitive | Additional feedback about the GuardDuty findings. |

Response (`UpdateFindingsFeedbackResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `UpdateIPSet`

- Updates the IPSet specified by the IPSet ID.
- HTTP: `POST /detector/{DetectorId}/ipset/{IpSetId}` (success 200)
- CLI: `aws guardduty update-ip-set`
- boto3: `update_ip_set` (client `guardduty`)
- IAM actions: `guardduty:UpdateIPSet`

Request (`UpdateIPSetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The detectorID that specifies the GuardDuty service whose IPSet you want to update.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `IpSetId` | string | uri | yes |  | The unique ID that specifies the IPSet that you want to update. |
| `Name` | string | body | no | length 1..300 | The unique ID that specifies the IPSet that you want to update. |
| `Location` | string | body | no | length 1..300 | The updated URI of the file that contains the IPSet. |
| `Activate` | boolean | body | no |  | The updated Boolean value that specifies whether the IPSet is active or not. |
| `ExpectedBucketOwner` | string | body | no | length 12..12 | The Amazon Web Services account ID that owns the Amazon S3 bucket specified in the location parameter. |

Response (`UpdateIPSetResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `UpdateMalwareProtectionPlan`

- Updates an existing Malware Protection plan resource.
- HTTP: `PATCH /malware-protection-plan/{MalwareProtectionPlanId}` (success 200)
- CLI: `aws guardduty update-malware-protection-plan`
- boto3: `update_malware_protection_plan` (client `guardduty`)
- IAM actions: `guardduty:UpdateMalwareProtectionPlan`, `iam:PassRole`

Request (`UpdateMalwareProtectionPlanRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MalwareProtectionPlanId` | string | uri | yes |  | A unique identifier associated with the Malware Protection plan. |
| `Role` | string | body | no |  | Amazon Resource Name (ARN) of the IAM role with permissions to scan and add tags to the associated protected resource. |
| `Actions` | [MalwareProtectionPlanActions](shapes-2.md#malwareprotectionplanactions) | body | no |  | Information about whether the tags will be added to the S3 object after scanning. |
| `ProtectedResource` | [UpdateProtectedResource](shapes-4.md#updateprotectedresource) | body | no |  | Information about the protected resource that is associated with the created Malware Protection plan. Presently, `S3Bucket` is the only supported protected resource. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception), [`ResourceNotFoundException`](shapes-3.md#resourcenotfoundexception)

### `UpdateMalwareScanSettings`

- Updates the malware scan settings.<br>There might be regional differences because some data sources might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more information, see [Regions and endpoints](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_regions.html).
- HTTP: `POST /detector/{DetectorId}/malware-scan-settings` (success 200)
- CLI: `aws guardduty update-malware-scan-settings`
- boto3: `update_malware_scan_settings` (client `guardduty`)
- IAM actions: `guardduty:UpdateMalwareScanSettings`

Request (`UpdateMalwareScanSettingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the detector that specifies the GuardDuty service where you want to update scan settings.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `ScanResourceCriteria` | [ScanResourceCriteria](shapes-3.md#scanresourcecriteria) | body | no |  | Represents the criteria to be used in the filter for selecting resources to scan. |
| `EbsSnapshotPreservation` | [EbsSnapshotPreservation](shapes-1.md#ebssnapshotpreservation) | body | no |  | An enum value representing possible snapshot preservation settings. |

Response (`UpdateMalwareScanSettingsResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `UpdateMemberDetectors`

- Contains information on member accounts to be updated.<br>Specifying both EKS Runtime Monitoring (`EKS_RUNTIME_MONITORING`) and Runtime Monitoring (`RUNTIME_MONITORING`) will cause an error. You can add only one of these two features because Runtime Monitoring already includes the threat detection for Amazon EKS resources. For more information, see [Runtime Monitoring](https://docs.aws.amazon.com/guardduty/latest/ug/runtime-monitoring.html).<br>There might be regional differences because some data sources might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more information, see [Regions and endpoints](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_regions.html).
- HTTP: `POST /detector/{DetectorId}/member/detector/update` (success 200)
- CLI: `aws guardduty update-member-detectors`
- boto3: `update_member_detectors` (client `guardduty`)
- IAM actions: `guardduty:UpdateMemberDetectors`

Request (`UpdateMemberDetectorsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The detector ID of the administrator account.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `AccountIds` | list<string> | body | yes | length 1..50 | A list of member account IDs to be updated. |
| `DataSources` | [DataSourceConfigurations](shapes-3.md#datasourceconfigurations) | body | no | deprecated: This parameter is deprecated, use Features instead | Describes which data sources will be updated. |
| `Features` | list<[MemberFeaturesConfiguration](shapes-2.md#memberfeaturesconfiguration)> | body | no |  | A list of features that will be updated for the specified member accounts. |

Response (`UpdateMemberDetectorsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `UnprocessedAccounts` | list<[UnprocessedAccount](shapes-4.md#unprocessedaccount)> | body | length 0..50 | A list of member account IDs that were unable to be processed along with an explanation for why they were not processed. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `UpdateOrganizationConfiguration`

- Configures the delegated administrator account with the provided values. You must provide a value for either `autoEnableOrganizationMembers` or `autoEnable`, but not both.<br>Specifying both EKS Runtime Monitoring (`EKS_RUNTIME_MONITORING`) and Runtime Monitoring (`RUNTIME_MONITORING`) will cause an error. You can add only one of these two features because Runtime Monitoring already includes the threat detection for Amazon EKS resources. For more information, see [Runtime Monitoring](https://docs.aws.amazon.com/guardduty/latest/ug/runtime-monitoring.html).<br>There might be regional differences because some data sources might not be available in all the Amazon Web Services Regions where GuardDuty is presently supported. For more information, see [Regions and endpoints](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_regions.html).
- HTTP: `POST /detector/{DetectorId}/admin` (success 200)
- CLI: `aws guardduty update-organization-configuration`
- boto3: `update_organization_configuration` (client `guardduty`)
- IAM actions: `guardduty:UpdateOrganizationConfiguration`

Request (`UpdateOrganizationConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The ID of the detector that configures the delegated administrator.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `AutoEnable` | boolean | body | no | deprecated: This field is deprecated, use AutoEnableOrganizationMembers instead | Represents whether to automatically enable member accounts in the organization. This applies to only new member accounts, not the existing member accounts. When a new account joins the organization, the chosen features will be enabled for them by default.<br>Even though this is still supported, we recommend using `AutoEnableOrganizationMembers` to achieve the similar results. You must provide a value for either `autoEnableOrganizationMembers` or `autoEnable`. |
| `DataSources` | [OrganizationDataSourceConfigurations](shapes-3.md#organizationdatasourceconfigurations) | body | no | deprecated: This parameter is deprecated, use Features instead | Describes which data sources will be updated. |
| `Features` | list<[OrganizationFeatureConfiguration](shapes-3.md#organizationfeatureconfiguration)> | body | no |  | A list of features that will be configured for the organization. |
| `AutoEnableOrganizationMembers` | [AutoEnableMembers](shapes-1.md#autoenablemembers) | body | no |  | Indicates the auto-enablement configuration of GuardDuty for the member accounts in the organization. You must provide a value for either `autoEnableOrganizationMembers` or `autoEnable`.<br>Use one of the following configuration values for `autoEnableOrganizationMembers`:<br>- `NEW`: Indicates that when a new account joins the organization, they will have GuardDuty enabled automatically.<br>- `ALL`: Indicates that all accounts in the organization have GuardDuty enabled automatically. This includes `NEW` accounts that join the organization and accounts that may have been suspended or removed from the organization in GuardDuty.<br>It may take up to 24 hours to update the configuration for all the member accounts.<br>- `NONE`: Indicates that GuardDuty will not be automatically enabled for any account in the organization. The administrator must manage GuardDuty for each account in the organization individually.<br>When you update the auto-enable setting from `ALL` or `NEW` to `NONE`, this action doesn't disable the corresponding option for your existing accounts. This configuration will apply to the new accounts that join the organization. After you update the auto-enable settings, no new account will have the corresponding option as enabled. |

Response (`UpdateOrganizationConfigurationResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `UpdatePublishingDestination`

- Updates information about the publishing destination specified by the `destinationId`.
- HTTP: `POST /detector/{DetectorId}/publishingDestination/{DestinationId}` (success 200)
- CLI: `aws guardduty update-publishing-destination`
- boto3: `update_publishing_destination` (client `guardduty`)
- IAM actions: `guardduty:UpdatePublishingDestination`

Request (`UpdatePublishingDestinationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The ID of the detector associated with the publishing destinations to update.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `DestinationId` | string | uri | yes |  | The ID of the publishing destination to update. |
| `DestinationProperties` | [DestinationProperties](shapes-1.md#destinationproperties) | body | no |  | A `DestinationProperties` object that includes the `DestinationArn` and `KmsKeyArn` of the publishing destination. |

Response (`UpdatePublishingDestinationResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `UpdateThreatEntitySet`

- Updates the threat entity set associated with the specified `threatEntitySetId`.
- HTTP: `POST /detector/{DetectorId}/threatentityset/{ThreatEntitySetId}` (success 200)
- CLI: `aws guardduty update-threat-entity-set`
- boto3: `update_threat_entity_set` (client `guardduty`)
- IAM actions: `guardduty:UpdateThreatEntitySet`

Request (`UpdateThreatEntitySetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the GuardDuty detector associated with the threat entity set that you want to update.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `ThreatEntitySetId` | string | uri | yes |  | The ID returned by GuardDuty after updating the threat entity set resource. |
| `Name` | string | body | no | length 1..300 | A user-friendly name to identify the trusted entity set.<br>The name of your list can include lowercase letters, uppercase letters, numbers, dash (-), and underscore (\_). |
| `Location` | string | body | no | length 1..300 | The URI of the file that contains the trusted entity set. |
| `ExpectedBucketOwner` | string | body | no | length 12..12; pattern `^[0-9]+$` | The Amazon Web Services account ID that owns the Amazon S3 bucket specified in the location parameter. |
| `Activate` | boolean | body | no |  | A boolean value that indicates whether GuardDuty is to start using this updated threat entity set. After you update an entity set, you will need to activate it again. It might take up to 15 minutes for the updated entity set to be effective. |

Response (`UpdateThreatEntitySetResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `UpdateThreatIntelSet`

- Updates the ThreatIntelSet specified by the ThreatIntelSet ID.
- HTTP: `POST /detector/{DetectorId}/threatintelset/{ThreatIntelSetId}` (success 200)
- CLI: `aws guardduty update-threat-intel-set`
- boto3: `update_threat_intel_set` (client `guardduty`)
- IAM actions: `guardduty:UpdateThreatIntelSet`

Request (`UpdateThreatIntelSetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The detectorID that specifies the GuardDuty service whose ThreatIntelSet you want to update.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `ThreatIntelSetId` | string | uri | yes |  | The unique ID that specifies the ThreatIntelSet that you want to update. |
| `Name` | string | body | no | length 1..300 | The unique ID that specifies the ThreatIntelSet that you want to update. |
| `Location` | string | body | no | length 1..300 | The updated URI of the file that contains the ThreateIntelSet. |
| `Activate` | boolean | body | no |  | The updated Boolean value that specifies whether the ThreateIntelSet is active or not. |
| `ExpectedBucketOwner` | string | body | no | length 12..12 | The Amazon Web Services account ID that owns the Amazon S3 bucket specified in the location parameter. |

Response (`UpdateThreatIntelSetResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

### `UpdateTrustedEntitySet`

- Updates the trusted entity set associated with the specified `trustedEntitySetId`.
- HTTP: `POST /detector/{DetectorId}/trustedentityset/{TrustedEntitySetId}` (success 200)
- CLI: `aws guardduty update-trusted-entity-set`
- boto3: `update_trusted_entity_set` (client `guardduty`)
- IAM actions: `guardduty:UpdateTrustedEntitySet`

Request (`UpdateTrustedEntitySetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DetectorId` | string | uri | yes | length 1..300 | The unique ID of the GuardDuty detector associated with the threat entity set that you want to update.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `TrustedEntitySetId` | string | uri | yes |  | The ID returned by GuardDuty after updating the trusted entity set resource. |
| `Name` | string | body | no | length 1..300 | A user-friendly name to identify the trusted entity set.<br>The name of your list can include lowercase letters, uppercase letters, numbers, dash (-), and underscore (\_). |
| `Location` | string | body | no | length 1..300 | The URI of the file that contains the trusted entity set. |
| `ExpectedBucketOwner` | string | body | no | length 12..12; pattern `^[0-9]+$` | The Amazon Web Services account ID that owns the Amazon S3 bucket specified in the location parameter. |
| `Activate` | boolean | body | no |  | A boolean value that indicates whether GuardDuty is to start using this updated trusted entity set. After you update an entity set, you will need to activate it again. It might take up to 15 minutes for the updated entity set to be effective. |

Response (`UpdateTrustedEntitySetResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerErrorException`](shapes-2.md#internalservererrorexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/guardduty/service/2017-11-28/guardduty-2017-11-28.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: input members of the operation `UpdateDetector`: `DataSources` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This parameter is deprecated, use Features instead").
- Deprecated: input members of the operation `UpdateMemberDetectors`: `DataSources` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This parameter is deprecated, use Features instead").
- Deprecated: input members of the operation `UpdateOrganizationConfiguration`: `AutoEnable` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This field is deprecated, use AutoEnableOrganizationMembers instead"); `DataSources` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This parameter is deprecated, use Features instead").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_guardduty.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/guardduty/2017-11-28/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/guardduty/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
