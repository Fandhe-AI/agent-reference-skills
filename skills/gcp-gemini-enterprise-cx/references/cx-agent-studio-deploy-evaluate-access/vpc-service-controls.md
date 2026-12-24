---
source: https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/vpc-service-controls
---

# VPC Service Controls for CX Agent Studio

VPC Service Controls can mitigate the risk of data exfiltration from CX Agent Studio. You create a service perimeter that protects the resources and data you specify. In the VPC Service Controls overview, "Access from the internet to managed resources within a service perimeter is denied by default", and "you can create ingress rules or access levels to permit access based on various attributes, such as the source IP address, identity, or source Google Cloud project". The CX Agent Studio page lists agent application data and `runSession` requests and responses as artifacts that "cannot leave your service perimeter"; a client outside the perimeter that your ingress rules or access levels permit can still call the API and receive its responses, including `runSession` responses. Other Google Cloud resources CX Agent Studio interacts with (DLP redaction templates, BigQuery for conversation exporting, and Data Stores) are in your control and must be available under the same VPC-SC perimeter as the agent application.

## Signature / Usage

### Service perimeter creation

When you create a service perimeter, include both CX Agent Studio (`ces.googleapis.com`) and CX Insights (`contactcenterinsights.googleapis.com`) as protected services. Include any services that you want to restrict (for example, `storage.googleapis.com`, `bigquery.googleapis.com`) under the **Restricted services** pane. For optional dependencies, see the VPC Service Controls documentation for Integration Connectors.

### Private connectivity to the CX Agent Studio API

To call `ces.googleapis.com` without the public internet, use Private Google Access or Private Service Connect from a VPC network or an on-premises network connected by Cloud VPN or Cloud Interconnect. There is no separate private base URL; DNS and routing direct traffic.

- Prefer `restricted.googleapis.com` (`199.36.153.4/30`, `2600:2d00:0002:1000::/56`) or a Private Service Connect endpoint with the `vpc-sc` bundle. `private.googleapis.com` (`199.36.153.8/30`, `2600:2d00:0002:2000::/56`) or the `all-apis` bundle also reaches APIs that VPC Service Controls doesn't support, which gives less exfiltration protection.
- Multi-regional endpoints (`ces.us.rep.googleapis.com`, `ces.eu.rep.googleapis.com`) aren't reachable through those VIPs or global bundles. Create a Private Service Connect endpoint for regional and multi-regional Google APIs and a private DNS zone for the hostname (needed even with a `*.googleapis.com` wildcard record); enable global access for clients in other regions or hybrid networks. VPC Service Controls still applies.
- Protecting `bigquery.googleapis.com` also protects the BigQuery Storage API used to stream conversation logs.

### Service Directory for private network access

CX Agent Studio integrates with Service Directory private network access, so it can connect to OpenAPI tools targets inside your VPC network. This keeps traffic within the Google Cloud network and enforces IAM and VPC Service Controls. If you use load balancing within the perimeter, read the load balancing details in the Private network access overview.

To set up a tool targeting a private network:

