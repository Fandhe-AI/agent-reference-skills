---
source: https://docs.cloud.google.com/apigee/docs/api-platform/envoy-adapter/v2.0.x/troubleshooting
---

# Troubleshooting Apigee Adapter for Envoy (adapter v2.0.x)

Playbook for common Apigee Adapter for Envoy problems: Istio 404 (Not Found) errors, missing analytics, API keys or JWTs that are not rejected, valid API keys that fail, and remote service log levels. This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

### Istio 404 (Not Found): wildcard Gateway conflict

There can be only one Gateway definition that uses a wildcard `*` hosts value. If something else deployed includes a wildcard Gateway, client calls fail with a 404 status; delete or change one of the conflicting gateways.

```text
$ istioctl get gateways
GATEWAY NAME         HOSTS     NAMESPACE   AGE
bookinfo-gateway     *         default     20s
httpbin-gateway      *         default     3s
```

### Find where the route is failing

Work outward from the target. Set `WORKLOAD_POD` to the name of the target workload's pod and `GATEWAY_POD` to the name of the gateway pod in `istio-system` (the source uses both without defining them). First, verify you can access the workload from the sidecar:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
kubectl exec "${WORKLOAD_POD}" -c istio-proxy -- curl localhost:80/headers
```

Set your service address and get the IP address of the workload pod:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
SERVICE=httpbin.default.svc.cluster.local:80
  POD_IP=$(kubectl get pod "${WORKLOAD_POD}" -o jsonpath='{.status.podIP}')
```

Access the workload through the sidecar:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
kubectl exec "${WORKLOAD_POD}" -c istio-proxy -- curl -v "http://${SERVICE}/headers" --resolve "$SERVICE:$POD_IP"
```

Or, if Istio mTLS is enabled:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
kubectl exec "${WORKLOAD_POD}" -c istio-proxy -- curl -v "https://${SERVICE}/headers" --resolve "$SERVICE:$POD_IP" --key /etc/certs/key.pem --cert /etc/certs/cert-chain.pem --cacert /etc/certs/root-cert.pem --insecure
```

Access the service from the gateway (or a frontend sidecar):

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing. Also, the path is `/headers`, the endpoint the other checks on this page call.

```bash
kubectl -n istio-system exec "${GATEWAY_POD}" -- curl -v "http://${SERVICE}/headers"
```

Or, if Istio mTLS is enabled:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
kubectl -n istio-system exec "${GATEWAY_POD}" -- curl -v "https://${SERVICE}/headers" --key /etc/certs/key.pem --cert /etc/certs/cert-chain.pem --cacert /etc/certs/root-cert.pem --insecure
```

### Valid API key fails: check the request

Pass the Consumer Key in the `x-api-key` header:

```bash
curl http://localhost/hello -H "x-api-key: wwTcvmHvQ7Dui2qwj43GlKJAOwmo"
```

### Valid API key fails: check the Remote Service logs

Start the Remote Service with logging at the `debug` level (`REMOTE_SERVICE_HOME` is set in getting-started.md):

Adapted (not in the official docs): the binary is called by its path under `${REMOTE_SERVICE_HOME}` (set in getting-started.md), because it is not on `PATH`.

```bash
"${REMOTE_SERVICE_HOME}/apigee-remote-service-envoy" -l debug
```

Attempt to access your target and look for lines like these in the logs:

```text
Resolve api: helloworld.default.svc.cluster.local, path: /hello, scopes: []
Selected: [helloworld]
Eliminated: [helloworld2 doesn't match path: /hello]
```

## Options / Props

### Symptoms, probable causes and checks

| Symptom | Probable causes / checks |
|---|---|
| Missing analytics in the Analytics UI | Apigee intake can be delayed a few minutes; Envoy gRPC Access Log not configured correctly; Envoy cannot reach Remote Service; Remote Service is failing upload. |
| Missing or bad API key not being rejected (direct proxy) | Check the `ext-authz` configuration. |
| Missing or bad API key not being rejected (sidecar) | Be sure the listener is configured for intercept; check the `ext-authz` configuration. |
| Invalid requests are checked and allowed | Remote Service configured for fail open; Envoy not configured for RBAC checks. The Envoy `ext_authz` filter's `failure_mode_allow` property changes the filter's behavior on errors. |
| Missing or bad JWT not being rejected | The probable cause is that the Envoy JWT filter is not configured. |
| Valid API key fails | Envoy cannot reach the remote service; your credentials are not valid; Apigee API product not configured for target and env; Envoy is not aware of the Apigee API product. |

### Valid API key fails: checks on the API product (Apigee)

| Question | What to check |
|---|---|
| Is it enabled for your environment (test vs prod)? | The product must be bound to the same environment as your Remote Service. |
| Is it bound to the target you're accessing? | Check the **Apigee remote service targets** section. The service name must be a fully qualified host name; for an Istio service it looks like `helloworld.default.svc.cluster.local` (the `helloworld` service in the `default` namespace). |
| Does the resource path match your request? | A path like `/` or `/**` matches any path; you can also use `*` or `**` wildcards. |
| Do you have a developer app? | The API product must be bound to a developer app to check its keys. |
| Is `operationConfigType` set to `remoteservice`? | Check the API product with the Apigee Management API (`organizations.apiproducts.get`) and confirm `operationConfigType` is `remoteservice`. |
| Are you using a good Consumer Key? | Ensure the credentials of the app you use are approved for your API product. |

### Remote service log levels

| Level | Description |
|---|---|
| `debug` | The most verbose logging mode. |
| `info` | The default. |
| `warn` | — (listed between `info` and `error` in order of verbosity) |
| `error` | Least verbose logging mode. |

## Notes

- Adapted from the official docs: the source runs `apigee-remote-service-envoy -l debug` by the bare binary name; it is not on `PATH` after the download in getting-started.md, so the command calls `"${REMOTE_SERVICE_HOME}/apigee-remote-service-envoy"`.
- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Corrected from the official docs: the first gateway check called `http://$SERVICE/header`, while the mTLS variant and the workload checks call `/headers`; a request to `/header` would fail on a healthy path and be mistaken for a routing fault, so `/headers` is used.
- The `--insecure` flag in the mTLS commands makes `curl` skip verification of the server certificate; use them only for in-cluster diagnostics as the source does.
- The management API reference for the API product check is `https://docs.cloud.google.com/apigee/docs/reference/apis/apigee/rest/v1/organizations.apiproducts/get`.
- For the Envoy `ext_authz` filter and `failure_mode_allow`, the source links Envoy's External Authorization documentation (v1.15.0 API). For JWT debugging see [operation.md](./operation.md).
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/envoy-adapter/v2.0.x/troubleshooting (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [operation.md](./operation.md)
- [example-apigee.md](./example-apigee.md)
- [example-hybrid.md](./example-hybrid.md)
- [getting-started.md](./getting-started.md)
