<!-- source: https://code.claude.com/docs/en/self-hosted-agent-proxy-hooks.md / last verified: 2026-12-23 -->

# Self-hosted Agent Proxy request hooks and redaction

Public beta, Linux. An optional `request` executable that blocks or answers requests before Anthropic checks them, plus redaction of header and query values.

## Signature / Usage

Example hook (blocks `DELETE` to `git.example.com` or any IPv4 address; assumes override headers are stripped):

```sh
#!/bin/sh
read -r method target _ || exit 1
host=${target#*://}
host=${host%%[:/]*}
case "$host" in
git.example.com) ;;
*[!0-9.]*) exit 0 ;;
esac
if [ "$method" = DELETE ]; then
  echo "deletes are blocked by our proxy rules" >&2
  exit 2
fi
exit 0
```

Test it as the proxy account:

```sh
printf '%s\r\n' 'GET https://git.example.com:443/ HTTP/1.1' 'Host: git.example.com' '' | env -i PATH=/usr/local/bin:/usr/bin:/bin CLAUDE_AGENT_PROXY_REQUEST_ID=0 CLAUDE_AGENT_PROXY_BODY_TRUNCATED=0 <hooks folder>/request
```

## Options / Props

| Exit | Result |
| --- | --- |
| `0` | Pass; Anthropic checks the request |
| `2` | Block with 403; stderr is the body |
| `3` | Respond with stdout as the whole HTTP/1.1 response |
| other, signal, timeout, or empty exit 3 | 503; no fallback to Anthropic's check |

## Notes

- Location: `SELF_HOSTED_AGENT_PROXY_HOOKS_DIR`. The file and every directory above it must be owned by root or the proxy account and not group- or world-writable. A missing hook starts the proxy without one and logs `agent_proxy_hook_missing`.
- Runs for hosts other than `api.anthropic.com`, on any port and on plain HTTP. It reads the request on stdin in absolute form with real header and query values; it can't add credentials, change headers or change the destination.
- Put every rule in one hook and allow by exact match; strip override headers such as `X-HTTP-Method*` when rules depend on method or path.
- Redaction: `SELF_HOSTED_AGENT_PROXY_REDACT_HEADERS`, `_REDACT_QUERY_KEYS` (best effort) replace values only in Anthropic's check; `_STRIP_HEADERS` removes the header from every decrypted request (a trailing `*` works only here). Redaction doesn't apply to paths or relayed GitHub traffic, and can stop block rules that compare the value from matching.
- Source: https://code.claude.com/docs/en/self-hosted-agent-proxy-hooks.md, fetched 2026-12-23

## Related

- [Self-hosted Agent Proxy](./self-hosted-agent-proxy.md)
- [Agent Proxy credentials](./self-hosted-agent-proxy-credentials.md)
- [What the Agent Proxy sends to Anthropic](./self-hosted-agent-proxy-data.md)
- [Agent Proxy reference](./self-hosted-agent-proxy-reference.md)
