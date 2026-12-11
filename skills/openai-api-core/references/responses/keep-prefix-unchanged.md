# Keep the prefix unchanged

Avoid changes to earlier conversation history in agentic and multi-turn Responses API integrations: with newer frontier models (GPT-6.2 and later) the API drops reasoning items that follow a prefix change, which can raise token use, cost and latency and lower output quality.

## Signature / Usage

Snippet taken from https://developers.openai.com/api/docs/guides/reasoning#change-reasoning-mid-conversation (the append-only way to change reasoning effort, see the first table row below).

```json
{"type": "configuration_update", "reasoning": {"effort": "high"}}
```

## Notes

- Models work best when thinking is preserved across requests and new actions and instructions are always appended to the context. Starting with newer frontier models, the API will drop reasoning items that follow a prefix change as part of its safeguards; the model may have to redo reasoning, and if it cannot recover the lost reasoning, output quality may also drop. Prefer an append-only integration pattern.
- A reasoning item's prefix is the conversation history before it. A prefix change modifies that earlier history, for example shortening a tool result, rewriting a developer message, replacing older turns with a summary, or deleting a user or assistant message. It can also happen unintentionally by changing Responses API parameters such as `tools` or `text.format`, changing `instructions` on pre-GPT-6.2 models, or editing earlier `input` items.

### Common prefix changes and how to avoid them

| Common reason to change prefix | How to avoid prefix change |
| --- | --- |
| Changing reasoning effort | Instead of changing the `reasoning.effort` parameter in the Responses API, append a [`configuration_update` item](https://developers.openai.com/api/docs/guides/reasoning#change-reasoning-mid-conversation) with the new reasoning effort to the input items list. Keep the original request-level setting the same. |
| Changing structured output schemas | Instead of changing the `text.format` parameter in the Responses API, append a [`configuration_update` item](https://developers.openai.com/api/docs/guides/structured-outputs#change-the-response-format-mid-conversation) with the new schema to the input items list. Keep the original request-level setting the same. |
| Changing the tools available to the agent | Instead of changing the `tools` parameter in the Responses API, use an [`additional_tools` item](https://developers.openai.com/api/docs/guides/prompt-caching#manage-tools-with-append-only-updates) to add tools, or `tool_choice` with `allowed_tools` to restrict which tools the model can call on a turn. Keep existing tool definitions in order. Append `additional_tools` with the `developer` role and a `tools` array, and replay it in its original position. |
| Updating developer instructions | Put reusable instructions in the first `developer` message in `input`. When you want to update those instructions, append a _new_ `developer` message at the end of the model's context instead of changing the initial developer message.<br /><br />For models starting with GPT-6.2, use top-level `instructions` for turn-scoped developer messages. The API appends these messages after `input` and bills their tokens at the uncached input rate. |
| Compaction | Compaction changes the prefix, so cache misses are difficult to avoid in these cases.<br /><br />**OpenAI compaction:** If you use [OpenAI compaction](https://developers.openai.com/api/docs/guides/compaction) via `/responses/compact` or `context_management`, our systems retain subsequent reasoning items despite the prefix being changed. An OpenAI compaction item can appear anywhere in context. When calling `/responses/compact`, omit `instructions` and pass the returned window to the next request in its original order. `context_management` carries forward configuration updates and developer-added tools. For explicit compaction, [restore them on the next request](https://developers.openai.com/api/docs/guides/compaction).<br /><br />**Custom compaction:** If you use a different or home-grown compaction strategy, place the compacted item at the end of the model’s context, instead of before recent turns. Alternatively, you can accept the trade-off and have the reasoning items from the original history that follow it dropped. |
| Shortening past tool outputs or downsizing past files / images | Some integrations truncate past items, such as tool outputs, files, or images, instead of using compaction. These modifications change the prefix. We strongly recommend either using compaction, or shortening long tool outputs and downsizing images or files before they’re sent to the model for the first time. |

### Auditing your integration

- Use Prompt Cache Diagnostics (see [Prompt cache diagnostics](./prompt-caching-diagnostics.md)): compare a request with an earlier response by setting `prompt_cache_options.comparison_response_id` to the earlier response ID, then inspect the diagnostic reason and cached token count. Diagnostics report the first identified difference on a best-effort basis and cannot verify whether the model reused reasoning.
- Use `input_transformations` in the Responses API response to see which reasoning items the API removed from the input and why. To investigate a `prefix_mismatch` removal, match the `id` to a reasoning item in an earlier response's `output`.
- Source: https://developers.openai.com/api/docs/guides/keep-prefix-unchanged (Markdown twin, retrieved 2026-12-10; no version pin on the site).

## Related

- [prompt-caching](./prompt-caching.md)
- [prompt-caching-diagnostics](./prompt-caching-diagnostics.md)
- [reasoning](./reasoning.md)
- [conversation-state](./conversation-state.md)
- [compaction](./compaction.md)
