---
source: https://docs.cloud.google.com/apigee/docs/hybrid/kubernetes-resources
---

# Kubernetes resources and custom resources used by Apigee hybrid

Applies to Apigee hybrid (this page is not version-specific; it links to v1.15, v1.16 and v1.17 documentation for version-dependent details). It lists the Kubernetes resources and custom resources used by Apigee installations. Users installing Apigee should have role-based access control (RBAC) for these resources, in most cases `Create`, `Delete`, `Update` and `Patch`.

## Signature / Usage

Apigee custom resources can be inspected with `kubectl`; for example the `ApigeeIssues` custom resources created by automated issue surfacing:

```bash
kubectl -n APIGEE_NAMESPACE get apigeeissues
```

## Options / Props

### Third party resources: Cert Manager

| CRD |
|-----|
| `ClusterIssuer` |
| `Issuer` |
| `Certificate` |

### Kubernetes

| Resource |
|----------|
| `StorageClass` (optional, if the default StorageClass is not used) |
| `PriorityClass` (required for `apigeectl` only) |
| `Namespace` |
| `ServiceAccount` |
| `ClusterRole` |
| `ClusterRoleBinding` |
| `Role` |
| `RoleBinding` |
| `CustomResourceDefinition` |
| `MutatingWebhookConfiguration` |
| `ValidatingWebhookConfiguration` |
| `Secret` |
| `ConfigMap` |
| `Deployment` |
| `Job` |
| `CronJob` |

### OpenShift

| Resource |
|----------|
| `SecurityContextConstraints` |

### Apigee custom resources

| CRD | Definition |
|-----|------------|
| `ApigeeDatastore` | Manages the Cassandra StatefulSet and ensures the hybrid setup has a reliable Cassandra database for all its configurations, keys and tokens. Not associated with any organization or environment. |
| `ApigeeDeployment` | Used to configure and manage the Apigee runtime components (like Message Processor, Router) deployed within a Kubernetes cluster; a blueprint of which components to deploy, their configurations and desired state. |
| `ApigeeOrganization` | Represents an Apigee organization within the hybrid runtime plane (org-wide scope; can support multiple environments). Starting in versions 1.15.10, 1.16.13 and 1.17.3, the `redisRef` field is deprecated; use the `valkeyRef` field instead, which names an `ApigeeValkey` resource. The runtime uses `valkeyRef` only when the Apigee operator runs with `ao.args.valkeyBackend` set to `true` and the named `ApigeeValkey` resource has the state `running`; otherwise it uses `redisRef`. |
| `ApigeeEnvironment` | Represents an Apigee environment within a Kubernetes cluster; supports one environment, so one is created for each environment. |
| `ApigeeRedis` | Provisions and manages a Redis instance for Apigee components. Stores cluster-level rate limit counts used for distributed rate limiting; applies only if the SpikeArrest policy has the option `UseEffectiveCount` enabled. |
| `ApigeeValkey` | Provisions and manages a Valkey instance for Apigee components; replaces `ApigeeRedis` and supports the same configuration. The `apigee-valkey` Helm chart creates the `ApigeeValkey` resource from the `valkey` configuration properties. Added in Apigee hybrid versions 1.15.10, 1.16.13 and 1.17.3. In version 1.17 it serves API versions `v1alpha1` and `v1beta1` (same as `ApigeeRedis`); in versions 1.15 and 1.16 it serves `v1alpha1`. |
| `ApigeeRoute` | Defines routing configurations for external traffic to reach Apigee services in the cluster (ingress rules, load balancing and other routing policies). |
| `ApigeeRouteConfig` | Configures routing rules for external traffic to Apigee services (hostnames, paths and backend services). |
| `ApigeeTelemetry` | Configures the collection and export of telemetry data (logs, metrics, traces) from the Apigee runtime plane components, with destinations such as Google Cloud Operations or other compatible systems. |
| `ApigeeIssues` | Tracks and manages known issues within the Apigee deployment. |
| `CassandraDataReplication` | Manages data replication between different Cassandra clusters in a multi-region Apigee hybrid deployment. |

## Notes

- Snippet taken from https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/automated-issue-surfacing
- Deprecated: `apigeectl` is deprecated as of April 17, 2024, with a shutdown date of April 17, 2025 (https://docs.cloud.google.com/apigee/docs/deprecations, retrieved 2026-11-30). The `PriorityClass` requirement applies only to `apigeectl`.
- Valkey upgrade guidance is in the "valkey-patch-sequence" sections of the hybrid upgrade guides for 1.15, 1.16 and 1.17.
- StorageClass configuration: https://docs.cloud.google.com/apigee/docs/hybrid/latest/cassandra-config. UseEffectiveCount: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/spike-arrest-policy#useeffectivecount. `ao.args.valkeyBackend` is documented per version in the configuration property reference (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/config-prop-ref#ao-args-valkeybackend).
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/kubernetes-resources (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [automated-issue-surfacing.md](./automated-issue-surfacing.md)
- [guardrails.md](./guardrails.md)
