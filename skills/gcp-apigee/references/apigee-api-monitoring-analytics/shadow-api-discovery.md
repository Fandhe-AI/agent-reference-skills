---
source: https://docs.cloud.google.com/apigee/docs/api-observation/shadow-api-discovery
---

# API Observation and Shadow API Discovery

**Preview** (subject to the "Pre-GA Offerings Terms"; Pre-GA features are available "as is" and might have limited support). API Observation finds APIs your organization may have forgotten about that pose a security risk because they are out of date, unsecured or unmonitored; Shadow API Discovery finds these shadow (undocumented) APIs. It is part of Advanced API Security, a paid add-on to Apigee and hybrid, and is also available for Google Cloud projects not provisioned for Apigee.

## Signature / Usage

### Enable

- Project provisioned for Apigee, Subscription: available with the Apigee organization.
- Project provisioned for Apigee, Pay-as-you-go: enable the add-on for at least one environment.
- Not available for Apigee eval environments.
- Project not provisioned for Apigee: contact Apigee Sales.

### Create and manage jobs in the Apigee UI

Go to **Apigee > API Observation > Shadow API**. On the **Observation jobs** tab click **Create observation job**, choose or create observation sources (name, location, network, subnetwork), name the job (unique per location) and optionally enable it. Jobs can be enabled, disabled or deleted from **Actions**; they cannot be edited. The Apigee Management (APIM) APIs can also manage Shadow API Discovery.

### View results in API hub with gcloud

Within API hub you can attach projects to view job results. The gcloud group below belongs to API hub (`apihub`), not `apigee`, and lists discovered API observations only.

```bash
gcloud apihub discovered-api-observations list \
    --project=my-project --location=us-central1
```

## Options / Props

### Required roles

| Task | Required Role(s) |
|---|---|
| Enable or disable Advanced API Security | Apigee Organization Admin (`roles/apigee.admin`) |
| Create observation sources and jobs | API Management Admin (`roles/apim.admin`) |
| View observations | API Management Viewer (`roles/apim.viewer`) |

### Observation list and details

| Field | Description |
|---|---|
| Hostname | The API hostname |
| API operations | Number of API operations (such as GET or PUT) observed |
| Server IPs | IPs of servers hosting the discovered APIs |
| Source locations | Locations where traffic was observed |
| Last event detected (UTC) | Most recent request detected |
| Tags | Labels you create; metadata only, they trigger no actions |
| Path / Method / Count | Operation details per request path and method |
| Transaction request / response headers / response codes | Headers and codes with transaction counts |
| First seen / Last seen (UTC) | First and most recent observation of the operation |

### Behaviors and limitations

| Item | Detail |
|---|---|
| Coverage | Does not guarantee observation of 100% of traffic or discovery of all shadow APIs; Google Cloud infrastructure only |
| Load balancers | External and Internal Application Load Balancers only; Network Load Balancers not supported; HTTP APIs, not gRPC; no latency impact |
| Networks | One network per project; multiple networks may give unexpected behavior |
| Project | Sources and jobs must be in the same project as the VPC network and subnetwork; the subnetwork must also be in the same region as the observation source location |
| Latency to results | Up to 30 minutes for a new job to detect traffic; sparse traffic takes longer |
| Per region | One observation source and a maximum of three observation jobs |
| Tags | Names cannot be changed; removing a tag from all results deletes it |
| Regions | australia-southeast1, europe-west2, europe-west9, us-central1, us-east1, us-west1 |

## Notes

- Active jobs incur costs based on the volume of monitored traffic (see Private Service Connect forwarding rules pricing). Disable the jobs to eliminate these costs; deleting a job also removes its results, and active jobs cannot be deleted.
- `roles/apigee.admin` and `roles/apim.admin` are admin roles; grant them only to people who need to manage the add-on or jobs.
- Best practices: follow your Data Residency rules; aggregate from as many source regions as possible. All data collected in the source regions is processed in and accessed from the observation job's region, consistent with Google's Data Residency policies.
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/apihub/discovered-api-observations/list (gcloud 593.0.0 help)
- Distance: API hub itself is covered by `gcp-api-management`; the machine-generated `apim` REST / IAM pages are in `gcp-networking`; Application Load Balancers are covered by `gcp-load-balancing`.
- The source also shows the Console steps and screenshots.
- Source: https://docs.cloud.google.com/apigee/docs/api-observation/shadow-api-discovery (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/api-observation (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [api-monitoring.md](./api-monitoring.md)
