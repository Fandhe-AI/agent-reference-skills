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

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `clusterConfigs` | array\<object> | — | Contains the models accessible via the individual inference clusters. |
| `clusterConfigs[].languageModels` | array\<object> | — | Available language models. |
| `clusterConfigs[].languageModels[].name` | string | — | The name under which the model is available in the API. |
| `clusterConfigs[].languageModels[].version` | string | — | The version number of this model. Sometimes models get updated in-place (i.e. they keep their name but an updated version of the same model is deployed). |
| `clusterConfigs[].languageModels[].inputModalities` | array\<"INVALID" \| "TEXT" \| "IMAGE" \| "AUDIO" \| "VIDEO"> | — | The kind of input modalities the model supports. |
| `clusterConfigs[].languageModels[].outputModalities` | array\<"INVALID" \| "TEXT" \| "IMAGE" \| "AUDIO" \| "VIDEO"> | — | The kind of output modalities the model supports. |
| `clusterConfigs[].languageModels[].promptTextTokenPrice` | string | — | The price (in USD cents) per 100 million text prompt tokens. |
| `clusterConfigs[].languageModels[].promptImageTokenPrice` | string | — | The price (in USD cents) per 100 million image prompt tokens. |
| `clusterConfigs[].languageModels[].promptTextTokenPriceLongContext` | string | — | The price to charge per prompt-token if the request is a long context request. This apply to ALL the tokens of the request. The price is stored as 1/100,000,000th of a USD cent. |
| `clusterConfigs[].languageModels[].cachedPromptTokenPrice` | string | — | The price (in USD cents) per 100 million cached prompt tokens. |
| `clusterConfigs[].languageModels[].cachedPromptTokenPriceLongContext` | string | — | The price (in USD cents) per 100 million cached prompt tokens for long-context requests. |
| `clusterConfigs[].languageModels[].completionTextTokenPrice` | string | — | The price (in USD cents) per 100 million text completion token. |
| `clusterConfigs[].languageModels[].completionTokenPriceLongContext` | string | — | The price to charge per completions tokens if the request is a long context request. This apply to ALL the tokens of the request. The price is stored as 1/100,000,000th of a USD cent. |
| `clusterConfigs[].languageModels[].searchPrice` | string | — | The price (in USD cents) per 1000 search. |
| `clusterConfigs[].languageModels[].rps` | string | — | Max requests-per-second allowed for this team. |
| `clusterConfigs[].languageModels[].rpm` | string | — | Max requests-per-minute if configured. |
| `clusterConfigs[].languageModels[].tpm` | string | — | How many tokens-per-minute are allowed. If 0, limits are NOT applied. |
| `clusterConfigs[].languageModels[].rph` | string | — | Max requests-per-hour if configured. |
| `clusterConfigs[].languageModels[].rpd` | string | — | Max requests-per-day if configured. |
| `clusterConfigs[].languageModels[].cluster` | string | — | Name of the cluster on which the model is available. |
| `clusterConfigs[].languageModels[].maxPromptLength` | integer | — | Maximum length of the prompt/input (this includes tokens of all kinds). |
| `clusterConfigs[].languageModels[].aliases` | array\<string> | — | Other names under which the model is available. |
| `clusterConfigs[].languageModels[].features` | object | — | `functionCalling`, `structuredOutputs`, `reasoning` (boolean). |
| `clusterConfigs[].languageModels[].algorithm` | string | — | The name of the prompting algorithm to use. |
| `clusterConfigs[].languageModels[].longContextThreshold` | string | — | Threshold after which a request is considered as long context. If not set, never apply the long context prices. |
| `clusterConfigs[].languageModels[].rateLimits` | object | — | `queryOffset`, `queryBaseRate`, `queryMultiplier`, `tokenOffset`, `tokenBaseRate`, `tokenMultiplier` (string). |
| `clusterConfigs[].languageModels[].batchDiscountPercent` | integer | — | — |
| `clusterConfigs[].languageModels[].provisionedThroughput` | object | — | Per-model Provisioned Throughput configuration: `tokensPerInputUnit` (string, conversion rate: tokens per input unit per minute), `tokensPerOutputUnit` (string, conversion rate: tokens per output unit per minute). |
| `clusterConfigs[].languageModels[].tier` | integer | — | Effective integer rate-limiting tier for this team+model. |
| `clusterConfigs[].embeddingModels` | array\<object> | — | Available embedding models. |
| `clusterConfigs[].embeddingModels[].name` | string | — | The name under which the model is available in the API. |
| `clusterConfigs[].embeddingModels[].version` | string | — | The version number of this model. Sometimes models get updated in-place (i.e. they keep their name but an updated version of the same model is deployed). |
| `clusterConfigs[].embeddingModels[].inputModalities` | array\<"INVALID" \| "TEXT" \| "IMAGE" \| "AUDIO" \| "VIDEO"> | — | The kind of input modalities the model supports. |
| `clusterConfigs[].embeddingModels[].promptTextTokenPrice` | string | — | The price (in USD cents) per 100 million text prompt tokens. |
| `clusterConfigs[].embeddingModels[].promptImageTokenPrice` | string | — | The price (in USD cents) per 100 million image prompt tokens. |
| `clusterConfigs[].embeddingModels[].rps` / `rpm` / `tpm` / `rph` / `rpd` | string | — | Same fields and descriptions as `languageModels[].rps`, `rpm`, `tpm`, `rph`, `rpd` above. |
| `clusterConfigs[].embeddingModels[].cluster` | string | — | Name of the cluster on which the model is available. |
| `clusterConfigs[].embeddingModels[].aliases` | array\<string> | — | Other names under which the model is available. |
| `clusterConfigs[].embeddingModels[].rateLimits` | object | — | `queryOffset`, `queryBaseRate`, `queryMultiplier`, `tokenOffset`, `tokenBaseRate`, `tokenMultiplier` (string). |
| `clusterConfigs[].embeddingModels[].tier` | integer | — | Effective integer rate-limiting tier for this team+model. |
| `clusterConfigs[].imageGenerationModels` | array\<object> | — | Available image generation models. |
| `clusterConfigs[].imageGenerationModels[].name` / `version` / `inputModalities` / `outputModalities` | — | — | Same descriptions as `languageModels[].name`, `version`, `inputModalities`, `outputModalities` above. |
| `clusterConfigs[].imageGenerationModels[].imagePrice` | string | — | [DEPRECATED] The flat price per image. Use resolution_pricing instead. |
| `clusterConfigs[].imageGenerationModels[].rps` / `rpm` / `tpm` / `rph` / `rpd` / `cluster` / `aliases` / `rateLimits` | — | — | Same fields and descriptions as for embedding models above. |
| `clusterConfigs[].imageGenerationModels[].resolutionPricing` | array\<object> | — | Resolution-based pricing tiers. |
| `clusterConfigs[].imageGenerationModels[].resolutionPricing[].resolution` | "IMAGE_RESOLUTION_UNSPECIFIED" \| "IMAGE_RESOLUTION_1K" \| "IMAGE_RESOLUTION_2K" \| "IMAGE_RESOLUTION_4K" | — | Image resolution options for pricing. - IMAGE_RESOLUTION_1K: ~1024x1024 - IMAGE_RESOLUTION_2K: ~2048x2048 - IMAGE_RESOLUTION_4K: ~4096x4096 |
| `clusterConfigs[].imageGenerationModels[].resolutionPricing[].pricePerImage` | string | — | Price per image at this resolution (in 1/100,000,000th of a USD cent). |
| `clusterConfigs[].imageGenerationModels[].pricePerInputImage` | string | — | Price per input image (in 1/100,000,000th of a USD cent). |
| `clusterConfigs[].audioModels` | array\<object> | — | Available audio models. |
| `clusterConfigs[].audioModels[].name` / `version` / `inputModalities` / `outputModalities` | — | — | Same descriptions as `languageModels[].name`, `version`, `inputModalities`, `outputModalities` above. |
| `clusterConfigs[].audioModels[].promptTokenPrice` | string | — | The price (in USD cents) per 100 million prompt tokens. |
| `clusterConfigs[].audioModels[].completionTokenPrice` | string | — | The price (in USD cents) per 100 million completion tokens. |
| `clusterConfigs[].audioModels[].supportedClients` | array\<object> | — | Supported clients. For example, this is something you can pass as the query parameter to the model websocket endpoint as "?client=...". |
| `clusterConfigs[].audioModels[].supportedClients[].clientName` | string | — | Short ID-like string describing this client in the API. |
| `clusterConfigs[].audioModels[].supportedClients[].description` | string | — | Human readable description for this type of client. |
| `clusterConfigs[].audioModels[].rps` / `rpm` / `tpm` / `rph` / `rpd` / `cluster` / `aliases` / `rateLimits` | — | — | Same fields and descriptions as for embedding models above. |
| `clusterConfigs[].videoGenerationModels` | array\<object> | — | Available video generation models. |
| `clusterConfigs[].videoGenerationModels[].name` / `version` / `outputModalities` | — | — | Same descriptions as `languageModels[].name`, `version`, `outputModalities` above. |
| `clusterConfigs[].videoGenerationModels[].inputModalities` | array\<"INVALID" \| "TEXT" \| "IMAGE" \| "AUDIO" \| "VIDEO"> | — | The kind of input modalities the model supports (e.g. TEXT, IMAGE for image-to-video). |
| `clusterConfigs[].videoGenerationModels[].rps` / `rpm` / `tpm` / `rph` / `rpd` / `cluster` / `aliases` / `rateLimits` | — | — | Same fields and descriptions as for embedding models above. |
| `clusterConfigs[].videoGenerationModels[].resolutionPricing` | array\<object> | — | Resolution-based pricing tiers. |
| `clusterConfigs[].videoGenerationModels[].resolutionPricing[].resolution` | "VIDEO_RESOLUTION_UNSPECIFIED" \| "VIDEO_RESOLUTION_480P" \| "VIDEO_RESOLUTION_720P" \| "VIDEO_RESOLUTION_1080P" | — | Video resolution options for pricing. |
| `clusterConfigs[].videoGenerationModels[].resolutionPricing[].pricePerSecond` | string | — | Price per second of video at this resolution (in 1/100,000,000th of a USD cent). |
| `clusterConfigs[].videoGenerationModels[].pricePerInputImage` | string | — | Price per input image (in 1/100,000,000th of a USD cent). |
| `clusterConfigs[].videoGenerationModels[].pricePerInputVideoSecond` | string | — | Price per input video second (in 1/100,000,000th of a USD cent). |
| `clusterConfigs[].clusterName` | string | — | Name of the inference cluster, e.g. 'us-east-1'. |

## Notes

- Uses `https://management-api.x.ai` with a Management API key. Model names returned here are used in ACL strings of the form `api-key:model:<model-name>` ([management-api-guide.md](https://docs.grok.com/developers/management-api-guide)).
- This differs from the inference-side listing in [models-list.md](https://docs.grok.com/developers/rest-api-reference/inference/models), which uses an inference API key.
- This is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/management/auth (retrieved 2026-12-07)

## Related

- [auth-endpoints-acl-list.md](./auth-endpoints-acl-list.md)
- [auth-api-keys-create.md](./auth-api-keys-create.md)
