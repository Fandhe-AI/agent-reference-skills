---
source: https://docs.cloud.google.com/migrate/kf/docs/2.11/outside-gcp-install
---

# Install Kf on-premises (Google Distributed Cloud)

Install Kf 2.11 and its dependencies on an on-premises cluster created as part of Google Distributed Cloud, either on VMware or on bare metal. Compared with the GKE install, you do not install Config Connector, and the procedure uses Docker credentials instead of Workload Identity.

## Signature / Usage

### Set up environment variables (Linux and Mac)

Export these in your terminal or Cloud Shell; after you disconnect and reconnect, set them again.

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
export PROJECT_ID=YOUR_PROJECT_ID
export CLUSTER_PROJECT_ID=YOUR_PROJECT_ID
export CLUSTER_NAME=kf-cluster
export COMPUTE_ZONE=us-central1-a
export COMPUTE_REGION=us-central1
export CLUSTER_LOCATION="${COMPUTE_ZONE}" # Replace ZONE with REGION to switch
export NODE_COUNT=4
export MACHINE_TYPE=e2-standard-4
export NETWORK=default
export CLUSTER_PROJECT_ID=YOUR_PROJECT_ID
export CLUSTER_NAME=kf-cluster
export DOCKER_SERVER=YOUR_DOCKER_SERVER_URL
export SA_NAME="${CLUSTER_NAME}-sa"
export SA_EMAIL="${SA_NAME}@${CLUSTER_PROJECT_ID}.iam.gserviceaccount.com"
```

### Set up the service account

Create the Google Cloud service account (GSA) and service account key that the builds use to read and write the container registry. This step differs if you use a different container registry, because it could obtain registry credentials in a different way.

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud beta iam service-accounts create "${SA_NAME}" \
    --project="${CLUSTER_PROJECT_ID}" \
    --description="gcr.io admin for ${CLUSTER_NAME}" \
    --display-name="${CLUSTER_NAME}"
```

Assign the `storage.admin` role required to read and write the Container Registry:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud projects add-iam-policy-binding "${CLUSTER_PROJECT_ID}" \
    --member="serviceAccount:${SA_NAME}@${CLUSTER_PROJECT_ID}.iam.gserviceaccount.com" \
    --role="roles/storage.admin"
```

Create the service account key (the key is held in the shell variable `key_json`; the temporary directory is removed):

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
temp_dir="$(mktemp -d)"
key_path="${temp_dir}/key.json"
gcloud iam service-accounts keys create --iam-account "${SA_EMAIL}" "${key_path}"
key_json="$(cat "${key_path}")"
rm -rf "${temp_dir}"
```

### Install software dependencies

