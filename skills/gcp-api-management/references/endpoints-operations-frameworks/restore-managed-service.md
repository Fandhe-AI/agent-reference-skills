---
source: https://docs.cloud.google.com/endpoints/docs/openapi/restore-managed-service
---

# Restoring a deleted Endpoints managed service

If you deleted a managed service with `gcloud endpoints services delete`, Service Management doesn't delete it immediately: it disables the managed service for 30 days so you can restore it. After 30 days, Service Management permanently deletes the managed service.

## Signature / Usage

```bash
gcloud auth login
```

Restore the managed service and assign it to the Google Cloud project it was originally created in:

```bash
gcloud endpoints services undelete [SERVICE_NAME]
```

If the command fails with a permission error similar to:

```text
ERROR: (gcloud.endpoints.services.undelete) User [EMAIL] does not have permission to access service
```

## Options / Props

| Fix | Detail |
|---|---|
| Account | Run `gcloud auth login` and choose a user account that has permission to access the project that the managed service is in. |
| Role | Make sure you have been granted the Service Management Administrator IAM role (`roles/servicemanagement.admin`). |

## Notes

- While the managed service is in the disabled state, Service Management doesn't allow the creation of another managed service with the same name.
- `roles/servicemanagement.admin` is an administrator role over Service Management; grant it only to accounts that need it.
- Per gcloud 593.0.0 help, `undelete` is not effective for service configurations marked for deletion more than 30 days ago, and accepts `--async`.
- Distance line: IAM roles and the Service Management REST pages are covered by the `gcp-foundation` skill.
- Source: https://docs.cloud.google.com/endpoints/docs/openapi/restore-managed-service (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [deleting-an-api-and-instances.md](./deleting-an-api-and-instances.md)
