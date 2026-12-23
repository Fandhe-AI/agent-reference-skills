---
source: https://docs.cloud.google.com/config-connector/docs/concepts/managing-fields-externally
---

# Manage fields externally

Fields left unspecified in a Config Connector spec take values from the Google Cloud API unless they are not readable. Such fields are "externally managed" because Kubernetes is not the source of truth. This page explains the behavior with and without server-side apply, list fields, and the `state-into-spec` annotation.

## Signature / Usage

### Without server-side apply

This applies when server-side apply is not enabled and the resource uses the `Merge` populating behavior. Applied configuration, without a value for `field2`:

```yaml
spec:
    field1: "value-1"
```

Object in the api-server after the first reconciliation, when `field2` is `"api-value-1"` in the Google Cloud API:

```yaml
# object in the api-server
spec:
    field1: "value-1"
    field2: "api-value-1"  # populated by first reconciliation
```

If `field2` is later changed to `"api-value-2"` directly in Google Cloud, Config Connector reverts the Google Cloud resource to `"api-value-1"`:

```yaml
# object in the api-server
spec:
    field1: "value-1"
    # still the originally populated value; overrides the external value
    field2: "api-value-1"
```

### Let list fields be managed externally

```yaml
metadata:
  annotations:
    cnrm.cloud.google.com/state-into-spec: absent
```

## Options / Props

| Setting | Behavior |
|---------|----------|
| Server-side apply enabled | Values of externally managed fields in the object are updated continuously to match the Google Cloud resource. A field present in the applied spec is not externally managed; if the field is removed it becomes externally managed. Does not hold for list fields. |
| Server-side apply not enabled, `Merge` populating behavior | Unspecified fields are populated from the Google Cloud API on first reconciliation and Config Connector enforces those initial values. |
| List fields, `Merge` populating behavior | Cannot be managed externally by default; Config Connector reads the list at apply time, treats it as desired state and reverts outside changes. |
| `cnrm.cloud.google.com/state-into-spec: absent` | Config Connector ignores list fields not specified in your configuration, leaving them externally managed. Not supported for all resources; check the resource reference page. |

## Notes

- For CRDs added in version 1.114.0 and later, externally managed fields are not populated by default.
- In version 1.123.1 and later, `state-into-spec` is set to `absent` by default for newly created resources.
- Caveat: fields that are both managed by Config Connector and automatically updated by external services (autoscaling or auto-updating fields) can trigger endless updates or reconciliation errors. This can occur when the resource uses `state-into-spec: merge` without server-side apply.
- Example: with `merge`, a `SQLInstance` gets its initial `spec.maintenanceVersion` populated into the spec. After Cloud SQL's automatic maintenance update, Config Connector tries to revert to the older value; Cloud SQL rejects the downgrade and reconciliation fails repeatedly with `UpdateFailed`.
- To let external services manage such fields: omit the field from the YAML you apply, and either set `state-into-spec: absent` (or migrate the existing resource from `Merge` to `Absent`: https://docs.cloud.google.com/config-connector/docs/concepts/ignore-unspecified-fields#migrate-from-merge-to-absent) or enable server-side apply for the resource.
- The annotations reference says `state-into-spec` is immutable after you create the resource ([annotations.md](../config-connector-install-resources/annotations.md)), so an existing resource goes through the migration (abandon and re-acquire).
- Source: https://docs.cloud.google.com/config-connector/docs/concepts/managing-fields-externally (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [reconciliation.md](./reconciliation.md)
- [managing-conflicts.md](./managing-conflicts.md)
- [troubleshooting.md](./troubleshooting.md)
