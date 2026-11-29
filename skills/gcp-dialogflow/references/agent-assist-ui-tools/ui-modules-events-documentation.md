---
source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/ui-modules-events-documentation
---

# UI Modules Custom Events

API reference for all custom events that Agent Assist UI modules dispatch. Each event has a payload type; the source defines one TypeScript declaration per payload type, and four of them are shown here.

## Signature / Usage

Payload interface for an event that carries only the conversation name:

```typescript
interface ActiveConversationSelectedPayload {
  conversationName: string;
}
```

Request details for `analyze-content-requested`:

```typescript
interface AnalyzeContentRequestDetails {
  type?: string;
  conversationId: string;
  participantRole:
    | "ROLE_UNSPECIFIED"
    | "HUMAN_AGENT"
    | "AUTOMATED_AGENT"
    | "END_USER";

  /**
   * @link
   * https://cloud.google.com/dialogflow/es/docs/reference/rest/v2beta1/projects.locations.conversations.participants/analyzeContent#request-body
   */
  request: AnalyzeContentRequest;
}
```

Payload for `dialogflow-api-error` (the `source` values identify the failing call):

```typescript
type DialogflowApiErrorPayload = {
  conversationName: string;
  source:
    | "TYPE_UNSPECIFIED"
    | "ARTICLE_SUGGESTION"
    | "FAQ"
    | "SMART_REPLY"
    | "DIALOGFLOW_ASSIST"
    | "SMART_COMPOSE"
    | "ISSUE_SMART_COMPOSE"
    | "SPELL_GRAMMAR_CORRECTION"
    | "CONVERSATION_SUMMARIZATION"
    | "KEY_MOMENT"
    | "ARTICLE_SEARCH"
    | "CONVERSATION_GUIDANCE"
    | "ARTICLE_SUGGESTION_VOICE"
    | "CONVERSATION_SUMMARIZATION_VOICE"
    | "KNOWLEDGE_SEARCH"
    | "KNOWLEDGE_ASSIST"
    | "ENTITY_EXTRACTION"
    | "ANALYZE_CONTENT"
    | "INITIALIZATION"
    | "AUTHORIZATION"
    | "LIST_MESSAGES"
    | "BATCH_CREATE_MESSAGES"
    | "GET_CONVERSATION_PROFILE"
    | "GET_CONVERSATION_MODEL"
    | "SEARCH_KNOWLEDGE"
    | "GENERATE_STATELESS_SUMMARY";
  data?: Dictionary;
  error: GoogleRpcStatus | null;
} | null;
```

Payload for `snackbar-notification-requested`:

```typescript
interface SnackbarNotificationPayload {
  message: string;
  actionMessage?: string | undefined;
  actionHandler?: () => void;
}
```

## Options / Props

### Events

