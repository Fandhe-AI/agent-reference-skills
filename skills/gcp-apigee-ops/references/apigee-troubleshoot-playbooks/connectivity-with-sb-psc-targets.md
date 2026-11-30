---
source: https://docs.cloud.google.com/apigee/docs/api-platform/troubleshoot/playbooks/network-configuration/connectivity-with-sb-psc-targets
---

# Apigee connectivity issues with southbound Private Service Connect targets

Playbook for network connection issues or TCP timeouts between Apigee and a target service connected by Private Service Connect (PSC). Applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

Data residency: send the Apigee API requests on this page to `https://REGIONAL_ENDPOINT/v1/...` instead of `https://apigee.googleapis.com/v1/...`, where `REGIONAL_ENDPOINT` is `CONTROL_PLANE_LOCATION-apigee.googleapis.com` (data residency at rest only) or `apigee.CONTROL_PLANE_LOCATION.rep.googleapis.com` (advanced data residency); see drz-concepts.md in the `apigee-provisioning` category.

## Signature / Usage

A network connection issue or TCP timeout shows up as a `503` response and, in a debug session, an error similar to:

```json
{"fault":{"faultstring":"The Service is temporarily unavailable","detail":{"errorcode":"messaging.adaptors.http.flow.ServiceUnavailable","reason":"TARGET_CONNECT_TIMEOUT"}}}
```

### Cause: different regions between service attachment and Apigee instance

By default, Apigee instances support global access on southbound PSC endpoints. If the producer load balancer is a Regional internal Application Load Balancer or a Regional internal proxy Network Load Balancer, global access must be enabled before you create PSC endpoints for the Apigee instance; otherwise existing endpoints must be deleted and recreated to enable global access.

Diagnosis, step 1: find the Apigee instance region (Console: Apigee Instances, **Runtime hosting location** on **Instance details**; or the API):

```bash
curl -H "Authorization: Bearer $(gcloud auth print-access-token)" "https://apigee.googleapis.com/v1/organizations/ORG_NAME/instances"
```

The **Runtime hosting location** is the value of `location`:

```text
"instances": [
  {
    "name": "asia-northeast1",
    "location": "asia-northeast1",
    "host": "10.117.0.2",
    "port": "443",
    "createdAt": "1628150049760",
    "lastModifiedAt": "1682139265367",
    "diskEncryptionKeyName": "projects/apigee-x-support-apac-05/locations/asia-northeast1/keyRings/phanim-disk-key-1/cryptoKeys/phanim-disk-key-ring-1",
    "state": "ACTIVE",
    "peeringCidrRange": "SLASH_20",
    "runtimeVersion": "1-9-0-apigee-25",
    "consumerAcceptList": [
      "example-apigee-support",
      "example-neg-project"
    ],
    "serviceAttachment": "projects/xb363132eb41cb643p-tp/regions/asia-northeast1/serviceAttachments/apigee-asia-northeast1-yp9o"
  }
```

Step 2: check the endpoint attachment region (`location`):

```bash
curl -H "Authorization: Bearer $(gcloud auth print-access-token)" "https://apigee.googleapis.com/v1/organizations/ORG_NAME/endpointAttachments/ENDPOINT_ATTACHMENT_NAME"
```

```json
{
  "name": "organizations/example-apigee-support/endpointAttachments/example-ea",
  "location": "asia-northeast1",
  "host": "7.0.4.2",
  "state": "ACTIVE",
  "connectionState": "ACCEPTED",
  "serviceAttachment": "projects/target-project/regions/asia-northeast1/serviceAttachments/gkebackend"
}
```

Step 3: check the service attachment **Region** column on the Private Service Connect page of the Cloud console.

Resolution: if the Apigee instance, endpoint attachment and service attachment regions differ, apply the global access note above (for some load balancer types global access must be enabled before creating PSC endpoints; you may need to delete and recreate existing endpoints).

### Cause: missing ingress firewall rule for the PSC subnet in the target project

