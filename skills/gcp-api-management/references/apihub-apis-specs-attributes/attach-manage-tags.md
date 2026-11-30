---
source: https://docs.cloud.google.com/apigee/docs/apihub/attach-manage-tags
---

# Attach and manage tags for API hub resources

Attach, list and detach Resource Manager tags (key-value metadata) on API hub resources. API hub currently only supports tags using the gcloud CLI. This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

### Attach a tag to an API

```bash
gcloud resource-manager tags bindings create \
--tag-value=tagValues/TAG_VALUE \
--parent=//apihub.googleapis.com/projects/HUB_PROJECT/locations/HUB_LOCATION/apis/API_ID \
--location=HUB_LOCATION
```

Example:

```bash
gcloud resource-manager tags bindings create \
--tag-value=tagValues/123456789012 \
--parent=//apihub.googleapis.com/projects/my-project/locations/us-central1/apis/my-api \
--location=us-central1
```

### List tags for an API

```bash
gcloud resource-manager tags bindings list \
--parent=//apihub.googleapis.com/projects/HUB_PROJECT/locations/HUB_LOCATION/apis/API_ID \
--location=HUB_LOCATION
```

### Detach a tag from a deployment

Adapted (not in the official docs): the `--parent` uses the deployment resource name `deployments/DEPLOYMENT_ID` (the source's own pattern `projects/PROJECT/locations/LOCATION/deployments/DEPLOYMENT_ID`) instead of `deployments?deployment_id=DEPLOYMENT_ID`.

```bash
gcloud resource-manager tags bindings delete \
--tag-value=tagValues/TAG_VALUE \
--parent=//apihub.googleapis.com/projects/HUB_PROJECT/locations/HUB_LOCATION/deployments/DEPLOYMENT_ID \
--location=HUB_LOCATION
```

## Options / Props

| Placeholder | Description |
|-------------|-------------|
| `TAG_VALUE` | The numeric ID of the Tag value. |
| `HUB_PROJECT` | The project ID of the API hub project. |
| `HUB_LOCATION` | The location of the API hub project. |
| `API_ID` | The ID of the API. |
| `DEPLOYMENT_ID` | The ID of the deployment. |

### Supported resources and limits

| Item | Value |
|------|-------|
| Taggable API hub resources (after creation) | APIs, API deployments |
| Maximum tags per resource | 50 |
| Values per key per resource | One (a resource tagged `environment: development` can't also have `environment: production`) |
| Required role | **Tag User** (`roles/resourcemanager.tagUser`) |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/apihub/attach-manage-tags (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- By default, tags are inherited by child resources: tags attached to an API are inherited by all API versions, operations and specifications. `gcloud resource-manager tags bindings list --effective` additionally returns inherited tags.
- Tags are different from labels; the two work independently and can be used together on a resource.
- IAM conditions and tags: if an IAM policy with conditional role bindings uses a tag, changing or deleting the tag attached to a resource can remove user access to that resource.
- Attaching requires a TagBinding resource and created tags. This is Resource Manager territory: see `gcp-foundation` and https://docs.cloud.google.com/resource-manager/docs/tags/tags-creating-and-managing. The gcloud commands belong to `resource-manager` (https://docs.cloud.google.com/sdk/gcloud/reference/resource-manager/tags/bindings/create), not to `gcloud apihub`; the flags used here exist in the 593.0.0 help of that group and it carries no deprecation note.
- Corrected from the official docs: the detach example wrote `--parent=//apihub.googleapis.com/projects/HUB_PROJECT/locations/HUB_LOCATION/deployments?deployment_id=DEPLOYMENT_ID` (and `deployments?deployment_id=my-deployment` in its example), which contradicts the deployment resource name format given in manage-api-deployments (`projects/PROJECT/locations/LOCATION/deployments/DEPLOYMENT_ID`).
- The twin's second example for attach / detach / list repeats the command with sample values; only the attach example is kept.

## Related

- [manage-apis.md](./manage-apis.md)
- [manage-api-deployments.md](./manage-api-deployments.md)
- [manage-attributes.md](./manage-attributes.md)
