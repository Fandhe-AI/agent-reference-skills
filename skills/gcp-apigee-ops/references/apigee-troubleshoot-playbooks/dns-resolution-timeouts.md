---
source: https://docs.cloud.google.com/apigee/docs/api-platform/troubleshoot/playbooks/runtime/dns-resolution-timeouts
---

# Troubleshoot private DNS resolution timeouts and SERVFAIL errors

Playbook for intermittent or persistent DNS resolution failures, high target connection latency and `SERVFAIL` responses when Apigee connects to southbound targets through private DNS peering or Cloud DNS forwarding zones. Applies to Apigee, but not to Apigee hybrid (Apigee Edge is documented separately).

Data residency: send the Apigee API requests on this page to `https://REGIONAL_ENDPOINT/v1/...` instead of `https://apigee.googleapis.com/v1/...`, where `REGIONAL_ENDPOINT` is `CONTROL_PLANE_LOCATION-apigee.googleapis.com` (data residency at rest only) or `apigee.CONTROL_PLANE_LOCATION.rep.googleapis.com` (advanced data residency); see drz-concepts.md in the `apigee-provisioning` category.

## Signature / Usage

Symptoms:

- Requests to a backend target configured with a private FQDN fail intermittently with HTTP `503 Service Unavailable` and the `TARGET_CONNECT_HOST_NOT_REACHABLE` reason.
- In a Debug session the target endpoint step records `targetendpoint_main.connectionStatus = FAILED_TO_CONNECT` and `targetendpoint_main.resolvedAddress = address_not_resolvable`.
- DNS lookups from a VM in the peered VPC network using the configured private DNS forwarders intermittently time out across multiple hops or return `SERVFAIL`, whereas public DNS resolution or direct queries to the final DNS resolver succeed.

Error response:

```json
{
  "fault": {
    "faultstring": "Unable to resolve host api.backend.example.com",
    "detail": {
      "errorcode": "protocol.http.NoResolvedHost",
      "reason": "TARGET_CONNECT_HOST_NOT_REACHABLE"
    }
  }
}
```

### Cause: multi-hop private DNS forwarding timeouts and SERVFAIL errors

In Apigee, runtime instances are hosted in a Google-managed tenant VPC network and rely exclusively on Cloud DNS. You can't configure custom DNS servers, modify `resolv.conf`, or bypass Cloud DNS on Apigee runtime instances. With private DNS peering, Apigee forwards queries for the peered suffix to the producer or Shared VPC host network; if a Cloud DNS forwarding zone there routes through a multi-hop chain (for example Cloud DNS, on-premises forwarder, Active Directory DNS resolver, external resolver or secure web gateway), cumulative latency can exceed the Apigee DNS lookup timeout, or an upstream server returns `SERVFAIL`.

Diagnosis, step 1: start a Debug session, send a request that reproduces the `503` and verify the flow variables above. Step 2: list the peered DNS domains. VPC peering enabled:

```bash
gcloud services peered-dns-domains list \
    --network=VPC_NETWORK_NAME \
    --project=PRODUCER_PROJECT_ID
```

```text
NAME              DNS_SUFFIX
backend-internal  backend.example.com.
```

VPC peering not enabled (`organizations.dnsZones.list`; the result includes `domain`, `targetProjectId` and `targetNetworkId`):

```bash
curl -X GET \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    "https://apigee.googleapis.com/v1/organizations/ORG/dnsZones"
```

Step 3: list the Cloud DNS managed zones in the producer or Shared VPC host project, then inspect the matching forwarding zone and note `forwardingConfig.targetNameServers`:

```bash
gcloud dns managed-zones list --project=PRODUCER_PROJECT_ID
```

```bash
gcloud dns managed-zones describe FORWARDING_ZONE_NAME \
    --project=PRODUCER_PROJECT_ID
```

Step 4: from a Compute Engine VM in the peered VPC network, run `dig` or `nslookup` against each forwarding target IP. Because `SERVFAIL` and multi-hop timeouts can be intermittent, repeat the query and compare status and latency (also against downstream resolvers in the chain, if reachable):

```bash
dig @FORWARDER_IP_ADDRESS TARGET_HOST_FQDN A +stats
```

```bash
for i in 1 2 3 4 5; do dig @FORWARDER_IP_ADDRESS TARGET_HOST_FQDN A +stats; done
```

Inspect `status` in the `HEADER` section and `Query time`:

```text
;; ->>HEADER<<- opcode: QUERY, status: SERVFAIL, id: 48291
;; flags: qr rd ra; QUERY: 1, ANSWER: 0, AUTHORITY: 0, ADDITIONAL: 1
;; Query time: 2140 msec
;; SERVER: 10.10.0.53#53(10.10.0.53)
```

