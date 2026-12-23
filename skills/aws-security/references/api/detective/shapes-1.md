---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/detective/service/2018-10-26/detective-2018-10-26.json
---

# Amazon Detective data types (detective)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `detective`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/detective/service/2018-10-26/detective-2018-10-26.json#L3850-L3860 (shape `Reason`, lines 3850-3860 of the model file, verbatim):

```json
    "com.amazonaws.detective#Reason": {
      "type": "enum",
      "members": {
        "AWS_THREAT_INTELLIGENCE": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "AWS_THREAT_INTELLIGENCE"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- The request issuer does not have permission to access this resource or perform this operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `ErrorCode` | [ErrorCode](shapes-1.md#errorcode) | no |  | The SDK default error code associated with the access denied exception. |
| `ErrorCodeReason` | string | no |  | The SDK default explanation of why access was denied. |
| `SubErrorCode` | [ErrorCode](shapes-1.md#errorcode) | no |  | The error code associated with the access denied exception. |
| `SubErrorCodeReason` | string | no |  | An explanation of why access was denied. |

### Account

- Kind: structure
- An Amazon Web Services account that is the administrator account of or a member of a behavior graph.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | length 12..12; pattern `^[0-9]+$` | The account identifier of the Amazon Web Services account. |
| `EmailAddress` | string | yes | length 1..64; pattern `^.+@(?:(?:(?!-)[A-Za-z0-9-]{1,62})?[A-Za-z0-9]{1}\.)+[A-Za-z]{2,63}$`; sensitive | The Amazon Web Services account root user email address for the Amazon Web Services account. |

### Administrator

- Kind: structure
- Information about the Detective administrator account for an organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no | length 12..12; pattern `^[0-9]+$` | The Amazon Web Services account identifier of the Detective administrator account for the organization. |
| `GraphArn` | string | no | pattern `^arn:aws[-\w]{0,10}?:detective:[-\w]{2,20}?:\d{12}?:graph:[abcdef\d]{32}?$` | The ARN of the organization behavior graph. |
| `DelegationTime` | timestamp | no |  | The date and time when the Detective administrator account was enabled. The value is an ISO8601 formatted string. For example, `2021-08-18T16:35:56.284Z`. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request attempted an invalid action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DatasourcePackage

- Kind: enum

| Value | Description |
|---|---|
| `DETECTIVE_CORE` |  |
| `EKS_AUDIT` |  |
| `ASFF_SECURITYHUB_FINDING` |  |

### DatasourcePackageIngestDetail

- Kind: structure
- Details about the data source packages ingested by your behavior graph.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatasourcePackageIngestState` | [DatasourcePackageIngestState](shapes-1.md#datasourcepackageingeststate) | no |  | Details on which data source packages are ingested for a member account. |
| `LastIngestStateChange` | map<[DatasourcePackageIngestState](shapes-1.md#datasourcepackageingeststate), [TimestampForCollection](shapes-1.md#timestampforcollection)> | no |  | The date a data source package was enabled for this account |

### DatasourcePackageIngestState

- Kind: enum

| Value | Description |
|---|---|
| `STARTED` |  |
| `STOPPED` |  |
| `DISABLED` |  |

### DatasourcePackageUsageInfo

- Kind: structure
- Information on the usage of a data source package in the behavior graph.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VolumeUsageInBytes` | long | no |  | Total volume of data in bytes per day ingested for a given data source package. |
| `VolumeUsageUpdateTime` | timestamp | no |  | The data and time when the member account data volume was last updated. The value is an ISO8601 formatted string. For example, `2021-08-18T16:35:56.284Z`. |

### DateFilter

- Kind: structure
- Contains details on the time range used to filter data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartInclusive` | timestamp | yes |  | A timestamp representing the start of the time period from when data is filtered, including the start date. |
| `EndInclusive` | timestamp | yes |  | A timestamp representing the end date of the time period until when data is filtered, including the end date. |

### EntityType

- Kind: enum

| Value | Description |
|---|---|
| `IAM_ROLE` |  |
| `IAM_USER` |  |

### ErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `INVALID_GRAPH_ARN` |  |
| `INVALID_REQUEST_BODY` |  |
| `INTERNAL_ERROR` |  |

### Field

- Kind: enum

| Value | Description |
|---|---|
| `SEVERITY` |  |
| `STATUS` |  |
| `CREATED_TIME` |  |

### FilterCriteria

- Kind: structure
- Details on the criteria used to define the filter for investigation results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Severity` | [StringFilter](shapes-1.md#stringfilter) | no |  | Filter the investigation results based on the severity. |
| `Status` | [StringFilter](shapes-1.md#stringfilter) | no |  | Filter the investigation results based on the status. |
| `State` | [StringFilter](shapes-1.md#stringfilter) | no |  | Filter the investigation results based on the state. |
| `EntityArn` | [StringFilter](shapes-1.md#stringfilter) | no |  | Filter the investigation results based on the Amazon Resource Name (ARN) of the entity. |
| `CreatedTime` | [DateFilter](shapes-1.md#datefilter) | no |  | Filter the investigation results based on when the investigation was created. |

### FlaggedIpAddressDetail

- Kind: structure
- Contains information on suspicious IP addresses identified as indicators of compromise. This indicator is derived from Amazon Web Services threat intelligence.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IpAddress` | string | no |  | IP address of the suspicious entity. |
| `Reason` | [Reason](shapes-1.md#reason) | no |  | Details the reason the IP address was flagged as suspicious. |

### Graph

- Kind: structure
- A behavior graph in Detective.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | pattern `^arn:aws[-\w]{0,10}?:detective:[-\w]{2,20}?:\d{12}?:graph:[abcdef\d]{32}?$` | The ARN of the behavior graph. |
| `CreatedTime` | timestamp | no |  | The date and time that the behavior graph was created. The value is an ISO8601 formatted string. For example, `2021-08-18T16:35:56.284Z`. |

### ImpossibleTravelDetail

- Kind: structure
- Contains information on unusual and impossible travel in an account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartingIpAddress` | string | no |  | IP address where the resource was first used in the impossible travel. |
| `EndingIpAddress` | string | no |  | IP address where the resource was last used in the impossible travel. |
| `StartingLocation` | string | no |  | Location where the resource was first used in the impossible travel. |
| `EndingLocation` | string | no |  | Location where the resource was last used in the impossible travel. |
| `HourlyTimeDelta` | integer | no |  | Returns the time difference between the first and last timestamp the resource was used. |

### Indicator

- Kind: structure
- Detective investigations triages indicators of compromises such as a finding and surfaces only the most critical and suspicious issues, so you can focus on high-level investigations. An `Indicator` lets you determine if an Amazon Web Services resource is involved in unusual activity that could indicate malicious behavior and its impact.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndicatorType` | [IndicatorType](shapes-1.md#indicatortype) | no |  | The type of indicator. |
| `IndicatorDetail` | [IndicatorDetail](shapes-1.md#indicatordetail) | no |  | Details about the indicators of compromise that are used to determine if a resource is involved in a security incident. An indicator of compromise (IOC) is an artifact observed in or on a network, system, or environment that can (with a high level of confidence) identify malicious activity or a security incident. |

### IndicatorDetail

- Kind: structure
- Details about the indicators of compromise which are used to determine if a resource is involved in a security incident. An indicator of compromise (IOC) is an artifact observed in or on a network, system, or environment that can (with a high level of confidence) identify malicious activity or a security incident. For the list of indicators of compromise that are generated by Detective investigations, see [Detective investigations](https://docs.aws.amazon.com/detective/latest/userguide/detective-investigation-about.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TTPsObservedDetail` | [TTPsObservedDetail](shapes-1.md#ttpsobserveddetail) | no |  | Details about the indicator of compromise. |
| `ImpossibleTravelDetail` | [ImpossibleTravelDetail](shapes-1.md#impossibletraveldetail) | no |  | Identifies unusual and impossible user activity for an account. |
| `FlaggedIpAddressDetail` | [FlaggedIpAddressDetail](shapes-1.md#flaggedipaddressdetail) | no |  | Suspicious IP addresses that are flagged, which indicates critical or severe threats based on threat intelligence by Detective. This indicator is derived from Amazon Web Services threat intelligence. |
| `NewGeolocationDetail` | [NewGeolocationDetail](shapes-1.md#newgeolocationdetail) | no |  | Contains details about the new geographic location. |
| `NewAsoDetail` | [NewAsoDetail](shapes-1.md#newasodetail) | no |  | Contains details about the new Autonomous System Organization (ASO). |
| `NewUserAgentDetail` | [NewUserAgentDetail](shapes-1.md#newuseragentdetail) | no |  | Contains details about the new user agent. |
| `RelatedFindingDetail` | [RelatedFindingDetail](shapes-1.md#relatedfindingdetail) | no |  | Contains details about related findings. |
| `RelatedFindingGroupDetail` | [RelatedFindingGroupDetail](shapes-1.md#relatedfindinggroupdetail) | no |  | Contains details about related finding groups. |

### IndicatorType

- Kind: enum

| Value | Description |
|---|---|
| `TTP_OBSERVED` |  |
| `IMPOSSIBLE_TRAVEL` |  |
| `FLAGGED_IP_ADDRESS` |  |
| `NEW_GEOLOCATION` |  |
| `NEW_ASO` |  |
| `NEW_USER_AGENT` |  |
| `RELATED_FINDING` |  |
| `RELATED_FINDING_GROUP` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The request was valid but failed because of a problem with the service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvestigationDetail

- Kind: structure
- Details about the investigation related to a potential security event identified by Detective.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InvestigationId` | string | no | length 21..21; pattern `^[0-9]+$` | The investigation ID of the investigation report. |
| `Severity` | [Severity](shapes-1.md#severity) | no |  | Severity based on the likelihood and impact of the indicators of compromise discovered in the investigation. |
| `Status` | [Status](shapes-1.md#status) | no |  | Status based on the completion status of the investigation. |
| `State` | [State](shapes-1.md#state) | no |  | The current state of the investigation. An archived investigation indicates you have completed reviewing the investigation. |
| `CreatedTime` | timestamp | no |  | The time stamp of the creation time of the investigation report. The value is an UTC ISO8601 formatted string. For example, `2021-08-18T16:35:56.284Z`. |
| `EntityArn` | string | no | pattern `^arn:` | The unique Amazon Resource Name (ARN) of the IAM user and IAM role. |
| `EntityType` | [EntityType](shapes-1.md#entitytype) | no |  | Type of entity. For example, Amazon Web Services accounts, such as IAM user and role. |

### InvitationType

- Kind: enum

| Value | Description |
|---|---|
| `INVITATION` |  |
| `ORGANIZATION` |  |

### MemberDetail

- Kind: structure
- Details about a member account in a behavior graph.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no | length 12..12; pattern `^[0-9]+$` | The Amazon Web Services account identifier for the member account. |
| `EmailAddress` | string | no | length 1..64; pattern `^.+@(?:(?:(?!-)[A-Za-z0-9-]{1,62})?[A-Za-z0-9]{1}\.)+[A-Za-z]{2,63}$`; sensitive | The Amazon Web Services account root user email address for the member account. |
| `GraphArn` | string | no | pattern `^arn:aws[-\w]{0,10}?:detective:[-\w]{2,20}?:\d{12}?:graph:[abcdef\d]{32}?$` | The ARN of the behavior graph. |
| `MasterId` | string | no | length 12..12; pattern `^[0-9]+$`; deprecated: This property is deprecated. Use AdministratorId instead. | The Amazon Web Services account identifier of the administrator account for the behavior graph. |
| `AdministratorId` | string | no | length 12..12; pattern `^[0-9]+$` | The Amazon Web Services account identifier of the administrator account for the behavior graph. |
| `Status` | [MemberStatus](shapes-1.md#memberstatus) | no |  | The current membership status of the member account. The status can have one of the following values:<br>- `INVITED` - For invited accounts only. Indicates that the member was sent an invitation but has not yet responded.<br>- `VERIFICATION_IN_PROGRESS` - For invited accounts only, indicates that Detective is verifying that the account identifier and email address provided for the member account match. If they do match, then Detective sends the invitation. If the email address and account identifier don't match, then the member cannot be added to the behavior graph.<br>For organization accounts in the organization behavior graph, indicates that Detective is verifying that the account belongs to the organization.<br>- `VERIFICATION_FAILED` - For invited accounts only. Indicates that the account and email address provided for the member account do not match, and Detective did not send an invitation to the account.<br>- `ENABLED` - Indicates that the member account currently contributes data to the behavior graph. For invited accounts, the member account accepted the invitation. For organization accounts in the organization behavior graph, the Detective administrator account enabled the organization account as a member account.<br>- `ACCEPTED_BUT_DISABLED` - The account accepted the invitation, or was enabled by the Detective administrator account, but is prevented from contributing data to the behavior graph. `DisabledReason` provides the reason why the member account is not enabled.<br>Invited accounts that declined an invitation or that were removed from the behavior graph are not included. In the organization behavior graph, organization accounts that the Detective administrator account did not enable are not included. |
| `DisabledReason` | [MemberDisabledReason](shapes-1.md#memberdisabledreason) | no |  | For member accounts with a status of `ACCEPTED_BUT_DISABLED`, the reason that the member account is not enabled.<br>The reason can have one of the following values:<br>- `VOLUME_TOO_HIGH` - Indicates that adding the member account would cause the data volume for the behavior graph to be too high.<br>- `VOLUME_UNKNOWN` - Indicates that Detective is unable to verify the data volume for the member account. This is usually because the member account is not enrolled in Amazon GuardDuty. |
| `InvitedTime` | timestamp | no |  | For invited accounts, the date and time that Detective sent the invitation to the account. The value is an ISO8601 formatted string. For example, `2021-08-18T16:35:56.284Z`. |
| `UpdatedTime` | timestamp | no |  | The date and time that the member account was last updated. The value is an ISO8601 formatted string. For example, `2021-08-18T16:35:56.284Z`. |
| `VolumeUsageInBytes` | long | no | deprecated: This property is deprecated. Use VolumeUsageByDatasourcePackage instead. | The data volume in bytes per day for the member account. |
| `VolumeUsageUpdatedTime` | timestamp | no | deprecated: This property is deprecated. Use VolumeUsageByDatasourcePackage instead. | The data and time when the member account data volume was last updated. The value is an ISO8601 formatted string. For example, `2021-08-18T16:35:56.284Z`. |
| `PercentOfGraphUtilization` | double | no | deprecated: This property is deprecated. Use VolumeUsageByDatasourcePackage instead. | The member account data volume as a percentage of the maximum allowed data volume. 0 indicates 0 percent, and 100 indicates 100 percent.<br>Note that this is not the percentage of the behavior graph data volume.<br>For example, the data volume for the behavior graph is 80 GB per day. The maximum data volume is 160 GB per day. If the data volume for the member account is 40 GB per day, then `PercentOfGraphUtilization` is 25. It represents 25% of the maximum allowed data volume. |
| `PercentOfGraphUtilizationUpdatedTime` | timestamp | no | deprecated: This property is deprecated. Use VolumeUsageByDatasourcePackage instead. | The date and time when the graph utilization percentage was last updated. The value is an ISO8601 formatted string. For example, `2021-08-18T16:35:56.284Z`. |
| `InvitationType` | [InvitationType](shapes-1.md#invitationtype) | no |  | The type of behavior graph membership.<br>For an organization account in the organization behavior graph, the type is `ORGANIZATION`.<br>For an account that was invited to a behavior graph, the type is `INVITATION`. |
| `VolumeUsageByDatasourcePackage` | map<[DatasourcePackage](shapes-1.md#datasourcepackage), [DatasourcePackageUsageInfo](shapes-1.md#datasourcepackageusageinfo)> | no |  | Details on the volume of usage for each data source package in a behavior graph. |
| `DatasourcePackageIngestStates` | map<[DatasourcePackage](shapes-1.md#datasourcepackage), [DatasourcePackageIngestState](shapes-1.md#datasourcepackageingeststate)> | no |  | The state of a data source package for the behavior graph. |

### MemberDisabledReason

- Kind: enum

| Value | Description |
|---|---|
| `VOLUME_TOO_HIGH` |  |
| `VOLUME_UNKNOWN` |  |

### MemberStatus

- Kind: enum

| Value | Description |
|---|---|
| `INVITED` |  |
| `VERIFICATION_IN_PROGRESS` |  |
| `VERIFICATION_FAILED` |  |
| `ENABLED` |  |
| `ACCEPTED_BUT_DISABLED` |  |

### MembershipDatasources

- Kind: structure
- Details on data source packages for members of the behavior graph.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no | length 12..12; pattern `^[0-9]+$` | The account identifier of the Amazon Web Services account. |
| `GraphArn` | string | no | pattern `^arn:aws[-\w]{0,10}?:detective:[-\w]{2,20}?:\d{12}?:graph:[abcdef\d]{32}?$` | The ARN of the organization behavior graph. |
| `DatasourcePackageIngestHistory` | map<[DatasourcePackage](shapes-1.md#datasourcepackage), map<[DatasourcePackageIngestState](shapes-1.md#datasourcepackageingeststate), [TimestampForCollection](shapes-1.md#timestampforcollection)>> | no |  | Details on when a data source package was added to a behavior graph. |

### NewAsoDetail

- Kind: structure
- Details new Autonomous System Organizations (ASOs) used either at the resource or account level.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Aso` | string | no |  | Details about the new Autonomous System Organization (ASO). |
| `IsNewForEntireAccount` | boolean | no | model default `false` | Checks if the Autonomous System Organization (ASO) is new for the entire account. |

### NewGeolocationDetail

- Kind: structure
- Details new geolocations used either at the resource or account level. For example, lists an observed geolocation that is an infrequent or unused location based on previous user activity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Location` | string | no |  | Location where the resource was accessed. |
| `IpAddress` | string | no |  | IP address using which the resource was accessed. |
| `IsNewForEntireAccount` | boolean | no | model default `false` | Checks if the geolocation is new for the entire account. |

### NewUserAgentDetail

- Kind: structure
- Details new user agents used either at the resource or account level.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserAgent` | string | no |  | New user agent which accessed the resource. |
| `IsNewForEntireAccount` | boolean | no | model default `false` | Checks if the user agent is new for the entire account. |

### Reason

- Kind: enum

| Value | Description |
|---|---|
| `AWS_THREAT_INTELLIGENCE` |  |

### RelatedFindingDetail

- Kind: structure
- Details related activities associated with a potential security event. Lists all distinct categories of evidence that are connected to the resource or the finding group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | pattern `^arn:` | The Amazon Resource Name (ARN) of the related finding. |
| `Type` | string | no |  | The type of finding. |
| `IpAddress` | string | no |  | The IP address of the finding. |

### RelatedFindingGroupDetail

- Kind: structure
- Details multiple activities as they related to a potential security event. Detective uses graph analysis technique that infers relationships between findings and entities, and groups them together as a finding group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no |  | The unique identifier for the finding group. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The request refers to a nonexistent resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- This request cannot be completed for one of the following reasons.<br>- This request cannot be completed if it would cause the number of member accounts in the behavior graph to exceed the maximum allowed. A behavior graph cannot have more than 1,200 member accounts.<br>- This request cannot be completed if the current volume ingested is above the limit of 10 TB per day. Detective will not allow you to add additional member accounts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Resources` | list<string> | no | length 1..50 | The type of resource that has exceeded the service quota. |

### Severity

- Kind: enum

| Value | Description |
|---|---|
| `INFORMATIONAL` |  |
| `LOW` |  |
| `MEDIUM` |  |
| `HIGH` |  |
| `CRITICAL` |  |

### SortCriteria

- Kind: structure
- Details about the criteria used for sorting investigations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Field` | [Field](shapes-1.md#field) | no |  | Represents the `Field` attribute to sort investigations. |
| `SortOrder` | [SortOrder](shapes-1.md#sortorder) | no |  | The order by which the sorted findings are displayed. |

### SortOrder

- Kind: enum

| Value | Description |
|---|---|
| `ASC` |  |
| `DESC` |  |

### State

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `ARCHIVED` |  |

### Status

- Kind: enum

| Value | Description |
|---|---|
| `RUNNING` |  |
| `FAILED` |  |
| `SUCCESSFUL` |  |

### StringFilter

- Kind: structure
- A string for filtering Detective investigations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | yes | length 1..500 | The string filter value. |

### TTPsObservedDetail

- Kind: structure
- Details tactics, techniques, and procedures (TTPs) used in a potential security event. Tactics are based on [MITRE ATT&CK Matrix for Enterprise](https://attack.mitre.org/matrices/enterprise/).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Tactic` | string | no |  | The tactic used, identified by the investigation. |
| `Technique` | string | no |  | The technique used, identified by the investigation. |
| `Procedure` | string | no |  | The procedure used, identified by the investigation. |
| `IpAddress` | string | no |  | The IP address where the tactics, techniques, and procedure (TTP) was observed. |
| `APIName` | string | no |  | The name of the API where the tactics, techniques, and procedure (TTP) was observed. |
| `APISuccessCount` | long | no | model default `0` | The total number of successful API requests. |
| `APIFailureCount` | long | no | model default `0` | The total number of failed API requests. |

### TimestampForCollection

- Kind: structure
- Details on when data collection began for a source package.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Timestamp` | timestamp | no |  | The data and time when data collection began for a source package. The value is an ISO8601 formatted string. For example, `2021-08-18T16:35:56.284Z`. |

### TooManyRequestsException

- Kind: structure (error, client, HTTP 429)
- The request cannot be completed because too many other requests are occurring at the same time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### UnprocessedAccount

- Kind: structure
- A member account that was included in a request but for which the request could not be processed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no | length 12..12; pattern `^[0-9]+$` | The Amazon Web Services account identifier of the member account that was not processed. |
| `Reason` | string | no |  | The reason that the member account request could not be processed. |

### UnprocessedGraph

- Kind: structure
- Behavior graphs that could not be processed in the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GraphArn` | string | no | pattern `^arn:aws[-\w]{0,10}?:detective:[-\w]{2,20}?:\d{12}?:graph:[abcdef\d]{32}?$` | The ARN of the organization behavior graph. |
| `Reason` | string | no |  | The reason data source package information could not be processed for a behavior graph. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The request parameters are invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `ErrorCode` | [ErrorCode](shapes-1.md#errorcode) | no |  | The error code associated with the validation failure. |
| `ErrorCodeReason` | string | no |  | An explanation of why validation failed. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/detective/service/2018-10-26/detective-2018-10-26.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Deprecated: members of the data type `MemberDetail`: `MasterId` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This property is deprecated. Use AdministratorId instead."); `VolumeUsageInBytes` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This property is deprecated. Use VolumeUsageByDatasourcePackage instead."); `VolumeUsageUpdatedTime` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This property is deprecated. Use VolumeUsageByDatasourcePackage instead."); `PercentOfGraphUtilization` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This property is deprecated. Use VolumeUsageByDatasourcePackage instead."); `PercentOfGraphUtilizationUpdatedTime` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This property is deprecated. Use VolumeUsageByDatasourcePackage instead.").

## Related

- [README](README.md)
