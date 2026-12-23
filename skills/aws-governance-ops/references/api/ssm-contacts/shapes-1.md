---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/ssm-contacts/service/2021-05-03/ssm-contacts-2021-05-03.json
---

# AWS Systems Manager Incident Manager Contacts data types (ssm-contacts)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `ssm-contacts`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/ssm-contacts/service/2021-05-03/ssm-contacts-2021-05-03.json#L453-L466 (shape `ContactChannelAddress`, lines 453-466 of the model file, verbatim):

```json
    "com.amazonaws.ssmcontacts#ContactChannelAddress": {
      "type": "structure",
      "members": {
        "SimpleAddress": {
          "target": "com.amazonaws.ssmcontacts#SimpleAddress",
          "traits": {
            "smithy.api#documentation": "<p>The format is dependent on the type of the contact channel. The following are the\n         expected formats:</p>\n         <ul>\n            <li>\n               <p>SMS - '+' followed by the country code and phone number</p>\n            </li>\n            <li>\n               <p>VOICE - '+' followed by the country code and phone number</p>\n            </li>\n            <li>\n               <p>EMAIL - any standard email format</p>\n            </li>\n         </ul>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The details that Incident Manager uses when trying to engage the contact channel.</p>"
      }
    },
```

## Options / Props

### AcceptCodeValidation

- Kind: enum

| Value | Description |
|---|---|
| `IGNORE` |  |
| `ENFORCE` |  |

### AcceptType

- Kind: enum

| Value | Description |
|---|---|
| `DELIVERED` |  |
| `READ` |  |

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You don't have sufficient access to perform this operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### ActivationStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVATED` |  |
| `NOT_ACTIVATED` |  |

### ChannelTargetInfo

