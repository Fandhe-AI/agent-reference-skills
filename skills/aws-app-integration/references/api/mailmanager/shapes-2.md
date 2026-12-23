---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/mailmanager/service/2023-10-17/mailmanager-2023-10-17.json
---

# MailManager data types (mailmanager) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `mailmanager`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/mailmanager/service/2023-10-17/mailmanager-2023-10-17.json#L8831-L8841 (shape `RuleSetFilterKey`, lines 8831-8841 of the model file, verbatim):

```json
    "com.amazonaws.mailmanager#RuleSetFilterKey": {
      "type": "enum",
      "members": {
        "CONTAINS_ACTION_TYPE": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "CONTAINS_ACTION_TYPE"
          }
        }
      }
    },
```

## Options / Props

### AgentCoreHarnessReplyEngine

- Kind: structure
- The Amazon Bedrock AgentCore harness that generates the reply.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AgentHarnessArn` | string | yes | length 20..2048; pattern `^arn:aws[a-zA-Z-]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:harness/[a-zA-Z][a-zA-Z0-9_]{0,39}-[a-zA-Z0-9]{10}$` | The Amazon Resource Name (ARN) of the AgentCore harness that generates the reply. |
| `HarnessQualifier` | string | no | length 1..48; pattern `^[a-zA-Z][a-zA-Z0-9_]{0,47}$` | The name of the AgentCore harness endpoint. AgentCore uses `DEFAULT` when you omit this value. |

### AgentCoreRuntimeReplyEngine

- Kind: structure
- The Amazon Bedrock AgentCore Runtime that generates the reply.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AgentRuntimeArn` | string | yes | length 20..2048; pattern `^arn:aws[a-zA-Z-]*:bedrock-agentcore:[a-z0-9-]+:[0-9]{12}:runtime/[a-zA-Z0-9_-]+$` | The Amazon Resource Name (ARN) of the AgentCore Runtime that generates the reply. |
| `RuntimeQualifier` | string | no | length 1..100; pattern `^[a-zA-Z0-9_-]+$` | The name of the AgentCore Runtime endpoint. AgentCore uses `DEFAULT` when you omit this value. |

### ArchiveMessageThread

