---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/text-embeddings-api
---

# Text embeddings API reference

The Text embeddings API converts textual data into numerical vectors that capture semantic meaning and context. Call the publisher model `:predict` method with `instances` and `parameters`.

## Signature / Usage

### Request body

Adapted (not in the official docs): removed the trailing comma after the single instance object, which made the JSON invalid.

```json
{
  "instances": [
    {
      "task_type": "RETRIEVAL_DOCUMENT",
      "title": "document title",
      "content": "I would like embeddings for this text!"
    }
  ]
}
```

### Response body

```text
{
  "predictions": [
    {
      "embeddings": {
        "statistics": {
          "truncated": boolean,
          "token_count": integer
        },
        "values": [ number ]
      }
    }
  ]
}
```

### Embed a text string (REST)

Request URL (replace `PROJECT_ID`; save the body as `request.json`):

```text
POST https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/gemini-embedding-001:predict
```

Adapted (not in the official docs): added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero instead of looking like success. The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X POST \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/gemini-embedding-001:predict" )
```

### Embed a text string (Python)

Before you run this example (not in the official docs for this page): `genai.Client()` connects to Agent Platform only when the environment selects it. Set `GOOGLE_GENAI_USE_ENTERPRISE=True`, `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION`, as the official SDK setup does ("Set environment variables to use the Google Gen AI SDK with Vertex AI", https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/sdks/overview; sdks-overview.md in overview-setup-sdk), and set up Application Default Credentials, for example with `gcloud auth application-default login` in a local shell (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/gcp-auth). The google-genai 3.6.1 `Client` docstring says Agent Platform users can define "`GOOGLE_GENAI_USE_ENTERPRISE=true`, `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` environment variables"; the SDK also reads the older `GOOGLE_GENAI_USE_VERTEXAI`.

Adapted (not in the official docs): the source sends three texts in one request; this example sends one, because the source says "For `gemini-embedding-001`, each request can only include a single input text" (Notes). The example response comments are the source's.

```python
from google import genai
from google.genai.types import EmbedContentConfig

