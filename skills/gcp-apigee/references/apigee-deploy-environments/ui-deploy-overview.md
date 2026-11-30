---
source: https://docs.cloud.google.com/apigee/docs/api-platform/deploy/ui-deploy-overview
---

# Deploying API Proxies: Overview

Applies to Apigee and Apigee hybrid (Apigee Edge is documented separately). A changed API proxy is saved as a new revision and deployed to the cluster. A revision is read-only once deployed, deployments are zero-downtime, and status and deployment-unit usage can be viewed in the UI, the API and gcloud.

## Signature / Usage

### View deployment status (Apigee API)

```bash
curl "https://apigee.googleapis.com/v1/organizations/$ORG/environments/$ENV/apis/$API/revisions/$REV/deployments" \
  -X GET \
  -H "Authorization: Bearer $TOKEN"
```

Example response for revision `1` of `helloworld` deployed in `test`:

```json
{
  "environment": "test",
  "apiProxy": "helloworld",
  "revision": "1",
  "deployStartTime": "1559149080457",
  "pods": [
    {
      "podName": "apigee-runtime-myorg-test-f8bdf9d-2s72w",
      "deploymentStatus": "deployed",
      "statusCodeDetails": "Deployment Success",
      "podStatus": "active",
      "podStatusTime": "1595357668001"
    }
  ],
  "state": "READY"
}
```

### View deployment status (gcloud)

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud alpha apigee deployments describe --api="${API}" --environment="${ENV}"
```

```text
Using Apigee organization `my-org`
Using deployed revision `1`
apiProxy: helloworld
deployStartTime: '1598032332802'
environment: test
pods:
- deploymentStatus: deployed
  podName: apigee-runtime-myorg-test-f8bdf9d-2s72w
  podStatus: active
  podStatusTime: '1598302128087'
  statusCodeDetails: Deployment Success
revision: '1'
state: READY
```

## Options / Props

### Revision limitations

| Limitation | Detail |
|------------|--------|
| Changes | Any change to an API proxy must be deployed as a new revision. |
| Read-only | A deployed revision cannot be changed; create a new revision and deploy it. |
| Bundle | MPs deploy a proxy bundle only in its entirety, even if only a fragment or policy changed. |
| Standard to Extensible | Changing a proxy from Standard to Extensible may incur a cost (Pay-as-you-go entitlements or your Subscription plan) and needs additional deployment time; during the window the call flow is not disrupted but you cannot deploy, undeploy or delete the proxy, and current or new revisions cannot be deleted. Changes and new revision creation are allowed. |

### Zero-downtime deployment order

| Step | Event |
|------|-------|
| 1 | Revision 1 of `/hello` is deployed and handling traffic. |
| 2 | Revision 2 of `/hello` is deployed. |
| 3 | Revision 2 is deployed to the Message Processors in the runtime plane. |
| 4 | Revision 1 is undeployed. |

### UI status icons

| Icon | Meaning |
|------|---------|
| Gray dot | The API proxy has not been deployed to the selected environment. |
| Green dot | No errors or warnings for that proxy in the selected environment. |
| Yellow triangle | Some routing did not update due to base path conflicts. |
| Red box | There was an error deploying the API proxy. |

### Deployment usage metrics

| Metric | Where shown | Meaning |
|--------|-------------|---------|
| Total proxies created | Overview, API Proxies | All API proxies created, deployed and undeployed. |
| Proxies deployed | Overview, API Proxies | API proxies deployed across all environments. |
| Proxy deployment units | Overview, API Proxies | API proxy or shared flow revisions deployed; each deployment per environment, per instance, is one unit. |
| Proxies and shared flows deployed against limit | Overview | Deployed proxies and shared flows against the limit for the organization type. |
| Extensible / Standard deployment units | Overview, API Proxies, Environments | Extensible or standard API proxy revisions deployed; each deployment per environment, per instance, is one unit. |
| Shared flow deployment units | Environments (overview tab) | Shared flow revisions deployed across all environments. |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Applies to Apigee and Apigee hybrid. In environments enabled for archive deployments, see manage-archive-deployments.md instead.
- MPs (Message Processors) act independently and each can be in a different state (such as active or disabled): an eventually consistent deployment model.
- Deploying does not make a proxy immediately available; it takes time to synchronize across the runtime plane.
- If deployment of Revision 2 fails, "the previous version, Revision 1 is still undeployed" (as the source states); re-deploy the previous revision to restore it, then fix the new revision and deploy.
- A deployments quota (deployment units) may apply; see the Pay-as-you-go and Subscription entitlements. If the organization is Apigee hybrid-enabled, only a subset of the usage metrics is displayed.
- The source also shows the Console steps and the Next steps table.
- Commands keep the track the source writes (`alpha`).
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/deploy/ui-deploy-overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [ui-deploy-new.md](./ui-deploy-new.md)
- [ui-undeploy.md](./ui-undeploy.md)
- [manage-archive-deployments.md](./manage-archive-deployments.md)
- [ui-edit-proxy.md](./ui-edit-proxy.md)
