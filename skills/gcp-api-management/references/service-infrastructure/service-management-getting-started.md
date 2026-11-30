---
source: https://docs.cloud.google.com/service-infrastructure/docs/service-management/getting-started
---

# Getting started with the Service Management API

How to set up a development environment for the Service Management API. The recommendation for most operational use cases is the `gcloud` command line interface; programs should use the provided client libraries; to experiment, define a `gcurl` alias and call the REST API with `curl`.

## Signature / Usage

### Test with curl

Define a shell alias for calling Google REST APIs:

Adapted (not in the official docs): removed the `$ ` shell prompt from the command lines so the block can be pasted into a shell as is.

```bash
alias gcurl='curl -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json"'
```

List publicly accessible services; a list of services means the setup is successful:

Adapted (not in the official docs): removed the `$ ` shell prompt from the command lines so the block can be pasted into a shell as is.

```bash
gcurl https://servicemanagement.googleapis.com/v1/services
```

## Options / Props

### Next steps for a managed service that does not use Cloud Endpoints

| Step | Page |
|---|---|
| 1. Create the top-level managed service resource | Creating and deleting services (`manage-services.md`) |
| 2. Submit service configurations describing the features the service uses | Managing service configurations (`manage-config.md`) |
| 3. Roll out the service configurations | Rolling out service configurations (`rollout.md`) |

## Notes

- If you create a service with Cloud Endpoints, follow the relevant Endpoints quickstart to set up the Service Management API for Cloud Endpoints.
- A service configuration does not take effect after submitting; you must roll it out (step 3).
- The `Setup using gcloud` and `Initial setup` sections of the source are include fragments with no content in the twin.
- Boundary: the Service Usage API and gcloud `services` commands (enabling the Service Management API in a project) and the generated REST / IAM pages are covered by `gcp-foundation`.
- Source: https://docs.cloud.google.com/service-infrastructure/docs/service-management/getting-started (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source writes the shell commands with a leading `$ ` prompt; the prompt is removed so each block can be copied and run as is (no output lines are mixed into these blocks).

## Related

- [manage-services.md](./manage-services.md)
- [manage-config.md](./manage-config.md)
- [rollout.md](./rollout.md)
- [service-management-access-control.md](./service-management-access-control.md)
