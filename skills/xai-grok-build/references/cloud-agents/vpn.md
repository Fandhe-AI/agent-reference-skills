---
source: https://docs.grok.com/build/agents-window/cloud-agent/vpn
---

# VPN configuration

Cloud Agents can reach services and data stores in a VPC or intranet through Tailscale or Cloudflare Tunnel running in the agent's environment. Your private services don't need to accept inbound traffic from the public internet: the agent connects through an authenticated network path, and the services stay on your private network. For the network controls around this, see [Network access](https://docs.grok.com/build/agents-window/cloud-agent/security-network#network-access).

Install the client in the environment's [install script or Dockerfile](https://docs.grok.com/build/agents-window/cloud-agent/setup#set-up-your-environment-scripts), and start it in the `start` script so it's running each time an agent starts.

For organization-level private connections to source control, package registries, and webhooks, see [Private connectivity](./private-connectivity.md).

## Signature / Usage

### Tailscale

Tailscale does not work in its default networking mode in Cloud agent VMs. Use userspace networking mode instead.

Start `tailscaled` with:

```bash
tailscaled --tun=userspace-networking \
  --outbound-http-proxy-listen=localhost:1054 \
  --socks5-server=localhost:1055
```

Then export these proxy variables in the shell where you want traffic to flow through Tailscale:

```bash
export ALL_PROXY=socks5h://localhost:1055/
export HTTP_PROXY=http://localhost:1054/
export HTTPS_PROXY=http://localhost:1054/
```

After that, run your usual `tailscale up ...` flow.

If you want a working reference, some customers have used [`tailscale-orb`](https://circleci.com/developer/orbs/orb/orbiously/tailscale#commands-connect) successfully because its Docker mode follows this pattern.

> [!NOTE]
>
> Userspace networking does not let the VM appear as a tailnet exit node.

## Options / Props

### Cloudflare tunnel

Cloudflare Tunnel works in Cloud Agent VMs because `cloudflared` runs in userspace.

Use this pattern when a Cloud Agent needs to reach a private HTTP service in a VPC or intranet:

- Install `cloudflared` in your environment Dockerfile or install script.
- Run a `cloudflared` connector inside your private network.
- Route an authenticated hostname, such as `vpc.example.com`, through the tunnel to the private origin.
- Add that hostname to the Cloud Agent network allowlist if your environment uses restricted egress.
- Store the Cloudflare Access service token values as [Grok Build secrets](https://docs.grok.com/build/agents-window/cloud-agent/security-network#environment-variables-and-secrets). For example, use `CF_ACCESS_CLIENT_ID` and `CF_ACCESS_CLIENT_SECRET`.

The Cloud Agent can then call the private service over normal HTTPS with the `CF-Access-Client-Id` and `CF-Access-Client-Secret` headers. The connector makes the outbound connection to Cloudflare and forwards the request to your private origin. Your services and data stores stay on your private network, and the connector does not need inbound ports open.

For private TCP services, such as databases, configure a Cloudflare TCP Access app and run `cloudflared access tcp` in your startup command. Point your app or test command at the local listener that `cloudflared` creates.

> [!NOTE]
>
> Keep tunnel tokens and Access service token secrets in Grok Build secrets, not in
> your repository. Rotate them after testing if they were created for a proof of
> concept.

## Notes

- Source: https://docs.grok.com/build/agents-window/cloud-agent/vpn (retrieved 2026-12-23)

## Related

- [cloud-agents index](./README.md)
