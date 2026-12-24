---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/send-chat-prompts-gemini
---

# Send chat prompts to Gemini

How to send text and multi-turn chat prompts to a Gemini model on Gemini Enterprise Agent Platform (formerly Vertex AI) with the Google Gen AI SDK or the REST API. Also covers streaming versus non-streaming responses and how multi-turn chat is billed.

## Signature / Usage

### Python: set up and generate text

Requires ADC (gcp-auth.md in overview-setup-sdk).

```
pip install --upgrade google-genai
```

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

```python
from google import genai
from google.genai.types import HttpOptions

client = genai.Client(http_options=HttpOptions(api_version="v1"))
response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents="How does AI work?",
)
print(response.text)
# Example response:
# Okay, let's break down how AI works. It's a broad field, so I'll focus on the ...
#
# Here's a simplified overview:
# ...
```

### Python: streaming chat

Adapted (not in the official docs): chunks with no text are skipped; the source's loop prints `None` for them (Notes). Caution: for testing; the loop prints text before the final `finish_reason`; for users, buffer per candidate and show it only after `prompt_feedback` and an allowed final reason (process-blocked-responses.md in safety-responsible-ai).

```python
from google import genai
from google.genai.types import HttpOptions

client = genai.Client(http_options=HttpOptions(api_version="v1"))
chat_session = client.chats.create(model="gemini-3.5-flash")

for chunk in chat_session.send_message_stream("Why is the sky blue?"):
    if chunk.text:
        print(chunk.text, end="")
# Example response:
# The
#  sky appears blue due to a phenomenon called **Rayleigh scattering**. Here's
#  a breakdown of why:
# ...
```

### REST: multi-turn request

Replace `LOCATION`, `PROJECT_ID`, `MODEL_ID`, `GENERATE_RESPONSE_METHOD` (`streamGenerateContent` or `generateContent`), `TEXT1`, `TEXT2` and `TEMPERATURE` before sending.

Caution (not in the official docs): for testing; chunks print before the final `finishReason` (for users, see process-blocked-responses.md in safety-responsible-ai).

Adapted (not in the official docs): the body goes to `curl` on stdin (`-d @-`) instead of through `request.json`, so a leftover file cannot be sent; each `parts` is an array (Notes). `TEXT1` and `TEXT2` are JSON string contents: JSON-escape the text (`printf %s "$TEXT" | jq -Rs .`, drop the outer quotes). Added `--fail-with-body` (HTTP errors exit non-zero). Added `--no-buffer` and `--globoff` (Notes). The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments, trace and environment (Notes). A `case` check picks the host from `LOCATION` (`global`, `us`, `eu` or a region such as `us-central1`) and stops on other values (Notes).

```bash
LOCATION="LOCATION"
( set +x; set +a; unset TOKEN API_HOST
LOWER=abcdefghijklmnopqrstuvwxyz DIGIT=0123456789
case "${LOCATION}" in
  global) API_HOST="aiplatform.googleapis.com" ;;
  us) API_HOST="aiplatform.us.rep.googleapis.com" ;;
  eu) API_HOST="aiplatform.eu.rep.googleapis.com" ;;
  *[^$LOWER$DIGIT-]*|-*|*-*-*|*[$DIGIT]*-*|*-[$DIGIT]*|*[$DIGIT]*[$LOWER]*) ;;
  *-*[$DIGIT]) API_HOST="${LOCATION}-aiplatform.googleapis.com" ;;
esac
[ -n "${API_HOST:-}" ] || { echo "unsupported LOCATION" >&2; exit 1; }
TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --globoff --fail-with-body -X POST \
     --no-buffer \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @- \
     "https://${API_HOST}/v1/projects/PROJECT_ID/locations/${LOCATION}/publishers/google/models/MODEL_ID:GENERATE_RESPONSE_METHOD" << 'EOF'
{
  "contents": [
    {
      "role": "user",
      "parts": [{ "text": "TEXT1" }]
    },
    {
      "role": "model",
      "parts": [{ "text": "What a great question!" }]
    },
    {
      "role": "user",
      "parts": [{ "text": "TEXT2" }]
    }
  ],
  "generation_config": {
    "temperature": TEMPERATURE
  }
}
EOF
)
```

## Notes

