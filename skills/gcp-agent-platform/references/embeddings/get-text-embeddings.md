---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings
---

# Get text embeddings

Create text embeddings with the Agent Platform text embeddings API (REST `:predict`) or the Google Gen AI SDK. Dense vectors capture meaning rather than word matches. The source says "The vectors are normalized, so you can use cosine similarity, dot product, or Euclidean distance to provide the same similarity rankings." This holds only for unit-normalized vectors: when `output_dimensionality` is below the model's full size (for example under 3072 for `gemini-embedding-001`), L2-normalize the vectors or use cosine similarity (not in the official docs).

## Signature / Usage

Before you run the Python or Node.js example (not in the official docs for this page): the Gen AI SDK connects to Agent Platform only when you select it (`GOOGLE_GENAI_USE_ENTERPRISE=True` in Python, `vertexai: true` in the Node.js sample). Set `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` (`global` only if data residency allows worldwide routing), as the official SDK setup does (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/sdks/overview), and set up Application Default Credentials, for example with `gcloud auth application-default login` (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/gcp-auth).

### Python (Google Gen AI SDK)

```bash
pip install --upgrade google-genai
```

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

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

### Node.js

```bash
npm install @google/genai
```

Adapted (not in the official docs): the source sends three texts in one request; this example sends one, because the source says "For `gemini-embedding-001`, each request can only include a single input text" (Notes). The example response comments are the source's. The source only defines `generateEmbeddingsForRetrieval`; the call `generateEmbeddingsForRetrieval();` is added at the end, so the block sends the request when run.

```javascript
const {GoogleGenAI} = require('@google/genai');

const GOOGLE_CLOUD_PROJECT = process.env.GOOGLE_CLOUD_PROJECT;

async function generateEmbeddingsForRetrieval(
  projectId = GOOGLE_CLOUD_PROJECT
) {
  const client = new GoogleGenAI({
    vertexai: true,
    project: projectId,
  });

  const prompt = [
    "How do I get a driver's license/learner's permit?",
  ];

  const response = await client.models.embedContent({
    model: 'gemini-embedding-001',
    contents: prompt,
    config: {
      taskType: 'RETRIEVAL_DOCUMENT', // Optional
      outputDimensionality: 3072, // Optional
      title: "Driver's License", // Optional
    },
  });

  console.log(response);

  // Example response:
  //  embeddings=[ContentEmbedding(values=[-0.06302902102470398, 0.00928034819662571, 0.014716853387653828, -0.028747491538524628, ... ],
  //  statistics=ContentEmbeddingStatistics(truncated=False, token_count=13.0))]
  //  metadata=EmbedContentMetadata(billable_character_count=112)

  return response;
}

generateEmbeddingsForRetrieval();
```

### REST

Request URL (replace `PROJECT_ID`):

```text
POST https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/gemini-embedding-001:predict
```

Request body (`TEXT` is your input text, `AUTO_TRUNCATE` is `true` or `false`; the placeholders are not valid JSON until replaced):

```text
{
  "instances": [
    { "content": "TEXT"}
  ],
  "parameters": { 
    "autoTruncate": AUTO_TRUNCATE 
  }
}
```

Save the body as `request.json`, then:

