<!-- source: https://platform.claude.com/docs/en/get-started / last verified: 2026-12-23 -->

# Get started with Claude

Make your first API call to Claude and build a simple web search assistant.

## Signature / Usage

Call the API with the access token from your CLI sign-in (`ant auth login`):

```bash
curl https://api.anthropic.com/v1/messages \
  -H "content-type: application/json" \
  -H "Authorization: Bearer $(ant auth print-credentials --access-token)" \
  -H "anthropic-version: 2026-10-21" \
  -d '{
    "model": "claude-opus-5-6",
    "max_tokens": 1000,
    "messages": [
      {
        "role": "user",
        "content": "What should I search for to find the latest developments in renewable energy?"
      }
    ]
  }'
```

With an API key (`export ANTHROPIC_API_KEY`), using the Python SDK:

```python
import anthropic

client = anthropic.Anthropic()

message = client.messages.create(
    model="claude-opus-5-6",
    max_tokens=1000,
    messages=[
        {
            "role": "user",
            "content": "What should I search for to find the latest developments in renewable energy?",
        }
    ],
)

for block in message.content:
    if block.type == "text":
        print(block.text)
```

## Options / Props

| SDK / tool | Install | Notes |
|---|---|---|
| cURL | n/a | `Authorization: Bearer` with the `ant auth print-credentials --access-token` token, or `x-api-key: $ANTHROPIC_API_KEY` |
| CLI (`ant`) | `brew install anthropics/tap/ant` (or `go install`, Go 1.26.11+) | `ant auth login` for OAuth, or set `ANTHROPIC_API_KEY` (takes precedence) |
| Python | `pip install anthropic` | `anthropic.Anthropic()` |
| TypeScript | `npm install @anthropic-ai/sdk` | `new Anthropic()` |
| C# | `dotnet add package Anthropic` | `new AnthropicClient()` |
| Go | `go get github.com/anthropics/anthropic-sdk-go/v2` | `anthropic.NewClient()` |
| Java | Gradle/Maven `com.anthropic:anthropic-java` | JDK 25+ required, `AnthropicOkHttpClient.fromEnv()` |
| PHP | `composer require anthropic-ai/sdk guzzlehttp/guzzle:^7` | `new Client()` |
| Ruby | `bundle add anthropic` | `Anthropic::Client.new` |
| Rust (beta) | `cargo add anthropic` | public beta |

## Notes

- Prerequisites: a Claude Console account and an API key.
- For non-interactive CLI auth (CI), see CLI authentication options; on a remote host without a browser, pass `--no-browser`.

- Source: https://platform.claude.com/docs/en/get-started, https://platform.claude.com/docs/en/home (retrieved 2026-12-23)

## Related

- [intro](./intro.md)
- [get-api-key](./get-api-key.md)
