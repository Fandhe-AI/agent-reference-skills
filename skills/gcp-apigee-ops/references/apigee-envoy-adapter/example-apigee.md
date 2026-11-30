---
source: https://docs.cloud.google.com/apigee/docs/api-platform/envoy-adapter/v2.0.x/example-apigee
---

# Native Envoy example for Apigee and Apigee hybrid (adapter v2.0.x)

Install and run Envoy and the Apigee Remote Service locally (not inside a Kubernetes cluster), provision Apigee with the Remote Service CLI, generate a sample Envoy configuration and test with an API key. This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately); the same example works for both. Analytics data is pushed to Apigee Analytics.

## Signature / Usage

### Provision Apigee

Provisioning deploys the API proxies used for adapter operations, sets up a certificate on Apigee and generates the credentials the remote service uses to connect to Apigee. Go to the CLI directory (`CLI_HOME`; it and `REMOTE_SERVICE_HOME` are set in getting-started.md) and set the variables used by the provisioning command:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
cd "${CLI_HOME}"
```

```bash
export ORG=organization_name
export ENV=environment_name
export RUNTIME=host_alias_url
export NAMESPACE=hybrid_runtime_namespace  ## Apigee hybrid only
export AX_SERVICE_ACCOUNT=analytics_service_account  ## Optional
```

Get an access token:

Adapted (not in the official docs): the source's `;echo $TOKEN` is removed so the access token is not printed to the terminal or captured in logs.

```bash
TOKEN=$(gcloud auth print-access-token)
```

Provision (not upgrading). For Apigee hybrid, add `--namespace $NAMESPACE`:

Adapted (not in the official docs): the output is written to a new mode 600 file created by `mktemp` (`CONFIG_TMP`) and then renamed to `config.yaml`, so `config.yaml` is mode 600 even if it already existed. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
CONFIG_TMP="$(mktemp ./config.yaml.XXXXXX)" && \
./apigee-remote-service-cli provision --organization "${ORG}" --environment "${ENV}" \
     --runtime "${RUNTIME}" --analytics-sa "${AX_SERVICE_ACCOUNT}" --token "${TOKEN}" > "${CONFIG_TMP}" && \
mv -f "${CONFIG_TMP}" config.yaml
```

Provision when upgrading an existing adapter (adds `--force-proxy-install`, which replaces the Apigee proxy with the latest proxy). For Apigee hybrid, add `--namespace $NAMESPACE`:

Adapted (not in the official docs): the output is written to a new mode 600 file created by `mktemp` (`CONFIG_TMP`) and then renamed to `config.yaml`, so `config.yaml` is mode 600 even if it already existed. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
CONFIG_TMP="$(mktemp ./config.yaml.XXXXXX)" && \
./apigee-remote-service-cli provision --force-proxy-install --organization "${ORG}" --environment "${ENV}" \
     --runtime "${RUNTIME}" --analytics-sa "${AX_SERVICE_ACCOUNT}" --token "${TOKEN}" > "${CONFIG_TMP}" && \
mv -f "${CONFIG_TMP}" config.yaml
```

The generated `config.yaml` begins with this ConfigMap (the source's sample), followed by two Secrets (policy secret and analytics secret) and a ServiceAccount. For Apigee hybrid, apply it to the cluster where Apigee hybrid is installed.

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: apigee-remote-service-envoy
  namespace: apigee
data:
  config.yaml: |
    tenant:
      remote_service_api: https://apitest.mydomain.com/remote-service
      org_name: my-org
      env_name: test
    analytics:
      collection_interval: 10s
    auth:
      jwt_provider_key: https://apitest.mydomain.com/remote-service/token
```

### Run `apigee-remote-service-envoy`

Natively, with the config file output by the provisioning command:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
"${REMOTE_SERVICE_HOME}/apigee-remote-service-envoy" -c config_file_path/config.yaml
```

On Docker, with the local `config.yaml` mounted as `/config.yaml`. The image runs as a non-root user and the provision commands above create `config.yaml` with mode 600, so give the user the container runs as read access to the file first:

```bash
docker run -v ./config.yaml:/config.yaml google/apigee-envoy-adapter:v2.0.3
```

### Create a sample Envoy configuration and run Envoy

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
"${CLI_HOME}/apigee-remote-service-cli" samples templates
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
"${CLI_HOME}/apigee-remote-service-cli" samples create --template TEMPLATE -c ./config.yaml
```

