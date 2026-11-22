---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/task-types
---

# Choose an embeddings task type

Task types are labels that optimize the embeddings a model generates for an intended use case, such as document retrieval, question answering, or fact verification. For example, in RAG, a question and its answer are not semantically similar; task types bring them closer in the embedding space without training your own model or using LLM-based query expansion.

## Signature / Usage

### Code retrieval (REST)

`text-embedding-005` supports `CODE_RETRIEVAL_QUERY`: embed code blocks with `RETRIEVAL_DOCUMENT` and text queries with `CODE_RETRIEVAL_QUERY`.

Adapted (not in the official docs): removed the trailing comma after the `instances` array, which made the JSON body invalid, and the URL uses `${PROJECT_ID}` (the variable that the first line sets) instead of the literal `PROJECT_ID`, double-quoted (Notes). Also added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero. The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell.

```bash
PROJECT_ID=PROJECT_ID

( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body \
-X POST \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
"https://us-central1-aiplatform.googleapis.com/v1/projects/${PROJECT_ID}/locations/us-central1/publishers/google/models/text-embedding-005:predict" -d \
$'{
  "instances": [
    {
      "task_type": "CODE_RETRIEVAL_QUERY",
      "content": "Function to add two numbers"
    }
  ]
}' )
```

### Code retrieval (Python)

Model (not in the official docs): the source's supported-model statement for `CODE_RETRIEVAL_QUERY` names `text-embedding-005` and doesn't confirm that task type for `gemini-embedding-001`, the source sample's default `MODEL_NAME`.

Adapted (not in the official docs): the two `print` calls use `embeddings[0].values` for the vector length and the first three values; the source's `len(...embeddings)` and `embeddings[:3]` count and slice the list of embeddings instead (Notes). The source only defines `embed_test`; the call `embed_test()` is added at the end, so the block runs. The default `MODEL_NAME` is `text-embedding-005` instead of the source's `gemini-embedding-001`.

```python
import os

from google import genai

# TODO (Developer) set the following environment variables.
PROJECT_ID = os.getenv("PROJECT_ID")
LOCATION_ID = os.getenv("LOCATION_ID", "us-central1")
MODEL_NAME = os.getenv("MODEL_NAME", "text-embedding-005")

QUERY_LINES = ["Retrieve a function that adds two numbers"]
CODE_RETRIEVAL_QUERY = "CODE_RETRIEVAL_QUERY"
RETRIEVAL_DOCUMENT = "RETRIEVAL_DOCUMENT"
SOURCE_CODE = [
    "def func(a, b): return a + b",
    "def func(a, b): return a - b",
    "def func(a, b): return (a ** 2 + b ** 2) ** 0.5",
]


def embed_test() -> (
    tuple[genai.types.EmbedContentResponse, genai.types.EmbedContentResponse]
):
    """Generates embeddings for source code indexing and code search queries using the Gemini API.

    Returns:
        tuple[genai.types.EmbedContentResponse, genai.types.EmbedContentResponse]: A tuple containing
        the final source code indexing response and search query embedding response.
    """
    client = genai.Client(enterprise=True, project=PROJECT_ID, location=LOCATION_ID)

    # Index Source Code
    for line in SOURCE_CODE:
        config = genai.types.EmbedContentConfig(task_type=RETRIEVAL_DOCUMENT)

        index_response = client.models.embed_content(
            model=MODEL_NAME, contents=line, config=config
        )

        print(
            f"Task: {RETRIEVAL_DOCUMENT} | "
            f"Vector length: {len(index_response.embeddings[0].values)} | "
            f"Preview: {index_response.embeddings[0].values[:3]}..."
        )

    # Embed Search Prompts
    for line in QUERY_LINES:
        config = genai.types.EmbedContentConfig(task_type=CODE_RETRIEVAL_QUERY)

        query_response = client.models.embed_content(
            model=MODEL_NAME, contents=line, config=config
        )

        print(
            f"Task: {CODE_RETRIEVAL_QUERY} | "
            f"Vector length: {len(query_response.embeddings[0].values)} | "
            f"Preview: {query_response.embeddings[0].values[:3]}..."
        )

    return index_response, query_response


embed_test()
```

