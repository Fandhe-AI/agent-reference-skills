---
source: https://developers.cloudflare.com/containers/guides/deploy/
---

# Deploy Containers

Deploy from your machine or from Workers Builds, then verify.

## Signature / Usage

```
npx wrangler deploy
```

With the Cloudflare CLI (`cloudflare.config.ts` projects):

```
cf deploy
```

If your container configuration points to a Dockerfile (`dockerfile` in `cloudflare.config.ts`, or `image` in Wrangler), start Docker (or a compatible engine) first and point `image` at the Dockerfile itself, not its directory. A registry reference (Cloudflare Registry, Docker Hub, Amazon ECR, Google Artifact Registry) needs no Docker at deploy time.

Verify afterwards:

```
npx wrangler containers list
npx wrangler containers images list
```

```
cf containers applications list
cf containers images list
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| Production branch (Workers Builds) | deploy command | `npx wrangler deploy` | Publishes the image when needed and rolls out instances; Dockerfile builds can run in the Workers Builds environment. |
| Other branches (non-production builds enabled) | deploy command | `npx wrangler versions upload` | Uploads a Worker version without activating it or rolling out instances; may publish named images for Durable Object-managed Containers. |
| Production branch (Workers Builds, `cf`) | deploy command | `cf deploy` | Publishes the image when needed and applies Container application changes. |
| Other branches (`cf`) | deploy command | `cf workers versions create` | Uploads a Worker version without activating it or rolling out instances; may publish named images for Durable Object-managed Containers. |

## Notes

- `cf deploy` and `wrangler deploy` build Dockerfile images before uploading the Worker. The remaining steps depend on the scheduling policy: with `default`, the CLI activates the Worker, then pushes the image if needed and applies the container configuration (a registry image reference is used as is); with Durable Object-managed (`durable_object`), the CLI prepares named images (possibly pushing them and waiting until ready) before uploading the Worker, and applies Container application settings after activating the Worker. Deploys are not transactional, so the new Worker can stay live after a failed post-activation image push or container update. For an existing `default`-policy application a rollout starts when the effective container configuration changes, and the command does not wait for it; new Worker code may briefly talk to containers on the previous image. The first deploy creates the application directly and can take several minutes; the Worker URL may respond before container routes succeed. A deploy with no effective container change starts no rollout.
- Workers Builds production: set the Deploy command to `cf deploy` (for `cloudflare.config.ts` projects) or `npx wrangler deploy` (for Wrangler projects), or a script running a full deploy; keep the `cloudflare.config.ts` or Wrangler config and Dockerfile/image reference under the build root directory, push to the production branch, then check the deploy.
- `wrangler versions upload` and `cf workers versions create` upload a new Worker version without activating it or rolling out instances; they can still publish and prepare named images for Durable Object-managed Containers. Version URLs are not generated for Workers that implement Durable Objects, including Containers Workers, and Worker Previews do not support Durable Object-managed Containers.
- Do not set the non-production deploy command on your production Worker to `wrangler deploy` to try an image from a feature branch: it deploys the Worker serving production traffic and can roll live instances. Use local development, or a separate staging Worker or Wrangler environment (for example `npx wrangler deploy --env staging`, or set the staging Worker name in a `cloudflare.config.ts` mode and run `cf deploy --mode staging` from a separate staging Workers Builds project). Workers Builds targets the connected Worker even if you pass `--mode staging`, so never run a full `cf deploy` for feature branches on a build connected to your production Worker. For local iteration use `cf dev` or `wrangler dev`.
- Check: confirm the Worker deployment is active, send a request that must reach the container, optionally use the commands above or the Containers dashboard.
- Troubleshooting: instances look unchanged means a gradual rollout may still run, or the command did not update containers (`cf workers versions create`, `versions upload` or `--containers-rollout=none`). Docker missing: start Docker, use Workers Builds, or switch to a registry image; for a Worker-only deploy see the rollout mode `none` in rollouts.md (`cf deploy` still needs Docker for a Dockerfile project). First deploy with routes erroring: wait several minutes, then check logs.
- Source: https://developers.cloudflare.com/containers/guides/deploy/ (cloudflare-docs production `9849621`, fetched 2026-12-10).

## Related

- [Rollouts](./rollouts.md)
- [Image management](./image-management.md)
- [Local development](./local-dev.md)
