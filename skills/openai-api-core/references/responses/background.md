# Background mode

Run long-running reasoning-model tasks asynchronously without client-side timeout concerns; poll or stream the response until completion.

## Signature / Usage

```bash
curl https://api.openai.com/v1/responses \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $OPENAI_API_KEY" \
  -d '{
    "model": "gpt-6.3-astra",
    "background": true,
    "input": "Long running analysis task..."
  }'
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| background | boolean | false | Runs the response asynchronously; poll the GET Responses endpoint (`queued` / `in_progress` → terminal state) to track completion |
| stream | boolean | false | Can be combined with `background: true` for immediate event streaming (default `soonest` window only; omit or set `false` for `2h` / `8h`); reconnect and resume using the `sequence_number` cursor (`starting_after`) if the connection drops |
| background_options.completion_window | string | `soonest` | `soonest` (no discount), `2h` (30% below Standard model token rates) or `8h` (40% below Standard). `2h` / `8h` are in public beta and need Standard processing (`service_tier: default`) |
| background_options.continuation_id | string | — | Application-chosen ID for a multi-request workflow; reuse it (with the same window, model and project) on follow-up requests to qualify for higher queue priority |

## Notes

- Updated 2026-12-23: the example model IDs follow the current official page https://developers.openai.com/api/docs/guides/background (`.md` twin retrieved 2026-12-23).
- Background mode temporarily stores response data even when `store` is `false` or Zero Data Retention applies, to run the request and make the result retrievable; the API encrypts temporarily stored request content at rest for all completion windows (`soonest`, `2h`, `8h`).
- Background responses can be cancelled via a POST request to the cancel endpoint; cancellation is idempotent (later calls return the final Response object). For a synchronous response, close the connection instead.
- Time to first token for a background response can be higher than for a synchronous one.
- Receive results with a `response.completed` webhook (verify the signature, then retrieve the response by `event.data.id`) or poll while the status is `queued` or `in_progress`. For `2h` / `8h` requests the API automatically retries eligible capacity errors.
- Discounted completion windows (public beta, changelog 2026-11-17) are available on GPT-6.2 Astra, GPT-6.2 Sol, GPT-6.1 Terra and GPT-6 Luna. They are the alternative to Flex processing, which new models (starting with GPT-6.2) do not support. `2h` / `8h` requests share the Batch/Background rate limit with Batch API jobs (input tokens counted at submission), and Standard requests outside these windows cannot reuse prompt cache entries created by them.
- Follow-up workflow: send the next request with the same model, service tier, background setting, completion window and `continuation_id`, set `previous_response_id` to the prior response while it is still available, and pass the tool result as a `function_call_output` item; if the prior response expired, replay the original input and every saved output item in order (including encrypted reasoning items).
- Source: https://developers.openai.com/api/docs/guides/background (Markdown twin, retrieved 2026-12-10).

## Related

- [conversation-state](./conversation-state.md)
