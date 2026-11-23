---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/ground-responses-using-rag
---

# Ground responses using RAG Engine

Grounding connects model responses to verifiable sources; the recommended best practice is retrieval-augmented generation (RAG), where retrieval is usually done with a search engine over an index embedded with the semantic meaning of the source text. RAG Engine on Gemini Enterprise Agent Platform is selected as the grounding source in Agent Studio by choosing a corpus, or passed as a `retrieval` tool in a `generateContent` request.

## Signature / Usage

### Agent Studio (Google Cloud console)

1. Go to the **Agent Studio** page.
2. In the side panel, under **Model settings**, go to the **Grounding** section and turn on the **Your data** toggle.
3. In the configuration pane, select **RAG Engine** as the grounding source.
4. From the **Corpus** list, select your corpus name.
5. In the **Top-K Similarity** field, select **20**, which is the default.
6. Click **Save**.

### REST

Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/retrieval-and-ranking (a `GenerateContent` call that retrieves from a RAG corpus through the `retrieval.vertex_rag_store` tool, with reranking):

Adapted (not in the official docs): added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero instead of looking like success. The access token is read into `TOKEN` first with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell. `contents`, `parts`, `tools` and `rag_resources` are arrays, and the body is built with `jq` from the prompt in `prompt.txt` (write `INPUT_PROMPT` there first) and sent on standard input; replace `SIMILARITY_TOP_K` with a number, or drop `--argjson top_k ...` and `top_k: $top_k,` to use the default (Notes). A `case` check picks the host from `LOCATION` (`global`: `aiplatform.googleapis.com` with `locations/global`; any other value must be exactly letters, `-`, letters, digits, such as `us-central1`).

```bash
LOCATION="LOCATION"
( set +x; set +a; unset TOKEN BODY API_HOST
LOWER=abcdefghijklmnopqrstuvwxyz DIGIT=0123456789
case "${LOCATION}" in
  global) API_HOST="aiplatform.googleapis.com" ;;
  *[^$LOWER$DIGIT-]*|-*|*-*-*|*[$DIGIT]*-*|*-[$DIGIT]*|*[$DIGIT]*[$LOWER]*) ;;
  *-*[$DIGIT]) API_HOST="${LOCATION}-aiplatform.googleapis.com" ;;
esac
[ -n "${API_HOST:-}" ] || { echo "unsupported LOCATION" >&2; exit 1; }
BODY=$(jq -n --rawfile prompt prompt.txt --argjson top_k SIMILARITY_TOP_K '{
  contents: [{role: "user", parts: [{text: ($prompt | rtrimstr("\n"))}]}],
  tools: [{retrieval: {disable_attribution: false, vertex_rag_store: {
    rag_resources: [{rag_corpus: "RAG_CORPUS_RESOURCE"}],
    rag_retrieval_config: {top_k: $top_k,
      ranking: {rank_service: {model_name: "RANKER_MODEL_NAME"}}}}}}]}') || exit 1
TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
printf '%s' "$BODY" | curl -q --fail-with-body -X POST \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
--data-binary @- \
"https://${API_HOST}/v1/projects/PROJECT_ID/locations/${LOCATION}/publishers/google/models/MODEL_NAME:GENERATION_METHOD" )
```

## Notes

- Mix-and-match building: services and component APIs that implement the RAG lifecycle, such as the Agent Search on Gemini Enterprise Agent Platform Builder API, let you implement a RAG solution with the Grounding generation API (implement grounding, or link to a retrieval provider for the complete RAG lifecycle), the Document layout parser (Document AI and Gemini for document understanding, https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/layout-parser-integration), Gemini Enterprise Agent Platform Vector Search (a highly performant search service with a high-quality vector database), and the Check grounding API (compares RAG output with the retrieved facts so that all statements are grounded before the response is returned).
- REST replacements (from the retrieval and ranking page): `PROJECT_ID`; `LOCATION` (the region to process the request); `MODEL_NAME` (for example `gemini-3.8-flash`); `GENERATION_METHOD` (`generateContent` or `streamGenerateContent`); `INPUT_PROMPT`; `RAG_CORPUS_RESOURCE` (format `projects/{project}/locations/{location}/ragCorpora/{rag_corpus}`); `SIMILARITY_TOP_K` (optional, the number of top contexts to retrieve); `RANKER_MODEL_NAME` (the reranking model, for example `semantic-ranker-default@latest`).
- `LOCATION` and `global`: the retrieval and ranking page defines `LOCATION` as a region, and the RAG Engine supported regions table (https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview#supported-regions) does not list `global`, so create the corpus in a listed region. The RAG quickstart's Python sample does call `generate_content` with `location="global"` on a corpus created in `us-east5`; the docs do not otherwise say whether this REST call accepts `global`.
- Adapted from the official docs: the source's curl host `LOCATION-aiplatform.googleapis.com` would be `global-aiplatform.googleapis.com` for `global`; the example uses `aiplatform.googleapis.com` there (the path keeps `locations/global`) and stops for values that are neither `global` nor exactly lowercase letters, `-`, lowercase letters, digits. The character sets are spelled out (no locale ranges); `[^...]` replaces `[!...]`, which interactive zsh history-expands.
- Adapted from the official docs: the official example passes a single object for `contents`, `parts`, `tools` and `vertex_rag_store.rag_resources`; the Discovery document (`aiplatform.v1`) defines `GenerateContentRequest.contents`, `Content.parts`, `GenerateContentRequest.tools` and `VertexRagStore.ragResources` as arrays, so the example wraps each in an array. The source puts `INPUT_PROMPT` in a single-quoted `-d '{...}'` body; the example reads the prompt from `prompt.txt` with `jq -n --rawfile` (jq 1.6 or later; one final newline is dropped), so the prompt is neither shell code nor a process argument, and quotes or newlines in it cannot break the JSON; `SIMILARITY_TOP_K` goes in with `--argjson` (a number; jq stops if it is not valid JSON), and the body is sent with `--data-binary @-`.
- The snippet also uses snake_case field names; `SIMILARITY_TOP_K` is the `--argjson top_k` argument (a number).
- Search tools such as `googleSearch` can't be combined with non-search tools such as the RAG Engine `retrieval` tool in one `generateContent` request (see grounding-with-google-search.md).
- RAG Engine itself (corpora, import, retrieval) is documented at https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/rag-overview.
- Responsible AI and safety filters: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai
- The source page has no code block; the snippet is borrowed from the RAG Engine retrieval and ranking page.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/ground-responses-using-rag (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/rag-engine/retrieval-and-ranking (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body`.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell. Logging settings are not from the docs. Measured on gcloud 593.0.0 only: `log_http=false` still logged the token.

## Related

- [overview.md](./overview.md)
- [grounding-with-vertex-ai-search.md](./grounding-with-vertex-ai-search.md)
- [grounding-with-google-search.md](./grounding-with-google-search.md)