Diagnosis: in the target project **VPC firewall rules**, verify a rule exists with Direction Ingress, Action Allow, Source IPv4/IPv6 ranges equal to the PSC subnet `ipCidrRange`, and protocols and ports matching your target service. Get the range (`TARGET_PROJECT_ID` is the target project):

Adapted (not in the official docs): `--project=TARGET_PROJECT_ID` is added because the PSC subnet is in the target project, not in the gcloud default project.

```bash
gcloud compute networks subnets describe PSC_SUBNET_NAME --region=REGION --project=TARGET_PROJECT_ID
```

```text
creationTimestamp: '2023-04-19T03:33:29.371-07:00'
fingerprint: 1JPKY66teTg=
gatewayAddress: 10.10.0.1
id: '5645967773396008342'
ipCidrRange: 10.10.0.0/24
kind: compute#subnetwork
name: pscsub
network: https://www.googleapis.com/compute/v1/projects/target-project/global/networks/default
privateIpGoogleAccess: false
privateIpv6GoogleAccess: DISABLE_GOOGLE_ACCESS
purpose: PRIVATE_SERVICE_CONNECT
....
```

Resolution: if the firewall rule is not in place, create it in the target project as the diagnosis describes: an ingress allow rule whose source range is the PSC subnet `ipCidrRange` and whose protocols and ports match your target service. The PSC subnet itself is created as described in "Create a service attachment", step 2 (https://docs.cloud.google.com/apigee/docs/api-platform/architecture/southbound-networking-patterns-endpoints#create-the-psc-attachments).

### Cause: incorrect configuration of the service attachment in the target project

Diagnosis: check the service attachment in the console (**Published services**, **Region** row) or with gcloud:

Adapted (not in the official docs): `--project=TARGET_PROJECT_ID` is added because the service attachment is in the target project, not in the gcloud default project.

```bash
gcloud compute service-attachments describe SERVICE_ATTACHMENT --region=REGION --project=TARGET_PROJECT_ID
```

```text
connectedEndpoints:
- endpoint: https://www.googleapis.com/compute/v1/projects/xb363132eb41cb643p-tp/regions/asia-northeast1/forwardingRules/example-ea
  pscConnectionId: '6816512648152066'
  status: ACCEPTED
connectionPreference: ACCEPT_AUTOMATIC
creationTimestamp: '2023-04-19T05:09:09.941-07:00'
description: ''
enableProxyProtocol: false
fingerprint: 0BZDAZ3zDCs=
id: '4503680255626733322'
kind: compute#serviceAttachment
name: gkebackend
natSubnets:
- https://www.googleapis.com/compute/v1/projects/target-project/regions/asia-northeast1/subnetworks/pscsub
pscServiceAttachmentId:
  high: '21570167574103266'
  low: '4503680255626733322'
region: https://www.googleapis.com/compute/v1/projects/target-project/regions/asia-northeast1
selfLink: https://www.googleapis.com/compute/v1/projects/target-project/regions/asia-northeast1/serviceAttachments/gkebackend
targetService: https://www.googleapis.com/compute/v1/projects/target-project/regions/asia-northeast1/forwardingRules/k8s2-tcp-b65prv8v-default-ilb-svc-tv2s6klz
```

Resolution: ensure `connectedEndpoints.endpoint` references the Apigee tenant project and its status is `ACCEPTED`. The tenant project is the `apigeeProjectId` field of the organization:

```bash
curl -H "Authorization: Bearer $(gcloud auth print-access-token)" "https://apigee.googleapis.com/v1/organizations/ORG_NAME"
```

In the source response `"apigeeProjectId": "xb363132eb41cb643p-tp"` (other fields shown: `analyticsRegion`, `authorizedNetwork`, `runtimeType`, `subscriptionType`, `billingType`, `state`, `addonsConfig`). Also ensure the service attachment has connectivity with the endpoint attachment (see "Check and manage attachment connectivity" in the southbound networking patterns page): the **Subnets** row references the PSC subnet (for example `pscsub`) and the **Target** row references the correct internal load balancer.

### Cause: incorrect state of the endpoint attachment in Apigee

Diagnosis: view the endpoint attachment (same `curl` and sample response as above, with `ORG_NAME` and `ENDPOINT_ATTACHMENT_NAME`). Resolution: ensure `state` is `ACTIVE`, `connectionState` is `ACCEPTED`, and `serviceAttachment` refers to the correct target project and service attachment name.

### Cause: port mismatch between TargetEndpoint and the internal load balancer

Diagnosis: in the target project, find the port the forwarding rule exposes (Private Service Connect, **Published services**, click a service; the source example exposes port 80). Resolution: make sure the same port is used in the `TargetEndpoint` of the API proxy. Check the **XML pane** of the proxy **Develop** tab:

```xml
<HTTPTargetConnection>
  <URL>http://7.0.4.2:80</URL>
</HTTPTargetConnection>
```

## Options / Props

| Cause | Description |
|---|---|
| Different regions between service attachment and Apigee instance | The Apigee instance region and the service attachment region are different. |
| Missing ingress firewall rule for PSC subnet in target project | An ingress firewall rule must allow the IP address and port of the PSC subnet range. |
| Incorrect configuration of the service attachment in target project | Verify the service attachment in the target project. |
| Incorrect state of the endpoint attachment in Apigee | Verify the endpoint attachment on Apigee. |
| Port mismatch between TargetEndpoint and the ILB | The TargetEndpoint must use the port exposed by the internal load balancer in the target project. |

### Must gather diagnostic information

| Item |
|---|
| Apigee organization |
| Environment and API proxy seeing the issue |
| Downloaded debug session (provides the above information) |
| Endpoint attachment being used |
| Target project and service attachment |

## Notes

- Adapted from the official docs: the source shows only `apigee.googleapis.com`; organizations created with data residency use the regional endpoints given in https://docs.cloud.google.com/apigee/docs/api-platform/get-started/drz-concepts (retrieved 2026-11-30).
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/troubleshoot/playbooks/network-configuration/connectivity-with-sb-psc-targets (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The source also shows the Console steps, including the classic Apigee UI (the Apigee Classic UI is deprecated: "| Apigee Classic UI | May 29, 2025 | August 29, 2025 | See [Apigee Classic UI shutdown](https://docs.cloud.google.com/apigee/docs/deprecations/apigee-classic-ui) |", https://docs.cloud.google.com/apigee/docs/deprecations.md.txt, retrieved 2026-11-30), and screenshots.
- Shut down: the Apigee release notes (https://docs.cloud.google.com/apigee/docs/release-notes, retrieved 2026-11-30) say, in the November 02, 2025 entry, "The Apigee Classic UI shutdown is complete. The shutdown was finalized on November 2, 2025, completing the migration of Apigee to the Google Cloud console."
- The target URL example `http://7.0.4.2:80` is a private PSC endpoint address, plain HTTP as in the source.
- Corrected from the official docs: the source's resolution for the missing firewall rule cause says "create a Private Service Connect subnet", although its diagnosis checks for an ingress firewall rule from the PSC subnet range and its causes table says "An ingress firewall rule must allow the IP address and port of the PSC subnet range."; the resolution here creates that firewall rule (firewall rules are covered by `gcp-networking`).
- Adapted from the official docs: the source's `gcloud compute networks subnets describe` and `gcloud compute service-attachments describe` have no `--project`; both resources are in the target project, so `--project=TARGET_PROJECT_ID` is added.
- The `instances` sample response is a truncated fragment in the source (the array is not closed), so it is shown as `text`. The full organization response sample is omitted.
- Distance line: PSC, firewall rules and `gcloud compute` commands belong to `gcp-networking` / `gcp-compute`.
- Contact Google Cloud Customer Care (https://cloud.google.com/support-hub/) if the problem persists.

## Related

- [dns-resolution-timeouts.md](./dns-resolution-timeouts.md)
- [504-target-read-timeout.md](./504-target-read-timeout.md)
- [playbooks-introduction.md](./playbooks-introduction.md)
