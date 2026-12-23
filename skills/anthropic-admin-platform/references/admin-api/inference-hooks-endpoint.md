<!-- source: https://platform.claude.com/docs/en/manage-claude/inference-hooks-endpoint / last verified: 2026-12-23 -->

# Develop an Inference hooks integration

Build the AI security server that receives signed Inference hooks requests, verifies them, and returns allow or deny verdicts.

## Signature / Usage

```python
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

class VerdictHandler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def do_POST(self):
        self.rfile.read(int(self.headers.get("Content-Length", 0)))
        verdict = b'{"action": "allow"}'
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(verdict)))
        self.end_headers()
        self.wfile.write(verdict)

ThreadingHTTPServer(("", 8000), VerdictHandler).serve_forever()
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `type` | request field | `"prompt"`, `"tool_call"` or `"file"`; for an unrecognized value return `allow` (not an error status) |
| `request_id` | request field | Opaque per-inference identifier; equals `webhook-id` header |
| `actor` | request field | `{type: "user", id, email_address, groups}`; `id`, `email_address`, `groups` can each be null. `groups` is a list of `{name}`; empty means no groups, null or absent means unknown (always when `id` is null, such as a connection test), so apply a default policy, not "no groups"; names can repeat and change |
| `source.application` | request field | Open string; known values `claude-ai`, `claude-code`, `cowork`, `config-test` |
| `source.client` | request field | `mobile`, `desktop`, `web`, `cli`, `ide`, or null / absent (unknown; treat new values as null). Normally the app of the latest user message (file frame: the uploading app); a computer session controlled from a phone can report the computer. Advisory only, like `source.application`: not a trust boundary |
| `messages` | request field | Transcript array of `{role, content[]}`; content block types: `text`, `tool_use`, `tool_result`, `attachment`. On a `tool_call` frame only the latest assistant message; absent on `file` frames |
| `tool_use.tool_info` | tool_call frame only | `{type: platform \| application \| third_party \| client, tool_type?, toolset_name?, origin?, verified_origin?}`; absent fields are left out, never null; do not allow on name or `type` alone |
| `file` | file frame (beta) | `{file_name, media_type, size_bytes, sensitivity_labels, content}`; `content` is `{type: base64, data}` or `{type: not_sent, reason}` |
| `action` | verdict field | `"allow"` or `"deny"`, required |
| `deny_reason` | verdict field | String, max 500 chars, shown to end user on deny (on a file frame it might not reach them) |
| `reference_id` | verdict field | Max 50 chars `[A-Za-z0-9._:/-]`, your own correlation ID, recorded in Activity Feed |
| `webhook-id` / `webhook-timestamp` / `webhook-signature` | headers | Standard Webhooks signature headers; HMAC-SHA256 over `{id}.{timestamp}.{raw body}` |

## Notes

- Frames never exceed 64 MiB (prompt transcripts are normally under about 10 MB; a file frame with content is about a third larger than the file, up to about 40 MiB at the default 30 MB limit); raise your server's request body size limit above common small defaults (nginx 1MB, Express 100kB). A rejected body (HTTP 413) is a webhook failure
- Verdict timeout 1-10000 ms (default 5000; also for tool call frames); file frames use their own File verdict timeout (default 10000). Anthropic retries exactly once, after 100ms, only on connection failure; the retry reuses the same `webhook-id` and signature
- One verdict covers a whole tool call frame; a deny stops all its tool calls. One file can arrive in several frames, each with its own `request_id`; decide only from the frame. Treat file frame fields as untrusted and keep them out of general logs
- Any non-`allow`/`deny` `action`, non-200 status, or unparseable/oversized body is a webhook failure (not a deny) and falls through to failure handling
- Verify raw request bytes before JSON parsing; decode the signing secret with a standard (not URL-safe) base64 decoder
- Reject unsigned requests once your organization has a signing secret; the pre-first-save connection test is the only exception
- Source IPs originate from `160.79.104.0/21` or `153.61.216.0/21` (outbound ranges, not inbound; the inbound ranges do not cover all of them); allowlisting is not a substitute for signature verification
- Source: https://platform.claude.com/docs/en/manage-claude/inference-hooks-endpoint (retrieved 2026-12-23)
- A server that allows unknown frames allows every file until you add file rules
- Must tolerate unknown top-level fields, unknown `metadata` keys, new `source.application`/`source.client`/`actor.type` values, and unrecognized content block types (forward compatibility)

## Related

- [inference-hooks](./inference-hooks.md)
- [inference-hooks-configuration](./inference-hooks-configuration.md)
- [inference-hooks-file-checks](./inference-hooks-file-checks.md)
