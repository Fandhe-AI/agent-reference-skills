---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-ragmanageddb-with-rag
---

# Use RagManagedDb with RAG Engine

`RagManagedDb` is the enterprise-ready vector database (backed by Spanner) that RAG Engine uses by default in Spanner mode to store and retrieve vector representations of documents; Serverless mode defaults to Managed Vector Search 2.0 ([deployment-modes.md](./deployment-modes.md)). This page covers the KNN and ANN retrieval strategies, importing data into an ANN corpus, and CMEK. The RAG Engine-managed Spanner instance is used as a vector database and is GA with billing enabled.

## Signature / Usage

### Create a corpus with KNN (Python)

Requires ADC (gcp-auth.md in overview-setup-sdk). In the Python examples on this page, the created corpus's name is `rag_corpus.name`.

Adapted (not in the official docs): the source assigns unquoted placeholders (`PROJECT_ID = YOUR_PROJECT_ID`), which are undefined names in Python; they were written as string literals. `LOCATION` must be one of the Supported regions in [rag-overview.md](./rag-overview.md), or the example stops before `vertexai.init` (Notes).

```python
from vertexai.preview import rag
import vertexai

PROJECT_ID = "YOUR_PROJECT_ID"
LOCATION = "YOUR_RAG_ENGINE_LOCATION"
RAG_ENGINE_REGIONS = (
    "us-central1", "us-east4", "us-east1", "europe-west3", "europe-west4", "asia-east1",
    "asia-northeast1", "asia-northeast3", "asia-south1", "asia-southeast1", "europe-central2",
    "europe-north1", "europe-southwest1", "europe-west1", "europe-west2", "europe-west6",
    "europe-west8", "europe-west9", "us-east5", "us-south1", "us-west1", "us-west4",
)
if LOCATION not in RAG_ENGINE_REGIONS:
    raise SystemExit("unsupported LOCATION")
DISPLAY_NAME = "YOUR_RAG_CORPUS_DISPLAY_NAME"

# Initialize Agent Platform API once per session
vertexai.init(project=PROJECT_ID, location=LOCATION)

vector_db = rag.RagManagedDb(retrieval_strategy=rag.KNN())
rag_corpus = rag.create_corpus(
    display_name=DISPLAY_NAME, backend_config=rag.RagVectorDbConfig(vector_db=vector_db))
```

### Create a corpus with KNN (REST)

Adapted (not in the official docs): Added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments and trace; `TOKEN` is not exported to `curl` (Notes). The source's shell variables are written as literal placeholders: replace `LOCATION` in both the host and the path with a region of the Supported regions table in [rag-overview.md](./rag-overview.md) (some regions need an allowlist; see that table and its Notes) and the other placeholders with your values (Notes). `jq` (needed for this example) builds the body with a fixed program from two quoted here-documents, the official JSON (up to `JSON_END`) and the free text `CORPUS_DISPLAY_NAME` (up to `TEXT_END`), so no value is read by the shell; a line holding only `JSON_END` or `TEXT_END` cannot be part of them. In the JSON, write each value as the content of a JSON string (`\"` for `"`, `\\` for `\`) and replace the unquoted numbers; `fromjson` stops only JSON that is not valid (an unquoted number placeholder left unreplaced included), and then neither the token is read nor anything sent; a placeholder inside quotes is valid JSON and would be sent as is, so replace every placeholder before running.

```bash
( set +x; set +a; unset TOKEN BODY
{ BODY=$(jq -n --rawfile t /dev/fd/3 --rawfile v /dev/fd/4 '$t | fromjson | .display_name = ($v | rtrimstr("\n"))') && [ -n "$BODY" ]; } 3<<'JSON_END' 4<<'TEXT_END' &&
{
      "display_name" : "CORPUS_DISPLAY_NAME",
      "vector_db_config": {
        "ragManagedDb": {
          "knn": {}
        }
      }
    }
JSON_END
CORPUS_DISPLAY_NAME
TEXT_END
TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
printf '%s' "$BODY" | curl -q --globoff --fail-with-body -X POST \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
--data-binary @- \
"https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora" )
```

