---
source: https://docs.grok.com/developers/rest-api-reference/management/audit
---

# GET /audit/teams/{filter.teamId}/model-events

List model audit events (API endpoint for GET requests to /audit/teams/\{filter.teamId}/model-events).

## Signature / Usage

```
GET /audit/teams/{filter.teamId}/model-events
```

Response example:

```json
{
  "events": [
    {
      "eventId": "0b9c6f0e-5d6a-4c47-9a39-2f0e6f3c1a7e",
      "requestId": "5f2d8c1a-3b4e-4f6a-8d7c-9e0a1b2c3d4e",
      "apiKeyId": "8a1e2b3c-4d5f-4a6b-9c7d-0e1f2a3b4c5d",
      "timestamp": "2026-01-15T10:30:00Z",
      "rpcName": "Chat.GetCompletion",
      "rpcStatusCode": "Ok",
      "modelName": "grok-4",
      "inferredIp": "203.0.113.7",
      "responseCount": "1",
      "requestSizeBytes": "2048",
      "elapsedSec": 3.42,
      "promptTokens": "512",
      "completionTokens": "256",
      "totalTokens": "768",
      "teamName": "Example Team",
      "reasoningEffort": "default",
      "responseFormat": "default"
    }
  ],
  "nextCursor": "MTc2ODQ3MzAwMDAwMDAwMCw1ZjJkOGMxYS0zYjRlLTRmNmEtOGQ3Yy05ZTBhMWIyYzNkNGU=",
  "totalCount": "1"
}
```

## Options / Props

### Path Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `filter.teamId` | string | required | — |

### Query Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `filter.apiKeyIds` | array\<string> | — | — |
| `filter.timeFrom` | string | required | — |
| `filter.timeTo` | string | required | — |
| `filter.requestIds` | array\<string> | — | — |
| `pageSize` | integer | — | — |
| `cursor` | string | — | — |
| `orderBy` | "TIME\_ASCENDING" \| "TIME\_DESCENDING" | — | — |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `events` | array\<object> | — | — |
| `events[].eventId` | string | — | — |
| `events[].requestId` | string | — | — |
| `events[].apiKeyId` | string | — | — |
| `events[].timestamp` | string | — | — |
| `events[].rpcName` | string | — | — |
| `events[].rpcStatusCode` | string | — | — |
| `events[].rpcErrorMessage` | string | — | — |
| `events[].modelName` | string | — | — |
| `events[].inferredIp` | string | — | — |
| `events[].responseCount` | string | — | — |
| `events[].requestSizeBytes` | string | — | — |
| `events[].elapsedSec` | number | — | — |
| `events[].timeToFirstResponseSec` | number | — | — |
| `events[].meanInterResponseLatencySec` | number | — | — |
| `events[].timeToFirstTokenSec` | number | — | — |
| `events[].meanInterTokenLatencySec` | number | — | — |
| `events[].promptTokens` | string | — | — |
| `events[].cachedPromptTokens` | string | — | — |
| `events[].completionTokens` | string | — | — |
| `events[].totalTokens` | string | — | — |
| `events[].requestRateLimit` | string | — | — |
| `events[].requestRateRemaining` | string | — | — |
| `events[].tokenRateLimit` | string | — | — |
| `events[].tokenRateRemaining` | string | — | — |
| `events[].teamName` | string | — | — |
| `events[].reasoningEffort` | string | — | — |
| `events[].referrer` | string | — | — |
| `events[].responseFormat` | string | — | — |
| `events[].userId` | string | — | — |
| `events[].timeToResponseHeaders` | number | — | — |
| `nextCursor` | string | — | — |
| `totalCount` | string | — | — |

## Notes

- Uses `https://management-api.x.ai` with a Management API key.
- The official page provides no curl example for this endpoint and no field descriptions.
- This is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/management/audit (retrieved 2026-12-07)

## Related

- [audit-events-list.md](./audit-events-list.md)
