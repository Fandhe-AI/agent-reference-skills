---
source: https://docs.cloud.google.com/endpoints/docs/openapi/get-service-name-config-id
---

# Service name, configuration IDs and deployment history

How to find the service name and configuration IDs of an Endpoints service, and how to view and compare the deployment history of service configurations.

## Signature / Usage

### Find the service name and configuration IDs with gcloud

```bash
gcloud projects list
```

```bash
gcloud config set project YOUR_PROJECT_ID
```

```bash
gcloud endpoints services list
```

```bash
gcloud endpoints configs list --service=YOUR_SERVICE_NAME
```

## Options / Props

### Configuration ID format

| Item | Detail |
|---|---|
| Format | Date stamp followed by a revision number, for example `2017-02-13r0` |
| Same-day redeploy | Service Management increments the revision number |
| Redeploy on another day | New date stamp; revision number reset to 0 |
| Retention | Service Management stores only the latest 100 service configurations |

## Notes

- Service Management assigns the configuration ID on `gcloud endpoints services deploy`; the first deployment creates the managed service named after the `host` field of the OpenAPI document.
- In the Google Cloud console: **Endpoints** > **Services**, select the API, **Deployment history** tab. The service name is shown between the API name and the tabs; the **Service configuration deployments** list shows the configuration ID, date and the email address of the principal who deployed it (latest 100, most recent at the top).
- Compare configurations: on the **Deployment history** tab select a deployment to display the deployed service configuration file, then click **Compare with previous deployment** to see the difference; helpful when troubleshooting a particular deployment. The source also shows these Console steps.
- Source: https://docs.cloud.google.com/endpoints/docs/openapi/get-service-name-config-id (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/endpoints/docs/openapi/config-file-compare (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [deploy-endpoints-config.md](./deploy-endpoints-config.md)
- [architecture-overview.md](./architecture-overview.md)
- [troubleshoot-config-deployment.md](./troubleshoot-config-deployment.md)
