---
source: https://firebase.google.com/docs/app-hosting/multiple-environments
---

# Deploy multiple environments

Deploy staging and production from one codebase, each to its own Firebase project with its own backend.

## Signature / Usage

1. Put defaults that are safe for every environment in `apphosting.yaml`.
2. In the console, open the staging project's backend, **Settings > Environment**, and set the **Environment name** (for example, `staging`). One name per backend.
3. Add `apphosting.ENVIRONMENT_NAME.yaml` next to `apphosting.yaml`.

For example, `apphosting.staging.yaml`:

```yaml

runConfig:
  cpu: 1
  memoryMiB: 512
  concurrency: 5

env:
-   variable: API_URL
    value: api.staging.service.com
    availability:
      -   BUILD

-   variable: DATABASE_URL
    secret: secretStagingDatabaseURL
```

With this `apphosting.yaml`:

Corrected: `cpu` is `2`; the official sample has `3`, which Cloud Run does not accept.
```yaml
runConfig:
  cpu: 2
  memoryMiB: 1024
  maxInstances: 4
  minInstances: 0
  concurrency: 100

env:
-   variable: API_URL
    value: api.service.com
    availability:
      -   BUILD
      -   RUNTIME

-   variable: STORAGE_BUCKET
    value: mybucket.firebasestorage.app
    availability:
      -   RUNTIME

-   variable: API_KEY
    secret: secretIDforAPI
```

the merged output, visible in the Cloud Build logs, is:

```yaml
runConfig:
  cpu: 1
  memoryMiB: 512
  maxInstances: 4
  minInstances: 0
  concurrency: 5

env:
-   variable: API_URL
    value: api.staging.service.com
    availability:
      -   BUILD

-   variable: STORAGE_BUCKET
    value: mybucket.firebasestorage.app
    availability:
      -   RUNTIME

-   variable: API_KEY
    secret: secretIDforAPI

-   variable: DATABASE_URL
    secret: secretStagingDatabaseURL
```

Then push:

Adapted (not in the official docs): the placeholder is quoted so that the shell does not read `<` and `>` as redirections, and the `$` prompts are removed.
```bash
git add "apphosting.<ENVIRONMENT_NAME>.yaml"
git commit -m "Added environment specific yaml file"
git push
```

## Notes

- At build time the two files are merged, and the environment-specific values win. Without a matching file, `apphosting.yaml` is used.
- Grant the service accounts access to the new secrets, as for any [secret](./configure.md).
- Several environments as several backends in one project are possible but not recommended.
- Tag the production project with the "production" [environment type](https://firebase.google.com/docs/projects/dev-workflows/overview-environments#prod-environment).
- Corrected: the official `apphosting.yaml` sample sets `cpu: 3`. Cloud Run accepts 1, 2, 4, 6, or 8 vCPU, or a value from 0.08 to 1 ([vCPU limits](https://docs.cloud.google.com/run/docs/configuring/services/cpu)), so a backend without an override would use an unsupported value.
- Adapted: the file name with the `<ENVIRONMENT_NAME>` placeholder is quoted, because an unquoted `<` or `>` is a shell redirection; the `$` prompts are removed so that the commands can be pasted.
- Source: https://firebase.google.com/docs/app-hosting/multiple-environments (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Configure a backend](./configure.md)
- [Manage rollouts and releases](./rollouts.md)
