---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-quickstart
---

# RAG Engine quickstart (Python)

Create a RAG corpus, import files from Cloud Storage, retrieve contexts directly, and generate a response with a RAG retrieval tool. By default, a RAG corpus uses `RagManagedDb` in Spanner mode; Serverless mode defaults to Managed Vector Search 2.0 ([deployment-modes.md](./deployment-modes.md)). VPC Service Controls and CMEK (Spanner mode only) are supported; data residency and AXT security controls aren't.

## Signature / Usage

### Required role

The source says "Grant roles to your user account." and lists one role, `roles/aiplatform.user`. Not in the official docs: this page does not grant the role; the source's `gcloud projects add-iam-policy-binding` step grants it on the whole project, and the grant stays until it is removed, so have the project's administrator grant and revoke it (the command is in the gcp-foundation skill). Not in the official docs: imported files are read by the corpus project's Vertex RAG Data Service Agent, `service-PROJECT_NUMBER@gcp-sa-vertex-rag.iam.gserviceaccount.com` (https://docs.cloud.google.com/iam/docs/service-agents), whose role `roles/aiplatform.ragServiceAgent` is "used by Vertex RAG to access user imported data, Vertex AI, Document AI processors, and Vector Search in the project" and includes `storage.objects.get` and `storage.objects.list` (https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform); for a bucket in another project, that agent needs those read permissions on the bucket, and the official pages name no role to grant for it.

### Create a corpus, import files, retrieve and generate

Requires ADC (gcp-auth.md in overview-setup-sdk). In the default Spanner mode, "Customers will be charged for the use of a Google-managed Spanner instance" that RAG Engine provisions ([use-ragmanageddb-with-rag.md](./use-ragmanageddb-with-rag.md)). The example creates a corpus; delete it when done (`delete` in [manage-your-rag-corpus.md](./manage-your-rag-corpus.md)). The example prints the corpus name after creating it; if a later step fails, delete that corpus. Not in the official docs: if `create_corpus` raises `TimeoutError`, check the operation it names or list the corpora before running the example again. Not in the official docs: a corpus that has files is deleted only with `force=true` ("Otherwise, the request will only work if the RagCorpus has no RagFiles.", REST `ragCorpora.delete`, Discovery `aiplatform.v1` and `aiplatform.v1beta1`), which `client.rag.delete_corpus` in google-cloud-agentplatform 2.10.0 does not take, and the REST delete returns an operation to poll. Not in the official docs: this does not stop Spanner-mode billing; the `Unprovisioned` tier does, but "immediately deletes the dedicated Spanner instance and all RAG data in it" ([deployment-modes.md](./deployment-modes.md)), so use it only in a dedicated test project.

Adapted (not in the official docs): the four variable lines under `# TODO(developer): Update and un-comment below lines` were un-commented as that comment instructs, keeping the source's example values; replace them with your own values. `rag_corpus.name` is printed after `create_corpus`. The example prints the `import_files` file counts and stops unless at least one file was imported and none failed; before `print(response.text)` it stops if the prompt was blocked, the first candidate lacks `content` or `finish_reason` `STOP`, `response.text` is empty, or no `grounding_chunks` entry has `retrieved_context`, which only checks that context was retrieved, not that it supports the answer (Notes). `print(response)` after `retrieve_contexts` is written to print only the number of contexts, so no retrieved text is printed (Notes). The comment's `rag.list_files()` is written as `client.rag.list_files(name=rag_corpus.name)`, because this example has no `rag` module (Notes).

