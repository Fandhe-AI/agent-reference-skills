<!-- source: https://code.claude.com/docs/en/self-hosted-agent-proxy-data.md / last verified: 2026-12-23 -->

# What the self-hosted Agent Proxy sends to Anthropic

Public beta, Linux. Data flow, request checks, API calls, and GitHub traffic.

## Signature / Usage

Redact values from checks with proxy environment variables; a hook test command shows what a hook receives (snippet taken from https://code.claude.com/docs/en/self-hosted-agent-proxy-hooks.md):

```sh
printf '%s\r\n' 'GET https://git.example.com:443/ HTTP/1.1' 'Host: git.example.com' '' | env -i PATH=/usr/local/bin:/usr/bin:/bin CLAUDE_AGENT_PROXY_REQUEST_ID=0 CLAUDE_AGENT_PROXY_BODY_TRUNCATED=0 <hooks folder>/request
```

## Options / Props

| Traffic | What Anthropic receives |
| --- | --- |
| Request check | Method, scheme, host, port, path, content length; by default the whole query string and header values including cookies and API keys in headers other than `Authorization`; the session credential. No bodies today |
| Anthropic API calls | Model calls, connector calls and the transcript |
| Relayed GitHub traffic (Anthropic-managed git) | The whole request (cookies, query, body) and GitHub's response, minus `Authorization`, `Proxy-Authorization` and stripped headers |
| Proxy's own calls | Short-lived tokens, credential redemption, a heartbeat about every 30 seconds, the relay CA |

## Notes

- The proxy removes `Authorization` on requests to `anthropic.com`, `claude.ai`, `claude.com` (other than `api.anthropic.com`), GitHub hosts, plain HTTP, and by default requests it adds a credential to; otherwise a session's own sign-in (such as `.netrc`) is forwarded to the host.
- Cloud identity credentials and secrets-file values are not sent to Anthropic unless a service echoes them or `allowed_hosts` includes an Anthropic host.
- To limit what Anthropic receives, redact or strip values, use a request hook, or use secret references.
- Source: https://code.claude.com/docs/en/self-hosted-agent-proxy-data.md, fetched 2026-12-23

## Related

- [Self-hosted Agent Proxy](./self-hosted-agent-proxy.md)
- [Agent Proxy credentials](./self-hosted-agent-proxy-credentials.md)
- [Agent Proxy request hooks](./self-hosted-agent-proxy-hooks.md)
- [Agent Proxy reference](./self-hosted-agent-proxy-reference.md)