Adapted (not in the official docs): added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero instead of looking like success. The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X POST \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/gemini-embedding-001:predict" )
```

Response (`values` truncated to save space):

```text
{
  "predictions": [
    {
      "embeddings": {
        "statistics": {
          "truncated": false,
          "token_count": 6
        },
        "values": [ ... ]
      }
    }
  ]
}
```

## Options / Props

### Google models

| Model name | Description | Output Dimensions | Max sequence length | Supported text languages |
|---|---|---|---|---|
| `gemini-embedding-001` | State-of-the-art performance across English, multilingual and code tasks. It unifies the previously specialized models like `text-embedding-005` and `text-multilingual-embedding-002` and achieves better performance in their respective domains. Read our [Tech Report](https://deepmind.google/research/publications/157741/) for more detail. | up to 3072 | 2048 tokens | [Supported text languages](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/text-embeddings-api#supported_text_languages) |
| `gemini-embedding-2` | Best for embedding long strings, including multilingual and unstructured data. Supports a mix of text, images, audio, video, and PDF files. | up to 3072 | 8192 tokens | [Supported text languages](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/text-embeddings-api#supported_text_languages) |
| `text-embedding-005` | Specialized in English and code tasks. | up to 768 | 2048 tokens | English |
| `text-multilingual-embedding-002` | Specialized in multilingual tasks. | up to 768 | 2048 tokens | [Supported text languages](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/text-embeddings-api#supported_text_languages) |

## Notes

- API limits (from the source; the source does not say which models or API the 250-text limit applies to, and for `gemini-embedding-001` the source's REST replacement list allows only one input text per request (see the contradiction item below), so the 250-text limit does not hold for that model; not in the official docs): "For each request, you're limited to 250 input texts. The API has a maximum input token limit of 20,000. Inputs exceeding this limit result in a 400 error. Each individual input text is further limited to 2048 tokens; any excess is silently truncated. You can also disable silent truncation by setting `autoTruncate` to `false`."
- Limit scope (not in the official docs): input limits are confirmed only per model as listed: for `gemini-embedding-001`, "each request can only include a single input text", and `gemini-embedding-2` has a max sequence length of 8192 tokens (Supported models table). The source does not state which models or API the 250-text and 2,048-token figures apply to, so don't use them as a general input-validation rule.
- Embedding dimension: the source says "All models produce a full-length embedding vector by default. For `gemini-embedding-001`, this vector has 3072 dimensions, and other models produce 768-dimensional vectors." The Supported models table gives the maximum as up to 3072 for `gemini-embedding-001` and `gemini-embedding-2` and up to 768 for `text-embedding-005` and `text-multilingual-embedding-002`, but a maximum isn't the default and the source doesn't state `gemini-embedding-2`'s default, so set `output_dimensionality` explicitly if you need a fixed dimension (not in the official docs); `output_dimensionality` controls the size of the output vector, and a smaller value "can save storage space and increase computational efficiency for downstream applications, while sacrificing little in terms of quality."
- `AUTO_TRUNCATE`: "If set to `false`, text that exceeds the token limit causes the request to fail. The default value is `true`." For `task_type` and `title`, see [task-types.md](./task-types.md).
- Contradiction in the source, kept as written: the REST replacement list says "five texts of up to 2,048 tokens per text for all models except `textembedding-gecko@001`" (3072 tokens for `textembedding-gecko@001`) and "For `gemini-embedding-001`, each request can only include a single input text", while the API limits above say 250 input texts per request and the source's Python / Node.js samples send three texts to `gemini-embedding-001`; the samples here send one text (Adapted). See https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/quotas#text-embedding-limits.
- The source's SDK examples use the Google Gen AI SDK against Agent Platform (Application Default Credentials, `GOOGLE_GENAI_USE_ENTERPRISE`); Gemini Developer API keys (aistudio.google.com) are covered by the `google-gemini-api` skill.
- Vertex AI is now called Gemini Enterprise Agent Platform; the REST host stays `aiplatform.googleapis.com`.
- Omitted: the source also shows Go, Java, PowerShell, an "Example curl command" (omitted because its JSON body ends with a trailing comma, which is invalid JSON), and a Colab notebook link.
- Vector databases: after generating embeddings, add them to a vector database such as Vector Search (https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/overview).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body`.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell.
- Adapted from the official docs: the source's Node.js sample defines `async function generateEmbeddingsForRetrieval(...)` but never calls it; the example adds `generateEmbeddingsForRetrieval();` at the end.

## Related

- [task-types.md](./task-types.md)
- [text-embeddings-api.md](./text-embeddings-api.md)
- [batch-prediction-genai-embeddings.md](./batch-prediction-genai-embeddings.md)
- [embeddings.md](./embeddings.md)