- Adapted from the official docs: the official example passes a single object for `parts`; the Discovery document (`aiplatform.v1`) defines `Content.parts` as an array, so the example wraps each in an array.
- REST replacements: `GENERATE_RESPONSE_METHOD` is `streamGenerateContent` (streamed as it's generated, to reduce perceived latency) or `generateContent` (returned after it's fully generated); `LOCATION` is the region to process the request (endpoint location; check processing per model); `PROJECT_ID` is your project ID; `MODEL_ID` is the model ID of the multimodal model; `TEXT1` is the first prompt of the multi-turn conversation (for example `What are all the colors in a rainbow?`); `TEXT2` is the second prompt (for example `Why does it appear when it rains?`), both JSON-escaped (see the Adapted line); the `model` turn is a sample: use the last response's `candidates[0].content`; `TEMPERATURE` controls randomness in token selection during sampling when `topP` and `topK` are applied (`1.0` is the recommended starting value; increase it if the response is too generic, too short or a fallback response; increasing it to at least `0.1` may help if the model enters infinite generation).
- Agent Studio console parameters: Model; Region; Temperature; Output token limit (maximum tokens generated; a token is approximately four characters, 100 tokens are roughly 60-80 words); Add stop sequence (optional, up to five; generation stops when one is met and it isn't included in the response); under Advanced, Top-K (`1` is greedy decoding, `3` selects from the three most probable tokens using temperature), Top-P (tokens are selected from most to least probable until their probabilities sum to top-P; `0` gives the least variable results), and Enable Grounding.
- Gemini 3 and Gemini 4 models ignore custom `temperature`, `top_p` and `top_k` (get-started-with-gemini-4.md in overview-setup-sdk), so the two items above don't tune them.
- Multi-turn behavior: the source says "Gemini Enterprise Agent Platform locally stores the initial content and prompts that you sent to the model" and sends all of it with each subsequent request, so the input cost of each message is a running total of everything already sent. For a sufficiently large initial content, use context caching (`cached_content`: context-cache-use.md in context-cache-batch-inference; Gemini 4: implicit only, get-started-with-gemini-4.md). The source doesn't say which component "locally" refers to; see the next three lines.
- Who resends the history (not in the official docs), SDK: a chat session (`client.chats.create`) keeps it. In google-genai 3.6.1 the second `send_message` request carried the first user turn, the model reply and the new turn (measured with a mock transport; streaming and async weren't measured).
- Who resends the history, REST: the caller resends prior turns in `contents`, as the REST example does. The Discovery document (`aiplatform.v1`, revision 20261114) defines it for multi-turn queries as "conversation history + latest request".
- Resent turns are part of the request, so they count toward input tokens: the source's running total above, and `promptTokenCount` "includes any text, images, or other media provided in the request" (same Discovery document, https://aiplatform.googleapis.com/$discovery/rest?version=v1, retrieved 2026-11-24).
- System instructions can set a persona (for example a customer-service chatbot); see the system instructions code samples page.
- The source states the Google Gen AI SDK can be used if you are using Gemini 2.5 Flash. The source examples use differing model IDs (`gemini-3.8-flash`, `gemini-3.5-flash`, `gemini-2.5-flash`, `gemini-3-flash-preview`).
- The Python example uses the Google Gen AI SDK (`google-genai`) against Agent Platform; Gemini Developer API keys of Google AI Studio belong to the `google-gemini-api` skill.
- Adapted from the official docs: the source prints `chunk.text` directly. In google-genai 3.6.1 it is `None` for a chunk with no text parts (for example one with only a finish reason), so the loop skips those chunks.
- Adapted from the official docs: added `--no-buffer` for `streamGenerateContent` (`man curl` 8.7.1: "Disables the buffering of the output stream."); it changes only curl's output.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/send-chat-prompts-gemini (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body` or `--globoff`.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples pass `TOKEN` as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style"; `printf` is a shell builtin, `<(...)` needs bash or zsh). `--fail-with-body` needs curl 7.76.0 or later (same manual: "Added in 7.76.0."). `-q` comes first (`-q, --disable`: "If used as the first parameter on the command line, the curlrc config file is not read or used."), so a `.curlrc` `trace` line cannot log the headers. The subshell starts with `set +x` (no token tracing), `set +a` (an inherited `set -a` would export `TOKEN` to `curl`) and `unset` (drops an inherited `export TOKEN`). On gcloud 593.0.0, `log_http=false` still logged the token.
- Adapted from the official docs: the source's curl host `LOCATION-aiplatform.googleapis.com` would be `global-aiplatform.googleapis.com` for `global`; the example uses `aiplatform.googleapis.com` there, uses the locations page's hosts for exactly `us` and `eu` (https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations, retrieved 2026-11-24), and otherwise stops unless the value is exactly lowercase letters, `-`, lowercase letters, digits. The character sets are spelled out (no locale ranges); `[^...]` replaces `[!...]`, which interactive zsh history-expands.
- Adapted from the official docs: the source writes the body with `cat > request.json` and sends it with `-d @request.json`. The here-document goes to `curl` directly here (`man curl` 8.7.1, `-d`: "the rest should be a file name to read the data from, or - if you want curl to read the data from stdin"), so no file is created and an existing `request.json` is neither sent nor changed.
- File inputs beyond this page: `gemini-helium`, `gemini-4-neon`, `gemini-4-hydrogen` and `gemini-4-carbon` (and their cyber variants) accept Microsoft Office and OpenDocument files directly and can slice files (page ranges, sheets, content layers). `gemini-4-argon`, `gemini-4-argon-cyber-permissive`, Gemini 3 and Gemini 2.5 models can't. Static file slicing is GA in `GenerateContent` and Preview in the Interactions API (`v1beta1`): https://docs.cloud.google.com/gemini/platform/models/capabilities/document-understanding#slice-documents (retrieved 2026-12-24).

## Related

- [control-generated-output.md](./control-generated-output.md)
- [system-instruction-introduction.md](./system-instruction-introduction.md)
