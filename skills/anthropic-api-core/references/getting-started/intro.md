<!-- source: https://platform.claude.com/docs/en/home / last verified: 2026-12-23 -->

# Intro to Claude

Claude is a highly performant, trustworthy, and intelligent AI platform built by Anthropic, for language, reasoning, analysis, coding, and more.

## Signature / Usage

```python
import anthropic

client = anthropic.Anthropic()
message = client.messages.create(
    model="claude-opus-5-6",
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello, Claude"}],
)
print(message.content)
```

The latest generation of Claude models (from the docs):

- Claude Fable 5.2 (`claude-fable-5-2`) - For demanding reasoning and long-horizon agentic work
- Claude Opus 5.6 (`claude-opus-5-6`) - For long-running agentic coding and knowledge work
- Claude Sonnet 5.6 (`claude-sonnet-5-6`) - The best combination of speed and intelligence
- Claude Haiku 5.5 (`claude-haiku-5-5`) - For high-volume, latency-sensitive tasks

If unsure which model to use, start with Claude Opus 5.6 for most workloads. Use Claude Fable 5.2 for demanding reasoning and long-horizon agentic work, or when evals on Claude Opus 5.6 at higher effort still fall short. All current models support text and image input, text output, multilingual capabilities, and tool use.

Anthropic offers two ways to build with Claude:

| Approach | What it is | Best for |
|---|---|---|
| Messages API | Direct model prompting access | Custom agent loops and fine-grained control |
| Claude Managed Agents | Pre-built, configurable agent harness that runs in managed infrastructure | Long-running tasks and asynchronous work |

Recommended path for new developers:

1. Make your first API call ([get-started](./get-started.md))
2. Choose how to authenticate (CLI sign-in locally, Workload Identity Federation in CI / servers, Developer API key otherwise)
3. Understand the Messages API (request/response structure, multi-turn conversations, system prompts, stop reasons)
4. Choose the right model (models overview)
5. Explore features and tools (thinking, web search, file handling, structured outputs)

## Notes

- If your organization uses zero data retention, check the data retention requirements of the model.
- The intro page (`/docs/en/intro`) now redirects to `/docs/en/home`.
- Support: Help Center (support.claude.com) and Service Status (status.claude.com).
- Source: https://platform.claude.com/docs/en/home (retrieved 2026-12-23)

## Related

- [get-started](./get-started.md)
- [get-api-key](./get-api-key.md)
