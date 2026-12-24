---
source: https://docs.cloud.google.com/assured-workloads/docs/manage-cloud-controls
---

# Manage cloud controls in Assured Workloads and Audit Manager

Applies only to Assured Workloads frameworks. Frameworks include built-in cloud controls that you can add to custom frameworks; you can also create and manage custom cloud controls (CEL detection logic over Cloud Asset Inventory resources) and update built-in controls to newer releases.

## Signature / Usage

The source documents these tasks in the Google Cloud console (**Frameworks** page > **Cloud controls** tab): view, create (with Gemini or manually), edit, update to a newer release, and delete. The detection logic is a CEL expression that must resolve to `false` to trigger a finding.

### Example detection expression

Example detection logic for resource type `cloudkms.googleapis.com/CryptoKey` (check the Cloud KMS key rotation period):

Adapted (not in the official docs): `rotationPeriod` is converted with `duration(...)` before the comparison.

```text
has(resource.data.rotationPeriod) && duration(resource.data.rotationPeriod) < duration('60h')
```

## Options / Props

### Required IAM roles (on the organization)

| Role | ID | When needed |
|------|----|-------------|
| Assured Workloads Viewer | `roles/assuredworkloads.viewer` | View available cloud controls |
| Assured Workloads Administrator | `roles/assuredworkloads.admin` | Create or modify custom cloud controls |

### Custom cloud control fields (manual creation)

| Field | Detail |
|-------|--------|
| Cloud control ID | Unique identifier |
| Name, description | Help users understand the purpose |
| Location | Selected when the control is created |
| Categories | Optional; cannot be changed after creation |
| Resource type | One resource type per custom control; the only supported data type is Cloud Asset Inventory resources; all resource types are supported |
| Detection logic | CEL expression; invalid rules show an error |
| Findings severity | Select an appropriate severity |
| Remediation instructions | For incident responders and administrators |

## Notes

- The Preview label, and the Security Command Center Premium and Enterprise tier marker on the delete task, that this page carried on 2026-11-18 are gone from the source on 2026-12-24.
- A custom cloud control applies to only one resource type, and custom cloud controls don't support parameters.
- Editing or deleting requires that the control is not included in a framework. Editable: name, description, rules, remediation steps, severity (not category). Only custom controls you created can be deleted; built-in controls cannot be.
- Deleting a custom cloud control is confirmed by typing `DELETE`; try it on a disposable control first.
- Built-in controls are updated by Google; the release notes announce changes to the control name, finding category, detective or preventive logic, or underlying rule logic. After a notification, update the deployed frameworks in place to apply the new control.
- The source shows Console steps only; no gcloud, REST, or Terraform examples.
- Snippet taken from https://docs.cloud.google.com/assured-workloads/docs/write-rules-cloud-controls
- Corrected from the official docs: the key-rotation example compares `resource.data.rotationPeriod` with `duration('60h')` directly. In the Cloud Asset Inventory resource data the field is a JSON duration string such as `"86400s"`, so it is wrapped in `duration(...)`; the CEL spec defines both `duration(string)` and the identity `duration(google.protobuf.Duration)`, so the wrapped form works in either case (https://github.com/google/cel-spec/blob/master/doc/langdef.md).
- Source: https://docs.cloud.google.com/assured-workloads/docs/manage-cloud-controls (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [write-rules-cloud-controls.md](./write-rules-cloud-controls.md)
- [manage-frameworks.md](./manage-frameworks.md)
- [monitor-frameworks.md](./monitor-frameworks.md)
