<!-- source: https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/handle-streaming-refusals / last verified: 2026-12-23 -->

# Streaming refusals

How a stream ends when a safety classifier stops it, and what to do with the text already shown.

Safety classifiers check a response while it streams and can stop it for a possible policy violation. The stream then ends as a refusal, sometimes after your app has shown part of the text, so the stream handler needs to detect the refusal and discard that text.

## Signature / Usage

The `message_delta` event carries the stop reason and its details, then `message_stop` ends the stream.

```text
event: content_block_stop
data: {"type":"content_block_stop","index":0}

event: message_delta
data: {"type":"message_delta","delta":{"stop_reason":"refusal","stop_sequence":null,"stop_details":{"type":"refusal","category":"cyber","explanation":"This request was declined because it could enable cyber harm."}},"usage":{"output_tokens":18}}

event: message_stop
data: {"type":"message_stop"}
```

Check the stop reason when the stream ends. On a refusal, replace the partial text with a message and remove the declined turn from the history:

Adapted (not in the official docs): the text is buffered and printed only after the stop reason is known, so declined text is never shown.

```python
client = anthropic.Anthropic()
messages: list[anthropic.types.MessageParam] = [
    {"role": "user", "content": "How do I prevent buffer overflows in C?"}
]

with client.messages.stream(
    model="claude-opus-5-6",
    max_tokens=1024,
    messages=messages,
) as stream:
    chunks = list(stream.text_stream)
    response = stream.get_final_message()

if response.stop_reason == "refusal":
    messages.pop()
    print("[This response was stopped. Try rephrasing your message.]")
else:
    print("".join(chunks))
    messages.append({"role": "assistant", "content": response.content})
```

## Options / Props

| Product | How a refusal appears |
| --- | --- |
| Messages API | The stream ends with `stop_reason` `"refusal"`; `stop_details` (`category` and `explanation`) arrives on the `message_delta` event |
| Managed Agents (beta) | A refused turn ends with a `session.status_idle` event and the session goes idle; treat the turn as refused if `stop_details.type` or `stop_reason.type` is `"refusal"` |

## Notes

- Adapted (not in the official docs): the source example prints each chunk as it arrives and then appends a notice, which leaves the declined text on screen, although the same page says to discard it (<https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/handle-streaming-refusals>). An app that shows text live must instead replace what it has already shown.

### What streaming refusals do

- The stream closes in the normal way, with no error event. Events already received stay as they were, so the API can't take back text that's on screen; the stop reason comes only at the end.
- The declined turn affects the rest of the conversation: while it stays in the history, later requests to the same model keep getting refusals.
- They matter when you show text as it arrives, act on partial output (such as a tool call) before the response ends, keep a conversation going after a stream stopped early, or follow the events of a Managed Agents session.

### Considerations

- **Tool calls:** a refusal can come after a tool call has streamed. Wait for the stop reason before running a tool that changes anything.
- **Cost:** a refusal partway through a stream bills the input and the output so far (refusals before any output are covered by refusals and fallback pricing).
- **Missing details:** `category` and `explanation` can be `null`, so have a message of your own ready.
- On Managed Agents, `stop_reason.type` can be `"end_turn"` on a refused turn; `stop_details` is `null` on any other turn and can be `null` on a refused turn too.

### Getting an answer on another model

- Server-side fallback retries inside the API and client-side fallback retries in the SDK; both add the second model's events to the stream that's already open. A reasoning-extraction refusal needs a different prompt, not a different model.
- On Claude Haiku 5.5, server-side fallback isn't available, and client-side fallback retries only some refusals in a stream (the client-side fallback reference lists them per SDK).

### Availability

- Messages API: always on, all models. Managed Agents: always on, beta on the Claude API and Claude Platform on AWS. The Messages API is also available on Amazon Bedrock, Amazon Bedrock (bedrock-runtime), Claude Models on Google Cloud (Anthropic and Google managed), and Microsoft Foundry.
- `supportedModels` on the source page: `claude-fable-5-2`, `claude-mythos-5-2`, `claude-fable-5-1`, `claude-mythos-5-1`, `claude-fable-5`, `claude-mythos-5`, `claude-mythos-preview`, `claude-opus-5-6`, `claude-opus-5-5`, `claude-opus-5`, `claude-sonnet-5-6`, `claude-sonnet-5-5`, `claude-sonnet-5`, `claude-haiku-5-5`, `claude-haiku-4-5-20251001`, `claude-opus-4-8`, `claude-opus-4-7`, `claude-opus-4-6`, `claude-sonnet-4-6`, `claude-opus-4-5-20251101`.
- Refusals and fallback, stop reasons, and billing details are anthropic-api-core topics.

- Source: <https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/handle-streaming-refusals> (retrieved 2026-12-23)

## Related

- [mitigate-jailbreaks](./mitigate-jailbreaks.md)
