<!-- source: https://code.claude.com/docs/en/self-hosted-agent-proxy-deploy.md / last verified: 2026-12-23 -->

# Deploy behind the self-hosted Agent Proxy

Public beta, Linux. How runners register through the proxy, what skips it, git and GitHub limits, and running the proxy in a Kubernetes pod.

## Signature / Usage

Service for runners in the same cluster:

```yaml
apiVersion: v1
kind: Namespace
metadata:
  name: agent-proxy
---
apiVersion: v1
kind: ServiceAccount
metadata:
  name: agent-proxy
  namespace: agent-proxy
automountServiceAccountToken: false
---
apiVersion: v1
kind: Service
metadata:
  name: agent-proxy
  namespace: agent-proxy
spec:
  type: ClusterIP
  publishNotReadyAddresses: true
  selector:
    app: agent-proxy
  ports:
    - port: 8443
```

Store the CA and TLS files in separate Secrets:

```bash
kubectl --context '<context>' -n agent-proxy create secret generic agent-proxy-ca --from-file=interception-ca.pem
kubectl --context '<context>' -n agent-proxy create secret generic agent-proxy-tls --from-file=tls.crt --from-file=tls.key
```

## Options / Props

| Registration | Behavior |
| --- | --- |
| Through the proxy (default) | Runner and sessions hold tokens that work only through an Agent Proxy for their environment |
| Direct (`--no-agent-proxy-session-tokens` / `SELF_HOSTED_RUNNER_NO_AGENT_PROXY_SESSION_TOKENS=1`) | Needs direct Anthropic API access; tokens also work without the proxy |
| `SELF_HOSTED_RUNNER_SKIP_AGENT_PROXY_CHECK=1` | For a runner that can't reach the proxy or trust its certificate; registers directly |

## Notes

- Keep runners registering through the proxy where you can. Register directly only when needed, such as when a wrapper, hook or service verifies or exchanges the session token. With the proxy down, proxy-registered runners can't start; a long outage interrupts sessions.
- Traffic that skips the proxy: the orchestrator and `spawn-runner` hook (run them away from sessions, with direct API access), directly registered runners, and lifecycle hooks' own calls, SSH clones and pushes with your own git credentials (the egress rule blocks these).
- Git: through the proxy, git over SSH and GitHub GraphQL don't work (`gh pr` fails). Anthropic-managed git works for github.com. A `--push-outcome-on-release` or hook push skips the proxy and is blocked, so have the session push.
- The proxy removes a session's `Authorization` header to github.com, so a session `GH_TOKEN` gives no `gh` access. On github.com REST it refuses known saved-credential requests that mint tokens, delete repositories or organizations, or grant lasting access; other changes go through, so give the token minimum permissions.
- To open pull requests without Anthropic-managed git: a **Bearer** credential for `api.github.com` and a **Basic** credential for `github.com` (user `x-access-token`), from a token without admin rights.
- Pod: non-root user, no service account token, key, CA and TLS files in separate Secrets, `/readyz` as readiness (not liveness), and a NetworkPolicy limiting ingress and egress. Sessions that use the pod's cloud identity get its permissions.
- Source: https://code.claude.com/docs/en/self-hosted-agent-proxy-deploy.md, fetched 2026-12-23

## Related

- [Self-hosted Agent Proxy](./self-hosted-agent-proxy.md)
- [Set up the Agent Proxy](./self-hosted-agent-proxy-setup.md)
- [What the Agent Proxy sends to Anthropic](./self-hosted-agent-proxy-data.md)
- [Agent Proxy reference](./self-hosted-agent-proxy-reference.md)
