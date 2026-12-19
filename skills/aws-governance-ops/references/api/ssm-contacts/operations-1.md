---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ssm-contacts/service/2021-05-03/ssm-contacts-2021-05-03.json
---

# AWS Systems Manager Incident Manager Contacts operations (ssm-contacts)

## Signature / Usage

Operations of `ssm-contacts` (sdkId `SSM Contacts`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AcceptPage`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: SSMContacts.AcceptPage
```

## Options / Props

### `AcceptPage`

- Used to acknowledge an engagement to a contact channel during an incident.
- HTTP: `POST /` with `X-Amz-Target: SSMContacts.AcceptPage`
- CLI: `aws ssm-contacts accept-page`
- boto3: `accept_page` (client `ssm-contacts`)
- IAM actions: `ssm-contacts:AcceptPage`

Request (`AcceptPageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PageId` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The Amazon Resource Name (ARN) of the engagement to a contact channel. |
| `ContactChannelId` | string | no | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The ARN of the contact channel. |
| `AcceptType` | [AcceptType](shapes-1.md#accepttype) | yes |  | The type indicates if the page was `DELIVERED` or `READ`. |
| `Note` | string | no | length 1..2048; pattern `^[.\s\S]*$` | Information provided by the user when the user acknowledges the page. |
| `AcceptCode` | string | yes | length 6..10; pattern `^[0-9]*$` | A 6-digit code used to acknowledge the page. |
| `AcceptCodeValidation` | [AcceptCodeValidation](shapes-1.md#acceptcodevalidation) | no |  | An optional field that Incident Manager uses to `ENFORCE` `AcceptCode` validation when acknowledging an page. Acknowledgement can occur by replying to a page, or when entering the AcceptCode in the console. Enforcing AcceptCode validation causes Incident Manager to verify that the code entered by the user matches the code sent by Incident Manager with the page.<br>Incident Manager can also `IGNORE` `AcceptCode` validation. Ignoring `AcceptCode` validation causes Incident Manager to accept any value entered for the `AcceptCode`. |

Response (`AcceptPageResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ActivateContactChannel`

- Activates a contact's contact channel. Incident Manager can't engage a contact until the contact channel has been activated.
- HTTP: `POST /` with `X-Amz-Target: SSMContacts.ActivateContactChannel`
- CLI: `aws ssm-contacts activate-contact-channel`
- boto3: `activate_contact_channel` (client `ssm-contacts`)
- IAM actions: `ssm-contacts:ActivateContactChannel`

Request (`ActivateContactChannelRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContactChannelId` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The Amazon Resource Name (ARN) of the contact channel. |
| `ActivationCode` | string | yes | length 6..10; pattern `^[0-9]*$` | The code sent to the contact channel when it was created in the contact. |

Response (`ActivateContactChannelResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateContact`

- Contacts are either the contacts that Incident Manager engages during an incident or the escalation plans that Incident Manager uses to engage contacts in phases during an incident.
- HTTP: `POST /` with `X-Amz-Target: SSMContacts.CreateContact`
- CLI: `aws ssm-contacts create-contact`
- boto3: `create_contact` (client `ssm-contacts`)
- IAM actions: `ssm-contacts:AssociateContact`, `ssm-contacts:CreateContact`, `ssm-contacts:TagResource`

Request (`CreateContactRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Alias` | string | yes | length 1..255; pattern `^[a-z0-9_\-]*$` | The short name to quickly identify a contact or escalation plan. The contact alias must be unique and identifiable. |
| `DisplayName` | string | no | length 0..255; pattern `^[\p{L}\p{Z}\p{N}_.\-]*$` | The full name of the contact or escalation plan. |
| `Type` | [ContactType](shapes-1.md#contacttype) | yes |  | The type of contact to create.<br>- `PERSONAL`: A single, individual contact.<br>- `ESCALATION`: An escalation plan.<br>- `ONCALL_SCHEDULE`: An on-call schedule. |
| `Plan` | [Plan](shapes-1.md#plan) | yes |  | A list of stages. A contact has an engagement plan with stages that contact specified contact channels. An escalation plan uses stages that contact specified contacts. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | Adds a tag to the target. You can only tag resources created in the first Region of your replication set. |
| `IdempotencyToken` | string | no | length 0..2048; pattern `^[\\\/a-zA-Z0-9_+=\-]*$` | A token ensuring that the operation is called only once with the specified details. |

Response (`CreateContactResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ContactArn` | string | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The Amazon Resource Name (ARN) of the created contact or escalation plan. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`DataEncryptionException`](shapes-1.md#dataencryptionexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateContactChannel`

- A contact channel is the method that Incident Manager uses to engage your contact.
- HTTP: `POST /` with `X-Amz-Target: SSMContacts.CreateContactChannel`
- CLI: `aws ssm-contacts create-contact-channel`
- boto3: `create_contact_channel` (client `ssm-contacts`)
- IAM actions: `ssm-contacts:CreateContactChannel`

Request (`CreateContactChannelRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContactId` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The Amazon Resource Name (ARN) of the contact you are adding the contact channel to. |
| `Name` | string | yes | length 1..255; pattern `^[\p{L}\p{Z}\p{N}_.\-]*$` | The name of the contact channel. |
| `Type` | [ChannelType](shapes-1.md#channeltype) | yes |  | Incident Manager supports three types of contact channels:<br>- `SMS`<br>- `VOICE`<br>- `EMAIL` |
| `DeliveryAddress` | [ContactChannelAddress](shapes-1.md#contactchanneladdress) | yes |  | The details that Incident Manager uses when trying to engage the contact channel. The format is dependent on the type of the contact channel. The following are the expected formats:<br>- SMS - '+' followed by the country code and phone number<br>- VOICE - '+' followed by the country code and phone number<br>- EMAIL - any standard email format |
| `DeferActivation` | boolean | no |  | If you want to activate the channel at a later time, you can choose to defer activation. Incident Manager can't engage your contact channel until it has been activated. |
| `IdempotencyToken` | string | no | length 0..2048; pattern `^[\\\/a-zA-Z0-9_+=\-]*$` | A token ensuring that the operation is called only once with the specified details. |

Response (`CreateContactChannelResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ContactChannelArn` | string | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The Amazon Resource Name (ARN) of the contact channel. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`DataEncryptionException`](shapes-1.md#dataencryptionexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateRotation`

- Creates a rotation in an on-call schedule.
- HTTP: `POST /` with `X-Amz-Target: SSMContacts.CreateRotation`
- CLI: `aws ssm-contacts create-rotation`
- boto3: `create_rotation` (client `ssm-contacts`)
- IAM actions: `ssm-contacts:CreateRotation`, `ssm-contacts:TagResource`

Request (`CreateRotationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[a-zA-Z0-9_\-\s\.]*$` | The name of the rotation. |
| `ContactIds` | list<string> | yes | length 1..30 | The Amazon Resource Names (ARNs) of the contacts to add to the rotation.<br>Note:<br>Only the `PERSONAL` contact type is supported. The contact types `ESCALATION` and `ONCALL_SCHEDULE` are not supported for this operation.<br>The order that you list the contacts in is their shift order in the rotation schedule. To change the order of the contact's shifts, use the UpdateRotation operation. |
| `StartTime` | timestamp | no |  | The date and time that the rotation goes into effect. |
| `TimeZoneId` | string | yes | length 1..255; pattern `^[:a-zA-Z0-9_\-\s\.\\/]*$` | The time zone to base the rotation’s activity on in Internet Assigned Numbers Authority (IANA) format. For example: "America/Los_Angeles", "UTC", or "Asia/Seoul". For more information, see the [Time Zone Database](https://www.iana.org/time-zones) on the IANA website.<br>Note:<br>Designators for time zones that don’t support Daylight Savings Time rules, such as Pacific Standard Time (PST), are not supported. |
| `Recurrence` | [RecurrenceSettings](shapes-1.md#recurrencesettings) | yes |  | Information about the rule that specifies when a shift's team members rotate. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | Optional metadata to assign to the rotation. Tags enable you to categorize a resource in different ways, such as by purpose, owner, or environment. For more information, see [Tagging Incident Manager resources](https://docs.aws.amazon.com/incident-manager/latest/userguide/tagging.html) in the Incident Manager User Guide. |
| `IdempotencyToken` | string | no | length 0..2048; pattern `^[\\\/a-zA-Z0-9_+=\-]*$` | A token that ensures that the operation is called only once with the specified details. |

Response (`CreateRotationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RotationArn` | string | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The Amazon Resource Name (ARN) of the created rotation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateRotationOverride`

- Creates an override for a rotation in an on-call schedule.
- HTTP: `POST /` with `X-Amz-Target: SSMContacts.CreateRotationOverride`
- CLI: `aws ssm-contacts create-rotation-override`
- boto3: `create_rotation_override` (client `ssm-contacts`)
- IAM actions: `ssm-contacts:CreateRotationOverride`

Request (`CreateRotationOverrideRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RotationId` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The Amazon Resource Name (ARN) of the rotation to create an override for. |
| `NewContactIds` | list<string> | yes | length 0..30 | The Amazon Resource Names (ARNs) of the contacts to replace those in the current on-call rotation with.<br>If you want to include any current team members in the override shift, you must include their ARNs in the new contact ID list. |
| `StartTime` | timestamp | yes |  | The date and time when the override goes into effect. |
| `EndTime` | timestamp | yes |  | The date and time when the override ends. |
| `IdempotencyToken` | string | no | length 0..2048; pattern `^[\\\/a-zA-Z0-9_+=\-]*$` | A token that ensures that the operation is called only once with the specified details. |

Response (`CreateRotationOverrideResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RotationOverrideId` | string | length 36..39; pattern `^([a-fA-Z0-9]{8,11}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}){1}$` | The Amazon Resource Name (ARN) of the created rotation override. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeactivateContactChannel`

- To no longer receive Incident Manager engagements to a contact channel, you can deactivate the channel.
- HTTP: `POST /` with `X-Amz-Target: SSMContacts.DeactivateContactChannel`
- CLI: `aws ssm-contacts deactivate-contact-channel`
- boto3: `deactivate_contact_channel` (client `ssm-contacts`)
- IAM actions: `ssm-contacts:DeactivateContactChannel`

Request (`DeactivateContactChannelRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContactChannelId` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The Amazon Resource Name (ARN) of the contact channel you're deactivating. |

Response (`DeactivateContactChannelResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteContact`

- To remove a contact from Incident Manager, you can delete the contact. However, deleting a contact does not remove it from escalation plans and related response plans. Deleting an escalation plan also does not remove it from all related response plans. To modify an escalation plan, we recommend using the UpdateContact action to specify a different existing contact.
- HTTP: `POST /` with `X-Amz-Target: SSMContacts.DeleteContact`
- CLI: `aws ssm-contacts delete-contact`
- boto3: `delete_contact` (client `ssm-contacts`)
- IAM actions: `ssm-contacts:DeleteContact`

Request (`DeleteContactRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContactId` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The Amazon Resource Name (ARN) of the contact that you're deleting. |

Response (`DeleteContactResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteContactChannel`

- To stop receiving engagements on a contact channel, you can delete the channel from a contact. Deleting the contact channel does not remove it from the contact's engagement plan, but the stage that includes the channel will be ignored. If you delete the only contact channel for a contact, you'll no longer be able to engage that contact during an incident.
- HTTP: `POST /` with `X-Amz-Target: SSMContacts.DeleteContactChannel`
- CLI: `aws ssm-contacts delete-contact-channel`
- boto3: `delete_contact_channel` (client `ssm-contacts`)
- IAM actions: `ssm-contacts:DeleteContactChannel`

Request (`DeleteContactChannelRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContactChannelId` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The Amazon Resource Name (ARN) of the contact channel. |

Response (`DeleteContactChannelResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteRotation`

- Deletes a rotation from the system. If a rotation belongs to more than one on-call schedule, this operation deletes it from all of them.
- HTTP: `POST /` with `X-Amz-Target: SSMContacts.DeleteRotation`
- CLI: `aws ssm-contacts delete-rotation`
- boto3: `delete_rotation` (client `ssm-contacts`)
- IAM actions: `ssm-contacts:DeleteRotation`

Request (`DeleteRotationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RotationId` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The Amazon Resource Name (ARN) of the on-call rotation to delete. |

Response (`DeleteRotationResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteRotationOverride`

- Deletes an existing override for an on-call rotation.
- HTTP: `POST /` with `X-Amz-Target: SSMContacts.DeleteRotationOverride`
- CLI: `aws ssm-contacts delete-rotation-override`
- boto3: `delete_rotation_override` (client `ssm-contacts`)
- IAM actions: `ssm-contacts:DeleteRotationOverride`

Request (`DeleteRotationOverrideRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RotationId` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The Amazon Resource Name (ARN) of the rotation that was overridden. |
| `RotationOverrideId` | string | yes | length 36..39; pattern `^([a-fA-Z0-9]{8,11}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}){1}$` | The Amazon Resource Name (ARN) of the on-call rotation override to delete. |

Response (`DeleteRotationOverrideResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeEngagement`

- Incident Manager uses engagements to engage contacts and escalation plans during an incident. Use this command to describe the engagement that occurred during an incident.
- HTTP: `POST /` with `X-Amz-Target: SSMContacts.DescribeEngagement`
- CLI: `aws ssm-contacts describe-engagement`
- boto3: `describe_engagement` (client `ssm-contacts`)
- IAM actions: `ssm-contacts:DescribeEngagement`

Request (`DescribeEngagementRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EngagementId` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The Amazon Resource Name (ARN) of the engagement you want the details of. |

Response (`DescribeEngagementResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ContactArn` | string | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The ARN of the escalation plan or contacts involved in the engagement. |
| `EngagementArn` | string | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The ARN of the engagement. |
| `Sender` | string | length 0..255; pattern `^[\\a-zA-Z0-9_@#%*+=:?.\/!\s-]*$` | The user that started the engagement. |
| `Subject` | string | length 1..2048; pattern `^[.\s\S]*$` | The secure subject of the message that was sent to the contact. Use this field for engagements to `VOICE` and `EMAIL`. |
| `Content` | string | length 1..8192; pattern `^[.\s\S]*$` | The secure content of the message that was sent to the contact. Use this field for engagements to `VOICE` and `EMAIL`. |
| `PublicSubject` | string | length 1..2048; pattern `^[.\s\S]*$` | The insecure subject of the message that was sent to the contact. Use this field for engagements to `SMS`. |
| `PublicContent` | string | length 1..8192; pattern `^[.\s\S]*$` | The insecure content of the message that was sent to the contact. Use this field for engagements to `SMS`. |
| `IncidentId` | string | length 0..1024; pattern `^[\\a-zA-Z0-9_@#%*+=:?.\/!\s-]*$` | The ARN of the incident in which the engagement occurred. |
| `StartTime` | timestamp |  | The time that the engagement started. |
| `StopTime` | timestamp |  | The time that the engagement ended. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DataEncryptionException`](shapes-1.md#dataencryptionexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribePage`

- Lists details of the engagement to a contact channel.
- HTTP: `POST /` with `X-Amz-Target: SSMContacts.DescribePage`
- CLI: `aws ssm-contacts describe-page`
- boto3: `describe_page` (client `ssm-contacts`)
- IAM actions: `ssm-contacts:DescribePage`

Request (`DescribePageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PageId` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The ID of the engagement to a contact channel. |

Response (`DescribePageResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PageArn` | string | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The Amazon Resource Name (ARN) of the engagement to a contact channel. |
| `EngagementArn` | string | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The ARN of the engagement that engaged the contact channel. |
| `ContactArn` | string | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The ARN of the contact that was engaged. |
| `Sender` | string | length 0..255; pattern `^[\\a-zA-Z0-9_@#%*+=:?.\/!\s-]*$` | The user that started the engagement. |
| `Subject` | string | length 1..2048; pattern `^[.\s\S]*$` | The secure subject of the message that was sent to the contact. Use this field for engagements to `VOICE` and `EMAIL`. |
| `Content` | string | length 1..8192; pattern `^[.\s\S]*$` | The secure content of the message that was sent to the contact. Use this field for engagements to `VOICE` and `EMAIL`. |
| `PublicSubject` | string | length 1..2048; pattern `^[.\s\S]*$` | The insecure subject of the message that was sent to the contact. Use this field for engagements to `SMS`. |
| `PublicContent` | string | length 1..8192; pattern `^[.\s\S]*$` | The insecure content of the message that was sent to the contact. Use this field for engagements to `SMS`. |
| `IncidentId` | string | length 0..1024; pattern `^[\\a-zA-Z0-9_@#%*+=:?.\/!\s-]*$` | The ARN of the incident that engaged the contact channel. |
| `SentTime` | timestamp |  | The time the engagement was sent to the contact channel. |
| `ReadTime` | timestamp |  | The time that the contact channel acknowledged the engagement. |
| `DeliveryTime` | timestamp |  | The time that the contact channel received the engagement. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DataEncryptionException`](shapes-1.md#dataencryptionexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetContact`

- Retrieves information about the specified contact or escalation plan.
- HTTP: `POST /` with `X-Amz-Target: SSMContacts.GetContact`
- CLI: `aws ssm-contacts get-contact`
- boto3: `get_contact` (client `ssm-contacts`)
- IAM actions: `ssm-contacts:GetContact`

Request (`GetContactRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContactId` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The Amazon Resource Name (ARN) of the contact or escalation plan. |

Response (`GetContactResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ContactArn` | string | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The ARN of the contact or escalation plan. |
| `Alias` | string | length 1..255; pattern `^[a-z0-9_\-]*$` | The alias of the contact or escalation plan. The alias is unique and identifiable. |
| `DisplayName` | string | length 0..255; pattern `^[\p{L}\p{Z}\p{N}_.\-]*$` | The full name of the contact or escalation plan. |
| `Type` | [ContactType](shapes-1.md#contacttype) |  | The type of contact. |
| `Plan` | [Plan](shapes-1.md#plan) |  | Details about the specific timing or stages and targets of the escalation plan or engagement plan. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DataEncryptionException`](shapes-1.md#dataencryptionexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetContactChannel`

- List details about a specific contact channel.
- HTTP: `POST /` with `X-Amz-Target: SSMContacts.GetContactChannel`
- CLI: `aws ssm-contacts get-contact-channel`
- boto3: `get_contact_channel` (client `ssm-contacts`)
- IAM actions: `ssm-contacts:GetContactChannel`

Request (`GetContactChannelRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContactChannelId` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The Amazon Resource Name (ARN) of the contact channel you want information about. |

Response (`GetContactChannelResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ContactArn` | string | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The ARN of the contact that the channel belongs to. |
| `ContactChannelArn` | string | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The ARN of the contact channel. |
| `Name` | string | length 1..255; pattern `^[\p{L}\p{Z}\p{N}_.\-]*$` | The name of the contact channel |
| `Type` | [ChannelType](shapes-1.md#channeltype) |  | The type of contact channel. The type is `SMS`, `VOICE`, or `EMAIL`. |
| `DeliveryAddress` | [ContactChannelAddress](shapes-1.md#contactchanneladdress) |  | The details that Incident Manager uses when trying to engage the contact channel. |
| `ActivationStatus` | [ActivationStatus](shapes-1.md#activationstatus) |  | A Boolean value indicating if the contact channel has been activated or not. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DataEncryptionException`](shapes-1.md#dataencryptionexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetContactPolicy`

- Retrieves the resource policies attached to the specified contact or escalation plan.
- HTTP: `POST /` with `X-Amz-Target: SSMContacts.GetContactPolicy`
- CLI: `aws ssm-contacts get-contact-policy`
- boto3: `get_contact_policy` (client `ssm-contacts`)
- IAM actions: `ssm-contacts:GetContactPolicy`

Request (`GetContactPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContactArn` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The Amazon Resource Name (ARN) of the contact or escalation plan. |

Response (`GetContactPolicyResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ContactArn` | string | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The ARN of the contact or escalation plan. |
| `Policy` | string | length 1..395000; pattern `\S` | Details about the resource policy attached to the contact or escalation plan. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetRotation`

- Retrieves information about an on-call rotation.
- HTTP: `POST /` with `X-Amz-Target: SSMContacts.GetRotation`
- CLI: `aws ssm-contacts get-rotation`
- boto3: `get_rotation` (client `ssm-contacts`)
- IAM actions: `ssm-contacts:GetRotation`

Request (`GetRotationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RotationId` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The Amazon Resource Name (ARN) of the on-call rotation to retrieve information about. |

Response (`GetRotationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RotationArn` | string | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The Amazon Resource Name (ARN) of the on-call rotation. |
| `Name` | string | length 1..255; pattern `^[a-zA-Z0-9_\-\s\.]*$` | The name of the on-call rotation. |
| `ContactIds` | list<string> | length 1..30 | The Amazon Resource Names (ARNs) of the contacts assigned to the on-call rotation team. |
| `StartTime` | timestamp |  | The specified start time for the on-call rotation. |
| `TimeZoneId` | string | length 1..255; pattern `^[:a-zA-Z0-9_\-\s\.\\/]*$` | The time zone that the rotation’s activity is based on, in Internet Assigned Numbers Authority (IANA) format. |
| `Recurrence` | [RecurrenceSettings](shapes-1.md#recurrencesettings) |  | Specifies how long a rotation lasts before restarting at the beginning of the shift order. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetRotationOverride`

- Retrieves information about an override to an on-call rotation.
- HTTP: `POST /` with `X-Amz-Target: SSMContacts.GetRotationOverride`
- CLI: `aws ssm-contacts get-rotation-override`
- boto3: `get_rotation_override` (client `ssm-contacts`)
- IAM actions: `ssm-contacts:GetRotationOverride`

Request (`GetRotationOverrideRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RotationId` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The Amazon Resource Name (ARN) of the overridden rotation to retrieve information about. |
| `RotationOverrideId` | string | yes | length 36..39; pattern `^([a-fA-Z0-9]{8,11}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}){1}$` | The Amazon Resource Name (ARN) of the on-call rotation override to retrieve information about. |

Response (`GetRotationOverrideResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RotationOverrideId` | string | length 36..39; pattern `^([a-fA-Z0-9]{8,11}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}){1}$` | The Amazon Resource Name (ARN) of the override to an on-call rotation. |
| `RotationArn` | string | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The Amazon Resource Name (ARN) of the on-call rotation that was overridden. |
| `NewContactIds` | list<string> | length 0..25 | The Amazon Resource Names (ARNs) of the contacts assigned to the override of the on-call rotation. |
| `StartTime` | timestamp |  | The date and time when the override goes into effect. |
| `EndTime` | timestamp |  | The date and time when the override ends. |
| `CreateTime` | timestamp |  | The date and time when the override was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListContactChannels`

- Lists all contact channels for the specified contact.
- HTTP: `POST /` with `X-Amz-Target: SSMContacts.ListContactChannels`
- CLI: `aws ssm-contacts list-contact-channels`
- boto3: `list_contact_channels` (client `ssm-contacts`)
- IAM actions: `ssm-contacts:ListContactChannels`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ContactChannels`, pageSize `MaxResults`

Request (`ListContactChannelsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContactId` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The Amazon Resource Name (ARN) of the contact. |
| `NextToken` | string | no | length 0..2048; pattern `^[\\\/a-zA-Z0-9_+=\-]*$` | The pagination token to continue to the next page of results. |
| `MaxResults` | integer | no | range 0..1024 | The maximum number of contact channels per page. |

Response (`ListContactChannelsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 0..2048; pattern `^[\\\/a-zA-Z0-9_+=\-]*$` | The pagination token to continue to the next page of results. |
| `ContactChannels` | list<[ContactChannel](shapes-1.md#contactchannel)> |  | A list of contact channels related to the specified contact. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DataEncryptionException`](shapes-1.md#dataencryptionexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListContacts`

- Lists all contacts and escalation plans in Incident Manager.
- HTTP: `POST /` with `X-Amz-Target: SSMContacts.ListContacts`
- CLI: `aws ssm-contacts list-contacts`
- boto3: `list_contacts` (client `ssm-contacts`)
- IAM actions: `ssm-contacts:ListContacts`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Contacts`, pageSize `MaxResults`

Request (`ListContactsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..2048; pattern `^[\\\/a-zA-Z0-9_+=\-]*$` | The pagination token to continue to the next page of results. |
| `MaxResults` | integer | no | range 0..1024 | The maximum number of contacts and escalation plans per page of results. |
| `AliasPrefix` | string | no | length 1..255; pattern `^[a-z0-9_\-]*$` | Used to list only contacts who's aliases start with the specified prefix. |
| `Type` | [ContactType](shapes-1.md#contacttype) | no |  | The type of contact. |

Response (`ListContactsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 0..2048; pattern `^[\\\/a-zA-Z0-9_+=\-]*$` | The pagination token to continue to the next page of results. |
| `Contacts` | list<[Contact](shapes-1.md#contact)> |  | A list of the contacts and escalation plans in your Incident Manager account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListEngagements`

- Lists all engagements that have happened in an incident.
- HTTP: `POST /` with `X-Amz-Target: SSMContacts.ListEngagements`
- CLI: `aws ssm-contacts list-engagements`
- boto3: `list_engagements` (client `ssm-contacts`)
- IAM actions: `ssm-contacts:ListEngagements`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Engagements`, pageSize `MaxResults`

Request (`ListEngagementsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..2048; pattern `^[\\\/a-zA-Z0-9_+=\-]*$` | The pagination token to continue to the next page of results. |
| `MaxResults` | integer | no | range 0..1024 | The maximum number of engagements per page of results. |
| `IncidentId` | string | no | length 0..1024; pattern `^[\\a-zA-Z0-9_@#%*+=:?.\/!\s-]*$` | The Amazon Resource Name (ARN) of the incident you're listing engagements for. |
| `TimeRangeValue` | [TimeRange](shapes-1.md#timerange) | no |  | The time range to lists engagements for an incident. |

Response (`ListEngagementsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 0..2048; pattern `^[\\\/a-zA-Z0-9_+=\-]*$` | The pagination token to continue to the next page of results. |
| `Engagements` | list<[Engagement](shapes-1.md#engagement)> |  | A list of each engagement that occurred during the specified time range of an incident. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListPageReceipts`

- Lists all of the engagements to contact channels that have been acknowledged.
- HTTP: `POST /` with `X-Amz-Target: SSMContacts.ListPageReceipts`
- CLI: `aws ssm-contacts list-page-receipts`
- boto3: `list_page_receipts` (client `ssm-contacts`)
- IAM actions: `ssm-contacts:ListPageReceipts`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Receipts`, pageSize `MaxResults`

Request (`ListPageReceiptsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PageId` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The Amazon Resource Name (ARN) of the engagement to a specific contact channel. |
| `NextToken` | string | no | length 0..2048; pattern `^[\\\/a-zA-Z0-9_+=\-]*$` | The pagination token to continue to the next page of results. |
| `MaxResults` | integer | no | range 0..1024 | The maximum number of acknowledgements per page of results. |

Response (`ListPageReceiptsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 0..2048; pattern `^[\\\/a-zA-Z0-9_+=\-]*$` | The pagination token to continue to the next page of results. |
| `Receipts` | list<[Receipt](shapes-1.md#receipt)> |  | A list of each acknowledgement. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListPageResolutions`

- Returns the resolution path of an engagement. For example, the escalation plan engaged in an incident might target an on-call schedule that includes several contacts in a rotation, but just one contact on-call when the incident starts. The resolution path indicates the hierarchy of escalation plan > on-call schedule > contact.
- HTTP: `POST /` with `X-Amz-Target: SSMContacts.ListPageResolutions`
- CLI: `aws ssm-contacts list-page-resolutions`
- boto3: `list_page_resolutions` (client `ssm-contacts`)
- IAM actions: `ssm-contacts:ListPageResolutions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `PageResolutions`

Request (`ListPageResolutionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..2048; pattern `^[\\\/a-zA-Z0-9_+=\-]*$` | A token to start the list. Use this token to get the next set of results. |
| `PageId` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The Amazon Resource Name (ARN) of the contact engaged for the incident. |

Response (`ListPageResolutionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 0..2048; pattern `^[\\\/a-zA-Z0-9_+=\-]*$` | The token for the next set of items to return. Use this token to get the next set of results. |
| `PageResolutions` | list<[ResolutionContact](shapes-1.md#resolutioncontact)> |  | Information about the resolution for an engagement. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListPagesByContact`

- Lists the engagements to a contact's contact channels.
- HTTP: `POST /` with `X-Amz-Target: SSMContacts.ListPagesByContact`
- CLI: `aws ssm-contacts list-pages-by-contact`
- boto3: `list_pages_by_contact` (client `ssm-contacts`)
- IAM actions: `ssm-contacts:ListPagesByContact`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Pages`, pageSize `MaxResults`

Request (`ListPagesByContactRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContactId` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The Amazon Resource Name (ARN) of the contact you are retrieving engagements for. |
| `NextToken` | string | no | length 0..2048; pattern `^[\\\/a-zA-Z0-9_+=\-]*$` | The pagination token to continue to the next page of results. |
| `MaxResults` | integer | no | range 0..1024 | The maximum number of engagements to contact channels to list per page of results. |

Response (`ListPagesByContactResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 0..2048; pattern `^[\\\/a-zA-Z0-9_+=\-]*$` | The pagination token to continue to the next page of results. |
| `Pages` | list<[Page](shapes-1.md#page)> |  | The list of engagements to a contact's contact channel. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListPagesByEngagement`

- Lists the engagements to contact channels that occurred by engaging a contact.
- HTTP: `POST /` with `X-Amz-Target: SSMContacts.ListPagesByEngagement`
- CLI: `aws ssm-contacts list-pages-by-engagement`
- boto3: `list_pages_by_engagement` (client `ssm-contacts`)
- IAM actions: `ssm-contacts:ListPagesByEngagement`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Pages`, pageSize `MaxResults`

Request (`ListPagesByEngagementRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EngagementId` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The Amazon Resource Name (ARN) of the engagement. |
| `NextToken` | string | no | length 0..2048; pattern `^[\\\/a-zA-Z0-9_+=\-]*$` | The pagination token to continue to the next page of results. |
| `MaxResults` | integer | no | range 0..1024 | The maximum number of engagements to contact channels to list per page of results. |

Response (`ListPagesByEngagementResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 0..2048; pattern `^[\\\/a-zA-Z0-9_+=\-]*$` | The pagination token to continue to the next page of results. |
| `Pages` | list<[Page](shapes-1.md#page)> |  | The list of engagements to contact channels. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListPreviewRotationShifts`

- Returns a list of shifts based on rotation configuration parameters.<br>Note:<br>The Incident Manager primarily uses this operation to populate the Preview calendar. It is not typically run by end users.
- HTTP: `POST /` with `X-Amz-Target: SSMContacts.ListPreviewRotationShifts`
- CLI: `aws ssm-contacts list-preview-rotation-shifts`
- boto3: `list_preview_rotation_shifts` (client `ssm-contacts`)
- IAM actions: `ssm-contacts:ListPreviewRotationShifts`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `RotationShifts`, pageSize `MaxResults`

Request (`ListPreviewRotationShiftsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RotationStartTime` | timestamp | no |  | The date and time a rotation would begin. The first shift is calculated from this date and time. |
| `StartTime` | timestamp | no |  | Used to filter the range of calculated shifts before sending the response back to the user. |
| `EndTime` | timestamp | yes |  | The date and time a rotation shift would end. |
| `Members` | list<string> | yes | length 1..30 | The contacts that would be assigned to a rotation. |
| `TimeZoneId` | string | yes | length 1..255; pattern `^[:a-zA-Z0-9_\-\s\.\\/]*$` | The time zone the rotation’s activity would be based on, in Internet Assigned Numbers Authority (IANA) format. For example: "America/Los_Angeles", "UTC", or "Asia/Seoul". |
| `Recurrence` | [RecurrenceSettings](shapes-1.md#recurrencesettings) | yes |  | Information about how long a rotation would last before restarting at the beginning of the shift order. |
| `Overrides` | list<[PreviewOverride](shapes-1.md#previewoverride)> | no |  | Information about changes that would be made in a rotation override. |
| `NextToken` | string | no | length 0..2048; pattern `^[\\\/a-zA-Z0-9_+=\-]*$` | A token to start the list. This token is used to get the next set of results. |
| `MaxResults` | integer | no | range 0..1024 | The maximum number of items to return for this call. The call also returns a token that can be specified in a subsequent call to get the next set of results. |

Response (`ListPreviewRotationShiftsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RotationShifts` | list<[RotationShift](shapes-1.md#rotationshift)> |  | Details about a rotation shift, including times, types, and contacts. |
| `NextToken` | string | length 0..2048; pattern `^[\\\/a-zA-Z0-9_+=\-]*$` | The token for the next set of items to return. This token is used to get the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListRotationOverrides`

- Retrieves a list of overrides currently specified for an on-call rotation.
- HTTP: `POST /` with `X-Amz-Target: SSMContacts.ListRotationOverrides`
- CLI: `aws ssm-contacts list-rotation-overrides`
- boto3: `list_rotation_overrides` (client `ssm-contacts`)
- IAM actions: `ssm-contacts:ListRotationOverrides`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `RotationOverrides`, pageSize `MaxResults`

Request (`ListRotationOverridesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RotationId` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The Amazon Resource Name (ARN) of the rotation to retrieve information about. |
| `StartTime` | timestamp | yes |  | The date and time for the beginning of a time range for listing overrides. |
| `EndTime` | timestamp | yes |  | The date and time for the end of a time range for listing overrides. |
| `NextToken` | string | no | length 0..2048; pattern `^[\\\/a-zA-Z0-9_+=\-]*$` | A token to start the list. Use this token to get the next set of results. |
| `MaxResults` | integer | no | range 0..1024 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |

Response (`ListRotationOverridesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RotationOverrides` | list<[RotationOverride](shapes-1.md#rotationoverride)> |  | A list of rotation overrides in the specified time range. |
| `NextToken` | string | length 0..2048; pattern `^[\\\/a-zA-Z0-9_+=\-]*$` | The token for the next set of items to return. Use this token to get the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListRotationShifts`

- Returns a list of shifts generated by an existing rotation in the system.
- HTTP: `POST /` with `X-Amz-Target: SSMContacts.ListRotationShifts`
- CLI: `aws ssm-contacts list-rotation-shifts`
- boto3: `list_rotation_shifts` (client `ssm-contacts`)
- IAM actions: `ssm-contacts:ListRotationShifts`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `RotationShifts`, pageSize `MaxResults`

Request (`ListRotationShiftsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RotationId` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The Amazon Resource Name (ARN) of the rotation to retrieve shift information about. |
| `StartTime` | timestamp | no |  | The date and time for the beginning of the time range to list shifts for. |
| `EndTime` | timestamp | yes |  | The date and time for the end of the time range to list shifts for. |
| `NextToken` | string | no | length 0..2048; pattern `^[\\\/a-zA-Z0-9_+=\-]*$` | A token to start the list. Use this token to get the next set of results. |
| `MaxResults` | integer | no | range 0..1024 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |

Response (`ListRotationShiftsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RotationShifts` | list<[RotationShift](shapes-1.md#rotationshift)> |  | Information about shifts that meet the filter criteria. |
| `NextToken` | string | length 0..2048; pattern `^[\\\/a-zA-Z0-9_+=\-]*$` | The token for the next set of items to return. Use this token to get the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListRotations`

- Retrieves a list of on-call rotations.
- HTTP: `POST /` with `X-Amz-Target: SSMContacts.ListRotations`
- CLI: `aws ssm-contacts list-rotations`
- boto3: `list_rotations` (client `ssm-contacts`)
- IAM actions: `ssm-contacts:ListRotations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Rotations`, pageSize `MaxResults`

Request (`ListRotationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RotationNamePrefix` | string | no | length 1..255; pattern `^[a-zA-Z0-9_\-\s\.]*$` | A filter to include rotations in list results based on their common prefix. For example, entering prod returns a list of all rotation names that begin with `prod`, such as `production` and `prod-1`. |
| `NextToken` | string | no | length 0..2048; pattern `^[\\\/a-zA-Z0-9_+=\-]*$` | A token to start the list. Use this token to get the next set of results. |
| `MaxResults` | integer | no | range 0..1024 | The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results. |

Response (`ListRotationsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string | length 0..2048; pattern `^[\\\/a-zA-Z0-9_+=\-]*$` | The token for the next set of items to return. Use this token to get the next set of results. |
| `Rotations` | list<[Rotation](shapes-1.md#rotation)> |  | Information about rotations that meet the filter criteria. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Lists the tags of a contact, escalation plan, rotation, or on-call schedule.
- HTTP: `POST /` with `X-Amz-Target: SSMContacts.ListTagsForResource`
- CLI: `aws ssm-contacts list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `ssm-contacts`)
- IAM actions: `ssm-contacts:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..1011 | The Amazon Resource Name (ARN) of the contact, escalation plan, rotation, or on-call schedule. |

Response (`ListTagsForResourceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..50 | The tags related to the contact or escalation plan. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutContactPolicy`

- Adds a resource policy to the specified contact or escalation plan. The resource policy is used to share the contact or escalation plan using Resource Access Manager (RAM). For more information about cross-account sharing, see [Setting up cross-account functionality](https://docs.aws.amazon.com/incident-manager/latest/userguide/xa.html).
- HTTP: `POST /` with `X-Amz-Target: SSMContacts.PutContactPolicy`
- CLI: `aws ssm-contacts put-contact-policy`
- boto3: `put_contact_policy` (client `ssm-contacts`)
- IAM actions: `ssm-contacts:PutContactPolicy`

Request (`PutContactPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContactArn` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The Amazon Resource Name (ARN) of the contact or escalation plan. |
| `Policy` | string | yes | length 1..395000; pattern `\S` | Details of the resource policy. |

Response (`PutContactPolicyResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `SendActivationCode`

- Sends an activation code to a contact channel. The contact can use this code to activate the contact channel in the console or with the `ActivateChannel` operation. Incident Manager can't engage a contact channel until it has been activated.
- HTTP: `POST /` with `X-Amz-Target: SSMContacts.SendActivationCode`
- CLI: `aws ssm-contacts send-activation-code`
- boto3: `send_activation_code` (client `ssm-contacts`)
- IAM actions: `ssm-contacts:SendActivationCode`

Request (`SendActivationCodeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContactChannelId` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The Amazon Resource Name (ARN) of the contact channel. |

Response (`SendActivationCodeResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DataEncryptionException`](shapes-1.md#dataencryptionexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartEngagement`

- Starts an engagement to a contact or escalation plan. The engagement engages each contact specified in the incident.
- HTTP: `POST /` with `X-Amz-Target: SSMContacts.StartEngagement`
- CLI: `aws ssm-contacts start-engagement`
- boto3: `start_engagement` (client `ssm-contacts`)
- IAM actions: `ssm-contacts:StartEngagement`

Request (`StartEngagementRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContactId` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The Amazon Resource Name (ARN) of the contact being engaged. |
| `Sender` | string | yes | length 0..255; pattern `^[\\a-zA-Z0-9_@#%*+=:?.\/!\s-]*$` | The user that started the engagement. |
| `Subject` | string | yes | length 1..2048; pattern `^[.\s\S]*$` | The secure subject of the message that was sent to the contact. Use this field for engagements to `VOICE` or `EMAIL`. |
| `Content` | string | yes | length 1..8192; pattern `^[.\s\S]*$` | The secure content of the message that was sent to the contact. Use this field for engagements to `VOICE` or `EMAIL`. |
| `PublicSubject` | string | no | length 1..2048; pattern `^[.\s\S]*$` | The insecure subject of the message that was sent to the contact. Use this field for engagements to `SMS`. |
| `PublicContent` | string | no | length 1..8192; pattern `^[.\s\S]*$` | The insecure content of the message that was sent to the contact. Use this field for engagements to `SMS`. |
| `IncidentId` | string | no | length 0..1024; pattern `^[\\a-zA-Z0-9_@#%*+=:?.\/!\s-]*$` | The ARN of the incident that the engagement is part of. |
| `IdempotencyToken` | string | no | length 0..2048; pattern `^[\\\/a-zA-Z0-9_+=\-]*$` | A token ensuring that the operation is called only once with the specified details. |

Response (`StartEngagementResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EngagementArn` | string | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The ARN of the engagement. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DataEncryptionException`](shapes-1.md#dataencryptionexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StopEngagement`

- Stops an engagement before it finishes the final stage of the escalation plan or engagement plan. Further contacts aren't engaged.
- HTTP: `POST /` with `X-Amz-Target: SSMContacts.StopEngagement`
- CLI: `aws ssm-contacts stop-engagement`
- boto3: `stop_engagement` (client `ssm-contacts`)
- IAM actions: `ssm-contacts:StopEngagement`

Request (`StopEngagementRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EngagementId` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The Amazon Resource Name (ARN) of the engagement. |
| `Reason` | string | no | length 0..255; pattern `^[.\s\S]*$` | The reason that you're stopping the engagement. |

Response (`StopEngagementResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Tags a contact or escalation plan. You can tag only contacts and escalation plans in the first region of your replication set.
- HTTP: `POST /` with `X-Amz-Target: SSMContacts.TagResource`
- CLI: `aws ssm-contacts tag-resource`
- boto3: `tag_resource` (client `ssm-contacts`)
- IAM actions: `ssm-contacts:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..1011 | The Amazon Resource Name (ARN) of the contact or escalation plan. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes | length 0..50 | A list of tags that you are adding to the contact or escalation plan. |

Response (`TagResourceResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes tags from the specified resource.
- HTTP: `POST /` with `X-Amz-Target: SSMContacts.UntagResource`
- CLI: `aws ssm-contacts untag-resource`
- boto3: `untag_resource` (client `ssm-contacts`)
- IAM actions: `ssm-contacts:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..1011 | The Amazon Resource Name (ARN) of the contact or escalation plan. |
| `TagKeys` | list<string> | yes | length 0..50 | The key of the tag that you want to remove. |

Response (`UntagResourceResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateContact`

- Updates the contact or escalation plan specified.
- HTTP: `POST /` with `X-Amz-Target: SSMContacts.UpdateContact`
- CLI: `aws ssm-contacts update-contact`
- boto3: `update_contact` (client `ssm-contacts`)
- IAM actions: `ssm-contacts:AssociateContact`, `ssm-contacts:UpdateContact`

Request (`UpdateContactRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContactId` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The Amazon Resource Name (ARN) of the contact or escalation plan you're updating. |
| `DisplayName` | string | no | length 0..255; pattern `^[\p{L}\p{Z}\p{N}_.\-]*$` | The full name of the contact or escalation plan. |
| `Plan` | [Plan](shapes-1.md#plan) | no |  | A list of stages. A contact has an engagement plan with stages for specified contact channels. An escalation plan uses these stages to contact specified contacts. |

Response (`UpdateContactResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`DataEncryptionException`](shapes-1.md#dataencryptionexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateContactChannel`

- Updates a contact's contact channel.
- HTTP: `POST /` with `X-Amz-Target: SSMContacts.UpdateContactChannel`
- CLI: `aws ssm-contacts update-contact-channel`
- boto3: `update_contact_channel` (client `ssm-contacts`)
- IAM actions: `ssm-contacts:UpdateContactChannel`

Request (`UpdateContactChannelRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContactChannelId` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The Amazon Resource Name (ARN) of the contact channel you want to update. |
| `Name` | string | no | length 1..255; pattern `^[\p{L}\p{Z}\p{N}_.\-]*$` | The name of the contact channel. |
| `DeliveryAddress` | [ContactChannelAddress](shapes-1.md#contactchanneladdress) | no |  | The details that Incident Manager uses when trying to engage the contact channel. |

Response (`UpdateContactChannelResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`DataEncryptionException`](shapes-1.md#dataencryptionexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateRotation`

- Updates the information specified for an on-call rotation.
- HTTP: `POST /` with `X-Amz-Target: SSMContacts.UpdateRotation`
- CLI: `aws ssm-contacts update-rotation`
- boto3: `update_rotation` (client `ssm-contacts`)
- IAM actions: `ssm-contacts:UpdateRotation`

Request (`UpdateRotationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RotationId` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):ssm-contacts:[-\w+=\/,.@]*:[0-9]+:([\w+=\/,.@:-]+)*$` | The Amazon Resource Name (ARN) of the rotation to update. |
| `ContactIds` | list<string> | no | length 1..30 | The Amazon Resource Names (ARNs) of the contacts to include in the updated rotation.<br>Note:<br>Only the `PERSONAL` contact type is supported. The contact types `ESCALATION` and `ONCALL_SCHEDULE` are not supported for this operation.<br>The order in which you list the contacts is their shift order in the rotation schedule. |
| `StartTime` | timestamp | no |  | The date and time the rotation goes into effect. |
| `TimeZoneId` | string | no | length 1..255; pattern `^[:a-zA-Z0-9_\-\s\.\\/]*$` | The time zone to base the updated rotation’s activity on, in Internet Assigned Numbers Authority (IANA) format. For example: "America/Los_Angeles", "UTC", or "Asia/Seoul". For more information, see the [Time Zone Database](https://www.iana.org/time-zones) on the IANA website.<br>Note:<br>Designators for time zones that don’t support Daylight Savings Time Rules, such as Pacific Standard Time (PST), aren't supported. |
| `Recurrence` | [RecurrenceSettings](shapes-1.md#recurrencesettings) | yes |  | Information about how long the updated rotation lasts before restarting at the beginning of the shift order. |

Response (`UpdateRotationResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ssm-contacts/service/2021-05-03/ssm-contacts-2021-05-03.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ssm-contacts.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/ssm-contacts/2021-05-03/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ssm-contacts/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
