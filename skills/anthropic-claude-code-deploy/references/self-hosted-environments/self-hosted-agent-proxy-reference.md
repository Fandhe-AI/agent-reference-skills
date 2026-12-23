<!-- source: https://code.claude.com/docs/en/self-hosted-agent-proxy-reference.md / last verified: 2026-12-23 -->

# Self-hosted Agent Proxy reference

Public beta, Linux. Settings, files, service setup, ports, and network.

## Signature / Usage

Settings as environment variables in a pod spec (snippet taken from https://code.claude.com/docs/en/self-hosted-agent-proxy-deploy.md):

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: agent-proxy
  namespace: agent-proxy
spec:
  replicas: 1
  strategy:
    type: Recreate
  selector:
    matchLabels:
      app: agent-proxy
  template:
    metadata:
      labels:
        app: agent-proxy
    spec:
      serviceAccountName: agent-proxy
      automountServiceAccountToken: false
      enableServiceLinks: false
      terminationGracePeriodSeconds: 30
      nodeSelector:
        <pool-label>: <pool-name>
      tolerations:
        - key: <pool-taint-key>
          operator: Exists
          effect: NoSchedule
      securityContext:
        runAsNonRoot: true
        runAsUser: 10001
        runAsGroup: 10001
        fsGroup: 10001
        seccompProfile:
          type: RuntimeDefault
      containers:
        - name: agent-proxy
          image: <your-registry>/agent-proxy@sha256:<digest>
          securityContext:
            allowPrivilegeEscalation: false
            capabilities:
              drop: [ALL]
          env:
            - name: SELF_HOSTED_AGENT_PROXY_KEY_FILE
              value: /etc/agent-proxy-key/agent-proxy-key
            - name: SELF_HOSTED_AGENT_PROXY_CA_FILE
              value: /etc/agent-proxy-tls/interception-ca.pem
            - name: SELF_HOSTED_AGENT_PROXY_TLS_CERT_FILE
              value: /etc/agent-proxy-tls/tls.crt
            - name: SELF_HOSTED_AGENT_PROXY_TLS_KEY_FILE
              value: /etc/agent-proxy-tls/tls.key
            - name: SELF_HOSTED_AGENT_PROXY_LISTEN_ADDR
              value: ":8443"
            - name: SELF_HOSTED_AGENT_PROXY_HEALTH_ADDR
              value: ":8081"
          readinessProbe:
            httpGet:
              path: /readyz
              port: 8081
            timeoutSeconds: 5
          volumeMounts:
            - name: key
              mountPath: /etc/agent-proxy-key
              readOnly: true
            - name: tls
              mountPath: /etc/agent-proxy-tls
              readOnly: true
      volumes:
        - name: key
          secret:
            secretName: agent-proxy-key
            defaultMode: 0440
        - name: tls
          projected:
            defaultMode: 0440
            sources:
              - secret:
                  name: agent-proxy-ca
              - secret:
                  name: agent-proxy-tls
```

## Options / Props

| Variable | Default | What it sets |
| --- | --- | --- |
| `SELF_HOSTED_AGENT_PROXY_KEY_FILE` | `/etc/agent-proxy/agent-proxy-key` | Agent Proxy key file |
| `SELF_HOSTED_AGENT_PROXY_CA_FILE` | required | Interception CA PEM |
| `SELF_HOSTED_AGENT_PROXY_LISTEN_ADDR` | `:8080` | Listener |
| `SELF_HOSTED_AGENT_PROXY_HEALTH_ADDR` | `:8081` | Health listener (`/healthz`, `/readyz`) |
| `SELF_HOSTED_AGENT_PROXY_TLS_CERT_FILE` / `_TLS_KEY_FILE` | none | Listener certificate and key |
| `SELF_HOSTED_AGENT_PROXY_TLS_TERMINATED_IN_FRONT` | `false` | TLS is terminated in front of the proxy |
| `SELF_HOSTED_AGENT_PROXY_DISABLE_STRONG_TLS` | `false` | Use the key exchange of earlier releases |
| `SELF_HOSTED_AGENT_PROXY_SECRETS_FILE` | none | Secrets file |
| `SELF_HOSTED_AGENT_PROXY_ACCEPT_INLINE_SECRETS` | `true` | Accept secrets saved in organization settings |
| `SELF_HOSTED_AGENT_PROXY_BLOCK_DANGEROUS_CLOUD_CALLS` | none | `all` or `secrets,credentials,compute,storage,read-only` |
| `SELF_HOSTED_AGENT_PROXY_STRIP_HEADERS` / `_REDACT_HEADERS` / `_REDACT_QUERY_KEYS` | none | Strip or redact values |
| `SELF_HOSTED_AGENT_PROXY_EXTRA_ALLOWED_ORG_IDS` | none | Other organizations whose API keys sessions can use |
| `SELF_HOSTED_AGENT_PROXY_HOOKS_DIR` | none | Hooks folder |
| `SELF_HOSTED_AGENT_PROXY_HOOK_TIMEOUT_SEC` / `_HOOK_MAX_PROCESSES` / `_HOOK_MAX_BODY_BYTES` | 30 / 64 / 64 MiB | Hook limits |
| `SELF_HOSTED_AGENT_PROXY_LOG_LEVEL` / `_LOG_FILE` | `info` / none | Logging |

## Notes

- The listener needs TLS unless on a loopback address, so the proxy doesn't start with defaults alone. Behind a TLS terminator, credentials cross that hop in plain HTTP: keep it on loopback or a private network.
- Startup exit statuses: `2` invalid setting, log file or hooks folder; `78` a refusal no restart fixes (such as a missing key); `1` other failures.
- At most 1024 connections at once. The log file is not rotated by the proxy. On `SIGTERM` requests in flight get up to 15 seconds.
- Keep the health listener on `127.0.0.1` or reachable only from monitoring. The proxy refuses loopback, link-local, cloud metadata and special-purpose ranges but does connect to private ranges, so block ranges sessions don't need.
- Anthropic hosts allowed by default include `*.frame.claudeusercontent.com` (Artifact host, which also serves pages published by people outside your organization), `code.claude.com`, and `GET`/`HEAD` for `claude.com/docs`, `/blog`, `/resources/articles`. Block them in a bundle or a request hook. To turn off the Artifact tool set `CLAUDE_CODE_DISABLE_ARTIFACT=1` on the runner.
- A sandbox `deniedDomains` entry alone does not stop WebFetch; block at the proxy.
- Only list organizations you control in the extra-org setting: every session can send data to them.
- Source: https://code.claude.com/docs/en/self-hosted-agent-proxy-reference.md, fetched 2026-12-23

## Related

- [Self-hosted Agent Proxy](./self-hosted-agent-proxy.md)
- [Set up the Agent Proxy](./self-hosted-agent-proxy-setup.md)
- [Update and troubleshoot the Agent Proxy](./self-hosted-agent-proxy-troubleshooting.md)
