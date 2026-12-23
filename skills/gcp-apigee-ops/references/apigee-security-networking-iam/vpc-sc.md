---
source: https://docs.cloud.google.com/apigee/docs/api-platform/security/vpc-sc
---

# VPC Service Controls with Apigee

Applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). Apigee integrates with VPC Service Controls so that a service perimeter isolates the project and its associated runtime and helps prevent data exfiltration. VPC Service Controls are not supported for the non-VPC peering Apigee setup.

## Signature / Usage

### Set up VPC Service Controls with Apigee

Enable VPC Service Controls for the peered connection from your network to Apigee (can be run multiple times for more than one project), then create and configure a perimeter:

```bash
gcloud services vpc-peerings enable-vpc-service-controls \
  --network=SHARED_VPC_NETWORK --project=PROJECT_ID
```

`SHARED_VPC_NETWORK` is the name of your shared VPC network. `PROJECT_ID` is the project hosting the shared VPC network, not the project used to create the Apigee organization. For Apigee and Apigee hybrid, Google recommends securing all services in the perimeter, including the Apigee API.

### Apigee hybrid additional steps

1. Set up private IP addresses for hybrid network hosts (private connectivity to Google APIs: routes, firewall rules and DNS entries).
2. Secure these services in the perimeter in addition to those for Apigee: Anthos Service Mesh, Cloud Monitoring (Stackdriver), Google Kubernetes Engine (if you run on GKE), Google Container Registry (if it is your local repository).
3. Copy the signed Apigee images into a private repository inside the perimeter, tag and push them, and update the image URLs in the overrides file (components `ao`, `authz`, `cassandra`, `connectAgent`, `installer`, `kubeRBACProxy`, `logger`, `mart`, `metrics`, `runtime`, `synchronizer`, `udca`, `watcher`).
4. Apply the configuration to the cluster.

### Grant integrated portals access to the perimeter

Prerequisite: enable the Access Context Manager API. Find the Apigee service account email (`service-GCP_PROJECT_NUMBER@gcp-sa-apigee.iam.gserviceaccount.com`) and the VPC-SC policy ID:

```bash
gcloud projects list
```

```bash
gcloud iam service-accounts list --project GCP_PROJECT_ID
```

```bash
gcloud access-context-manager policies list --organization=organizations/GCP_ORG_ID
```

Create a conditions file (any name, `*.yaml` extension) with a `members` section; an access level section is not needed:

Adapted (not in the official docs): the member is written `serviceAccount:service-GCP_PROJECT_NUMBER@gcp-sa-apigee.iam.gserviceaccount.com`; the source's example puts literal backticks around the project number (`service-`8675309`@...`), which would become part of the value.

```yaml
- members:
  - serviceAccount:service-GCP_PROJECT_NUMBER@gcp-sa-apigee.iam.gserviceaccount.com
```

Create the access level and add it to the perimeter (`PERIMETER_ID` is the service perimeter to update, `POLICY_ID` the access policy that contains it):

```bash
gcloud access-context-manager levels create ACCESS_LEVEL_ID \
  --title ACCESS_LEVEL_TITLE \
  --basic-level-spec PATH/TO/CONDITIONS_FILE.yaml \
  --policy=POLICY_ID
```

Adapted (not in the official docs): the perimeter positional argument is `PERIMETER_ID` instead of `POLICY_ID`; `--policy` still takes the access policy ID.

```bash
gcloud access-context-manager perimeters update PERIMETER_ID \
  --add-access-levels=ACCESS_LEVEL_ID \
  --policy=POLICY_ID
```

### Check whether a Private Service Connect peer project is affected (from February 23, 2027)

List the peer projects: for inbound connections, the `consumerAcceptList` of each instance (without your Apigee project and the Google-managed tenant project of your organization, which `serviceAttachment` names); for outbound connections, the `PROJECT` part of each endpoint attachment's `serviceAttachment`. Each list call returns up to 25 items; follow `nextPageToken`.

```bash
curl -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    "https://apigee.googleapis.com/v1/organizations/ORG_NAME/instances"
```

```bash
curl -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    "https://apigee.googleapis.com/v1/organizations/ORG_NAME/endpointAttachments"
```

