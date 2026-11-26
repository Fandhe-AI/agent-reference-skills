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

Adapted (not in the official docs): added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`, and double-quoted the URL. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments and trace; `TOKEN` is not exported to `curl` (Notes). A `case` check builds the API host from `LOCATION` and stops unless it is one of the Supported regions in [rag-overview.md](./rag-overview.md) (Notes). The display name is read from `corpus-display-name.txt` (UTF-8, trailing newlines dropped; U+FFFD, which `jq` writes for invalid bytes, or NUL stops it) in `RUN_DIR` (an empty directory made for this run only and not shared with another run); the body is built with `jq` (Notes). `PROJECT_ID` must be ASCII letters, digits and `-` only (Notes). Each input file is read once, at most 1 MiB + 1 byte (`head -c` piped to `jq --rawfile ... /dev/stdin` with `pipefail`, so a failed read stops it), and one over 1 MiB stops it before the token (a local guard, not an API limit).

```bash
PROJECT_ID=PROJECT_ID
LOCATION=LOCATION

( set +x; set +a; unset TOKEN BODY API_HOST
CDPATH= cd -- "${RUN_DIR:?set RUN_DIR}/." || exit 1
case "${LOCATION}" in
  us-central1|us-east4|us-east1|europe-west3|europe-west4|asia-east1|asia-northeast1|asia-northeast3|asia-south1|asia-southeast1|europe-central2|europe-north1|europe-southwest1|europe-west1|europe-west2|europe-west6|europe-west8|europe-west9|us-east5|us-south1|us-west1|us-west4) API_HOST="${LOCATION}-aiplatform.googleapis.com" ;;
esac
[ -n "${API_HOST:-}" ] || { echo "unsupported LOCATION" >&2; exit 1; }
LOWER=abcdefghijklmnopqrstuvwxyz DIGIT=0123456789
case "${PROJECT_ID}" in ""|*[^$LOWER$DIGIT-]*) echo "unsupported PROJECT_ID" >&2; exit 1 ;; esac
BODY=$(set -o pipefail; head -c 1048577 corpus-display-name.txt | jq -n --rawfile name /dev/stdin 'def text(f): if utf8bytelength > 1048576 then error(f + " is larger than 1 MiB") else . end | explode as $c | .[:reduce range($c | length) as $i (0; if $c[$i] == 10 then . else $i + 1 end)] | if any($c[]; . == 0 or . == 65533) then error("NUL or U+FFFD in " + f) elif . == "" then error("empty " + f) else . end;
{
      "display_name" : ($name | text("corpus-display-name.txt")),
      "vector_db_config": {
        "ragManagedDb": {
          "knn": {}
        }
      }
    }') || exit 1
TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
printf '%s' "$BODY" | curl -q --globoff --fail-with-body -X POST \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
--data-binary @- \
"https://${API_HOST}/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/ragCorpora" )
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

Adapted (not in the official docs): added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`, and double-quoted the URL. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments and trace; `TOKEN` is not exported to `curl` (Notes). The same `case` check picks the host (Notes). The display name is read from `corpus-display-name.txt` (UTF-8, trailing newlines dropped; U+FFFD, which `jq` writes for invalid bytes, or NUL stops it) in `RUN_DIR` (an empty directory made for this run only and not shared with another run); `TREE_DEPTH` must be 2 or 3 and `LEAF_COUNT` 1 to 2147483647 (`int32`), and the body is built with `jq` (Notes). `PROJECT_ID` must be ASCII letters, digits and `-` only (Notes). Each input file is read once, at most 1 MiB + 1 byte (`head -c` piped to `jq --rawfile ... /dev/stdin` with `pipefail`, so a failed read stops it), and one over 1 MiB stops it before the token (a local guard, not an API limit).

```bash
PROJECT_ID=PROJECT_ID
LOCATION=LOCATION
TREE_DEPTH=TREE_DEPTH
LEAF_COUNT=LEAF_COUNT

( set +x; set +a; unset TOKEN BODY API_HOST
CDPATH= cd -- "${RUN_DIR:?set RUN_DIR}/." || exit 1
LOWER=abcdefghijklmnopqrstuvwxyz DIGIT=0123456789
case "${LOCATION}" in
  us-central1|us-east4|us-east1|europe-west3|europe-west4|asia-east1|asia-northeast1|asia-northeast3|asia-south1|asia-southeast1|europe-central2|europe-north1|europe-southwest1|europe-west1|europe-west2|europe-west6|europe-west8|europe-west9|us-east5|us-south1|us-west1|us-west4) API_HOST="${LOCATION}-aiplatform.googleapis.com" ;;
