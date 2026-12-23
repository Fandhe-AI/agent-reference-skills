---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/mailmanager/service/2023-10-17/mailmanager-2023-10-17.json
---

# MailManager data types (mailmanager) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `mailmanager`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/mailmanager/service/2023-10-17/mailmanager-2023-10-17.json#L2551-L2557 (shape `DropAction`, lines 2551-2557 of the model file, verbatim):

```json
    "com.amazonaws.mailmanager#DropAction": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>This action causes processing to stop and the email to be dropped. If the action applies only to certain recipients, only those recipients are dropped, and processing continues for other recipients.</p>"
      }
    },
```

## Options / Props

### AcceptAction

- Kind: enum

| Value | Description |
|---|---|
| `ALLOW` |  |
| `DENY` |  |

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- Occurs when a user is denied access to a specific resource or action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ActionFailurePolicy

- Kind: enum

| Value | Description |
|---|---|
| `CONTINUE` |  |
| `DROP` |  |

### AddHeaderAction

- Kind: structure
- The action to add a header to a message. When executed, this action will add the given header to the message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HeaderName` | string | yes | length 1..64; pattern `^[xX]\-[a-zA-Z0-9\-]+$` | The name of the header to add to an email. The header must be prefixed with "X-". Headers are added regardless of whether the header name pre-existed in the email. |
| `HeaderValue` | string | yes | length 1..128 | The value of the header to add to the email. |

### AddonInstance

- Kind: structure
- An Add On instance represents a specific configuration of an Add On.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AddonInstanceId` | string | no | length 4..67; pattern `^ai-[a-zA-Z0-9]{1,64}$` | The unique ID of the Add On instance. |
| `AddonSubscriptionId` | string | no | length 4..67; pattern `^as-[a-zA-Z0-9]{1,64}$` | The subscription ID for the instance. |
| `AddonName` | string | no |  | The name of the Add On for the instance. |
| `AddonInstanceArn` | string | no |  | The Amazon Resource Name (ARN) of the Add On instance. |
| `CreatedTimestamp` | timestamp | no |  | The timestamp of when the Add On instance was created. |

### AddonSubscription

- Kind: structure
- A subscription for an Add On representing the acceptance of its terms of use and additional pricing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AddonSubscriptionId` | string | no | length 4..67; pattern `^as-[a-zA-Z0-9]{1,64}$` | The unique ID of the Add On subscription. |
| `AddonName` | string | no |  | The name of the Add On. |
| `AddonSubscriptionArn` | string | no |  | The Amazon Resource Name (ARN) of the Add On subscription. |
| `CreatedTimestamp` | timestamp | no |  | The timestamp of when the Add On subscription was created. |

### AddressFilter

- Kind: structure
- Filtering options for ListMembersOfAddressList operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AddressPrefix` | string | no | length 1..320; sensitive | Filter to limit the results to addresses having the provided prefix. |

### AddressList

- Kind: structure
- An address list contains a list of emails and domains that are used in MailManager Ingress endpoints and Rules for email management.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AddressListId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9-]+$` | The identifier of the address list. |
| `AddressListArn` | string | yes |  | The Amazon Resource Name (ARN) of the address list. |
| `AddressListName` | string | yes | length 1..255; pattern `^[a-zA-Z0-9_.-]+$` | The user-friendly name of the address list. |
| `CreatedTimestamp` | timestamp | yes |  | The timestamp of when the address list was created. |
| `LastUpdatedTimestamp` | timestamp | yes |  | The timestamp of when the address list was last updated. |

### Analysis

- Kind: structure
- The result of an analysis can be used in conditions to trigger actions. Analyses can inspect the email content and report a certain aspect of the email.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Analyzer` | string | yes | pattern `^[a-zA-Z0-9:_/+=,@.#-]+$` | The Amazon Resource Name (ARN) of an Add On. |
| `ResultField` | string | yes | length 1..256; pattern `^(addon\.)?[\sa-zA-Z0-9_]+$` | The returned value from an Add On. |

### Archive