Not in the official docs: the `ragCorpora.create` and `ragFiles.import` requests on this page return a long-running operation (Discovery `aiplatform.v1beta1` and `aiplatform.v1`); poll its `name` on the same host and API version with `GET /VERSION/OPERATION_NAME` (`operations.get`) until `done` is true, and stop on `error`, before the next step; for `ragFiles.import`, also, reading a missing count as 0, stop if `response.failedRagFilesCount` is above 0 or if `response.importedRagFilesCount` and `response.skippedRagFilesCount` are both 0 (0 imported with skipped files is an unchanged re-import) (`ImportRagFilesResponse` in google-cloud-aiplatform 2.10.0; its int64 counts are JSON strings and may be absent when 0).

### Create a corpus with ANN (Python, Preview)

Adapted (not in the official docs): the source assigns unquoted placeholders (`PROJECT_ID = YOUR_PROJECT_ID`), which are undefined names in Python; they were written as string literals, and `TREE_DEPTH` / `LEAF_COUNT` are set to the defaults that the source's comments give (2 and 500). `LOCATION` must be one of the Supported regions in [rag-overview.md](./rag-overview.md), or the example stops before `vertexai.init` (Notes).

```python
from vertexai.preview import rag
import vertexai

PROJECT_ID = "YOUR_PROJECT_ID"
LOCATION = "YOUR_RAG_ENGINE_LOCATION"
RAG_ENGINE_REGIONS = (
    "us-central1", "us-east4", "us-east1", "europe-west3", "europe-west4", "asia-east1",
    "asia-northeast1", "asia-northeast3", "asia-south1", "asia-southeast1", "europe-central2",
    "europe-north1", "europe-southwest1", "europe-west1", "europe-west2", "europe-west6",
    "europe-west8", "europe-west9", "us-east5", "us-south1", "us-west1", "us-west4",
)
if LOCATION not in RAG_ENGINE_REGIONS:
    raise SystemExit("unsupported LOCATION")
DISPLAY_NAME = "YOUR_RAG_CORPUS_DISPLAY_NAME"
TREE_DEPTH = 2 # Optional: Acceptable values are 2 or 3. Default is 2.
LEAF_COUNT = 500 # Optional: Default is 500.

# Initialize Agent Platform API once per session
vertexai.init(project=PROJECT_ID, location=LOCATION)

ann_config = rag.ANN(tree_depth=TREE_DEPTH, leaf_count=LEAF_COUNT)
vector_db = rag.RagManagedDb(retrieval_strategy=ann_config)
rag_corpus = rag.create_corpus(
    display_name=DISPLAY_NAME, backend_config=rag.RagVectorDbConfig(vector_db=vector_db))
```

### Create a corpus with ANN (REST, Preview)

Adapted (not in the official docs): Added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments and trace; `TOKEN` is not exported to `curl` (Notes). Replace `TREE_DEPTH` with 2 or 3 and `LEAF_COUNT` with a whole number (unquoted). The source's shell variables are written as literal placeholders: replace `LOCATION` in both the host and the path with a region of the Supported regions table in [rag-overview.md](./rag-overview.md) (some regions need an allowlist; see that table and its Notes) and the other placeholders with your values (Notes). `jq` (needed for this example) builds the body with a fixed program from two quoted here-documents, the official JSON (up to `JSON_END`) and the free text `CORPUS_DISPLAY_NAME` (up to `TEXT_END`), so no value is read by the shell; a line holding only `JSON_END` or `TEXT_END` cannot be part of them. In the JSON, write each value as the content of a JSON string (`\"` for `"`, `\\` for `\`) and replace the unquoted numbers; `fromjson` stops only JSON that is not valid (an unquoted number placeholder left unreplaced included), and then neither the token is read nor anything sent; a placeholder inside quotes is valid JSON and would be sent as is, so replace every placeholder before running.

```bash
( set +x; set +a; unset TOKEN BODY
{ BODY=$(jq -n --rawfile t /dev/fd/3 --rawfile v /dev/fd/4 '$t | fromjson | .display_name = ($v | rtrimstr("\n"))') && [ -n "$BODY" ]; } 3<<'JSON_END' 4<<'TEXT_END' &&
{
      "display_name" : "CORPUS_DISPLAY_NAME",
      "vector_db_config": {
        "ragManagedDb": {
          "ann": {
            "tree_depth": TREE_DEPTH,
            "leaf_count": LEAF_COUNT
          }
        }
      }
    }
JSON_END
CORPUS_DISPLAY_NAME
TEXT_END
TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
printf '%s' "$BODY" | curl -q --globoff --fail-with-body -X POST \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
--data-binary @- \
"https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora" )
```