- Kind: structure
- Contains the archived messages that belong to one conversation in one archive, along with status information about completeness.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [ArchiveThreadStatus](shapes-2.md#archivethreadstatus) | yes |  | Specifies whether `Messages` holds every archived message of the conversation. Valid values:<br>- `COMPLETE` – `Messages` holds every archived message of the conversation.<br>- `TRUNCATED` – The conversation has more archived messages than `Messages` holds. |
| `Messages` | list<[ArchiveThreadMessage](shapes-2.md#archivethreadmessage)> | yes | length ..100 | The entries of the thread, ordered by `ReceivedTimestamp` and then by `ArchivedMessageId`. When `Status` is `TRUNCATED`, this list holds at most 100 consecutive entries around the requested message. |

### ArchiveThreadLinkState

- Kind: enum
- How a thread entry links to its parent. ParentArchivedMessageId is absent for ROOT, UNLINKED, and CONFLICT. This value lets a client tell a conversation root from an entry whose parent is not in this archive or matches more than one archived message, so it can show holes in the tree.

| Value | Description |
|---|---|
| `ROOT` | The entry has no parent. |
| `LINKED` | Exactly one entry of the thread is the parent. |
| `UNLINKED` | The entry has a parent, and no entry of the thread is that parent. |
| `CONFLICT` | The entry has a parent, and more than one entry of the thread matches it. |

### ArchiveThreadMessage

- Kind: structure
- Contains information about one archived message in a thread, including its identifier, timestamp, and link state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ArchivedMessageId` | string | yes |  | The archived message ID of the entry. You can use this ID with `GetArchiveMessage` and `GetArchiveMessageContent`. |
| `ParentArchivedMessageId` | string | no |  | The archived message ID of the parent entry. This member is present only when `LinkState` is `LINKED`. When the thread `Status` is `TRUNCATED`, the parent can be outside `Messages`. |
| `ReceivedTimestamp` | timestamp | yes |  | The time that orders the entry in the thread. |
| `LinkState` | [ArchiveThreadLinkState](shapes-2.md#archivethreadlinkstate) | yes |  | How the entry relates to its parent entry in the thread. This is a logical parent-child relationship, not a hyperlink. Valid values:<br>- `ROOT` – The entry has no parent.<br>- `LINKED` – Exactly one entry of the thread is the parent.<br>- `UNLINKED` – The entry has a parent, but no entry of the thread is that parent.<br>- `CONFLICT` – The entry has a parent, and more than one entry of the thread matches it. |

### ArchiveThreadStatus

- Kind: enum
- Whether a thread holds every archived message of the conversation.

| Value | Description |
|---|---|
| `COMPLETE` | Messages holds every archived message of the conversation. |
| `TRUNCATED` | The conversation has more archived messages than Messages holds. Messages holds the entries around the requested message, or the newest entries when the requested message has no entry. Maps from the internal PARTIAL value. |

### LambdaReplyEngine

- Kind: structure
- The Amazon Web Services Lambda function that generates the reply.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FunctionArn` | string | yes | length 20..2048; pattern `^[a-zA-Z0-9:_/+=,@.#-]+$` | The Amazon Resource Name (ARN) of the Lambda function to invoke. |

### ReplyAction

- Kind: structure
- The action to reply to the sender of the email. When executed, this action sends the email to the engine that you specify. The engine generates the reply, or tells the action not to send a reply. The action sends the reply with Amazon SES.<br>The action does not send a reply if the sender of the email is not authenticated, or if the email is an automatic message, such as a bulk or auto-submitted email.<br>A rule can have one Reply action. A rule set can have up to 10 Reply actions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActionFailurePolicy` | [ActionFailurePolicy](shapes-1.md#actionfailurepolicy) | no |  | A policy that states what to do in the case of failure. The action will fail if there are configuration errors. For example, the engine no longer exists. |
| `RoleArn` | string | yes | length 20..2048; pattern `^[a-zA-Z0-9:_/+=,@.#-]+$` | The Amazon Resource Name (ARN) of the IAM role to use to invoke the engine and to send the reply. |
| `Engine` | [ReplyEngine](shapes-2.md#replyengine) | yes |  | The engine that generates the reply. |
| `FromEmailAddress` | string | yes | length 1..998; pattern `^[^\r\n]*$`; sensitive | The email address that the reply is sent from. You can include a display name. For example, `Example Support <support@example.com>`. The value can have a maximum of 998 characters and cannot contain carriage returns or line feeds. |
| `RetryTimeMinutes` | integer | no | range 0..2160 | The maximum time in minutes that the email processing can be retried if the reply fails. The maximum value is 2160 minutes (36 hours). |
| `ConfigurationSetName` | string | no | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | The name of the Amazon SES configuration set to use when sending the reply. |

### ReplyEngine

- Kind: union
- The engine that generates the reply. You must specify exactly one member.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Lambda` | [LambdaReplyEngine](shapes-2.md#lambdareplyengine) | no |  | An Amazon Web Services Lambda function that generates the reply. |
| `AgentCoreRuntime` | [AgentCoreRuntimeReplyEngine](shapes-2.md#agentcoreruntimereplyengine) | no |  | An Amazon Bedrock AgentCore Runtime that generates the reply. |
| `AgentCoreHarness` | [AgentCoreHarnessReplyEngine](shapes-2.md#agentcoreharnessreplyengine) | no |  | An Amazon Bedrock AgentCore harness that generates the reply. |

### RuleSetFilterKey

- Kind: enum

| Value | Description |
|---|---|
| `CONTAINS_ACTION_TYPE` |  |

### TrustStoreResponseOption

- Kind: enum
- Specifies whether to include trust store contents in the GetIngressPoint response.

| Value | Description |
|---|---|
| `EXCLUDE` |  |
| `INCLUDE` |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The request validation has failed. For details, see the accompanying error message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Reason` | [ValidationExceptionReason](shapes-2.md#validationexceptionreason) | no |  | The reason that the validation failed. This field is present only when the failure has a specific reason. Valid values:<br>- `SECRET_NOT_FOUND` – The secret with the specified Amazon Resource Name (ARN) does not exist, or it is in a different Region.<br>- `CANNOT_ACCESS_SECRET` – The resource policy of the secret does not allow access to the secret.<br>- `CANNOT_DECRYPT_SECRET` – The KMS key of the secret cannot decrypt the secret.<br>- `SECRET_HAS_INCORRECT_FORMAT` – The content of the secret is in a format that Amazon SES does not understand. |

### ValidationExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `SECRET_NOT_FOUND` |  |
| `CANNOT_ACCESS_SECRET` |  |
| `CANNOT_DECRYPT_SECRET` |  |
| `SECRET_HAS_INCORRECT_FORMAT` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/mailmanager/service/2023-10-17/mailmanager-2023-10-17.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
