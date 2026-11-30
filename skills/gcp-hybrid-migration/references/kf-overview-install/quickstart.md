---
source: https://docs.cloud.google.com/migrate/kf/docs/2.11/quickstart
---

# Kf quickstart

Deploy a sample Cloud Foundry app (the `cloudfoundry-samples/test-app` Go app) on an existing Kf 2.11 cluster. Complete the Kf installation first.

## Signature / Usage

### Prerequisites

- The `kf` CLI installed and in your path.
- The `git` CLI installed and in your path.
- A connection to the Kf cluster:

```bash
gcloud container clusters get-credentials CLUSTER_NAME \
  --project=CLUSTER_PROJECT_ID \
  --zone=CLUSTER_LOCATION
```

`kubectl` needs `gke-gcloud-auth-plugin` to use the GKE credentials: check with `gke-gcloud-auth-plugin --version` and install it with `gcloud components install gke-gcloud-auth-plugin` (https://docs.cloud.google.com/kubernetes-engine/docs/how-to/cluster-access-for-kubectl, `gcp-gke`).

### Prepare a space

```bash
kf create-space test-space
```

```bash
kf target -s test-space
```

### Push the Cloud Foundry test app

```bash
git clone https://github.com/cloudfoundry-samples/test-app go-test-app
cd go-test-app
```

The build takes a few minutes.

```bash
kf push test-app
```

Get the application's URL (the app has set the random-route property), then open it in your browser:

```bash
kf apps
```

### Clean up

These steps return the cluster to the starting state.

```bash
kf delete test-app
```

```bash
kf delete-space test-space
```

## Notes

- Adapted from the official docs: the source does not mention `gke-gcloud-auth-plugin`; the GKE cluster access page says "`kubectl` and other clients require `gke-gcloud-auth-plugin`" (https://docs.cloud.google.com/kubernetes-engine/docs/how-to/cluster-access-for-kubectl, `gcp-gke`), so the prerequisite is added next to `get-credentials`.
- Source: https://docs.cloud.google.com/migrate/kf/docs/2.11/quickstart (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The source also shows a screenshot of a successful app push.
- `kf delete-space` removes the space; try the quickstart in a disposable project and cluster first.

## Related

- [install.md](./install.md)
- [install-cli.md](./install-cli.md)
- [getting-started.md](./getting-started.md)