esac
[ -n "${API_HOST:-}" ] || { echo "unsupported LOCATION" >&2; exit 1; }
case "${PROJECT_ID}" in ""|*[^$LOWER$DIGIT-]*) echo "unsupported PROJECT_ID" >&2; exit 1 ;; esac
case "$TREE_DEPTH" in 2|3) ;; *) echo "TREE_DEPTH must be 2 or 3" >&2; exit 1 ;; esac
case "$LEAF_COUNT" in ""|*[^$DIGIT]*|???????????*) echo "LEAF_COUNT must be digits, 1 to 2147483647" >&2; exit 1 ;; esac
[ "$LEAF_COUNT" -ge 1 ] && [ "$LEAF_COUNT" -le 2147483647 ] || { echo "LEAF_COUNT must be digits, 1 to 2147483647" >&2; exit 1; }
BODY=$(set -o pipefail; head -c 1048577 corpus-display-name.txt | jq -n --rawfile name /dev/stdin --arg depth "$TREE_DEPTH" --arg leaves "$LEAF_COUNT" 'def text(f): if utf8bytelength > 1048576 then error(f + " is larger than 1 MiB") else . end | explode as $c | .[:reduce range($c | length) as $i (0; if $c[$i] == 10 then . else $i + 1 end)] | if any($c[]; . == 0 or . == 65533) then error("NUL or U+FFFD in " + f) elif . == "" then error("empty " + f) else . end;
{
      "display_name" : ($name | text("corpus-display-name.txt")),
      "vector_db_config": {
        "ragManagedDb": {
          "ann": {
            "tree_depth": ($depth | tonumber),
            "leaf_count": ($leaves | tonumber)
          }
        }
      }
    }') || exit 1
TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
printf '%s' "$BODY" | curl -q --globoff --fail-with-body -X POST \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
--data-binary @- \
"https://${API_HOST}/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/ragCorpora" )
```

### Import data and rebuild the ANN index (REST, Preview)

Adapted (not in the official docs): `<true/false>` became `true` (set `false` to skip the rebuild); `uris` is rewritten to the array form that the Discovery document (`aiplatform.v1beta1`) defines for `GcsSource.uris` (the official example passes a single string); the trailing comma after it, which made the JSON invalid, was removed. Also added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`, and double-quoted the URL. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments and trace; `TOKEN` is not exported to `curl` (Notes). The same `case` check picks the host (Notes). `PROJECT_ID`, `LOCATION` and `CORPUS_ID` are set at the top, and the Cloud Storage URI is read from `gcs-uri.txt` (UTF-8, trailing newlines dropped; U+FFFD, which `jq` writes for invalid bytes, or NUL stops it) in `RUN_DIR` (an empty directory made for this run only and not shared with another run); `REBUILD_ANN_INDEX` must be `true` or `false`, and the body is built with `jq` (Notes). `PROJECT_ID` must be ASCII letters, digits and `-` only, and `CORPUS_ID` digits (Notes). Each input file is read once, at most 1 MiB + 1 byte (`head -c` piped to `jq --rawfile ... /dev/stdin` with `pipefail`, so a failed read stops it), and one over 1 MiB stops it before the token (a local guard, not an API limit).