client = genai.Client()
response = client.models.embed_content(
    model="gemini-embedding-001",
    contents=[
        "How do I get a driver's license/learner's permit?",
    ],
    config=EmbedContentConfig(
        task_type="RETRIEVAL_DOCUMENT",  # Optional
        output_dimensionality=3072,  # Optional
        title="Driver's License",  # Optional
    ),
)
print(response)
# Example response:
# embeddings=[ContentEmbedding(values=[-0.06302902102470398, 0.00928034819662571, 0.014716853387653828, -0.028747491538524628, ... ],
# statistics=ContentEmbeddingStatistics(truncated=False, token_count=13.0))]
# metadata=EmbedContentMetadata(billable_character_count=112)
```

## Options / Props

### Supported models

| Model name | Description | Output Dimensions | Max sequence length | Supported text languages |
|---|---|---|---|---|
| `gemini-embedding-001` | State-of-the-art performance across English, multilingual and code tasks. It unifies the previously specialized models like `text-embedding-005` and `text-multilingual-embedding-002` and achieves better performance in their respective domains. Read our [Tech Report](https://deepmind.google/research/publications/157741/) for more detail. | up to 3072 | 2048 tokens | [Supported text languages](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/text-embeddings-api#supported_text_languages) |
| `gemini-embedding-2` | Best for embedding long strings, including multilingual and unstructured data. Supports a mix of text, images, audio, video, and PDF files. | up to 3072 | 8192 tokens | [Supported text languages](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/text-embeddings-api#supported_text_languages) |
| `text-embedding-005` | Specialized in English and code tasks. | up to 768 | 2048 tokens | English |
| `text-multilingual-embedding-002` | Specialized in multilingual tasks. | up to 768 | 2048 tokens | [Supported text languages](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/text-embeddings-api#supported_text_languages) |

### Top-level fields

| Field | Description |
|---|---|
| `instances` | A list of objects containing the following fields: - **`content`** - **`title`** (optional) - **`task_type`** (optional) |
| `parameters` | An object containing the following fields: - **`autoTruncate`** (optional) - **`outputDimensionality`** (optional) |

### `instance` fields

| Field | Description |
|---|---|
| `content` | `string` The text that you want to generate embeddings for. |
| `task_type` | Optional: `string` Used to convey intended downstream application to help the model produce better embeddings. If left blank, the default used is `RETRIEVAL_QUERY`. - `RETRIEVAL_QUERY` - `RETRIEVAL_DOCUMENT` - `SEMANTIC_SIMILARITY` - `CLASSIFICATION` - `CLUSTERING` - `QUESTION_ANSWERING` - `FACT_VERIFICATION` - `CODE_RETRIEVAL_QUERY` For more information about task types, see [Choose an embeddings task type](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/task-types). |
| `title` | Optional: `string` Used to help the model produce better embeddings. Only valid with `task_type=RETRIEVAL_DOCUMENT`. |

### `task_type` values

| `task_type` | Description |
|---|---|
| `RETRIEVAL_QUERY` | Specifies the given text is a query in a search or retrieval setting. Use RETRIEVAL_DOCUMENT for the document side. |
| `RETRIEVAL_DOCUMENT` | Specifies the given text is a document in a search or retrieval setting. |
| `SEMANTIC_SIMILARITY` | Specifies the given text is used for Semantic Textual Similarity (STS). |
| `CLASSIFICATION` | Specifies that the embedding is used for classification. |
| `CLUSTERING` | Specifies that the embedding is used for clustering. |
| `QUESTION_ANSWERING` | Specifies that the query embedding is used for answering questions. Use RETRIEVAL_DOCUMENT for the document side. |
| `FACT_VERIFICATION` | Specifies that the query embedding is used for fact verification. Use RETRIEVAL_DOCUMENT for the document side. |
| `CODE_RETRIEVAL_QUERY` | Specifies that the query embedding is used for code retrieval for Java and Python. Use RETRIEVAL_DOCUMENT for the document side. |

### `parameters` fields

| Field | Description |
|---|---|
| `autoTruncate` | Optional: `bool` When set to true, input text will be truncated. When set to false, an error is returned if the input text is longer than the maximum length supported by the model. Defaults to true. |
| `outputDimensionality` | Optional: `int` Used to specify output embedding size. If set, output embeddings will be truncated to the size specified. |

### Response elements

| Field | Description |
|---|---|
| `predictions` | A list of objects with the following fields: - **`embeddings`**: The result generated from input text. Contains the following fields: - **`values`** - **`statistics`** |

### `embeddings` fields

| Field | Description |
|---|---|
| `values` | A list of `float`s. The `values` field contains a numerical encoding (embedding vector) of the semantic content present in the given input text. |
| `statistics` | The statistics computed from the input text. Contains: - **`truncated`**: Indicates whether the input text was truncated due to being longer than the maximum number of tokens allowed by the model. - **`token_count`**: Number of tokens of the input text. |

## Notes

- Deprecated: the Agent Platform deprecations page lists "Generative AI module in the Vertex AI SDK" with deprecation date June 24, 2025 and removal date June 24, 2026; use the Google Gen AI SDK instead (https://docs.cloud.google.com/vertex-ai/generative-ai/docs/deprecations, retrieved 2026-11-21). The source's "Syntax" section shows a Python call with `vertexai.language_models.TextEmbeddingModel` (and `PROJECT_ID = PROJECT_ID` placeholders and `...` elisions), so it is not reproduced here.
- Supported text languages: "All text embedding models support and have been evaluated on English-language text. The `text-multilingual-embedding-002` model additionally supports and has been evaluated on the following languages:"
  - Evaluated languages (`text-multilingual-embedding-002`): Arabic (ar), Bengali (bn), English (en), Spanish (es), German (de), Persian (fa), Finnish (fi), French (fr), Hindi (hi), Indonesian (id), Japanese (ja), Korean (ko), Russian (ru), Swahili (sw), Telugu (te), Thai (th), Yoruba (yo), Chinese (zh)
  - Supported languages (`text-multilingual-embedding-002`): Afrikaans, Albanian, Amharic, Arabic, Armenian, Azerbaijani, Basque, Belarusiasn, Bengali, Bulgarian, Burmese, Catalan, Cebuano, Chichewa, Chinese, Corsican, Czech, Danish, Dutch, English, Esperanto, Estonian, Filipino, Finnish, French, Galician, Georgian, German, Greek, Gujarati, Haitian Creole, Hausa, Hawaiian, Hebrew, Hindi, Hmong, Hungarian, Icelandic, Igbo, Indonesian, Irish, Italian, Japanese, Javanese, Kannada, Kazakh, Khmer, Korean, Kurdish, Kyrgyz, Lao, Latin, Latvian, Lithuanian, Luxembourgish, Macedonian, Malagasy, Malay, Malayalam, Maltese, Maori, Marathi, Mongolian, Nepali, Norwegian, Pashto, Persian, Polish, Portuguese, Punjabi, Romanian, Russian, Samoan, Scottish Gaelic, Serbian, Shona, Sindhi, Sinhala, Slovak, Slovenian, Somali, Sotho, Spanish, Sundanese, Swahili, Swedish, Tajik, Tamil, Telugu, Thai, Turkish, Ukrainian, Urdu, Uzbek, Vietnamese, Welsh, West Frisian, Xhosa, Yiddish, Yoruba, Zulu
  - `gemini-embedding-001` supports: Arabic, Bengali, Bulgarian, Chinese (Simplified and Traditional), Croatian, Czech, Danish, Dutch, English, Estonian, Finnish, French, German, Greek, Hebrew, Hindi, Hungarian, Indonesian, Italian, Japanese, Korean, Latvian, Lithuanian, Norwegian, Polish, Portuguese, Romanian, Russian, Serbian, Slovak, Slovenian, Spanish, Swahili, Swedish, Thai, Turkish, Ukrainian, Vietnamese, Afrikaans, Amharic, Assamese, Azerbaijani, Belarusian, Bosnian, Catalan, Cebuano, Corsican, Welsh, Dhivehi, Esperanto, Basque, Persian, Filipino (Tagalog), Frisian, Irish, Scots Gaelic, Galician, Gujarati, Hausa, Hawaiian, Hmong, Haitian Creole, Armenian, Igbo, Icelandic, Javanese, Georgian, Kazakh, Khmer, Kannada, Krio, Kurdish, Kyrgyz, Latin, Luxembourgish, Lao, Malagasy, Maori, Macedonian, Malayalam, Mongolian, Meiteilon (Manipuri), Marathi, Malay, Maltese, Myanmar (Burmese), Nepali, Nyanja (Chichewa), Odia (Oriya), Punjabi, Pashto, Sindhi, Sinhala (Sinhalese), Samoan, Shona, Somali, Albanian, Sesotho, Sundanese, Tamil, Telugu, Tajik, Uyghur, Urdu, Uzbek, Xhosa, Yiddish, Yoruba, Zulu
- Model versions: the source says "To use a current stable model, specify the model version number, for example `gemini-embedding-001`." and calls a model without one "merely a legacy pointer to another model" (see also https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions). Not in the official docs: it doesn't say which IDs that covers, so use the IDs in the Supported models table as written (`gemini-embedding-001`, `gemini-embedding-2`, `text-embedding-005`, `text-multilingual-embedding-002`); whether `gemini-embedding-2` is a fixed version is not settled.
- Corrected from the official docs: the request body example ended with `},` before `]` (trailing comma); removed. The response body is shown as `text` because it contains type placeholders.
- Limits for the REST example, the source's general statement: "five texts of up to 2,048 tokens per text for all models except `textembedding-gecko@001`" (3072 tokens for it) (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas#text-embedding-limits).
- Confirmed per-model limits: `gemini-embedding-001`, "For `gemini-embedding-001`, each request can only include a single input text", and a max sequence length of "2048 tokens"; `gemini-embedding-2`, a max sequence length of "8192 tokens"; `text-embedding-005` and `text-multilingual-embedding-002`, "2048 tokens" (Supported models table).
- Source inconsistency, kept as written: the general statement (five texts of up to 2,048 tokens) conflicts with the per-model limits above (one text for `gemini-embedding-001`, 8192 tokens for `gemini-embedding-2`); use the per-model limits.
- Limit scope (not in the official docs): input limits are confirmed only per model as listed: for `gemini-embedding-001`, "each request can only include a single input text", and `gemini-embedding-2` has a max sequence length of 8192 tokens (Supported models table). The source does not state which models or API the 250-text and 2,048-token figures apply to, so don't use them as a general input-validation rule.
- The `SEMANTIC_SIMILARITY` type is not intended for retrieval use cases; use `RETRIEVAL_DOCUMENT`, `RETRIEVAL_QUERY`, `QUESTION_ANSWERING`, and `FACT_VERIFICATION`.
- Omitted: the source also shows curl syntax with `...` elisions, PowerShell, Go, Java and Node.js (Prediction Service client) examples.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/text-embeddings-api (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body`.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell.
- Adapted from the official docs: the source's Python example sends three texts to `gemini-embedding-001` in one `embed_content` call; the example sends one, as the REST limits on this page require for that model.
- `task_type` and `title` work as described in [task-types.md](./task-types.md); for `gemini-embedding-2` the source says it "expects the task type and title to be inlined directly within the prompt text" and that `task_type` or `title` inside `embed_content_config` "are silently ignored" (batch-prediction-genai-embeddings.md).

## Related

- [get-text-embeddings.md](./get-text-embeddings.md)
- [task-types.md](./task-types.md)
- [batch-prediction-genai-embeddings.md](./batch-prediction-genai-embeddings.md)
