---
source: https://firebase.google.com/docs/ai-logic/count-tokens
---

# Count tokens

Gemini models process input and output in tokens (about 4 characters each; 100 tokens is about 60 to 80 English words). Count them before a request with `countTokens`, or read `usageMetadata` on the response, to stay within model limits and estimate cost.

## Signature / Usage

Token counts of a response are in `usageMetadata`. This example reads the thinking tokens.

Snippet taken from <https://firebase.google.com/docs/ai-logic/thinking>

Adapted (not in the official docs): read the response from `result.response`.

```javascript
// ...

const result = await model.generateContent("Why is the sky blue?");
const response = result.response;

if (response?.usageMetadata?.thoughtsTokenCount != null) {
    console.log(`Thoughts Token Count: ${response.usageMetadata.thoughtsTokenCount}`);
}
```

## Options / Props

| Name | Where | Description |
| --- | --- | --- |
| `totalTokens` | `countTokens` response | Token count of the input only, before sending |
| `promptTokenCount` | `response.usageMetadata` | Input only |
| `candidatesTokenCount` | `response.usageMetadata` | Output only, excluding thinking tokens |
| `thoughtsTokenCount` | `response.usageMetadata` | Thinking tokens used to generate the response |
| `totalTokenCount` | `response.usageMetadata` | Input and output, including thinking tokens |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/count-tokens (retrieved 2026-12-23)
- Adapted: in `@firebase/ai` 3.2.0 `generateContent` resolves to `{ response }`, so `usageMetadata` is read from `result.response`.
- `GenerativeModel.countTokens` resolves to a `CountTokensResponse` (`totalTokens`, optional `promptTokensDetails` per modality).
- When streaming, `usageMetadata` appears only on the last chunk and is absent on intermediate chunks.
- The counts do not report the number of input images or seconds of video or audio, but token counts correlate with them. Input counts include the prompt (text and files), system instructions, and tools.
- Pricing: `countTokens` is free, with a maximum quota of 3000 requests per minute (RPM). `usageMetadata` is always returned and costs no tokens or charge.
- To limit response tokens (and cost), set the thinking level and `maxOutputTokens` in the [model configuration](./model-parameters.md).
- Supported models: `gemini-helium`, `gemini-4-hydrogen`, `gemini-4-neon`, `gemini-4-argon`, `gemini-4-carbon`, `gemini-3.8-flash`, `gemini-3.5-flash-lite` (and the older `gemini-3.1-flash-lite`), `gemini-nano-banana-3`, `gemini-nano-banana-2.1`, `gemini-3.1-flash-image`, `gemini-3.1-flash-lite-image`, `gemini-3-pro-image`, and `gemini-3.8-flash-tts` / `gemini-3.8-flash-lite-tts` (through `usageMetadata` only). Older general-use Gemini 3.x Flash models also support it but are no longer recommended (upcoming shutdowns or automatic routing).
- TTS models (`gemini-3.8-flash-tts`, `gemini-3.8-flash-lite-tts`) do not support calling `countTokens`.
- Live API models do not support `countTokens`, and Firebase AI Logic does not yet support `usageMetadata` in their responses (coming soon).

### Chat

- `countTokens` with the chat history returns the total from both roles.
- To size the next turn, append it to the history before calling `countTokens`.

### Multimodal input

- You can call `countTokens` on the text and the file separately. Counts are the same whether a file is inline or referenced by URL.
- Images with both dimensions at or under 384 pixels count as 258 tokens each. Larger images are cropped and scaled into 768x768 tiles of 258 tokens each.
- Video is 263 tokens per second, audio 32 tokens per second.
- PDFs are treated as images: each page is tokenized like an image.

## Related

- [Thinking](./thinking.md)
- [Context caching](./context-caching.md)
- [Model parameters](./model-parameters.md)
