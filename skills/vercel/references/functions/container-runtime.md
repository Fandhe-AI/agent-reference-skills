# Container Runtime (Beta)

Run any code and library on Vercel Functions with an OCI container image built from a `Dockerfile` or `Containerfile` at the project root. Available on all plans (Beta). Uses Active CPU pricing.

## Signature / Usage

A root `Dockerfile` or `Containerfile` is enough when Vercel detects no other framework: on a new project Vercel selects the Container preset, builds that file, and routes all traffic to the image. When the project already matches another framework (such as Next.js), Vercel keeps that framework; set the project framework to Container to build the root file (`--yes` skips the confirmation prompt):

```bash
vercel project update --framework container --yes
```

A `Dockerfile.vercel` or `Containerfile.vercel` file selects the Container preset when that preset should win over another detected framework.

```docker
# Dockerfile
FROM node:26-alpine

RUN npm i -g srvx
WORKDIR /app
COPY server.ts .

# srvx listens on $PORT by default
CMD ["srvx", "--prod"]
```

```ts
// server.ts
export default {
  fetch(req: Request) {
    return Response.json({ ip: req.headers.get("x-forwarded-for") })
  }
}
```

Nginx static server:

```docker
# Dockerfile
FROM nginx:alpine

COPY . /usr/share/nginx/html
```

```html
<!-- index.html -->
<h1>Hello from Vercel Functions running a custom OCI image!</h1>
```

## Services (multiple containers)

```json
{
  "services": {
    "frontend": {
      "root": "frontend/",
      "entrypoint": "Dockerfile"
    },
    "backend": {
      "root": "backend/",
      "entrypoint": "Dockerfile"
    }
  },
  "rewrites": [
    { "source": "/api/(.*)", "destination": { "service": "backend" } },
    { "source": "/(.*)", "destination": { "service": "frontend" } }
  ]
}
```

## Publishing Images to Vercel Container Registry

By default Vercel builds the image for the deployment without creating a VCR repository or pushing to Vercel Container Registry (VCR). Set `publishContainerImages` to `true` to push it (to pull it with Docker, share it across projects, or start a Vercel Sandbox from it). Vercel creates the VCR repository on the first push. A private VCR base image in `FROM` is still authenticated during the build.

At the top level of `vercel.json`, the value also acts as the default for every `Dockerfile` build in projects with `services` or `Dockerfile`-backed command schedules; a `services` entry can override it:

```json title="vercel.json" {3,8}
{
  "$schema": "https://openapi.vercel.sh/vercel.json",
  "publishContainerImages": true,
  "services": {
    "frontend": {
      "root": "frontend/",
      "entrypoint": "Dockerfile",
      "publishContainerImages": false
    },
    "backend": {
      "root": "backend/",
      "entrypoint": "Dockerfile"
    }
  },
  "rewrites": [
    { "source": "/api/(.*)", "destination": { "service": "backend" } },
    { "source": "/(.*)", "destination": { "service": "frontend" } }
  ]
}
```

Images are published as `vcr.vercel.com/<team-slug>/<project-name>/<repository>:<tag>`. The repository is the sanitized service name for a named service, or the lowercase filename up to the first dot for a root file (e.g. `dockerfile` for `Dockerfile.vercel`). The tag is the first 12 characters of `VERCEL_GIT_COMMIT_SHA`, else `VERCEL_DEPLOYMENT_ID`, else `build-<timestamp>` (local builds).

## Options / Props

| Name | Description |
|------|-------------|
| `Dockerfile` / `Containerfile` | Placed at project root; builds with the Container preset when no other framework is detected (or the project framework is set to Container) |
| `Dockerfile.vercel` / `Containerfile.vercel` | Selects the Container preset even when another framework is detected |
| `PORT` | Env var (project settings) overriding the default port `80` |
| `entrypoint` | Per-service path to the dockerfile, relative to the service's `root` |
| `publishContainerImages` | Top-level or per-service boolean; push the built image to VCR. Default `false` |

## Notes

- Deploy with the Vercel CLI or by pushing to Git; Vercel builds the image for the deployment (pushed to VCR only with `publishContainerImages`)
- `vercel dev` requires the `docker` CLI and daemon locally
- The container must open an HTTP server; default port is `80`
- Runtime logs come from container `stdout` / `stderr`; they are not tied to a request and are broadcast to all in-flight requests of the instance
- Scale in: no traffic for 5 minutes (production) or 30 seconds (preview) scales down. The container gets `SIGTERM` with a 30 second grace period
- Same limits and Active CPU pricing as Vercel Functions
- Images must stay within the Container Registry limits, including the optimization limits that cap how many entries an image can contain
- Custom container images are supported for projects using Secure Compute or Static IPs; BYOC (bring your own cloud) is not yet supported with custom container images
- Migration guides exist for Railway, Fly.io, Render, Google Cloud Run and AWS containers (see the Vercel KB); for container images that run continuously without receiving traffic see Daemons
- Source: https://vercel.com/docs/functions/runtimes/container (fetched 2026-12-26)

## Related

- [runtimes.md](./runtimes.md)
- [limitations.md](./limitations.md)
- [usage-and-pricing.md](./usage-and-pricing.md)
