---
source: https://developers.cloudflare.com/containers/faq/
---

# Containers FAQ

Answers on logs, locations, scaling, cold starts, disk, memory, runtime, secrets, Docker-in-Docker and egress.

## Signature / Usage

Enable container logs (Worker level applies to containers by default; a container entry overrides it). In `cloudflare.config.ts`:

```ts
import { defineConfig, defineContainer, exports } from "cf/config";
import * as entrypoint from "./src/index.ts" with { type: "cf-worker" };

const myContainer = defineContainer({
	name: "my-container",
	image: { dockerfile: "./Dockerfile" },
	observability: {
		enabled: true,
	},
});

export default defineConfig({
	worker: {
		name: "my-container-worker",
		entrypoint,
		compatibilityDate: "$today",
		exports: {
			MyContainer: exports.durableObject({
				storage: "sqlite",
				container: myContainer,
			}),
		},
	},
	containers: [myContainer],
});
```

In Wrangler configuration:

```jsonc
{
	"containers": [
		{
			"class_name": "MyContainer",
			"image": "./Dockerfile",
			"observability": {
				"enabled": true
			}
		}
	]
}
```

## Notes

- Logs: turn on observability for dashboard logs and live tailing. Subject to Workers Logs limits, retained seven days, exportable via Logpush. Beginning December 1, 2026, Container logs use Cloudflare Observability pricing.
- Locations: with the `durable_object` scheduling policy Cloudflare selects a suitable location when your Durable Object calls `this.ctx.container.start()`, taking into account the Durable Object's jurisdiction, available capacity, and cached images. While the container runs, requests through its Durable Object reach the same instance; after it stops, a later start may select a different location (see placement.md, architecture.md).
- Updates: on `cf deploy` or `wrangler deploy` the Worker goes live first; for the `default` scheduling policy instances update with a gradual rollout by default (see rollouts.md, deploy.md). Workers Builds: production branch should run `cf deploy` or `wrangler deploy`; non-production defaults to `wrangler versions upload` (or `cf workers versions create`), which does not apply Container applications or rollouts, and preview URLs are not generated for Containers Workers.
- Scaling: create or address specific instances; choose a random instance name from a fixed pool for stateless routing (see scaling-and-routing.md), and use specific instance names for explicit lifecycle control. Built-in autoscaling for stateless applications is not available today (planned).
- Cold start: starting from a fully stopped state (for example a novel ID) runs the entrypoint; often 1 to 3 seconds, depending on image size and startup code.
- Disk is ephemeral: a sleeping instance restarts with a fresh disk from the image. Use snapshots (`durable_object` policy) for point-in-time state or FUSE to persist to R2 or other object storage (not SSD-speed).
- If an out-of-memory (OOM) condition stops an instance that uses the `durable_object` scheduling policy, its Durable Object must start it again; no swap.
- No fixed maximum runtime; call `setInactivityTimeout()` to stop an inactive container. Platform events (such as irregular host restarts) can stop a container and no run period is guaranteed. During a planned stop Cloudflare can send `SIGTERM` before stopping the container; the time available for cleanup depends on what triggered the stop, so handle `SIGTERM` in your image (see architecture.md). After a host stop a new instance may start on another server.
- Secrets: use Worker Secrets or Secrets Store; keep secrets out of images and source-controlled config. For exposing credentials to untrusted container code, prefer injecting them in an outbound handler (see outbound-traffic.md).
- Docker-in-Docker is supported with `docker:dind`. With the `durable_object` scheduling policy, Docker can use bridge networking, iptables, and IP forwarding. Run dockerd as root. If your application uses Docker or writes to `/tmp` during startup, wait for the daemon first: the `docker:dind` entrypoint can mount a new filesystem over `/tmp` during startup, so use an entrypoint script that waits for Docker.

```dockerfile
FROM docker:dind

# Start dockerd, then run your app
ENTRYPOINT ["sh", "-c", "dockerd-entrypoint.sh dockerd & exec /path/to/your-app"]
```

```sh
#!/bin/sh
set -eu

dockerd-entrypoint.sh dockerd &

# Wait for dockerd to be ready
until docker version >/dev/null 2>&1; do
  sleep 0.2
done

exec /path/to/your-app
```

- The Dockerfile and entrypoint script above run inside the container image, never on the host.
- Egress control: see outbound-traffic.md.
- Source: https://developers.cloudflare.com/containers/faq/ (cloudflare-docs production `9849621`, fetched 2026-12-10).
- Inbound TCP and gRPC: yes. Inbound TCP connections to Workers are in public beta; a Spectrum application sends the connection to a Worker's `connect()` handler, which can forward the raw socket to a process running in a Container (see the official Bidirectional gRPC with Workers and Containers example).

## Related

- [Architecture and lifecycle](./architecture.md)
- [Rollouts](./rollouts.md)
- [Snapshots](./snapshots.md)
- [Outbound traffic](./outbound-traffic.md)
