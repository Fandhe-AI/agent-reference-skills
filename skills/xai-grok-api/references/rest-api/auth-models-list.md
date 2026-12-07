---
source: https://docs.grok.com/developers/rest-api-reference/management/auth
---

# GET /auth/teams/{teamId}/models

Lists all models that are accessible by a team.

## Signature / Usage

```
GET /auth/teams/{teamId}/models
```

Response example (excerpt of the official example: the second element of the `clusterConfigs` array, copied contiguously; the official example contains an additional `us-east-1` element):

```json
    {
      "languageModels": [
        {
          "name": "grok-2-1212",
          "version": "1.0",
          "inputModalities": [
            "TEXT"
          ],
          "outputModalities": [
            "TEXT"
          ],
          "promptTextTokenPrice": "20000",
          "promptImageTokenPrice": "0",
          "promptTextTokenPriceLongContext": "0",
          "cachedPromptTokenPrice": "0",
          "completionTextTokenPrice": "100000",
          "completionTokenPriceLongContext": "0",
          "searchPrice": "0",
          "rps": "50",
          "tpm": "0",
          "cluster": "eu-west-1",
          "maxPromptLength": 131072,
          "aliases": [
            "grok-2",
            "grok-2-latest"
          ],
          "features": {
            "functionCalling": true,
            "structuredOutputs": true,
            "reasoning": false
          },
          "algorithm": "MultimodalV1"
        },
        {
          "name": "grok-2-vision-1212",
          "version": "1.0",
          "inputModalities": [
            "TEXT",
            "IMAGE"
          ],
          "outputModalities": [
            "TEXT"
          ],
          "promptTextTokenPrice": "20000",
          "promptImageTokenPrice": "20000",
          "promptTextTokenPriceLongContext": "0",
          "cachedPromptTokenPrice": "0",
          "completionTextTokenPrice": "100000",
          "completionTokenPriceLongContext": "0",
          "searchPrice": "0",
          "rps": "50",
          "tpm": "0",
          "cluster": "eu-west-1",
          "maxPromptLength": 32768,
          "aliases": [
            "grok-2-vision",
            "grok-2-vision-latest"
          ],
          "features": {
            "functionCalling": true,
            "structuredOutputs": true,
            "reasoning": false
          },
          "algorithm": "MultimodalV1"
        }
      ],
      "embeddingModels": [],
      "imageGenerationModels": [],
      "audioModels": [],
      "clusterName": "eu-west-1"
    }
```

## Options / Props

### Path Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `teamId` | string | required | ID of the team whose models shall be retrieved. |

### Response Body