Replace a Google-managed tenant project with the project that owns it (in perimeters, bridges and rules too). Then get the project numbers and find the perimeter of each project:

```bash
gcloud projects describe PROJECT_ID --format="value(projectNumber)"
```

```bash
gcloud access-context-manager perimeters list \
    --policy=POLICY_ID --format=list
```

```bash
gcloud access-context-manager perimeters describe PERIMETER_ID \
    --policy=POLICY_ID
```

In the `status` section, which is the enforced configuration, check whether `restrictedServices` includes `apigee.googleapis.com`, and note the projects and folders in `resources`. A perimeter with `perimeterType: PERIMETER_TYPE_BRIDGE` is a perimeter bridge and has an empty `restrictedServices` field: whether `apigee.googleapis.com` is restricted for a project depends only on the regular perimeter that the project belongs to. To find the perimeter that applies to a project, including through a folder:

```bash
gcloud access-context-manager lookup-configured-perimeter \
    --resource=projects/PROJECT_NUMBER
```

No action is needed for a peer project if neither project is in a perimeter that restricts `apigee.googleapis.com`, or both are in the same perimeter (directly or through a folder). Otherwise the perimeters must allow the access below; the *caller* is the identity and client that calls the affected operation.

## Options / Props

### Required access between the projects

| Perimeters that restrict `apigee.googleapis.com` | Required access |
|---|---|
| Only the perimeter of your Apigee project | An egress rule in that perimeter that allows `apigee.googleapis.com` to the peer project. If the peer project is in a perimeter that doesn't restrict `apigee.googleapis.com`, a perimeter bridge that contains both projects also works. |
| Only the perimeter of the peer project | An egress rule in the peer project's perimeter that allows `apigee.googleapis.com` to your Apigee project. If your Apigee project is in a perimeter that doesn't restrict `apigee.googleapis.com`, a perimeter bridge that contains both projects also works. If the caller is outside the peer project's perimeter, you also need an ingress rule or an access level in that perimeter that allows the caller. |
| Both perimeters, when the two projects are in different perimeters | An egress rule in each perimeter that allows `apigee.googleapis.com` to the other project, or a perimeter bridge that contains both projects. If the caller is outside the peer project's perimeter, you also need an ingress rule or an access level in that perimeter that allows the caller. |

An ingress rule alone doesn't allow this access.

### Private Service Connect operations affected from February 23, 2027

| Operation | Peer project |
|---|---|
| `organizations.instances.create` / `organizations.instances.patch`, when the request sets the consumer accept list | The projects in the consumer accept list |
| `organizations.endpointAttachments.create` | The project that owns the target service attachment |

### Hybrid image component to repository mapping

| Component (in overrides file) | Image URL |
|---|---|
| `ao` | `your_private_repo/apigee-operators` |
| `authz` | `your_private_repo/apigee-authn-authz` |
| `connectAgent` | `your_private_repo/apigee-connect-agent` |
| `installer` | `your_private_repo/apigee-installer` |
| `kubeRBACProxy` | `your_private_repo/apigee-kube-rbac-proxy` |
| `logger` | `your_private_repo/apigee-stackdriver-logging-agent` |
| `mart` | `your_private_repo/apigee-mart-server` |
| `runtime` | `your_private_repo/apigee-runtime` |
| `synchronizer` | `your_private_repo/apigee-synchronizer` |
| `watcher` | `your_private_repo/apigee-watcher` |

The `cassandra`, `metrics` and `udca` components each have several image URLs (`apigee-hybrid-cassandra`, `apigee-hybrid-cassandra-client`, `apigee-cassandra-backup-utility`, `apigee-prom-prometheus`, `apigee-stackdriver-prometheus-sidecar`, `apigee-udca`, `apigee-stackdriver-logging-agent`); see the source for the sub-keys.

## Notes

