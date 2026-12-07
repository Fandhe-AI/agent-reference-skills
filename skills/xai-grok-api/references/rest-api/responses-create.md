---
source: https://docs.grok.com/developers/rest-api-reference/inference/responses
---

# POST /v1/responses

Generates a response based on text or image prompts. The response ID can be used to retrieve the response later or to continue the conversation without repeating prior context. New responses will be stored for 30 days and then permanently deleted.

## Signature / Usage

```
POST /v1/responses
```

```bash
curl -s https://api.x.ai/v1/responses \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -d '{
    "model": "grok-4.7",
    "input": "What is the meaning of life?"
  }'
```

Response example:

```json
{
  "created_at": 1754475266,
  "id": "ad5663da-63e6-86c6-e0be-ff15effa8357",
  "max_output_tokens": null,
  "model": "latest",
  "object": "response",
  "output": [
    {
      "content": [
        {
          "type": "output_text",
          "text": "101 multiplied by 3 is 303.",
          "logprobs": null,
          "annotations": []
        }
      ],
      "id": "msg_ad5663da-63e6-86c6-e0be-ff15effa8357",
      "role": "assistant",
      "type": "message",
      "status": "completed"
    }
  ],
  "parallel_tool_calls": true,
  "previous_response_id": null,
  "reasoning": null,
  "temperature": null,
  "text": {
    "format": {
      "type": "text"
    }
  },
  "tool_choice": "auto",
  "tools": [],
  "top_p": null,
  "usage": {
    "input_tokens": 32,
    "input_tokens_details": {
      "cached_tokens": 8
    },
    "output_tokens": 9,
    "output_tokens_details": {
      "reasoning_tokens": 110
    },
    "total_tokens": 151,
    "num_sources_used": 0,
    "num_server_side_tools_used": 0
  },
  "user": null,
  "incomplete_details": null,
  "status": "completed",
  "store": true
}
```

## Options / Props

