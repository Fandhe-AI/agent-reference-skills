<!-- source: https://platform.claude.com/docs/en/managed-agents/self-hosted/mcp-servers / last verified: 2026-12-23 -->

# MCP servers

Your self-hosted server connects to MCP servers from inside your network, so agents can use internal tools without an MCP tunnel. It connects only to hosts on your allowlist, which starts empty.

## Signature / Usage

```yaml
mcp:
  allowed_hostnames:
    - mcp.example.com
```

Add the exact hostname in your settings file (a hostname doesn't cover its subdomains), apply the change, then add the server's URL to the agent with the MCP connector. The URL must use HTTPS unless the host is a loopback address. An unlisted host makes saving the agent return `400` with `MCP server URL host "{host}" is not allowed`.

If the host runs other services, add the port (`mcp.example.com:443`); without one, anyone who can save an agent can point it at any port on that host.

## Options / Props

| Need | Setting |
| --- | --- |
| Allow an MCP server | `mcp.allowed_hostnames` |
| Hostname that resolves to `10.0.0.0/8`, `172.16.0.0/12`, or `192.168.0.0/16` | `mcp.allowed_hostnames` and, without a port, `mcp.private_hostnames` |
| Private address in another range, or DNS you don't control | Put the IP address in `mcp.allowed_hostnames` and in the server URL; the certificate must include the address |
| Store less of a long result | `mcp.max_result_bytes` |
| `mcp_oauth` credential | An encryption key or secret manager, plus the token endpoint's exact hostname in `mcp.allowed_hostnames` |

```yaml
mcp:
  allowed_hostnames:
    - mcp.internal.example.com
  private_hostnames:
    - mcp.internal.example.com
```

### Private certificate authority

Save the authority's certificate as `ca.pem`, give it to the server, then allow the host. On Kubernetes, add it to the ConfigMap named by `server.trustedCA.configMapName`; if the values file sets none, set it to `cma-trusted-ca` and run:

```bash
kubectl -n cma-server create configmap cma-trusted-ca --from-file=ca.pem
```

On Docker Compose, put `ca.pem` beside `docker-compose.yml`, run `chmod go+r ca.pem`, uncomment the mount to `/etc/cma-server/ca.pem`, set `SSL_CERT_FILE=/etc/cma-server/ca.pem` in `.env`, and run `docker compose up -d --force-recreate cma-server` in a terminal with no `ANTHROPIC_`, `CMA_`, `SSL_CERT_`, or proxy variables. If `.env` already sets `SSL_CERT_FILE`, add the certificate to that file instead.

## Notes

- List a hostname as private only if you control its DNS records; whoever controls them can point your server at other private addresses.
- List a private IP address only if you trust your other allowed MCP servers, because they can redirect requests to it.
- By default the server connects to an allowed hostname only at a public address. A name that resolves only to private addresses lets you save the agent, but its MCP tools are missing.
- Responses over 8 MiB are refused (the model reads an error). The server stores up to 8 MiB, but the model might read only part of it.
- `mcp_oauth` vault credentials work on a self-hosted server under the requirements above. This skill's previous copy of the differences page (verified 2026-12-10) said that the server rejects them; the pages fetched on 2026-12-23 don't.
- Source: https://platform.claude.com/docs/en/managed-agents/self-hosted/mcp-servers.md (fetched 2026-12-23).

## Related

- [MCP connector](../sessions/mcp-connector.md)
- [Configuration reference](./configuration-reference.md)
- [Troubleshooting](./troubleshooting.md)