### Import data and rebuild the ANN index (REST, Preview)

Adapted (not in the official docs): `<true/false>` is written as the placeholder `REBUILD_ANN_INDEX` (replace it with `true` or `false`, unquoted); `uris` is rewritten to the array form that the Discovery document (`aiplatform.v1beta1`) defines for `GcsSource.uris` (the official example passes a single string); the trailing comma after it, which made the JSON invalid, was removed. Also added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments and trace; `TOKEN` is not exported to `curl` (Notes). The source's shell variables are written as literal placeholders: replace `LOCATION` in both the host and the path with a region of the Supported regions table in [rag-overview.md](./rag-overview.md) (some regions need an allowlist; see that table and its Notes) and the other placeholders with your values (Notes). The body goes to `curl` on standard input from a quoted here-document, so no value in it is read by the shell: write each value as the content of a JSON string (`\"` for `"`, `\\` for `\`); a line holding only `EOF` cannot be part of it.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --globoff --fail-with-body -X POST \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
"https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/ragCorpora/CORPUS_ID/ragFiles:import" \
--data-binary @- <<'EOF' )
{
  "import_rag_files_config": {
    "gcs_source": {
      "uris": ["GCS_URI"]
      },
    "rebuild_ann_index": REBUILD_ANN_INDEX
  }
}
EOF
```

### Trigger creation of the RAG Engine service agent

The source runs these commands when the RAG Engine service agent isn't present yet, to trigger its creation, and then says to verify that it was created. Both calls create the service identity of `aiplatform.googleapis.com`; gcloud 593.0.0 prints `Service identity created: EMAIL` from the response. Before granting the key, check in IAM (**Include Google-provided role grants**) that `service-PROJECT_NUMBER@gcp-sa-vertex-rag.iam.gserviceaccount.com` exists; the printed email is not necessarily that agent (Notes). The source's first step is to enable the Resource Manager API, and it gives no further step if the agent still does not appear. Not in the official docs: that agent in IAM is a precondition for CMEK, so if it does not appear, do not create a CMEK corpus and ask Google Cloud support.

Adapted (not in the official docs): `--projects=PROJECT_ID` became `--project=PROJECT_ID`; the gcloud 593.0.0 help for `gcloud beta services identity create` has `--project` and no `--projects`.

```bash
gcloud beta services identity create --service=aiplatform.googleapis.com \
    --project=PROJECT_ID
```

Alternatively, send the REST API call:

Adapted (not in the official docs): added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments and trace; `TOKEN` is not exported to `curl` (Notes).

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --globoff --fail-with-body -X POST -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") -H "Content-Type: application/json; charset=utf-8" -d "" "https://serviceusage.googleapis.com/v1beta1/projects/PROJECT_ID/services/aiplatform.googleapis.com:generateServiceIdentity" )
```

Not in the official docs: the call returns a long-running `Operation` (`serviceusage.services.generateServiceIdentity`, Discovery `serviceusage.v1beta1`). Poll its `name` with `GET https://serviceusage.googleapis.com/v1beta1/OPERATION_NAME` (`operations.get`) until `done` is `true`, stop on `error`, and then check the RAG Engine service agent as above before granting the key. The URL's `projects/PROJECT_ID` is the source's; Discovery's example parents use a project number (Notes).

### Create a corpus with CMEK (Python)

CMEK needs Spanner mode: it is not supported in Serverless mode ([deployment-modes.md](./deployment-modes.md)).

Adapted (not in the official docs): the source assigns unquoted placeholders (`PROJECT_ID = YOUR_PROJECT_ID`), which are undefined names in Python; they were written as string literals, and `vertexai.init` gets `location=LOCATION`; `LOCATION` must be one of the Supported regions in [rag-overview.md](./rag-overview.md), or the example stops before `vertexai.init` (Notes).

