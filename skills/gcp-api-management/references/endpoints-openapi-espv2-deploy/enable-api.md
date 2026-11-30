---
source: https://docs.cloud.google.com/endpoints/docs/openapi/enable-api
---

# Enable an API in your Google Cloud project

When an API requires an API key and is associated with a Google Cloud project you cannot access, you have three options to obtain a key: ask a security admin to create an API key for you; ask a security admin to grant you access to the project so you can create a key in the project the API is associated with; or ask a security admin to grant you access to enable the API in your own Google Cloud project so you can create a key there (option 3). Billing must be enabled for your Google Cloud project.

## Signature / Usage

Option 3, with gcloud. Find your project ID:

```bash
gcloud projects list
```

Set the default project in which to enable the API:

```bash
gcloud config set project YOUR_PROJECT_ID
```

List the services you can enable (if the API is not listed, you have not been granted access to enable it):

```bash
gcloud services list --available
```

Enable the service:

```bash
gcloud services enable SERVICE_NAME
```

## Notes

- Source: https://docs.cloud.google.com/endpoints/docs/openapi/enable-api (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The source also shows the Console steps: APIs & services, **Library**, **Private APIs** (if the API is not listed, access has not been granted), select the API, **Enable**.
- Distance: `gcloud services` and the Service Usage REST / IAM pages are in `gcp-foundation`; API keys are managed in the project's Credentials page.

## Related

- [get-started-kubernetes-engine-espv2.md](./get-started-kubernetes-engine-espv2.md)
- [set-up-cloud-run-espv2.md](./set-up-cloud-run-espv2.md)
