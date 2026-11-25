---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-quickstart
---

# RAG Engine quickstart (Python)

Create a RAG corpus, import files from Cloud Storage, retrieve contexts directly, and generate a grounded response with a RAG retrieval tool. By default, a RAG corpus uses `RagManagedDb` in Spanner mode; Serverless mode defaults to Managed Vector Search 2.0 ([deployment-modes.md](./deployment-modes.md)). VPC Service Controls and CMEK (Spanner mode only) are supported; data residency and AXT security controls aren't.

## Signature / Usage

### Grant the required role

Run the step once for the role `roles/aiplatform.user`. Not in the official docs: the binding below has no condition, applies to the whole project and is not limited by conditions on existing bindings, so run it as written only in a test project of your own where no one else may grant the same role to your member meanwhile (a concurrent grant joins this binding, and the cleanup would remove it). The example first stops, changing nothing, if `iam-grant-added.txt` already exists (an earlier grant not removed yet); it then saves the project's IAM policy and stops if that fails or the output is not a policy; only if that policy had no unconditional `roles/aiplatform.user` binding for your member does it write `iam-grant-added.txt`, before the grant, and it stops if that write fails; a failed grant deletes the file again, and [Remove the role binding](#remove-the-role-binding) removes only the binding that file records (Notes). Not in the official docs: the steps here grant and remove only an unconditional binding; in a shared project, use a dedicated project for this quickstart or manage the binding outside these steps.

Adapted (not in the official docs): added `--condition=None`, and `ROLE` is written as `roles/aiplatform.user`; the grant runs in a subshell, stops if `iam-grant-added.txt` already exists, and after the policy check records the binding it is about to add in that file before the grant, deleting the file if the grant fails (Notes).

```bash
PROJECT_ID=PROJECT_ID
MEMBER="user:USER_IDENTIFIER"
( set +x; unset HAD
[ ! -e iam-grant-added.txt ] || { echo "an earlier grant is not removed yet; run Remove the role binding first" >&2; exit 1; }
gcloud projects get-iam-policy "$PROJECT_ID" --format=json > iam-policy-before.json || exit 1
HAD=$(jq -r --arg m "$MEMBER" 'if type == "object" then [(.bindings // [])[] | select(.role == "roles/aiplatform.user" and .condition == null and any(.members[]?; ascii_downcase == ($m | ascii_downcase)))] | length else error("not a policy") end' iam-policy-before.json) || exit 1
case "$HAD" in ''|*[^0-9]*) exit 1 ;; esac
if [ "$HAD" = 0 ]; then printf '%s %s\n' "$PROJECT_ID" "$MEMBER" > iam-grant-added.txt || { rm -f iam-grant-added.txt; exit 1; }; fi
gcloud projects add-iam-policy-binding "$PROJECT_ID" --member="$MEMBER" --role=roles/aiplatform.user --condition=None || { [ "$HAD" != 0 ] || rm -f iam-grant-added.txt; exit 1; } )
```

### Create a corpus, import files, retrieve and generate

