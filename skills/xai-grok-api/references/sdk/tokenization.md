---
source: https://docs.grok.com/developers/sdk/typescript/models-and-account
---

# Tokenization

Encode text with a language model's tokenizer using `client.tokenizer.encode()` to inspect token counts and splits.

## Signature / Usage

```typescript
const { token_ids } = await client.tokenizer.encode({
  model: 'grok-4.7',
  text: 'Hello world!',
});

console.log(token_ids.length);
for (const token of token_ids) {
  console.log(token.token_id, token.string_token);
}
```

```typescript
const text = new TextDecoder().decode(
  new Uint8Array(token_ids.flatMap(token => token.token_bytes)),
);
```

## Notes

- Inference requests add framing tokens of their own, so `usage.input_tokens` can exceed the raw count returned here.
- To reconstruct text from encoded tokens, decode `token_bytes` rather than joining `string_token`, because a single token can contain part of a multi-byte UTF-8 character.
- Source: https://docs.grok.com/developers/sdk/typescript/models-and-account (retrieved 2026-12-07)

## Related

- [Models](./models.md)
