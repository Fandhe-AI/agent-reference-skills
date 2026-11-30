---
source: https://docs.cloud.google.com/apigee/docs/api-platform/security/google-auth/overview
---

# Google authentication for API proxies

Applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). Apigee can generate Google OAuth access tokens or OpenID Connect ID tokens for calls from an API proxy to Google services (Cloud Logging, Secret Manager) and to custom services on Cloud Functions or Cloud Run. Configure the `<Authentication>` element in an AssignMessage, ServiceCallout or ExternalCallout policy, or in a TargetEndpoint. For Apigee hybrid this feature is supported only for Apigee hybrid v1.6.x and later.

Data residency: send the Apigee API requests on this page to `https://REGIONAL_ENDPOINT/v1/...` instead of `https://apigee.googleapis.com/v1/...`, where `REGIONAL_ENDPOINT` is `CONTROL_PLANE_LOCATION-apigee.googleapis.com` (data residency at rest only) or `apigee.CONTROL_PLANE_LOCATION.rep.googleapis.com` (advanced data residency); see drz-concepts.md in the `apigee-provisioning` category.

## Signature / Usage

Run the `helm` commands on this page from your Helm charts directory (`APIGEE_HELM_CHARTS_HOME`, set when you downloaded the charts; see install-download-charts.md in the `apigee-hybrid-install-config` category), because the chart paths such as `apigee-env/` are relative to it.

### Deploy on Apigee

Create a proxy service account in the same Google Cloud project as the Apigee organization. Let the deployer act as it (this step may be optional if the deployer already has sufficient permission, for example the Owner role on the project):

```bash
gcloud iam service-accounts add-iam-policy-binding \
        SA_NAME@PROJECT_ID.iam.gserviceaccount.com \
        --member="MEMBER" \
        --role="roles/iam.serviceAccountUser"
```

Let the Apigee service account impersonate the proxy service account:

```bash
gcloud iam service-accounts add-iam-policy-binding SERVICE_ACCOUNT_EMAIL \
        --member="serviceAccount:service-PROJECT_NUMBER@gcp-sa-apigee.iam.gserviceaccount.com" \
        --role="roles/iam.serviceAccountTokenCreator"
```

Deploy with the service account as a query parameter:

```bash
curl -H "Authorization: Bearer $TOKEN" \
"https://apigee.googleapis.com/v1/organizations/ORG_NAME/environments/ENV_NAME/apis/apiproxy/revisions/2/deployments?serviceAccount=SA_NAME@PROJECT_ID.iam.gserviceaccount.com" \
-H "Content-Type: application/json" -X POST
```

`TOKEN` is an OAuth token obtained in exchange for your Google credentials; `ORG_NAME` is the organization name; `ENV_NAME` the environment; `SA_NAME` and `PROJECT_ID` identify the service account (the project ID is the same as the organization name).

### Deploy on Apigee hybrid

Steps 1-3 are one-time setup. Create a **runtime** service account and key (skip if an `apigee-runtime` service account already exists from installation; it can be in any project where you have permission). Point each environment that needs Google authentication to the key in `overrides.yaml`:

```yaml
envs:
  - name: "ENVIRONMENT_NAME"
    serviceAccountPaths:
      runtime: "KEY_FILE_PATH"
```

Apply the overrides with Helm:

Adapted (not in the official docs): The Helm release name of the `apigee-env` chart is written `ENV_RELEASE_NAME`, separate from the environment name passed to `--set env`, as on the Helm chart installation page.

```bash
helm upgrade ENV_RELEASE_NAME apigee-env/ \
  --namespace APIGEE_NAMESPACE \
  --set env=ENV_NAME \
  --atomic \
  -f overrides.yaml
```

Create a second **proxy** service account in the project of the Apigee organization, then let the runtime service account impersonate it:

```bash
gcloud iam service-accounts add-iam-policy-binding \
PROXY_SA_NAME@PROJECT_ID.iam.gserviceaccount.com \
--member=serviceAccount:RUNTIME_SA_NAME@PROJECT_ID.iam.gserviceaccount.com \
--role=roles/iam.serviceAccountTokenCreator
```

Give the deployer `iam.serviceAccounts.actAs` on the proxy service account (same `roles/iam.serviceAccountUser` binding as above), then deploy with the same `curl` request, passing `serviceAccount=PROXY_SA_NAME@PROJECT_ID.iam.gserviceaccount.com`.

## Options / Props

### Where `<Authentication>` is supported

| Used in | GoogleAccessToken | GoogleIDToken |
|---|---|---|
| AssignMessage policy | Supported | Supported |
| ServiceCallout policy | Supported | Supported |
| ExternalCallout policy | Not supported | Supported |
| TargetEndpoint | Supported | Supported |

### Service accounts

| Service account | Required for | Description |
|---|---|---|
| Proxy | Apigee and Apigee hybrid | Holds the permissions the proxy needs to call the target Google services. Must be in the same project as the Apigee organization. The deployer must have or be granted `iam.serviceAccounts.actAs` on it. Its name is given when you deploy the proxy. |
| Runtime | Apigee hybrid only | Lets the Apigee runtime generate tokens by impersonating the proxy service account; needs `roles/iam.serviceAccountTokenCreator` on the proxy service account. |

## Notes

- Adapted from the official docs: the source shows only `apigee.googleapis.com`; organizations created with data residency use the regional endpoints given in https://docs.cloud.google.com/apigee/docs/api-platform/get-started/drz-concepts (retrieved 2026-11-30).
- Adapted from the official docs: the `apigee-env` release is written `ENV_RELEASE_NAME` instead of `ENV_NAME`. `ENV_RELEASE_NAME` is the Helm release name you installed the environment chart with; the Helm chart installation page says it is usually the same as `ENV_NAME`, but it must differ from the environment group's release name when an environment and an environment group share a name (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-helm-charts, retrieved 2026-11-30). `--set env=` still takes the environment name.
- The ExternalCallout policy cannot call Google APIs, so Google access tokens are not supported there; OpenID Connect tokens are, for example to reach a service on Cloud Run.
- Caution from the source: avoid non-SSL dynamic targets (for example overriding the `target.url` flow variable to a non-SSL endpoint). The token is still generated and is then exposed in plain text.
- Caution from the source: users granted the Service Account User role on a service account can use it to indirectly access all resources it can access; configure the service account for least privilege.
- Shared flow deployments also support the `Authentication` tag in the supported policies and TargetEndpoint configuration.
- Apigee hybrid: the runtime service account key file is referenced by path in `overrides.yaml`; the source does not describe how to protect it on this page (see `create-service-account` and the hybrid install pages in this skill).
- The source also shows the Console deployment dialog and a second hybrid example `overrides.yaml` with concrete values; omitted here.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/security/google-auth/overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Service accounts and impersonation in general are owned by `gcp-foundation`; the policy and TargetEndpoint element references are in `gcp-apigee`.

## Related

- [iam-overview.md](./iam-overview.md)
- [tls-vars.md](./tls-vars.md)