```python
import vertexai
from google.cloud import aiplatform
from vertexai import rag
from google.cloud.aiplatform_v1.types.encryption_spec import EncryptionSpec

PROJECT_ID = "YOUR_PROJECT_ID"
LOCATION = "YOUR_RAG_ENGINE_LOCATION"
RAG_ENGINE_REGIONS = (
    "us-central1", "us-east4", "us-east1", "europe-west3", "europe-west4", "asia-east1",
    "asia-northeast1", "asia-northeast3", "asia-south1", "asia-southeast1", "europe-central2",
    "europe-north1", "europe-southwest1", "europe-west1", "europe-west2", "europe-west6",
    "europe-west8", "europe-west9", "us-east5", "us-south1", "us-west1", "us-west4",
)
if LOCATION not in RAG_ENGINE_REGIONS:
    raise SystemExit("unsupported LOCATION")
DISPLAY_NAME = "YOUR_RAG_CORPUS_DISPLAY_NAME"
KMS_KEY_NAME = "YOUR_KMS_KEY_NAME"

vertexai.init(project=PROJECT_ID, location=LOCATION)

rag_corpus = rag.create_corpus(display_name=DISPLAY_NAME, encryption_spec=EncryptionSpec(kms_key_name=KMS_KEY_NAME))
```

### Create a corpus with CMEK (REST)

Adapted (not in the official docs): the source wrote `PROJECT_ID = YOUR_PROJECT_ID` (spaces around `=`, which is not a shell assignment) and set `DISPLAY_NAME` while the request body uses `${CORPUS_DISPLAY_NAME}`; the assignments are dropped and the placeholders are written in the URL and the body. Also added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments and trace; `TOKEN` is not exported to `curl` (Notes). The source's shell variables are written as literal placeholders: replace `LOCATION` in both the host and the path with a region of the Supported regions table in [rag-overview.md](./rag-overview.md) (some regions need an allowlist; see that table and its Notes) and the other placeholders with your values (Notes). `jq` (needed for this example) builds the body with a fixed program from two quoted here-documents, the official JSON (up to `JSON_END`) and the free text `CORPUS_DISPLAY_NAME` (up to `TEXT_END`), so no value is read by the shell; a line holding only `JSON_END` or `TEXT_END` cannot be part of them. In the JSON, write each value as the content of a JSON string (`\"` for `"`, `\\` for `\`) and replace the unquoted numbers; `fromjson` stops only JSON that is not valid (an unquoted number placeholder left unreplaced included), and then neither the token is read nor anything sent; a placeholder inside quotes is valid JSON and would be sent as is, so replace every placeholder before running.

```bash
( set +x; set +a; unset TOKEN BODY
{ BODY=$(jq -n --rawfile t /dev/fd/3 --rawfile v /dev/fd/4 '$t | fromjson | .display_name = ($v | rtrimstr("\n"))') && [ -n "$BODY" ]; } 3<<'JSON_END' 4<<'TEXT_END' &&
{
      "display_name" : "CORPUS_DISPLAY_NAME",
      "encryption_spec" : {
        "kms_key_name" : "KMS_KEY_NAME"
      }
    }
JSON_END
CORPUS_DISPLAY_NAME
TEXT_END
TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
printf '%s' "$BODY" | curl -q --globoff --fail-with-body -X POST \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
--data-binary @- \
"https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/ragCorpora" )
```

## Options / Props

### Retrieval strategies

| **Retrieval strategy** | **Description** | Characteristics |
|---|---|---|
| k-Nearest Neighbors (KNN) (Default) | Finds the exact nearest neighbors by comparing all data points in your RAG corpus. If you don't specify a strategy during the creation of your RAG corpus, KNN is the default retrieval strategy used. | - Verifies the perfect recall (1.0) during retrieval. - Great for recall-sensitive applications. - Great for small to medium-sized RAG corpora, which stores less than 10,000 RAG files. - Requires searching across every single data point, therefore, the latency increases with the number of RAG files in the corpus. |
| Approximate Nearest Neighbors (ANN) | Uses approximation techniques to find similar neighbors faster than the KNN technique. | - Reduces query latencies significantly on large RAG corpora. - Recall slightly lowered due to approximation techniques used. - Becomes very effective when you have large RAG corpora, which is approximately more than 10,000 RAG files. - The amount of recall loss that's acceptable to you depends on the use case, but in most large-scale cases, losing a bit of recall in return for improved query performance is an acceptable tradeoff. |

### ANN tree parameters