### Request Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `background` | boolean \| null | — | (Unsupported) Whether to process the response asynchronously in the background. |
| `context_management` | array \| null | — | Optional context-management directives (e.g. compaction). Parsed but not yet executed. |
| `guidelines` | array \| null | — | Per-category instructions for model output. See [`Guideline`]. Omitted requests leave this unset. A request whose guidelines cannot be applied, for example on a multi-agent model or with `stop`, fails with 400. |
| `include` | array \| null | — | What additional output data to include in the response. Supported values include `reasoning.encrypted_content` (encrypted reasoning tokens) and tool-output options. OpenAI's `message.output_text.logprobs` is accepted for compatibility but silently ignored. |
| `input` | string \| array\<object \| object \| object \| object \| object> | required | Content of the input passed to a `/v1/response` request. |
| `instructions` | string \| null | — | An alternate way to specify the system prompt. Note that this cannot be used alongside `previous_response_id`, where the system prompt of the previous message will be used. |
| `logprobs` | boolean \| null | — | Whether to return log probabilities of the output tokens or not. If true, returns the log probabilities of each output token returned in the content of message. Not supported by models `grok-4.20` and newer; the field will be silently ignored if set. |
| `max_output_tokens` | integer \| null | — | Max number of tokens that can be generated in a response. Only applies to visible output tokens (i.e. does not apply to tokens used for reasoning or function calls). Defaults to 128,000 when unset; set a larger value to allow longer generations. |
| `max_turns` | integer \| null | — | Maximum number of agentic tool calling turns allowed for this request. If not set, defaults to the server's global cap. This parameter will be ignored for any non-agentic requests, and for agentic SLOP requests that have neither a server-side tool nor a file attachment. |
| `metadata` | object | — | Not supported. Only maintained for compatibility reasons. |
| `min_p` | number \| null | — | Min-p sampling: tokens whose probability is below `min_p` times the probability of the most likely token are excluded from sampling. Disabled when unset. |
| `model` | string | — | Model name for the model to use. Obtainable from <https://console.x.ai/team/default/models> or <https://docs.x.ai/docs/models>. |
| `parallel_tool_calls` | boolean \| null | — | Whether to allow the model to run parallel tool calls. |
| `previous_response_id` | string \| null | — | The ID of the previous response from the model. |
| `prompt_cache_key` | string \| null | — | Plumbed to x-grok-conv-id for Open Responses compatibility, used for routing. |
| `reasoning` | object | — | — |
| `reasoning.effort` | string \| null | — | Constrains how hard a reasoning model thinks before responding. Higher efforts use more reasoning tokens for deeper thinking. The supported values and the default depend on the model. |
| `reasoning.generate_summary` | string \| null | — | Only included for compatibility. |
| `reasoning.summary` | string \| null | — | A summary of the model's reasoning process. Possible values are `auto`, `concise` and `detailed`. Only included for compatibility. The model shall always return `detailed`. |
| `reasoning_effort` | string \| null | — | Non-standard alternative to `reasoning.effort` that accepts the same values. We only look at this if the reasoning field is unset. |
| `safety_identifier` | string \| null | — | Supplied by the API client to identify the end user behind this request. A stable string that uniquely identifies each of your users; hash your internal user id or username rather than sending an email or name. Stored with the request metadata so a usage-policy violation can be attributed to that user rather than to the API key. |
| `search_parameters` | object | — | — |
| `search_parameters.from_date` | string \| null | — | Date from which to consider the results in ISO-8601 YYYY-MM-DD. See <https://en.wikipedia.org/wiki/ISO_8601>. |
| `search_parameters.max_search_results` | integer \| null | — | Maximum number of search results to use. |
| `search_parameters.mode` | string \| null | — | Choose the mode to query realtime data: \* `off`: no search performed and no external will be considered. \* `on` (default): the model will search in every sources for relevant data. \* `auto`: the model choose whether to search data or not and where to search the data. |
| `search_parameters.return_citations` | boolean \| null | — | Whether to return citations in the response or not. |
| `search_parameters.sources` | array \| null | — | List of sources to search in. If no sources specified, the model will look over the web and X by default. |
| `search_parameters.to_date` | string \| null | — | Date up to which to consider the results in ISO-8601 YYYY-MM-DD. See <https://en.wikipedia.org/wiki/ISO_8601>. |
| `service_tier` | "default" \| "priority" \| "fast" | — | — |
| `store` | boolean \| null | — | Whether to store the input message(s) and model response for later retrieval. |
| `stream` | boolean \| null | — | If set, partial message deltas will be sent. Tokens will be sent as data-only server-sent events as they become available, with the stream terminated by a `data: [DONE]` message. |
| `temperature` | number \| null | — | What sampling temperature to use, between 0 and 2. Values above 1 are sampled at 1. Higher values like 0.8 will make the output more random, while lower values like 0.2 will make it more focused and deterministic. |
| `text` | object | — | — |
| `text.format` | object \| object \| object | — | — |
| `tool_choice` | string \| object | — | — |
| `tools` | array \| null | — | A list of tools the model may call in JSON-schema. Currently, only functions and web search are supported as tools. A max of 1000 tools are supported. |
| `top_k` | integer \| null | — | Top-k sampling: only the `top_k` most probable tokens are considered at each sampling step. Disabled when unset. |
| `top_logprobs` | integer \| null | — | An integer between 0 and 8 specifying the number of most likely tokens to return at each token position, each with an associated log probability. logprobs must be set to true if this parameter is used. Not supported by models `grok-4.20` and newer; the field will be silently ignored if set. |
| `top_p` | number \| null | — | An alternative to sampling with `temperature`, called nucleus sampling, where the model considers the results of the tokens with `top_p` probability mass. So 0.1 means only the tokens comprising the top 10% probability mass are considered. It is generally recommended to alter this or `temperature` but not both. Values above the model's default top_p, 0.95 for Grok models, are sampled at that default. |
| `truncation` | string \| null | — | Not supported. Only maintained for compatibility reasons. |
| `user` | string \| null | — | A unique identifier representing your end-user, which can help xAI to monitor and detect abuse. |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `background` | boolean | required | OpenResponses compatibility fields. Not used at the moment. Just for OpenResponses compatibility. Whether to process the response asynchronously in the background. |
| `completed_at` | integer \| null | — | The Unix timestamp (in seconds) for the response completion time. Only set when the response is completed. |
| `created_at` | integer | required | The Unix timestamp (in seconds) for the response creation time. |
| `error` | object | — | An error object returned when the model fails to generate a response. |
| `frequency_penalty` | number | required | (NOT SUPPORTED in Responses API) Positive values penalize new tokens based on their existing frequency in the text so far, decreasing the model's likelihood to repeat the same line verbatim. |
| `id` | string | required | Unique ID of the response. |
| `incomplete_details` | object \| object \| object \| object | — | — |
| `instructions` | string \| null | — | A system (or developer) message inserted into the model's context. |
| `max_output_tokens` | integer \| null | — | Max number of tokens that can be generated in a response. Only applies to visible output tokens (i.e. does not apply to tokens used for reasoning or function calls). |
| `max_tool_calls` | integer \| null | — | The maximum number of tool calls allowed for this response. |
| `metadata` | object | required | Only included for compatibility. |
| `model` | string | required | Model name used to generate the response. |
| `object` | string | required | The object type of this resource. Always set to `response`. |
| `output` | array\<object \| object \| object \| object \| object \| object \| object \| object \| object \| object \| object \| object> | required | The response generated by the model. |
| `parallel_tool_calls` | boolean | required | Whether to allow the model to run parallel tool calls. |
| `presence_penalty` | number | required | (NOT SUPPORTED in Responses API) Positive values penalize new tokens based on whether they appear in the text so far, increasing the model's likelihood to talk about new topics. |
| `previous_response_id` | string \| null | — | The ID of the previous response from the model. |
| `prompt_cache_key` | string \| null | — | The cache key used for the prompt for routing to the correct engine. |
| `reasoning` | object | — | — |
| `reasoning.effort` | string \| null | — | Constrains how hard a reasoning model thinks before responding. Higher efforts use more reasoning tokens for deeper thinking. The supported values and the default depend on the model. |
| `reasoning.generate_summary` | string \| null | — | Only included for compatibility. |
| `reasoning.summary` | string \| null | — | A summary of the model's reasoning process. Possible values are `auto`, `concise` and `detailed`. Only included for compatibility. The model shall always return `detailed`. |
| `safety_identifier` | string \| null | — | A stable identifier used to help detect users of your application that may be violating xAI's usage policies. |
| `service_tier` | "default" \| "priority" \| "fast" | required | — |
| `status` | string | required | Status of the response. One of `completed`, `in_progress` or `incomplete`. |
| `store` | boolean | required | Whether to store the input message(s) and model response for later retrieval. |
| `temperature` | number \| null | — | Sampling temperature echoed from the request, or the model's default when the request omits it. Between 0 and 2. Sampling uses at most 1, so a sent value above 1 is echoed here and sampled as 1. |
| `text` | object | required | — |
| `text.format` | object \| object \| object | — | — |
| `tool_choice` | string \| object | required | Parameter to control how model chooses the tools. |
| `tool_choice.name` | string | required | Name of the function to use. |
| `tool_choice.type` | string | required | Type is always `"function"`. |
| `tools` | array\<object \| object \| object \| object \| object \| object \| object \| object \| object> | required | A list of tools the model may call in JSON-schema. Currently, only functions and web search are supported as tools. A max of 1000 tools are supported. |
| `top_logprobs` | integer | required | An integer between 0 and 8 specifying the number of most likely tokens to return at each token position. |
| `top_p` | number \| null | — | Nucleus sampling `top_p` echoed from the request, or the model's default when the request omits it. Sampling uses at most the model's default `top_p`, so a higher sent value is echoed here and sampled as that default. |
| `truncation` | string | required | The truncation strategy to use for the model response. |
| `usage` | object | — | — |
| `usage.context_details` | object | — | — |
| `usage.context_details.input_tokens` | integer | required | Prompt tokens in the latest context (sourced from `SamplingUsage.context_prompt_tokens`). |
| `usage.context_details.output_tokens` | integer | required | Completion + reasoning tokens in the latest context (sourced from `SamplingUsage.context_output_tokens`). |
| `usage.cost_in_nano_usd` | integer \| null | — | Cost in nano US dollars for this request. |
| `usage.cost_in_usd_ticks` | integer \| null | — | Accurate cost of this request in USD ticks, where "tick" is defined as follows: TICKS_IN_USD_CENT: i64 = 100_000_000 which means there is 10'000'000'000 ticks in one *dollar*. |
| `usage.input_tokens` | integer | required | Number of input tokens used. |
| `usage.input_tokens_details` | object | required | — |
| `usage.input_tokens_details.cached_tokens` | integer | required | Token cached by xAI from previous requests and reused for this request. |
| `usage.num_server_side_tools_used` | integer | required | Number of server side tools used. |
| `usage.num_sources_used` | integer | required | Number of sources used (for live search). |
| `usage.output_tokens` | integer | required | Number of output tokens used. |
| `usage.output_tokens_details` | object | required | — |
| `usage.output_tokens_details.reasoning_tokens` | integer | required | Tokens generated by the model for reasoning. |
| `usage.server_side_tool_usage_details` | object | — | — |
| `usage.server_side_tool_usage_details.code_interpreter_calls` | integer | required | Number of code interpreter calls. |
| `usage.server_side_tool_usage_details.document_search_calls` | integer | required | Number of document search calls. |
| `usage.server_side_tool_usage_details.file_search_calls` | integer | required | Number of file search calls. |
| `usage.server_side_tool_usage_details.image_generation_calls` | integer | required | Number of image generation calls. |
| `usage.server_side_tool_usage_details.mcp_calls` | integer | required | Number of MCP calls. |
| `usage.server_side_tool_usage_details.web_search_calls` | integer | required | Number of web search calls. |
| `usage.server_side_tool_usage_details.x_posts_fetched` | integer | required | Number of X posts fetched across all X search calls, including nested parent/quote posts and every post of a fetched thread, without de-duplication. X search is billed per fetched item. |
| `usage.server_side_tool_usage_details.x_search_calls` | integer | required | Number of X search calls. |
| `usage.server_side_tool_usage_details.x_users_fetched` | integer | required | Number of X user profiles fetched across all X search calls, without de-duplication. X search is billed per fetched item. |
| `usage.total_tokens` | integer | required | Total tokens used. |
| `user` | string \| null | — | A unique identifier representing your end-user, which can help xAI to monitor and detect abuse. |

## Notes

- Request Body table: nested fields are written as dotted paths.
- The Responses API is the primary interface for text generation, reasoning, and tool use.
- Sampling uses at most `temperature` 1 and at most the model's default `top_p`. Requests may send `temperature` from 0 to 2 and `top_p` up to 1, and the response echoes the values you sent. A value above a cap is sampled as that cap.
- The official page also shows AI SDK, OpenAI SDK (Python / JavaScript) examples; only the curl example is kept here.
- Base URL `https://api.x.ai`; authenticate with `Authorization: Bearer <API key>`. This is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/inference/responses (retrieved 2026-12-07)

## Related

- [responses-get.md](./responses-get.md)
- [responses-delete.md](./responses-delete.md)
- [responses-compact.md](./responses-compact.md)
- [chat-completions-create.md](./chat-completions-create.md)