```bash
PROJECT_ID=PROJECT_ID
LOCATION=LOCATION
CORPUS_ID=CORPUS_ID
REBUILD_ANN_INDEX=true

( set +x; set +a; unset TOKEN BODY API_HOST
CDPATH= cd -- "${RUN_DIR:?set RUN_DIR}/." || exit 1
case "${LOCATION}" in
  us-central1|us-east4|us-east1|europe-west3|europe-west4|asia-east1|asia-northeast1|asia-northeast3|asia-south1|asia-southeast1|europe-central2|europe-north1|europe-southwest1|europe-west1|europe-west2|europe-west6|europe-west8|europe-west9|us-east5|us-south1|us-west1|us-west4) API_HOST="${LOCATION}-aiplatform.googleapis.com" ;;
esac
[ -n "${API_HOST:-}" ] || { echo "unsupported LOCATION" >&2; exit 1; }
LOWER=abcdefghijklmnopqrstuvwxyz DIGIT=0123456789
case "${PROJECT_ID}" in ""|*[^$LOWER$DIGIT-]*) echo "unsupported PROJECT_ID" >&2; exit 1 ;; esac
case "${CORPUS_ID}" in ""|*[^$DIGIT]*) echo "CORPUS_ID must be digits" >&2; exit 1 ;; esac
case "$REBUILD_ANN_INDEX" in true|false) ;; *) echo "REBUILD_ANN_INDEX must be true or false" >&2; exit 1 ;; esac
BODY=$(set -o pipefail; head -c 1048577 gcs-uri.txt | jq -n --rawfile uri /dev/stdin --arg rebuild "$REBUILD_ANN_INDEX" 'def text(f): if utf8bytelength > 1048576 then error(f + " is larger than 1 MiB") else . end | explode as $c | .[:reduce range($c | length) as $i (0; if $c[$i] == 10 then . else $i + 1 end)] | if any($c[]; . == 0 or . == 65533) then error("NUL or U+FFFD in " + f) elif . == "" then error("empty " + f) else . end;
{
  "import_rag_files_config": {
    "gcs_source": {
      "uris": [($uri | text("gcs-uri.txt"))]
      },
    "rebuild_ann_index": ($rebuild == "true")
  }
}') || exit 1
TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
printf '%s' "$BODY" | curl -q --globoff --fail-with-body -X POST \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
--data-binary @- \
"https://${API_HOST}/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/ragCorpora/${CORPUS_ID}/ragFiles:import" )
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

Not in the official docs: the call returns a long-running `Operation` (`serviceusage.services.generateServiceIdentity`, Discovery `serviceusage.v1beta1`). Poll its `name` with `GET https://serviceusage.googleapis.com/v1beta1/OPERATION_NAME` (`operations.get`) until `done` is `true`, stop on `error`, and then check the RAG Engine service agent as above before granting the key.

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

Adapted (not in the official docs): the source wrote `PROJECT_ID = YOUR_PROJECT_ID` (spaces around `=`, which is not a shell assignment) and set `DISPLAY_NAME` while the request body uses `${CORPUS_DISPLAY_NAME}`; the assignments were rewritten as shell assignments, and the display name comes from a file instead. Also added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`, and double-quoted the URL. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments and trace; `TOKEN` is not exported to `curl` (Notes). The same `case` check picks the host (Notes). The display name is read from `corpus-display-name.txt` (UTF-8, trailing newlines dropped; U+FFFD, which `jq` writes for invalid bytes, or NUL stops it) in `RUN_DIR` (an empty directory made for this run only and not shared with another run); the body is built with `jq` (Notes). `PROJECT_ID` must be ASCII letters, digits and `-` only (Notes). Each input file is read once, at most 1 MiB + 1 byte (`head -c` piped to `jq --rawfile ... /dev/stdin` with `pipefail`, so a failed read stops it), and one over 1 MiB stops it before the token (a local guard, not an API limit).

```bash
PROJECT_ID=YOUR_PROJECT_ID
LOCATION=YOUR_RAG_ENGINE_LOCATION
KMS_KEY_NAME=YOUR_KMS_KEY_NAME

( set +x; set +a; unset TOKEN BODY API_HOST
CDPATH= cd -- "${RUN_DIR:?set RUN_DIR}/." || exit 1
case "${LOCATION}" in
  us-central1|us-east4|us-east1|europe-west3|europe-west4|asia-east1|asia-northeast1|asia-northeast3|asia-south1|asia-southeast1|europe-central2|europe-north1|europe-southwest1|europe-west1|europe-west2|europe-west6|europe-west8|europe-west9|us-east5|us-south1|us-west1|us-west4) API_HOST="${LOCATION}-aiplatform.googleapis.com" ;;
