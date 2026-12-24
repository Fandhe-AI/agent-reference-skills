---
source: https://docs.cloud.google.com/security-command-center/docs/detect-external-exposure
---

# Detect exposed resources with External Exposure

External Exposure is a Security Command Center service that scans the public IPv4 and IPv6 addresses, hostnames, domain names and URLs in your Google Cloud environment, confirms which resources are reachable from the public internet, and tests for exploitable issues. Its findings have the class `EXTERNAL_EXPOSURE`. Premium and Enterprise (Deprecated) service tiers.

When you activate Premium or Enterprise for the first time, the service is enabled by default and its service agent gets the required permissions. Enable it and grant the role manually only if Security Command Center was active in your organization or folder before External Exposure became available, or if you previously disabled the service.

## Signature / Usage

The service scans the organization, folder or project where you enable it, and its active detectors send requests to your exposed resources. Run these commands only for organizations, folders and projects that you administer, with the roles in [Required roles](#required-roles).

### Enable the Security Center Management API

```bash
gcloud services enable securitycentermanagement.googleapis.com \
    --project=QUOTA_PROJECT_ID
```

`QUOTA_PROJECT_ID` is the project that you use to manage quota. If your organization policies restrict API usage, make sure that this API is allowed.

### Enable External Exposure

```bash
curl --request PATCH \
  "https://securitycentermanagement.googleapis.com/v1/projects/PROJECT_ID/locations/global/securityCenterServices/external_exposure?updateMask=intended_enablement_state" \
  --header "Authorization: Bearer $(gcloud auth print-access-token)" \
  --header "X-Goog-User-Project: QUOTA_PROJECT_ID" \
  --header "Accept: application/json" \
  --header "Content-Type: application/json" \
  --data '{
    "intendedEnablementState": "ENABLED",
    "name": "projects/PROJECT_ID/locations/global/securityCenterServices/external_exposure"
  }' \
  --compressed
```

For a folder or an organization, replace `projects/PROJECT_ID` with `folders/FOLDER_ID` or `organizations/ORGANIZATION_ID` in both the request URL and the JSON data; this applies to all PATCH examples on this page. In the console, use the **Service Enablement** page (Enable, Disable or Inherit).

### Grant the service agent role (organization level)

```bash
gcloud organizations add-iam-policy-binding ORGANIZATION_ID \
    --member="serviceAccount:service-org-ORGANIZATION_ID@gcp-sa-ee-hpsa.iam.gserviceaccount.com" \
    --role=roles/externalexposure.serviceAgent
```

### Configure custom ports

Up to 32 custom ports per project, in addition to the standard ports. This example sets ports 8081 and 8188:

```bash
curl --request PATCH \
  "https://securitycentermanagement.googleapis.com/v1/projects/PROJECT_ID/locations/global/securityCenterServices/external_exposure?updateMask=service_config" \
  --header "Authorization: Bearer $(gcloud auth print-access-token)" \
  --header "X-Goog-User-Project: QUOTA_PROJECT_ID" \
  --header "Accept: application/json" \
  --header "Content-Type: application/json" \
  --data '{
    "serviceConfig": {
      "ports": [8081, 8188]
    },
    "name": "projects/PROJECT_ID/locations/global/securityCenterServices/external_exposure"
  }' \
  --compressed
```

### Enable or disable scanning modules

```bash
curl --request PATCH \
  "https://securitycentermanagement.googleapis.com/v1/projects/PROJECT_ID/locations/global/securityCenterServices/external_exposure?updateMask=modules" \
  --header "Authorization: Bearer $(gcloud auth print-access-token)" \
  --header "X-Goog-User-Project: QUOTA_PROJECT_ID" \
  --header "Accept: application/json" \
  --header "Content-Type: application/json" \
  --data '{
    "modules": {
      "EXTERNALLY_EXPOSED_RCE_VULNERABILITY": {
        "intendedEnablementState": "ENABLED"
      },
      "EXTERNALLY_EXPOSED_WEAK_CREDENTIALS": {
        "intendedEnablementState": "DISABLED"
      }
    },
    "name": "projects/PROJECT_ID/locations/global/securityCenterServices/external_exposure"
  }' \
  --compressed
```

### List active findings

```bash
gcloud scc findings list projects/PROJECT_ID \
    --location=global \
    --filter="state=\"ACTIVE\" AND finding_class=\"EXTERNAL_EXPOSURE\""
```

Replace `projects/PROJECT_ID` with `organizations/ORGANIZATION_ID` or `folders/FOLDER_ID` for a wider scope.

### Find scanner traffic in Cloud Logging

All requests from the scanner:

```text
httpRequest.userAgent="TsunamiSecurityScanner"
```

403 Forbidden responses to the scanner:

```text
httpRequest.userAgent="TsunamiSecurityScanner" AND httpRequest.status=403
```

Exclude scanner traffic from error monitoring or alert policies:

```text
NOT httpRequest.userAgent="TsunamiSecurityScanner"
```

## Options / Props

### Required roles

| Task | Role |
| --- | --- |
| Configure External Exposure, view findings and dashboard data | Security Center Admin (`roles/securitycenter.admin`) |
| Grant roles to service agents | Security Admin (`roles/iam.securityAdmin`) |
| View findings and dashboard data only | Security Center Admin Viewer (`roles/securitycenter.adminViewer`) |
| View the External Exposure dashboard and scan metrics only | External Exposure Viewer (`roles/externalexposure.viewer`) |

### Service agents

| Activation level | Service agent | Role grant |
| --- | --- | --- |
| Organization or folder | External Exposure service agent; for an organization, `service-org-ORGANIZATION_ID@gcp-sa-ee-hpsa.iam.gserviceaccount.com` | Grant `roles/externalexposure.serviceAgent` when you enable the service in an existing deployment |
| Project only (Premium) | The project's Security Command Center service agent, `service-project-PROJECT_NUMBER@security-center-api.iam.gserviceaccount.com` | None, unless the default `roles/securitycenter.serviceAgent` role was removed |

If VPC Service Controls perimeters protect projects that you want to scan, add an ingress rule for the service agent to each blocking perimeter: identity = the service account, source = All sources, project = All projects or the protected projects, operations = All operations. Without inbound access, the service can't scan those projects or generate findings for them. If you use both the organization and the project service accounts, do this for both.

### Modules that you can enable or disable

- `EXTERNALLY_EXPOSED_UI`
- `EXTERNALLY_EXPOSED_API`
- `EXTERNALLY_EXPOSED_WEAK_CREDENTIALS`
- `EXTERNALLY_EXPOSED_RCE_VULNERABILITY`
- `EXTERNALLY_EXPOSED_ARBITRARY_DATA_READ`

All other External Exposure detections are enabled by default and don't appear on the modules configuration page. The finding categories are listed in [finding-classes.md](./finding-classes.md).

### Finding severity

| Factor | Effect |
| --- | --- |
| Validated exploitability | A confirmed issue (remote code execution, weak credentials, arbitrary data reads, unauthenticated management interfaces) gives the finding the severity of that risk |
| Exposed port or service | Otherwise severity follows the port, protocol and HTTP response; administrative, database or unencrypted ports are higher than standard HTTPS ports. Endpoints that return only HTTP redirects don't generate findings |
| Resource type | Direct exposure of compute instances or databases has a higher baseline than traffic through managed proxy layers such as Cloud Load Balancing |
| Google Cloud protections | An active Cloud Armor security policy lowers the severity; IAM or IAP authentication on serverless or load-balanced endpoints downgrades or suppresses unauthenticated exposure findings |

### Scan metrics

| Metric | Meaning |
| --- | --- |
| Last scan / Next scan | Project scope only: when the latest scan cycle completed and when the next one starts |
| Successful projects | Projects analyzed in the latest scan cycle |
| Projects excluded | Projects skipped because organization policies or VPC Service Controls restrict the scanner; each skip generates one or more `SCC_ERROR` findings |
| Exposed resources | Unique resource targets that are publicly reachable |
| Exposed public ports | Distinct active external ports across the exposed resources |

### Coverage and limits

| Item | Detail |
| --- | --- |
| Supported resources | Compute Engine instances (IPv4 and IPv6), GKE Services and Ingress controllers, external Cloud Load Balancing resources (backend services, Cloud Storage backend buckets, serverless network endpoint groups), databases including Cloud SQL and AlloyDB for PostgreSQL, Managed Service for Apache Spark clusters, Cloud Run services, Agent Platform Workbench instances, exposed AI and MCP endpoints |
| Excluded projects | System projects that Google generates, such as projects under the `system-gsuite` folder. They aren't counted in Successful projects or Projects excluded, and don't generate `SCC_ERROR` findings |
| Scan interval | Initial and recurring scans, and scans after a configuration change, can take up to 24 hours |
| Administrative and shell ports | 22, 23, 3389 |
| Web and HTTP(S) ports | 80, 443, 8000, 8080, 8081, 8082, 8443, 8800, 9000, 9080, 9180, 9443 |
| Database ports | 1433, 1521, 3306, 5432, 6333, 6334, 6379, 7474, 7687, 8086, 8098, 9200, 11211, 19530, 27017 |
| Kubernetes and service gateway ports | 6443, 10250, 10255, 15020, 15021, 30080, 50051 |
| Other developer, data and AI tool ports | 1099, 1880, 2323, 2375, 2376, 2379, 2746, 3000, 3100, 4000, 4040, 4444, 4646, 5000, 5173, 5678, 6006, 6066, 6274, 6277, 6820, 7001, 7002, 7070, 7077, 7091, 7860, 7990, 8001, 8002, 8042, 8083, 8088, 8090, 8097, 8111, 8123, 8153, 8154, 8188, 8265, 8500, 8501, 8787, 8888, 8890, 8983, 8998, 9001, 9004, 9010, 9090, 9091, 9092, 9100, 9870, 9876, 10000, 10911, 11235, 11434, 15672, 18080, 18789, 25333, 40000, 54321, 61616 |
| Network path insights | One network path per exposed resource; not included when the service is activated only at the project level |
| Load-balanced VMs | If several VMs are behind a load balancer, findings are reported for only one of them |

## Notes

- The reminder to use only scopes that you administer is added here; it isn't a sentence from the source, which asks you to get the roles above from your administrator.
- Active vulnerability detectors, such as remote code execution checks, "send small, safe, and vetted payloads that are developed by Google"; the source recommends keeping them enabled.
- Active HTTP requests from the service use the user agent `TsunamiSecurityScanner`. The service has no static source IP ranges, so don't use IP address allowlists to identify or filter its traffic, and keep authentication and access controls enforced.
- HTTP 401 or 403 responses to the scanner are expected when IAM, IAP or Cloud Armor protects an endpoint.
- With an organization-level activation, attack path simulations use supported External Exposure findings, and assign an attack exposure score when a confirmed exposure connects to a potential lateral movement path toward your high-value resources ([attack-exposure-supported-features.md](../scc-attack-exposure/attack-exposure-supported-features.md)).
- The findings page has an **External Exposure** view, and the dashboard is at **Risk overview** > **External Exposure**. The dashboard shows active findings across all time, so set the findings page time range to **All time** when you compare counts.
- The custom ports example is kept as in the source, but ports 8081 and 8188 are already in the standard port list above. Replace them with the ports that your services use and that aren't in that list.
- `--data` in the PATCH examples changes the service settings of the scope in the URL. The source lists no command to read the settings first; `gcloud scc manage services describe` accepts `external-exposure` ([scc-manage-services-describe.md](../gcloud/scc/scc-manage-services-describe.md)).
- The commands that grant the user roles, the console steps and the sample log entry are omitted here.
- The Security Command Center Enterprise service tier shuts down on May 21, 2027; organizations on it move to Premium automatically on or after that date.
- GA date (December 10, 2026) and finding categories: [finding-classes.md](./finding-classes.md). IAM roles: [externalexposure.md](../iam/externalexposure.md).
- Source: https://docs.cloud.google.com/security-command-center/docs/detect-external-exposure (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [finding-classes.md](./finding-classes.md)
- [review-manage-findings.md](./review-manage-findings.md)
- [attack-exposure-supported-features.md](../scc-attack-exposure/attack-exposure-supported-features.md)
