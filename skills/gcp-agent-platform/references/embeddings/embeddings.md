---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings
---

# Embeddings overview

Embeddings are numerical representations of text, images, or videos (arrays of floating point numbers called vectors) that capture relationships between inputs. The length of the array is the vector's dimensionality, and the numerical distance between two vectors indicates the similarity of the inputs. Gemini Enterprise Agent Platform supports text and multimodal embedding models.

## Signature / Usage

### Request a text embedding (REST)

Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-text-embeddings. Save the request body in `request.json` first (see [get-text-embeddings.md](./get-text-embeddings.md)).

Adapted (not in the official docs): added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero instead of looking like success. The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X POST \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/gemini-embedding-001:predict" )
```

## Notes

- Text embeddings use cases listed by the source: semantic search (search text ranked by semantic similarity); classification (return the class of items whose text attributes are similar to the given text); clustering (cluster items whose text attributes are similar to the given text); outlier detection (return items where text attributes are least related to the given text); conversational interface (clusters groups of sentences which can lead to similar responses, like in a conversation-level embedding space).
- Multimodal embeddings use cases listed by the source: image and text (image classification, image search, recommendations based on images); image, text, and video (recommendations based on videos (similarity search), video content search, semantic search that returns ranked frames for a text query, similarity search that returns videos for a video or image input, video classification).
- The inputs are the main influence on the orientation of the embedding space: the page's book example shows that title-only inputs can place books with different summaries close together, while title plus summary moves them apart.
- The source also describes a book recommendation chatbot and an online retail example (image and text embeddings merged into one search and recommendation engine).
- Vertex AI is now called Gemini Enterprise Agent Platform; API names such as `aiplatform.googleapis.com` keep the old name.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Further reading linked by the source: Vector Search overview (https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/overview), Responsible AI (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai), and Get multimodal embeddings (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/embeddings/get-multimodal-embeddings).
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body`.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell.

## Related

- [get-text-embeddings.md](./get-text-embeddings.md)
- [task-types.md](./task-types.md)
- [batch-prediction-genai-embeddings.md](./batch-prediction-genai-embeddings.md)
- [text-embeddings-api.md](./text-embeddings-api.md)
