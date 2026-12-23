---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/fpnv
---

# Firebase Phone Number Verification IAM roles and permissions

## Signature / Usage

Predefined roles of `fpnv` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `fpnv.*` namespace).

### Roles

#### Firebase Phone Number Verification Admin (`roles/fpnv.admin`)

- Launch stage: Beta
- Full access to FPNV resources.
- Permissions (3): `fpnv.phoneNumberTokens.fetchDigitalCredentialPayload`, `fpnv.phoneNumberTokens.generateTestNumberToken`, `fpnv.phoneNumberTokens.mintPhoneNumberToken`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/fpnv.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `fpnv.phoneNumberTokens.fetchDigitalCredentialPayload` | `roles/admin`, `roles/owner`, `roles/fpnv.admin` |
| `fpnv.phoneNumberTokens.generateTestNumberToken` | `roles/admin`, `roles/owner`, `roles/fpnv.admin` |
| `fpnv.phoneNumberTokens.mintPhoneNumberToken` | `roles/admin`, `roles/owner`, `roles/fpnv.admin` |

## Notes

- Roles and permissions of the `fpnv` service from the IAM roles and permissions reference (retrieved 2026-12-23); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Firebase Phone Number Verification is a Firebase product. The other Firebase products are out of scope of the `gcp-foundation` skill; this IAM role page is included as an exception.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/fpnv (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
