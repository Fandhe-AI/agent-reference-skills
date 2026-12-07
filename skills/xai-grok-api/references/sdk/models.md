---
source: https://docs.grok.com/developers/sdk/typescript/models-and-account
---

# Models

Pass model IDs directly as strings and query the model catalogs.

## Signature / Usage

```typescript
import { type KnownModelId } from '@grok/sdk';

const model: KnownModelId = 'grok-4.7';

const available = await client.models.list();
for (const availableModel of available.data) {
  console.log(availableModel.id);
}

const modelInfo = await client.models.get(model);
console.log(modelInfo);
```

```typescript
import { type KnownImageModelId } from '@grok/sdk';

const imageModel: KnownImageModelId = 'grok-imagine-image-2.0';

const imageModels = await client.models.image.list();
for (const availableImageModel of imageModels.models) {
  console.log(availableImageModel.id, availableImageModel.aliases);
}

const imageModelInfo = await client.models.image.get(imageModel);
console.log(imageModelInfo);
```

```typescript
const languageModels = await client.models.language.list();
for (const languageModel of languageModels.models) {
  console.log(languageModel.id, languageModel.input_modalities);
}

const languageModelInfo = await client.models.language.get('grok-4.7');
console.log(languageModelInfo.capabilities?.reasoning_effort);
```

## Notes

- `ModelId` autocompletes known model IDs while still accepting newer models released after your installed SDK version. `KnownModelId` gives strict type checking against models documented in the Models reference (https://docs.grok.com/developers/models) at release time.
- Language, image, and video models have dedicated catalog endpoints with modality, alias, capability, and pricing metadata. `ImageModelId` / `KnownImageModelId` and `VideoModelId` / `KnownVideoModelId` follow the same pattern.
- Token prices such as `prompt_text_token_price` are reported in USD cents per 100 million tokens; divide by 10,000 for US dollars per million tokens.
- Source: https://docs.grok.com/developers/sdk/typescript/models-and-account (retrieved 2026-12-07)

## Related

- [Tokenization](./tokenization.md)
- [Account](./account.md)
