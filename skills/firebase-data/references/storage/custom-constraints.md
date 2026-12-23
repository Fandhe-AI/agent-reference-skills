---
source: https://firebase.google.com/docs/storage/custom-constraints
---

# Custom organization policies

Restrict how default buckets are created with custom constraints of the Google Cloud Organization Policy Service.

## Signature / Usage

Save the constraint as `constraint-restrict-storage-class.yaml`:

```yaml
name: organizations/ORGANIZATION_ID/customConstraints/custom.restrictStorageClass
resourceTypes:
-   firebasestorage.googleapis.com/DefaultBucket
methodTypes:
-   CREATE
condition: "resource.storageClass == 'STANDARD'"
actionType: DENY
displayName: Restrict Standard Storage Class
description: Deny creating buckets with STANDARD storage class.
```

```bash
gcloud org-policies set-custom-constraint ~/constraint-restrict-storage-class.yaml
```

```bash
gcloud org-policies list-custom-constraints --organization=ORGANIZATION_ID
```

Save the policy that enforces it. `dryRunSpec` only reports violations:

```yaml
name: projects/PROJECT_ID/policies/custom.restrictStorageClass
spec:
  rules:
  -   enforce: true
dryRunSpec:
  rules:
  -   enforce: true
```

Test with the dry run first, then enforce the policy:

```bash
gcloud org-policies set-policy POLICY_PATH --update-mask=dryRunSpec
```

```bash
gcloud org-policies set-policy POLICY_PATH --update-mask=spec
```

```bash
gcloud org-policies list --project=PROJECT_ID
```

## Options / Props

| Field | Value |
| --- | --- |
| Resource | `firebasestorage.googleapis.com/DefaultBucket` |
| Supported fields | `resource.location`, `resource.storageClass` |
| `methodTypes` | `CREATE` only |
| `condition` | CEL expression, at most 1,000 characters |
| `actionType` | `DENY` blocks when the condition is true; `ALLOW` permits only when it is true |
| Constraint ID | `custom.` plus up to 70 letters or numbers |

| Goal | Condition with `DENY` |
| --- | --- |
| No `STANDARD` storage class | `resource.storageClass == 'STANDARD'` |
| Only one location | `resource.location != 'US-EAST1'` |

## Notes

- The project must belong to a Google Cloud organization, and you need `roles/orgpolicy.policyAdmin` on it. The Firebase CLI cannot manage these policies.
- `set-policy` overwrites the parts of an existing policy that `--update-mask` names. Read the current policy first with `gcloud org-policies describe`, and keep the rules you need in the file.
- **The first dry run can enforce the policy.** If the policy does not exist yet, `gcloud` ignores `--update-mask` and creates the policy from the whole file, including `spec`. This comes from reading the code of the command, not from a test. Leave `spec` out of the file until the dry run is done.
- A policy takes about two minutes to apply. Child resources inherit it, and existing buckets are not checked.
- A request without a storage class counts as `STANDARD`, so the constraint above blocks it as well. Violations fail with `FAILED_PRECONDITION`.
- Constraints on Google Cloud Storage buckets also apply. Constraints cannot restrict ACLs or IAM policies.
- Do not put personal or sensitive data in names and descriptions; they appear in error messages.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/org-policies/set-policy (`--update-mask`, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/storage/custom-constraints (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Cloud Storage overview](./overview.md)
- [Google Cloud integration](./gcp-integration.md)