| Name | Type | Default | Description |
|---|---|---|---|
| `tree_depth` | — | `2` | Number of layers in the tree. Acceptable values are 2 or 3. About 10,000 RAG files: 2; more files than that: 3. |
| `leaf_count` | — | `500` | Number of leaf nodes; each holds groups of related vectors and their centroid. Recommended `10 * sqrt(num of RAG files in your RAG corpus)`. |
| `rebuild_ann_index` | — | `false` | `ImportRagFiles` request field that rebuilds the ANN index (default from `vertexai.preview.rag.import_files`, google-cloud-aiplatform 2.10.0). Rebuild at least once before querying the corpus; optionally again after importing significant data. |

## Notes

- CMEK key setup:
  - Key ring location: A region; must be in the same region as the RAG Engine endpoint used to encrypt the corpus.
  - Key purpose: Symmetric encrypt/decrypt; key material source: generated key; protection level Software or HSM; rotation optional (for example every 90 days).
  - Key name in `EncryptionSpec`: `projects/YOUR_PROJECT_ID/locations/YOUR_REGION/keyRings/YOUR_KEY_RING_NAME/cryptoKeys/YOUR_KEY_NAME`, without `/cryptoKeyVersions/VERSION_NUMBER`.
  - Service agent: `service-YOUR_PROJECT_NUMBER@gcp-sa-vertex-rag.iam.gserviceaccount.com`.
  - Role on the key: `roles/cloudkms.cryptoKeyEncrypterDecrypter` (Cloud KMS CryptoKey Encrypter/Decrypter).
  - Admin role for setup: Typically `roles/cloudkms.admin`.
  - Quota metric: `aiplatform.googleapis.com/in_use_customer_managed_encryption_keys` (unique keys in use per project per region).
