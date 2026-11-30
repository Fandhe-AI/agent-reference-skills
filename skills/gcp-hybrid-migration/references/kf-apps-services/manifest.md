---
source: https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/manifest
---

# Kf app manifest (Kf 2.11)

App manifests record an app's execution environment declaratively so apps deploy consistently and reproducibly. Manifests are YAML files in the root directory of the app, named `manifest.yml` or `manifest.yaml`. A Kf manifest has a single top-level element, `applications`, which contains one or more application entries.

## Signature / Usage

### Minimal app

A bare-bones manifest that builds an app by auto-detecting the buildpack from the uploaded source and deploys one instance.

```yaml
---
applications:
- name: my-minimal-application
```

### Simple app

A full manifest for a more traditional Java app.

```yaml
---
applications:
- name: account-manager
  # only upload src/ on push
  path: src
  # use the Java buildpack
  buildpacks:
  - java
  env:
    # manually configure the buildpack's Java version
    BP_JAVA_VERSION: 8
    ENVIRONMENT: PRODUCTION
  # use less disk and memory than default
  disk_quota: 512M
  memory: 512M
  # Increase default CPU from .1 to .2
  cpu: 200m
  instances: 3
  # make the app listen on three routes
  routes:
  - route: accounts.mycompany.com
  - route: accounts.datacenter.mycompany.internal
  - route: mycompany.com/accounts
  # set up a longer timeout and custom endpoint to validate
  # when the app comes up
  timeout: 300
  health-check-type: http
  health-check-http-endpoint: /healthz
  # attach two services by name
  services:
  - customer-database
  - web-cache
```

### Docker app

Docker apps MUST listen on the `PORT` environment variable.

```yaml
---
applications:
- name: white-label-app
  # use a pre-built docker image (must listen on $PORT)
  docker:
    image: gcr.io/my-company/white-label-app:123
  env:
    # add additional environment variables
    ENVIRONMENT: PRODUCTION
  disk_quota: 1G
  memory: 1G
  # 2 CPUs
  cpu: 2000m
  instances: 1
  routes:
  - route: white-label-app.mycompany.com
```

### App with multiple ports

```yaml
---
applications:
- name: b2b-server
  ports:
  - port: 8080
    protocol: http
  - port: 9090
    protocol: http
  - port: 2525
    protocol: tcp
  routes:
  - route: b2b-admin.mycompany.com
    appPort: 9090
  - route: b2b.mycompany.com
    # gets the default (first) port
```

## Options / Props

### Application fields

Fields marked with a dagger are unique to Kf.

| Field | Type | Description |
|---|---|---|
| `name` | `string` | The name of the application. Lower-case alphanumeric characters and dashes; must not start with a dash. |
| `path` | `string` | The path to the source of the app. Defaults to the manifest's directory. |
| `buildpacks` | `string[]` | A list of buildpacks to apply to the app. |
| `stack` | `string` | Base image to use for apps created with a buildpack. |
| `docker` | `object` | A docker object (see Docker fields). |
| `env` | `map` | Key/value pairs used as the environment variables for the app and build. |
| `services` | `string[]` | Service instance names to automatically bind to the app. |
| `disk_quota` | `quantity` | The amount of disk the application gets. Defaults to 1GiB. |
| `memory` | `quantity` | The amount of RAM for the app. Defaults to 1GiB. |
| `cpu` † | `quantity` | The amount of CPU for the application. Defaults to 100m (1/10th of a CPU). |
| `instances` | `int` | The number of instances to run. Defaults to 1. |
| `routes` | `object[]` | A list of routes the app should listen on (see Route fields). |
| `no-route` | `boolean` | If true, the application will not be routable. |
| `random-route` | `boolean` | If true, the app gets a random route. |
| `timeout` | `int` | Seconds to wait for the app to become healthy. |
| `health-check-type` | `string` | `port`, `process`, `none`, or `http`. Default: `port` |
| `health-check-http-endpoint` | `string` | Endpoint targeted by the health check. Only valid if `health-check-type` is `http`. |
| `command` | `string` | The command that starts the app; passed to the container entrypoint if supplied. |
| `entrypoint` † | `string` | Overrides the app container's entrypoint. |
| `args` † | `string[]` | Overrides the arguments of the app container. |
| `ports` † | `object[]` | Ports to expose on the container. The first entry is the default port. |
| `metadata` | `object` | Additional tags for applications and their underlying resources. |

### Docker fields

| Field | Type | Description |
|---|---|---|
| `image` | `string` | The docker image to use. |

### Route fields

| Field | Type | Description |
|---|---|---|
| `route` | `string` | A route to the app including hostname, domain, and path. |
| `appPort` | `int` | (Optional) A custom port on the App the route sends traffic to. Must also be declared in `ports`. |

### Port fields

| Field | Type | Description |
|---|---|---|
| `port` | `int` | The port to expose on the App's container. |
| `protocol` | `string` | `tcp`, `http` or `http2`. Default: `tcp`. A hint used by the service mesh for better tracing and metrics. |

### Metadata fields

| Field | Type | Description |
|---|---|---|
| `labels` | `string -> string map` | Labels to add to the app and underlying application Pods. |
| `annotations` | `string -> string map` | Annotations to add to the app and underlying application Pods. |

### Health check types

| Type | Behavior |
|---|---|
| `port` (default) | Checks the port at `$PORT` is listened to; Kf uses a TCP probe (Kubernetes readiness and liveness probe). |
| `http` | Uses `health-check-http-endpoint`; Kf uses an HTTP probe (Kubernetes readiness and liveness probe). |
| `process` (or `none`) | Only checks the container process is alive; does NOT set a Kubernetes readiness or liveness probe. |

## Notes

- Kf's metadata overrides custom metadata for certain resources so that routing and logging keep working.
- Kf doesn't currently support TCP port-based routing. Use a Kubernetes LoadBalancer to expose a TCP port to the Internet. Ports are available on the cluster internal App address `<app-name>.<space>`.
- Known differences from Cloud Foundry manifests: Kf does not support deprecated CF manifest fields (all root-level fields other than `applications`, and routing fields); `docker.username` (v2 manifest field) is not supported; Kf does not auto-detect ports for Docker containers.
- Corrected from the official docs: the source's field table gives `routes` and `ports` the type `object`, while their descriptions say "A list of routes" and "A list of ports" and the manifest examples on this page write both as YAML lists (`- route: ...`, `- port: 8080`). The table uses `object[]` (a list of Route / Port objects).
- Source: https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/manifest (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [deploying-an-app.md](./deploying-an-app.md)
- [routes-and-domains.md](./routes-and-domains.md)
- [app-runtime.md](./app-runtime.md)
