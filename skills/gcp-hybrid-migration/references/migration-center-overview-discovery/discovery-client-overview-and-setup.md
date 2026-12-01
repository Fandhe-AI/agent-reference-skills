---
source: https://docs.cloud.google.com/migration-center/docs/discovery-client-overview
---

# Discovery client: overview, collection methods, requirements and installation

The discovery client is an agentless application, installed on a single Windows machine, that automatically discovers physical servers and virtual machines (VMs), collects the metrics needed for a migration to Google Cloud, and (in connected mode) sends them to Migration Center for assessment. It can also run fully offline for environments with strict data privacy needs.

## Signature / Usage

### How data collection works

1. Download and install the discovery client on a machine that can access all the assets in your infrastructure.
2. Create the credentials required to access the other machines.
3. Provide a list of IP addresses that the discovery client uses to authenticate to and collect data from.
4. Let it run for some days to get a complete picture.
5. Review the collected data in Migration Center, where you continue with TCO and other reports.

### Install

1. Download `https://storage.googleapis.com/mc-release/mcdc/current/windows/mcdc.msi` on a Windows machine that can access the other machines.
2. Run the installer as a local administrator, accept the license agreement, follow the screen, and restart the machine at the end. A desktop shortcut appears.
3. At first start choose connected mode (**Log in to Migration Center**: sign in, enter the project name or ID, optionally upload a service account key, name the client, **Authorize**) or disconnected mode (**Continue without logging in**). To switch later, use the **Activate to add data** banner on the **Overview** tab.
4. To grant other users access, add them to the Windows group `MCDCUsers` from the **Computer Management** console and restart the VM.

### Service perimeter rule for discovery client collection

With a VPC Service Controls perimeter, the discovery client's service account needs an ingress rule (see [service-perimeter.md](./service-perimeter.md)). Replace `SERVICE_ACCOUNT` with the email of that service account and `PERIMETER_PROJECT_NUMBER` with the project number of the project inside the perimeter. The rule allows every Cloud Storage method (`method: "*"`) in the project to that account from any source; create it in dry-run mode first (`gcp-security`).

Adapted (not in the official docs): replaced the escaped quotes `\"*\"` with `"*"`; the backslashes are a Markdown-escape artifact in a YAML block. Moved `ingressTo` into the same list item as `ingressFrom`, because one IngressPolicy holds both stanzas. Removed the space after `serviceAccount:` (identities are strings of the form `serviceAccount:EMAIL`) and changed `projects/PROJECT_ID` to `projects/PERIMETER_PROJECT_NUMBER` (ingress resources take the project number).

```yaml
- ingressFrom:
    identities:
    - serviceAccount:SERVICE_ACCOUNT
    sources:
    - accessLevel: "*"
  ingressTo:
    operations:
    - serviceName: storage.googleapis.com
      methodSelectors:
      - method: "*"
    resources:
    - projects/PERIMETER_PROJECT_NUMBER
```

## Options / Props

### Collection methods

| Method | Description |
|---|---|
| Operating system collection | Linux and Windows servers: CPU, memory, disk space and performance data. |
| VMware vCenter inventory discovery | Lists all VM instances; OS type, storage, number of cores and other basic information; also performance data. |
| VMware vCenter guest discovery | Guest-level system, performance and network data using the VMware guest tools and the VMs' credentials. By default uses VMware Tools if installed, otherwise SSH or WMI. Without any guest credentials only inventory discovery runs. |

### Limitations

| Limitation |
|---|
| Can only be installed on Windows machines; use the `mcdc` CLI to run a discovery from Linux. |
| Can only scan Windows or Linux OS; AIX, Solaris, FreeBSD and other UNIX-like systems are not supported. |
| Does not support discovery and collection of database assets. |

### Hardware, OS and browser requirements

| Item | Requirement |
|---|---|
| Hardware, up to 10,000 servers | 2 CPU core, 12 GB RAM, 30 GB free space |
| Operating system | Windows Server 2016 or higher; Windows Desktop client version 10 or higher (64-bit) |
| Browser | Google Chrome: 2 latest versions; Microsoft Edge: 2 latest major versions |

### URLs to allow for upload to Migration Center

| URL |
|---|
| `https://accounts.google.com` |
| `https://console.cloud.google.com/` |
| `https://www.googleapis.com` |
| `https://cloudresourcemanager.googleapis.com` |
| `https://migrationcenter.googleapis.com` |
| `https://iam.googleapis.com` |
| `https://oauth2.googleapis.com` |
| `https://www.gstatic.com` |
| `https://fonts.gstatic.com` |

