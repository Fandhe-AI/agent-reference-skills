<!-- source: https://code.claude.com/docs/en/self-hosted-agent-proxy.md / last verified: 2026-12-23 -->

# Self-hosted Agent Proxy

Public beta, Linux. A proxy you run in your own network between self-hosted Claude Code sessions and the services they call. It lets sessions use the Claude Tag bundles that apply to them: it checks each request with Anthropic, adds the credential saved for the request's host, and forwards it, so sessions use your APIs without being given their credentials. It is separate from the Agent Proxy that Anthropic runs for Anthropic-hosted environments.

## Signature / Usage

Start command inside a container image (snippet taken from https://code.claude.com/docs/en/self-hosted-agent-proxy-deploy.md):

```dockerfile
FROM debian:bookworm-slim
ARG CLAUDE_CODE_VERSION
RUN apt-get update && apt-get install -y --no-install-recommends ca-certificates curl \
 && rm -rf /var/lib/apt/lists/*
RUN curl -fsSL "https://downloads.claude.ai/claude-code-releases/${CLAUDE_CODE_VERSION:?set with --build-arg CLAUDE_CODE_VERSION}/linux-x64/claude" \
      -o /usr/local/bin/claude && chmod 755 /usr/local/bin/claude
RUN useradd --uid 10001 --user-group --create-home --home-dir /var/lib/agent-proxy agent-proxy
ENV DISABLE_AUTOUPDATER=1
USER 10001:10001
ENTRYPOINT ["/usr/local/bin/claude", "self-hosted-agent-proxy", "run"]
```

## Options / Props

| Credential source | Description |
| --- | --- |
| Secrets file | YAML file on the proxy machine; a claude.ai credential names an entry with a secret reference |
| Proxy cloud identity | On AWS or Google Cloud the proxy signs requests or gets tokens as its machine or pod identity |
| Organization settings | Credentials saved in a bundle in **Organization settings > Claude Tag** |

## Notes

- Request path: the proxy decrypts with its interception CA, runs the optional request hook, sends Anthropic a check, then adds the credential and forwards. A host that no bundle, connector or domain allows is refused, apart from the Anthropic hosts allowed by default.
- The runner registers and polls through the proxy by default. The proxy needs a machine or pod separate from every runner, and each runner's egress rule should allow only the proxy.
- Sessions can use whatever a saved credential can reach, and can read it if a service echoes it. Save narrowly scoped, short-lived tokens; keep `api.anthropic.com` (also through a wildcard) out of bundle domains and credentials.
- Limits: not available with HIPAA, CMEK or FERPA settings (ZDR, BAA and CMEK agreements don't cover it); a bundle set to **Everywhere** can't be limited to one environment; federated connections and body-parameter credentials don't work.
- Tool limits: git over SSH and GitHub's GraphQL API don't work; WebSockets to hosts other than the Anthropic API and gRPC fail (use `OTEL_EXPORTER_OTLP_PROTOCOL=http/protobuf` for telemetry); programs that bypass the proxy are blocked by the egress rule; tools with their own trust store need the proxy CAs.
- Once an environment has an Agent Proxy key, sessions on outdated Claude Code can fail even on runners that don't use the proxy, so update all runners first.
- The proxy does not stop a session from reaching the Anthropic API directly where egress allows it, from reading the runner's secret, or from sending data it read to any allowed host.
- Source: https://code.claude.com/docs/en/self-hosted-agent-proxy.md, fetched 2026-12-23

## Related

- [Set up the Agent Proxy](./self-hosted-agent-proxy-setup.md)
- [Deploy behind the Agent Proxy](./self-hosted-agent-proxy-deploy.md)
- [Agent Proxy credentials](./self-hosted-agent-proxy-credentials.md)
- [What the Agent Proxy sends to Anthropic](./self-hosted-agent-proxy-data.md)
- [Agent Proxy reference](./self-hosted-agent-proxy-reference.md)
- [Update and troubleshoot the Agent Proxy](./self-hosted-agent-proxy-troubleshooting.md)
