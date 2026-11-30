---
source: https://docs.cloud.google.com/apigee/docs/api-platform/envoy-adapter/v2.0.x/getting-started
---

# Apigee Adapter for Envoy: concepts and installation (v2.0.x)

Apigee Adapter for Envoy is an Apigee-managed API gateway that uses Envoy to proxy API traffic; it can run on premises or in a multi-cloud environment and relies on Apigee for API authentication and authorization (API keys and OAuth), quota management and API analytics. This page covers the architecture, the installation options and how to download the two applications you need: the Apigee Remote Service CLI (`apigee-remote-service-cli`) and the Apigee Remote Service for Envoy (`apigee-remote-service-envoy`). It applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

### Download and extract the CLI and the Remote Service

Create a base directory for the Remote Service CLI and the Remote Service:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
mkdir ~/envoy-adapter
cd ~/envoy-adapter
export ENVOY_HOME="${PWD}"
```

Download the latest release of each application into `$ENVOY_HOME` (pick the package for your operating system): the Apigee Remote Service CLI from `https://github.com/apigee/apigee-remote-service-cli/releases` and the Apigee Remote Service for Envoy from `https://github.com/apigee/apigee-remote-service-envoy/releases`. Then create the directories for the extracted contents:

```bash
mkdir apigee-remote-service-cli
mkdir apigee-remote-service-envoy
```

Extract the tar files (then delete the tar files):

```bash
tar -xf apigee-remote-service-cli_version_platform.tar.gz -C apigee-remote-service-cli
tar -xf apigee-remote-service-envoy_version_platform.tar.gz -C apigee-remote-service-envoy
```

Create the environment variables used throughout the documentation:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
export CLI_HOME="${PWD}/apigee-remote-service-cli"
export REMOTE_SERVICE_HOME="${PWD}/apigee-remote-service-envoy"
```

## Options / Props

### Installation options

| Context | Guide |
|---|---|
| Native service (Envoy and the Remote Service run locally, not inside a Kubernetes cluster; works for both Apigee and Apigee hybrid) | [example-apigee.md](./example-apigee.md) |
| Service deployed to the Istio service mesh integrated with Apigee hybrid | [example-hybrid.md](./example-hybrid.md) |

### Architecture components

| Plane / component | Role |
|---|---|
| Management plane | Components deployed on Google Cloud. |
| Data plane | Runs remotely, on premises or in a cloud provider environment; includes the Envoy proxy and Apigee Remote Service. |
| Envoy proxy | Exposes the API endpoint to consumer / client apps; passes the security context (HTTP headers) to the Apigee Remote Service; forwards allowed calls to the backend. |
| Apigee Remote Service | Policy decision point (PDP) that advises Envoy to allow or deny access for the request; asynchronously polls the management plane and downloads proxy, API product and other configuration. |

### Communication with the management plane

| Function | Condition |
|---|---|
| Generating OAuth tokens | Requires the management plane. |
| Verifying API keys | A connection is required for the first verification, after which the key is cached. |
| Enforcing quotas | Requires the management plane. |
| Sending analytics data | Sent asynchronously to the management plane. |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- The adapter tolerates temporary communication interruptions with the management plane; over time an interruption can lead to loss of functionality. It requires communication with the management plane for the functions in the table above.
- Benefits stated by the source: reduced latency for services that run in close proximity; the full suite of Apigee Analytics metrics, dashboards and APIs; API traffic kept within enterprise-approved boundaries for security or compliance; asynchronous communication so analytics capture does not affect latency.
- Why not a full on-premises Apigee: the source states that a full deployment of Apigee is large and complex (key management, monetization, analytics), so deploying it in each data center is not always desirable.
- The source also shows two overview videos and the architecture figure; they are not reproduced here.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/envoy-adapter/v2.0.x/getting-started (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/envoy-adapter/v2.0.x/concepts (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [example-apigee.md](./example-apigee.md)
- [example-hybrid.md](./example-hybrid.md)
- [operation.md](./operation.md)
- [troubleshooting.md](./troubleshooting.md)