Requires ADC (gcp-auth.md in overview-setup-sdk). The example creates a corpus; delete it when done (`delete` in manage-your-rag-corpus.md). Not in the official docs: deleting the corpus leaves the role binding; remove it when done with [Remove the role binding](#remove-the-role-binding). The example prints the corpus name after creating it; if a later step fails, delete that corpus. Not in the official docs: this does not stop Spanner-mode billing; the `Unprovisioned` tier does, but "immediately deletes the dedicated Spanner instance and all RAG data in it" ([deployment-modes.md](./deployment-modes.md)), so use it only in a dedicated test project.

Adapted (not in the official docs): the four variable lines under `# TODO(developer): Update and un-comment below lines` were un-commented as that comment instructs, keeping the source's example values; replace them with your own values. `rag_corpus.name` is printed after `create_corpus`. The example prints the `import_files` file counts and stops unless at least one file was imported and none failed; before `print(response.text)` it stops if the prompt was blocked, the first candidate lacks `content` or `finish_reason` `STOP`, or no grounding chunk has `retrieved_context` (Notes).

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
print(response)

# Enhance generation
# Create a RAG retrieval tool
rag_retrieval_tool = genai_types.Tool(
    retrieval=genai_types.Retrieval(
        vertex_rag_store=genai_types.VertexRagStore(
            rag_resources=[
                genai_types.VertexRagStoreRagResource(
                    rag_corpus=rag_corpus.name,
                    # Optional: supply IDs from `rag.list_files()`.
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
gm = candidate.grounding_metadata
chunks = [g.retrieved_context for g in (gm and gm.grounding_chunks) or [] if g.retrieved_context]
if not chunks:
    raise SystemExit("no grounding from the corpus")
print([c.uri or c.title for c in chunks])
print(response.text)
# Example response:
#   RAG stands for Retrieval-Augmented Generation.
#   It's a technique used in AI to enhance the quality of responses
# ...
```

### Remove the role binding

Not in the official docs: run it in the directory of the grant step, with the same `PROJECT_ID` and `MEMBER`. It removes the binding only if `iam-grant-added.txt` records that the grant step added it for this project and member; without that file it removes nothing, and a binding your member had before is kept.

Adapted (not in the official docs): the cleanup uses the grant's `--member`, `--role` and `--condition` values, removes nothing without a matching `iam-grant-added.txt`, and deletes that file after a successful removal (Notes).

```bash
PROJECT_ID=PROJECT_ID
MEMBER="user:USER_IDENTIFIER"
( set +x
[ -f iam-grant-added.txt ] || { echo "no binding added by the grant step; nothing removed"; exit 0; }
[ "$(cat iam-grant-added.txt)" = "$PROJECT_ID $MEMBER" ] || { echo "iam-grant-added.txt is for another project or member; nothing removed" >&2; exit 1; }
gcloud projects remove-iam-policy-binding "$PROJECT_ID" --member="$MEMBER" --role=roles/aiplatform.user --condition=None && rm -f iam-grant-added.txt )
```

## Notes

- Adapted from the official docs: the source discards the return value of `client.rag.import_files`. In google-cloud-agentplatform 2.10.0 it waits for the operation (`await_operation`, default `timeout_seconds` 300, raising `TimeoutError`), raises `RuntimeError` on an operation `error`, and returns `ImportRagFilesResponse` (`imported_rag_files_count`, `failed_rag_files_count`, `skipped_rag_files_count`, `partial_failures_gcs_path`, `partial_failures_bigquery_table`, all `Optional`), so per-file failures do not raise.
- Adapted from the official docs: added `print(rag_corpus.name)` after `create_corpus`, so the corpus to delete is known if a later step raises.
- Adapted from the official docs: the source prints `response.text` unchecked; the example checks `prompt_feedback.block_reason`, then that the first candidate has `content` and `finish_reason` `STOP`, before `print(response.text)` (google-genai 3.6.1 types these fields as optional; `FinishReason` is a string enum), then stops unless a grounding chunk has `retrieved_context` and prints those (`types.py`: `rag_chunk` "populated only when the RAG retrieval tool is used").
- Placeholders in the gcloud command:
  - `PROJECT_ID`: Your project ID.
  - `USER_IDENTIFIER`: The identifier for your user account, for example `myemail@example.com`.
- Adapted from the official docs: `--role=ROLE` is written as `roles/aiplatform.user` (the source's `ROLE` value), the role the check and cleanup use.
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
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-quickstart (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Role scope (not in the official docs): the roles on this page are granted on the project unless stated otherwise, and project-level grants apply to all resources in the project.
- Not in the official docs: for `projects remove-iam-policy-binding`, gcloud 593.0.0 says "When the condition is explicitly specified as None (--condition=None), a binding without a condition is removed. Otherwise, only a binding with a condition that exactly matches the specified condition (including the optional description) is removed."
- Adapted from the official docs: added `--condition=None` (an unconditional binding); without it, gcloud 593.0.0 prompts for a condition, or fails in non-interactive mode, when the policy has conditional bindings. With `--condition=None`, "a binding without a condition is added": a separate, unconditional project-level binding. Conditions on the user's existing bindings (for example an expiry) do not apply to it, so the access lasts as long as that binding exists. The check reads `gcloud projects get-iam-policy PROJECT_ID --format=json`, a single Policy (gcloud 593.0.0 `projects set-iam-policy` help: "The output of the get-iam-policy command is a valid file, as is any JSON or YAML file conforming to the structure of a Policy"; `projects_api.py` requests policy version 3), and counts with `jq` the bindings whose `role` is `roles/aiplatform.user`, which have no `condition` and whose `members` include your member, compared case-insensitively (`Policy.bindings`, `Binding.role`, `members` and `condition`, Discovery `cloudresourcemanager.v1` revision 20261107).
- Not in the official docs: `iam-grant-added.txt` is written before the grant, only when the policy check exited 0 and its output was a policy with no such binding (a count of `0`); it holds the project and member. If that write fails, the step deletes the file and stops before `add-iam-policy-binding`; if `add-iam-policy-binding` fails, it deletes the file and stops. The grant step stops before any `gcloud` call, changing nothing, if the file already exists (an earlier grant not removed yet: run the cleanup first), and stops without writing it if the check or `jq` (for example on empty output) fails, so a failed check is never read as "no binding". The cleanup removes nothing without the file, stops if it names another project or member, and deletes it only after a successful removal, so running it again removes nothing. If a failed grant cannot delete the file, the file stays although no binding was added; the cleanup then removes a binding that is absent, which in gcloud 593.0.0 (read in `googlecloudsdk/command_lib/iam/iam_util.py`, not run) raises `IamPolicyBindingNotFound` ("Policy binding with the specified principal, role, and condition not found!") before the policy is written back, so it changes nothing while no such binding was added meanwhile, and it keeps the file. Then check with `gcloud projects get-iam-policy` that the binding is absent and delete `iam-grant-added.txt` yourself; the grant step stops until the file is gone.

## Related

- [rag-overview.md](./rag-overview.md)
- [deployment-modes.md](./deployment-modes.md)
- [retrieval-and-ranking.md](./retrieval-and-ranking.md)