1. Follow the Service Directory private network configuration to configure your VPC network and Service Directory endpoint.
2. Verify that the Customer Engagement Suite service agent exists for your agent project: `service-AGENT_PROJECT_NUMBER@gcp-sa-ces.iam.gserviceaccount.com` (`AGENT_PROJECT_NUMBER` is the project number of your agent project). Enabling `ces.googleapis.com` with the gcloud CLI, the API or Terraform doesn't create it automatically; if it doesn't exist (for example before you create an agent in the console), create it (`AGENT_PROJECT_ID` is your agent project's ID):

```bash
gcloud beta services identity create \
    --service=ces.googleapis.com \
    --project=AGENT_PROJECT_ID
```

3. Grant these roles to the service agent:
   - Service Directory Viewer (`roles/servicedirectory.viewer`) on the project that hosts the Service Directory service, and also on the agent project if the agent is in a separate project.
   - Private Service Connect Authorized Service (`roles/servicedirectory.pscAuthorizedService`) on the project that owns the VPC network (with Shared VPC, the host project).

   If the VPC network is in a different project from the Service Directory service, the principal that creates the Service Directory endpoint (not the service agent) needs Service Directory Network Attacher (`roles/servicedirectory.networkAttacher`) on the network project (or Shared VPC host project) before it creates the endpoint.
4. Provide the Service Directory service along with the URL and optional authentication information when creating the tool (a field in the tool's advanced settings).

The official docs give no command for the grants in step 3; the commands below use the `gcloud projects add-iam-policy-binding` form from the CX Insights export page. `SERVICE_DIRECTORY_PROJECT` is the project that hosts the Service Directory service and `VPC_NETWORK_PROJECT` the project that owns the VPC network (`--role` takes one role name, so there is one command per role).

Adapted (not in the official docs): in the borrowed `gcloud projects add-iam-policy-binding RECEIVER_PROJECT --member=serviceAccount:service-PROJECT_NUMBER@gcp-sa-contactcenterinsights.iam.gserviceaccount.com --role=roles/bigquery.admin`, the project, member and role are replaced with this page's values: the two projects above, the Customer Engagement Suite service agent and the two roles of step 3. Each command also adds `--condition=None`, so the binding is added without a condition.

```bash
gcloud projects add-iam-policy-binding SERVICE_DIRECTORY_PROJECT \
    --member=serviceAccount:service-AGENT_PROJECT_NUMBER@gcp-sa-ces.iam.gserviceaccount.com \
    --role=roles/servicedirectory.viewer \
    --condition=None
gcloud projects add-iam-policy-binding VPC_NETWORK_PROJECT \
    --member=serviceAccount:service-AGENT_PROJECT_NUMBER@gcp-sa-ces.iam.gserviceaccount.com \
    --role=roles/servicedirectory.pscAuthorizedService \
    --condition=None
```

If the agent application is in a different project from the Service Directory service, also run the first command with the agent project in place of `SERVICE_DIRECTORY_PROJECT`.

### Allow external endpoints with Allowed origins

With VPC Service Controls enabled, tools and callbacks that call external HTTP or HTTPS URLs without Service Directory are blocked with a `403` error unless you add each external origin (including external OAuth token endpoints) to **Allowed origins** for the project and location.

- Viewing and updating Allowed origins needs the Gemini for customer experience Security Settings Editor role (`roles/ces.securitySettingsEditor`), or a custom role with `ces.securitySettings.get` and `ces.securitySettings.update` (both also in `roles/ces.admin`).
- Enter exact origins (scheme, domain, optional port, for example `https://api.example.com` or `https://api.example.com:8443`), with no paths, trailing slashes or wildcards.
- Set them in the console (project location settings) or with `projects.locations.updateSecuritySettings` (`endpointControlPolicy.allowedOrigins` of `SecuritySettings`).
- A blocked request gets `403 Forbidden` from CX Agent Studio and writes no `VpcServiceControlAuditMetadata` entry; check the tool call error response or application logs instead of VPC Service Controls audit logs.
- Changes can take up to 9 minutes to take effect (cached settings expire after 3 minutes of inactivity or at most 9 minutes under continuous traffic).

To troubleshoot, set up a private uptime check to verify the Service Directory configuration.

## Notes

### Limitations

- "Tools and callbacks can't send requests to arbitrary HTTP or HTTPS endpoints when VPC Service Controls is enabled, as this may risk exfiltrating data outside the VPC Service Controls perimeter." To allow outbound requests, configure Service Directory for private VPC targets or add external domains to Allowed origins. The Service Directory section describes connections from OpenAPI tools only: CX Agent Studio "can connect to OpenAPI tools targets inside your VPC network".
- Callbacks: the Callbacks page says "Callbacks can't directly access private IP addresses or resolve private DNS domains, even if Service Directory is configured." and "Code in the sandbox can only access publicly available internet endpoints using the pre-injected `ces_requests` client." (https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/callback, retrieved 2026-12-24).
- Audio recordings cannot be written to Cloud Storage buckets outside the perimeter.
- Conversations cannot be written to BigQuery datasets outside the perimeter.
- Sensitive Data Protection redaction templates outside the perimeter cause failures in redacting conversation contents.
- OpenAPI tools cannot reference authentication keys using secrets that are outside the perimeter.
- Datastore tools that specify a data store outside the perimeter fail to execute.
- Flow-based agents that specify an agent resource outside the perimeter fail when called.
- Importing an agent application from, or exporting one to, a Cloud Storage bucket outside the perimeter fails.

### Other

- Adapted from the official docs: the `gcloud projects add-iam-policy-binding` command form is taken from https://docs.cloud.google.com/gemini-enterprise-cx/insights/export, where it grants `roles/bigquery.admin` to `service-PROJECT_NUMBER@gcp-sa-contactcenterinsights.iam.gserviceaccount.com`; the project, member and role were replaced with this page's values (`service-AGENT_PROJECT_NUMBER@gcp-sa-ces.iam.gserviceaccount.com`, `roles/servicedirectory.viewer`, `roles/servicedirectory.pscAuthorizedService`). Both role IDs are listed in the IAM roles reference for Service Directory (https://docs.cloud.google.com/iam/docs/roles-permissions/servicedirectory, retrieved 2026-11-14).
- Adapted from the official docs: both commands add `--condition=None`, which the borrowed command does not have. gcloud 593.0.0 help (`gcloud projects add-iam-policy-binding`, `--condition`): "When the condition is explicitly specified as None (--condition=None), a binding without a condition is added."
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/vpc-service-controls (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/vpc-service-controls/docs/overview (default denial and ingress rules / access levels; retrieved 2026-11-18; CC BY 4.0, code samples Apache 2.0)

## Related

- [access-control.md](./access-control.md)
- [cmek.md](./cmek.md)
- [api-access.md](./api-access.md)
