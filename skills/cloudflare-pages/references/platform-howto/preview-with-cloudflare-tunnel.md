---
source: https://developers.cloudflare.com/pages/how-to/preview-with-cloudflare-tunnel/
---

# Preview local projects with Cloudflare Tunnel

Share a locally running site over a temporary public URL with a `cloudflared` Quick Tunnel; no Cloudflare account needed.

## Signature / Usage

```sh
cloudflared --version
```

With a dev server running (for example Vite on port `5173`):

```sh
cloudflared tunnel --url http://localhost:5173
```

The output (sample from the current page, `cloudflared` 2025.2.0) is a banner such as `Your quick Tunnel has been created! Visit it at (it may take some time to be reachable):` and includes a randomly generated URL such as `https://seasonal-deck-organisms-sf.trycloudflare.com`, which forwards through Cloudflare's network to `localhost:5173`.

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `--url` | string | — | Local service URL and port to expose. |

## Notes

- Cloudflare's Pages landing page says "For new static sites and full-stack applications, start with Cloudflare Workers" (Workers supports static assets, framework guides and Git-connected builds); see the cloudflare-workers skill (static-assets/migrate-from-pages).
- A Quick Tunnel exposes your local server to anyone with the URL; stop it when finished and do not expose sensitive services.
- Install `cloudflared` on Windows, Linux or macOS from the Cloudflare Tunnel downloads page (https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/downloads/).
- Pages provides separate preview URLs for branches and commits; the tunnel is for sharing an in-development app. The source's sample output was refreshed (it now shows a Quick Tunnel banner and notes account-less Tunnels have no uptime guarantee); the log lines are omitted here.
- Next steps in the source (now pointing to the Cloudflare One documentation): a configuration file for complex routing, a DNS record for a long-lived tunnel, and Cloudflare Access to protect tunnels.
- Source: https://developers.cloudflare.com/pages/how-to/preview-with-cloudflare-tunnel/ (fetched 2026-12-10, cloudflare-docs 9849621)

## Related

- [Preview deployments](../configuration/preview-deployments.md)
