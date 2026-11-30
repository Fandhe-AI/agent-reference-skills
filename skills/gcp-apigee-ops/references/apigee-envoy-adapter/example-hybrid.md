---
source: https://docs.cloud.google.com/apigee/docs/api-platform/envoy-adapter/v2.0.x/example-hybrid
---

# Apigee hybrid example with Kubernetes and Istio (adapter v2.0.x)

Deploy the Apigee Remote Service for Envoy into an Istio service mesh in the same Kubernetes cluster as Apigee hybrid. An Envoy proxy runs as an Istio sidecar with a sample `httpbin` service; the sidecar handles the API traffic and talks to the Remote Service, which retrieves API product and proxy information from the hybrid management plane. This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately); this example is for an Apigee hybrid deployment.

## Signature / Usage

### Provision Apigee hybrid

Run the CLI commands on this page from `$CLI_HOME`, where `./apigee-remote-service-cli` and the generated `./config.yaml` are:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
cd "${CLI_HOME}"
```

Adapted (not in the official docs): the source's `;echo $TOKEN` is removed so the access token is not printed to the terminal or captured in logs.

```bash
TOKEN=$(gcloud auth print-access-token)
```

```bash
export ORG=organization_name
export ENV=environment_name
export RUNTIME=host_alias_url
export NAMESPACE=hybrid_runtime_namespace
export AX_SERVICE_ACCOUNT=analytics_service_account  ## Optional
```

Provision (not upgrading):

Adapted (not in the official docs): the output is written to a new mode 600 file created by `mktemp` (`CONFIG_TMP`) and then renamed to `config.yaml`, so `config.yaml` is mode 600 even if it already existed. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
CONFIG_TMP="$(mktemp ./config.yaml.XXXXXX)" && \
./apigee-remote-service-cli provision --organization "${ORG}" --environment "${ENV}" \
     --runtime "${RUNTIME}" --namespace "${NAMESPACE}" --analytics-sa "${AX_SERVICE_ACCOUNT}" --token "${TOKEN}" > "${CONFIG_TMP}" && \
mv -f "${CONFIG_TMP}" config.yaml
```

Provision when upgrading an existing adapter:

Adapted (not in the official docs): the output is written to a new mode 600 file created by `mktemp` (`CONFIG_TMP`) and then renamed to `config.yaml`, so `config.yaml` is mode 600 even if it already existed. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
CONFIG_TMP="$(mktemp ./config.yaml.XXXXXX)" && \
./apigee-remote-service-cli provision --force-proxy-install --organization "${ORG}" --environment "${ENV}" \
     --runtime "${RUNTIME}" --namespace "${NAMESPACE}" --analytics-sa "${AX_SERVICE_ACCOUNT}" --token "${TOKEN}" > "${CONFIG_TMP}" && \
mv -f "${CONFIG_TMP}" config.yaml
```

The generated `config.yaml` begins with this ConfigMap (the source's sample; the file is followed by the Secrets and ServiceAccount described below):

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: apigee-remote-service-envoy
  namespace: apigee
data:
  config.yaml: |
    tenant:
      remote_service_api: https://apitest.example.com/remote-service
      org_name: hybrid-gke
      env_name: test
    analytics:
      collection_interval: 10s
    auth:
      jwt_provider_key: https://apitest.example.com/remote-token/token
```

The file also holds two Secrets (`hybrid-gke-new-test-policy-secret` holding `remote-service.crt`, `remote-service.key` and `remote-service.properties`, and `hybrid-gke-new-test-analytics-secret` holding `client_secret.json`, in the source's sample) and a ServiceAccount `apigee-remote-service-envoy`, all in the runtime namespace (`apigee` in the source's sample). Apply the configuration to the cluster where Apigee hybrid is installed, then verify the proxy and certificate (the call should return valid JSON; provisioning can take time, so retry after a minute):

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
kubectl apply -f "${CLI_HOME}/config.yaml"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
curl -i "${RUNTIME}/remote-token/certs"
```

### Create sample configuration files

From `$CLI_HOME`:

```bash
./apigee-remote-service-cli samples create -c ./config.yaml --template istio-1.12
```

Output in `./samples`: `apigee-envoy-adapter.yaml`, `envoyfilter-sidecar.yaml`, `httpbin.yaml`, `request-authentication.yaml`. To see other template versions run `./apigee-remote-service-cli samples templates`.

### Deploy a test service

Enable Istio injection in the `default` namespace (open source Istio):

```bash
kubectl label namespace default istio-injection=enabled --overwrite
```

With ASM:

```bash
kubectl label namespace default istio-injection=enabled istio.io/rev=REVISION --overwrite
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
kubectl apply -f "${CLI_HOME}/samples/httpbin.yaml"
```

Start a `curl` client in the cluster and call the service (leave the shell open for the later test):

```bash
kubectl run -it curl --image=curlimages/curl --restart=Never -- sh
```

```bash
curl -i httpbin.default.svc.cluster.local/headers
```

### Run the Remote Service for Envoy

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
kubectl apply -f "${CLI_HOME}/samples/apigee-envoy-adapter.yaml"
```

