---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/qbusiness/service/2023-11-27/qbusiness-2023-11-27.json
---

# QBusiness operations (qbusiness) (part 1/2)

## Signature / Usage

Operations of `qbusiness` (sdkId `QBusiness`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AssociatePermission`, built from the `smithy.api#http` trait; no values or body.

```http
POST /applications/{applicationId}/policy HTTP/1.1
```

## Options / Props

### `AssociatePermission`

- Adds or updates a permission policy for a Amazon Q Business application, allowing cross-account access for an ISV. This operation creates a new policy statement for the specified Amazon Q Business application. The policy statement defines the IAM actions that the ISV is allowed to perform on the Amazon Q Business application's resources.
- HTTP: `POST /applications/{applicationId}/policy`
- CLI: `aws qbusiness associate-permission`
- boto3: `associate_permission` (client `qbusiness`)
- IAM actions: `qbusiness:AssociatePermission`, `qbusiness:PutResourcePolicy`

Request (`AssociatePermissionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The unique identifier of the Amazon Q Business application. |
| `statementId` | string | body | yes | length 1..100; pattern `^[a-zA-Z0-9_-]+$` | A unique identifier for the policy statement. |
| `actions` | list<string> | body | yes | length 1..10 | The list of Amazon Q Business actions that the ISV is allowed to perform. |
| `conditions` | list<[PermissionCondition](shapes-1.md#permissioncondition)> | body | no | length 1..10 | The conditions that restrict when the permission is effective. These conditions can be used to limit the permission based on specific attributes of the request. |
| `principal` | string | body | yes | length 1..1284; pattern `^arn:[a-z0-9-\.]{1,63}:iam::[0-9]{12}:role/[a-zA-Z0-9_/+=,.@-]+$` | The Amazon Resource Name of the IAM role for the ISV that is being granted permission. |

Response (`AssociatePermissionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `statement` | string | body | length 1..2048 | The JSON representation of the added permission statement. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `BatchDeleteDocument`

- Asynchronously deletes one or more documents added using the `BatchPutDocument` API from an Amazon Q Business index.<br>You can see the progress of the deletion, and any error messages related to the process, by using CloudWatch.
- HTTP: `POST /applications/{applicationId}/indices/{indexId}/documents/delete`
- CLI: `aws qbusiness batch-delete-document`
- boto3: `batch_delete_document` (client `qbusiness`)
- IAM actions: `qbusiness:BatchDeleteDocument`

Request (`BatchDeleteDocumentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business application. |
| `indexId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business index that contains the documents to delete. |
| `documents` | list<[DeleteDocument](shapes-1.md#deletedocument)> | body | yes |  | Documents deleted from the Amazon Q Business index. |
| `dataSourceSyncId` | string | body | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the data source sync during which the documents were deleted. |

Response (`BatchDeleteDocumentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `failedDocuments` | list<[FailedDocument](shapes-1.md#faileddocument)> | body |  | A list of documents that couldn't be removed from the Amazon Q Business index. Each entry contains an error message that indicates why the document couldn't be removed from the index. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `BatchPutDocument`

- Adds one or more documents to an Amazon Q Business index.<br>You use this API to:<br>- ingest your structured and unstructured documents and documents stored in an Amazon S3 bucket into an Amazon Q Business index.<br>- add custom attributes to documents in an Amazon Q Business index.<br>- attach an access control list to the documents added to an Amazon Q Business index.<br>You can see the progress of the deletion, and any error messages related to the process, by using CloudWatch.
- HTTP: `POST /applications/{applicationId}/indices/{indexId}/documents`
- CLI: `aws qbusiness batch-put-document`
- boto3: `batch_put_document` (client `qbusiness`)
- IAM actions: `qbusiness:BatchPutDocument`, `iam:PassRole`

Request (`BatchPutDocumentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business application. |
| `indexId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business index to add the documents to. |
| `documents` | list<[Document](shapes-2.md#document)> | body | yes | length 1..10 | One or more documents to add to the index.<br>Important:<br>Ensure that the name of your document doesn't contain any confidential information. Amazon Q Business returns document names in chat responses and citations when relevant. |
| `roleArn` | string | body | no | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of an IAM role with permission to access your S3 bucket. |
| `dataSourceSyncId` | string | body | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the data source sync during which the documents were added. |

Response (`BatchPutDocumentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `failedDocuments` | list<[FailedDocument](shapes-1.md#faileddocument)> | body |  | A list of documents that were not added to the Amazon Q Business index because the document failed a validation check. Each document contains an error message that indicates why the document couldn't be added to the index. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CancelSubscription`

- Unsubscribes a user or a group from their pricing tier in an Amazon Q Business application. An unsubscribed user or group loses all Amazon Q Business feature access at the start of next month.
- HTTP: `DELETE /applications/{applicationId}/subscriptions/{subscriptionId}`
- CLI: `aws qbusiness cancel-subscription`
- boto3: `cancel_subscription` (client `qbusiness`)
- IAM actions: `qbusiness:CancelSubscription`
- Idempotent

Request (`CancelSubscriptionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business application for which the subscription is being cancelled. |
| `subscriptionId` | string | uri | yes | length 0..1224 | The identifier of the Amazon Q Business subscription being cancelled. |

Response (`CancelSubscriptionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `subscriptionArn` | string | body | length 10..1224; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the Amazon Q Business subscription being cancelled. |
| `currentSubscription` | [SubscriptionDetails](shapes-2.md#subscriptiondetails) | body |  | The type of your current Amazon Q Business subscription. |
| `nextSubscription` | [SubscriptionDetails](shapes-2.md#subscriptiondetails) | body |  | The type of the Amazon Q Business subscription for the next month. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `Chat`

- Starts or continues a streaming Amazon Q Business conversation.
- HTTP: `POST /applications/{applicationId}/conversations`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: not listed (botocore 1.44.15 removes the client method `chat` (client `qbusiness`); see Notes)
- IAM actions: `qbusiness:Chat`

Request (`ChatInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business application linked to a streaming Amazon Q Business conversation. |
| `userId` | string | query `userId` | no | length 1..1024; pattern `^\P{C}*$` | The identifier of the user attached to the chat input. |
| `userGroups` | list<string> | query `userGroups` | no |  | The group names that a user associated with the chat input belongs to. |
| `conversationId` | string | query `conversationId` | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business conversation. |
| `parentMessageId` | string | query `parentMessageId` | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier used to associate a user message with a AI generated response. |
| `clientToken` | string | query `clientToken` | no | length 1..100 | A token that you provide to identify the chat input. |
| `inputStream` | [ChatInputStream](shapes-2.md#chatinputstream) | payload | no |  | The streaming input for the `Chat` API. |

Response (`ChatOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `outputStream` | [ChatOutputStream](shapes-2.md#chatoutputstream) | payload |  | The streaming output for the `Chat` API. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ExternalResourceException`](shapes-1.md#externalresourceexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`LicenseNotFoundException`](shapes-1.md#licensenotfoundexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ChatSync`

- Starts or continues a non-streaming Amazon Q Business conversation.
- HTTP: `POST /applications/{applicationId}/conversations?sync`
- CLI: `aws qbusiness chat-sync`
- boto3: `chat_sync` (client `qbusiness`)
- IAM actions: `qbusiness:ChatSync`

Request (`ChatSyncInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business application linked to the Amazon Q Business conversation. |
| `userId` | string | query `userId` | no | length 1..1024; pattern `^\P{C}*$` | The identifier of the user attached to the chat input. |
| `userGroups` | list<string> | query `userGroups` | no |  | The group names that a user associated with the chat input belongs to. |
| `userMessage` | string | body | no |  | A end user message in a conversation. |
| `attachments` | list<[AttachmentInput](shapes-1.md#attachmentinput)> | body | no | length 1.. | A list of files uploaded directly during chat. You can upload a maximum of 5 files of upto 10 MB each. |
| `actionExecution` | [ActionExecution](shapes-1.md#actionexecution) | body | no |  | A request from an end user to perform an Amazon Q Business plugin action. |
| `authChallengeResponse` | [AuthChallengeResponse](shapes-1.md#authchallengeresponse) | body | no |  | An authentication verification event response by a third party authentication server to Amazon Q Business. |
| `conversationId` | string | body | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business conversation. |
| `parentMessageId` | string | body | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the previous system message in a conversation. |
| `attributeFilter` | [AttributeFilter](shapes-1.md#attributefilter) | body | no |  | Enables filtering of Amazon Q Business web experience responses based on document attributes or metadata fields. |
| `chatMode` | [ChatMode](shapes-1.md#chatmode) | body | no |  | The `chatMode` parameter determines the chat modes available to Amazon Q Business users:<br>- `RETRIEVAL_MODE` - If you choose this mode, Amazon Q generates responses solely from the data sources connected and indexed by the application. If an answer is not found in the data sources or there are no data sources available, Amazon Q will respond with a "No Answer Found" message, unless LLM knowledge has been enabled. In that case, Amazon Q will generate a response from the LLM knowledge<br>- `CREATOR_MODE` - By selecting this mode, you can choose to generate responses only from the LLM knowledge. You can also attach files and have Amazon Q generate a response based on the data in those files. If the attached files do not contain an answer for the query, Amazon Q will automatically fall back to generating a response from the LLM knowledge.<br>- `PLUGIN_MODE` - By selecting this mode, users can choose to use plugins in chat to get their responses.<br>Note:<br>If none of the modes are selected, Amazon Q will only respond using the information from the attached files.<br>For more information, see [Admin controls and guardrails](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/guardrails.html), [Plugins](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/plugins.html), and [Response sources](https://docs.aws.amazon.com/amazonq/latest/business-use-dg/using-web-experience.html#chat-source-scope). |
| `chatModeConfiguration` | [ChatModeConfiguration](shapes-1.md#chatmodeconfiguration) | body | no |  | The chat mode configuration for an Amazon Q Business application. |
| `clientToken` | string | body | no | length 1..100 | A token that you provide to identify a chat request. |

Response (`ChatSyncOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `conversationId` | string | body | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business conversation. |
| `systemMessage` | string | body | length 1..2048 | An AI-generated message in a conversation. |
| `systemMessageId` | string | body | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of an Amazon Q Business AI generated message within the conversation. |
| `userMessageId` | string | body | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of an Amazon Q Business end user text input message within the conversation. |
| `actionReview` | [ActionReview](shapes-2.md#actionreview) | body |  | A request from Amazon Q Business to the end user for information Amazon Q Business needs to successfully complete a requested plugin action. |
| `authChallengeRequest` | [AuthChallengeRequest](shapes-1.md#authchallengerequest) | body |  | An authentication verification event activated by an end user request to use a custom plugin. |
| `sourceAttributions` | list<[SourceAttribution](shapes-2.md#sourceattribution)> | body |  | The source documents used to generate the conversation response. |
| `failedAttachments` | list<[AttachmentOutput](shapes-1.md#attachmentoutput)> | body |  | A list of files which failed to upload during chat. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ExternalResourceException`](shapes-1.md#externalresourceexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`LicenseNotFoundException`](shapes-1.md#licensenotfoundexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CheckDocumentAccess`

- Verifies if a user has access permissions for a specified document and returns the actual ACL attached to the document. Resolves user access on the document via user aliases and groups when verifying user access.
- HTTP: `GET /applications/{applicationId}/index/{indexId}/users/{userId}/documents/{documentId}/check-document-access`
- CLI: `aws qbusiness check-document-access`
- boto3: `check_document_access` (client `qbusiness`)
- IAM actions: `qbusiness:CheckDocumentAccess`
- Read-only

Request (`CheckDocumentAccessRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The unique identifier of the application. This is required to identify the specific Amazon Q Business application context for the document access check. |
| `indexId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The unique identifier of the index. Used to locate the correct index within the application where the document is stored. |
| `userId` | string | uri | yes | length 1..2048 | The unique identifier of the user. Used to check the access permissions for this specific user against the document's ACL. |
| `documentId` | string | uri | yes | length 1..1825; pattern `^\P{C}*$` | The unique identifier of the document. Specifies which document's access permissions are being checked. |
| `dataSourceId` | string | query `dataSourceId` | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The unique identifier of the data source. Identifies the specific data source from which the document originates. Should not be used when a document is uploaded directly with BatchPutDocument, as no dataSourceId is available or necessary. |

Response (`CheckDocumentAccessResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `userGroups` | list<[AssociatedGroup](shapes-1.md#associatedgroup)> | body |  | An array of groups the user is part of for the specified data source. Each group has a name and type. |
| `userAliases` | list<[AssociatedUser](shapes-1.md#associateduser)> | body |  | An array of aliases associated with the user. This includes both global and local aliases, each with a name and type. |
| `hasAccess` | boolean | body |  | A boolean value indicating whether the specified user has access to the document, either direct access or transitive access via groups and aliases attached to the document. |
| `documentAcl` | [DocumentAcl](shapes-1.md#documentacl) | body |  | The Access Control List (ACL) associated with the document. Includes allowlist and denylist conditions that determine user access. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateAnonymousWebExperienceUrl`

- Creates a unique URL for anonymous Amazon Q Business web experience. This URL can only be used once and must be used within 5 minutes after it's generated.
- HTTP: `POST /applications/{applicationId}/experiences/{webExperienceId}/anonymous-url`
- CLI: `aws qbusiness create-anonymous-web-experience-url`
- boto3: `create_anonymous_web_experience_url` (client `qbusiness`)
- IAM actions: `qbusiness:CreateAnonymousWebExperienceUrl`

Request (`CreateAnonymousWebExperienceUrlRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business application environment attached to the web experience. |
| `webExperienceId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the web experience. |
| `sessionDurationInMinutes` | integer | body | no | range 15..60 | The duration of the session associated with the unique URL for the web experience. |

Response (`CreateAnonymousWebExperienceUrlResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `anonymousUrl` | string | body | length 1..2048; pattern `^(https?\|ftp\|file)://([^\s]*)$` | The unique URL for accessing the web experience.<br>Important:<br>This URL can only be used once and must be used within 5 minutes after it's generated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateApplication`

- Creates an Amazon Q Business application.<br>Note:<br>There are new tiers for Amazon Q Business. Not all features in Amazon Q Business Pro are also available in Amazon Q Business Lite. For information on what's included in Amazon Q Business Lite and what's included in Amazon Q Business Pro, see [Amazon Q Business tiers](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/tiers.html#user-sub-tiers). You must use the Amazon Q Business console to assign subscription tiers to users.<br>An Amazon Q Apps service linked role will be created if it's absent in the Amazon Web Services account when `QAppsConfiguration` is enabled in the request. For more information, see [Using service-linked roles for Q Apps](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/using-service-linked-roles-qapps.html).<br>When you create an application, Amazon Q Business may securely transmit data for processing from your selected Amazon Web Services region, but within your geography. For more information, see [Cross region inference in Amazon Q Business](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/cross-region-inference.html).
- HTTP: `POST /applications`
- CLI: `aws qbusiness create-application`
- boto3: `create_application` (client `qbusiness`)
- IAM actions: `qbusiness:CreateApplication`, `qbusiness:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `displayName` | string | body | yes | length 1..1000; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | A name for the Amazon Q Business application. |
| `roleArn` | string | body | no | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of an IAM role with permissions to access your Amazon CloudWatch logs and metrics. If this property is not specified, Amazon Q Business will create a [service linked role (SLR)](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/using-service-linked-roles.html#slr-permissions) and use it as the application's role. |
| `identityType` | [IdentityType](shapes-1.md#identitytype) | body | no |  | The authentication type being used by a Amazon Q Business application. |
| `iamIdentityProviderArn` | string | body | no | length 20..2048; pattern `^arn:[a-z0-9-\.]{1,63}:iam::\d{12}:(oidc-provider\|saml-provider)/[a-zA-Z0-9_\.\/@\-]+$` | The Amazon Resource Name (ARN) of an identity provider being used by an Amazon Q Business application. |
| `identityCenterInstanceArn` | string | body | no | length 10..1224; pattern `^arn:[a-z0-9-\.]{1,63}:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The Amazon Resource Name (ARN) of the IAM Identity Center instance you are either creating for—or connecting to—your Amazon Q Business application. |
| `clientIdsForOIDC` | list<string> | body | no |  | The OIDC client ID for a Amazon Q Business application. |
| `description` | string | body | no | length 0..1000; pattern `^[\s\S]*$` | A description for the Amazon Q Business application. |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | body | no |  | The identifier of the KMS key that is used to encrypt your data. Amazon Q Business doesn't support asymmetric keys. |
| `tags` | list<[Tag](shapes-2.md#tag)> | body | no | length 0..200 | A list of key-value pairs that identify or categorize your Amazon Q Business application. You can also use tags to help control access to the application. Tag keys and values can consist of Unicode letters, digits, white space, and any of the following symbols: \_ . : / = + - @. |
| `clientToken` | string | body | no | length 1..100 | A token that you provide to identify the request to create your Amazon Q Business application. |
| `attachmentsConfiguration` | [AttachmentsConfiguration](shapes-1.md#attachmentsconfiguration) | body | no |  | An option to allow end users to upload files directly during chat. |
| `qAppsConfiguration` | [QAppsConfiguration](shapes-2.md#qappsconfiguration) | body | no |  | An option to allow end users to create and use Amazon Q Apps in the web experience. |
| `personalizationConfiguration` | [PersonalizationConfiguration](shapes-1.md#personalizationconfiguration) | body | no |  | Configuration information about chat response personalization. For more information, see [Personalizing chat responses](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/personalizing-chat-responses.html) |
| `quickSightConfiguration` | [QuickSightConfiguration](shapes-2.md#quicksightconfiguration) | body | no |  | The Amazon Quick Suite configuration for an Amazon Q Business application that uses Quick Suite for authentication. This configuration is required if your application uses Quick Suite as the identity provider. For more information, see [Creating an Amazon Quick Suite integrated application](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/create-quicksight-integrated-application.html). |

Response (`CreateApplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `applicationId` | string | body | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business application. |
| `applicationArn` | string | body | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the Amazon Q Business application. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateChatResponseConfiguration`

- Creates a new chat response configuration for an Amazon Q Business application. This operation establishes a set of parameters that define how the system generates and formats responses to user queries in chat interactions.
- HTTP: `POST /applications/{applicationId}/chatresponseconfigurations`
- CLI: `aws qbusiness create-chat-response-configuration`
- boto3: `create_chat_response_configuration` (client `qbusiness`)
- IAM actions: `qbusiness:CreateChatResponseConfiguration`, `qbusiness:TagResource`
- Idempotent

Request (`CreateChatResponseConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The unique identifier of the Amazon Q Business application for which to create the new chat response configuration. |
| `displayName` | string | body | yes | length 1..100 | A human-readable name for the new chat response configuration, making it easier to identify and manage among multiple configurations. |
| `clientToken` | string | body | no | length 1..2048 | A unique, case-sensitive identifier to ensure idempotency of the request. This helps prevent the same configuration from being created multiple times if retries occur. |
| `responseConfigurations` | map<[ResponseConfigurationType](shapes-2.md#responseconfigurationtype), [ResponseConfiguration](shapes-2.md#responseconfiguration)> | body | yes | length 1..1 | A collection of response configuration settings that define how Amazon Q Business will generate and format responses to user queries in chat interactions. |
| `tags` | list<[Tag](shapes-2.md#tag)> | body | no | length 0..200 | A list of key-value pairs to apply as tags to the new chat response configuration, enabling categorization and management of resources across Amazon Web Services services. |

Response (`CreateChatResponseConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `chatResponseConfigurationId` | string | body | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The unique identifier assigned to a newly created chat response configuration, used for subsequent operations on this resource. |
| `chatResponseConfigurationArn` | string | body | length 1..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the newly created chat response configuration, which uniquely identifies the resource across all Amazon Web Services services. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateDataAccessor`

- Creates a new data accessor for an ISV to access data from a Amazon Q Business application. The data accessor is an entity that represents the ISV's access to the Amazon Q Business application's data. It includes the IAM role ARN for the ISV, a friendly name, and a set of action configurations that define the specific actions the ISV is allowed to perform and any associated data filters. When the data accessor is created, an IAM Identity Center application is also created to manage the ISV's identity and authentication for accessing the Amazon Q Business application.
- HTTP: `POST /applications/{applicationId}/dataaccessors`
- CLI: `aws qbusiness create-data-accessor`
- boto3: `create_data_accessor` (client `qbusiness`)
- IAM actions: `qbusiness:CreateDataAccessor`, `qbusiness:CreateDataAccessorWithTti`, `qbusiness:TagResource`
- Idempotent

Request (`CreateDataAccessorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The unique identifier of the Amazon Q Business application. |
| `principal` | string | body | yes | length 1..1284; pattern `^arn:[a-z0-9-\.]{1,63}:iam::[0-9]{12}:role/[a-zA-Z0-9_/+=,.@-]+$` | The Amazon Resource Name (ARN) of the IAM role for the ISV that will be accessing the data. |
| `actionConfigurations` | list<[ActionConfiguration](shapes-1.md#actionconfiguration)> | body | yes | length 1..10 | A list of action configurations specifying the allowed actions and any associated filters. |
| `clientToken` | string | body | no | length 1..100 | A unique, case-sensitive identifier you provide to ensure idempotency of the request. |
| `displayName` | string | body | yes | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$`; sensitive | A friendly name for the data accessor. |
| `authenticationDetail` | [DataAccessorAuthenticationDetail](shapes-1.md#dataaccessorauthenticationdetail) | body | no |  | The authentication configuration details for the data accessor. This specifies how the ISV will authenticate when accessing data through this data accessor. |
| `tags` | list<[Tag](shapes-2.md#tag)> | body | no | length 0..200 | The tags to associate with the data accessor. |

Response (`CreateDataAccessorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `dataAccessorId` | string | body | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The unique identifier of the created data accessor. |
| `idcApplicationArn` | string | body | length 10..1224; pattern `^arn:[a-z0-9-\.]{1,63}:sso::\d{12}:application/(sso)?ins-[a-zA-Z0-9-.]{16}/apl-[a-zA-Z0-9]{16}$` | The Amazon Resource Name (ARN) of the IAM Identity Center application created for this data accessor. |
| `dataAccessorArn` | string | body | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the created data accessor. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateDataSource`

- Creates a data source connector for an Amazon Q Business application.<br>`CreateDataSource` is a synchronous operation. The operation returns 200 if the data source was successfully created. Otherwise, an exception is raised.
- HTTP: `POST /applications/{applicationId}/indices/{indexId}/datasources`
- CLI: `aws qbusiness create-data-source`
- boto3: `create_data_source` (client `qbusiness`)
- IAM actions: `qbusiness:CreateDataSource`, `qbusiness:DisableAclOnDataSource`, `qbusiness:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateDataSourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business application the data source will be attached to. |
| `indexId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the index that you want to use with the data source connector. |
| `displayName` | string | body | yes | length 1..1000; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | A name for the data source connector. |
| `configuration` | document | body | yes |  | Configuration information to connect your data source repository to Amazon Q Business. Use this parameter to provide a JSON schema with configuration information specific to your data source connector.<br>Each data source has a JSON schema provided by Amazon Q Business that you must use. For example, the Amazon S3 and Web Crawler connectors require the following JSON schemas:<br>- [Amazon S3 JSON schema](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/s3-api.html)<br>- [Web Crawler JSON schema](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/web-crawler-api.html)<br>You can find configuration templates for your specific data source using the following steps:<br>- Navigate to the [Supported connectors](https://docs.aws.amazon.com/amazonq/latest/business-use-dg/connectors-list.html) page in the Amazon Q Business User Guide, and select the data source of your choice.<br>- Then, from your specific data source connector page, select Using the API. You will find the JSON schema for your data source, including parameter descriptions, in this section. |
| `vpcConfiguration` | [DataSourceVpcConfiguration](shapes-1.md#datasourcevpcconfiguration) | body | no |  | Configuration information for an Amazon VPC (Virtual Private Cloud) to connect to your data source. For more information, see [Using Amazon VPC with Amazon Q Business connectors](https://docs.aws.amazon.com/amazonq/latest/business-use-dg/connector-vpc.html). |
| `description` | string | body | no | length 0..1000; pattern `^[\s\S]*$` | A description for the data source connector. |
| `tags` | list<[Tag](shapes-2.md#tag)> | body | no | length 0..200 | A list of key-value pairs that identify or categorize the data source connector. You can also use tags to help control access to the data source connector. Tag keys and values can consist of Unicode letters, digits, white space, and any of the following symbols: \_ . : / = + - @. |
| `syncSchedule` | string | body | no | length ..998; pattern `^[\s\S]*$` | Sets the frequency for Amazon Q Business to check the documents in your data source repository and update your index. If you don't set a schedule, Amazon Q Business won't periodically update the index.<br>Specify a `cron-` format schedule string or an empty string to indicate that the index is updated on demand. You can't specify the `Schedule` parameter when the `Type` parameter is set to `CUSTOM`. If you do, you receive a `ValidationException` exception. |
| `roleArn` | string | body | no | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of an IAM role with permission to access the data source and required resources. This field is required for all connector types except custom connectors, where it is optional. |
| `clientToken` | string | body | no | length 1..100 | A token you provide to identify a request to create a data source connector. Multiple calls to the `CreateDataSource` API with the same client token will create only one data source connector. |
| `documentEnrichmentConfiguration` | [DocumentEnrichmentConfiguration](shapes-1.md#documentenrichmentconfiguration) | body | no |  |  |
| `mediaExtractionConfiguration` | [MediaExtractionConfiguration](shapes-2.md#mediaextractionconfiguration) | body | no |  | The configuration for extracting information from media in documents during ingestion. |

Response (`CreateDataSourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `dataSourceId` | string | body | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the data source connector. |
| `dataSourceArn` | string | body | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of a data source in an Amazon Q Business application. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateIndex`

- Creates an Amazon Q Business index.<br>To determine if index creation has completed, check the `Status` field returned from a call to `DescribeIndex`. The `Status` field is set to `ACTIVE` when the index is ready to use.<br>Once the index is active, you can index your documents using the [`BatchPutDocument`](https://docs.aws.amazon.com/amazonq/latest/api-reference/API_BatchPutDocument.html) API or the [`CreateDataSource`](https://docs.aws.amazon.com/amazonq/latest/api-reference/API_CreateDataSource.html) API.
- HTTP: `POST /applications/{applicationId}/indices`
- CLI: `aws qbusiness create-index`
- boto3: `create_index` (client `qbusiness`)
- IAM actions: `qbusiness:CreateIndex`, `qbusiness:TagResource`

Request (`CreateIndexRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business application using the index. |
| `displayName` | string | body | yes | length 1..1000; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | A name for the Amazon Q Business index. |
| `description` | string | body | no | length 0..1000; pattern `^[\s\S]*$` | A description for the Amazon Q Business index. |
| `type` | [IndexType](shapes-1.md#indextype) | body | no |  | The index type that's suitable for your needs. For more information on what's included in each type of index, see [Amazon Q Business tiers](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/tiers.html#index-tiers). |
| `tags` | list<[Tag](shapes-2.md#tag)> | body | no | length 0..200 | A list of key-value pairs that identify or categorize the index. You can also use tags to help control access to the index. Tag keys and values can consist of Unicode letters, digits, white space, and any of the following symbols: \_ . : / = + - @. |
| `capacityConfiguration` | [IndexCapacityConfiguration](shapes-1.md#indexcapacityconfiguration) | body | no |  | The capacity units you want to provision for your index. You can add and remove capacity to fit your usage needs. |
| `clientToken` | string | body | no | length 1..100 | A token that you provide to identify the request to create an index. Multiple calls to the `CreateIndex` API with the same client token will create only one index. |

Response (`CreateIndexResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `indexId` | string | body | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier for the Amazon Q Business index. |
| `indexArn` | string | body | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of an Amazon Q Business index. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreatePlugin`

- Creates an Amazon Q Business plugin.
- HTTP: `POST /applications/{applicationId}/plugins`
- CLI: `aws qbusiness create-plugin`
- boto3: `create_plugin` (client `qbusiness`)
- IAM actions: `qbusiness:CreatePlugin`, `qbusiness:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreatePluginRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the application that will contain the plugin. |
| `displayName` | string | body | yes | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | A the name for your plugin. |
| `type` | [PluginType](shapes-2.md#plugintype) | body | yes |  | The type of plugin you want to create. |
| `authConfiguration` | [PluginAuthConfiguration](shapes-1.md#pluginauthconfiguration) | body | yes |  |  |
| `serverUrl` | string | body | no | length 1..2048; pattern `^(https?\|ftp\|file)://([^\s]*)$` | The source URL used for plugin configuration. |
| `customPluginConfiguration` | [CustomPluginConfiguration](shapes-2.md#custompluginconfiguration) | body | no |  | Contains configuration for a custom plugin. |
| `tags` | list<[Tag](shapes-2.md#tag)> | body | no | length 0..200 | A list of key-value pairs that identify or categorize the data source connector. You can also use tags to help control access to the data source connector. Tag keys and values can consist of Unicode letters, digits, white space, and any of the following symbols: \_ . : / = + - @. |
| `clientToken` | string | body | no | length 1..100 | A token that you provide to identify the request to create your Amazon Q Business plugin. |

Response (`CreatePluginResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `pluginId` | string | body | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier of the plugin created. |
| `pluginArn` | string | body | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of a plugin. |
| `buildStatus` | [PluginBuildStatus](shapes-1.md#pluginbuildstatus) | body |  | The current status of a plugin. A plugin is modified asynchronously. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateRetriever`

- Adds a retriever to your Amazon Q Business application.
- HTTP: `POST /applications/{applicationId}/retrievers`
- CLI: `aws qbusiness create-retriever`
- boto3: `create_retriever` (client `qbusiness`)
- IAM actions: `qbusiness:CreateRetriever`, `qbusiness:TagResource`, `iam:PassRole`

Request (`CreateRetrieverRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of your Amazon Q Business application. |
| `type` | [RetrieverType](shapes-2.md#retrievertype) | body | yes |  | The type of retriever you are using. |
| `displayName` | string | body | yes | length 1..1000; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The name of your retriever. |
| `configuration` | [RetrieverConfiguration](shapes-2.md#retrieverconfiguration) | body | yes |  |  |
| `roleArn` | string | body | no | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The ARN of an IAM role used by Amazon Q Business to access the basic authentication credentials stored in a Secrets Manager secret. |
| `clientToken` | string | body | no | length 1..100 | A token that you provide to identify the request to create your Amazon Q Business application retriever. |
| `tags` | list<[Tag](shapes-2.md#tag)> | body | no | length 0..200 | A list of key-value pairs that identify or categorize the retriever. You can also use tags to help control access to the retriever. Tag keys and values can consist of Unicode letters, digits, white space, and any of the following symbols: \_ . : / = + - @. |

Response (`CreateRetrieverResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `retrieverId` | string | body | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the retriever you are using. |
| `retrieverArn` | string | body | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of an IAM role associated with a retriever. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateSubscription`

- Subscribes an IAM Identity Center user or a group to a pricing tier for an Amazon Q Business application.<br>Amazon Q Business offers two subscription tiers: `Q_LITE` and `Q_BUSINESS`. Subscription tier determines feature access for the user. For more information on subscriptions and pricing tiers, see [Amazon Q Business pricing](https://aws.amazon.com/q/business/pricing/).<br>Note:<br>For an example IAM role policy for assigning subscriptions, see [Set up required permissions](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/setting-up.html#permissions) in the Amazon Q Business User Guide.
- HTTP: `POST /applications/{applicationId}/subscriptions`
- CLI: `aws qbusiness create-subscription`
- boto3: `create_subscription` (client `qbusiness`)
- IAM actions: `qbusiness:CreateSubscription`
- Idempotent

Request (`CreateSubscriptionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business application the subscription should be added to. |
| `principal` | [SubscriptionPrincipal](shapes-2.md#subscriptionprincipal) | body | yes |  | The IAM Identity Center `UserId` or `GroupId` of a user or group in the IAM Identity Center instance connected to the Amazon Q Business application. |
| `type` | [SubscriptionType](shapes-2.md#subscriptiontype) | body | yes |  | The type of Amazon Q Business subscription you want to create. |
| `clientToken` | string | body | no | length 1..100 | A token that you provide to identify the request to create a subscription for your Amazon Q Business application. |

Response (`CreateSubscriptionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `subscriptionId` | string | body | length 0..1224 | The identifier of the Amazon Q Business subscription created. |
| `subscriptionArn` | string | body | length 10..1224; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the Amazon Q Business subscription created. |
| `currentSubscription` | [SubscriptionDetails](shapes-2.md#subscriptiondetails) | body |  | The type of your current Amazon Q Business subscription. |
| `nextSubscription` | [SubscriptionDetails](shapes-2.md#subscriptiondetails) | body |  | The type of the Amazon Q Business subscription for the next month. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateUser`

- Creates a universally unique identifier (UUID) mapped to a list of local user ids within an application.
- HTTP: `POST /applications/{applicationId}/users`
- CLI: `aws qbusiness create-user`
- boto3: `create_user` (client `qbusiness`)
- IAM actions: `qbusiness:CreateUser`
- Idempotent

Request (`CreateUserRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the application for which the user mapping will be created. |
| `userId` | string | body | yes | length 1..2048 | The user emails attached to a user mapping. |
| `userAliases` | list<[UserAlias](shapes-2.md#useralias)> | body | no | length 0..100 | The list of user aliases in the mapping. |
| `clientToken` | string | body | no | length 1..100 | A token that you provide to identify the request to create your Amazon Q Business user mapping. |

Response (`CreateUserResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CreateWebExperience`

- Creates an Amazon Q Business web experience.
- HTTP: `POST /applications/{applicationId}/experiences`
- CLI: `aws qbusiness create-web-experience`
- boto3: `create_web_experience` (client `qbusiness`)
- IAM actions: `qbusiness:CreateWebExperience`, `qbusiness:TagResource`, `iam:PassRole`

Request (`CreateWebExperienceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business web experience. |
| `title` | string | body | no | length 0..500; pattern `^[\s\S]*$` | The title for your Amazon Q Business web experience. |
| `subtitle` | string | body | no | length 0..500; pattern `^[\s\S]*$` | A subtitle to personalize your Amazon Q Business web experience. |
| `welcomeMessage` | string | body | no | length 0..300 | The customized welcome message for end users of an Amazon Q Business web experience. |
| `samplePromptsControlMode` | [WebExperienceSamplePromptsControlMode](shapes-2.md#webexperiencesamplepromptscontrolmode) | body | no |  | Determines whether sample prompts are enabled in the web experience for an end user. |
| `origins` | list<string> | body | no | length 0..10 | Sets the website domain origins that are allowed to embed the Amazon Q Business web experience. The domain origin refers to the base URL for accessing a website including the protocol (`http/https`), the domain name, and the port number (if specified).<br>Note:<br>You must only submit a base URL and not a full path. For example, `https://docs.aws.amazon.com`. |
| `roleArn` | string | body | no | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the service role attached to your web experience.<br>Note:<br>The `roleArn` parameter is required when your Amazon Q Business application is created with IAM Identity Center. It is not required for SAML-based applications. |
| `tags` | list<[Tag](shapes-2.md#tag)> | body | no | length 0..200 | A list of key-value pairs that identify or categorize your Amazon Q Business web experience. You can also use tags to help control access to the web experience. Tag keys and values can consist of Unicode letters, digits, white space, and any of the following symbols: \_ . : / = + - @. |
| `clientToken` | string | body | no | length 1..100 | A token you provide to identify a request to create an Amazon Q Business web experience. |
| `identityProviderConfiguration` | [IdentityProviderConfiguration](shapes-2.md#identityproviderconfiguration) | body | no |  | Information about the identity provider (IdP) used to authenticate end users of an Amazon Q Business web experience. |
| `browserExtensionConfiguration` | [BrowserExtensionConfiguration](shapes-1.md#browserextensionconfiguration) | body | no |  | The browser extension configuration for an Amazon Q Business web experience.<br>Note:<br>For Amazon Q Business application using external OIDC-compliant identity providers (IdPs). The IdP administrator must add the browser extension sign-in redirect URLs to the IdP application. For more information, see [Configure external OIDC identity provider for your browser extensions.](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/browser-extensions.html). |
| `customizationConfiguration` | [CustomizationConfiguration](shapes-1.md#customizationconfiguration) | body | no |  | Sets the custom logo, favicon, font, and color used in the Amazon Q web experience. |

Response (`CreateWebExperienceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `webExperienceId` | string | body | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the Amazon Q Business web experience. |
| `webExperienceArn` | string | body | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of an Amazon Q Business web experience. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteApplication`

- Deletes an Amazon Q Business application.
- HTTP: `DELETE /applications/{applicationId}`
- CLI: `aws qbusiness delete-application`
- boto3: `delete_application` (client `qbusiness`)
- IAM actions: `qbusiness:DeleteApplication`
- Idempotent

Request (`DeleteApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business application. |

Response (`DeleteApplicationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteAttachment`

- Deletes an attachment associated with a specific Amazon Q Business conversation.
- HTTP: `DELETE /applications/{applicationId}/conversations/{conversationId}/attachments/{attachmentId}`
- CLI: `aws qbusiness delete-attachment`
- boto3: `delete_attachment` (client `qbusiness`)
- IAM actions: `qbusiness:DeleteAttachment`
- Idempotent

Request (`DeleteAttachmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The unique identifier for the Amazon Q Business application environment. |
| `conversationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The unique identifier of the conversation. |
| `attachmentId` | string | uri | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The unique identifier for the attachment. |
| `userId` | string | query `userId` | no | length 1..1024; pattern `^\P{C}*$` | The unique identifier of the user involved in the conversation. |

Response (`DeleteAttachmentResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`LicenseNotFoundException`](shapes-1.md#licensenotfoundexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteChatControlsConfiguration`

- Deletes chat controls configured for an existing Amazon Q Business application.
- HTTP: `DELETE /applications/{applicationId}/chatcontrols` (success 200)
- CLI: `aws qbusiness delete-chat-controls-configuration`
- boto3: `delete_chat_controls_configuration` (client `qbusiness`)
- IAM actions: `qbusiness:DeleteChatControlsConfiguration`
- Idempotent

Request (`DeleteChatControlsConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the application the chat controls have been configured for. |

Response (`DeleteChatControlsConfigurationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteChatResponseConfiguration`

- Deletes a specified chat response configuration from an Amazon Q Business application.
- HTTP: `DELETE /applications/{applicationId}/chatresponseconfigurations/{chatResponseConfigurationId}`
- CLI: `aws qbusiness delete-chat-response-configuration`
- boto3: `delete_chat_response_configuration` (client `qbusiness`)
- IAM actions: `qbusiness:DeleteChatResponseConfiguration`
- Idempotent

Request (`DeleteChatResponseConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The unique identifier of theAmazon Q Business application from which to delete the chat response configuration. |
| `chatResponseConfigurationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The unique identifier of the chat response configuration to delete from the specified application. |

Response (`DeleteChatResponseConfigurationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteConversation`

- Deletes an Amazon Q Business web experience conversation.
- HTTP: `DELETE /applications/{applicationId}/conversations/{conversationId}`
- CLI: `aws qbusiness delete-conversation`
- boto3: `delete_conversation` (client `qbusiness`)
- IAM actions: `qbusiness:DeleteConversation`
- Idempotent

Request (`DeleteConversationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `conversationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business web experience conversation being deleted. |
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business application associated with the conversation. |
| `userId` | string | query `userId` | no | length 1..1024; pattern `^\P{C}*$` | The identifier of the user who is deleting the conversation. |

Response (`DeleteConversationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`LicenseNotFoundException`](shapes-1.md#licensenotfoundexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteDataAccessor`

- Deletes a specified data accessor. This operation permanently removes the data accessor and its associated IAM Identity Center application. Any access granted to the ISV through this data accessor will be revoked.
- HTTP: `DELETE /applications/{applicationId}/dataaccessors/{dataAccessorId}`
- CLI: `aws qbusiness delete-data-accessor`
- boto3: `delete_data_accessor` (client `qbusiness`)
- IAM actions: `qbusiness:DeleteDataAccessor`
- Idempotent

Request (`DeleteDataAccessorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The unique identifier of the Amazon Q Business application. |
| `dataAccessorId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The unique identifier of the data accessor to delete. |

Response (`DeleteDataAccessorResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteDataSource`

- Deletes an Amazon Q Business data source connector. While the data source is being deleted, the `Status` field returned by a call to the `DescribeDataSource` API is set to `DELETING`.
- HTTP: `DELETE /applications/{applicationId}/indices/{indexId}/datasources/{dataSourceId}`
- CLI: `aws qbusiness delete-data-source`
- boto3: `delete_data_source` (client `qbusiness`)
- IAM actions: `qbusiness:DeleteDataSource`
- Idempotent

Request (`DeleteDataSourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business application used with the data source connector. |
| `indexId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the index used with the data source connector. |
| `dataSourceId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the data source connector that you want to delete. |

Response (`DeleteDataSourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteGroup`

- Deletes a group so that all users and sub groups that belong to the group can no longer access documents only available to that group. For example, after deleting the group "Summer Interns", all interns who belonged to that group no longer see intern-only documents in their chat results.<br>If you want to delete, update, or replace users or sub groups of a group, you need to use the `PutGroup` operation. For example, if a user in the group "Engineering" leaves the engineering team and another user takes their place, you provide an updated list of users or sub groups that belong to the "Engineering" group when calling `PutGroup`.
- HTTP: `DELETE /applications/{applicationId}/indices/{indexId}/groups/{groupName}`
- CLI: `aws qbusiness delete-group`
- boto3: `delete_group` (client `qbusiness`)
- IAM actions: `qbusiness:DeleteGroup`
- Idempotent

Request (`DeleteGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the application in which the group mapping belongs. |
| `indexId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the index you want to delete the group from. |
| `groupName` | string | uri | yes | length 1..1024; pattern `^\P{C}*$` | The name of the group you want to delete. |
| `dataSourceId` | string | query `dataSourceId` | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the data source linked to the group<br>A group can be tied to multiple data sources. You can delete a group from accessing documents in a certain data source. For example, the groups "Research", "Engineering", and "Sales and Marketing" are all tied to the company's documents stored in the data sources Confluence and Salesforce. You want to delete "Research" and "Engineering" groups from Salesforce, so that these groups cannot access customer-related documents stored in Salesforce. Only "Sales and Marketing" should access documents in the Salesforce data source. |

Response (`DeleteGroupResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteIndex`

- Deletes an Amazon Q Business index.
- HTTP: `DELETE /applications/{applicationId}/indices/{indexId}`
- CLI: `aws qbusiness delete-index`
- boto3: `delete_index` (client `qbusiness`)
- IAM actions: `qbusiness:DeleteIndex`
- Idempotent

Request (`DeleteIndexRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business application the Amazon Q Business index is linked to. |
| `indexId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business index. |

Response (`DeleteIndexResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeletePlugin`

- Deletes an Amazon Q Business plugin.
- HTTP: `DELETE /applications/{applicationId}/plugins/{pluginId}`
- CLI: `aws qbusiness delete-plugin`
- boto3: `delete_plugin` (client `qbusiness`)
- IAM actions: `qbusiness:DeletePlugin`
- Idempotent

Request (`DeletePluginRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier the application attached to the Amazon Q Business plugin. |
| `pluginId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier of the plugin being deleted. |

Response (`DeletePluginResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteRetriever`

- Deletes the retriever used by an Amazon Q Business application.
- HTTP: `DELETE /applications/{applicationId}/retrievers/{retrieverId}`
- CLI: `aws qbusiness delete-retriever`
- boto3: `delete_retriever` (client `qbusiness`)
- IAM actions: `qbusiness:DeleteRetriever`
- Idempotent

Request (`DeleteRetrieverRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business application using the retriever. |
| `retrieverId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the retriever being deleted. |

Response (`DeleteRetrieverResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteUser`

- Deletes a user by email id.
- HTTP: `DELETE /applications/{applicationId}/users/{userId}`
- CLI: `aws qbusiness delete-user`
- boto3: `delete_user` (client `qbusiness`)
- IAM actions: `qbusiness:DeleteUser`
- Idempotent

Request (`DeleteUserRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the application from which the user is being deleted. |
| `userId` | string | uri | yes | length 1..2048 | The user email being deleted. |

Response (`DeleteUserResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DeleteWebExperience`

- Deletes an Amazon Q Business web experience.
- HTTP: `DELETE /applications/{applicationId}/experiences/{webExperienceId}`
- CLI: `aws qbusiness delete-web-experience`
- boto3: `delete_web_experience` (client `qbusiness`)
- IAM actions: `qbusiness:DeleteWebExperience`
- Idempotent

Request (`DeleteWebExperienceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business application linked to the Amazon Q Business web experience. |
| `webExperienceId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the Amazon Q Business web experience being deleted. |

Response (`DeleteWebExperienceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `DisassociatePermission`

- Removes a permission policy from a Amazon Q Business application, revoking the cross-account access that was previously granted to an ISV. This operation deletes the specified policy statement from the application's permission policy.
- HTTP: `DELETE /applications/{applicationId}/policy/{statementId}`
- CLI: `aws qbusiness disassociate-permission`
- boto3: `disassociate_permission` (client `qbusiness`)
- IAM actions: `qbusiness:DisassociatePermission`, `qbusiness:PutResourcePolicy`
- Idempotent

Request (`DisassociatePermissionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The unique identifier of the Amazon Q Business application. |
| `statementId` | string | uri | yes | length 1..2048 | The statement ID of the permission to remove. |

Response (`DisassociatePermissionResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetApplication`

- Gets information about an existing Amazon Q Business application.
- HTTP: `GET /applications/{applicationId}`
- CLI: `aws qbusiness get-application`
- boto3: `get_application` (client `qbusiness`)
- IAM actions: `qbusiness:GetApplication`
- Read-only

Request (`GetApplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business application. |

Response (`GetApplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `displayName` | string | body | length 1..1000; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The name of the Amazon Q Business application. |
| `applicationId` | string | body | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business application. |
| `applicationArn` | string | body | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the Amazon Q Business application. |
| `identityType` | [IdentityType](shapes-1.md#identitytype) | body |  | The authentication type being used by a Amazon Q Business application. |
| `iamIdentityProviderArn` | string | body | length 20..2048; pattern `^arn:[a-z0-9-\.]{1,63}:iam::\d{12}:(oidc-provider\|saml-provider)/[a-zA-Z0-9_\.\/@\-]+$` | The Amazon Resource Name (ARN) of an identity provider being used by an Amazon Q Business application. |
| `identityCenterApplicationArn` | string | body | length 10..1224; pattern `^arn:[a-z0-9-\.]{1,63}:sso::\d{12}:application/(sso)?ins-[a-zA-Z0-9-.]{16}/apl-[a-zA-Z0-9]{16}$` | The Amazon Resource Name (ARN) of the AWS IAM Identity Center instance attached to your Amazon Q Business application. |
| `roleArn` | string | body | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the IAM with permissions to access your CloudWatch logs and metrics. |
| `status` | [ApplicationStatus](shapes-1.md#applicationstatus) | body |  | The status of the Amazon Q Business application. |
| `description` | string | body | length 0..1000; pattern `^[\s\S]*$` | A description for the Amazon Q Business application. |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | body |  | The identifier of the Amazon Web Services KMS key that is used to encrypt your data. Amazon Q Business doesn't support asymmetric keys. |
| `createdAt` | timestamp | body |  | The Unix timestamp when the Amazon Q Business application was last updated. |
| `updatedAt` | timestamp | body |  | The Unix timestamp when the Amazon Q Business application was last updated. |
| `error` | [ErrorDetail](shapes-1.md#errordetail) | body |  | If the `Status` field is set to `ERROR`, the `ErrorMessage` field contains a description of the error that caused the synchronization to fail. |
| `attachmentsConfiguration` | [AppliedAttachmentsConfiguration](shapes-1.md#appliedattachmentsconfiguration) | body |  | Settings for whether end users can upload files directly during chat. |
| `qAppsConfiguration` | [QAppsConfiguration](shapes-2.md#qappsconfiguration) | body |  | Settings for whether end users can create and use Amazon Q Apps in the web experience. |
| `personalizationConfiguration` | [PersonalizationConfiguration](shapes-1.md#personalizationconfiguration) | body |  | Configuration information about chat response personalization. For more information, see [Personalizing chat responses](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/personalizing-chat-responses.html). |
| `autoSubscriptionConfiguration` | [AutoSubscriptionConfiguration](shapes-2.md#autosubscriptionconfiguration) | body |  | Settings for auto-subscription behavior for this application. This is only applicable to SAML and OIDC applications. |
| `clientIdsForOIDC` | list<string> | body |  | The OIDC client ID for a Amazon Q Business application. |
| `quickSightConfiguration` | [QuickSightConfiguration](shapes-2.md#quicksightconfiguration) | body |  | The Amazon Quick Suite authentication configuration for the Amazon Q Business application. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetChatControlsConfiguration`

- Gets information about chat controls configured for an existing Amazon Q Business application.
- HTTP: `GET /applications/{applicationId}/chatcontrols` (success 200)
- CLI: `aws qbusiness get-chat-controls-configuration`
- boto3: `get_chat_controls_configuration` (client `qbusiness`)
- IAM actions: `qbusiness:GetChatControlsConfiguration`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `topicConfigurations`
- Read-only

Request (`GetChatControlsConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the application for which the chat controls are configured. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of configured chat controls to return. |
| `nextToken` | string | query `nextToken` | no | length 1..800 | If the `maxResults` response was incomplete because there is more data to retrieve, Amazon Q Business returns a pagination token in the response. You can use this pagination token to retrieve the next set of Amazon Q Business chat controls configured. |

Response (`GetChatControlsConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `responseScope` | [ResponseScope](shapes-2.md#responsescope) | body |  | The response scope configured for a Amazon Q Business application. This determines whether your application uses its retrieval augmented generation (RAG) system to generate answers only from your enterprise data, or also uses the large language models (LLM) knowledge to respons to end user questions in chat. |
| `orchestrationConfiguration` | [AppliedOrchestrationConfiguration](shapes-1.md#appliedorchestrationconfiguration) | body |  | The chat response orchestration settings for your application.<br>Note:<br>Chat orchestration is optimized to work for English language content. For more details on language support in Amazon Q Business, see [Supported languages](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/supported-languages.html). |
| `blockedPhrases` | [BlockedPhrasesConfiguration](shapes-1.md#blockedphrasesconfiguration) | body |  | The phrases blocked from chat by your chat control configuration. |
| `topicConfigurations` | list<[TopicConfiguration](shapes-2.md#topicconfiguration)> | body | length ..10 | The topic specific controls configured for a Amazon Q Business application. |
| `creatorModeConfiguration` | [AppliedCreatorModeConfiguration](shapes-1.md#appliedcreatormodeconfiguration) | body |  | The configuration details for `CREATOR_MODE`. |
| `nextToken` | string | body | length 1..800 | If the `maxResults` response was incomplete because there is more data to retrieve, Amazon Q Business returns a pagination token in the response. You can use this pagination token to retrieve the next set of Amazon Q Business chat controls configured. |
| `hallucinationReductionConfiguration` | [HallucinationReductionConfiguration](shapes-1.md#hallucinationreductionconfiguration) | body |  | The hallucination reduction settings for your application. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetChatResponseConfiguration`

- Retrieves detailed information about a specific chat response configuration from an Amazon Q Business application. This operation returns the complete configuration settings and metadata.
- HTTP: `GET /applications/{applicationId}/chatresponseconfigurations/{chatResponseConfigurationId}`
- CLI: `aws qbusiness get-chat-response-configuration`
- boto3: `get_chat_response_configuration` (client `qbusiness`)
- IAM actions: `qbusiness:GetChatResponseConfiguration`
- Read-only

Request (`GetChatResponseConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The unique identifier of the Amazon Q Business application containing the chat response configuration to retrieve. |
| `chatResponseConfigurationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The unique identifier of the chat response configuration to retrieve from the specified application. |

Response (`GetChatResponseConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `chatResponseConfigurationId` | string | body | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The unique identifier of the retrieved chat response configuration. |
| `chatResponseConfigurationArn` | string | body | length 1..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the retrieved chat response configuration, which uniquely identifies the resource across all Amazon Web Services services. |
| `displayName` | string | body | length 1..100 | The human-readable name of the retrieved chat response configuration, making it easier to identify among multiple configurations. |
| `createdAt` | timestamp | body |  | The timestamp indicating when the chat response configuration was initially created. |
| `inUseConfiguration` | [ChatResponseConfigurationDetail](shapes-2.md#chatresponseconfigurationdetail) | body |  | The currently active configuration settings that are being used to generate responses in the Amazon Q Business application. |
| `lastUpdateConfiguration` | [ChatResponseConfigurationDetail](shapes-2.md#chatresponseconfigurationdetail) | body |  | Information about the most recent update to the configuration, including timestamp and modification details. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetDataAccessor`

- Retrieves information about a specified data accessor. This operation returns details about the data accessor, including its display name, unique identifier, Amazon Resource Name (ARN), the associated Amazon Q Business application and IAM Identity Center application, the IAM role for the ISV, the action configurations, and the timestamps for when the data accessor was created and last updated.
- HTTP: `GET /applications/{applicationId}/dataaccessors/{dataAccessorId}`
- CLI: `aws qbusiness get-data-accessor`
- boto3: `get_data_accessor` (client `qbusiness`)
- IAM actions: `qbusiness:GetDataAccessor`
- Read-only

Request (`GetDataAccessorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The unique identifier of the Amazon Q Business application. |
| `dataAccessorId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The unique identifier of the data accessor to retrieve. |

Response (`GetDataAccessorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `displayName` | string | body | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$`; sensitive | The friendly name of the data accessor. |
| `dataAccessorId` | string | body | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The unique identifier of the data accessor. |
| `dataAccessorArn` | string | body | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the data accessor. |
| `applicationId` | string | body | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The unique identifier of the Amazon Q Business application associated with this data accessor. |
| `idcApplicationArn` | string | body | length 10..1224; pattern `^arn:[a-z0-9-\.]{1,63}:sso::\d{12}:application/(sso)?ins-[a-zA-Z0-9-.]{16}/apl-[a-zA-Z0-9]{16}$` | The Amazon Resource Name (ARN) of the IAM Identity Center application associated with this data accessor. |
| `principal` | string | body | length 1..1284; pattern `^arn:[a-z0-9-\.]{1,63}:iam::[0-9]{12}:role/[a-zA-Z0-9_/+=,.@-]+$` | The Amazon Resource Name (ARN) of the IAM role for the ISV associated with this data accessor. |
| `actionConfigurations` | list<[ActionConfiguration](shapes-1.md#actionconfiguration)> | body | length 1..10 | The list of action configurations specifying the allowed actions and any associated filters. |
| `authenticationDetail` | [DataAccessorAuthenticationDetail](shapes-1.md#dataaccessorauthenticationdetail) | body |  | The authentication configuration details for the data accessor. This specifies how the ISV authenticates when accessing data through this data accessor. |
| `createdAt` | timestamp | body |  | The timestamp when the data accessor was created. |
| `updatedAt` | timestamp | body |  | The timestamp when the data accessor was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetDataSource`

- Gets information about an existing Amazon Q Business data source connector.
- HTTP: `GET /applications/{applicationId}/indices/{indexId}/datasources/{dataSourceId}`
- CLI: `aws qbusiness get-data-source`
- boto3: `get_data_source` (client `qbusiness`)
- IAM actions: `qbusiness:GetDataSource`
- Read-only

Request (`GetDataSourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business application. |
| `indexId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identfier of the index used with the data source connector. |
| `dataSourceId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the data source connector. |

Response (`GetDataSourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `applicationId` | string | body | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business application. |
| `indexId` | string | body | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the index linked to the data source connector. |
| `dataSourceId` | string | body | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the data source connector. |
| `dataSourceArn` | string | body | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the data source. |
| `displayName` | string | body | length 1..1000; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The name for the data source connector. |
| `type` | string | body | length 1..2048 | The type of the data source connector. For example, `S3`. |
| `configuration` | document | body |  | The details of how the data source connector is configured. |
| `vpcConfiguration` | [DataSourceVpcConfiguration](shapes-1.md#datasourcevpcconfiguration) | body |  | Configuration information for an Amazon VPC (Virtual Private Cloud) to connect to your data source. |
| `createdAt` | timestamp | body |  | The Unix timestamp when the data source connector was created. |
| `updatedAt` | timestamp | body |  | The Unix timestamp when the data source connector was last updated. |
| `description` | string | body | length 0..1000; pattern `^[\s\S]*$` | The description for the data source connector. |
| `status` | [DataSourceStatus](shapes-1.md#datasourcestatus) | body |  | The current status of the data source connector. When the `Status` field value is `FAILED`, the `ErrorMessage` field contains a description of the error that caused the data source connector to fail. |
| `syncSchedule` | string | body | length ..998; pattern `^[\s\S]*$` | The schedule for Amazon Q Business to update the index. |
| `roleArn` | string | body | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the role with permission to access the data source and required resources. |
| `error` | [ErrorDetail](shapes-1.md#errordetail) | body |  | When the `Status` field value is `FAILED`, the `ErrorMessage` field contains a description of the error that caused the data source connector to fail. |
| `documentEnrichmentConfiguration` | [DocumentEnrichmentConfiguration](shapes-1.md#documentenrichmentconfiguration) | body |  |  |
| `mediaExtractionConfiguration` | [MediaExtractionConfiguration](shapes-2.md#mediaextractionconfiguration) | body |  | The configuration for extracting information from media in documents for the data source. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetDocumentContent`

- Retrieves the content of a document that was ingested into Amazon Q Business. This API validates user authorization against document ACLs before returning a pre-signed URL for secure document access. You can download or view source documents referenced in chat responses through the URL.
- HTTP: `GET /applications/{applicationId}/index/{indexId}/documents/{documentId}/content`
- CLI: `aws qbusiness get-document-content`
- boto3: `get_document_content` (client `qbusiness`)
- IAM actions: `qbusiness:GetDocumentContent`
- Read-only

Request (`GetDocumentContentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The unique identifier of the Amazon Q Business application containing the document. This ensures the request is scoped to the correct application environment and its associated security policies. |
| `indexId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the index where documents are indexed. |
| `dataSourceId` | string | query `dataSourceId` | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the data source from which the document was ingested. This field is not present if the document is ingested by directly calling the BatchPutDocument API. If the document is from a file-upload data source, the datasource will be "uploaded-docs-file-stat-datasourceid". |
| `documentId` | string | uri | yes | length 1..1825; pattern `^\P{C}*$` | The unique identifier of the document that is indexed via BatchPutDocument API or file-upload or connector sync. It is also found in chat or chatSync response. |
| `outputFormat` | [OutputFormat](shapes-1.md#outputformat) | query `outputFormat` | no |  | Document outputFormat. Defaults to RAW if not selected. |

Response (`GetDocumentContentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `presignedUrl` | string | body | length 1..2048 | A pre-signed URL that provides temporary access to download the document content directly from Amazon Q Business. The URL expires after 5 minutes for security purposes. This URL is generated only after successful ACL validation. |
| `mimeType` | string | body | length 1..2048 | The MIME type of the document content. When outputFormat is RAW, this corresponds to the original document's MIME type (e.g., application/pdf, text/plain, application/vnd.openxmlformats-officedocument.wordprocessingml.document). When outputFormat is EXTRACTED, the MIME type is always application/json. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetGroup`

- Describes a group by group name.
- HTTP: `GET /applications/{applicationId}/indices/{indexId}/groups/{groupName}`
- CLI: `aws qbusiness get-group`
- boto3: `get_group` (client `qbusiness`)
- IAM actions: `qbusiness:GetGroup`
- Read-only

Request (`GetGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the application id the group is attached to. |
| `indexId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the index the group is attached to. |
| `groupName` | string | uri | yes | length 1..1024; pattern `^\P{C}*$` | The name of the group. |
| `dataSourceId` | string | query `dataSourceId` | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the data source the group is attached to. |

Response (`GetGroupResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | [GroupStatusDetail](shapes-1.md#groupstatusdetail) | body |  | The current status of the group. |
| `statusHistory` | list<[GroupStatusDetail](shapes-1.md#groupstatusdetail)> | body |  | The status history of the group. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetIndex`

- Gets information about an existing Amazon Q Business index.
- HTTP: `GET /applications/{applicationId}/indices/{indexId}`
- CLI: `aws qbusiness get-index`
- boto3: `get_index` (client `qbusiness`)
- IAM actions: `qbusiness:GetIndex`
- Read-only

Request (`GetIndexRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business application connected to the index. |
| `indexId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business index you want information on. |

Response (`GetIndexResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `applicationId` | string | body | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business application associated with the index. |
| `indexId` | string | body | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business index. |
| `displayName` | string | body | length 1..1000; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The name of the Amazon Q Business index. |
| `indexArn` | string | body | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the Amazon Q Business index. |
| `status` | [IndexStatus](shapes-1.md#indexstatus) | body |  | The current status of the index. When the value is `ACTIVE`, the index is ready for use. If the `Status` field value is `FAILED`, the `ErrorMessage` field contains a message that explains why. |
| `type` | [IndexType](shapes-1.md#indextype) | body |  | The type of index attached to your Amazon Q Business application. |
| `description` | string | body | length 0..1000; pattern `^[\s\S]*$` | The description for the Amazon Q Business index. |
| `createdAt` | timestamp | body |  | The Unix timestamp when the Amazon Q Business index was created. |
| `updatedAt` | timestamp | body |  | The Unix timestamp when the Amazon Q Business index was last updated. |
| `capacityConfiguration` | [IndexCapacityConfiguration](shapes-1.md#indexcapacityconfiguration) | body |  | The storage capacity units chosen for your Amazon Q Business index. |
| `documentAttributeConfigurations` | list<[DocumentAttributeConfiguration](shapes-2.md#documentattributeconfiguration)> | body | length 1..500 | Configuration information for document attributes or metadata. Document metadata are fields associated with your documents. For example, the company department name associated with each document. For more information, see [Understanding document attributes](https://docs.aws.amazon.com/amazonq/latest/business-use-dg/doc-attributes-types.html#doc-attributes). |
| `error` | [ErrorDetail](shapes-1.md#errordetail) | body |  | When the `Status` field value is `FAILED`, the `ErrorMessage` field contains a message that explains why. |
| `indexStatistics` | [IndexStatistics](shapes-2.md#indexstatistics) | body |  | Provides information about the number of documents indexed. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetMedia`

- Returns the image bytes corresponding to a media object. If you have implemented your own application with the Chat and ChatSync APIs, and have enabled content extraction from visual data in Amazon Q Business, you use the GetMedia API operation to download the images so you can show them in your UI with responses.<br>For more information, see [Extracting semantic meaning from images and visuals](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/extracting-meaning-from-images.html).
- HTTP: `GET /applications/{applicationId}/conversations/{conversationId}/messages/{messageId}/media/{mediaId}`
- CLI: `aws qbusiness get-media`
- boto3: `get_media` (client `qbusiness`)
- IAM actions: `qbusiness:GetMedia`
- Read-only

Request (`GetMediaRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business which contains the media object. |
| `conversationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business conversation. |
| `messageId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business message. |
| `mediaId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the media object. You can find this in the `sourceAttributions` returned by the `Chat`, `ChatSync`, and `ListMessages` API responses. |

Response (`GetMediaResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `mediaBytes` | blob | body |  | The base64-encoded bytes of the media object. |
| `mediaMimeType` | string | body | length 1..2048 | The MIME type of the media object (image/png). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`LicenseNotFoundException`](shapes-1.md#licensenotfoundexception), [`MediaTooLargeException`](shapes-1.md#mediatoolargeexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetPlugin`

- Gets information about an existing Amazon Q Business plugin.
- HTTP: `GET /applications/{applicationId}/plugins/{pluginId}`
- CLI: `aws qbusiness get-plugin`
- boto3: `get_plugin` (client `qbusiness`)
- IAM actions: `qbusiness:GetPlugin`
- Read-only

Request (`GetPluginRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the application which contains the plugin. |
| `pluginId` | string | uri | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier of the plugin. |

Response (`GetPluginResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `applicationId` | string | body | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the application which contains the plugin. |
| `pluginId` | string | body | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier of the plugin. |
| `displayName` | string | body | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The name of the plugin. |
| `type` | [PluginType](shapes-2.md#plugintype) | body |  | The type of the plugin. |
| `serverUrl` | string | body | length 1..2048; pattern `^(https?\|ftp\|file)://([^\s]*)$` | The source URL used for plugin configuration. |
| `authConfiguration` | [PluginAuthConfiguration](shapes-1.md#pluginauthconfiguration) | body |  |  |
| `customPluginConfiguration` | [CustomPluginConfiguration](shapes-2.md#custompluginconfiguration) | body |  | Configuration information required to create a custom plugin. |
| `buildStatus` | [PluginBuildStatus](shapes-1.md#pluginbuildstatus) | body |  | The current status of a plugin. A plugin is modified asynchronously. |
| `pluginArn` | string | body | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the role with permission to access resources needed to create the plugin. |
| `state` | [PluginState](shapes-2.md#pluginstate) | body |  | The current state of the plugin. |
| `createdAt` | timestamp | body |  | The timestamp for when the plugin was created. |
| `updatedAt` | timestamp | body |  | The timestamp for when the plugin was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetPolicy`

- Retrieves the current permission policy for a Amazon Q Business application. The policy is returned as a JSON-formatted string and defines the IAM actions that are allowed or denied for the application's resources.
- HTTP: `GET /applications/{applicationId}/policy`
- CLI: `aws qbusiness get-policy`
- boto3: `get_policy` (client `qbusiness`)
- IAM actions: `qbusiness:GetPolicy`
- Read-only

Request (`GetPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The unique identifier of the Amazon Q Business application. |

Response (`GetPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `policy` | string | body | length 1..2048 | The JSON representation of the permission policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetRetriever`

- Gets information about an existing retriever used by an Amazon Q Business application.
- HTTP: `GET /applications/{applicationId}/retrievers/{retrieverId}`
- CLI: `aws qbusiness get-retriever`
- boto3: `get_retriever` (client `qbusiness`)
- IAM actions: `qbusiness:GetRetriever`
- Read-only

Request (`GetRetrieverRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business application using the retriever. |
| `retrieverId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the retriever. |

Response (`GetRetrieverResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `applicationId` | string | body | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business application using the retriever. |
| `retrieverId` | string | body | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the retriever. |
| `retrieverArn` | string | body | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the IAM role associated with the retriever. |
| `type` | [RetrieverType](shapes-2.md#retrievertype) | body |  | The type of the retriever. |
| `status` | [RetrieverStatus](shapes-2.md#retrieverstatus) | body |  | The status of the retriever. |
| `displayName` | string | body | length 1..1000; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The name of the retriever. |
| `configuration` | [RetrieverConfiguration](shapes-2.md#retrieverconfiguration) | body |  |  |
| `roleArn` | string | body | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the role with the permission to access the retriever and required resources. |
| `createdAt` | timestamp | body |  | The Unix timestamp when the retriever was created. |
| `updatedAt` | timestamp | body |  | The Unix timestamp when the retriever was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetUser`

- Describes the universally unique identifier (UUID) associated with a local user in a data source.
- HTTP: `GET /applications/{applicationId}/users/{userId}`
- CLI: `aws qbusiness get-user`
- boto3: `get_user` (client `qbusiness`)
- IAM actions: `qbusiness:GetUser`
- Read-only

Request (`GetUserRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the application connected to the user. |
| `userId` | string | uri | yes | length 1..2048 | The user email address attached to the user. |

Response (`GetUserResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `userAliases` | list<[UserAlias](shapes-2.md#useralias)> | body |  | A list of user aliases attached to a user. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetWebExperience`

- Gets information about an existing Amazon Q Business web experience.
- HTTP: `GET /applications/{applicationId}/experiences/{webExperienceId}`
- CLI: `aws qbusiness get-web-experience`
- boto3: `get_web_experience` (client `qbusiness`)
- IAM actions: `qbusiness:GetWebExperience`
- Read-only

Request (`GetWebExperienceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business application linked to the web experience. |
| `webExperienceId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the Amazon Q Business web experience. |

Response (`GetWebExperienceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `applicationId` | string | body | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business application linked to the web experience. |
| `webExperienceId` | string | body | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the Amazon Q Business web experience. |
| `webExperienceArn` | string | body | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the role with the permission to access the Amazon Q Business web experience and required resources. |
| `defaultEndpoint` | string | body | length 1..2048; pattern `^(https?\|ftp\|file)://([^\s]*)$` | The endpoint of your Amazon Q Business web experience. |
| `status` | [WebExperienceStatus](shapes-2.md#webexperiencestatus) | body |  | The current status of the Amazon Q Business web experience. When the `Status` field value is `FAILED`, the `ErrorMessage` field contains a description of the error that caused the data source connector to fail. |
| `createdAt` | timestamp | body |  | The Unix timestamp when the Amazon Q Business web experience was last created. |
| `updatedAt` | timestamp | body |  | The Unix timestamp when the Amazon Q Business web experience was last updated. |
| `title` | string | body | length 0..500; pattern `^[\s\S]*$` | The title for your Amazon Q Business web experience. |
| `subtitle` | string | body | length 0..500; pattern `^[\s\S]*$` | The subtitle for your Amazon Q Business web experience. |
| `welcomeMessage` | string | body | length 0..300 | The customized welcome message for end users of an Amazon Q Business web experience. |
| `samplePromptsControlMode` | [WebExperienceSamplePromptsControlMode](shapes-2.md#webexperiencesamplepromptscontrolmode) | body |  | Determines whether sample prompts are enabled in the web experience for an end user. |
| `origins` | list<string> | body | length 0..10 | Gets the website domain origins that are allowed to embed the Amazon Q Business web experience. The domain origin refers to the base URL for accessing a website including the protocol (`http/https`), the domain name, and the port number (if specified). |
| `roleArn` | string | body | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the service role attached to your web experience. |
| `identityProviderConfiguration` | [IdentityProviderConfiguration](shapes-2.md#identityproviderconfiguration) | body |  | Information about the identity provider (IdP) used to authenticate end users of an Amazon Q Business web experience. |
| `authenticationConfiguration` | [WebExperienceAuthConfiguration](shapes-2.md#webexperienceauthconfiguration) | body | deprecated: Property associated with legacy SAML IdP flow. Deprecated in favor of using AWS IAM Identity Center for user management. | The authentication configuration information for your Amazon Q Business web experience. |
| `error` | [ErrorDetail](shapes-1.md#errordetail) | body |  | When the `Status` field value is `FAILED`, the `ErrorMessage` field contains a description of the error that caused the data source connector to fail. |
| `browserExtensionConfiguration` | [BrowserExtensionConfiguration](shapes-1.md#browserextensionconfiguration) | body |  | The browser extension configuration for an Amazon Q Business web experience. |
| `customizationConfiguration` | [CustomizationConfiguration](shapes-1.md#customizationconfiguration) | body |  | Gets the custom logo, favicon, font, and color used in the Amazon Q web experience. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListApplications`

- Lists Amazon Q Business applications.<br>Note:<br>Amazon Q Business applications may securely transmit data for processing across Amazon Web Services Regions within your geography. For more information, see [Cross region inference in Amazon Q Business](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/cross-region-inference.html).
- HTTP: `GET /applications`
- CLI: `aws qbusiness list-applications`
- boto3: `list_applications` (client `qbusiness`)
- IAM actions: `qbusiness:ListApplications`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `applications`
- Read-only

Request (`ListApplicationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length 1..800 | If the `maxResults` response was incomplete because there is more data to retrieve, Amazon Q Business returns a pagination token in the response. You can use this pagination token to retrieve the next set of Amazon Q Business applications. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of Amazon Q Business applications to return. |

Response (`ListApplicationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..800 | If the response is truncated, Amazon Q Business returns this token. You can use this token in a subsequent request to retrieve the next set of applications. |
| `applications` | list<[Application](shapes-2.md#application)> | body |  | An array of summary information on the configuration of one or more Amazon Q Business applications. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListAttachments`

- Gets a list of attachments associated with an Amazon Q Business web experience or a list of attachements associated with a specific Amazon Q Business conversation.
- HTTP: `GET /applications/{applicationId}/attachments`
- CLI: `aws qbusiness list-attachments`
- boto3: `list_attachments` (client `qbusiness`)
- IAM actions: `qbusiness:ListAttachments`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `attachments`
- Read-only

Request (`ListAttachmentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The unique identifier for the Amazon Q Business application. |
| `conversationId` | string | query `conversationId` | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The unique identifier of the Amazon Q Business web experience conversation. |
| `userId` | string | query `userId` | no | length 1..1024; pattern `^\P{C}*$` | The unique identifier of the user involved in the Amazon Q Business web experience conversation. |
| `nextToken` | string | query `nextToken` | no | length 1..800 | If the number of attachments returned exceeds `maxResults`, Amazon Q Business returns a next token as a pagination token to retrieve the next set of attachments. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of attachements to return. |

Response (`ListAttachmentsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `attachments` | list<[Attachment](shapes-1.md#attachment)> | body |  | An array of information on one or more attachments. |
| `nextToken` | string | body | length 1..800 | If the response is truncated, Amazon Q Business returns this token, which you can use in a later request to list the next set of attachments. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`LicenseNotFoundException`](shapes-1.md#licensenotfoundexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListChatResponseConfigurations`

- Retrieves a list of all chat response configurations available in a specified Amazon Q Business application. This operation returns summary information about each configuration to help administrators manage and select appropriate response settings.
- HTTP: `GET /applications/{applicationId}/chatresponseconfigurations`
- CLI: `aws qbusiness list-chat-response-configurations`
- boto3: `list_chat_response_configurations` (client `qbusiness`)
- IAM actions: `qbusiness:ListChatResponseConfigurations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `chatResponseConfigurations`
- Read-only

Request (`ListChatResponseConfigurationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The unique identifier of the Amazon Q Business application for which to list available chat response configurations. |
| `maxResults` | integer | query `maxResults` | no |  | The maximum number of chat response configurations to return in a single response. This parameter helps control pagination of results when many configurations exist. |
| `nextToken` | string | query `nextToken` | no | length 1..800 | A pagination token used to retrieve the next set of results when the number of configurations exceeds the specified `maxResults` value. |

Response (`ListChatResponseConfigurationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `chatResponseConfigurations` | list<[ChatResponseConfiguration](shapes-1.md#chatresponseconfiguration)> | body |  | A list of chat response configuration summaries, each containing key information about an available configuration in the specified application. |
| `nextToken` | string | body | length 1..800 | A pagination token that can be used in a subsequent request to retrieve additional chat response configurations if the results were truncated due to the `maxResults` parameter. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListConversations`

- Lists one or more Amazon Q Business conversations.
- HTTP: `GET /applications/{applicationId}/conversations`
- CLI: `aws qbusiness list-conversations`
- boto3: `list_conversations` (client `qbusiness`)
- IAM actions: `qbusiness:ListConversations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `conversations`
- Read-only

Request (`ListConversationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The identifier of the Amazon Q Business application. |
| `userId` | string | query `userId` | no | length 1..1024; pattern `^\P{C}*$` | The identifier of the user involved in the Amazon Q Business web experience conversation. |
| `nextToken` | string | query `nextToken` | no | length 1..800 | If the `maxResults` response was incomplete because there is more data to retrieve, Amazon Q Business returns a pagination token in the response. You can use this pagination token to retrieve the next set of Amazon Q Business conversations. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of Amazon Q Business conversations to return. |

Response (`ListConversationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..800 | If the response is truncated, Amazon Q Business returns this token, which you can use in a later request to list the next set of messages. |
| `conversations` | list<[Conversation](shapes-1.md#conversation)> | body |  | An array of summary information on the configuration of one or more Amazon Q Business web experiences. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`LicenseNotFoundException`](shapes-1.md#licensenotfoundexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListDataAccessors`

- Lists the data accessors for a Amazon Q Business application. This operation returns a paginated list of data accessor summaries, including the friendly name, unique identifier, ARN, associated IAM role, and creation/update timestamps for each data accessor.
- HTTP: `GET /applications/{applicationId}/dataaccessors`
- CLI: `aws qbusiness list-data-accessors`
- boto3: `list_data_accessors` (client `qbusiness`)
- IAM actions: `qbusiness:ListDataAccessors`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `dataAccessors`
- Read-only

Request (`ListDataAccessorsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `applicationId` | string | uri | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]{35}$` | The unique identifier of the Amazon Q Business application. |
| `nextToken` | string | query `nextToken` | no | length 1..1500 | The token for the next set of results. (You received this token from a previous call.) |
| `maxResults` | integer | query `maxResults` | no | range 1..10 | The maximum number of results to return in a single call. |

Response (`ListDataAccessorsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `dataAccessors` | list<[DataAccessor](shapes-1.md#dataaccessor)> | body |  | The list of data accessors. |
| `nextToken` | string | body | length 1..1500 | The token to use to retrieve the next set of results, if there are any. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/qbusiness/service/2023-11-27/qbusiness-2023-11-27.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: output members of the operation `GetWebExperience`: `authenticationConfiguration` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Property associated with legacy SAML IdP flow. Deprecated in favor of using AWS IAM Identity Center for user management.").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_qbusiness.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/qbusiness/2023-11-27/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- boto3: `Chat`: botocore 1.44.15 `botocore/handlers.py` (https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/handlers.py) deletes the client method `chat` when the client class is created (`remove_qbusiness_chat`, registered for `creating-client-class.qbusiness`; docstring "Operation requires h2 which is currently unsupported in Python"), so the operation is in `service-2.json` but the boto3 client has no such method.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/qbusiness/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
