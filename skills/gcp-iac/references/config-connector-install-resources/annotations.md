---
source: https://docs.cloud.google.com/config-connector/docs/reference/annotations
---

# Config Connector annotations

Annotations supported by Config Connector resources: generic annotations for all resources, resource-specific annotations, and annotations managed internally by Config Connector.

## Signature / Usage

Resource-specific annotation example: with `force-destroy` on a `StorageBucket`, Config Connector deletes all objects in the bucket first, then the bucket.

```yaml
metadata:
  annotations:
    cnrm.cloud.google.com/force-destroy: "true"
```

## Options / Props

The source groups generic annotations (all resources) by purpose.

### Resource lifecycle annotations

| Annotation | Description |
|---|---|
| `cnrm.cloud.google.com/deletion-policy: POLICY` | Can be `"none"` or `"abandon"`. When you delete a Config Connector resource, the associated Google Cloud resource is deleted by default; to keep it, specify `"abandon"`. Default value is `"none"`. |
| `cnrm.cloud.google.com/actuation-mode: MODE` | Can be `"Paused"` or `"Reconciling"`. `"Paused"` pauses actuation for an individual resource; `"Reconciling"` resumes it and overrides a namespace-level or cluster-level pause. Requires Config Connector 1.158.0 or later; pausing deletions requires 1.160.0 or later. Supported only for resources managed by direct controllers. If unset, the resource inherits `spec.actuationMode` from `ConfigConnectorContext` when set in namespaced mode, or falls back to `spec.actuationMode` in `ConfigConnector`. Default value is `"Reconciling"`. |

### Scope-defining annotations

When a resource supports `projectRef`, `folderRef` or `organizationRef` in `spec`, use those fields instead; a scope-defining `spec` field takes precedence over the annotation. The annotations can also be set on a Namespace as the default scope. They are immutable after you create the resource. A resource supports one of the following, depending on its type.

| Annotation | Description |
|---|---|
| `cnrm.cloud.google.com/project-id: PROJECT_ID` | The project in which to create a project-level resource. |
| `cnrm.cloud.google.com/folder-id: FOLDER_ID` | The folder in which to create a folder-level resource. |
| `cnrm.cloud.google.com/organization-id: ORGANIZATION_ID` | The organization in which to create an organization-level resource. |

### Reconciliation annotations

| Annotation | Description |
|---|---|
| `cnrm.cloud.google.com/state-into-spec: BEHAVIOR` | Can be `"absent"` or `"merge"`. Controls whether unspecified fields are populated into the resource `spec`. Immutable after you create the resource. In 1.123.1 and later the default is `"absent"` unless overridden by `spec.stateIntoSpec` in `ConfigConnector` or `ConfigConnectorContext`. Resources managed by direct controllers always use the `"absent"` behavior without the annotation being added. `"merge"` applies only to supported legacy CRDs added in 1.113.0 and earlier, and explicitly setting it triggers an admission webhook warning on all resources. |
| `cnrm.cloud.google.com/reconcile-interval-in-seconds: NUMBER` | Non-negative integer. Controls periodic reconciliation after a resource reaches `UpToDate`. |
| `cnrm.cloud.google.com/backoff-max-delay-in-seconds: NUMBER` | Non-negative integer. Maximum exponential backoff delay for reconciliation errors; `"0"` stops automatic retries. Requires 1.160.0 or later. Supported only for resources managed by direct controllers. |
| `cnrm.cloud.google.com/management-conflict-prevention-policy: POLICY` | Can be `"none"` or `"resource"`. Controls whether Config Connector prevents multiple resources from managing the same Google Cloud resource. Default value is `"none"`. |

### Controller configuration annotations

| Annotation | Description |
|---|---|
| `alpha.cnrm.cloud.google.com/reconciler: "direct"` | Forces a single resource instance to use the direct controller. `"direct"` is the only supported value and the resource kind must support the direct controller; other values are ignored and the `ConfigConnectorContext` override or static default controller applies. Use it only for testing on a single resource instance. For namespace-wide overrides, or to select the `tf`, `dcl` or an IAM controller, configure a `ConfigConnectorContext` override instead. |
| `cnrm.cloud.google.com/ignore-clusterless: BOOLEAN` | Can be `"true"` or `"false"`. Indicates resources to skip when running outside a server environment (for example, they are not exported as Terraform by kpt). Default value is `"false"`. |

### Resource-specific annotations

These make Config Connector take actions beyond creating or deleting resources. Check each resource's reference page for them. Others besides `force-destroy`:

| Resource | Annotation | Description |
|---|---|---|
| `BigQueryTable` | `cnrm.cloud.google.com/unmanaged` | Accepts `"spec.schema.fields.policyTags"`, `"spec.schema.fields.dataPolicies"`, or both as a comma-separated list without spaces, to leave those schema fields unmanaged during updates. |
| `BigtableAppProfile` | `cnrm.cloud.google.com/ignore-warnings` | Accepts `"true"` to suppress Bigtable app profile safety warnings during create, update and delete operations. |
| `SQLInstance` | `cnrm.cloud.google.com/sqlinstance-advanced-dr` | Accepts `"enabled"` to declaratively manage disaster recovery (DR) pairs and skip drift correction when a failover or switchover occurs outside Config Connector. |

### Annotations for internal usage (never set or edit)

Modifying them can break reconciliation or cause unexpected updates.

| Annotation | Description |
|---|---|
| `cnrm.cloud.google.com/mutable-but-unreadable-fields` | Added and managed by Config Connector for resources with mutable but unreadable fields (for example, a password field in a resource `spec`). |
| `cnrm.cloud.google.com/observed-secret-versions` | Added and managed by Config Connector for resources with sensitive fields. |
| `cnrm.cloud.google.com/supports-ssa` | Added and managed by Config Connector for resources with server-side apply enabled. |
| `cnrm.cloud.google.com/blueprint` | Added for resources used in KRM blueprints. |

## Notes

- Resource-specific annotations make Config Connector take actions beyond creating or deleting resources; check each resource's reference page for them. Cloud Storage does not let you delete a `StorageBucket` that contains objects, which is why `force-destroy` exists; it permanently deletes the bucket's objects, so try it on a disposable project first.
- Scope-defining annotations and fields are also covered in [organizing-resources-overview.md](./organizing-resources-overview.md).
- `ignore-warnings` hides safety warnings and `unmanaged` stops Config Connector from managing the listed schema fields; set them only on the resource that needs it.
- Controller selection and overrides: https://docs.cloud.google.com/config-connector/docs/concepts/controller-types. `state-into-spec` behavior: https://docs.cloud.google.com/config-connector/docs/concepts/ignore-unspecified-fields
- Source: https://docs.cloud.google.com/config-connector/docs/reference/annotations (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [managing-deleting-resources.md](./managing-deleting-resources.md)
- [organizing-resources-overview.md](./organizing-resources-overview.md)
- [resources-reference-overview.md](./resources-reference-overview.md)
