---
source: https://docs.cloud.google.com/apigee/docs/api-platform/system-administration/instances
---

# Managing Apigee instances

An instance is the runtime where your API project and related services are stored, and instances correspond to regions. Both Apigee (managed) and Apigee hybrid instances are displayed in the Apigee UI. This page applies to Apigee and Apigee hybrid ("View Apigee Edge documentation" is a separate product and is not covered). Hybrid instances are read-only in the UI: you create and manage them with the `helm` command-line tool.

Data residency: send the Apigee API requests on this page to `https://REGIONAL_ENDPOINT/v1/...` instead of `https://apigee.googleapis.com/v1/...`, where `REGIONAL_ENDPOINT` is `CONTROL_PLANE_LOCATION-apigee.googleapis.com` (data residency at rest only) or `apigee.CONTROL_PLANE_LOCATION.rep.googleapis.com` (advanced data residency); see drz-concepts.md in the `apigee-provisioning` category.

## Signature / Usage

`AUTH` on this page holds the whole header, not only the token: the multi-region source page sets it with `export AUTH="Authorization: Bearer $(gcloud auth print-access-token)"`. The CLI installation pages in the `apigee-provisioning-cli` category set `AUTH` to the token alone, so set it again in this form before running these commands.

### Attach an environment to an instance (API)

The page attaches environments with the Instances attachment create API (or the UI: **Apigee > Management > Instances** > instance > **Edit** > **Environments (optional)** > **Save**). Each call attaches one environment.

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
curl -X POST -H "$AUTH" \
  -H "Content-Type: application/json" \
  "https://apigee.googleapis.com/v1/organizations/${PROJECT_ID}/instances/${NEW_INSTANCE_NAME}/attachments" \
  -d '{
    "environment":"ENVIRONMENT_NAME"
  }'
```

### Create, edit, delete

- Create a managed instance with the Instances API or the Apigee UI (**Apigee > Management > Instances** > **+ Create**). The UI procedure only applies to organizations created with VPC peering enabled. For API provisioning see the non-VPC-peering and VPC-peering provisioning steps (`install-cli-non-peered` / `install-cli`).
- Edit the accepted projects list (managed only) and the **Enable logging** toggle from the **Instance details** > **Edit** page.
- Delete a managed instance in the UI (**Instance Details** > **Delete**) or with the Instances API.

## Options / Props

### Create new instance fields (UI)

| Field | Required | Description |
|---|---|---|
| `Runtime hosting location` | Required | Region for the new instance. You cannot create an instance in a region that already has one. |
| `Name` | Required | Instance ID. Default is the selected region name. Minimum length 2, maximum length 32, pattern `/^[a-z0-9\-]+$/`, must start with a letter, must end with a number or letter, must be unique across your org. |
| `IP range allocation` | Required | **Automatic (Recommended)**: Apigee selects an available /22 CIDR range. **Custom**: you specify a /22 range that must be available as part of a private connection between your project and Apigee. The IP range cannot be changed after creation; create a new instance to change it. |
| `Disk encryption key` | Required | A customer-managed encryption key. The wizard lists keys in the same location as the runtime hosting region across all key rings, or lets you create a key ring and key (names may contain letters, numbers, underscores and hyphens; key rings and keys cannot be renamed or deleted; **Software** protection level suggested). Click **Grant** to let the service account encrypt/decrypt. |
| `Environments` | Optional | Environments to attach. All instances' environments count toward the total number of environments allocated. |
| `Accepted projects` | Optional | Cloud projects that can privately connect to the instance's service attachment. By default, the project associated with your Apigee organization is included. |
| `Enable logging` | Optional | Enables Cloud Logging ingress access logs for the instance. |
| `Filter` | Optional | HTTP response code filter for ingress access logs: `None (all HTTP responses)` or `Custom` in the format `status_code > XX && status code <= YY`, for example `status_code >= 500 && status_code < 504`. |

### Requirements per instance

| Requirement | Detail |
|---|---|
| Disk encryption key | Each instance requires its own disk encryption key for the network; a separate key ring is recommended. |
| CIDR ranges | Its own non-overlapping /22 and /28 ranges for network peering; ranges cannot be shared between instances. |
| Organization type | Evaluation organizations can only have one instance (region). A paid organization is required to add instances; subscription entitlements limit the number of instances (regions), and an Org Pack adds more. |

### Data deleted with an instance

| Type of data | Description |
|---|---|
| Key management system (KMS) | API products, developers, developer apps, OAuth tokens (access tokens, refresh tokens, authorization codes), and API keys. Retrieve with the AccessEntity policy or the related Apigee API. |
| Key value map (KVM) | Any data created or managed with KVM policies. |
| Quota | Quota definitions, buckets, and counters. |
| Environment cache | All cached data. |

## Notes

- Adapted from the official docs: the source shows only `apigee.googleapis.com`; organizations created with data residency use the regional endpoints given in https://docs.cloud.google.com/apigee/docs/api-platform/get-started/drz-concepts (retrieved 2026-11-30).
- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- The instance creation operation is long-running and can take 20 minutes or more to complete.
- Only one Apigee instance can be in a given Google Cloud region; deleting an instance removes it completely from its region. All environments must be attached to at least one instance for their proxies to function; deleting an instance removes the association for attached environments.
- Warning kept from the source: when you delete an instance, all data associated with that instance is lost and this step cannot be undone. With multiple instances (a multi-region installation) your data is lost only if you delete all of the instances. Before deleting the last instance, be sure to extract and back up any data you do not wish to lose.
- Try deletion in a disposable project first (this advice is not in the source).
- The source also shows the Console steps for viewing, creating, editing and deleting instances; they are summarized above.
- Snippet taken from https://docs.cloud.google.com/apigee/docs/api-platform/system-administration/multi-region (the page itself has no code; `$AUTH`, `$PROJECT_ID` and `$NEW_INSTANCE_NAME` are defined there).
- Distance: Cloud KMS keys / CMEK are covered by `gcp-security`; Cloud Logging by `gcp-observability`.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/system-administration/instances (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [multi-region.md](./multi-region.md)
- [cloud-logging-ingress-access.md](./cloud-logging-ingress-access.md)
- [maintenance.md](./maintenance.md)
