---
source: https://docs.cloud.google.com/apigee/docs/api-platform/troubleshoot/playbooks/runtime/target-connect-host-not-reachable
---

# API requests fail with TARGET_CONNECT_HOST_NOT_REACHABLE

Playbook for HTTP `503` responses with the `TARGET_CONNECT_HOST_NOT_REACHABLE` reason. Applies to Apigee and Apigee hybrid (Apigee Edge is documented separately); the DNS peering cause applies to Apigee only.

Data residency: send the Apigee API requests on this page to `https://REGIONAL_ENDPOINT/v1/...` instead of `https://apigee.googleapis.com/v1/...`, where `REGIONAL_ENDPOINT` is `CONTROL_PLANE_LOCATION-apigee.googleapis.com` (data residency at rest only) or `apigee.CONTROL_PLANE_LOCATION.rep.googleapis.com` (advanced data residency); see drz-concepts.md in the `apigee-provisioning` category.

## Signature / Usage

Error response:

```json
{"fault":{"faultstring":
"Unable to resolve host invalid-target-host","detail":
{"errorcode":"protocol.http.NoResolvedHost","reason":
"TARGET_CONNECT_HOST_NOT_REACHABLE"}}}
```

### Cause: target server host is incorrect or has invalid characters

Diagnosis: send an API request to the proxy and check the response. If it contains the reason `TARGET_CONNECT_HOST_NOT_REACHABLE`, it is related.

```bash
curl -ik https://dev.example.com/dns-peering-example
  HTTP/2 503
  content-type: application/json
  x-request-id: ***
  content-length: 169
  date: Thu, 02 Nov 2023 04:31:43 GMT
  via: 1.1 google
  alt-svc: h3=":443"; ma=2592000,h3-29=":443"; ma=2592000
```

Resolution: check the target hostname defined in the API proxy definition. If it is invalid or has invalid characters, fix it, create a new revision of the proxy, and deploy it.

### Cause: DNS peering is not configured

Diagnosis, step 1: check whether the Apigee organization is peered with a VPC network. VPC peering is enabled if `authorizedNetwork` is present and set to a value.

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
TOKEN="$(gcloud auth print-access-token)"
```

Set `ORG` to your Apigee organization name:

```bash
curl -H "Authorization: Bearer $TOKEN" \
  "https://apigee.googleapis.com/v1/organizations/$ORG" | jq .authorizedNetwork
```

This response indicates VPC peering is enabled:

```text
"projects/example-org/global/networks/shared-vpc1"
```

Steps 2 to 4: verify with the API proxy developer that the target server domain name is configured internally (if not, this scenario does not apply), find the project ID and the network in which the target endpoint is hosted, then list the DNS peerings in that network.

VPC peering enabled:

```bash
gcloud services peered-dns-domains list --network=NETWORK --project=PROJECT-ID
```

```text
NAME                 DNS_SUFFIX
customer-service     customer.service.internal.
accounts-service     accounts.service.internal.
```

VPC peering not enabled:

```bash
curl -X GET -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type:application/json" \
  "https://apigee.googleapis.com/v1/organizations/ORGANIZATION/dnsZones"
```

Sample response, where the organization name is `dns-peering-int-4`:

```json
{
  "dnsZones": [
    {
      "name": "organizations/dns-peering-int-4/dnsZones/demo",
      "description": "latest",
      "domain": "demo.com",
      "peeringConfig": {
        "targetProjectId": "dns-peering-int-4",
        "targetNetworkId": "default"
      },
      "state": "ACTIVE"
    },
    {
      "name": "organizations/dns-peering-int-4/dnsZones/dns-peering-int-4",
      "description": "latest",
      "domain": "dns-peering-int-4.com",
      "peeringConfig": {
        "targetProjectId": "dns-peering-int-4",
        "targetNetworkId": "default"
      },
      "state": "ACTIVE"
    }
  ]
}
```

If the response does not include a DNS peering entry for the relevant DNS suffix, that may be the cause.

Resolution: note the DNS suffix, project ID and network in which the target endpoint is hosted, then create a peered DNS domain for the suffix. VPC peering enabled (the DNS suffix must have a trailing dot):

```bash
gcloud services peered-dns-domains create NAME --network=NETWORK --dns-suffix=DNS-SUFFIX. --project=PROJECT-ID
```

```bash
gcloud services peered-dns-domains create orders-service --network="shared-vpc1" --dns-suffix="orders.service.internal." --project=service-project
```

```text
Operation "operations/cpdd.p25-1064980322781-fafa5fe4-b5fe-487e-830d-fff0f9a6200d" finished successfully.
```

VPC peering not enabled: create a DNS peering zone with the private DNS zone in your project:

```bash
curl -X POST -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type:application/json" \
      "https://apigee.googleapis.com/v1/organizations/ORGANIZATION/dnsZones?dnsZoneId=DNS_ZONE_ID" \
      -d '{
        "domain": "DOMAIN",
        "description": "DESCRIPTION",
        "peeringConfig": {
           "targetProjectId": "PRODUCER_PROJECT_ID",
           "targetNetworkId": "PRODUCER_VPC_NETWORK"
        }
    }'
```

Finally send an API request to the proxy endpoint and verify that it resolves the target server domain name and communicates with the target server.

## Options / Props

| Cause | Description | Platform |
|---|---|---|
| Target server host specified is incorrect or has invalid characters | The target server host in the API proxy is incorrect or contains invalid characters. | Apigee, Apigee hybrid |
| DNS peering is not configured | Apigee cannot resolve the domain name if DNS peering is not configured in Apigee deployments. | Apigee |

| Placeholder | Meaning |
|---|---|
| `ORGANIZATION` | Name of your Apigee organization |
| `DNS_ZONE_ID` | Name of the DNS zone you want to create |
| `DOMAIN` | DNS name of this managed zone, for instance `example.com` |
| `DESCRIPTION` | Brief description of the DNS zone. Maximum characters: 1024 |
| `PRODUCER_PROJECT_ID` | Project that contains the producer VPC network |
| `PRODUCER_VPC_NETWORK` | VPC network in the customer project |

### Must gather diagnostic information

| # | Item |
|---|---|
| 1 | Google Cloud project ID |
| 2 | Apigee organization |
| 3 | API proxy and revision |
| 4 | Network in which the private domain is created |
| 5 | DNS suffix of the private domain |
| 6 | The complete output of the peered DNS domain creation command |

## Notes

- Adapted from the official docs: the source shows only `apigee.googleapis.com`; organizations created with data residency use the regional endpoints given in https://docs.cloud.google.com/apigee/docs/api-platform/get-started/drz-concepts (retrieved 2026-11-30).
- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/troubleshoot/playbooks/runtime/target-connect-host-not-reachable (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- In a Shared VPC setup, the host project's network is shared with service projects, so for a service project's private DNS zone that relies on this shared network, `PRODUCER_PROJECT_ID` and `PRODUCER_VPC_NETWORK` both correspond to the host project.
- The first `curl -ik` example uses `-k`, which disables TLS certificate verification; use it only for testing.
- Peered DNS domains and gcloud `services` commands belong to `gcp-foundation`; DNS to `gcp-networking`. The source also shows a proxy-definition screenshot.
- If the problem persists, contact Google Cloud Customer Care (https://cloud.google.com/support-hub/).

## Related

- [dns-resolution-timeouts.md](./dns-resolution-timeouts.md)
- [504-target-read-timeout.md](./504-target-read-timeout.md)
- [playbooks-introduction.md](./playbooks-introduction.md)
