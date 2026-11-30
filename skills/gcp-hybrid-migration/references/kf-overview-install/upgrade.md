---
source: https://docs.cloud.google.com/migrate/kf/docs/2.11/upgrade
---

# Upgrade Kf

How to upgrade an existing Kf installation and its dependencies to Kf v2.11.31: confirm the current version can upgrade, upgrade the operator, upgrade dependencies if needed, upgrade the CLI and verify with `kf doctor`.

## Signature / Usage

### Prepare for the upgrade

Connect to your target cluster:

```bash
gcloud container clusters get-credentials CLUSTER_NAME \
 --zone CLUSTER_ZONE \
 --project CLUSTER_PROJECT_ID
```

`kubectl` needs `gke-gcloud-auth-plugin` to use the GKE credentials: check with `gke-gcloud-auth-plugin --version` and install it with `gcloud components install gke-gcloud-auth-plugin` (https://docs.cloud.google.com/kubernetes-engine/docs/how-to/cluster-access-for-kubectl, `gcp-gke`).

Run `kf debug` and validate that the Kf CLI and Kf server versions match. The CLI version is listed under `Kf Client`; the Kf server version is listed under `kf["app.kubernetes.io/version"]`:

```text
$ kf debug
...
Version:
  Kf Client: v2.11.30
  Server version:                   v1.31.1-gke.2105000
  kf\["app.kubernetes.io/version"\]: v2.11.30
...
```

If the client and server values do not match but the server version is v2.10.x, install the Kf v2.11.31 CLI before you continue (see [install-cli.md](./install-cli.md)). If the server value is older than v2.10.x, first upgrade incrementally to v2.10.x.

Run `kf doctor` and ensure all tests pass before you continue:

```text
$ kf doctor
...
=== RUN doctor/user
=== RUN doctor/user/ContainerRegistry
--- PASS: doctor/user
   --- PASS: doctor/user/ContainerRegistry
...
```

If you see `FAIL` or `Error: environment failed checks`, follow the `kf doctor` guidance or the troubleshooting guide (https://docs.cloud.google.com/migrate/kf/docs/2.11/support/troubleshooting) and retry until it succeeds.

### Upgrade the operator

The Kf operator performs the upgrade for you. This operation starts immediately, and is not reversible.

```bash
kubectl apply -f "https://storage.googleapis.com/kf-releases/v2.11.31/operator.yaml"
```

### Upgrade Kf dependencies

Upgrade Tekton:

```bash
kubectl apply -f "https://storage.googleapis.com/tekton-releases/pipeline/previous/v0.68.0/release.yaml"
```

Upgrade to Cloud Service Mesh v1.23.3-asm.1+config1 by following the Cloud Service Mesh upgrade guide (https://docs.cloud.google.com/service-mesh/v1.11/docs/unified-install/upgrade). The link uses the `service-mesh/v1.11/` documentation path as the source writes it, while the target version is v1.23.3; the GKE install page links the install guide without a version in the path (https://docs.cloud.google.com/service-mesh/docs/unified-install/install, see [install-kf-and-dependencies.md](./install-kf-and-dependencies.md)).

Upgrade or install Config Connector. When upgrading from Kf v2.11, follow the "Install Config Connector" step in [install-kf-and-dependencies.md](./install-kf-and-dependencies.md). When upgrading from Kf v2.7, download the Config Connector Operator bundle (https://storage.googleapis.com/configconnector-operator/1.129.2/release-bundle.tar.gz; keep a copy, you need it to uninstall Config Connector), then:

```bash
tar zxvf release-bundle.tar.gz
```

```bash
kubectl apply -f operator-system/configconnector-operator.yaml
```

### Upgrade to the Kf v2.11.31 CLI

Linux (installs for your user in `${HOME}/.local/bin`; the Mac, Cloud Shell and Windows variants are on [install-cli.md](./install-cli.md)):

Adapted (not in the official docs): the binary is moved into the user's own `${HOME}/.local/bin` (added to `PATH`) instead of `/usr/local/bin` with `sudo mv`.

```bash
gcloud storage cp gs://kf-releases/v2.11.31/kf-linux /tmp/kf
chmod a+x /tmp/kf
mkdir -p "${HOME}/.local/bin"
mv /tmp/kf "${HOME}/.local/bin/kf"
export PATH="${HOME}/.local/bin:${PATH}"
```

Then run `kf debug` again and check that `Kf Client` and `kf["app.kubernetes.io/version"]` both read v2.11.31.

### Verify the upgrade

The command runs the cluster checks several times; it is normal for a few attempts to fail while the new controllers are starting.

```bash
kf doctor --retries=20
```

If it fails with `Error: environment failed checks`, follow the `doctor` output and retry until it succeeds.

## Notes

- The steps on this page upgrade Kf v2.10.x (or Kf v2.8.x) to Kf v2.11.31. If your current version is not v2.10.x, upgrade incrementally one minor version at a time until it is v2.10.x. When upgrading from v2.8.x on GKE clusters, pay close attention to the "Upgrade/Install Config Connector" part.
- Source inconsistency: the page covers "upgrading Kf v2.10.x (or Kf v2.8.x)", but the Config Connector step says "For upgrading from Kf v2.11:" and "For upgrading from Kf v2.7:". Kept as the source writes it.
- Irreversible: "This operation starts immediately, and is not reversible." Try the upgrade on a non-production cluster first.
- The `kf debug` example output in the source shows `Kf Client: v2.11.30` before the upgrade and `v2.11.31` after.
- Adapted from the official docs: the source installs the CLI with `sudo mv /tmp/kf /usr/local/bin/kf` (for all users); the example moves it without `sudo` into `${HOME}/.local/bin` and puts that directory on `PATH` for the current shell (add the `export PATH=...` line to your shell profile to keep it).
- Source inconsistency: the Cloud Service Mesh upgrade link uses the `service-mesh/v1.11/` path while the target version is v1.23.3; the GKE install page (https://docs.cloud.google.com/migrate/kf/docs/2.11/install) links https://docs.cloud.google.com/service-mesh/docs/unified-install/install. The link is kept as the source writes it; a current-path upgrade URL is not confirmed here.
- Adapted from the official docs: the source does not mention `gke-gcloud-auth-plugin`; the GKE cluster access page says "`kubectl` and other clients require `gke-gcloud-auth-plugin`" (https://docs.cloud.google.com/kubernetes-engine/docs/how-to/cluster-access-for-kubectl, `gcp-gke`), so the prerequisite is added next to `get-credentials`.
- Source: https://docs.cloud.google.com/migrate/kf/docs/2.11/upgrade (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [install.md](./install.md)
- [install-kf-and-dependencies.md](./install-kf-and-dependencies.md)
- [install-cli.md](./install-cli.md)