- With VPC Service Controls enabled, internet access is disabled: the Apigee runtime no longer reaches any public internet target. Route traffic to your VPC with custom routes.
- Both the Google Cloud project and its associated runtime are inside the project's perimeter.
- From February 23, 2027, Apigee evaluates the Private Service Connect peer project as an additional protected resource on the operations in the table above. The check applies in both directions: if either project is in a perimeter that restricts `apigee.googleapis.com` and that perimeter does not allow access to the other project, those operations return `PERMISSION_DENIED`, even when your Apigee project is not in any perimeter. API traffic and existing Private Service Connect connections and endpoint attachments are not affected.
- Ways to allow the access: put both projects in the same perimeter (same trust boundary and organization; a project can be in only one regular perimeter), connect them with a perimeter bridge (where the table lists it), add only the ingress and egress rules that the table lists for your topology, or remove the cross-perimeter reference (the project in the consumer accept list, or the endpoint attachment). Projects in different organizations cannot share a perimeter or a bridge. A restriction that exists only in the dry run configuration does not fail the operations yet.
- With `networkEgressRestricted` set on the organization, the runtime reaches Google APIs only through the `restricted.googleapis.com` virtual IP addresses, which do not serve regional or multi-regional endpoints (`SERVICE.LOCATION.rep.googleapis.com`). The `SanitizeUserPrompt` and `SanitizeModelResponse` policies, and other policies or targets that call such endpoints, are not supported while egress is restricted; with data residency, the `OPEN_TELEMETRY_CLOUD_TRACE` exporter cannot export traces either.
- Permissive: granting an access level to integrated portals does not put them inside the perimeter, lets them be accessed from outside it, and allows VPC-SC protected Apigee data (such as application data) to be exposed to portal users outside the perimeter. Without an access level, integrated portals are unavailable for VPC-SC-enabled organizations. Drupal-based portals are not supported for granting access and must be deployed inside the perimeter.
- Troubleshooting from the source: use the Google Cloud organization ID, not the Apigee organization ID, when listing policies; some commands need elevated permissions (for example project owner to read service account details); the policy ID is the perimeter ID (the `NAME` column), in the source's words; `gcloud` takes the perimeter and the access policy as separate values (see the correction below).
- Source inconsistency: the hybrid image examples in the source use version `1.3.3` (links to `hybrid/v1.3`) and Container Registry (`us.gcr.io`); this is old material, so check the current hybrid version before using it. The `docker pull` / `docker tag` / `docker push` blocks are left out here, and the source's push list contains an extra duplicated line and entries without a `:` before the version.
- Corrected from the official docs: the source's terminology note says "The term *policy* in this context is synonymous with *perimeter*" and passes `POLICY_ID` both as the positional argument and as `--policy` of `gcloud access-context-manager perimeters update`. The gcloud 593.0.0 help for that command describes the positional `PERIMETER` as "ID of the perimeter or fully qualified identifier for the perimeter." and `--policy=POLICY` as "The ID of the access policy."; the positional argument is written `PERIMETER_ID`.
- Corrected from the official docs: the source's conditions file writes the member as ``serviceAccount:service-`8675309`@gcp-sa-apigee.iam.gserviceaccount.com``, with backticks that are a rendering artifact of the project number; the page's own service account format is `service-GCP_PROJECT_NUMBER@gcp-sa-apigee.iam.gserviceaccount.com`, which is used.
- Shut down: the hybrid step names "Google Container Registry (if it is your local repository)". "Container Registry is deprecated. Effective March 18, 2025, Container Registry is shut down and writing images to Container Registry is unavailable." (https://docs.cloud.google.com/artifact-registry/docs/transition/transition-from-gcr). Its successor is Artifact Registry (`gcp-devops`). The step is kept as the source writes it.
- Deprecated: the hybrid step that names Anthos Service Mesh is kept as the source writes it. Anthos Service Mesh is now Cloud Service Mesh (see `gcp-gke`), and the Apigee hybrid release notes list "Support for customer-installed Anthos Service Mesh deprecated" for hybrid v1.9.0 (https://docs.cloud.google.com/apigee/docs/hybrid/release-notes, retrieved 2026-11-30).
- The source also shows sample `gcloud` output and a service account `describe` check.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/security/vpc-sc (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- VPC Service Controls and Access Context Manager are owned by `gcp-security`; Private Service Connect by `gcp-networking`.

## Related

- [northbound-networking-psc.md](./northbound-networking-psc.md)
- [encryption-keys.md](./encryption-keys.md)
- [shared-vpcs.md](./shared-vpcs.md)
