---
source: https://docs.cloud.google.com/migrate/kf/docs/2.11/install
---

# Install Kf: dependencies, Kf operator and validation

Install the software dependencies (Cloud Service Mesh, Config Connector, Tekton) on the prepared GKE cluster, then install the Kf CLI and operator (v2.11.31) and validate with `kf doctor`. This is the second part of the Kf 2.11 install page; the cluster preparation is in [install.md](./install.md).

## Signature / Usage

### Install Cloud Service Mesh

Install Cloud Service Mesh v1.23.3-asm.1+config1 by following the Cloud Service Mesh install guide (https://docs.cloud.google.com/service-mesh/docs/unified-install/install), including the steps to create an ingress gateway. When installing gateways, select "Revision label" on step 2, because that is the way Kf supports.

### Install Config Connector

Config Connector is required starting with Kf v2.4.0. Do not use the GKE add-on method to install Config Connector, because Kf does not support it; use these custom installation steps. Keep a copy of the installation bundle, because you need it to uninstall Config Connector.

Download the Config Connector Operator bundle from https://storage.googleapis.com/configconnector-operator/1.129.2/release-bundle.tar.gz, then extract it:

```bash
tar zxvf release-bundle.tar.gz
```

```bash
kubectl apply -f operator-system/configconnector-operator.yaml
```

Copy the following YAML into a file named `configconnector.yaml`. Replace `KF_SERVICE_ACCOUNT_NAME` with the full service account resolved from `${CLUSTER_NAME}-sa@${CLUSTER_PROJECT_ID}.iam.gserviceaccount.com`:

```yaml
# configconnector.yaml
apiVersion: core.cnrm.cloud.google.com/v1beta1
kind: ConfigConnector
metadata:
  # the name is restricted to ensure that there is only one
  # ConfigConnector resource installed in your cluster
  name: configconnector.core.cnrm.cloud.google.com
spec:
  mode: cluster
  googleServiceAccount: "KF_SERVICE_ACCOUNT_NAME" # Replace with the full service account resolved from ${CLUSTER_NAME}-sa@${CLUSTER_PROJECT_ID}.iam.gserviceaccount.com
```

```bash
kubectl apply -f configconnector.yaml
```

Config Connector runs all of its components in the `cnrm-system` namespace. The controller Pod can take several minutes to start, so this command might not work immediately:

```bash
kubectl wait -n cnrm-system --for=condition=Ready pod --all
```

Set up Workload Identity:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
kubectl annotate serviceaccount \
--namespace cnrm-system \
--overwrite \
cnrm-controller-manager \
"iam.gke.io/gcp-service-account=${CLUSTER_NAME}-sa@${CLUSTER_PROJECT_ID}.iam.gserviceaccount.com"
```

### Install Tekton

```bash
kubectl apply -f "https://storage.googleapis.com/tekton-releases/pipeline/previous/v0.68.0/release.yaml"
```

### Install the Kf CLI (Linux)

Installs the Kf CLI for your user in `${HOME}/.local/bin` (the source installs it for all users on the system). The Mac, Cloud Shell and Windows variants are on [install-cli.md](./install-cli.md).

Adapted (not in the official docs): the binary is moved into the user's own `${HOME}/.local/bin` (added to `PATH`) instead of `/usr/local/bin` with `sudo mv`.

```bash
gcloud storage cp gs://kf-releases/v2.11.31/kf-linux /tmp/kf
chmod a+x /tmp/kf
mkdir -p "${HOME}/.local/bin"
mv /tmp/kf "${HOME}/.local/bin/kf"
export PATH="${HOME}/.local/bin:${PATH}"
```

### Install the operator and configure Kf

```bash
kubectl apply -f "https://storage.googleapis.com/kf-releases/v2.11.31/operator.yaml"
```

```bash
kubectl apply -f "https://storage.googleapis.com/kf-releases/v2.11.31/kfsystem.yaml"
```

Set up secrets and defaults:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
export CONTAINER_REGISTRY="${COMPUTE_REGION}-docker.pkg.dev/${CLUSTER_PROJECT_ID}/${CLUSTER_NAME}"

kubectl patch \
kfsystem kfsystem \
--type='json' \
-p="[{'op': 'replace', 'path': '/spec/kf', 'value': {'enabled': true, 'config': {'spaceContainerRegistry': '${CONTAINER_REGISTRY}', 'secrets':{'workloadidentity':{'googleserviceaccount':'${CLUSTER_NAME}-sa', 'googleprojectid':'${CLUSTER_PROJECT_ID}'}}}}}]"
```

### Validate the installation

`kf doctor` inspects the cluster to ensure Kf and its dependencies are installed and working. It runs up to 20 times to give the Kubernetes cluster time to reconcile, and should result in a series of `PASS` results.

```bash
kf doctor --retries=20
```

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- If any component still shows `FAIL` after the retries, see the Kf troubleshooting page (https://docs.cloud.google.com/migrate/kf/docs/2.11/support/troubleshooting).
- The dependency matrix on the Kf Downloads page (https://docs.cloud.google.com/migrate/kf/docs/2.11/downloads) has the pinned versions for the given Kf version. The source's example output of `kubectl wait` (pod names `cnrm-controller-manager-0` etc.) is omitted.
- The `kubectl patch` commands pass a JSON Patch with single-quoted keys exactly as the source writes them; kept verbatim.
- The "Set up secrets and defaults" patch replaces the whole `/spec/kf` value (`enabled`, `spaceContainerRegistry` and `secrets.workloadidentity`) as the source writes it; it is the initial setup of the `kfsystem` resource. Rerunning it later removes any other `spec.kf` settings added since (for example `secrets.controllerCACerts`); to change one setting, patch only that member (see [customizing-features.md](../kf-apps-services/customizing-features.md)).
- The `kubectl apply -f` commands apply manifests fetched over HTTPS from `storage.googleapis.com`; the source gives no checksum step.
- The Config Connector service account is granted, in [install.md](./install.md), the custom role `serviceAccountUpdater` on the service account itself, `roles/iam.serviceAccountViewer`, `roles/monitoring.metricWriter` and `roles/logging.logWriter` on the project, and `roles/artifactregistry.writer` on the Artifact Registry repository; `${CLUSTER_NAME}-sa` is also the account that Workload Identity maps to `cnrm-system/cnrm-controller-manager`.
- Distance line: Cloud Service Mesh and GKE are covered by `gcp-gke`; Config Connector's own manifests by `gcp-iac`.
- Adapted from the official docs: the source installs the CLI with `sudo mv /tmp/kf /usr/local/bin/kf` (for all users); the example moves it without `sudo` into `${HOME}/.local/bin` and puts that directory on `PATH` for the current shell (add the `export PATH=...` line to your shell profile to keep it).
- Source: https://docs.cloud.google.com/migrate/kf/docs/2.11/install (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [install.md](./install.md)
- [install-clean-up.md](./install-clean-up.md)
- [install-cli.md](./install-cli.md)
- [upgrade.md](./upgrade.md)