If the output shows `status: SERVFAIL`, the query times out across forwarding hops, or `Query time` is consistently elevated, the private DNS forwarding path is the cause.

Resolution: create a specific private Cloud DNS forwarding zone for the target domain (`TARGET_HOST_FQDN.`) to bypass the failing or slow hops. If a broad parent or wildcard zone (such as `example.com.`) routes through a multi-hop on-premises chain, create a more specific zone (such as `api.backend.example.com.`) that forwards directly to the DNS servers that resolve the target:

```bash
gcloud dns managed-zones create SPECIFIC_ZONE_NAME \
    --dns-name="TARGET_HOST_FQDN." \
    --description="Specific forwarding zone for TARGET_HOST_FQDN" \
    --visibility=private \
    --networks=VPC_NETWORK_NAME \
    --forwarding-targets="DIRECT_DNS_SERVER_IP_1,DIRECT_DNS_SERVER_IP_2" \
    --project=PROJECT_ID
```

Cloud DNS evaluates zones using longest-suffix matching, so queries for `TARGET_HOST_FQDN.` use the specific zone while other domains keep using the broader zone. Also work with your DNS and network teams: investigate intermittent `SERVFAIL` or timeouts on the configured private DNS servers, and, if the forwarder consistently resolves the host to the same canonical name, consider a direct `CNAME` record on the first-hop DNS server to reduce hops.

## Options / Props

| Cause | Description | Platform |
|---|---|---|
| Multi-hop private DNS forwarding timeouts and SERVFAIL errors | DNS queries from Cloud DNS traverse multiple on-premises or external DNS forwarding hops, causing cumulative resolution timeouts or intermittent `SERVFAIL` responses from upstream private DNS servers. | Apigee |

| Placeholder | Meaning |
|---|---|
| `VPC_NETWORK_NAME` | VPC network peered with Apigee (name or full resource URL in the create command) |
| `PRODUCER_PROJECT_ID` | Project that contains the peered VPC network; in Shared VPC, the host project |
| `FORWARDING_ZONE_NAME` | Private Cloud DNS forwarding zone that matches your target domain |
| `FORWARDER_IP_ADDRESS` | IP address of each private DNS server from the `targetNameServers` list |
| `TARGET_HOST_FQDN` | Backend target hostname in your proxy, such as `api.backend.example.com` (trailing dot required in `--dns-name`) |
| `SPECIFIC_ZONE_NAME` | Name for the specific forwarding zone, such as `specific-target-forwarder` |
| `DIRECT_DNS_SERVER_IP_1,DIRECT_DNS_SERVER_IP_2` | Comma-separated IPs of resolvers that resolve the target domain directly |
| `PROJECT_ID` | Project where you create the zone (service project or Shared VPC host project) |

### Must gather diagnostic information

| # | Item |
|---|---|
| 1 | Google Cloud project ID and Apigee organization name |
| 2 | Affected API proxy name, revision number and environment name |
| 3 | Target hostname (FQDN), time window and frequency of the errors |
| 4 | Downloaded Debug session file showing the `protocol.http.NoResolvedHost` error and flow variables |
| 5 | Output of `gcloud services peered-dns-domains list` and `gcloud dns managed-zones describe` from your producer project |
| 6 | Complete output of repeated `dig @FORWARDER_IP_ADDRESS TARGET_HOST_FQDN A +stats` queries from a Compute Engine VM in the peered VPC network |

## Notes

- Adapted from the official docs: the source shows only `apigee.googleapis.com`; organizations created with data residency use the regional endpoints given in https://docs.cloud.google.com/apigee/docs/api-platform/get-started/drz-concepts (retrieved 2026-11-30).
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/troubleshoot/playbooks/runtime/dns-resolution-timeouts (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- In a Shared VPC architecture, even when private forwarding zones are created in separate service projects, the zone binding applies to the shared VPC network in the host project; any resource in any project attached to it uses the specific forwarding zone.
- If you have not verified hostname syntax or the initial peering setup, start with the TARGET_CONNECT_HOST_NOT_REACHABLE playbook.
- Cloud DNS belongs to `gcp-networking`; `gcloud services` commands to `gcp-foundation`. Contact Google Cloud Customer Care (https://cloud.google.com/support-hub/) if the issue persists.

## Related

- [target-connect-host-not-reachable.md](./target-connect-host-not-reachable.md)
- [connectivity-with-sb-psc-targets.md](./connectivity-with-sb-psc-targets.md)