- `RagManagedDb` is used by default (in Spanner mode, per [deployment-modes.md](./deployment-modes.md)) and uses Spanner: you are charged for a Google-managed Spanner instance provisioned in a Google-tenant project using standard Spanner SKUs (billing page: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-engine-billing).
- ANN (and the ANN import / rebuild) is a Preview feature (subject to Pre-GA Offerings Terms). Only one concurrent index rebuild is supported per project in each location. The ANN approach needs the index rebuilt at least once, and optionally after significant imports, for optimal recall; you can use `ImportRagFiles` or `UploadRagFile`.
- The REST samples use the `v1beta1` API (KNN, ANN, import) except CMEK creation, which uses `v1`. The source's import sample reads `LOCATION`, `PROJECT_ID` and `CORPUS_ID` from the shell without setting them; the example sets them as placeholders.
- CMEK quota: each new unique Cloud KMS key used to create a resource such as a RAG corpus in a project and region consumes one unit, and the unit isn't released even if the resources using the key are deleted. Request a quota increase if you need more unique keys.
- If the RAG Engine service agent isn't present yet, enable the Resource Manager API and trigger its creation with the commands above, then verify it; to find the agent, open IAM and enable **Include Google-provided role grants**.
- The deployment-modes page states CMEK is not supported in Serverless mode and available in Spanner mode: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/deployment-modes. CMEK limitations: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-supports-cmek.
- Omitted: the Python import sample (top-level `await rag.import_files_async(...)` and `REBUILD_ANN_INDEX = REBUILD_ANN_INDEX`, which only run inside an async context with the name defined). The source also shows Console steps for creating the key ring and key.
- Not in the official docs: the REST examples send the token of whatever credential gcloud resolves, not Application Default Credentials: the active account (`core/account`) unless `CLOUDSDK_AUTH_ACCESS_TOKEN`, `auth/access_token_file`, `auth/credential_file_override` (a hidden property, not in the help) or `auth/impersonate_service_account` overrides it (gcloud 593.0.0 `core/credentials/store.py`), and the token subshell unsets none of these. Before running, check without printing a token: `gcloud config get` for `core/account` and those three `auth/` properties, and whether `CLOUDSDK_AUTH_ACCESS_TOKEN`, `CLOUDSDK_AUTH_ACCESS_TOKEN_FILE`, `CLOUDSDK_AUTH_CREDENTIAL_FILE_OVERRIDE` and `CLOUDSDK_AUTH_IMPERSONATE_SERVICE_ACCOUNT` are set (for example `[ -n "${CLOUDSDK_AUTH_ACCESS_TOKEN+x}" ]`). That principal needs the required permissions on the project; the gcloud authorization pages (config-auth) of the gcp-cli skill cover these settings.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/use-ragmanageddb-with-rag (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the Python samples assign `PROJECT_ID = YOUR_PROJECT_ID`, `LOCATION = YOUR_RAG_ENGINE_LOCATION`, `DISPLAY_NAME = YOUR_RAG_CORPUS_DISPLAY_NAME`, `KMS_KEY_NAME = YOUR_KMS_KEY_NAME`, `TREE_DEPTH = YOUR_TREE_DEPTH` and `LEAF_COUNT = YOUR_LEAF_COUNT`; the placeholders were quoted, and the tree depth and leaf count set to their documented defaults.
- Not in the official docs: the `generateServiceIdentity` URL keeps the source's `projects/PROJECT_ID/services/aiplatform.googleapis.com`. Discovery `serviceusage.v1beta1` (`services.generateServiceIdentity`, `parent`) gives "Example parents would be: `projects/123/services/example.googleapis.com` `folders/123/services/example.googleapis.com` `organizations/123/services/example.googleapis.com`", a number after `projects/`, and does not say whether a project ID is accepted there.
- Corrected from the official docs: the import REST sample sets `REBUILD_ANN_INDEX=<true/false>` (a shell redirection, not an assignment) and writes `"uris": '\""${GCS_URI}"\"',` (followed by a trailing comma); here `REBUILD_ANN_INDEX` in the JSON is a placeholder to replace with `true` or `false`, unquoted, the trailing comma is removed, and `uris` is rewritten to the array form that the Discovery document (`aiplatform.v1beta1`) defines for `GcsSource.uris` (the official example passes a single string).
- Corrected from the official docs: `gcloud beta services identity create --service=aiplatform.googleapis.com --projects=PROJECT_ID` was replaced by `--project=PROJECT_ID`.
- Source inconsistency: the steps to create the RAG Engine service agent call `generateServiceIdentity` for `aiplatform.googleapis.com`, while the key is granted to `service-YOUR_PROJECT_NUMBER@gcp-sa-vertex-rag.iam.gserviceaccount.com`; the source does not say how the two relate, and only says to verify afterwards that the RAG Engine agent exists. gcloud 593.0.0 (`surface/services/identity/create.py`) prints `Service identity created: {email}` when the response has `email`, otherwise `Service identity created`.
- Corrected from the official docs: the CMEK REST sample assigns `PROJECT_ID = YOUR_PROJECT_ID` (spaces around `=`) and sets `DISPLAY_NAME = YOUR_RAG_CORPUS_DISPLAY_NAME` while the body reads `${CORPUS_DISPLAY_NAME}`; the example drops the assignments and writes `PROJECT_ID`, `LOCATION`, `CORPUS_DISPLAY_NAME` and `KMS_KEY_NAME` as placeholders.
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body` or `--globoff` (no `{}[]` globbing) and leave the `aiplatform` URLs unquoted; the examples double-quote them.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell. Logging settings are not from the docs.
- Corrected from the official docs: the CMEK Python sample calls `vertexai.init(project=PROJECT_ID)` without `location=LOCATION`. google-cloud-aiplatform 2.10.0 then takes the location from `GOOGLE_CLOUD_REGION` or `CLOUD_ML_REGION`, else `us-central1` (`initializer.py`, `constants/base.py`), not the key's region; the example passes `location=LOCATION`.
- Adapted from the official docs: the source sets shell variables (such as `PROJECT_ID=PROJECT_ID` and `LOCATION=LOCATION`) and splices them into the URL and the body; the examples write the placeholders literally, so no shell variable sets the host that the token is sent to. A body with an unquoted placeholder (a number or a boolean) is valid JSON only after it is replaced. The Python examples raise `SystemExit` before `vertexai.init` for a `LOCATION` that is not in the Supported regions table (https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview).
- Adapted from the official docs: the source splices shell variables into a single-quoted `-d '...'` body; the examples send the body from a quoted here-document (the free-text display name through `jq`), so the shell reads none of the values; a `"` or `\` in the Cloud Storage URI is written as the content of a JSON string. `treeDepth` and `leafCount` are integers and `rebuildAnnIndex` a boolean (Discovery `aiplatform.v1`), so those placeholders are unquoted.
- The source's retrieval strategy table has no header for its third column; it is named Characteristics here.

## Related

- [deployment-modes.md](./deployment-modes.md)
- [vector-db-choices.md](./vector-db-choices.md)
- [manage-your-rag-corpus.md](./manage-your-rag-corpus.md)
