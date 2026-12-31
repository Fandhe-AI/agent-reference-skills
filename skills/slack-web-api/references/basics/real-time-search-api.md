---
source: https://docs.slack.dev/apis/web-api/real-time-search-api
---

# Real-time Search API

Search messages, files, channels and users on behalf of a user without copying Slack data (formerly the Data Access API).

## Signature / Usage

`assistant.search.context` arguments:

```json
{
  "query": "What are the latest updates on project alpha OR project beta OR project gamma?",
  "content_types": ["messages", "files"],
  "channel_types": ["public_channel", "private_channel"],
  "sort": "timestamp",
  "sort_dir": "desc",
  "limit": 20
}
```

## Options / Props

| Method | Purpose |
| --- | --- |
| [`assistant.search.context`](https://docs.slack.dev/reference/methods/assistant.search.context) | Run a search |
| [`assistant.search.info`](https://docs.slack.dev/reference/methods/assistant.search.info) | Search capabilities of a team, including semantic search |

| Scope | Grants | Token types |
| --- | --- | --- |
| `search:read.public` (required) | Public channel messages | Bot, User |
| `search:read.private` | Private channel messages | User |
| `search:read.mpim` | Group DMs | User |
| `search:read.im` | DMs | User |
| `search:read.files` | Files (combine with channel-type scopes) | Bot, User |
| `search:read.users` | Users | Bot, User |

| Related scope | Use |
| --- | --- |
| `files:read` | Download file content |
| `im:history`, `chat:write` | Useful for AI-enabled apps |
| `channels:history`, `groups:history`, `im:history`, `mpim:history` | Fetch context with `conversations.history` / `conversations.replies` |

| Mode | When | Behaviour |
| --- | --- | --- |
| Semantic | Pro, Business+ or Enterprise+ with AI search on, question-style query (starts with a question word or ends with `?`), `sort` = `score` (default) | Topical matches; can be slower |
| Keyword | All other cases, including `sort: "timestamp"` | Keywords must appear; stemming yes, synonyms no |

## Notes

- Only Marketplace and internal apps can use it; unlisted apps cannot. Workspace guests cannot.
- Calls with a bot token need an `action_token`, taken from a `message.im`, `message.mpim`, `message.groups`, `message.channels` (when mentioned) or `app_mention` event. User tokens do not need it. Use outside the Slack client, or for private data, needs a user token (`xoxp-`) from OAuth.
- Users can consent to private, IM and MPIM search only for scopes the app was installed with.
- Called from a public channel: public channel results only. From a private channel or MPDM: that conversation plus public channels of the same workspace. From a Slack Connect channel: only that channel.
- Changing `sort` to `timestamp` changes which messages match, not just their order.
- Keyword mode drops weak matches, non-text files, and Google Drive links when the Drive app is missing. Strip formatting from the query.
- `OR` works in both modes. With semantic search, natural language can express user, channel, date, file type and keyword filters, but explicit [search filters](https://docs.slack.dev/reference/methods/assistant.search.context#search-filters) are more reliable.
- Pass `content_types: ["users", "channels"]` to discover people or channels; confirm with the user before messaging them.
- Rate limiting is special; see the [method page](https://docs.slack.dev/reference/methods/assistant.search.context#rate-limiting).
- Do not store or copy retrieved data, train models on it, scrape unrelated to user queries, show it to people without access, share one authorization between users, or act for a user without consent.
- Do not use legacy `search:read`, `search.messages` or `search.all`. If requesting user `*:history` scopes for context calls, do not subscribe to user-level message events.
- Guidelines also ask for an in-Slack experience, cited sources, helpful errors, and a long description stating the search types (plus the plan requirement for semantic search).
- Do not install `search:read.*` apps into workspaces whose data must stay inaccessible; separate apps are an option for secure workspaces.
- With `search:read.public`, the source first says the searching user must be a member of the workspace(s) where the app is installed, then that only workspace membership (not channel membership) is needed for public channels to appear.
- DM and MPDM access needs admin and user permission, but for one workspace only, since these conversations are not tied to a particular workspace.
- The API also returns results from Slack Connect channels.

## Related

- [Pagination](./pagination.md)
- [Events API](./events-api.md)
- [AI in Slack apps](https://docs.slack.dev/ai)
