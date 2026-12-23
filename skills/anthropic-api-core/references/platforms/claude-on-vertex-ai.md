<!-- source: https://platform.claude.com/docs/en/build-with-claude/claude-models-on-google-cloud/google-managed / last verified: 2026-12-23 -->

# Claude on Google Cloud (Agent Platform / Vertex AI)

The official page is now titled "Claude Models on Google Cloud (Google managed)". The other offering, Claude Models on Google Cloud (Anthropic managed) (Claude API operated by Anthropic, `claude.googleapis.com`), is in `claude-models-on-google-cloud-anthropic-managed.md`.

Access Claude through Google Cloud's Agent Platform (formerly Vertex AI). API shape is nearly identical to the Messages API; `model` is part of the endpoint URL (not the body), and `anthropic_version: "vertex-2023-10-16"` is a body field (not a header).

## Signature / Usage

```python
from anthropic import AnthropicVertex

project_id = "MY_PROJECT_ID"
region = "global"

client = AnthropicVertex(project_id=project_id, region=region)

message = client.messages.create(
    model="claude-opus-5-6",
    max_tokens=1024,
    messages=[
        {
            "role": "user",
            "content": "Hey Claude!",
        }
    ],
)
print(message)
```

Adapted (not in the official docs): the URL is quoted.

```bash
MODEL_ID=claude-opus-5-6
PROJECT_ID=MY_PROJECT_ID
curl "https://aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/global/publishers/anthropic/models/${MODEL_ID}:rawPredict" \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -d '{"anthropic_version": "vertex-2023-10-16", "messages": [{"role": "user", "content": "Hey Claude!"}], "max_tokens": 100}'
```

## Options / Props

Model IDs match Claude API names without prefixes (e.g. `claude-fable-5-2`, `claude-mythos-5-2` (limited availability), `claude-fable-5-1`, `claude-mythos-5-1` (limited availability), `claude-fable-5`, `claude-mythos-5`, `claude-opus-5-6`, `claude-opus-5-5`, `claude-opus-5`, `claude-opus-4-8`, `claude-sonnet-5-6`, `claude-sonnet-5-5`, `claude-sonnet-5`, `claude-haiku-5-5`), except older models which use `@version` suffixes (e.g. `claude-opus-4-5@20251101`, `claude-sonnet-4-5@20250929`, `claude-haiku-4-5@20251001`).

Install: `pip install -U "anthropic[vertex]"` / `npm install @anthropic-ai/vertex-sdk`.

## Notes

- Endpoint types: **global** (dynamic routing, no premium, recommended), **multi-region** (`"us"`/`"eu"`, dynamic within a geography, 10% premium), **regional** (e.g. `"us-east5"`, single-region, 10% premium; specific regional endpoints support Sonnet 4.6 and earlier only — newer models use global/multi-region).
- Claude Opus 5.6: requests return 403 (`requires data sharing`) until you turn on data sharing for the project, unless the project is approved for zero data retention. Data sharing gives Anthropic access to prompts and responses; if you need ZDR, leave it off and contact your account team.
- Fast mode is available on [supported models](../messages/fast-mode.md).
- Supported: Messages API, prompt caching, thinking, tool use (bash/computer use/memory/text editor), web search tool, citations, structured outputs.
- Not supported: URL image/document sources, Files API, server-side code execution/web fetch/advisor, Agent Skills, MCP connector, programmatic tool calling, Message Batches/Models/Admin/Compliance/Usage APIs, Claude Managed Agents, server-side fallback.
- Context window: 1M tokens on Claude 4.6 and later models and Claude Mythos Preview; 200k on other models. Payload limit: 30 MB.
- Claude Code からの Bedrock/Vertex/Foundry 利用は anthropic-claude-code-deploy スキルを参照。

- For models earlier than Claude 4.6, the Agent Platform ID replaces the hyphen before the snapshot date with `@` (e.g. `claude-haiku-4-5@20251001`); Claude 4.6 and later use Claude API IDs.
- Adapted (not in the official docs): the `curl` example quotes the URL so that the shell does not split or glob the variables.
- Source: https://platform.claude.com/docs/en/build-with-claude/claude-models-on-google-cloud/google-managed (retrieved 2026-12-23)

## Related

- [claude-in-microsoft-foundry.md](./claude-in-microsoft-foundry.md)
- [claude-models-on-google-cloud-anthropic-managed.md](./claude-models-on-google-cloud-anthropic-managed.md)
- [claude-platform-on-aws.md](./claude-platform-on-aws.md)
