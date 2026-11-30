---
source: https://docs.cloud.google.com/apigee/docs/api-platform/deploy/ui-deploy-new
---

# Deploying an API Proxy

Applies to Apigee and Apigee hybrid (Apigee Edge is documented separately). An API proxy cannot be invoked until it is deployed. Deploy a revision with the UI, the Apigee API or `gcloud apigee`. Deploying a new revision without changing its base path to an environment where the proxy is already deployed undeploys the previous revision and deploys the new one in its place.

## Signature / Usage

### Create a deployment change report before deploying

Deploying a proxy in more than one environment in the same environment group may lead to undefined behavior. Generate a report with `generateDeployChangeReport`:

```bash
curl "https://apigee.googleapis.com/v1/organizations/$ORG/environments/$ENV/apis/$API/revisions/$REV/deployments:generateDeployChangeReport" \
-X POST \
-H "Authorization: Bearer $TOKEN"
```

### Deploy a revision (Apigee API)

```bash
curl "https://apigee.googleapis.com/v1/organizations/$ORG/environments/$ENV/apis/$API/revisions/$REV/deployments" \
  -X POST \
  -H "Authorization: Bearer $TOKEN"
```

```json
{
  "environment": "test",
  "apiProxy": "helloworld",
  "revision": "1",
  "deployStartTime": "1559149080457"
}
```

### List deployments (Apigee API)

```bash
curl "https://apigee.googleapis.com/v1/organizations/$ORG/deployments" \
  -X GET \
  -H "Authorization: Bearer $TOKEN"
```

### Deploy a revision (gcloud)

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud apigee apis deploy "${REV}" --api="${API}" --environment="${ENV}"
```

```text
Using Apigee organization 'my-org'
apiProxy: helloworld
deployStartTime: '1598032332802'
environment: test
revision: '1'
```

### List deployments (gcloud)

```bash
gcloud apigee deployments list
```

```text
Using Apigee organization `my-org`
 - apiProxy: helloworld
   deployStartTime: 1598032332802
   environment: test
   revision: 1
 - apiProxy: weather
   deployStartTime: 1558620435217
   environment: test
   revision: 1
 - apiProxy: testproxy
   deployStartTime: 1558635113086
   environment: test
   revision: 2
```

## Options / Props

### Deploy dialog (UI)

| Field | Description |
|-------|-------------|
| Revision | The revision number of the proxy to deploy. |
| Environment | The environment where the proxy is deployed. |
| Service account (optional) | A service account for the proxy. |

### Deploy request parameters (checked against the `apigee` v1 Discovery document)

| Parameter | Type | Description |
|-----------|------|-------------|
| `override` | boolean (query) | `true` replaces other deployed revisions of the proxy in the environment; by default `false` and the deployment is rejected if other revisions are deployed. |
| `serviceAccount` | string (query) | Google Cloud IAM service account identity of the deployed proxy, format `{ACCOUNT_ID}@{PROJECT}.iam.gserviceaccount.com`. |

### Troubleshooting

| Scenario | Resolution from the source |
|----------|---------------------------|
| Environment group name breaks naming restrictions | The proxy will not deploy even if the group could be created; see Creating environment groups for the naming guidelines. |
| Environment created with a previously used (deleted) environment name | The proxy will not deploy. Detach the environment (for example `prod-1`) from the environment group with the instances attachments delete API, delete it with the environments delete API, create a new environment (for example `prod-2`) and attach it with the attachments create API. |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- If an existing revision is deployed, set the `override` query parameter (API) or `--override` flag (gcloud) to `true` so Apigee deploys the new revision fully before undeploying the existing one (zero-downtime deployment). The `--override` flag exists on the GA `gcloud apigee apis deploy` in gcloud 593.0.0.
- Apigee restricts the number of deployment requests processed per second; many simultaneous requests may fail with timeout errors.
- A deployment list does not include deployment status; see ui-deploy-overview.md.
- You cannot make incremental changes to a revision and redeploy it; save a new revision first.
- In environments enabled for archive deployments, see manage-archive-deployments.md.
- The source also shows the Console steps, the list-deployments response for the API, and links to deployment and policy troubleshooting playbooks.
- Deleting the environment in the troubleshooting steps is destructive; try it in a disposable project first.
- Distance: environment group and instance attachment administration belongs to `gcp-apigee-ops`.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/deploy/ui-deploy-new (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [ui-deploy-overview.md](./ui-deploy-overview.md)
- [ui-undeploy.md](./ui-undeploy.md)
- [ui-edit-proxy.md](./ui-edit-proxy.md)
- [manage-archive-deployments.md](./manage-archive-deployments.md)
