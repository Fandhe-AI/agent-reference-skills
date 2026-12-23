<!-- source: https://code.claude.com/docs/en/self-hosted-agent-proxy-troubleshooting.md / last verified: 2026-12-23 -->

# Update and troubleshoot the self-hosted Agent Proxy

Public beta, Linux. Updating the proxy, replacing its key, responding to leaks, health checks, and common errors.

## Signature / Usage

Record the version, then update:

```bash
sudo -u agent-proxy -H /var/lib/agent-proxy/.local/bin/claude --version
```

```bash
sudo -u agent-proxy -H /var/lib/agent-proxy/.local/bin/claude update
```

## Options / Props

| Symptom | Check |
| --- | --- |
| `/readyz` 503 | Key wrong, expired or revoked, address not allowed, or API unreachable; read `doctor`'s `API:` line |
| Session error `reach the self-hosted agent proxy at` | Proxy running, name resolves and port reachable; certificate names the host and is unexpired; runner trusts both CAs |
| 403 `request blocked: no rule allows host` | Host not allowed in any bundle that applies to the session |
| `agent_proxy_hook_failed` and 503 | Read the line's `reason` and test the hook |
| Sessions stay queued after an outage | Fix the proxy or certificates first, then replace a runner |

## Notes

- Update every copy of the proxy first, then the runners. Keep the old proxy running until a runner session works through a new one; update in place only when nothing but root and the proxy account can change its program, settings and hooks.
- Leaked key: revoke it, issue a new one, and rotate every credential saved in bundles or connectors that reach that environment's sessions. If more than the key may be exposed, cut off the old proxy and rotate environment secrets too.
- `/readyz` can stay 200 for up to 90 seconds after heartbeats fail. Proxy logs are JSON lines; look for `agent_proxy_forward_complete`.
- A test session with nothing in the proxy log usually means an old `claude` or a wrapper that drops the runner's environment.
- Source: https://code.claude.com/docs/en/self-hosted-agent-proxy-troubleshooting.md, fetched 2026-12-23

## Related

- [Self-hosted Agent Proxy](./self-hosted-agent-proxy.md)
- [Set up the Agent Proxy](./self-hosted-agent-proxy-setup.md)
- [Agent Proxy reference](./self-hosted-agent-proxy-reference.md)