Top-level field `clusterConfigs` (array\<object>) contains the models accessible via the individual inference clusters. Each element has the fields below.

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `languageModels` | array\<object> | — | Available language models. |
| `languageModels[].name` | string | — | The name under which the model is available in the API. |
| `languageModels[].version` | string | — | The version number of this model. Sometimes models get updated in-place (i.e. they keep their name but an updated version of the same model is deployed). |
| `languageModels[].inputModalities` | array\<"INVALID" \| "TEXT" \| "IMAGE" \| "AUDIO" \| "VIDEO"> | — | The kind of input modalities the model supports. |
| `languageModels[].outputModalities` | array\<"INVALID" \| "TEXT" \| "IMAGE" \| "AUDIO" \| "VIDEO"> | — | The kind of output modalities the model supports. |
| `languageModels[].promptTextTokenPrice` | string | — | The price (in USD cents) per 100 million text prompt tokens. |
| `languageModels[].promptImageTokenPrice` | string | — | The price (in USD cents) per 100 million image prompt tokens. |
| `languageModels[].promptTextTokenPriceLongContext` | string | — | The price to charge per prompt-token if the request is a long context request. This apply to ALL the tokens of the request. The price is stored as 1/100,000,000th of a USD cent. |
| `languageModels[].cachedPromptTokenPrice` | string | — | The price (in USD cents) per 100 million cached prompt tokens. |
| `languageModels[].cachedPromptTokenPriceLongContext` | string | — | The price (in USD cents) per 100 million cached prompt tokens for long-context requests. |
| `languageModels[].completionTextTokenPrice` | string | — | The price (in USD cents) per 100 million text completion token. |
| `languageModels[].completionTokenPriceLongContext` | string | — | The price to charge per completions tokens if the request is a long context request. This apply to ALL the tokens of the request. The price is stored as 1/100,000,000th of a USD cent. |
| `languageModels[].searchPrice` | string | — | The price (in USD cents) per 1000 search. |
| `languageModels[].rps` | string | — | Max requests-per-second allowed for this team. |
| `languageModels[].rpm` | string | — | Max requests-per-minute if configured. |
| `languageModels[].tpm` | string | — | How many tokens-per-minute are allowed. If 0, limits are NOT applied. |
| `languageModels[].rph` | string | — | Max requests-per-hour if configured. |
| `languageModels[].rpd` | string | — | Max requests-per-day if configured. |
| `languageModels[].cluster` | string | — | Name of the cluster on which the model is available. |
| `languageModels[].maxPromptLength` | integer | — | Maximum length of the prompt/input (this includes tokens of all kinds). |
| `languageModels[].aliases` | array\<string> | — | Other names under which the model is available. |
| `languageModels[].features` | object | — | `functionCalling`, `structuredOutputs`, `reasoning` (boolean). |
| `languageModels[].algorithm` | string | — | The name of the prompting algorithm to use. |
| `languageModels[].longContextThreshold` | string | — | Threshold after which a request is considered as long context. If not set, never apply the long context prices. |
| `languageModels[].rateLimits` | object | — | `queryOffset`, `queryBaseRate`, `queryMultiplier`, `tokenOffset`, `tokenBaseRate`, `tokenMultiplier` (string). |
| `languageModels[].batchDiscountPercent` | integer | — | — |
| `languageModels[].provisionedThroughput` | object | — | Per-model Provisioned Throughput configuration: `tokensPerInputUnit` (string, conversion rate: tokens per input unit per minute), `tokensPerOutputUnit` (string, conversion rate: tokens per output unit per minute). |
| `languageModels[].tier` | integer | — | Effective integer rate-limiting tier for this team+model. |
| `embeddingModels` | array\<object> | — | Available embedding models. |
| `embeddingModels[].name` | string | — | The name under which the model is available in the API. |
| `embeddingModels[].version` | string | — | The version number of this model. Sometimes models get updated in-place (i.e. they keep their name but an updated version of the same model is deployed). |
| `embeddingModels[].inputModalities` | array\<"INVALID" \| "TEXT" \| "IMAGE" \| "AUDIO" \| "VIDEO"> | — | The kind of input modalities the model supports. |
| `embeddingModels[].promptTextTokenPrice` | string | — | The price (in USD cents) per 100 million text prompt tokens. |
| `embeddingModels[].promptImageTokenPrice` | string | — | The price (in USD cents) per 100 million image prompt tokens. |
| `embeddingModels[].rps` / `rpm` / `tpm` / `rph` / `rpd` | string | — | Same fields and descriptions as `languageModels[].rps`, `rpm`, `tpm`, `rph`, `rpd` above. |
| `embeddingModels[].cluster` | string | — | Name of the cluster on which the model is available. |
| `embeddingModels[].aliases` | array\<string> | — | Other names under which the model is available. |
| `embeddingModels[].rateLimits` | object | — | `queryOffset`, `queryBaseRate`, `queryMultiplier`, `tokenOffset`, `tokenBaseRate`, `tokenMultiplier` (string). |
| `embeddingModels[].tier` | integer | — | Effective integer rate-limiting tier for this team+model. |
| `imageGenerationModels` | array\<object> | — | Available image generation models. |
| `imageGenerationModels[].name` / `version` / `inputModalities` / `outputModalities` | — | — | Same descriptions as `languageModels[].name`, `version`, `inputModalities`, `outputModalities` above. |
| `imageGenerationModels[].imagePrice` | string | — | \[DEPRECATED] The flat price per image. Use resolution\_pricing instead. |
| `imageGenerationModels[].rps` / `rpm` / `tpm` / `rph` / `rpd` / `cluster` / `aliases` / `rateLimits` | — | — | Same fields and descriptions as for embedding models above. |
| `imageGenerationModels[].resolutionPricing` | array\<object> | — | Resolution-based pricing tiers. |
| `imageGenerationModels[].resolutionPricing[].resolution` | "IMAGE\_RESOLUTION\_UNSPECIFIED" \| "IMAGE\_RESOLUTION\_1K" \| "IMAGE\_RESOLUTION\_2K" \| "IMAGE\_RESOLUTION\_4K" | — | Image resolution options for pricing. &#x20;\- IMAGE\_RESOLUTION\_1K: ~1024x1024 &#x20;\- IMAGE\_RESOLUTION\_2K: ~2048x2048 &#x20;\- IMAGE\_RESOLUTION\_4K: ~4096x4096 |
| `imageGenerationModels[].resolutionPricing[].pricePerImage` | string | — | Price per image at this resolution (in 1/100,000,000th of a USD cent). |
| `imageGenerationModels[].pricePerInputImage` | string | — | Price per input image (in 1/100,000,000th of a USD cent). |
| `audioModels` | array\<object> | — | Available audio models. |
| `audioModels[].name` / `version` / `inputModalities` / `outputModalities` | — | — | Same descriptions as `languageModels[].name`, `version`, `inputModalities`, `outputModalities` above. |
| `audioModels[].promptTokenPrice` | string | — | The price (in USD cents) per 100 million prompt tokens. |
| `audioModels[].completionTokenPrice` | string | — | The price (in USD cents) per 100 million completion tokens. |
| `audioModels[].supportedClients` | array\<object> | — | Supported clients. For example, this is something you can pass as the query parameter to the model websocket endpoint as "?client=...". |
| `audioModels[].supportedClients[].clientName` | string | — | Short ID-like string describing this client in the API. |
| `audioModels[].supportedClients[].description` | string | — | Human readable description for this type of client. |
| `audioModels[].rps` / `rpm` / `tpm` / `rph` / `rpd` / `cluster` / `aliases` / `rateLimits` | — | — | Same fields and descriptions as for embedding models above. |
| `videoGenerationModels` | array\<object> | — | Available video generation models. |
| `videoGenerationModels[].name` / `version` / `outputModalities` | — | — | Same descriptions as `languageModels[].name`, `version`, `outputModalities` above. |
| `videoGenerationModels[].inputModalities` | array\<"INVALID" \| "TEXT" \| "IMAGE" \| "AUDIO" \| "VIDEO"> | — | The kind of input modalities the model supports (e.g. TEXT, IMAGE for image-to-video). |
| `videoGenerationModels[].rps` / `rpm` / `tpm` / `rph` / `rpd` / `cluster` / `aliases` / `rateLimits` | — | — | Same fields and descriptions as for embedding models above. |
| `videoGenerationModels[].resolutionPricing` | array\<object> | — | Resolution-based pricing tiers. |
| `videoGenerationModels[].resolutionPricing[].resolution` | "VIDEO\_RESOLUTION\_UNSPECIFIED" \| "VIDEO\_RESOLUTION\_480P" \| "VIDEO\_RESOLUTION\_720P" \| "VIDEO\_RESOLUTION\_1080P" | — | Video resolution options for pricing. |
| `videoGenerationModels[].resolutionPricing[].pricePerSecond` | string | — | Price per second of video at this resolution (in 1/100,000,000th of a USD cent). |
| `videoGenerationModels[].pricePerInputImage` | string | — | Price per input image (in 1/100,000,000th of a USD cent). |
| `videoGenerationModels[].pricePerInputVideoSecond` | string | — | Price per input video second (in 1/100,000,000th of a USD cent). |
| `clusterName` | string | — | Name of the inference cluster, e.g. 'us-east-1'. |

## Notes

- Uses `https://management-api.x.ai` with a Management API key. Model names returned here are used in ACL strings of the form `api-key:model:<model-name>` ([management-api-guide.md](https://docs.grok.com/developers/management-api-guide)).
- This differs from the inference-side listing in [models-list.md](https://docs.grok.com/developers/rest-api-reference/inference/models), which uses an inference API key.
- This is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/management/auth (retrieved 2026-12-07)

## Related

- [auth-endpoints-acl-list.md](./auth-endpoints-acl-list.md)
- [auth-api-keys-create.md](./auth-api-keys-create.md)