```python
import agentplatform

from agentplatform import types
from google import genai
from google.genai import types as genai_types

# Create a RAG Corpus, Import Files, and Generate a response

# TODO(developer): Update and un-comment below lines
PROJECT_ID = "your-project-id"
MODEL_ID = "gemini-3.8-flash"
display_name = "test_corpus"
gcs_path = "gs://my_bucket/my_files_dir/*"

# Initialize Agent Platform client once per session.
# See https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview#supported-regions
client = agentplatform.Client(project=PROJECT_ID, location="us-east5")

# Configure embedding model, for example "text-embedding-005".
embedding_model_config = types.RagEmbeddingModelConfig(
    vertex_prediction_endpoint=types.RagEmbeddingModelConfigVertexPredictionEndpoint(
        endpoint="publishers/google/models/text-embedding-005"
    ),
)

# Create RagCorpus
rag_corpus = client.rag.create_corpus(
    rag_corpus=types.RagCorpus(
        display_name=display_name,
        rag_vector_db_config=types.RagVectorDbConfig(
            rag_embedding_model_config=embedding_model_config
        )
    )
)
print(rag_corpus.name)

# Import Files to the RagCorpus
import_response = client.rag.import_files(
    name=rag_corpus.name,
    import_config=types.ImportRagFilesConfig(
        gcs_source=genai_types.GcsSource(uris=[gcs_path]),
        rag_file_transformation_config=types.RagFileTransformationConfig(
            rag_file_chunking_config=types.RagFileChunkingConfig(
                chunk_size=512,
                chunk_overlap=100,
            )
        ),  # optional
        max_embedding_requests_per_min=1000,  # optional
    ),
)
imported = (import_response.imported_rag_files_count or 0) if import_response else 0
failed = (import_response.failed_rag_files_count or 0) if import_response else 0
skipped = (import_response.skipped_rag_files_count or 0) if import_response else 0
print(f"imported={imported} failed={failed} skipped={skipped}")
if imported == 0 or failed > 0:
    raise SystemExit(f"{rag_corpus.name}: import incomplete")

# Direct context retrieval
rag_retrieval_config = genai_types.RagRetrievalConfig(
    top_k=3,  # Optional
    filter=genai_types.RagRetrievalConfigFilter(
        vector_distance_threshold=0.5
    ),  # Optional
)
response = client.rag.retrieve_contexts(
    vertex_rag_store=genai_types.VertexRagStore(
        rag_resources=[
            genai_types.VertexRagStoreRagResource(
                rag_corpus=rag_corpus.name,
            )
        ],
    ),
    query=types.RagQuery(
        text="What is RAG and why it is helpful?",
        rag_retrieval_config=rag_retrieval_config,
    ),
)
print(len(response.contexts.contexts or []) if response.contexts else 0)

# Enhance generation
# Create a RAG retrieval tool
rag_retrieval_tool = genai_types.Tool(
    retrieval=genai_types.Retrieval(
        vertex_rag_store=genai_types.VertexRagStore(
            rag_resources=[
                genai_types.VertexRagStoreRagResource(
                    rag_corpus=rag_corpus.name,
                    # Optional: supply IDs from `client.rag.list_files(name=rag_corpus.name)`.
                    # rag_file_ids=["rag-file-1", "rag-file-2", ...],
                )
            ],
            rag_retrieval_config=rag_retrieval_config,
        ),
    )
)

# Call generate_content with the tool using the GenAI SDK

# Create a GenAI SDK client
genai_client = genai.Client(vertexai=True, project=PROJECT_ID, location="global")

response = genai_client.models.generate_content(
    model=MODEL_ID,
    contents="What is RAG and why it is helpful?",
    config=genai_types.GenerateContentConfig(
        tools=[rag_retrieval_tool]
    )
)
if response.prompt_feedback and response.prompt_feedback.block_reason:
    raise SystemExit(f"prompt blocked: {response.prompt_feedback.block_reason}")
candidate = response.candidates[0] if response.candidates else None
if not candidate or not candidate.content or candidate.finish_reason != "STOP":
    raise SystemExit(f"no complete answer: {candidate.finish_reason if candidate else None}")
if not response.text:
    raise SystemExit("no answer text")
gm = candidate.grounding_metadata
chunks = [g.retrieved_context for g in (gm and gm.grounding_chunks) or [] if g.retrieved_context]
if not chunks:
    raise SystemExit("no context retrieved from the corpus")
print([c.uri or c.title for c in chunks])
print(response.text)
# Example response:
#   RAG stands for Retrieval-Augmented Generation.
#   It's a technique used in AI to enhance the quality of responses
# ...
```

## Notes

- Adapted from the official docs: the source discards the return value of `client.rag.import_files`. In google-cloud-agentplatform 2.10.0 it waits for the operation (`await_operation`, default `timeout_seconds` 300, raising `TimeoutError`), raises `RuntimeError` on an operation `error`, and returns `ImportRagFilesResponse` (`imported_rag_files_count`, `failed_rag_files_count`, `skipped_rag_files_count`, `partial_failures_gcs_path`, `partial_failures_bigquery_table`, all `Optional`), so per-file failures do not raise.
- Corrected from the official docs: the comment ``# Optional: supply IDs from `rag.list_files()`.`` names `rag`, which this example does not import; google-cloud-agentplatform 2.10.0 has `client.rag.list_files(*, name, config=None)`, which returns one page as `ListRagFilesResponse` (`rag_files`, `next_page_token`; pass `config={"page_token": ...}` for the next page), and a file's ID is the last segment of its `name` (`.../ragFiles/RAG_FILE_ID`); the REST form is List RAG files (`ragFiles.list`) in [manage-your-rag-corpus.md](./manage-your-rag-corpus.md).
- Adapted from the official docs: added `print(rag_corpus.name)` after `create_corpus`, so the corpus to delete is known if a later step raises.
- Adapted from the official docs: the source prints `response.text` unchecked; the example checks `prompt_feedback.block_reason`, then that the first candidate has `content` and `finish_reason` `STOP`, before `print(response.text)` (google-genai 3.6.1 types these fields as optional; `FinishReason` is a string enum), and that `response.text` is not empty (it skips parts with `thought` set and is `None` if no other part has text, `types.py`), then stops unless a `grounding_chunks` entry has `retrieved_context`; it prints the `uri` (or `title`) of those retrieved contexts and then the generated answer `response.text`. This only checks that retrieval returned context; it does not check that each part of the answer is supported (that is `grounding_supports` and its `grounding_chunk_indices`, "The chunk that's used to ground the text segment.", RAG output page below). Not in the official docs: the request's only tool is `rag_retrieval_tool`, so a `retrieved_context` comes from it; `rag_chunk` (`Optional`, "populated only when the RAG retrieval tool is used", `types.py`) is not required, because the RAG output page's `generateContent` fields and sample have only `uri`, `title` and `text` (https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/rag-output-explained, retrieved 2026-11-21).
- Adapted from the official docs: the source's `gcloud projects add-iam-policy-binding PROJECT_ID --member="user:USER_IDENTIFIER" --role=ROLE` command is omitted, because it grants the role on the whole project and the source has no step that removes it.
- Sample configuration values:
  - Client location: `us-east5` for `agentplatform.Client`; `global` for the Gen AI SDK client (`genai.Client(vertexai=True, ...)`).
  - Embedding model: `publishers/google/models/text-embedding-005`.
  - Chunking: `chunk_size=512`, `chunk_overlap=100` (optional).
  - Import rate: `max_embedding_requests_per_min=1000` (optional).
  - Retrieval: `top_k=3`, `vector_distance_threshold=0.5` (both optional).
  - Generation model: `MODEL_ID = "gemini-3.8-flash"`.
