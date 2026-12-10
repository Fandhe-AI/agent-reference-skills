---
source: https://developers.cloudflare.com/containers/guides/local-dev/
---

# Local development

Run the Worker and its containers locally with `cf dev`, `npx wrangler dev`, or `vite dev` with the Cloudflare Vite plugin. Also test raw TCP and gRPC traffic locally. Requires a Docker-compatible CLI and engine (for example Docker Desktop or Colima).

## Signature / Usage

```bash
npx wrangler dev
```

```bash
cf dev
```

To receive raw TCP connections locally, export a `connect()` handler and configure a TCP listener (`cloudflare.config.ts`):

```ts
import { defineConfig, triggers } from "cf/config";
import * as entrypoint from "./src/index.ts" with { type: "cf-worker" };

export default defineConfig({
	worker: {
		name: "my-container-worker",
		entrypoint,
		compatibilityDate: "$today",
		triggers: [triggers.connect({ protocol: "tcp", port: 8788 })],
	},
});
```

Wrangler configuration:

```jsonc
{
	"connect": [{ "protocol": "tcp", "port": 8788 }],
}
```

Connect TCP or gRPC clients to `localhost:8788`. The port comes from this configuration; exporting the handler alone does not create a listener.

Inside a dev session press `r` to rebuild the container image; instances then restart with the new image. Worker code reloads automatically on save; code inside the container does not.

## Notes

- Versions: `durable_object` scheduling policy needs Wrangler 4.136.0 or later locally; the `cloudflare/debian-trixie` managed image needs Wrangler 4.141.0 or later.
- A dev session builds a local-path image from the Dockerfile or pulls a referenced image. `wrangler dev` supports Cloudflare Registry, Docker Hub, Amazon ECR and Google Artifact Registry images; `cf dev` (Vite) and `vite dev` support the external registries but cannot pull from the Cloudflare Registry (use a local Dockerfile with `FROM <IMAGE_REFERENCE>`). Private images need local authentication such as `docker login`.
- Instances launch when Worker code creates them; ending the session stops them but keeps local images. `maxInstances` (`max_instances` in Wrangler) does not apply locally and your machine may not run as many containers as production. Prune old images with `docker image prune` or similar. There is no built-in mechanism to sync code changes into a running container.
- FUSE: Miniflare grants the Docker privileges needed for Filesystem in Userspace automatically (`cf dev`, `wrangler dev`, the Cloudflare Vite plugin, direct Miniflare) when the Docker daemon runs inside a VM (macOS, WSL), or for rootless Docker on Linux with `/dev/fuse`. Rootful Docker on Linux does not support FUSE by default.
- Differences after deploy (`durable_object` policy): a deployed container grants Linux capabilities differently from a local one. Every process has the same Linux capabilities as `root` regardless of user, while locally non-root users have none and file permissions apply.
- Troubleshooting: `Container is not listening to port 8080` means `getTcpPort()` was called before the process listens; retry. An opaque `internal error` may need `DOCKER_HOST` set to your engine's socket path. SSL errors during the Docker build with the Cloudflare One Client or a TLS-inspecting VPN: disable it temporarily, or provide its CA (exposed on the host via `NODE_EXTRA_CA_CERTS` and `SSL_CERT_FILE`) to the build without baking build secrets into the image; `cf` and Wrangler invoke Docker themselves, so to pass build secrets build and push manually with `cf containers push --tag <IMAGE>:<TAG>` or `wrangler containers push <IMAGE>:<TAG>`. `cf`, Wrangler, and Vite try to find the engine socket automatically. Certificate install commands differ by base image (Alpine uses `apk add ca-certificates` and another path).
- Source: https://developers.cloudflare.com/containers/guides/local-dev/ (cloudflare-docs production `9849621`, fetched 2026-12-10).

## Related

- [Deploy](./deploy.md)
- [Image management](./image-management.md)
- [Scheduling policy](./scheduling-policy.md)
