<!-- source: https://code.claude.com/docs/en/self-hosted-agent-proxy-credentials.md / last verified: 2026-12-23 -->

# Self-hosted Agent Proxy credentials

Public beta, Linux. Keep secret values on the proxy side with secret references, and control the proxy's cloud identity.

## Signature / Usage

A secrets file entry:

```yaml
example-api-token:
  material: file:/etc/agent-proxy/secrets/example-api-token
  allowed_hosts: [api.example.com]
```

## Options / Props

| Name | Description |
| --- | --- |
| `secret:<id>` | Value of a claude.ai credential that names a secrets file entry |
| `material` | `file:<path>`, `env:<NAME>`, `aws-secretsmanager:<arn-or-name>`, or `gcp-secretmanager:projects/<project>/secrets/<secret>/versions/<version>`; don't use `inline:` |
| `allowed_hosts` | Required; exact host or `*.` plus a domain you control. It, not the credential's hosts, decides where the secret may go |
| `SELF_HOSTED_AGENT_PROXY_ACCEPT_INLINE_SECRETS=false` | Refuse secrets and tokens saved in organization settings |
| `SELF_HOSTED_AGENT_PROXY_BLOCK_DANGEROUS_CLOUD_CALLS` | `all` or a list such as `secrets,credentials`; best-effort blocks on calls made with the proxy's cloud identity |

## Notes

- On a VM make the secrets file mode 640 `root:agent-proxy`. The file is read at start only; `file:` values are re-read on each request, `env:` values at start. In Kubernetes mount `file:` values as whole read-only volumes (`subPath` mounts don't update).
- Keep Anthropic's hosts out of `allowed_hosts`. Requests carrying a saved credential over plain HTTP are refused with 403; `allowed_hosts` doesn't limit the port.
- Refusing inline secrets doesn't stop Anthropic from storing what you save in organization settings, and checks still carry values your sessions' requests hold.
- Cloud-call blocks are best effort: rely on the identity's AWS permissions or Google Cloud roles as the real limit. Use `all` where possible; an unknown value stops the proxy from starting. Confirm the `agent_proxy_dangerous_cloud_calls_blocked` log line after a restart.
- Source: https://code.claude.com/docs/en/self-hosted-agent-proxy-credentials.md, fetched 2026-12-23

## Related

- [Self-hosted Agent Proxy](./self-hosted-agent-proxy.md)
- [Agent Proxy request hooks](./self-hosted-agent-proxy-hooks.md)
- [What the Agent Proxy sends to Anthropic](./self-hosted-agent-proxy-data.md)
- [Agent Proxy reference](./self-hosted-agent-proxy-reference.md)