- Prerequisites: install the Agent Platform SDK for Python, run `gcloud config set project {project}`, and authorize with `gcloud auth application-default login` (Application Default Credentials).
- Corrected from the official docs: the source defines `PROJECT_ID`, `MODEL_ID`, `display_name` and `gcs_path` only in commented-out lines (`# PROJECT_ID = "your-project-id"`, `# MODEL_ID = "gemini-3.8-flash"`, `# display_name = "test_corpus"`, `# gcs_path = "gs://my_bucket/my_files_dir/*"`) under `# TODO(developer): Update and un-comment below lines`; they were un-commented with the same values.
- SDK names checked against the pinned packages: in google-cloud-agentplatform 2.10.0, `agentplatform.Client`, `client.rag.create_corpus(rag_corpus=...)`, `client.rag.import_files(name=..., import_config=...)` (both wait for the long-running operation and raise `RuntimeError` on an operation error), `client.rag.retrieve_contexts(vertex_rag_store=..., query=...)` and the `types` classes used here (`RagEmbeddingModelConfig`, `RagEmbeddingModelConfigVertexPredictionEndpoint`, `RagCorpus`, `RagVectorDbConfig`, `ImportRagFilesConfig`, `RagFileTransformationConfig`, `RagFileChunkingConfig`, `RagQuery`); in google-genai 3.6.1, `GcsSource`, `RagRetrievalConfig`, `RagRetrievalConfigFilter` (`vector_distance_threshold`), `VertexRagStore`, `VertexRagStoreRagResource`, `Tool`, `Retrieval` and `GenerateContentConfig`.
- `genai.Client(vertexai=True, ...)` is kept as the source writes it; google-genai 3.6.1 documents `vertexai` as a legacy flag for `enterprise`.
- Omitted: the source's four `curl` steps (create corpus, import files, retrieve, generate). They were written as `console` blocks with `//` comments and, in steps 3 and 4, a JSON body and the `curl` command in one block with a missing comma and an unquoted `TEXT`. Step 3 also put `similarity_top_k` under `query` (the v1 Discovery document's `RagQuery` has only `text` and `ragRetrievalConfig`; `similarityTopK` exists only in v1beta1, where it is marked deprecated) and `vector_distance_threshold` under `vertex_rag_store` (marked deprecated in the Discovery document; the Python sample above sets it through `RagRetrievalConfig.filter`). Use the REST samples on the other pages of this category (ingestion, retrieval and ranking, `RagManagedDb`).
- The source also shows a notebook (Colab, Colab Enterprise, Workbench).
- This page uses the `agentplatform` package and `from google import genai`; other pages of this category use the `vertexai` rag module (`from vertexai import rag`, `from vertexai.preview import rag`).
- The model versions page lists these retirement dates: `text-embedding-005` April 1, 2027; `gemini-3.8-flash` September 2, 2027 or later (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions, retrieved 2026-11-21).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-quickstart (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source prints the whole `retrieve_contexts` response, whose contexts hold the retrieved `text` (google-cloud-agentplatform 2.10.0 `RagContextsContext`); the example prints only their number, and keeps the source's `print(response.text)`, the generated answer that this quickstart is about.

## Related

- [rag-overview.md](./rag-overview.md)
- [deployment-modes.md](./deployment-modes.md)
- [retrieval-and-ranking.md](./retrieval-and-ranking.md)