Apply the `EnvoyFilter` to the Istio sidecars in the default namespace so the `httpbin` sidecar can communicate with the Apigee Remote Service:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
kubectl apply -f "${CLI_HOME}/samples/envoyfilter-sidecar.yaml"
```

### Test the installation

From the `curl` shell, call the service again without a key (rejected with `403 Forbidden`), then with a key (expect `200`; httpbin's `/headers` echoes the request headers, including the key, so only the status code is printed):

Adapted (not in the official docs): `-i` replaced by `-s -o /dev/null -w '%{http_code}\n'`, so the response that echoes the `x-api-key` header is not printed.

```bash
export APIKEY=YOUR_API_KEY
curl -s -o /dev/null -w '%{http_code}\n' httpbin.default.svc.cluster.local/headers -H "x-api-key: $APIKEY"
```

### Uninstall

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
kubectl delete -f "${CLI_HOME}/samples/envoyfilter-sidecar.yaml"
  kubectl delete -f "${CLI_HOME}/samples/apigee-envoy-adapter.yaml"
  kubectl delete -f "${CLI_HOME}/samples/httpbin.yaml"
  kubectl delete -f "${CLI_HOME}/config.yaml"
```

## Options / Props

### Prerequisites

| Requirement | Detail |
|---|---|
| Istio | Installed. The Apigee Remote Service CLI supports Istio versions up to 1.24. |
| Apigee Remote Service and CLI | Installed as in [getting-started.md](./getting-started.md). Version 1.2.5 or a later version of the CLI is required. |
| Tools | Google Cloud SDK (`gcloud`) and `kubectl`. |
| Roles | If you are not an owner of the Google Cloud project: **Apigee Organization Admin**, or both **API Creator** and **Deployer**. |

### Provisioning variables

| Variable | Description |
|---|---|
| `organization_name` | The name of the Apigee organization for your Apigee hybrid installation. |
| `environment_name` | The name of an environment in your Apigee hybrid organization. |
| `host_alias_url` | A URL that includes the `hostAlias` for a virtual host defined in your hybrid configuration. Must start with `https://`, for example `https://apitest.apigee-hybrid-docs.net`. |
| `hybrid_runtime_namespace` | The namespace in which the hybrid runtime components are deployed. The default namespace for a hybrid deployment is `apigee`. |
| `analytics_service_account` | (Optional) Path to a Google Cloud service account key JSON file that has the `Apigee Analytics Agent` role. The service account must have the `apigee.analyticsAgent` role. |

## Notes

- Adapted from the official docs: the source calls httpbin's `/headers` with the API key and `-i`, which prints the response; `/headers` returns the request headers, and the source's sample output shows the key in `X-Api-Key` and `X-Apigee-Clientid`. Only the HTTP status is printed here.
- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Self-signed certificates: if your hybrid runtime installation is configured with self-signed TLS certificates for the virtual host, the source says you must use the `--insecure` flag with the `provision` command. This skips certificate verification for the provisioning call to the runtime; the source does not show the full command with the flag.
- Not verified: the Apigee predefined roles page (https://docs.cloud.google.com/iam/docs/roles-permissions/apigee, retrieved 2026-11-14) lists no role named "API Creator" or "Deployer"; the role names in the Roles row are copied as the source writes them.
- Upgrading: add `--force-proxy-install` to `provision`; it forces the Apigee proxy to be replaced with the latest proxy.
- Adapted from the official docs: the source runs `TOKEN=$(gcloud auth print-access-token);echo $TOKEN`; the `echo` is removed so the access token is not printed to the terminal or captured in logs.
- The command output is redirected to `config.yaml`, which contains Kubernetes Secret manifests (`remote-service.key`, `client_secret.json`); the source does not say how to protect it, so treat it as a credential. The commands write the output to a new file created by `mktemp` in the current directory and rename it to `config.yaml`: `mktemp` creates a new file that only the owner can read and write (mode 600), and the rename keeps that mode, whereas `> config.yaml` (or `umask 077`) keeps the mode of an existing `config.yaml`.
- The source applies the configuration to the cluster created in Step 1 of the Apigee hybrid `v1.14` install ("Create a cluster").
- Deprecated: the "With ASM" step is kept as the source writes it. Anthos Service Mesh is now Cloud Service Mesh (see `gcp-gke`), and the Apigee hybrid release notes list "Support for customer-installed Anthos Service Mesh deprecated" for hybrid v1.9.0 (https://docs.cloud.google.com/apigee/docs/hybrid/release-notes, retrieved 2026-11-30).
- Istio injection in the `default` namespace is required for the sidecar deployment; all instructions assume the `default` namespace.
- The sample template used is `istio-1.12`, while the CLI supports Istio versions up to 1.24.
- The `kubectl delete -f` uninstall commands remove the sample service, filter, adapter and provisioned configuration; try this in a disposable cluster first. The source also says to delete the **remote-service** and **remote-token** proxies from your Apigee environment(s) and remove unused API products or operations.
- The API key is obtained as described in [operation.md](./operation.md). Distance line: Istio itself is not covered here; Apigee hybrid installation is covered by the Apigee hybrid pages of this skill.
- Omitted blocks: the Secret and ServiceAccount parts of the sample `config.yaml` (base64 values are elided with `...` in the source; the sample was generated on 2020-11-20), `gcloud config list`, `gcloud config set project project-id` and `gcloud auth login` (point gcloud at the project of your hybrid organization and authenticate).
- The source also shows the example outputs (the JWKS JSON returned by `/remote-token/certs`, the `200 OK` header listing and the `403` response); they are omitted here.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/envoy-adapter/v2.0.x/example-hybrid (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [getting-started.md](./getting-started.md)
- [example-apigee.md](./example-apigee.md)
- [operation.md](./operation.md)
- [troubleshooting.md](./troubleshooting.md)