## Options / Props

### Supported task types

| Task type | Description |
|---|---|
| [`CLASSIFICATION`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/task-types#classify-texts) | Used to generate embeddings that are optimized to classify texts according to preset labels |
| [`CLUSTERING`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/task-types#cluster-texts) | Used to generate embeddings that are optimized to cluster texts based on their similarities |
| [`RETRIEVAL_DOCUMENT`, `RETRIEVAL_QUERY`, `QUESTION_ANSWERING`, and `FACT_VERIFICATION`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/task-types#retrieve-information-from-texts) | Used to generate embeddings that are optimized for document search or information retrieval |
| [`CODE_RETRIEVAL_QUERY`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/task-types#code-retrieval) | Used to retrieve a code block based on a natural language query, such as *sort an array* or *reverse a linked list* . Embeddings of the code blocks are computed using `RETRIEVAL_DOCUMENT`. |
| [`SEMANTIC_SIMILARITY`](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/task-types#assess-text-similarity) | Used to generate embeddings that are optimized to assess text similarity. This is not intended for retrieval use cases. |

### Retrieval use cases (asymmetric format)

| Retrieval Use cases (Asymmetric Format) | Query task type | Document task type |
|---|---|---|
| Search Query | RETRIEVAL_QUERY | RETRIEVAL_DOCUMENT |
| Question Answering | QUESTION_ANSWERING | RETRIEVAL_DOCUMENT |
| Fact Checking | FACT_VERIFICATION | RETRIEVAL_DOCUMENT |
| Code Retrieval | CODE_RETRIEVAL_QUERY | RETRIEVAL_DOCUMENT |

### Single-input use cases (symmetric format)

| Single-input Use Cases (Symmetric Format) | Input task type |
|---|---|
| Classification | CLASSIFICATION |
| Clustering | CLUSTERING |
| Semantic Similarity (Do not use for retrieval use cases; intended for STS) | SEMANTIC_SIMILARITY |

## Notes

- Task types are supported by the following models: `text-embedding-005`, `text-multilingual-embedding-002`, `gemini-embedding-001`.
- If your use case does not match a documented one, use `RETRIEVAL_QUERY` by default.
- Embed the whole corpus once with `RETRIEVAL_DOCUMENT` and store it in a vector database; embed each user query in real time with the matching query task type.
- `QUESTION_ANSWERING`: use when all queries are expected to be proper questions. `FACT_VERIFICATION`: retrieve a document that proves or disproves a statement.
- Limitations stated at the end of the source's similarity section (kept as written, the page does not name the models): "Don't use these preview models on mission critical or production systems." "These models are available in `us-central1` only." "Batch predictions are not supported." "Customization is not supported."
- Corrected from the official docs: the REST sample's body ended with `],` before the closing brace (`"instances": [ ... ],`); the trailing comma was removed.
- Adapted from the official docs: the page's Python sample defaults to `gemini-embedding-001` while the prose says `text-embedding-005` supports `CODE_RETRIEVAL_QUERY`; the example defaults to `text-embedding-005`. Corrected from the official docs: the source's Python sample prints `len(...embeddings)` labelled "Vector length" and `embeddings[:3]` as "Preview"; `embed_content` returns `embeddings` as a list of `ContentEmbedding` objects, one per input (google-genai 3.6.1 `EmbedContentResponse.embeddings`, `ContentEmbedding.values`), so the example prints `len(...embeddings[0].values)` and `...embeddings[0].values[:3]`.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/task-types (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body`.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell.
- Adapted from the official docs: the source's Python sample defines `embed_test()` but never calls it; the example adds `embed_test()` at the end.
- Adapted from the official docs: the source's REST example sets `PROJECT_ID=PROJECT_ID` but sends the request to the literal `.../projects/PROJECT_ID/...` URL, unquoted; the example expands `${PROJECT_ID}` in a double-quoted URL.

## Related

- [get-text-embeddings.md](./get-text-embeddings.md)
- [text-embeddings-api.md](./text-embeddings-api.md)
- [embeddings.md](./embeddings.md)