esac
[ -n "${API_HOST:-}" ] || { echo "unsupported LOCATION" >&2; exit 1; }
LOWER=abcdefghijklmnopqrstuvwxyz DIGIT=0123456789
case "${PROJECT_ID}" in ""|*[^$LOWER$DIGIT-]*) echo "unsupported PROJECT_ID" >&2; exit 1 ;; esac
BODY=$(set -o pipefail; head -c 1048577 corpus-display-name.txt | jq -n --rawfile name /dev/stdin --arg kms "$KMS_KEY_NAME" 'def text(f): if utf8bytelength > 1048576 then error(f + " is larger than 1 MiB") else . end | explode as $c | .[:reduce range($c | length) as $i (0; if $c[$i] == 10 then . else $i + 1 end)] | if any($c[]; . == 0 or . == 65533) then error("NUL or U+FFFD in " + f) elif . == "" then error("empty " + f) else . end;
{
      "display_name" : ($name | text("corpus-display-name.txt")),
      "encryption_spec" : {
        "kms_key_name" : $kms
      }
    }') || exit 1
TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
printf '%s' "$BODY" | curl -q --globoff --fail-with-body -X POST \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
--data-binary @- \
"https://${API_HOST}/v1/projects/${PROJECT_ID}/locations/${LOCATION}/ragCorpora" )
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
- Corrected from the official docs: the import REST sample sets `REBUILD_ANN_INDEX=<true/false>` (a shell redirection, not an assignment) and writes `"uris": '\""${GCS_URI}"\"',` (followed by a trailing comma); here `REBUILD_ANN_INDEX=true`, the trailing comma is removed, and `uris` is rewritten to the array form that the Discovery document (`aiplatform.v1beta1`) defines for `GcsSource.uris` (the official example passes a single string).
- Corrected from the official docs: `gcloud beta services identity create --service=aiplatform.googleapis.com --projects=PROJECT_ID` was replaced by `--project=PROJECT_ID`.
- Source inconsistency: the steps to create the RAG Engine service agent call `generateServiceIdentity` for `aiplatform.googleapis.com`, while the key is granted to `service-YOUR_PROJECT_NUMBER@gcp-sa-vertex-rag.iam.gserviceaccount.com`; the source does not say how the two relate, and only says to verify afterwards that the RAG Engine agent exists. gcloud 593.0.0 (`surface/services/identity/create.py`) prints `Service identity created: {email}` when the response has `email`, otherwise `Service identity created`.
- Corrected from the official docs: the CMEK REST sample assigns `PROJECT_ID = YOUR_PROJECT_ID` (spaces around `=`) and sets `DISPLAY_NAME = YOUR_RAG_CORPUS_DISPLAY_NAME` while the body reads `${CORPUS_DISPLAY_NAME}`; the assignments were written as `PROJECT_ID=YOUR_PROJECT_ID`, and the name is read from `corpus-display-name.txt`.
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body` or `--globoff` (no `{}[]` globbing) and leave the `aiplatform` URLs unquoted; the examples double-quote them.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell. Logging settings are not from the docs.
- Corrected from the official docs: the CMEK Python sample calls `vertexai.init(project=PROJECT_ID)` without `location=LOCATION`. google-cloud-aiplatform 2.10.0 then takes the location from `GOOGLE_CLOUD_REGION` or `CLOUD_ML_REGION`, else `us-central1` (`initializer.py`, `constants/base.py`), not the key's region; the example passes `location=LOCATION`.
- Adapted from the official docs: the `case` check sends the token only to `LOCATION-aiplatform.googleapis.com` when `LOCATION` is one of the 22 regions of the Supported regions table in [rag-overview.md](./rag-overview.md) (https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview), and stops otherwise; `global`, `us` and `eu` are not in the table. The Python examples raise `SystemExit` before `vertexai.init` for any other `LOCATION`.
- Adapted from the official docs: the source splices shell variables into a single-quoted `-d '...'` body. The free-text display name is read from `corpus-display-name.txt` by `jq -n --rawfile` (jq 1.6 or later), so it is in no process argument, and the body is sent with `--data-binary @-`, so quotes and `$(...)` stay literal; the import's Cloud Storage URI (object names can hold spaces and quotes) is read from `gcs-uri.txt` the same way. `TREE_DEPTH` / `LEAF_COUNT` pass a digits-only `case` check and go in with `tonumber`, and `REBUILD_ANN_INDEX` must be `true` or `false` (Discovery `aiplatform.v1`: `treeDepth` and `leafCount` are integers, `rebuildAnnIndex` a boolean).
- The source's retrieval strategy table has no header for its third column; it is named Characteristics here.
- Adapted from the official docs: the REST examples stop before the token unless `PROJECT_ID` is ASCII letters, digits and `-` only and `CORPUS_ID` digits (the API returns a numeric corpus ID, [use-metadata-search.md](./use-metadata-search.md)); `TREE_DEPTH` must be 2 or 3, the acceptable values in the table below, so a `/`, `?` or `#` in it cannot change the request path.

## Related

- [deployment-modes.md](./deployment-modes.md)
- [vector-db-choices.md](./vector-db-choices.md)
- [manage-your-rag-corpus.md](./manage-your-rag-corpus.md)
