---
source: https://docs.grok.com/developers/tools/x-search
---

# X Search

The X Search tool lets Grok run keyword search, semantic search, user search and thread fetch on X (formerly Twitter).

## Signature / Usage

```python
import os
from openai import OpenAI

api_key = os.getenv("XAI_API_KEY")
client = OpenAI(
    api_key=api_key,
    base_url="https://api.x.ai/v1",
)

response = client.responses.create(
    model="grok-4.7",
    input=[
        {
            "role": "user",
            "content": "What are people saying about SpaceXSI on X?",
        },
    ],
    tools=[
        {
            "type": "x_search",
        },
    ],
)

print(response)
```

Handles and date range:

```python
response = client.responses.create(
    model="grok-4.7",
    input=[{"role": "user", "content": "How did people react to the Starship launch?"}],
    tools=[
        {
            "type": "x_search",
            "from_date": "2026-09-28",
            "to_date": "2026-10-01",
        },
    ],
)
```

## Options / Props

| Parameter | Type | Description |
| --- | --- | --- |
| `allowed_x_handles` | array of strings | Only consider posts from these handles, written without the `@` (max 20) |
| `excluded_x_handles` | array of strings | Ignore posts from these handles, written without the `@` (max 20) |
| `from_date` | string | Start of the date range (`YYYY-MM-DD`) |
| `to_date` | string | End of the date range (`YYYY-MM-DD`) |
| `enable_image_understanding` | boolean | Let the model look at images in the posts it finds. Defaults to `false`. |
| `enable_video_understanding` | boolean | Let the model watch videos in the posts it finds. Defaults to `false`. |

### SDK support

| SDK/API | Tool Name |
| --- | --- |
| Responses API | `x_search` |
| Vercel AI SDK | `xai.tools.xSearch()` |

### Functions the model calls

| Function | What the model uses it for | Billed as |
| --- | --- | --- |
| `x_keyword_search` | Keyword search with X's advanced search operators, sorted by `Top` or `Latest` | Posts fetched |
| `x_semantic_search` | Search by meaning rather than exact words | Posts fetched |
| `x_user_search` | Find users by name or description | Profiles fetched |
| `x_thread_fetch` | Fetch one post with its parent posts and replies | Posts fetched |

### Usage counts (`usage.server_side_tool_usage_details`)

| Field | Counts |
| --- | --- |
| `x_posts_fetched` | Posts returned by `x_keyword_search`, `x_semantic_search`, and `x_thread_fetch`, including parent and quoted posts and every post of a fetched thread |
| `x_users_fetched` | User profiles returned by `x_user_search` |

## Notes

- X Search is billed at $5 per 1k posts fetched and $10 per 1k user profiles fetched, in addition to token costs (pricing in effect as of September 21, 2026).
- `allowed_x_handles` cannot be set together with `excluded_x_handles` in the same request.
- Date range: limits data to posts from 00:00 UTC on `from_date` up to, but not including, `to_date`. To search a single day, set `to_date` to the day after it. Dates in any format other than `YYYY-MM-DD`, including full date-times, are not applied.
- `enable_video_understanding` is only available for X Search (not Web Search).
- Each call appears in the response output as a `custom_tool_call` item named after the function. Handle and date parameters apply to every keyword and semantic search; thread fetches do not use them.
- With image or video understanding on, the model can view images and videos in found posts, billed as image tokens.
- Both counts accumulate over every X Search call in the request and are not de-duplicated. When streaming, the `usage` on the terminal event (`response.completed`, or `response.incomplete` when truncated) is the total for the request.
- To keep costs down: narrow handles and dates, ask for fewer search rounds with `max_turns`, and check the fetch counts in the response.
- Source: https://docs.grok.com/developers/tools/x-search (retrieved 2026-12-07)

## Related

- [Tool usage details](./tool-usage-details.md)
- [Web search](./web-search.md)
- [Citations](./citations.md)
