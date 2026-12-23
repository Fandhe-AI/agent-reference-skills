<!-- source: https://platform.claude.com/docs/en/build-with-claude/claude-on-amazon-bedrock-legacy / last verified: 2026-12-23 -->

# Claude on Amazon Bedrock (bedrock-runtime)

Claude on Amazon Bedrock's `bedrock-runtime` endpoint: the `InvokeModel` / `Converse` APIs, with AWS event-stream encoding and inference profile IDs or ARNs as model IDs. For models available on the `bedrock-mantle` endpoint (Messages API at `/anthropic/v1/messages`, SSE streaming), see [claude-in-amazon-bedrock.md](./claude-in-amazon-bedrock.md).

## Signature / Usage

The latest SDKs send API version `2026-10-21` by default, including through Amazon Bedrock. Models numbered 4.6 or lower (such as `claude-opus-4-6` below) don't support it on Bedrock and can return a 400 error. To call them through an SDK, pin a version from before `2026-10-21` (see the install commands below).

```python
from anthropic import AnthropicBedrock

client = AnthropicBedrock(aws_region="us-west-2")  # or aws_access_key/aws_secret_key/aws_session_token

message = client.messages.create(
    model="global.anthropic.claude-opus-4-6-v1",
    max_tokens=256,
    messages=[{"role": "user", "content": "Hello, world"}],
)
```

```python
# boto3
import boto3, json
bedrock = boto3.client(service_name="bedrock-runtime")
body = json.dumps({"max_tokens": 256, "messages": [{"role": "user", "content": "Hello, world"}], "anthropic_version": "bedrock-2023-05-31"})
response = bedrock.invoke_model(body=body, modelId="global.anthropic.claude-opus-4-6-v1")
```

## Options / Props

Newer cross-region models require an **inference profile ID** (base model ID prefixed `global.`/`us.`/`eu.`/`jp.`/`apac.`) instead of the bare model ID, e.g. `us.anthropic.claude-sonnet-4-6`. Base IDs include `anthropic.claude-opus-4-6-v1`, `anthropic.claude-sonnet-4-6`, `anthropic.claude-sonnet-4-5-20250929-v1:0`, `anthropic.claude-haiku-4-5-20251001-v1:0`.

Install: `pip install -U "anthropic[bedrock]<2"` / `npm install @anthropic-ai/bedrock-sdk@0` / `pip install "boto3>=1.28.59"`. The first two are the official "Install an SDK for accessing Bedrock" commands, which install the last major version before API version `2026-10-21`. With Boto3 you set `anthropic_version` in the request body yourself, so the SDK default does not apply.

## Notes

- Claude Fable 5.2 (`anthropic.claude-fable-5-2`), Mythos 5.2, Fable 5.1, Mythos 5.1, Fable 5, Opus 5.6 (`anthropic.claude-opus-5-6`), and Sonnet 5.6 (`anthropic.claude-sonnet-5-6`) take only the `global` and `us` inference profile prefixes (e.g. `global.anthropic.claude-opus-5-6`).
- Data retention: unless Anthropic or AWS has confirmed zero data retention for your account, Opus 5.6 runs only in a retention mode that retains prompts and responses (such as `aws_review`); with retention off the request is rejected. The setting applies per account and region.
- Betas can be sent through InvokeModel (in the request body); see the official page.
- Source: https://platform.claude.com/docs/en/build-with-claude/claude-on-amazon-bedrock-legacy (retrieved 2026-12-23)
- Global endpoints: dynamic routing, no pricing premium. Regional endpoints (CRIS, prefix `us.`/`eu.`/etc.): guaranteed geographic routing, 10% pricing premium (Sonnet 4.5+ only; older models keep existing pricing).
- Supported/not-supported feature lists match claude-in-amazon-bedrock.md, plus: automatic (top-level) prompt caching is *not* supported here — use explicit `cache_control` breakpoints instead.
- PDF: visual analysis (charts/images/layout) via the Converse API requires citations enabled; without citations only basic text extraction works. Use InvokeModel for full control without forced citations.
- Bedrock limits request payloads to 20 MB.
- Bearer-token auth available via `AnthropicBedrock(api_key=...)` or the `AWS_BEARER_TOKEN_BEDROCK` env var.
- Claude Code からの Bedrock/Vertex/Foundry 利用は anthropic-claude-code-deploy スキルを参照。

## Related

- [claude-in-amazon-bedrock.md](./claude-in-amazon-bedrock.md)
- [claude-platform-on-aws.md](./claude-platform-on-aws.md)
