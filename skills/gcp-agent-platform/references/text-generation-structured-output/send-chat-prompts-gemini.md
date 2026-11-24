---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/send-chat-prompts-gemini
---

# Send chat prompts to Gemini

How to send text and multi-turn chat prompts to a Gemini model on Gemini Enterprise Agent Platform (formerly Vertex AI) with the Google Gen AI SDK or the REST API. The page also covers streaming versus non-streaming responses and how multi-turn chat is billed.

## Signature / Usage

### Python: set up and generate text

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

Adapted (not in the official docs): chunks with no text are skipped; the source's loop prints `None` for them (Notes).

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

Replace the `TEXT1`, `TEXT2` and `TEMPERATURE` placeholders in the body before sending.

Adapted (not in the official docs): the body goes to `curl` on stdin (`-d @-`) instead of through `request.json`, so a leftover file cannot be sent (Notes); each `parts` is an array (Notes). `TEXT1` and `TEXT2` are JSON string contents: escape `"`, `\` and line breaks (`\"`, `\\`, `\n`). Added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero instead of looking like success. Added `--no-buffer`, so with `streamGenerateContent` `curl` writes events as they arrive. The access token is read into `TOKEN` first with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell. A `case` check picks the host from `LOCATION` (`global`: `aiplatform.googleapis.com` with `locations/global`; exactly `us` or `eu`: `aiplatform.us.rep.googleapis.com` or `aiplatform.eu.rep.googleapis.com`; any other value must be exactly letters, `-`, letters, digits, such as `us-central1`).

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
curl -q --fail-with-body -X POST \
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
- REST replacements: `GENERATE_RESPONSE_METHOD` is `streamGenerateContent` (streamed as it's generated, to reduce perceived latency) or `generateContent` (returned after it's fully generated); `LOCATION` is the region to process the request; `PROJECT_ID` is your project ID; `MODEL_ID` is the model ID of the multimodal model; `TEXT1` is the first prompt of the multi-turn conversation (for example `What are all the colors in a rainbow?`); `TEXT2` is the second prompt (for example `Why does it appear when it rains?`); `TEMPERATURE` controls randomness in token selection during sampling when `topP` and `topK` are applied (`1.0` is the recommended starting value; increase it if the response is too generic, too short or a fallback response; increasing it to at least `0.1` may help if the model enters infinite generation).
- Agent Studio console parameters: Model; Region; Temperature; Output token limit (maximum tokens generated; a token is approximately four characters, 100 tokens are roughly 60-80 words); Add stop sequence (optional, up to five; generation stops when one is met and it isn't included in the response); under Advanced, Top-K (`1` is greedy decoding, `3` selects from the three most probable tokens using temperature), Top-P (tokens are selected from most to least probable until their probabilities sum to top-P; `0` gives the least variable results), and Enable Grounding.
- Multi-turn behavior: the source says "Gemini Enterprise Agent Platform locally stores the initial content and prompts that you sent to the model" and sends all of it with each subsequent request, so the input cost of each message is a running total of everything already sent. For a sufficiently large initial content, use context caching when you create the initial model object. The source doesn't say which component "locally" refers to; the SDK and REST lines below state what was measured and what the API defines.
- Who resends the history (not in the official docs), SDK: a chat session (`client.chats.create`) keeps it. In google-genai 3.6.1 the second `send_message` request carried the first user turn, the model reply and the new turn (measured with a mock transport; streaming and async weren't measured).
- Who resends the history, REST: the caller resends prior turns in `contents`, as the REST example does. The Discovery document (`aiplatform.v1`, revision 20261114) defines it for multi-turn queries as "conversation history + latest request".
- Resent turns are part of the request, so they count toward input tokens: the source's running total above, and `promptTokenCount` "includes any text, images, or other media provided in the request" (same Discovery document, https://aiplatform.googleapis.com/$discovery/rest?version=v1, retrieved 2026-11-24).
- System instructions can steer the model (for example a persona for a customer-service chatbot); see the system instructions code samples page.
- The source states the Google Gen AI SDK can be used if you are using Gemini 2.5 Flash. The source examples use differing model IDs (`gemini-3.8-flash`, `gemini-3.5-flash`, `gemini-2.5-flash`, `gemini-3-flash-preview`); they are copied as written.
- The source shows the REST request with `generation_config` (snake_case) in the body.
- The Python example uses Application Default Credentials and the Google Gen AI SDK (`google-genai`) against Agent Platform (`GOOGLE_GENAI_USE_ENTERPRISE=True`); Gemini Developer API keys of Google AI Studio belong to the `google-gemini-api` skill.
- The source also shows Console steps, Go, Node.js, Java, C#, PowerShell and a sample JSON response. For mobile and web apps the source points to the Firebase AI Logic client SDKs.
- Adapted from the official docs: the source prints `chunk.text` directly. In google-genai 3.6.1 it is `None` for a chunk with no text parts (for example one with only a finish reason), so the loop skips those chunks.
- Adapted from the official docs: added `--no-buffer` for `streamGenerateContent` (`man curl` 8.7.1: "Disables the buffering of the output stream."); it changes only curl's output.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/send-chat-prompts-gemini (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body`.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell. Logging settings are not from the docs. Measured on gcloud 593.0.0 only: `log_http=false` still logged the token.
- Adapted from the official docs: the source's curl host `LOCATION-aiplatform.googleapis.com` would be `global-aiplatform.googleapis.com` for `global`; the example uses `aiplatform.googleapis.com` there (the path keeps `locations/global`), uses the hosts that the locations page lists for exactly `us` and `eu` (`aiplatform.us.rep.googleapis.com`, `aiplatform.eu.rep.googleapis.com`, https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations, retrieved 2026-11-24), and otherwise stops unless the value is exactly lowercase letters, `-`, lowercase letters, digits. The character sets are spelled out (no locale ranges); `[^...]` replaces `[!...]`, which interactive zsh history-expands.
- Adapted from the official docs: the source writes the body with `cat > request.json` and sends it with `-d @request.json`. The here-document goes to `curl` directly here (`man curl` 8.7.1, `-d`: "the rest should be a file name to read the data from, or - if you want curl to read the data from stdin"), so no file is created and an existing `request.json` is neither sent nor changed.

## Related

- [control-generated-output.md](./control-generated-output.md)
- [system-instruction-introduction.md](./system-instruction-introduction.md)