- Kind: structure
- Information about the contact channel that Incident Manager uses to engage the contact.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContactChannelId` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The Amazon Resource Name (ARN) of the contact channel. |
| `RetryIntervalInMinutes` | integer | no | range 0..60 | The number of minutes to wait before retrying to send engagement if the engagement initially failed. |

### ChannelType

- Kind: enum

| Value | Description |
|---|---|
| `SMS` |  |
| `VOICE` |  |
| `EMAIL` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- Updating or deleting a resource causes an inconsistent state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `ResourceId` | string | yes |  | Identifier of the resource in use |
| `ResourceType` | string | yes |  | Type of the resource in use |
| `DependentEntities` | list<[DependentEntity](shapes-1.md#dependententity)> | no |  | List of dependent entities containing information on relation type and resourceArns linked to the resource in use |

### Contact

- Kind: structure
- A personal contact or escalation plan that Incident Manager engages during an incident.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContactArn` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The Amazon Resource Name (ARN) of the contact or escalation plan. |
| `Alias` | string | yes | length 1..255; pattern `^[a-z0-9_\-]*$` | The unique and identifiable alias of the contact or escalation plan. |
| `DisplayName` | string | no | length 0..255; pattern `^[\p{L}\p{Z}\p{N}_.\-]*$` | The full name of the contact or escalation plan. |
| `Type` | [ContactType](shapes-1.md#contacttype) | yes |  | The type of contact.<br>- `PERSONAL`: A single, individual contact.<br>- `ESCALATION`: An escalation plan.<br>- `ONCALL_SCHEDULE`: An on-call schedule. |

### ContactChannel

- Kind: structure
- The method that Incident Manager uses to engage a contact.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContactChannelArn` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The Amazon Resource Name (ARN) of the contact channel. |
| `ContactArn` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The ARN of the contact that contains the contact channel. |
| `Name` | string | yes | length 1..255; pattern `^[\p{L}\p{Z}\p{N}_.\-]*$` | The name of the contact channel. |
| `Type` | [ChannelType](shapes-1.md#channeltype) | no |  | The type of the contact channel. Incident Manager supports three contact methods:<br>- SMS<br>- VOICE<br>- EMAIL |
| `DeliveryAddress` | [ContactChannelAddress](shapes-1.md#contactchanneladdress) | yes |  | The details that Incident Manager uses when trying to engage the contact channel. |
| `ActivationStatus` | [ActivationStatus](shapes-1.md#activationstatus) | yes |  | A Boolean value describing if the contact channel has been activated or not. If the contact channel isn't activated, Incident Manager can't engage the contact through it. |

### ContactChannelAddress

- Kind: structure
- The details that Incident Manager uses when trying to engage the contact channel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SimpleAddress` | string | no | length 1..320 | The format is dependent on the type of the contact channel. The following are the expected formats:<br>- SMS - '+' followed by the country code and phone number<br>- VOICE - '+' followed by the country code and phone number<br>- EMAIL - any standard email format |

### ContactTargetInfo

- Kind: structure
- The contact that Incident Manager is engaging during an incident.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContactId` | string | no | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The Amazon Resource Name (ARN) of the contact. |
| `IsEssential` | boolean | yes |  | A Boolean value determining if the contact's acknowledgement stops the progress of stages in the plan. |

### ContactType

- Kind: enum

| Value | Description |
|---|---|
| `PERSONAL` |  |
| `ESCALATION` |  |
| `ONCALL_SCHEDULE` |  |

### CoverageTime

- Kind: structure
- Information about when an on-call shift begins and ends.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Start` | [HandOffTime](shapes-1.md#handofftime) | no |  | Information about when the on-call rotation shift begins. |
| `End` | [HandOffTime](shapes-1.md#handofftime) | no |  | Information about when the on-call rotation shift ends. |

### DataEncryptionException

- Kind: structure (error, client, HTTP 400)
- The operation failed to due an encryption key error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### DayOfWeek

- Kind: enum

| Value | Description |
|---|---|
| `MON` |  |
| `TUE` |  |
| `WED` |  |
| `THU` |  |
| `FRI` |  |
| `SAT` |  |
| `SUN` |  |

### DependentEntity

- Kind: structure
- Information about a resource that another resource is related to or depends on.<br>For example, if a contact is a member of a rotation, the rotation is a dependent entity of the contact.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RelationType` | string | yes |  | The type of relationship between one resource and the other resource that it is related to or depends on. |
| `DependentResourceIds` | list<string> | yes | length 0..25 | The Amazon Resource Names (ARNs) of the dependent resources. |

### Engagement

- Kind: structure
- Incident Manager reaching out to a contact or escalation plan to engage contact during an incident.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EngagementArn` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The Amazon Resource Name (ARN) of the engagement. |
| `ContactArn` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The ARN of the escalation plan or contact that Incident Manager is engaging. |
| `Sender` | string | yes | length 0..255; pattern `^[\\a-zA-Z0-9_@#%*+=:?.\/!\s-]*$` | The user that started the engagement. |
| `IncidentId` | string | no | length 0..1024; pattern `^[\\a-zA-Z0-9_@#%*+=:?.\/!\s-]*$` | The ARN of the incident that's engaging the contact. |
| `StartTime` | timestamp | no |  | The time that the engagement began. |
| `StopTime` | timestamp | no |  | The time that the engagement ended. |

### HandOffTime

- Kind: structure
- Details about when an on-call rotation shift begins or ends.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HourOfDay` | integer | yes | range 0..23; model default `0` | The hour when an on-call rotation shift begins or ends. |
| `MinuteOfHour` | integer | yes | range 0..59; model default `0` | The minute when an on-call rotation shift begins or ends. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- Unexpected error occurred while processing the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `RetryAfterSeconds` | integer | no | model default `0` | Advice to clients on when the call can be safely retried |

### MonthlySetting

- Kind: structure
- Information about on-call rotations that recur monthly.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DayOfMonth` | integer | yes | range 1..31 | The day of the month when monthly recurring on-call rotations begin. |
| `HandOffTime` | [HandOffTime](shapes-1.md#handofftime) | yes |  | The time of day when a monthly recurring on-call shift rotation begins. |

### Page

- Kind: structure
- Incident Manager engaging a contact's contact channel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PageArn` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The Amazon Resource Name (ARN) of the page to the contact channel. |
| `EngagementArn` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The ARN of the engagement that this page is part of. |
| `ContactArn` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The ARN of the contact that Incident Manager is engaging. |
| `Sender` | string | yes | length 0..255; pattern `^[\\a-zA-Z0-9_@#%*+=:?.\/!\s-]*$` | The user that started the engagement. |
| `IncidentId` | string | no | length 0..1024; pattern `^[\\a-zA-Z0-9_@#%*+=:?.\/!\s-]*$` | The ARN of the incident that's engaging the contact channel. |
| `SentTime` | timestamp | no |  | The time that Incident Manager engaged the contact channel. |
| `DeliveryTime` | timestamp | no |  | The time the message was delivered to the contact channel. |
| `ReadTime` | timestamp | no |  | The time that the contact channel acknowledged engagement. |

### Plan

- Kind: structure
- Information about the stages and on-call rotation teams associated with an escalation plan or engagement plan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Stages` | list<[Stage](shapes-1.md#stage)> | no |  | A list of stages that the escalation plan or engagement plan uses to engage contacts and contact methods. |
| `RotationIds` | list<string> | no | length 0..25 | The Amazon Resource Names (ARNs) of the on-call rotations associated with the plan. |

### PreviewOverride

- Kind: structure
- Information about contacts and times that an on-call override replaces.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NewMembers` | list<string> | no | length 0..30 | Information about contacts to add to an on-call rotation override. |
| `StartTime` | timestamp | no |  | Information about the time a rotation override would begin. |
| `EndTime` | timestamp | no |  | Information about the time a rotation override would end. |

### Receipt

- Kind: structure
- Records events during an engagement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContactChannelArn` | string | no | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The Amazon Resource Name (ARN) of the contact channel Incident Manager engaged. |
| `ReceiptType` | [ReceiptType](shapes-1.md#receipttype) | yes |  | The type follows the engagement cycle, `SENT`, `DELIVERED`, and `READ`. |
| `ReceiptInfo` | string | no | length 1..2048; pattern `^[.\s\S]*$` | Information provided during the page acknowledgement. |
| `ReceiptTime` | timestamp | yes |  | The time receipt was `SENT`, `DELIVERED`, or `READ`. |

### ReceiptType

- Kind: enum

| Value | Description |
|---|---|
| `DELIVERED` |  |
| `ERROR` |  |
| `READ` |  |
| `SENT` |  |
| `STOP` |  |

### RecurrenceSettings

- Kind: structure
- Information about when an on-call rotation is in effect and how long the rotation period lasts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MonthlySettings` | list<[MonthlySetting](shapes-1.md#monthlysetting)> | no |  | Information about on-call rotations that recur monthly. |
| `WeeklySettings` | list<[WeeklySetting](shapes-1.md#weeklysetting)> | no |  | Information about on-call rotations that recur weekly. |
| `DailySettings` | list<[HandOffTime](shapes-1.md#handofftime)> | no |  | Information about on-call rotations that recur daily. |
| `NumberOfOnCalls` | integer | yes | range 1.. | The number of contacts, or shift team members designated to be on call concurrently during a shift. For example, in an on-call schedule that contains ten contacts, a value of `2` designates that two of them are on call at any given time. |
| `ShiftCoverages` | map<[DayOfWeek](shapes-1.md#dayofweek), list<[CoverageTime](shapes-1.md#coveragetime)>> | no |  | Information about the days of the week that the on-call rotation coverage includes. |
| `RecurrenceMultiplier` | integer | yes | range 1..100 | The number of days, weeks, or months a single rotation lasts. |

### ResolutionContact

- Kind: structure
- Information about the engagement resolution steps. The resolution starts from the first contact, which can be an escalation plan, then resolves to an on-call rotation, and finally to a personal contact.<br>The `ResolutionContact` structure describes the information for each node or step in that process. It contains information about different contact types, such as the escalation, rotation, and personal contacts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContactArn` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The Amazon Resource Name (ARN) of a contact in the engagement resolution process. |
| `Type` | [ContactType](shapes-1.md#contacttype) | yes |  | The type of contact for a resolution step. |
| `StageIndex` | integer | no | range 0..100 | The stage in the escalation plan that resolves to this contact. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- Request references a resource that doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `ResourceId` | string | yes |  | Hypothetical resource identifier that was not found |
| `ResourceType` | string | yes |  | Hypothetical resource type that was not found |

### Rotation

- Kind: structure
- Information about a rotation in an on-call schedule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RotationArn` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The Amazon Resource Name (ARN) of the rotation. |
| `Name` | string | yes | length 1..255; pattern `^[a-zA-Z0-9_\-\s\.]*$` | The name of the rotation. |
| `ContactIds` | list<string> | no | length 0..25 | The Amazon Resource Names (ARNs) of the contacts assigned to the rotation team. |
| `StartTime` | timestamp | no |  | The date and time the rotation becomes active. |
| `TimeZoneId` | string | no | length 1..255; pattern `^[:a-zA-Z0-9_\-\s\.\\/]*$` | The time zone the rotation’s activity is based on, in Internet Assigned Numbers Authority (IANA) format. For example: "America/Los_Angeles", "UTC", or "Asia/Seoul". |
| `Recurrence` | [RecurrenceSettings](shapes-1.md#recurrencesettings) | no |  | Information about when an on-call rotation is in effect and how long the rotation period lasts. |

### RotationOverride

- Kind: structure
- Information about an override specified for an on-call rotation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RotationOverrideId` | string | yes | length 36..39; pattern `^([a-fA-Z0-9]{8,11}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}){1}$` | The Amazon Resource Name (ARN) of the override to an on-call rotation. |
| `NewContactIds` | list<string> | yes | length 0..25 | The Amazon Resource Names (ARNs) of the contacts assigned to the override of the on-call rotation. |
| `StartTime` | timestamp | yes |  | The time a rotation override begins. |
| `EndTime` | timestamp | yes |  | The time a rotation override ends. |
| `CreateTime` | timestamp | yes |  | The time a rotation override was created. |

### RotationShift

- Kind: structure
- Information about a shift that belongs to an on-call rotation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContactIds` | list<string> | no | length 0..25 | The Amazon Resource Names (ARNs) of the contacts who are part of the shift rotation. |
| `StartTime` | timestamp | yes |  | The time a shift rotation begins. |
| `EndTime` | timestamp | yes |  | The time a shift rotation ends. |
| `Type` | [ShiftType](shapes-1.md#shifttype) | no |  | The type of shift rotation. |
| `ShiftDetails` | [ShiftDetails](shapes-1.md#shiftdetails) | no |  | Additional information about an on-call rotation shift. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- Request would cause a service quota to be exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `ResourceId` | string | no |  | Identifier of the resource affected |
| `ResourceType` | string | no |  | Type of the resource affected |
| `QuotaCode` | string | yes |  | Service Quotas requirement to identify originating service |
| `ServiceCode` | string | yes |  | Service Quotas requirement to identify originating quota |

### ShiftDetails

- Kind: structure
- Information about overrides to an on-call rotation shift.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OverriddenContactIds` | list<string> | yes | length 0..25 | The Amazon Resources Names (ARNs) of the contacts who were replaced in a shift when an override was created. If the override is deleted, these contacts are restored to the shift. |

### ShiftType

- Kind: enum

| Value | Description |
|---|---|
| `REGULAR` |  |
| `OVERRIDDEN` |  |

### Stage

- Kind: structure
- A set amount of time that an escalation plan or engagement plan engages the specified contacts or contact methods.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DurationInMinutes` | integer | yes | range 0..30 | The time to wait until beginning the next stage. The duration can only be set to 0 if a target is specified. |
| `Targets` | list<[Target](shapes-1.md#target)> | yes |  | The contacts or contact methods that the escalation plan or engagement plan is engaging. |

### Tag

- Kind: structure
- A container of a key-value name pair.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 1..128; pattern `^[\\\/a-zA-Z0-9_+=\-]*$` | Name of the object key. |
| `Value` | string | no | length 1..256; pattern `^[\p{L}\p{Z}\p{N}_.:\/=+\-@]*$` | Value of the tag. |

### Target

- Kind: structure
- The contact or contact channel that's being engaged.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChannelTargetInfo` | [ChannelTargetInfo](shapes-1.md#channeltargetinfo) | no |  | Information about the contact channel that Incident Manager engages. |
| `ContactTargetInfo` | [ContactTargetInfo](shapes-1.md#contacttargetinfo) | no |  | Information about the contact that Incident Manager engages. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `QuotaCode` | string | no |  | Service Quotas requirement to identify originating service |
| `ServiceCode` | string | no |  | Service Quotas requirement to identify originating quota |
| `RetryAfterSeconds` | integer | no | model default `0` | Advice to clients on when the call can be safely retried |

### TimeRange

- Kind: structure
- A range of between two set times

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartTime` | timestamp | no |  | The start of the time range. |
| `EndTime` | timestamp | no |  | The end of the time range. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input fails to satisfy the constraints specified by an Amazon Web Services service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `Reason` | [ValidationExceptionReason](shapes-1.md#validationexceptionreason) | no |  | Reason the request failed validation |
| `Fields` | list<[ValidationExceptionField](shapes-1.md#validationexceptionfield)> | no |  | The fields that caused the error |

### ValidationExceptionField

- Kind: structure
- Provides information about which field caused the exception.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | The name of the field that caused the exception. |
| `Message` | string | yes |  | Information about what caused the field to cause an exception. |

### ValidationExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `UNKNOWN_OPERATION` |  |
| `CANNOT_PARSE` |  |
| `FIELD_VALIDATION_FAILED` |  |
| `OTHER` |  |

### WeeklySetting

- Kind: structure
- Information about rotations that recur weekly.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DayOfWeek` | [DayOfWeek](shapes-1.md#dayofweek) | yes |  | The day of the week when weekly recurring on-call shift rotations begins. |
| `HandOffTime` | [HandOffTime](shapes-1.md#handofftime) | yes |  | The time of day when a weekly recurring on-call shift rotation begins. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/ssm-contacts/service/2021-05-03/ssm-contacts-2021-05-03.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
