---
source: https://developers.cloudflare.com/containers/get-started/, https://developers.cloudflare.com/containers/configuration/rollouts/, https://developers.cloudflare.com/sandbox/get-started/build-a-coding-agent-runner/
---

# Deploy

Deployment, rollouts, and post-deploy checks. Full flag tables belong to the cloudflare-wrangler skill.

## Signature / Usage

### Deploy the Worker and containers

```sh
npx wrangler deploy
```

Docker is required when `image` is a Dockerfile path. The Worker is activated first; the image build, push, and rollout happen afterwards (non-transactional). On the first deploy, the container path may return errors for a few minutes.

### Deploy with the Cloudflare CLI

```sh
cf deploy
```

For projects configured with `cloudflare.config.ts`. `cf deploy` builds Dockerfile images before uploading the Worker; Docker must be running when the project uses a Dockerfile.

### Immediate rollout

```sh
npx wrangler deploy --containers-rollout=immediate
```

Targets 100% of container instances in a single step. Rollouts (gradual or immediate) apply only to the `default` scheduling policy; with `"scheduling_policy": "durable_object"` (as in the samples of this skill) running containers are not replaced by a rollout, and the application must stop and restart them itself. Even an immediate rollout leaves a period where the new Worker version runs against old container instances (and `rollout_active_grace_period` still applies), so keep the Worker and image compatible across versions.

```sh
cf deploy --containers-rollout=immediate
```

### Deploy Worker code only

```sh
npx wrangler deploy --containers-rollout=none
```

The image and running instances are not changed. Wrangler also skips building Dockerfile images with this flag; `cf deploy` still builds the project and needs Docker when the project uses a Dockerfile. `--containers-rollout` applies only to `wrangler deploy` and `cf deploy`, not to `wrangler versions upload` or `cf workers versions create`.

### Deploy to a staging environment

```sh
npx wrangler deploy --env staging
```

Do not use `wrangler deploy` as the deploy command for non-production branches of a production Worker: it rolls out containers for the same Worker as production. Set up a separate staging Worker or Wrangler environment.

### Deploy the coding agent runner (secrets file)

```sh
npx wrangler deploy --secrets-file .secrets.json
```

> **Warning**: `.secrets.json` contains credentials. Add it to `.gitignore` and never commit it. Delete it after deployment if it is no longer needed.

### Verify after deploying

```sh
npx wrangler containers list
npx wrangler containers images list
```

```sh
cf containers applications list
cf containers images list
```

Lists the containers and their status in the account, and the images in the Cloudflare Registry.

## Notes

- Rollouts apply only to the `default` scheduling policy (see Rollouts); for the `durable_object` policy, replacing running containers is up to the application.
- `wrangler deploy` rolls out containers for the Worker it targets; use a separate Worker or environment for non-production branches.
- Keep secrets files such as `.secrets.json` out of version control.

## Related

- [Rollouts](../references/containers/rollouts.md)
- [Wrangler configuration](../references/containers/wrangler-configuration.md)