Install Cloud Service Mesh v1.23.3-asm.1+config1 by following the install guide (https://docs.cloud.google.com/service-mesh/v1.11/docs/unified-install/install). After installing it, create an ingress gateway using the gateway install guide (https://docs.cloud.google.com/service-mesh/v1.11/docs/unified-install/install#install_gateways). On Google Distributed Cloud, set the `loadBalancerIP` to an IP allocated to the cluster as described in "Configure external IP addresses for Google Distributed Cloud" (https://docs.cloud.google.com/service-mesh/v1.11/docs/unified-install/external-ip-load-balance).

Install Tekton:

```bash
kubectl apply -f "https://storage.googleapis.com/tekton-releases/pipeline/previous/v0.68.0/release.yaml"
```

### Install Kf

Install the CLI (Linux; the other platforms are on [install-cli.md](./install-cli.md)):

Adapted (not in the official docs): the binary is moved into the user's own `${HOME}/.local/bin` (added to `PATH`) instead of `/usr/local/bin` with `sudo mv`.

```bash
gcloud storage cp gs://kf-releases/v2.11.31/kf-linux /tmp/kf
chmod a+x /tmp/kf
mkdir -p "${HOME}/.local/bin"
mv /tmp/kf "${HOME}/.local/bin/kf"
export PATH="${HOME}/.local/bin:${PATH}"
```

```bash
kubectl apply -f "https://storage.googleapis.com/kf-releases/v2.11.31/operator.yaml"
```

```bash
kubectl apply -f "https://storage.googleapis.com/kf-releases/v2.11.31/kfsystem.yaml"
```

### Create a Kubernetes secret for Docker credentials

Create a Kubernetes secret in the Kf namespace for the Docker credentials created above, then patch it to the `subresource-apiserver` deployment for source uploads. First enable the Kf operator with Container Registry as the container registry (the command uses `gcr.io/${CLUSTER_PROJECT_ID}`; you can use your own custom registry by modifying the command):

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
export CONTAINER_REGISTRY="gcr.io/${CLUSTER_PROJECT_ID}"
kubectl patch kfsystem kfsystem \
  --type='json' \
  -p="[{'op': 'replace', 'path': '/spec/kf', 'value': {'enabled': true, 'config': {'spaceContainerRegistry':'${CONTAINER_REGISTRY}'}}}]"
```

Verify the `kf` namespace has been created by the Kf operator (this might take a few minutes):

```bash
kubectl get namespace kf
```

Create the Kubernetes secret for Docker registries:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
export secret_name="kf-gcr-key-${RANDOM}"
kubectl -n kf create secret docker-registry "${secret_name}" \
   --docker-username=_json_key --docker-server "${DOCKER_SERVER}" \
   --docker-password="${key_json}"
```

Update the Kf operator to specify the secret containing the Docker credentials:

Adapted (not in the official docs): a JSON merge patch (`--type='merge'`) sets only `spec.kf.config.secrets.build.imagePushSecrets`, instead of a JSON Patch `replace` of the whole `/spec/kf`, so the `enabled` and `spaceContainerRegistry` values set above are kept.

```bash
kubectl patch kfsystem kfsystem \
  --type='merge' \
  -p="{\"spec\":{\"kf\":{\"config\":{\"secrets\":{\"build\":{\"imagePushSecrets\":\"${secret_name}\"}}}}}}"
```

### Validate the installation

`kf doctor` runs up to 20 times to give the cluster time to reconcile and should result in a series of `PASS` results. If a component shows `FAIL` after the retries, see the Kf troubleshooting page (https://docs.cloud.google.com/migrate/kf/docs/2.11/support/troubleshooting).

```bash
kf doctor --retries=20
```

## Options / Props

### Google Distributed Cloud requirements

| Requirement | Detail |
|-------------|--------|
| User cluster | Meets the Cloud Service Mesh requirements |
| Logging and monitoring | Configured (Google Distributed Cloud on VMware or on bare metal, see the logging and monitoring pages the source links) |
| Fleet | The cluster is registered to a fleet |

### Kf requirements

| Component | Note |
|-----------|------|
| Cloud Service Mesh | Required |
| Tekton | Used by Kf; not a user-facing service |
| Google Service Account | A dedicated service account |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- The source uses `gcr.io` / Container Registry in its commands and describes the Docker server as `YOUR_DOCKER_SERVER_URL`; keep your own registry address there. The source also shows a Windows PowerShell variant of the environment variables (omitted).
- Credentials: the service account key is written to a temporary directory, read into the shell variable `key_json`, and the directory is removed with `rm -rf`; the key then lives in a Kubernetes secret (`docker-registry`, user `_json_key`). Treat the secret and the key like any service account key; the source does not describe rotation.
- Permissive: `roles/storage.admin` is granted on the whole project to the Kf service account.
- Deprecated: the steps use Container Registry and `gcr.io/${CLUSTER_PROJECT_ID}` as the source writes them, but "Container Registry is deprecated. Effective March 18, 2025, Container Registry is shut down and writing images to Container Registry is unavailable." (https://docs.cloud.google.com/artifact-registry/docs/transition/transition-from-gcr.md.txt). The successor is Artifact Registry (`gcp-devops`); the source notes that you can use your own registry by modifying the command.
- Review the access permissions of Kf components in [kf-dependencies.md](./kf-dependencies.md).
- Corrected from the official docs: the source writes the Docker credentials patch as `kubectl patch kfsystem kfsystem --type='json' -p="[{'op': 'replace', 'path': '/spec/kf', 'value': {'config': {'secrets':{'build':{'imagePushSecrets':'${secret_name}'}}}}}]"`, which replaces the whole `/spec/kf` value with a document that contains only `config.secrets.build` and so removes the `enabled: true` and `spaceContainerRegistry` set by the previous patch. The example uses a JSON merge patch, which keeps the other members of `spec.kf` and creates `secrets` when it does not exist yet (after the previous patch `spec.kf.config` has no `secrets`, so a JSON Patch `add` to the child path `/spec/kf/config/secrets/build` fails with "doc is missing path"). Checked offline with kubectl v1.33.9 (`kubectl patch -f ... --local`); `kubectl patch --help` lists the patch types "one of [json merge strategic]" and says "Strategic merge patch is not supported for custom resources." A merge patch must be strict JSON (double-quoted keys and strings); kubectl v1.33.9 rejected the single-quoted form with "Invalid JSON Patch".
- The first `kubectl patch` (enable Kf) replaces the whole `/spec/kf` value as the source writes it; it is the initial setup of the `kfsystem` resource applied just before. To change one setting later, patch only that member (see [customizing-features.md](../kf-apps-services/customizing-features.md)) instead of rerunning it.
- Distance line: Google Distributed Cloud software (VMware / bare metal clusters) is covered by `gcp-gke`; Cloud Service Mesh by `gcp-gke`.
- Adapted from the official docs: the source installs the CLI with `sudo mv /tmp/kf /usr/local/bin/kf` (for all users); the example moves it without `sudo` into `${HOME}/.local/bin` and puts that directory on `PATH` for the current shell (add the `export PATH=...` line to your shell profile to keep it).
- Source: https://docs.cloud.google.com/migrate/kf/docs/2.11/outside-gcp-install (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [install.md](./install.md)
- [install-kf-and-dependencies.md](./install-kf-and-dependencies.md)
- [upgrade.md](./upgrade.md)