The command creates `./samples/envoy-config.yaml`. Download an Envoy binary (https://www.getenvoy.io/) or build it (https://www.envoyproxy.io/docs/envoy/latest/start/building), then run Envoy with the sample configuration (the sample is for the `httpbin.org` service):

```bash
envoy -c ./samples/envoy-config.yaml
```

### Test the installation

Without an API key the call is rejected with `403 Forbidden`:

```bash
curl -i http://localhost:8080/headers -H "HOST:httpbin.org"
```

With the key the call returns `200`. In the source the response is a list of headers, including the `X-Apigee-*` headers the adapter adds; httpbin's `/headers` echoes the request headers, so that body also contains the API key. The command below prints only the status code. The sample configuration is for the public `httpbin.org` service, so the API key is also sent to that third-party host: use the key of a test app created for this check, and revoke it or delete the app afterwards.

Adapted (not in the official docs): `-i` replaced by `-s -o /dev/null -w '%{http_code}\n'`, so the response that echoes the `x-api-key` header is not printed.

```bash
export APIKEY=YOUR_API_KEY
curl -s -o /dev/null -w '%{http_code}\n' http://localhost:8080/headers -H "HOST:httpbin.org" -H "x-api-key: $APIKEY"
```

## Options / Props

### Provisioning variables

| Variable | Description |
|---|---|
| `organization_name` | The name of your Apigee organization. |
| `environment_name` | The name of an environment in your organization. |
| `host_alias_url` | For Apigee hybrid, a URL that includes the `hostAlias` for a virtual host defined in your hybrid configuration. For Apigee, a hostname from the environment group that includes the environment (Apigee UI: **Admin > Environments > Groups**). The URL must start with `https://`, for example `https://apitest.mydomain.net`. |
| `hybrid_runtime_namespace` | (Apigee hybrid only) The namespace in which the hybrid runtime components are deployed. The default namespace for a hybrid deployment is `apigee`. |
| `analytics_service_account` | (Optional) Path to a Google Cloud service account key JSON file that has the `Apigee Analytics Agent` role (see the Provision command in the adapter reference). |

### Docker images

| Variation | Image |
|---|---|
| Google distroless | `google/apigee-envoy-adapter:v2.0.3` |
| Ubuntu | `google/apigee-envoy-adapter:v2.0.3-ubuntu` |
| Ubuntu with Boring Crypto | `google/apigee-envoy-adapter:v2.0.3-boring` |

## Notes

- Adapted from the official docs: the source calls httpbin's `/headers` with the API key and `-i`, which prints the response; `/headers` returns the request headers, and the source's sample output shows the key in `X-Api-Key` and `X-Apigee-Clientid`. Only the HTTP status is printed here. Because the target is the public `httpbin.org`, a test key that is revoked after the check is used.
- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Prerequisites: the Remote Service and CLI downloaded as in [getting-started.md](./getting-started.md); the Google Cloud SDK (`gcloud`) and `kubectl` installed; for the native Envoy run, an Envoy binary.
- Roles: if you are not an owner of the Google Cloud project associated with the Apigee organization, your user account needs either the **Apigee Organization Admin** role, or both the **API Creator** and **Deployer** roles.
- Not verified: the Apigee predefined roles page (https://docs.cloud.google.com/iam/docs/roles-permissions/apigee, retrieved 2026-11-14) lists no role named "API Creator" or "Deployer"; the role names are copied as the source writes them.
- Analytics credentials: by default the adapter looks for default service account credentials in your Google Cloud project to send analytics data to Apigee. To use another service account, it must have the `apigee.analyticsAgent` role and its key is referenced in the provisioning command.
- Upgrading: you must add `--force-proxy-install` to `provision`; this flag forces the Apigee proxy to be replaced with the latest proxy.
- The Docker image runs as a non-root user; make sure it is granted read permission to the `config.yaml` file (the file is mode 600 and readable only by its owner, so grant read access to the user the container runs as). The source says to use the latest version; the images shown are tagged `v2.0.3`.
- Adapted from the official docs: the source runs `TOKEN=$(gcloud auth print-access-token);echo $TOKEN`; the `echo` is removed so the access token is not printed to the terminal or captured in logs.
- The generated `config.yaml` contains Kubernetes Secret manifests (`remote-service.key`, `client_secret.json`); the source does not say how to protect the file, so treat it as a credential. The commands write the output to a new file created by `mktemp` in the current directory and rename it to `config.yaml`: `mktemp` creates a new file that only the owner can read and write (mode 600), and the rename keeps that mode, whereas `> config.yaml` (or `umask 077`) keeps the mode of an existing `config.yaml`.
- The test call must include the `HOST` header set to the remote service host that was set in the API product. Configure an API product and get an API key as described in [operation.md](./operation.md).
- Uninstall: remove the adapter wherever it runs (natively or on Docker); delete the **remote-service** and **remote-token** proxies from your Apigee environment(s); remove unused API products or operations used by the Envoy adapter use cases. These deletions are irreversible; try them in a disposable project first.
- The source links Step 1 of the Apigee hybrid `v1.14` install ("Create a cluster") as the place the hybrid cluster was created.
- Omitted blocks: the `gcloud config list` / `gcloud config set project project-id` / `gcloud auth login` checks (set your gcloud project to the one associated with the Apigee organization and authenticate), the Secret and ServiceAccount parts of the sample `config.yaml` (base64 values are elided with `...` in the source) and the `403` response output.
- The source's next steps point to Apigee Analytics (Analyze > API Metrics > API Proxy Performance); its example 200 response body with the `X-Apigee-*` headers is omitted here.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/envoy-adapter/v2.0.x/example-apigee (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [getting-started.md](./getting-started.md)
- [example-hybrid.md](./example-hybrid.md)
- [operation.md](./operation.md)
- [troubleshooting.md](./troubleshooting.md)
