# rest-api

| Name | Description | Path |
| --- | --- | --- |
| POST /v1/chat/completions | Create a chat response from text or image chat prompts, for chat and image understanding models. | [chat-completions-create.md](./chat-completions-create.md) |
| GET /v1/chat/deferred-completion/{request_id} | Fetch the result of a deferred completion: `200` when complete, `202` while pending. | [chat-completions-deferred-get.md](./chat-completions-deferred-get.md) |
| POST /v1/batches | Create a new batch for processing requests. | [batches-create.md](./batches-create.md) |
| GET /v1/batches | List all batches for the current team. | [batches-list.md](./batches-list.md) |
| GET /v1/batches/{batch_id} | Get information about a specific batch. | [batches-get.md](./batches-get.md) |
| POST /v1/batches/{batch_id}:cancel | Cancel processing of all requests in a batch. | [batches-cancel.md](./batches-cancel.md) |
| GET /v1/batches/{batch_id}/requests | List metadata for all requests in a batch. | [batches-requests-list.md](./batches-requests-list.md) |
| POST /v1/batches/{batch_id}/requests | Add multiple requests to an existing batch. | [batches-requests-add.md](./batches-requests-add.md) |
| GET /v1/batches/{batch_id}/results | List the processing results for a batch. | [batches-results-get.md](./batches-results-get.md) |
| GET /v1/api-key | Get information about an API key: name, status, permissions, and who created or modified it. | [api-key-get.md](./api-key-get.md) |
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