| Event name | Payload | Description |
|---|---|---|
| `active-conversation-selected` | `ActiveConversationSelectedPayload` | Dispatched when a conversation is selected. |
| `smart-reply-selected` | `SmartReplySelection` | Dispatched when a Smart Reply chip is selected. |
| `smart-reply-follow-up-suggestions-received` | `SmartReplyFollowUpSuggestionsReceivedPayload` | Dispatched when Smart Reply follow-up suggestions have been received. |
| `conversation-details-received` | `ConversationDetailsReceivedPayload` | Dispatched when conversation details are received from the SDK (including agent and customer info). |
| `conversation-initialization-requested` | `ConversationInitializationRequestedPayload` | Dispatched when the Dialogflow conversation should be initialized. |
| `conversation-initialized` | `ConversationInitializedPayload` | Dispatched when the Dialogflow conversation has been initialized. |
| `conversation-started` | `ConversationStartedPayload` | Dispatched when the Dialogflow conversation has started. |
| `conversation-completed` | `ConversationCompletedPayload` | Dispatched downstream to notify UI components and subscribers that the Dialogflow conversation has successfully been completed on the backend. |
| `complete-conversation-requested` | `CompleteConversationRequestedPayload` | Dispatched by a connector or integration to request that the Dialogflow conversation is marked as complete. |
| `conversation-profile-requested` | `ConversationProfileRequestedPayload` | Dispatched when the Dialogflow conversation profile is being fetched. |
| `conversation-profile-received` | `ConversationProfileReceivedPayload` | Dispatched when the Dialogflow conversation profile has been received. |
| `conversation-model-requested` | `ConversationModelRequestedPayload` | Dispatched when the Dialogflow conversation model is being fetched. |
| `conversation-model-received` | `ConversationModelReceivedPayload` | Dispatched when the Dialogflow conversation model has been received. |
| `new-message-received` | `NewMessageReceivedPayload` | Dispatched when a new transcript message has been received. |
| `analyze-content-requested` | `AnalyzeContentRequestDetails` | Dispatched when an AnalyzeContent request should be made. |
| `analyze-content-response-received` | `AnalyzeContentResponseReceivedPayload` | Dispatched when a new AnalyzeContentResponse has been received. |
| `conversation-summarization-requested` | `ConversationSummarizationRequestedEventPayload` | Conversation summarization requested. |
| `stateless-conversation-summarization-requested` | `StatelessConversationSummarizationRequestedPayload` | Stateless conversation summarization requested. |
| `stateless-conversation-summarization-response-received` | `StatelessConversationSummarizationResponseReceivedPayload` | Stateless conversation summarization response received. |
| `conversation-summarization-received` | `ConversationSummarizationReceivedPayload` | Conversation summarization received. |
| `dialogflow-api-error` | `DialogflowApiErrorPayload` | Dialogflow API error encountered. |
| `dialogflow-api-authentication-error` | void | Dialogflow API authentication (401) error encountered. |
| `answer-record-requested` | `AnswerRecordRequestedPayload` | Answer record requested. |
| `answer-record-received` | `AnswerRecordReceivedPayload` | Answer record received. |
| `patch-answer-record-requested` | `PatchAnswerRecordRequestedPayload` | Patch answer record requested. |
| `patch-answer-record-received` | `PatchAnswerRecordReceivedPayload` | Patch answer record request received. |
| `article-search-requested` | `ArticleSearchRequestedPayload` | Article search requested. |
| `article-search-response-received` | `ArticleSearchResponseReceivedPayload` | Article search results received. |
| `dark-mode-toggled` | `DarkModeToggledPayload` | Dark mode toggled in Agent desktop. |
| `snackbar-notification-requested` | `SnackbarNotificationPayload` | Snackbar notification requested. |
| `live-person-connector-initialized` | void | LivePerson connector initialized. |
| `genesys-cloud-connector-initialized` | void | Genesys Cloud connector initialized. |
| `api-connector-initialized` | void | API connector initialized. |
| `event-based-connector-initialized` | void | Event-based connector initialized. |
| `live-person-connector-initialization-failed` | void | LivePerson connector initialization failed. |
| `genesys-cloud-connector-initialization-failed` | void | Genesys Cloud connector initialization failed. |
| `genesys-cloud-connector-access-token-received` | `GenesysCloudConnectorAccessTokenReceivedPayload` | Genesys Cloud connector access token received. |
| `api-connector-initialization-failed` | void | API connector initialization failed. |
| `event-based-connector-initialization-failed` | void | Event-based connector initialization failed. |
| `event-based-connection-established` | void | Dispatched when Websocket connection is established. |
| `list-messages-requested` | `ListMessagesRequestedPayload` | Request to list messages for a given conversation. |
| `list-messages-response-received` | `ListMessagesResponseReceivedPayload` | Dispatched when a list messages response is received. |
| `virtual-agent-assist-response-message-selected` | `VirtualAgentAssistResponseMessageSelectedPayload` | Dispatched when a Virtual Agent Assist response message is selected. This will be used to populate the agent input box with the selected message. |
| `human-agent-transfer-initiated` | `HumanAgentTransferInitiatedPayload` | Dispatched when a call is transferred from a virtual agent to a human agent. |
| `search-knowledge-requested` | `SearchKnowledgeRequestedPayload` | Search knowledge requested. |
| `search-knowledge-response-received` | `SearchKnowledgeResponseReceivedPayload` | Search knowledge response received. |
| `knowledge-assist-v2-answer-pasted` | string | A Knowledge Assist v2 answer to be pasted into the chat. |
| `batch-create-messages-requested` | `BatchCreateMessagesRequestedPayload` | Batch create messages in a conversation. This will add the messages to the conversation without generating Agent Assist suggestions for the messages. |
| `batch-create-messages-response-received` | `BatchCreateMessagesResponseReceivedPayload` | Batch create messages response received. |

## Notes

- The `DialogflowApiErrorPayload.source` enum is kept exactly as the source writes it.
- The other payload declarations (for example `AnalyzeContentResponseReceivedPayload`, `ConversationDetailsReceivedPayload`, `SearchKnowledgeResponseReceivedPayload`) are not reproduced; see the source's Event payloads section. Dialogflow types in them (`AnalyzeContentRequest`, `Message`, `SearchKnowledgeRequest`) refer to the Dialogflow REST resources; the `AnalyzeContentRequestDetails` comment links the `v2beta1` `analyzeContent` request body.
- The source fences these TypeScript declarations as `javascript`; they are tagged `typescript` here.
- Deprecated: "| Feature | No new conversation profiles date | Deprecated date | Shutdown date |", "| Article suggestion | August 21, 2025 | April 1, 2026 | April 1, 2026 |" and "| FAQ assist | August 21, 2025 | April 1, 2026 | April 1, 2026 |" Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/deprecations (retrieved 2026-11-28)
- Deprecated: "Smart compose is no longer in use and will be permanently removed in October 2025. Refer to Generative smart reply for an alternative." Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/release-notes (retrieved 2026-11-28)
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/ui-modules-events-documentation (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [ui-modules.md](./ui-modules.md)
- [ui-modules-container-v2.md](./ui-modules-container-v2.md)
