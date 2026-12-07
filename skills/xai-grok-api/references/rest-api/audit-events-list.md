---
source: https://docs.grok.com/developers/rest-api-reference/management/audit
---

# GET /audit/teams/{teamId}/events

List audit events of a team (API endpoint for GET requests to /audit/teams/{teamId}/events).

## Signature / Usage

```
GET /audit/teams/{teamId}/events
```

Example request (from the Using Management API guide, https://docs.grok.com/developers/management-api-guide):

```bash
curl "https://management-api.x.ai/audit/teams/{teamId}/events?pageSize=10" \
    -H "Authorization: Bearer <Your Management API Key>"
```

Response example:

```json
{
  "events": [
    {
      "eventTime": "2025-01-15T10:30:00Z",
      "eventId": "550e8400-e29b-41d4-a716-446655440000",
      "description": "API key 'Production Key' was created",
      "user": {
        "userId": "user-123",
        "email": "admin@example.com",
        "givenName": "John",
        "familyName": "Doe"
      }
    }
  ],
  "nextPageToken": "550e8400-e29b-41d4-a716-446655440000"
}
```

## Options / Props

### Path Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `teamId` | string | required | The team id to get events for. |

### Query Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `pageSize` | integer | — | The number of events to list per page. |
| `pageToken` | string | — | When querying the next page, the offset token. |
| `eventFilter.userId` | string | — | Filter events to this user only. |
| `eventFilter.query` | string | — | A general search term that is used for full-text description search. |
| `eventFilter.eventId` | string | — | Search for a specific event by id. |
| `eventTimeFrom` | string | — | Filter events from and/or to certain time (optional). |
| `eventTimeTo` | string | — | — |
| `orderBy` | "TIME_ASCENDING" \| "TIME_DESCENDING" | — | — |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `events` | array\<object> | — | Requested events. Ordered by event_time. |
| `events[].eventTime` | string | — | — |
| `events[].eventId` | string | — | Identifier to reference this log. Not bound to anything else in the system. |
| `events[].description` | string | — | Free form description of the event in English. |
| `events[].user` | object | — | — |
| `events[].user.userId` | string | — | User ID. |
| `events[].user.email` | string | — | User's email. May not always populated. |
| `events[].user.profileImage` | string | — | The key of the profile image under which it can be fetched from our assets server. |
| `events[].user.givenName` | string | — | User's given name. |
| `events[].user.familyName` | string | — | User's family name. |
| `events[].user.profileImageUrl` | string | — | The full URL path to the user's profile image. |
| `nextPageToken` | string | — | If there are more events, the token to be used to retrieve the next page of the search results. |

## Notes

- Audit events track changes to team settings, API keys, team membership, and other administrative actions ([management-api-guide.md](https://docs.grok.com/developers/management-api-guide)).
- Uses `https://management-api.x.ai` with a Management API key.
- This is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/management/audit (retrieved 2026-12-07)
- See also: management-api-guide.md (https://docs.grok.com/developers/management-api-guide)

## Related

- [audit-model-events-list.md](./audit-model-events-list.md)