- Kind: structure
- An archive resource for storing and retaining emails.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ArchiveId` | string | yes | length 1..66 | The unique identifier of the archive. |
| `ArchiveName` | string | no | length 1..64; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*[a-zA-Z0-9]$` | The unique name assigned to the archive. |
| `ArchiveState` | [ArchiveState](shapes-1.md#archivestate) | no |  | The current state of the archive:<br>- `ACTIVE` – The archive is ready and available for use.<br>- `PENDING_DELETION` – The archive has been marked for deletion and will be permanently deleted in 30 days. No further modifications can be made in this state. |
| `LastUpdatedTimestamp` | timestamp | no |  | The timestamp of when the archive was last updated. |

### ArchiveAction

- Kind: structure
- The action to archive the email by delivering the email to an Amazon SES archive.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActionFailurePolicy` | [ActionFailurePolicy](shapes-1.md#actionfailurepolicy) | no |  | A policy that states what to do in the case of failure. The action will fail if there are configuration errors. For example, the specified archive has been deleted. |
| `TargetArchive` | string | yes | length 1..2048; pattern `^[a-zA-Z0-9:_/+=,@.#-]+$` | The identifier of the archive to send the email to. |

### ArchiveBooleanEmailAttribute

- Kind: enum

| Value | Description |
|---|---|
| `HAS_ATTACHMENTS` |  |

### ArchiveBooleanExpression

- Kind: structure
- A boolean expression to evaluate email attribute values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Evaluate` | [ArchiveBooleanToEvaluate](shapes-1.md#archivebooleantoevaluate) | yes |  | The email attribute value to evaluate. |
| `Operator` | [ArchiveBooleanOperator](shapes-1.md#archivebooleanoperator) | yes |  | The boolean operator to use for evaluation. |

### ArchiveBooleanOperator

- Kind: enum

| Value | Description |
|---|---|
| `IS_TRUE` |  |
| `IS_FALSE` |  |

### ArchiveBooleanToEvaluate

- Kind: union
- The attribute to evaluate in a boolean expression.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attribute` | [ArchiveBooleanEmailAttribute](shapes-1.md#archivebooleanemailattribute) | no |  | The name of the email attribute to evaluate. |

### ArchiveFilterCondition

- Kind: union
- A filter condition used to include or exclude emails when exporting from or searching an archive.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StringExpression` | [ArchiveStringExpression](shapes-1.md#archivestringexpression) | no |  | A string expression to evaluate against email attributes. |
| `BooleanExpression` | [ArchiveBooleanExpression](shapes-1.md#archivebooleanexpression) | no |  | A boolean expression to evaluate against email attributes. |

### ArchiveFilters

- Kind: structure
- A set of filter conditions to include and/or exclude emails.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Include` | list<[ArchiveFilterCondition](shapes-1.md#archivefiltercondition)> | no | length 0..10 | The filter conditions for emails to include. |
| `Unless` | list<[ArchiveFilterCondition](shapes-1.md#archivefiltercondition)> | no | length 0..10 | The filter conditions for emails to exclude. |

### ArchiveRetention

- Kind: union
- The retention policy for an email archive that specifies how long emails are kept before being automatically deleted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RetentionPeriod` | [RetentionPeriod](shapes-1.md#retentionperiod) | no |  | The enum value sets the period for retaining emails in an archive. |

### ArchiveState

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `PENDING_DELETION` |  |

### ArchiveStringEmailAttribute

- Kind: enum

| Value | Description |
|---|---|
| `TO` |  |
| `FROM` |  |
| `CC` |  |
| `SUBJECT` |  |
| `MESSAGE_ID` |  |
| `IN_REPLY_TO` |  |
| `REFERENCES` |  |
| `REPLY_TO` |  |
| `ENVELOPE_TO` |  |
| `ENVELOPE_FROM` |  |

### ArchiveStringExpression

- Kind: structure
- A string expression to evaluate an email attribute value against one or more string values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Evaluate` | [ArchiveStringToEvaluate](shapes-1.md#archivestringtoevaluate) | yes |  | The attribute of the email to evaluate. |
| `Operator` | [ArchiveStringOperator](shapes-1.md#archivestringoperator) | yes |  | The operator to use when evaluating the string values. |
| `Values` | list<string> | yes | length 1..10 | The list of string values to evaluate the email attribute against. |

### ArchiveStringOperator

- Kind: enum

| Value | Description |
|---|---|
| `CONTAINS` |  |

### ArchiveStringToEvaluate

- Kind: union
- Specifies the email attribute to evaluate in a string expression.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attribute` | [ArchiveStringEmailAttribute](shapes-1.md#archivestringemailattribute) | no |  | The name of the email attribute to evaluate. |

### BounceAction

- Kind: structure
- The action to send a bounce response for the email. When executed, this action generates a non-delivery report (bounce) back to the sender.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActionFailurePolicy` | [ActionFailurePolicy](shapes-1.md#actionfailurepolicy) | no |  | A policy that states what to do in the case of failure. The action will fail if there are configuration errors. For example, the caller does not have the permissions to call the SendBounce API. |
| `RoleArn` | string | yes | length 20..2048; pattern `^[a-zA-Z0-9:_/+=,@.#-]+$` | The Amazon Resource Name (ARN) of the IAM role to use to send the bounce message. |
| `Sender` | string | yes | length 0..254; pattern `^[a-zA-Z0-9._+-]+@[a-zA-Z0-9.-]+$`; sensitive | The sender email address of the bounce message. |
| `StatusCode` | string | yes | length 5..9; pattern `^[45]\.[0-9]{1,3}\.[0-9]{1,3}$` | The enhanced status code for the bounce, in the format of x.y.z (e.g. 5.1.1). |
| `SmtpReplyCode` | string | yes | length 3..3; pattern `^[45][0-9][0-9]$` | The SMTP reply code for the bounce, as defined by RFC 5321. |
| `DiagnosticMessage` | string | yes | length 1..256; pattern `^[\x20-\x7e]+$`; sensitive | The diagnostic message included in the Diagnostic-Code header of the bounce. |
| `Message` | string | no | length 1..500; pattern `^[\r\n\x20-\x7e]+$`; sensitive | The human-readable text to include in the bounce message. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request configuration has conflicts. For details, see the accompanying error message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DeliverToMailboxAction

- Kind: structure
- This action to delivers an email to a mailbox.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActionFailurePolicy` | [ActionFailurePolicy](shapes-1.md#actionfailurepolicy) | no |  | A policy that states what to do in the case of failure. The action will fail if there are configuration errors. For example, the mailbox ARN is no longer valid. |
| `MailboxArn` | string | yes | length 1..2048; pattern `^[a-zA-Z0-9:_/+=,@.#-]+$` | The Amazon Resource Name (ARN) of a WorkMail organization to deliver the email to. |
| `RoleArn` | string | yes | length 20..2048; pattern `^[a-zA-Z0-9:_/+=,@.#-]+$` | The Amazon Resource Name (ARN) of an IAM role to use to execute this action. The role must have access to the workmail:DeliverToMailbox API. |

### DeliverToQBusinessAction

- Kind: structure
- The action to deliver incoming emails to an Amazon Q Business application for indexing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActionFailurePolicy` | [ActionFailurePolicy](shapes-1.md#actionfailurepolicy) | no |  | A policy that states what to do in the case of failure. The action will fail if there are configuration errors. For example, the specified application has been deleted or the role lacks necessary permissions to call the `qbusiness:BatchPutDocument` API. |
| `ApplicationId` | string | yes | length 36..36; pattern `^[a-z0-9-]+$` | The unique identifier of the Amazon Q Business application instance where the email content will be delivered. |
| `IndexId` | string | yes | length 36..36; pattern `^[a-z0-9-]+$` | The identifier of the knowledge base index within the Amazon Q Business application where the email content will be stored and indexed. |
| `RoleArn` | string | yes | length 20..2048; pattern `^[a-zA-Z0-9:_/+=,@.#-]+$` | The Amazon Resource Name (ARN) of the IAM Role to use while delivering to Amazon Q Business. This role must have access to the `qbusiness:BatchPutDocument` API for the given application and index. |

### DropAction

- Kind: structure
- This action causes processing to stop and the email to be dropped. If the action applies only to certain recipients, only those recipients are dropped, and processing continues for other recipients.

(no members)

### Envelope

- Kind: structure
- The SMTP envelope information of the email.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Helo` | string | no |  | The HELO used by the host from which the email was received. |
| `From` | string | no |  | The RCPT FROM given by the host from which the email was received. |
| `To` | list<string> | no |  | All SMTP TO entries given by the host from which the email was received. |

### ExportDestinationConfiguration

- Kind: union
- The destination configuration for delivering exported email data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3` | [S3ExportDestinationConfiguration](shapes-1.md#s3exportdestinationconfiguration) | no |  | Configuration for delivering to an Amazon S3 bucket. |

### ExportState

- Kind: enum

| Value | Description |
|---|---|
| `QUEUED` |  |
| `PREPROCESSING` |  |
| `PROCESSING` |  |
| `COMPLETED` |  |
| `FAILED` |  |
| `CANCELLED` |  |

### ExportStatus

- Kind: structure
- The current status of an archive export job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubmissionTimestamp` | timestamp | no |  | The timestamp of when the export job was submitted. |
| `CompletionTimestamp` | timestamp | no |  | The timestamp of when the export job completed (if finished). |
| `State` | [ExportState](shapes-1.md#exportstate) | no |  | The current state of the export job. |
| `ErrorMessage` | string | no |  | An error message if the export job failed. |

### ExportSummary

- Kind: structure
- Summary statuses of an archive export job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExportId` | string | no | length 1..64 | The unique identifier of the export job. |
| `Status` | [ExportStatus](shapes-1.md#exportstatus) | no |  | The current status of the export job. |

### ImportDataFormat

- Kind: structure
- The import data format contains the specifications of the input file that would be passed to the address list import job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImportDataType` | [ImportDataType](shapes-1.md#importdatatype) | yes |  | The type of file that would be passed as an input for the address list import job. |

### ImportDataType

- Kind: enum

| Value | Description |
|---|---|
| `CSV` |  |
| `JSON` |  |

### ImportJob

- Kind: structure
- Details about an import job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9-]+$` | The identifier of the import job. |
| `Name` | string | yes | length 1..255; pattern `^[a-zA-Z0-9_.-]+$` | A user-friendly name for the import job. |
| `Status` | [ImportJobStatus](shapes-1.md#importjobstatus) | yes |  | The status of the import job. |
| `PreSignedUrl` | string | yes | sensitive | The pre-signed URL target for uploading the input file. |
| `ImportedItemsCount` | integer | no |  | The number of addresses in the input that were successfully imported into the address list. |
| `FailedItemsCount` | integer | no |  | The number of addresses in the input that failed to get imported into address list. |
| `ImportDataFormat` | [ImportDataFormat](shapes-1.md#importdataformat) | yes |  | The format of the input for the import job. |
| `AddressListId` | string | yes | length 1..255; pattern `^[a-zA-Z0-9-]+$` | The unique identifier of the address list the import job was created for. |
| `CreatedTimestamp` | timestamp | yes |  | The timestamp of when the import job was created. |
| `StartTimestamp` | timestamp | no |  | The timestamp of when the import job was started. |
| `CompletedTimestamp` | timestamp | no |  | The timestamp of when the import job was completed. |
| `Error` | string | no |  | The reason for failure of an import job. |

### ImportJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATED` |  |
| `PROCESSING` |  |
| `COMPLETED` |  |
| `FAILED` |  |
| `STOPPED` |  |

### IngressAddressListEmailAttribute

- Kind: enum

| Value | Description |
|---|---|
| `RECIPIENT` |  |

### IngressAnalysis

- Kind: structure
- The Add On ARN and its returned value that is evaluated in a policy statement's conditional expression to either deny or block the incoming email.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Analyzer` | string | yes | pattern `^[a-zA-Z0-9:_/+=,@.#-]+$` | The Amazon Resource Name (ARN) of an Add On. |
| `ResultField` | string | yes | length 1..256; pattern `^(addon\.)?[\sa-zA-Z0-9_]+$` | The returned value from an Add On. |

### IngressBooleanExpression

- Kind: structure
- The structure for a boolean condition matching on the incoming mail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Evaluate` | [IngressBooleanToEvaluate](shapes-1.md#ingressbooleantoevaluate) | yes |  | The operand on which to perform a boolean condition operation. |
| `Operator` | [IngressBooleanOperator](shapes-1.md#ingressbooleanoperator) | yes |  | The matching operator for a boolean condition expression. |

### IngressBooleanOperator

- Kind: enum

| Value | Description |
|---|---|
| `IS_TRUE` |  |
| `IS_FALSE` |  |

### IngressBooleanToEvaluate

- Kind: union
- The union type representing the allowed types of operands for a boolean condition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Analysis` | [IngressAnalysis](shapes-1.md#ingressanalysis) | no |  | The structure type for a boolean condition stating the Add On ARN and its returned value. |
| `IsInAddressList` | [IngressIsInAddressList](shapes-1.md#ingressisinaddresslist) | no |  | The structure type for a boolean condition that provides the address lists to evaluate incoming traffic on. |

### IngressIpOperator

- Kind: enum

| Value | Description |
|---|---|
| `CIDR_MATCHES` |  |
| `NOT_CIDR_MATCHES` |  |

### IngressIpToEvaluate

- Kind: union
- The structure for an IP based condition matching on the incoming mail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attribute` | [IngressIpv4Attribute](shapes-1.md#ingressipv4attribute) | no |  | An enum type representing the allowed attribute types for an IP condition. |

### IngressIpv4Attribute

- Kind: enum

| Value | Description |
|---|---|
| `SENDER_IP` |  |

### IngressIpv4Expression

- Kind: structure
- The union type representing the allowed types for the left hand side of an IP condition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Evaluate` | [IngressIpToEvaluate](shapes-1.md#ingressiptoevaluate) | yes |  | The left hand side argument of an IP condition expression. |
| `Operator` | [IngressIpOperator](shapes-1.md#ingressipoperator) | yes |  | The matching operator for an IP condition expression. |
| `Values` | list<string> | yes |  | The right hand side argument of an IP condition expression. |

### IngressIpv6Attribute

- Kind: enum

| Value | Description |
|---|---|
| `SENDER_IPV6` |  |

### IngressIpv6Expression

- Kind: structure
- The union type representing the allowed types for the left hand side of an IPv6 condition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Evaluate` | [IngressIpv6ToEvaluate](shapes-1.md#ingressipv6toevaluate) | yes |  | The left hand side argument of an IPv6 condition expression. |
| `Operator` | [IngressIpOperator](shapes-1.md#ingressipoperator) | yes |  | The matching operator for an IPv6 condition expression. |
| `Values` | list<string> | yes |  | The right hand side argument of an IPv6 condition expression. |

### IngressIpv6ToEvaluate

- Kind: union
- The structure for an IPv6 based condition matching on the incoming mail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attribute` | [IngressIpv6Attribute](shapes-1.md#ingressipv6attribute) | no |  | An enum type representing the allowed attribute types for an IPv6 condition. |

### IngressIsInAddressList

- Kind: structure
- The address lists and the address list attribute value that is evaluated in a policy statement's conditional expression to either deny or block the incoming email.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attribute` | [IngressAddressListEmailAttribute](shapes-1.md#ingressaddresslistemailattribute) | yes |  | The email attribute that needs to be evaluated against the address list. |
| `AddressLists` | list<string> | yes | length 1..1 | The address lists that will be used for evaluation. |

### IngressPoint

- Kind: structure
- The structure of an ingress endpoint resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IngressPointName` | string | yes | length 3..63; pattern `^[A-Za-z0-9_\-]+$` | A user friendly name for the ingress endpoint resource. |
| `IngressPointId` | string | yes | length 1..100 | The identifier of the ingress endpoint resource. |
| `Status` | [IngressPointStatus](shapes-1.md#ingresspointstatus) | yes |  | The status of the ingress endpoint resource. |
| `Type` | [IngressPointType](shapes-1.md#ingresspointtype) | yes |  | The type of ingress endpoint resource. |
| `ARecord` | string | no |  | The DNS A Record that identifies your ingress endpoint. Configure your DNS Mail Exchange (MX) record with this value to route emails to Mail Manager. |
| `RuleSetId` | string | no | length 1..100 | The identifier of the rule set resource associated with the ingress endpoint. |
| `TrafficPolicyId` | string | no | length 1..100 | The identifier of the traffic policy resource associated with the ingress endpoint. |

### IngressPointAuthConfiguration

- Kind: structure
- The authentication configuration for the ingress endpoint resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IngressPointPasswordConfiguration` | [IngressPointPasswordConfiguration](shapes-1.md#ingresspointpasswordconfiguration) | no |  | The ingress endpoint password configuration for the ingress endpoint resource. |
| `SecretArn` | string | no | pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc):secretsmanager:[a-z0-9-]+:\d{12}:secret:[a-zA-Z0-9/_+=,.@-]+$` | The ingress endpoint SecretsManager::Secret ARN configuration for the ingress endpoint resource. |
| `TlsAuthConfiguration` | [TlsAuthConfiguration](shapes-1.md#tlsauthconfiguration) | no |  | The mutual TLS authentication configuration for the ingress endpoint resource. |

### IngressPointConfiguration

- Kind: union
- The configuration of the ingress endpoint resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SmtpPassword` | string | no | length 8..64; pattern `^[A-Za-z0-9!@#$%^&*()_+\-=\[\]{}\|.,?]+$`; sensitive | The password of the ingress endpoint resource. |
| `SecretArn` | string | no | pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc):secretsmanager:[a-z0-9-]+:\d{12}:secret:[a-zA-Z0-9/_+=,.@-]+$` | The SecretsManager::Secret ARN of the ingress endpoint resource. |
| `TlsAuthConfiguration` | [TlsAuthConfiguration](shapes-1.md#tlsauthconfiguration) | no |  | The mutual TLS authentication configuration of the ingress endpoint resource. |

### IngressPointPasswordConfiguration

- Kind: structure
- The password configuration of the ingress endpoint resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SmtpPasswordVersion` | string | no |  | The current password expiry timestamp of the ingress endpoint resource. |
| `PreviousSmtpPasswordVersion` | string | no |  | The previous password version of the ingress endpoint resource. |
| `PreviousSmtpPasswordExpiryTimestamp` | timestamp | no |  | The previous password expiry timestamp of the ingress endpoint resource. |

### IngressPointStatus

- Kind: enum

| Value | Description |
|---|---|
| `PROVISIONING` |  |
| `DEPROVISIONING` |  |
| `UPDATING` |  |
| `ACTIVE` |  |
| `CLOSED` |  |
| `FAILED` |  |
| `ASSOCIATED_VPC_ENDPOINT_DOES_NOT_EXIST` |  |

### IngressPointStatusToUpdate

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `CLOSED` |  |

### IngressPointType

- Kind: enum

| Value | Description |
|---|---|
| `OPEN` |  |
| `AUTH` |  |
| `MTLS` |  |

### IngressStringEmailAttribute

- Kind: enum

| Value | Description |
|---|---|
| `RECIPIENT` |  |

### IngressStringExpression

- Kind: structure
- The structure for a string based condition matching on the incoming mail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Evaluate` | [IngressStringToEvaluate](shapes-1.md#ingressstringtoevaluate) | yes |  | The left hand side argument of a string condition expression. |
| `Operator` | [IngressStringOperator](shapes-1.md#ingressstringoperator) | yes |  | The matching operator for a string condition expression. |
| `Values` | list<string> | yes |  | The right hand side argument of a string condition expression. |

### IngressStringOperator

- Kind: enum

| Value | Description |
|---|---|
| `EQUALS` |  |
| `NOT_EQUALS` |  |
| `STARTS_WITH` |  |
| `ENDS_WITH` |  |
| `CONTAINS` |  |

### IngressStringToEvaluate

- Kind: union
- The union type representing the allowed types for the left hand side of a string condition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attribute` | [IngressStringEmailAttribute](shapes-1.md#ingressstringemailattribute) | no |  | The enum type representing the allowed attribute types for a string condition. |
| `Analysis` | [IngressAnalysis](shapes-1.md#ingressanalysis) | no |  | The structure type for a string condition stating the Add On ARN and its returned value. |

### IngressTlsAttribute

- Kind: enum

| Value | Description |
|---|---|
| `TLS_PROTOCOL` |  |

### IngressTlsProtocolAttribute

- Kind: enum

| Value | Description |
|---|---|
| `TLS1_2` |  |
| `TLS1_3` |  |

### IngressTlsProtocolExpression

- Kind: structure
- The structure for a TLS related condition matching on the incoming mail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Evaluate` | [IngressTlsProtocolToEvaluate](shapes-1.md#ingresstlsprotocoltoevaluate) | yes |  | The left hand side argument of a TLS condition expression. |
| `Operator` | [IngressTlsProtocolOperator](shapes-1.md#ingresstlsprotocoloperator) | yes |  | The matching operator for a TLS condition expression. |
| `Value` | [IngressTlsProtocolAttribute](shapes-1.md#ingresstlsprotocolattribute) | yes |  | The right hand side argument of a TLS condition expression. |

### IngressTlsProtocolOperator

- Kind: enum

| Value | Description |
|---|---|
| `MINIMUM_TLS_VERSION` |  |
| `IS` |  |

### IngressTlsProtocolToEvaluate

- Kind: union
- The union type representing the allowed types for the left hand side of a TLS condition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attribute` | [IngressTlsAttribute](shapes-1.md#ingresstlsattribute) | no |  | The enum type representing the allowed attribute types for the TLS condition. |

### InvokeLambdaAction

- Kind: structure
- The action to invoke an Amazon Web Services Lambda function for processing the email.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActionFailurePolicy` | [ActionFailurePolicy](shapes-1.md#actionfailurepolicy) | no |  | A policy that states what to do in the case of failure. The action will fail if there are configuration errors. For example, the Amazon Web Services Lambda function no longer exists. |
| `FunctionArn` | string | yes | length 20..2048; pattern `^[a-zA-Z0-9:_/+=,@.#-]+$` | The Amazon Resource Name (ARN) of the Lambda function to invoke. |
| `InvocationType` | [LambdaInvocationType](shapes-1.md#lambdainvocationtype) | yes |  | The invocation type of the Lambda function. Use EVENT for asynchronous invocation or REQUEST_RESPONSE for synchronous invocation. |
| `RoleArn` | string | yes | length 20..2048; pattern `^[a-zA-Z0-9:_/+=,@.#-]+$` | The Amazon Resource Name (ARN) of the IAM role to use to invoke the Lambda function. |
| `RetryTimeMinutes` | integer | no | range 0..2160 | The maximum time in minutes that the email processing can be retried if the Lambda invocation fails. The maximum value is 2160 minutes (36 hours). |

### IpType

- Kind: enum

| Value | Description |
|---|---|
| `IPV4` |  |
| `DUAL_STACK` |  |

### LambdaInvocationType

- Kind: enum

| Value | Description |
|---|---|
| `EVENT` |  |
| `REQUEST_RESPONSE` |  |

### MailFrom

- Kind: enum

| Value | Description |
|---|---|
| `REPLACE` |  |
| `PRESERVE` |  |

### MessageBody

- Kind: structure
- The textual body content of an email message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Text` | string | no |  | The plain text body content of the message. |
| `Html` | string | no |  | The HTML body content of the message. |
| `MessageMalformed` | boolean | no |  | A flag indicating if the email was malformed. |

### Metadata

- Kind: structure
- The metadata about the email.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Timestamp` | timestamp | no |  | The timestamp of when the email was received. |
| `IngressPointId` | string | no | length 1..100 | The ID of the ingress endpoint through which the email was received. |
| `TrafficPolicyId` | string | no | length 1..100 | The ID of the traffic policy that was in effect when the email was received. |
| `RuleSetId` | string | no | length 1..100 | The ID of the rule set that processed the email. |
| `SenderHostname` | string | no |  | The name of the host from which the email was received. |
| `SenderIpAddress` | string | no | sensitive | The IP address of the host from which the email was received. |
| `TlsCipherSuite` | string | no |  | The TLS cipher suite used to communicate with the host from which the email was received. |
| `TlsProtocol` | string | no |  | The TLS protocol used to communicate with the host from which the email was received. |
| `SendingMethod` | string | no |  | The name of the API call used when sent through a configuration set with archiving enabled. |
| `SourceIdentity` | string | no |  | The identity name used to authorize the sending action when sent through a configuration set with archiving enabled. |
| `SendingPool` | string | no |  | The name of the dedicated IP pool used when sent through a configuration set with archiving enabled. |
| `ConfigurationSet` | string | no |  | The name of the configuration set used when sent through a configuration set with archiving enabled. |
| `SourceArn` | string | no |  | Specifies the archived email source, identified by either a Rule Set's ARN with an Archive action, or a Configuration Set's Archive ARN. |

### NetworkConfiguration

- Kind: union
- The network type (IPv4-only, Dual-Stack, PrivateLink) of the ingress endpoint resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PublicNetworkConfiguration` | [PublicNetworkConfiguration](shapes-1.md#publicnetworkconfiguration) | no |  | Specifies the network configuration for the public ingress point. |
| `PrivateNetworkConfiguration` | [PrivateNetworkConfiguration](shapes-1.md#privatenetworkconfiguration) | no |  | Specifies the network configuration for the private ingress point. |

### NoAuthentication

- Kind: structure
- Explicitly indicate that the relay destination server does not require SMTP credential authentication.

(no members)

### PolicyCondition

- Kind: union
- The email traffic filtering conditions which are contained in a traffic policy resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StringExpression` | [IngressStringExpression](shapes-1.md#ingressstringexpression) | no |  | This represents a string based condition matching on the incoming mail. It performs the string operation configured in 'Operator' and evaluates the 'Protocol' object against the 'Value'. |
| `IpExpression` | [IngressIpv4Expression](shapes-1.md#ingressipv4expression) | no |  | This represents an IP based condition matching on the incoming mail. It performs the operation configured in 'Operator' and evaluates the 'Protocol' object against the 'Value'. |
| `Ipv6Expression` | [IngressIpv6Expression](shapes-1.md#ingressipv6expression) | no |  | This represents an IPv6 based condition matching on the incoming mail. It performs the operation configured in 'Operator' and evaluates the 'Protocol' object against the 'Value'. |
| `TlsExpression` | [IngressTlsProtocolExpression](shapes-1.md#ingresstlsprotocolexpression) | no |  | This represents a TLS based condition matching on the incoming mail. It performs the operation configured in 'Operator' and evaluates the 'Protocol' object against the 'Value'. |
| `BooleanExpression` | [IngressBooleanExpression](shapes-1.md#ingressbooleanexpression) | no |  | This represents a boolean type condition matching on the incoming mail. It performs the boolean operation configured in 'Operator' and evaluates the 'Protocol' object against the 'Value'. |

### PolicyStatement

- Kind: structure
- The structure containing traffic policy conditions and actions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Conditions` | list<[PolicyCondition](shapes-1.md#policycondition)> | yes | length 1.. | The list of conditions to apply to incoming messages for filtering email traffic. |
| `Action` | [AcceptAction](shapes-1.md#acceptaction) | yes |  | The action that informs a traffic policy resource to either allow or block the email if it matches a condition in the policy statement. |

### PrivateNetworkConfiguration

- Kind: structure
- Specifies the network configuration for the private ingress point.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcEndpointId` | string | yes | pattern `^vpce-[a-zA-Z0-9]{17}$` | The identifier of the VPC endpoint to associate with this private ingress point. |

### PublicNetworkConfiguration

- Kind: structure
- Specifies the network configuration for the public ingress point.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IpType` | [IpType](shapes-1.md#iptype) | yes | model default `"IPV4"` | The IP address type for the public ingress point. Valid values are IPV4 and DUAL_STACK. |

### Relay

- Kind: structure
- The relay resource that can be used as a rule to relay receiving emails to the destination relay server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RelayId` | string | no | length 1..100; pattern `^[a-zA-Z0-9-]+$` | The unique relay identifier. |
| `RelayName` | string | no | length 1..100; pattern `^[a-zA-Z0-9-_]+$` | The unique relay name. |
| `LastModifiedTimestamp` | timestamp | no |  | The timestamp of when the relay was last modified. |

### RelayAction

- Kind: structure
- The action relays the email via SMTP to another specific SMTP server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActionFailurePolicy` | [ActionFailurePolicy](shapes-1.md#actionfailurepolicy) | no |  | A policy that states what to do in the case of failure. The action will fail if there are configuration errors. For example, the specified relay has been deleted. |
| `Relay` | string | yes | length 1..2048; pattern `^[a-zA-Z0-9:_/+=,@.#-]+$` | The identifier of the relay resource to be used when relaying an email. |
| `MailFrom` | [MailFrom](shapes-1.md#mailfrom) | no |  | This action specifies whether to preserve or replace original mail from address while relaying received emails to a destination server. |

### RelayAuthentication

- Kind: union
- Authentication for the relay destination server—specify the secretARN where the SMTP credentials are stored, or specify an empty NoAuthentication structure if the relay destination server does not require SMTP credential authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretArn` | string | no | pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc):secretsmanager:[a-z0-9-]+:\d{12}:secret:[a-zA-Z0-9/_+=,.@-]+$` | The ARN of the secret created in secrets manager where the relay server's SMTP credentials are stored. |
| `NoAuthentication` | [NoAuthentication](shapes-1.md#noauthentication) | no |  | Keep an empty structure if the relay destination server does not require SMTP credential authentication. |

### ReplaceRecipientAction

- Kind: structure
- This action replaces the email envelope recipients with the given list of recipients. If the condition of this action applies only to a subset of recipients, only those recipients are replaced with the recipients specified in the action. The message contents and headers are unaffected by this action, only the envelope recipients are updated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplaceWith` | list<string> | no | length 1..100 | This action specifies the replacement recipient email addresses to insert. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- Occurs when a requested resource is not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### RetentionPeriod

- Kind: enum

| Value | Description |
|---|---|
| `THREE_MONTHS` |  |
| `SIX_MONTHS` |  |
| `NINE_MONTHS` |  |
| `ONE_YEAR` |  |
| `EIGHTEEN_MONTHS` |  |
| `TWO_YEARS` |  |
| `THIRTY_MONTHS` |  |
| `THREE_YEARS` |  |
| `FOUR_YEARS` |  |
| `FIVE_YEARS` |  |
| `SIX_YEARS` |  |
| `SEVEN_YEARS` |  |
| `EIGHT_YEARS` |  |
| `NINE_YEARS` |  |
| `TEN_YEARS` |  |
| `PERMANENT` |  |

### Row

- Kind: structure
- A result row containing metadata for an archived email message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ArchivedMessageId` | string | no |  | The unique identifier of the archived message. |
| `ReceivedTimestamp` | timestamp | no |  | The timestamp of when the email was received. |
| `Date` | string | no |  | The date the email was sent. |
| `To` | string | no |  | The email addresses in the To header. |
| `From` | string | no |  | The email address of the sender. |
| `Cc` | string | no |  | The email addresses in the CC header. |
| `Subject` | string | no |  | The subject header value of the email. |
| `MessageId` | string | no |  | The unique message ID of the email. |
| `HasAttachments` | boolean | no |  | A flag indicating if the email has attachments. |
| `ReceivedHeaders` | list<string> | no |  | The received headers from the email delivery path. |
| `InReplyTo` | string | no |  | The email message ID this is a reply to. |
| `ReplyTo` | list<string> | no | length ..100 | The email addresses in the Reply-To header. The list has at most 100 entries. |
| `References` | list<string> | no | length ..100 | The message IDs in the References header. The list has at most 100 entries. |
| `XMailer` | string | no |  | The user agent that sent the email. |
| `XOriginalMailer` | string | no |  | The original user agent that sent the email. |
| `XPriority` | string | no |  | The priority level of the email. |
| `IngressPointId` | string | no | length 1..100 | The ID of the ingress endpoint through which the email was received. |
| `SenderHostname` | string | no |  | The name of the host from which the email was received. |
| `SenderIpAddress` | string | no | sensitive | - Mail archived with Mail Manager: The IP address of the client that connects to the ingress endpoint.<br>- Mail sent through a configuration set with the archiving option enabled: The IP address of the client that makes the SendEmail API call. |
| `Envelope` | [Envelope](shapes-1.md#envelope) | no |  | The SMTP envelope information of the email. |
| `SourceArn` | string | no |  | Specifies the archived email source, identified by either a Rule Set's ARN with an Archive action, or a Configuration Set's Archive ARN. |

### Rule

- Kind: structure
- A rule contains conditions, "unless conditions" and actions. For each envelope recipient of an email, if all conditions match and none of the "unless conditions" match, then all of the actions are executed sequentially. Conditions on `TO` or `CC` check the message headers, which are the same for every recipient; use `RECIPIENT` to evaluate each recipient separately. If no conditions are provided, the rule always applies and the actions are implicitly executed. If only "unless conditions" are provided, the rule applies if the email does not match the evaluation of the "unless conditions".

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..32; pattern `^[a-zA-Z0-9_.-]+$` | The user-friendly name of the rule. |
| `Conditions` | list<[RuleCondition](shapes-1.md#rulecondition)> | no | length 0..10 | The conditions of this rule. All conditions must match the email for the actions to be executed. An empty list of conditions means that all emails match, but are still subject to any "unless conditions" |
| `Unless` | list<[RuleCondition](shapes-1.md#rulecondition)> | no | length 0..10 | The "unless conditions" of this rule. None of the conditions can match the email for the actions to be executed. If any of these conditions do match the email, then the actions are not executed. |
| `Actions` | list<[RuleAction](shapes-1.md#ruleaction)> | yes | length 1..10 | The list of actions to execute when the conditions match the incoming email, and none of the "unless conditions" match. |

### RuleAction

- Kind: union
- The action for a rule to take. Only one of the contained actions can be set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Drop` | [DropAction](shapes-1.md#dropaction) | no |  | This action terminates the evaluation of rules in the rule set. |
| `Relay` | [RelayAction](shapes-1.md#relayaction) | no |  | This action relays the email to another SMTP server. |
| `Archive` | [ArchiveAction](shapes-1.md#archiveaction) | no |  | This action archives the email. This can be used to deliver an email to an archive. |
| `WriteToS3` | [S3Action](shapes-1.md#s3action) | no |  | This action writes the MIME content of the email to an S3 bucket. |
| `Send` | [SendAction](shapes-1.md#sendaction) | no |  | This action sends the email to the internet. |
| `AddHeader` | [AddHeaderAction](shapes-1.md#addheaderaction) | no |  | This action adds a header. This can be used to add arbitrary email headers. |
| `ReplaceRecipient` | [ReplaceRecipientAction](shapes-1.md#replacerecipientaction) | no |  | The action replaces certain or all recipients with a different set of recipients. |
| `DeliverToMailbox` | [DeliverToMailboxAction](shapes-1.md#delivertomailboxaction) | no |  | This action delivers an email to a WorkMail mailbox. |
| `DeliverToQBusiness` | [DeliverToQBusinessAction](shapes-1.md#delivertoqbusinessaction) | no |  | This action delivers an email to an Amazon Q Business application for ingestion into its knowledge base. |
| `PublishToSns` | [SnsAction](shapes-1.md#snsaction) | no |  | This action publishes the email content to an Amazon SNS topic. |
| `Bounce` | [BounceAction](shapes-1.md#bounceaction) | no |  | This action sends a bounce response for the email. |
| `InvokeLambda` | [InvokeLambdaAction](shapes-1.md#invokelambdaaction) | no |  | This action invokes an Amazon Web Services Lambda function to process the email. |
| `Reply` | [ReplyAction](shapes-2.md#replyaction) | no |  | This action sends a reply to the sender of the email. An engine that you specify generates the reply. The engine is an Amazon Web Services Lambda function or an Amazon Bedrock AgentCore Runtime. |

### RuleAddressListEmailAttribute

- Kind: enum

| Value | Description |
|---|---|
| `RECIPIENT` |  |
| `MAIL_FROM` |  |
| `SENDER` |  |
| `FROM` |  |
| `TO` |  |
| `CC` |  |

### RuleBooleanEmailAttribute

- Kind: enum

| Value | Description |
|---|---|
| `READ_RECEIPT_REQUESTED` |  |
| `TLS` |  |
| `TLS_WRAPPED` |  |

### RuleBooleanExpression

- Kind: structure
- A boolean expression to be used in a rule condition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Evaluate` | [RuleBooleanToEvaluate](shapes-1.md#rulebooleantoevaluate) | yes |  | The operand on which to perform a boolean condition operation. |
| `Operator` | [RuleBooleanOperator](shapes-1.md#rulebooleanoperator) | yes |  | The matching operator for a boolean condition expression. |

### RuleBooleanOperator

- Kind: enum

| Value | Description |
|---|---|
| `IS_TRUE` |  |
| `IS_FALSE` |  |

### RuleBooleanToEvaluate

- Kind: union
- The union type representing the allowed types of operands for a boolean condition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attribute` | [RuleBooleanEmailAttribute](shapes-1.md#rulebooleanemailattribute) | no |  | The boolean type representing the allowed attribute types for an email. |
| `Analysis` | [Analysis](shapes-1.md#analysis) | no |  | The Add On ARN and its returned value to evaluate in a boolean condition expression. |
| `IsInAddressList` | [RuleIsInAddressList](shapes-1.md#ruleisinaddresslist) | no |  | The structure representing the address lists and address list attribute that will be used in evaluation of boolean expression. |

### RuleClientCertificateAttribute

- Kind: enum
- The client certificate attribute to evaluate in a rule condition. These attributes are extracted from the client certificate presented during mutual TLS authentication.

| Value | Description |
|---|---|
| `CN` |  |
| `SAN_RFC822_NAME` |  |
| `SAN_DNS_NAME` |  |
| `SAN_DIRECTORY_NAME` |  |
| `SAN_UNIFORM_RESOURCE_IDENTIFIER` |  |
| `SAN_IP_ADDRESS` |  |
| `SAN_REGISTERED_ID` |  |
| `SERIAL_NUMBER` |  |

### RuleCondition

- Kind: union
- The conditional expression used to evaluate an email for determining if a rule action should be taken.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BooleanExpression` | [RuleBooleanExpression](shapes-1.md#rulebooleanexpression) | no |  | The condition applies to a boolean expression passed in this field. |
| `StringExpression` | [RuleStringExpression](shapes-1.md#rulestringexpression) | no |  | The condition applies to a string expression passed in this field. |
| `NumberExpression` | [RuleNumberExpression](shapes-1.md#rulenumberexpression) | no |  | The condition applies to a number expression passed in this field. |
| `IpExpression` | [RuleIpExpression](shapes-1.md#ruleipexpression) | no |  | The condition applies to an IP address expression passed in this field. |
| `VerdictExpression` | [RuleVerdictExpression](shapes-1.md#ruleverdictexpression) | no |  | The condition applies to a verdict expression passed in this field. |
| `DmarcExpression` | [RuleDmarcExpression](shapes-1.md#ruledmarcexpression) | no |  | The condition applies to a DMARC policy expression passed in this field. |

### RuleDmarcExpression

- Kind: structure
- A DMARC policy expression. The condition matches if the given DMARC policy matches that of the incoming email.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Operator` | [RuleDmarcOperator](shapes-1.md#ruledmarcoperator) | yes |  | The operator to apply to the DMARC policy of the incoming email. |
| `Values` | list<[RuleDmarcPolicy](shapes-1.md#ruledmarcpolicy)> | yes | length 1..10 | The values to use for the given DMARC policy operator. For the operator EQUALS, if multiple values are given, they are evaluated as an OR. That is, if any of the given values match, the condition is deemed to match. For the operator NOT_EQUALS, if multiple values are given, they are evaluated as an AND. That is, only if the email's DMARC policy is not equal to any of the given values, then the condition is deemed to match. |

### RuleDmarcOperator

- Kind: enum

| Value | Description |
|---|---|
| `EQUALS` |  |
| `NOT_EQUALS` |  |

### RuleDmarcPolicy

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `QUARANTINE` |  |
| `REJECT` |  |

### RuleIpEmailAttribute

- Kind: enum

| Value | Description |
|---|---|
| `SOURCE_IP` |  |

### RuleIpExpression

- Kind: structure
- An IP address expression matching certain IP addresses within a given range of IP addresses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Evaluate` | [RuleIpToEvaluate](shapes-1.md#ruleiptoevaluate) | yes |  | The IP address to evaluate in this condition. |
| `Operator` | [RuleIpOperator](shapes-1.md#ruleipoperator) | yes |  | The operator to evaluate the IP address. |
| `Values` | list<string> | yes | length 1..10 | The IP CIDR blocks in format "x.y.z.w/n" (eg 10.0.0.0/8) to match with the email's IP address. For the operator CIDR_MATCHES, if multiple values are given, they are evaluated as an OR. That is, if the IP address is contained within any of the given CIDR ranges, the condition is deemed to match. For NOT_CIDR_MATCHES, if multiple CIDR ranges are given, the condition is deemed to match if the IP address is not contained in any of the given CIDR ranges. |

### RuleIpOperator

- Kind: enum

| Value | Description |
|---|---|
| `CIDR_MATCHES` |  |
| `NOT_CIDR_MATCHES` |  |

### RuleIpToEvaluate

- Kind: union
- The IP address to evaluate for this condition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attribute` | [RuleIpEmailAttribute](shapes-1.md#ruleipemailattribute) | no |  | The attribute of the email to evaluate. |

### RuleIsInAddressList

- Kind: structure
- The structure type for a boolean condition that provides the address lists and address list attribute to evaluate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attribute` | [RuleAddressListEmailAttribute](shapes-1.md#ruleaddresslistemailattribute) | yes |  | The email attribute that needs to be evaluated against the address list. `RECIPIENT` checks each envelope recipient separately. `TO` and `CC` check the message headers, which are the same for every recipient, so the condition is true for all recipients if any header address is on the address list. |
| `AddressLists` | list<string> | yes | length 1..1 | The address lists that will be used for evaluation. |

### RuleNumberEmailAttribute

- Kind: enum

| Value | Description |
|---|---|
| `MESSAGE_SIZE` |  |

### RuleNumberExpression

- Kind: structure
- A number expression to match numeric conditions with integers from the incoming email.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Evaluate` | [RuleNumberToEvaluate](shapes-1.md#rulenumbertoevaluate) | yes |  | The number to evaluate in a numeric condition expression. |
| `Operator` | [RuleNumberOperator](shapes-1.md#rulenumberoperator) | yes |  | The operator for a numeric condition expression. |
| `Value` | double | yes |  | The value to evaluate in a numeric condition expression. |

### RuleNumberOperator

- Kind: enum

| Value | Description |
|---|---|
| `EQUALS` |  |
| `NOT_EQUALS` |  |
| `LESS_THAN` |  |
| `GREATER_THAN` |  |
| `LESS_THAN_OR_EQUAL` |  |
| `GREATER_THAN_OR_EQUAL` |  |

### RuleNumberToEvaluate

- Kind: union
- The number to evaluate in a numeric condition expression.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attribute` | [RuleNumberEmailAttribute](shapes-1.md#rulenumberemailattribute) | no |  | An email attribute that is used as the number to evaluate. |

### RuleSet

- Kind: structure
- A rule set contains a list of rules that are evaluated in order. Each rule is evaluated sequentially for each email.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleSetId` | string | no | length 1..100 | The identifier of the rule set. |
| `RuleSetName` | string | no | length 1..100; pattern `^[a-zA-Z0-9_.-]+$` | A user-friendly name for the rule set. |
| `LastModificationDate` | timestamp | no |  | The last modification date of the rule set. |

### RuleStringEmailAttribute

- Kind: enum

| Value | Description |
|---|---|
| `MAIL_FROM` |  |
| `HELO` |  |
| `RECIPIENT` |  |
| `SENDER` |  |
| `FROM` |  |
| `SUBJECT` |  |
| `TO` |  |
| `CC` |  |

### RuleStringExpression

- Kind: structure
- A string expression is evaluated against strings or substrings of the email.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Evaluate` | [RuleStringToEvaluate](shapes-1.md#rulestringtoevaluate) | yes |  | The string to evaluate in a string condition expression. |
| `Operator` | [RuleStringOperator](shapes-1.md#rulestringoperator) | yes |  | The matching operator for a string condition expression. |
| `Values` | list<string> | yes | length 1..10 | The string(s) to be evaluated in a string condition expression. For all operators, except for NOT_EQUALS, if multiple values are given, the values are processed as an OR. That is, if any of the values match the email's string using the given operator, the condition is deemed to match. However, for NOT_EQUALS, the condition is only deemed to match if none of the given strings match the email's string. |

### RuleStringOperator

- Kind: enum

| Value | Description |
|---|---|
| `EQUALS` |  |
| `NOT_EQUALS` |  |
| `STARTS_WITH` |  |
| `ENDS_WITH` |  |
| `CONTAINS` |  |

### RuleStringToEvaluate

- Kind: union
- The string to evaluate in a string condition expression.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attribute` | [RuleStringEmailAttribute](shapes-1.md#rulestringemailattribute) | no |  | The email attribute to evaluate in a string condition expression. |
| `MimeHeaderAttribute` | string | no | pattern `^X-[a-zA-Z0-9-]{1,256}$` | The email MIME X-Header attribute to evaluate in a string condition expression. |
| `Analysis` | [Analysis](shapes-1.md#analysis) | no |  | The Add On ARN and its returned value to evaluate in a string condition expression. |
| `ClientCertificateAttribute` | [RuleClientCertificateAttribute](shapes-1.md#ruleclientcertificateattribute) | no |  | The client certificate attribute to evaluate in a string condition expression. |

### RuleVerdict

- Kind: enum

| Value | Description |
|---|---|
| `PASS` |  |
| `FAIL` |  |
| `GRAY` |  |
| `PROCESSING_FAILED` |  |

### RuleVerdictAttribute

- Kind: enum

| Value | Description |
|---|---|
| `SPF` |  |
| `DKIM` |  |

### RuleVerdictExpression

- Kind: structure
- A verdict expression is evaluated against verdicts of the email.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Evaluate` | [RuleVerdictToEvaluate](shapes-1.md#ruleverdicttoevaluate) | yes |  | The verdict to evaluate in a verdict condition expression. |
| `Operator` | [RuleVerdictOperator](shapes-1.md#ruleverdictoperator) | yes |  | The matching operator for a verdict condition expression. |
| `Values` | list<[RuleVerdict](shapes-1.md#ruleverdict)> | yes | length 1..10 | The values to match with the email's verdict using the given operator. For the EQUALS operator, if multiple values are given, the condition is deemed to match if any of the given verdicts match that of the email. For the NOT_EQUALS operator, if multiple values are given, the condition is deemed to match of none of the given verdicts match the verdict of the email. |

### RuleVerdictOperator

- Kind: enum

| Value | Description |
|---|---|
| `EQUALS` |  |
| `NOT_EQUALS` |  |

### RuleVerdictToEvaluate

- Kind: union
- The verdict to evaluate in a verdict condition expression.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Attribute` | [RuleVerdictAttribute](shapes-1.md#ruleverdictattribute) | no |  | The email verdict attribute to evaluate in a string verdict expression. |
| `Analysis` | [Analysis](shapes-1.md#analysis) | no |  | The Add On ARN and its returned value to evaluate in a verdict condition expression. |

### S3Action

- Kind: structure
- Writes the MIME content of the email to an S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActionFailurePolicy` | [ActionFailurePolicy](shapes-1.md#actionfailurepolicy) | no |  | A policy that states what to do in the case of failure. The action will fail if there are configuration errors. For example, the specified the bucket has been deleted. |
| `RoleArn` | string | yes | length 20..2048; pattern `^[a-zA-Z0-9:_/+=,@.#-]+$` | The Amazon Resource Name (ARN) of the IAM Role to use while writing to S3. This role must have access to the s3:PutObject, kms:Encrypt, and kms:GenerateDataKey APIs for the given bucket. |
| `S3Bucket` | string | yes | length 1..63; pattern `^[a-zA-Z0-9.-]+$` | The bucket name of the S3 bucket to write to. |
| `S3Prefix` | string | no | length 1..62; pattern `^[a-zA-Z0-9!_.*'()/-]+$` | The S3 prefix to use for the write to the s3 bucket. |
| `S3SseKmsKeyId` | string | no | length 20..2048; pattern `^[a-zA-Z0-9-:/]+$` | The KMS Key ID to use to encrypt the message in S3. |

### S3ExportDestinationConfiguration

- Kind: structure
- The configuration for exporting email data to an Amazon S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Location` | string | no | pattern `^s3://[a-zA-Z0-9.-]{3,63}(/[a-zA-Z0-9!_.*'()/-]*)*$` | The S3 location to deliver the exported email data. |

### SavedAddress

- Kind: structure
- An address that is a member of an address list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Address` | string | yes | length 3..320; sensitive | The email or domain that constitutes the address. |
| `CreatedTimestamp` | timestamp | yes |  | The timestamp of when the address was added to the address list. |

### SearchState

- Kind: enum

| Value | Description |
|---|---|
| `QUEUED` |  |
| `RUNNING` |  |
| `COMPLETED` |  |
| `FAILED` |  |
| `CANCELLED` |  |

### SearchStatus

- Kind: structure
- The current status of an archive search job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubmissionTimestamp` | timestamp | no |  | The timestamp of when the search was submitted. |
| `CompletionTimestamp` | timestamp | no |  | The timestamp of when the search completed (if finished). |
| `State` | [SearchState](shapes-1.md#searchstate) | no |  | The current state of the search job. |
| `ErrorMessage` | string | no |  | An error message if the search failed. |

### SearchSummary

- Kind: structure
- Summary details of an archive search job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SearchId` | string | no | length 1..64 | The unique identifier of the search job. |
| `Status` | [SearchStatus](shapes-1.md#searchstatus) | no |  | The current status of the search job. |

### SendAction

- Kind: structure
- Sends the email to the internet using the ses:SendRawEmail API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActionFailurePolicy` | [ActionFailurePolicy](shapes-1.md#actionfailurepolicy) | no |  | A policy that states what to do in the case of failure. The action will fail if there are configuration errors. For example, the caller does not have the permissions to call the sendRawEmail API. |
| `RoleArn` | string | yes | length 20..2048; pattern `^[a-zA-Z0-9:_/+=,@.#-]+$` | The Amazon Resource Name (ARN) of the role to use for this action. This role must have access to the ses:SendRawEmail API. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- Occurs when an operation exceeds a predefined service quota or limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### SnsAction

- Kind: structure
- The action to publish the email content to an Amazon SNS topic. When executed, this action will send the email as a notification to the specified SNS topic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActionFailurePolicy` | [ActionFailurePolicy](shapes-1.md#actionfailurepolicy) | no |  | A policy that states what to do in the case of failure. The action will fail if there are configuration errors. For example, specified SNS topic has been deleted or the role lacks necessary permissions to call the `sns:Publish` API. |
| `TopicArn` | string | yes | length 20..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-eusc):sns:[a-z0-9-]+:\d{12}:[\w\-]{1,256}$` | The Amazon Resource Name (ARN) of the Amazon SNS Topic to which notification for the email received will be published. |
| `RoleArn` | string | yes | length 20..2048; pattern `^[a-zA-Z0-9:_/+=,@.#-]+$` | The Amazon Resource Name (ARN) of the IAM Role to use while writing to Amazon SNS. This role must have access to the `sns:Publish` API for the given topic. |
| `Encoding` | [SnsNotificationEncoding](shapes-1.md#snsnotificationencoding) | no | model default `"UTF-8"` | The encoding to use for the email within the Amazon SNS notification. The default value is `UTF-8`. Use `BASE64` if you need to preserve all special characters, especially when the original message uses a different encoding format. |
| `PayloadType` | [SnsNotificationPayloadType](shapes-1.md#snsnotificationpayloadtype) | no | model default `"CONTENT"` | The expected payload type within the Amazon SNS notification. `CONTENT` attempts to publish the full email content with 20KB of headers content. `HEADERS` extracts up to 100KB of header content to include in the notification, email content will not be included to the notification. The default value is `CONTENT`. |

### SnsNotificationEncoding

- Kind: enum

| Value | Description |
|---|---|
| `UTF-8` |  |
| `BASE64` |  |

### SnsNotificationPayloadType

- Kind: enum

| Value | Description |
|---|---|
| `HEADERS` |  |
| `CONTENT` |  |

### Tag

- Kind: structure
- A key-value pair (the value is optional), that you can define and assign to Amazon Web Services resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128 | The key of the key-value tag. |
| `Value` | string | yes | length 0..256 | The value of the key-value tag. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- Occurs when a service's request rate limit is exceeded, resulting in throttling of further requests.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TlsAuthConfiguration

- Kind: structure
- The mutual TLS authentication configuration for an ingress endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrustStore` | [TrustStore](shapes-1.md#truststore) | no |  | The trust store configuration for mutual TLS authentication. |

### TlsPolicy

- Kind: enum

| Value | Description |
|---|---|
| `REQUIRED` |  |
| `OPTIONAL` |  |
| `FIPS` |  |

### TrafficPolicy

- Kind: structure
- The structure of a traffic policy resource which is a container for policy statements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrafficPolicyName` | string | yes | length 3..63; pattern `^[A-Za-z0-9_\-]+$` | A user-friendly name of the traffic policy resource. |
| `TrafficPolicyId` | string | yes | length 1..100 | The identifier of the traffic policy resource. |
| `DefaultAction` | [AcceptAction](shapes-1.md#acceptaction) | yes |  | Default action instructs the traﬃc policy to either Allow or Deny (block) messages that fall outside of (or not addressed by) the conditions of your policy statements |

### TrustStore

- Kind: structure
- The trust store used for mutual TLS authentication. It contains the certificate authority (CA) certificates and optional certificate revocation list (CRL).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CAContent` | string | yes | length 1..500000; pattern `^[\P{C}\s]*$`; sensitive | The PEM-encoded certificate authority (CA) certificates bundle for the trust store. |
| `CrlContent` | string | no | length 1..500000; pattern `^[\P{C}\s]*$`; sensitive | The PEM-encoded certificate revocation lists (CRLs) for the trust store. There can be one CRL per certificate authority (CA) in the trust store. |
| `KmsKeyArn` | string | no | pattern `^arn:aws(\|-cn\|-us-gov\|-eusc):kms:[a-z0-9-]{1,20}:[0-9]{12}:(key\|alias)/.+$` | The Amazon Resource Name (ARN) of the KMS key used to encrypt the trust store contents. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/mailmanager/service/2023-10-17/mailmanager-2023-10-17.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
