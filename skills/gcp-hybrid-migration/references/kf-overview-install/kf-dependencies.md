---
source: https://docs.cloud.google.com/migrate/kf/docs/2.11/concepts/kf-dependencies
---

# Kf dependencies and architecture

Kf (2.11 documentation) requires Kubernetes and several other OSS projects. Some dependencies are satisfied with Google-managed services; for example, GKE provides Kubernetes. Kf installs its own Kubernetes custom resources (the Kf API used by the `kf` CLI) and controllers that orchestrate the other components.

## Signature / Usage

### Dependencies

- GKE (release notes: https://docs.cloud.google.com/kubernetes-engine/docs/release-notes)
- Cloud Service Mesh
- Tekton Pipelines

On GKE, the install page also lists Config Connector as required starting with Kf v2.4.0 ([install.md](./install.md)); the Google Distributed Cloud install does not use it ([outside-gcp-install.md](./outside-gcp-install.md)).

### Get CRD details

Kf supports the `kubectl` subcommand `explain`, which lists the fields in Kf CRDs so you can create Kf objects by automation instead of by the CLI. It is designed to be used with Config Management to automate creation and management of resources such as Spaces across many clusters. This example examines the `space` kind in the `spaces` CRD:

```bash
kubectl explain space.spec
```

### List the Kf custom resources

```bash
kubectl api-resources --api-group=kf.dev
```

The output is:

```text
NAME                      SHORTNAMES   APIGROUP   NAMESPACED   KIND
apps                                   kf.dev     true         App
builds                                 kf.dev     true         Build
clusterservicebrokers                  kf.dev     false        ClusterServiceBroker
routes                                 kf.dev     true         Route
servicebrokers                         kf.dev     true         ServiceBroker
serviceinstancebindings                kf.dev     true         ServiceInstanceBinding
serviceinstances                       kf.dev     true         ServiceInstance
spaces                                 kf.dev     false        Space
```

### List resources with Kf or kubectl

```bash
kf apps
kubectl get apps -n space-name
```

```bash
kf builds
kubectl get builds -n space-name
```

```bash
kf routes
kubectl get routes -n space-name
```

```bash
kf bindings
kubectl get serviceinstancebindings -n space-name
```

```bash
kf services
kubectl get serviceinstances -n space-name
```

```bash
kf spaces
kubectl get spaces
```

```bash
kubectl get clusterservicebrokers
```

```bash
kubectl get servicebrokers -n space-name
```

## Options / Props

### Kf components

| Kind | Responsibility |
|------|----------------|
| App | A twelve-factor application deployed to Kubernetes (source, configuration, current state). Reconciles Kf Builds, Kf Routes, and Kubernetes Deployments, Services, ServiceAccounts and Secrets |
| Build | Combines source code and build configuration for Apps; provisions Tekton TaskRuns with the steps for a Buildpack V2, Buildpack V3 or Dockerfile build |
| ClusterServiceBroker | Holds the connection information to extend Kf with a service broker; fetches the broker catalog shown by `kf marketplace` |
| Route | High level structure with HTTP routing rules; reconciles Istio VirtualServices |
| ServiceBroker | Same role as ClusterServiceBroker, namespaced |
| ServiceInstanceBinding | Holds the parameters to create a binding on a service broker and the credentials the broker returns; calls the bind API on the broker |
| ServiceInstance | Holds the parameters to create a service on a service broker; calls the provision API on the broker |
| Space | Similar to Cloud Foundry organizations and spaces; creates the Kubernetes Namespace, creates Kubernetes NetworkPolicies to enforce network connection policies, and holds configuration and policy for Builds, Apps and Routes |

### Kf RBAC / permissions (components and service accounts)

These permissions are required and enabled by default in Kf; do not attempt to disable them.

| Component | Namespace | Service Account |
|-----------|-----------|-----------------|
| `controller` | kf | controller |
| `subresource-apiserver` | kf | controller |
| `webhook` | kf | controller |
| `appdevexperience-operator` | appdevexperience | appdevexperience-operator |

The `appdevexperience-operator` service account has the same set of permissions as `controller`; the operator deploys all Kf components, including custom resource definitions and controllers. "view" below means get, list, watch; "modify" means create, update, delete, patch.

| Permission | Reason |
|------------|--------|
| Can view all `secrets` | Kf reconcilers read secrets for functionalities such as space creation and service instance binding |
| Can modify `pods` | Building/pushing Apps and Tasks |
| Can modify `secrets` | Building/pushing Apps and Tasks and service instance binding |
| Can modify `configmaps` | Building/pushing Apps and Tasks |
| Can modify `endpoints` | Building/pushing Apps and route binding |
| Can modify `services` | Building/pushing Apps and route binding |
| Can modify `events` | The Kf controller creates and emits events for the resources it manages |
| Can modify `serviceaccounts` | App deployments |
| Can modify `endpoints/restricted` | App deployments |
| Can modify `deployments` | Pushing Apps |
| Can modify `mutatingwebhookconfiguration` | Needed by Cloud Service Mesh, a Kf dependency, for admission webhooks |
| Can modify `customresourcedefinitions customresourcedefinitions/status` | Kf manages resources through Custom Resources such as Apps, Spaces and Builds |
| Can modify `horizontalpodautoscalers` | Kf supports autoscaling based on Horizontal Pod Autoscalers |
| Can modify `namespace/finalizer` | Kf sets the owner reference of webhooks |

## Notes

- The source lists the full `apiGroups` RBAC rules of the `controller` and `appdevexperience-operator` service accounts as an indented block, including wildcard (`verbs: *`) rules on core resources such as `pods`, `secrets` and `configmaps`, on `apps` workloads, `events.cloud.google.com` and `keda.k8s.io`, and `escalate` / `bind` on RBAC resources. That block (which is not valid YAML as written, for example a stray `[` before `pullsubscriptions/status`) is not copied here; read the source for the exact rules. These are cluster-level, wide permissions: install Kf in a dedicated cluster and project.
- The source's `kubectl explain space.spec` output (kind `Space`, version `kf.dev/v1alpha1`, fields `buildConfig`, `networkConfig`, `runtimeConfig`) is omitted.
- Source inconsistency: the source's reason for "Can modify `services`" reads "Kf reconcilers need to modify pods for functionalities such as building/pushing Apps and route binding"; it names pods where the row is about services. The table above states the functionality only.
- Third-party library source code and licenses are in the `/third_party` directory of any Kf container image; `kf third-party-licenses` prints the licenses for the CLI version you downloaded.
- Distance line: GKE and Cloud Service Mesh are covered by `gcp-gke`.
- Source inconsistency: the source lists GKE, Cloud Service Mesh and Tekton Pipelines, while the install page (https://docs.cloud.google.com/migrate/kf/docs/2.11/install) says "Config Connector is required starting with Kf v2.4.0." on GKE. The text states both.
- Source: https://docs.cloud.google.com/migrate/kf/docs/2.11/concepts/kf-dependencies (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [security-overview.md](./security-overview.md)
- [role-based-access-control.md](./role-based-access-control.md)
- [install.md](./install.md)
