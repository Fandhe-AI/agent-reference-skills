---
source: https://docs.cloud.google.com/apigee/docs/api-platform/system-administration/northbound-networking-psc
---

# Northbound networking with Private Service Connect

Applies to **Apigee**, but not to **Apigee hybrid** (Apigee Edge is documented separately). Private Service Connect routes client ("northbound") traffic to Apigee through an external Application Load Balancer you install in a VPC to a single Service Attachment in the Apigee VPC. This removes the need for managed instance groups (MIGs) to forward requests from the global load balancer to Apigee. Private Service Connect metering and billing are on the VPC pricing page.

Data residency: send the Apigee API requests on this page to `https://REGIONAL_ENDPOINT/v1/...` instead of `https://apigee.googleapis.com/v1/...`, where `REGIONAL_ENDPOINT` is `CONTROL_PLANE_LOCATION-apigee.googleapis.com` (data residency at rest only) or `apigee.CONTROL_PLANE_LOCATION.rep.googleapis.com` (advanced data residency); see drz-concepts.md in the `apigee-provisioning` category.

## Signature / Usage

### Update the consumer accept list of an instance

For instances created before October 10, 2024, update the consumer accept list once to take advantage of the higher NEG connection limit. In the Cloud console, see "Edit the accepted projects list" on the instances page. With the Apigee API:

```bash
TOKEN="$(gcloud auth print-access-token)"
```

Get the projects in the instance's consumer accept list:

```bash
curl https://apigee.googleapis.com/v1/organizations/PROJECT_ID/instances/INSTANCE_ID \
  -H "Authorization: Bearer $TOKEN" -H Content-Type:application/json | jq .consumerAcceptList
```

Create `update_consumer_accept_list.json` with the current list (optionally add projects):

```json
{
  "consumerAcceptList": [
    "dg-runtime-test1",
    "ne24b79b92c7db623p-tp",
    "dg-runtime-test2",
    "jd2fee78402218863p-tp"
  ]
}
```

Update the instance:

Adapted (not in the official docs): the whole URL is double-quoted so the shell does not treat `?` as a glob character (zsh stops with `no matches found`).

```bash
curl "https://apigee.googleapis.com/v1/organizations/PROJECT_ID/instances/INSTANCE_ID?updateMask=consumer_accept_list" \
  -X PATCH -H "Authorization: Bearer $TOKEN" -H Content-Type:application/json -d @update_consumer_accept_list.json
```

### Delete an instance that uses Private Service Connect

1. Remove and delete the Private Service Connect NEG backend from the external load balancer.
2. Delete the Apigee runtime instance with the Apigee API (`organizations.instances.delete`). This is a long-running operation that can take up to 20 minutes.
3. Optionally get the long-running operation state with `organizations.operations.get`.

## Options / Props

### Limits and dates

| Item | Value |
|---|---|
| Private Service Connect NEG connections per project to an Apigee instance | 100 (raised from 20 on October 10, 2024; instances created before that date need the accept list update above) |
| Total NEG connections across all projects connected to an instance | More than 1000: contact Google Cloud Support |

### Restrictions

| Restriction | Detail |
|---|---|
| Global external HTTP(S) load balancer (classic) | Not supported for this configuration |
| Project count and NEG count | Limits apply to the number of projects that can connect through Private Service Connect and the NEG connections per project (see Apigee limits, Private Service Connect) |
| Project removed from `consumerAcceptList` | Existing NEGs in that project keep working, new NEGs are rejected; delete their NEGs when removing the project, or recreate the Apigee instance (this recreates the service attachment) |

## Notes

- Corrected from the official docs: the source writes the URL unquoted with only the query value quoted (`.../INSTANCE_ID?updateMask="consumer_accept_list"`); the unquoted `?` is a glob character, so zsh fails with `no matches found` and other shells may expand it against files. The whole URL is quoted.
- Adapted from the official docs: the source shows only `apigee.googleapis.com`; organizations created with data residency use the regional endpoints given in https://docs.cloud.google.com/apigee/docs/api-platform/get-started/drz-concepts (retrieved 2026-11-30).
- Supported northbound features: works with any existing Apigee instance; multiple Private Service Connect NEGs can attach to the Envoy-based Google Cloud external Application Load Balancer; supported with VPC Service Controls; optional built-in PSC health checking for automatic regional failover across multiple instances (no client or load balancer probes); an outlier detection traffic policy on the backend service can handle failover.
- Routing is configured in the CLI provisioning step "Configure routing"; multi-region expansion with Private Service Connect is described in "Expanding Apigee to multiple regions". A MIG-based setup can be migrated to Private Service Connect routing (see "Migrate northbound routing to Private Service Connect").
- Deleting an instance and its NEG backend is destructive: try it in a disposable project first.
- The source also shows the Cloud console steps for the accept list.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/system-administration/northbound-networking-psc (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Private Service Connect and VPC are owned by `gcp-networking`; Cloud Load Balancing by `gcp-load-balancing`.

## Related

- [vpc-sc.md](./vpc-sc.md)
- [shared-vpcs.md](./shared-vpcs.md)
