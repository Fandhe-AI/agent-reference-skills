---
source: https://docs.cloud.google.com/migrate/containers/docs/deploy-run
---

# Deploy containers to Cloud Run

If you use the enhanced Linux service manager that is offered by default to migrate your container workloads, you can deploy the container on Cloud Run without any additional changes to the container. The container workload must be stateless; you cannot deploy a stateful container.

## Signature / Usage

### Prepare the migration

Install Migrate to Containers version 1.15.0, add a migration source and create a migration as you do with the existing runtime, then customize the migration plan. Download the plan (represented by `AppXGenerateArtifactsFlow`), for a migration named "my-migration":

```bash
migctl migration get my-migration
```

The `v2kServiceManager` flag is `true` by default. If Migrate to Containers detects a system service not supported by the service manager, it alerts you and sets the flag to `false`, and the migration uses a legacy runtime that supports your service. The alert reads:

```text
Service is not supported by v2k service manager, therefore legacy runtime
will be used instead of v2k service manager, and migrated workload would
not fit running on Autopilot clusters of Cloudrun.
```

To enable the new service manager, reset the flag to `true`:

```yaml
v2kServiceManager: true
```

Upload the edited plan, then generate and review the artifacts and edit `services-config.yaml` (save the file and rebuild your container image to apply the changes):

```bash
migctl migration update my-migration --main-config my-migration.yaml
```

### Find the image and deploy

Open `deployment_spec.yaml` to determine the location of the container image:

```yaml
spec:
  containers:
  - image: gcr.io/PROJECT_NAME/IMAGE_NAME:LABEL
```

Adapted (not in the official docs): added the missing `\` line continuations; the source writes the flags on separate lines without them, so the shell would run them as separate commands. Added `--no-allow-unauthenticated` so the service is not made publicly invokable.

```bash
gcloud run deploy my-runtime \
    --image gcr.io/PROJECT_NAME/IMAGE_NAME:LABEL \
    --region REGION --platform managed \
    --set-env-vars=HC_V2K_SERVICE_MANAGER=true --port PORT \
    --no-allow-unauthenticated
```

### Example: Quickstart container on Cloud Run

In step 3 of the Quickstart's "Migrating the VM", set `v2kServiceManager` to `true` in the migration plan and save it (same fragment as above). After the migration completes, `deployment_spec.yaml` shows:

```yaml
spec:
  containers:
  - image: gcr.io/PROJECT_NAME/quickstart-instance:LABEL
```

Deploy the image; the web server listens on port 80 so that port is specified.

Adapted (not in the official docs): added the missing `\` line continuations and `--no-allow-unauthenticated`.

```bash
gcloud run deploy my-runtime \
    --image gcr.io/PROJECT_NAME/quickstart-instance:LABEL \
    --region REGION --platform managed \
    --set-env-vars=HC_V2K_SERVICE_MANAGER=true --port 80 \
    --no-allow-unauthenticated
```

You should see a response that includes the URL of the Cloud Run service:

Adapted (not in the official docs): the first line, `Allow unauthenticated invocations to [my-runtime] (y/N)?  y`, is removed because the command now passes `--no-allow-unauthenticated`. The other lines are the source's output for its run that answered `y`.

```text
Deploying container to Cloud Run service [my-runtime] in project [PROJECT_NAME] region [REGION]
Deploying new service... Done.
  ✓ Creating Revision...
  ✓ Routing traffic...
    Setting IAM Policy...
Done.
Service [my-runtime] revision [my-runtime-00001-sas] has been deployed and is serving 100 percent of traffic.
Service URL: https://my-runtime-s5ahdq-uc.a.run.app
```

From Cloud Shell, make a request to the container by using its service URL, passing in your credentials; you should see the "Hello World!" page:

```bash
curl -H "Authorization: Bearer $(gcloud auth print-identity-token)" https://my-runtime-s5ahdq-uc.a.run.app
```

## Options / Props

| Flag | Description |
|---|---|
| `--set-env-vars=HC_V2K_SERVICE_MANAGER=true` | Sets the `HC_V2K_SERVICE_MANAGER` environment variable to `true` to enable the enhanced Linux service manager. |
| `--port` | The port where requests are sent to the container. The default port is 8080. |

## Notes

- Prior to Migrate to Containers 1.10, use of the enhanced Linux service manager was disabled by default. With 1.9 or older, set `v2kServiceManager` to `true` in `my-migration.yaml`; if it is disabled for you, check `services.yaml` for comments about services that may not work with the new runtime, and contact your support channel to include any disabled service. You can keep an unsupported service in the generated image (where it may not run) or remove it from the migration plan.
- Corrected from the official docs: the source's `gcloud run deploy my-runtime` commands put `--image`, `--region`, `--set-env-vars` and `--port` on indented following lines with no `\`.
- Adapted from the official docs: the source sets no authentication flag and its Quickstart output answers `y` to "Allow unauthenticated invocations to [my-runtime] (y/N)?", which makes the Cloud Run service publicly invokable. Both commands pass `--no-allow-unauthenticated` (gcloud 593.0.0 help for `gcloud run deploy`: "Use --allow-unauthenticated to enable and --no-allow-unauthenticated to disable.", `gcp-run`), and the prompt line is removed from the output. The output's `Setting IAM Policy...` line comes from the source's run that answered `y`. The `curl` call is the source's as written; it already passes an identity token, which the authenticated service needs.
- Deprecated: the image paths are `gcr.io/PROJECT_NAME/...` as the source and the generated `deployment_spec.yaml` write them, but "Container Registry is deprecated. Effective March 18, 2025, Container Registry is shut down and writing images to Container Registry is unavailable." (https://docs.cloud.google.com/artifact-registry/docs/transition/transition-from-gcr). Use the image location that your `deployment_spec.yaml` shows; new images go to Artifact Registry (`gcp-devops`).
- `migctl`: the migration steps on this page use the `migctl` commands the source shows for Migrate to Containers 1.15.0 (install: https://docs.cloud.google.com/migrate/containers/docs/install-overview), not the `m2c` CLI used on the other pages of this skill. The `m2c` CLI plan pages (`config.yaml`) show no `v2kServiceManager` field, and the sources document no `m2c` equivalent of these steps.
- `--platform managed` is the fully managed Cloud Run platform; `gcp-run` holds the `gcloud run deploy` reference, and `gcp-gke` holds GKE and Autopilot deployment.
- `--platform` is not listed in the SYNOPSIS of the gcloud 593.0.0 help for `gcloud run deploy`; `gcp-run` (`gcloud run deploy` page) records that "`--platform`, `--cluster` and `--cluster-location` are not listed in this help's SYNOPSIS, but gcloud 593.0.0 accepts them."
- Deploy to a disposable project first; a deployed Cloud Run service is billed.
- Source: https://docs.cloud.google.com/migrate/containers/docs/deploy-run (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [deploy-autopilot.md](./deploy-autopilot.md)
- [services-config.md](./services-config.md)
