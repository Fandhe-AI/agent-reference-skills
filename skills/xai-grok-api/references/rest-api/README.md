# rest-api

| Name | Description | Path |
| --- | --- | --- |
| REST API reference overview | Overview of the REST API; the Grok API is OpenAI-compatible and the reference is generated from the OpenAPI specification. | [overview.md](./overview.md) |
| Files REST API overview | Upload, manage and retrieve files for Grok models, attached to chat messages or added to collections. | [files-overview.md](./files-overview.md) |
| Collections REST API overview | Manage Collections `documents` and `collections` programmatically. | [collections-overview.md](./collections-overview.md) |
| Management REST API overview | Operations on your team via the Management API; base URL `https://management-api.x.ai`. | [management-overview.md](./management-overview.md) |
| Using Management API | Manage API keys, ACLs, usage and audit logs programmatically with a management key. | [management-api-guide.md](./management-api-guide.md) |
| POST /v1/responses | Generate a response from text or image prompts; stored responses are kept for 30 days. | [responses-create.md](./responses-create.md) |
| GET /v1/responses/{response_id} | Retrieve a previously generated response. | [responses-get.md](./responses-get.md) |
| DELETE /v1/responses/{response_id} | Delete a previously generated response. | [responses-delete.md](./responses-delete.md) |
| POST /v1/responses/compact | Compact a full Responses API input window into a shorter canonical window. | [responses-compact.md](./responses-compact.md) |
| POST /v1/chat/completions | Create a chat response from text or image chat prompts, for chat and image understanding models. | [chat-completions-create.md](./chat-completions-create.md) |
| GET /v1/chat/deferred-completion/{request_id} | Fetch the result of a deferred completion: `200` when complete, `202` while pending. | [chat-completions-deferred-get.md](./chat-completions-deferred-get.md) |
| POST /v1/images/generations | Generate an image from a prompt with an image generation model. | [images-generations-create.md](./images-generations-create.md) |
| POST /v1/images/edits | Edit an image based on a prompt with an image generation model. | [images-edits-create.md](./images-edits-create.md) |
| GET /v1/images/{request_id} | Poll a deferred image generation: `202` while pending, `200` with data or error when done. | [images-deferred-get.md](./images-deferred-get.md) |
| POST /v1/videos/generations | Generate a video from a text prompt and optionally an image; asynchronous, returns a `request_id`. | [videos-generations-create.md](./videos-generations-create.md) |
| POST /v1/videos/edits | Edit a video based on a prompt; asynchronous, returns a `request_id` for polling. | [videos-edits-create.md](./videos-edits-create.md) |
| POST /v1/videos/extensions | Extend a video with generated continuation content; asynchronous, returns a `request_id`. | [videos-extensions-create.md](./videos-extensions-create.md) |
| GET /v1/videos/{request_id} | Get the result of a deferred video generation request. | [videos-get.md](./videos-get.md) |
| POST /v1/batches | Create a new batch for processing requests. | [batches-create.md](./batches-create.md) |
| GET /v1/batches | List all batches for the current team. | [batches-list.md](./batches-list.md) |
| GET /v1/batches/{batch_id} | Get information about a specific batch. | [batches-get.md](./batches-get.md) |
| POST /v1/batches/{batch_id}:cancel | Cancel processing of all requests in a batch. | [batches-cancel.md](./batches-cancel.md) |
| GET /v1/batches/{batch_id}/requests | List metadata for all requests in a batch. | [batches-requests-list.md](./batches-requests-list.md) |
| POST /v1/batches/{batch_id}/requests | Add multiple requests to an existing batch. | [batches-requests-add.md](./batches-requests-add.md) |
| GET /v1/batches/{batch_id}/results | List the processing results for a batch. | [batches-results-get.md](./batches-results-get.md) |
| GET /v1/models | List all models available to the API key, with names (IDs), creation times and pricing. | [models-list.md](./models-list.md) |
| GET /v1/models/{model_id} | Get information about a model, including pricing. | [models-get.md](./models-get.md) |
| GET /v1/language-models | List chat and image understanding models with full information, modalities, fingerprints and aliases. | [language-models-list.md](./language-models-list.md) |
| GET /v1/language-models/{model_id} | Get full information about a chat or image understanding model. | [language-models-get.md](./language-models-get.md) |
| GET /v1/image-generation-models | List image generation models with full information, modalities, fingerprints and aliases. | [image-generation-models-list.md](./image-generation-models-list.md) |
| GET /v1/image-generation-models/{model_id} | Get full information about an image generation model. | [image-generation-models-get.md](./image-generation-models-get.md) |
| GET /v1/video-generation-models | List video generation models with full information. | [video-generation-models-list.md](./video-generation-models-list.md) |
| GET /v1/video-generation-models/{model_id} | Get full information about a video generation model. | [video-generation-models-get.md](./video-generation-models-get.md) |
| GET /v1/api-key | Get information about an API key: name, status, permissions, and who created or modified it. | [api-key-get.md](./api-key-get.md) |
| POST /v1/tokenize-text | Tokenize text with the specified model. | [tokenize-text.md](./tokenize-text.md) |
| POST /v1/completions | (Legacy) Create a text completion for a prompt; replaced by `/v1/chat/completions`. Not supported by reasoning models. | [completions-legacy-create.md](./completions-legacy-create.md) |
| POST /v1/messages | Create a messages response compatible with the Anthropic API. | [messages-anthropic-create.md](./messages-anthropic-create.md) |
| POST /v1/complete | (Legacy) Create a text completion compatible with the Anthropic API. Not supported by reasoning models. | [complete-anthropic-create.md](./complete-anthropic-create.md) |
| POST /v1/realtime/client_secrets | Create an ephemeral client secret for browser-side Realtime API connections. | [realtime-client-secrets-create.md](./realtime-client-secrets-create.md) |
| POST /v2/phone-numbers | Create a phone number for API-controlled SIP calls. | [phone-numbers-create.md](./phone-numbers-create.md) |
| GET /v2/phone-numbers | List phone numbers for the authenticated team. | [phone-numbers-list.md](./phone-numbers-list.md) |
| DELETE /v2/phone-numbers/{phone_number_id} | Remove a Direct SIP or Twilio-imported phone number. | [phone-numbers-delete.md](./phone-numbers-delete.md) |
| Realtime (WebSocket) | Real-time voice conversations over a WebSocket upgraded from an HTTP GET; for SIP calls, connect with a `call_id`. | [realtime-websocket.md](./realtime-websocket.md) |
| POST /v1/realtime/calls/{call_id}/refer | Transfer an active SIP call to a PSTN or SIP destination. | [realtime-calls-refer.md](./realtime-calls-refer.md) |
| POST /v1/realtime/calls/{call_id}/hangup | End an active SIP call. | [realtime-calls-hangup.md](./realtime-calls-hangup.md) |
| POST /v1/tts | Convert text into speech audio. | [tts-create.md](./tts-create.md) |
| Text to speech - Streaming (WebSocket) | Bidirectional streaming TTS over WebSocket: send text incrementally and receive audio chunks in real time. | [tts-streaming-websocket.md](./tts-streaming-websocket.md) |
| GET /v1/tts/voices | List all available TTS voices. | [tts-voices-list.md](./tts-voices-list.md) |
| GET /v1/tts/voices/{voice_id} | Get details for a specific voice. | [tts-voices-get.md](./tts-voices-get.md) |
| POST /v1/stt | Transcribe an audio file to text. | [stt-create.md](./stt-create.md) |
| Speech to text - Streaming (WebSocket) | Real-time speech-to-text over WebSocket: stream raw audio frames and receive JSON transcript events; default `grok-voice-transcribe-2.0`. | [stt-streaming-websocket.md](./stt-streaming-websocket.md) |
| POST /v1/custom-voices | Create a custom voice from a reference audio clip. | [custom-voices-create.md](./custom-voices-create.md) |
| GET /v1/custom-voices | List custom voices owned by your team. | [custom-voices-list.md](./custom-voices-list.md) |
| GET /v1/custom-voices/{voice_id} | Get a single custom voice. | [custom-voices-get.md](./custom-voices-get.md) |
| PATCH /v1/custom-voices/{voice_id} | Update custom voice metadata. | [custom-voices-update.md](./custom-voices-update.md) |
| DELETE /v1/custom-voices/{voice_id} | Delete a custom voice. | [custom-voices-delete.md](./custom-voices-delete.md) |
| GET /v1/custom-voices/{voice_id}/audio | Download the reference audio for a custom voice. | [custom-voices-audio-get.md](./custom-voices-audio-get.md) |
| POST /v1/files | Upload a file (50 MB maximum) and return its metadata; kept until deleted or until `expires_after` elapses. | [files-upload.md](./files-upload.md) |
| POST /v1/files:initialize | Initialize a chunked file upload. | [files-initialize.md](./files-initialize.md) |
| POST /v1/files:uploadChunks | Upload chunks of a file during a chunked upload. | [files-upload-chunks.md](./files-upload-chunks.md) |
| GET /v1/files | List files owned by the team, paginated with `pagination_token`. | [files-list.md](./files-list.md) |
| GET /v1/files/{file_id} | Retrieve metadata for a single file by ID; returns 404 if deleted or expired. | [files-get.md](./files-get.md) |
| PUT /v1/files/{file_id} | Update a file's metadata or content. | [files-update.md](./files-update.md) |
| DELETE /v1/files/{file_id} | Delete a file by ID; it can no longer be referenced in chat attachments. | [files-delete.md](./files-delete.md) |
| GET /v1/files/{file_id}/content | Download the contents of a file as raw bytes (`application/octet-stream`). | [files-content-get.md](./files-content-get.md) |
| POST /v1/collections | Create a collection. | [collections-create.md](./collections-create.md) |
| GET /v1/collections | List all collections a team has. | [collections-list.md](./collections-list.md) |
| GET /v1/collections/{collection_id} | Get a collection's metadata. | [collections-get.md](./collections-get.md) |
| PUT /v1/collections/{collection_id} | Update a collection's config. | [collections-update.md](./collections-update.md) |
| DELETE /v1/collections/{collection_id} | Delete a specific collection. | [collections-delete.md](./collections-delete.md) |
| POST /v1/collections/{collection_id}/documents/{file_id} | Add an existing document to a collection. | [collections-documents-add.md](./collections-documents-add.md) |
| GET /v1/collections/{collection_id}/documents | List documents in a collection. | [collections-documents-list.md](./collections-documents-list.md) |
| GET /v1/collections/{collection_id}/documents/{file_id} | Retrieve document metadata in a collection. | [collections-documents-get.md](./collections-documents-get.md) |
| PATCH /v1/collections/{collection_id}/documents/{file_id} | Regenerate indices for the given document. | [collections-documents-regenerate.md](./collections-documents-regenerate.md) |
| DELETE /v1/collections/{collection_id}/documents/{file_id} | Remove a document from a collection. | [collections-documents-remove.md](./collections-documents-remove.md) |
| GET /v1/collections/{collection_id}/documents:batchGet | Get document metadata in a batch request. | [collections-documents-batch-get.md](./collections-documents-batch-get.md) |
| POST /v1/documents/search | Search for content related to a query within the given collections. | [collections-search.md](./collections-search.md) |
| POST /auth/teams/{teamId}/api-keys | Create an API key bound to a team and associated with its creator; used as an HTTP Bearer token. | [auth-api-keys-create.md](./auth-api-keys-create.md) |
| GET /auth/teams/{teamId}/api-keys | List API keys in a team: all keys for admins, the caller's own keys for members. | [auth-api-keys-list.md](./auth-api-keys-list.md) |
| PUT /auth/api-keys/{api_key_id} | Selectively update a subset of fields on an API key. | [auth-api-keys-update.md](./auth-api-keys-update.md) |
| POST /auth/api-keys/{apiKeyId}/rotate | Rotate an API key's secret, permanently invalidating the old one. | [auth-api-keys-rotate.md](./auth-api-keys-rotate.md) |
| DELETE /auth/api-keys/{apiKeyId} | Permanently and irrevocably delete an API key. | [auth-api-keys-delete.md](./auth-api-keys-delete.md) |
| GET /auth/api-keys/{apiKeyId}/propagation | Check whether an API key has been propagated. | [auth-api-keys-propagation.md](./auth-api-keys-propagation.md) |
| GET /auth/teams/{teamId}/models | List all models accessible by a team. | [auth-models-list.md](./auth-models-list.md) |
| GET /auth/teams/{teamId}/endpoints | List the endpoint ACLs that can be used on API keys. | [auth-endpoints-acl-list.md](./auth-endpoints-acl-list.md) |
| GET /auth/management-keys/validation | API endpoint for GET requests to `/auth/management-keys/validation`. | [auth-management-keys-validate.md](./auth-management-keys-validate.md) |
| GET /v1/billing/teams/{team_id}/billing-info | Get billing information of the team. | [billing-info-get.md](./billing-info-get.md) |
| POST /v1/billing/teams/{team_id}/billing-info | Set billing information of a team. | [billing-info-set.md](./billing-info-set.md) |
| GET /v1/billing/teams/{team_id}/invoices | List invoices that belong to a team. | [billing-invoices-list.md](./billing-invoices-list.md) |
| GET /v1/billing/teams/{team_id}/payment-method | List payment methods of a team; add or delete them on the Grok console. | [billing-payment-methods-list.md](./billing-payment-methods-list.md) |
| POST /v1/billing/teams/{team_id}/payment-method/default | Set the default payment method to an existing one on file. | [billing-payment-method-default-set.md](./billing-payment-method-default-set.md) |
| GET /v1/billing/teams/{team_id}/postpaid/invoice/preview | Preview the amount to pay for postpaid usage in the current billing period. | [billing-postpaid-invoice-preview.md](./billing-postpaid-invoice-preview.md) |
| GET /v1/billing/teams/{team_id}/postpaid/spending-limits | Get the postpaid monthly spending limits. | [billing-spending-limits-get.md](./billing-spending-limits-get.md) |
| POST /v1/billing/teams/{team_id}/postpaid/spending-limits | Set the postpaid monthly spending limit; setting it to 0 restricts usage to prepaid credits. | [billing-spending-limits-set.md](./billing-spending-limits-set.md) |
| GET /v1/billing/teams/{team_id}/prepaid/balance | List the prepaid credit balance and balance changes of a team. | [billing-prepaid-balance-list.md](./billing-prepaid-balance-list.md) |
| POST /v1/billing/teams/{team_id}/prepaid/top-up | Top up prepaid credit using the default payment method. | [billing-prepaid-top-up.md](./billing-prepaid-top-up.md) |
| POST /v1/billing/teams/{team_id}/usage | Get historical usage (spend, tokens, unit counts) over a time period, bucketed by time and grouped by fields. | [billing-usage.md](./billing-usage.md) |
| GET /audit/teams/{teamId}/events | List audit events of a team. | [audit-events-list.md](./audit-events-list.md) |
| GET /audit/teams/{filter.teamId}/model-events | List model audit events. | [audit-model-events-list.md](./audit-model-events-list.md) |
