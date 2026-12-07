---
source: https://docs.grok.com/developers/tools/web-search
---

# Web Search

The Web Search tool lets Grok search the web in real time and browse web pages to answer queries with up-to-date content.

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
            "content": "What is SpaceXSI?",
        },
    ],
    tools=[
        {
            "type": "web_search",
        },
    ],
)

print(response)
```

Filtering domains:

```python
response = client.responses.create(
    model="grok-4.7",
    input=[{"role": "user", "content": "What is SpaceXSI?"}],
    tools=[
        {
            "type": "web_search",
            "filters": {"allowed_domains": ["grokipedia.com"]},
        },
    ],
)
```

xAI SDK with user location:

```python
import os

from xai_sdk import Client
from xai_sdk.chat import user
from xai_sdk.tools import web_search

client = Client(api_key=os.getenv("XAI_API_KEY"))
chat = client.chat.create(
    model="grok-4.7",
    tools=[
        web_search(
            user_location_country="US",
            user_location_city="Austin",
            user_location_region="Texas",
            user_location_timezone="America/Chicago",
        ),
    ],
)

chat.append(user("What is the weather like today?"))
response = chat.sample()
print(response.content)
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `allowed_domains` | — | Only search within specific domains (max 5) |
| `excluded_domains` | — | Exclude specific domains from search (max 5) |
| `enable_image_understanding` | — | Enable analysis of images found during browsing |
| `enable_image_search` | — | Enable image search results that can be embedded in responses |
| `user_location` | — | The user's approximate location, used to localize search results |

### SDK support

| SDK/API | Tool Name |
| --- | --- |
| xAI SDK | `web_search` |
| OpenAI Responses API | `web_search` |
| Vercel AI SDK | `xai.tools.webSearch()` |

### `user_location` fields

| Field | xAI SDK parameter | Description |
| --- | --- | --- |
| `country` | `user_location_country` | Two-letter ISO 3166-1 alpha-2 country code, such as `US` |
| `city` | `user_location_city` | City name |
| `region` | `user_location_region` | Region or state name |
| `timezone` | `user_location_timezone` | IANA time zone, such as `America/Chicago` |

## Notes

- In the Responses API, domain filters go under `"filters"` (`{"allowed_domains": [...]}` or `{"excluded_domains": [...]}`); in the xAI SDK they are keyword arguments (`allowed_domains=[...]`, `excluded_domains=[...]`).
- `allowed_domains` cannot be set together with `excluded_domains` in the same request.
- `enable_image_understanding` gives the agent the `view_image` tool; `SERVER_SIDE_TOOL_VIEW_IMAGE` then appears in `response.server_side_tool_usage` with its call count. Enabling it for Web Search also enables image understanding for X Search if that tool is in the request.
- `enable_image_search` lets Grok include images as Markdown embeds such as `![alt](https://docs.grok.com/developers)`; returned images are added to the model context. It is separate from `enable_image_understanding`. In the xAI SDK, successful executions appear as `SERVER_SIDE_TOOL_IMAGE_SEARCH`.
- `user_location`: the Responses API takes an object with `"type": "approximate"`; the xAI SDK takes separate keyword arguments. All fields are optional. The Vercel AI SDK (`@ai-sdk/xai` 5.0.49) has no option for this field.
- This tool is also supported in all Responses API compatible SDKs.
- Source: https://docs.grok.com/developers/tools/web-search (retrieved 2026-12-07)

## Related

- [Citations](./citations.md)
- [X search](./x-search.md)
- [Tool combinations](./tool-combinations.md)