This is the source's list. It does not name `storage.googleapis.com` or `logging.googleapis.com`, although the service perimeter guide includes the Cloud Storage and Cloud Logging APIs for discovery client collection ([service-perimeter.md](./service-perimeter.md)) and registered clients send logs to Google Cloud ([discovery-client-management-and-security.md](./discovery-client-management-and-security.md)); with a strict egress allowlist, check whether the client also needs those endpoints (not confirmed).

### Firewall rules across non-routable security zones

| Protocol | Rule (discovery client IP as source) |
|---|---|
| Linux SSH | Allow TCP inbound port 22. |
| Windows WMI | Allow TCP inbound port 135 and TCP inbound dynamic ports 49152-65535 for Windows Server 2008 and later. |
| Bulk scan option | Allow ICMP echo requests. |

## Notes

- Corrected from the official docs: the source writes the identity as `- serviceAccount: SERVICE_ACCOUNT` and the resource as `- projects/PROJECT_ID`, with `PROJECT_ID` described as "the ID of the project inside the perimeter". In YAML `serviceAccount: SERVICE_ACCOUNT` is a mapping, but the Access Context Manager API (`accesscontextmanager.googleapis.com` v1) defines `IngressFrom.identities` as a list of strings ("A list of identities that are allowed access through [IngressPolicy]."), written `serviceAccount:EMAIL` as in `gcp-security`, and `IngressTo.resources` as resources "in the form `projects/{project_number}`, `folders/{folder_id}`, and `organizations/{organization_id}`". The examples write `- serviceAccount:SERVICE_ACCOUNT` and `- projects/PERIMETER_PROJECT_NUMBER`.
- Source: https://docs.cloud.google.com/migration-center/docs/discovery-client-overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migration-center/docs/collection-methods (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migration-center/docs/installation-requirements (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migration-center/docs/installation-process (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/migration-center/docs/service-perimeter
- Corrected from the official docs: the source writes `accessLevel: \"*\"` and `method: \"*\"`. In YAML a plain (unquoted) scalar has no escape sequences, so `\"*\"` is read as the five characters `\"*\"` rather than the wildcard `*` that the VPC Service Controls ingress rules use (https://docs.cloud.google.com/vpc-service-controls/docs/ingress-egress-rules, `accessLevel: "*"` allows any network origin); the backslashes look like an HTML-to-Markdown escape artifact, so the examples write `"*"`.
- This rule lets the named service account reach all methods of `storage.googleapis.com` in the project from any source (`accessLevel: "*"`).
- Corrected from the official docs: the source writes `- ingressTo:` as a separate list item after `- ingressFrom:`. The Access Context Manager API (`accesscontextmanager.googleapis.com` v1, `IngressPolicy`) says "IngressPolicies match requests based on `ingress_from` and `ingress_to` stanzas. For an ingress policy to match, both the `ingress_from` and `ingress_to` stanzas must be matched.", so the example puts both stanzas in one list item.
- Connected mode needs a connection to the Internet and is the recommended mode for most situations. Disconnected mode stores collected data locally; you can send it to Migration Center later.
- To upload data you need a Google Cloud project with Migration Center activated, the Cloud Resource Manager API enabled, and permission to create a service account. If you cannot create one, ask your organization administrator for a service account key with the `Migration Center discovery client` role.
- The local database is encrypted with the Windows Data Protection API. Resetting the Windows user password can cause the loss of all locally collected data.
- Multiple non-routable security zones: install the discovery client within each zone, domain or VLAN to avoid firewall changes. Behind a proxy, set up a proxy connection (see [discovery-client-management-and-security.md](./discovery-client-management-and-security.md)). A less powerful machine than required can reduce performance and capabilities.
- By default only the installing user and the VM administrators belong to `MCDCUsers`.
- Deprecated: "| Migration Center discovery client v5 (End of sale) | **July 30, 2024** | **June 30, 2025** | Migration Center discovery client v5 reached end of sale on July 30, 2024, and was shut down on June 30, 2025. |" (https://docs.cloud.google.com/migration-center/docs/deprecations.md.txt, retrieved 2026-11-30). The current installer URL (`current/windows/mcdc.msi`) is as written in the twin; the twin's step list links to the `version=v6` pages.
- The source also shows the Console steps for connecting a client and a decision between connected and disconnected mode.
- Distance: the service account and IAM roles in general are in `gcp-foundation`; VPC Service Controls is in `gcp-security`.

## Related

- [discovery-client-management-and-security.md](./discovery-client-management-and-security.md)
- [discovery-and-assessment.md](./discovery-and-assessment.md)
- [mcdc-cli-overview-requirements-download.md](./mcdc-cli-overview-requirements-download.md)
- [service-perimeter.md](./service-perimeter.md)
