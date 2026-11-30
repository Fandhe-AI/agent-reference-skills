---
source: https://docs.cloud.google.com/endpoints/docs/grpc/troubleshoot-gke-deployment
---

# Troubleshooting Endpoints deployments on GKE and Kubernetes (gRPC)

Troubleshooting techniques for Endpoints deployments on Google Kubernetes Engine (GKE) and Kubernetes: a failed `kubectl create -f gke.yaml`, missing metrics and logs, reading Extensible Service Proxy (ESP) logs, a service name mismatch (`Fetching service config failed`), checking the ESP configuration files, and the Endpoints status page.

## Signature / Usage

### Failed in `kubectl create -f gke.yaml`

```bash
gcloud auth login
gcloud auth application-default login
```

```bash
gcloud container clusters create CLUSTER_NAME
```

`kubectl` authenticates to GKE through `gke-gcloud-auth-plugin`. Check that the plugin is installed, and install it if the check fails (for gcloud CLI installs from apt or yum, see the `gcp-gke` skill for the package names):

Adapted (not in the official docs): the plugin check and installation are added from the GKE page "Install kubectl and configure cluster access" (https://docs.cloud.google.com/kubernetes-engine/docs/how-to/cluster-access-for-kubectl).

```bash
gke-gcloud-auth-plugin --version
```

Adapted (not in the official docs): added from the same GKE page.

```bash
gcloud components install gke-gcloud-auth-plugin
```

```bash
gcloud container clusters get-credentials CLUSTER_NAME
```

### Access ESP logs

```text
kubectl get pod

NAME                       READY     STATUS    RESTARTS   AGE
esp-echo-174578890-x09gl   2/2       Running   2          21s
```

```bash
kubectl logs POD_NAME -c CONTAINER_NAME
```

```bash
kubectl logs esp-echo-174578890-x09gl -c esp
```

### Verify the service name (`Fetching service config failed`)

```yaml
containers:
- name: esp
  image: gcr.io/endpoints-release/endpoints-runtime:1
  args: [
    "--http_port=8081",
    "--backend=127.0.0.1:8080",
    "--service=SERVICE_NAME",
    "--rollout_strategy=managed"
  ]
```

Adapted (not in the official docs): `kubectl apply -f` instead of `kubectl create -f`, because the Deployment already exists and only its `--service` argument changes.

```bash
kubectl apply -f deployment.yaml
```

If the incorrect name is in `api_config.yaml`, delete the service, correct the `name` property and redeploy:

```bash
gcloud endpoints services delete SERVICE_NAME
```

```bash
gcloud endpoints services deploy api_descriptor.pb api_config.yaml api_config_http.yaml
```

### Check configuration files and the status page

Adapted (not in the official docs): `--` is added before the command (`kubectl exec -ti -c CONTAINER_NAME POD_NAME bash` in the source).

```bash
kubectl exec -ti -c CONTAINER_NAME POD_NAME -- bash
```

```bash
curl http://localhost:8090/endpoints_status
```

```text
"serviceConfigRollouts": {
    "rolloutId": "2017-08-09r27",
    "percentages": {
         "2017-08-09r26": "100"
    }
}
```

## Options / Props

| Item | Detail |
|------|--------|
| `/etc/nginx/endpoints/nginx.conf` | the `nginx` config file with ESP directives |
| `/etc/nginx/endpoints/service.json` | the service configuration file |
| `localhost:8090/endpoints_status` | status page; `rolloutId` is the service configuration ID that ESP is using when `rollout_strategy` is `managed` |
| Missing metrics and logs | check that all required services are enabled and all required permissions are granted (see the Kubernetes Engine getting-started page) |

## Notes

- Service name check: the `--service` value in `deployment.yaml` must match the host name in the `name` property of `api_config.yaml`.
- Destructive: deleting the service with `gcloud endpoints services delete` takes 30 days for the service to be deleted from Google Cloud, and you cannot reuse the service name during this time. Within those 30 days the service can be restored with `gcloud endpoints services undelete` (see [restore-managed-service.md](https://docs.cloud.google.com/endpoints/docs/openapi/restore-managed-service)). Try this in a disposable project first.
- Corrected from the official docs: the source writes the service configuration file as `service.jso` and the directory as `etc/nginx/endpoints/` (no leading slash). The ESP custom nginx page (https://docs.cloud.google.com/endpoints/docs/openapi/custom-nginx, retrieved 2026-11-30) gives the paths as `/etc/nginx/endpoints/nginx.conf` and `/etc/nginx/endpoints/service.json` ("it has to be /etc/nginx/endpoints/service.json exactly"), so the table uses those paths.
- Corrected from the official docs: the source writes `kubectl exec -ti -c CONTAINER_NAME POD_NAME bash` without `--`. kubectl v1.33.9 rejects it ("exec [POD] [COMMAND] is not supported anymore. Use exec [POD] -- [COMMAND] instead"), and its help gives `kubectl exec (POD | TYPE/NAME) [-c CONTAINER] [flags] -- COMMAND [args...]`.
- The status page step also requires installing `curl` in the container; the source links https://curl.haxx.se/download.html.
- The source shows ESP (container `gcr.io/endpoints-release/endpoints-runtime:1`), not ESPv2.
- Not shown: the Console cluster-creation option and the duplicate `kubectl exec` block for the status page.
- Distance: GKE clusters and `gcloud container` are in `gcp-gke`.
- Source: https://docs.cloud.google.com/endpoints/docs/grpc/troubleshoot-gke-deployment (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: after correcting `--service` in `deployment.yaml` for a Deployment that already exists, the source says to run `kubectl create -f deployment.yaml`; `kubectl create` does not update an existing resource, so the example uses `kubectl apply -f deployment.yaml`. kubectl v1.33.9 `kubectl apply --help` says "Apply a configuration to a resource by file name or stdin. The resource name must be specified. This resource will be created if it doesn't exist yet. To use 'apply', always create the resource initially with either 'apply' or 'create --save-config'." If the Deployment was first created with plain `kubectl create`, the last sentence of that help applies.
- Adapted from the official docs: the source's steps for the `kubectl create` failure are `gcloud auth login` and `gcloud auth application-default login`, `gcloud container clusters create` and `gcloud container clusters get-credentials`; they do not include `gke-gcloud-auth-plugin`. The GKE page "Install kubectl and configure cluster access" (https://docs.cloud.google.com/kubernetes-engine/docs/how-to/cluster-access-for-kubectl, retrieved 2026-11-16, as summarized in the `gcp-gke` skill) says that `kubectl` and other clients require `gke-gcloud-auth-plugin` and that the plugin is mandatory for Kubernetes 1.26 and later clients; Application Default Credentials alone do not set it up. The page adds the plugin check and installation (the `gcloud components install COMPONENT-IDS` syntax matches the gcloud 593.0.0 help).

## Related

- [deploy-endpoints-config.md](./deploy-endpoints-config.md)
- [configure-endpoints.md](./configure-endpoints.md)
