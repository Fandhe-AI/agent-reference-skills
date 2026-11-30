---
source: https://docs.cloud.google.com/apigee/docs/api-platform/deploy/ui-undeploy
---

# Undeploying an API Proxy

Applies to Apigee and Apigee hybrid (Apigee Edge is documented separately). Undeploys an API proxy revision from the cluster with the UI, the Apigee API or gcloud. Undeploying is similar to deleting a proxy, except that an undeployed revision can still be edited in the UI and re-deployed later.

## Signature / Usage

### Undeploy (Apigee API)

```bash
curl "https://apigee.googleapis.com/v1/organizations/$ORG/environments/$ENV/apis/$API/revisions/$REV/deployments" \
  -X DELETE \
  -H "Authorization: Bearer $TOKEN"
```

The response is empty:

```json
{}
```

### Undeploy (gcloud)

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud alpha apigee apis undeploy "${REV}" --api="${API}" --environment="${ENV}"
```

```text
Using Apigee organization `my-org`
```

### Validate the undeployment (gcloud)

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud alpha apigee deployments list --api="${API}" --environment="${ENV}"
```

```text
Using Apigee organization `my-org`
Listed 0 items.
```

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Apigee does not roll the revision back to the previously deployed revision. After undeploying, no revisions of the API proxy are deployed in the environment.
- Undeploying stops the proxy serving traffic in that environment; try it in a disposable project first.
- If you delete the API proxy it is no longer available to edit.
- In environments enabled for archive deployments, see manage-archive-deployments.md.
- The source also shows the Console steps (Deployments section, Undeploy, Confirm). Commands keep the track the source writes (`alpha`); `gcloud apigee apis undeploy` also exists in the GA track in gcloud 593.0.0.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/deploy/ui-undeploy (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [ui-deploy-new.md](./ui-deploy-new.md)
- [ui-deploy-overview.md](./ui-deploy-overview.md)
- [manage-archive-deployments.md](./manage-archive-deployments.md)
