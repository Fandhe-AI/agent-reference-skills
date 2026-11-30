---
source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/drz-concepts
---

# Data residency for Apigee

Data residency lets you specify the geographic locations (regions) where Apigee data is stored (at rest), processed (in use) and transmitted (in transit). You enable it when provisioning an Apigee organization. "Advanced data residency" covers data that is processed or transmitted in addition to stored. Apigee has achieved FedRAMP High authorization for organizations with data residency enabled.

## Signature / Usage

### Regional endpoint for data residency at rest only

The endpoint is `CONTROL_PLANE_LOCATION-apigee.googleapis.com`. Example for the United States (the source writes the trailing `...` as an elision):

```text
curl "https://us-apigee.googleapis.com/v1/organizations?parent=projects/PROJECT_ID" ...
```

### Regional endpoint for advanced data residency

The endpoint is `apigee.CONTROL_PLANE_LOCATION.rep.googleapis.com`:

```text
curl "https://apigee.us.rep.googleapis.com/v1/organizations?parent=projects/PROJECT_ID" ...
```

## Options / Props

### Advanced data residency process

| Create Assured Workloads | Provision your organization | Use Apigee |
|---|---|---|
| A Google Cloud admin creates an Assured Workloads folder and applies a control package, which sets the control plane location and the organization policy constraints that enforce regional data boundaries. | The Apigee organization admin provisions the paid organization using the location-based jurisdictional console (UI) or the regional endpoint (APIs). | Users use the jurisdictional console or the regional endpoint. |

### Supported and not supported with data residency

| Feature | Support |
|---|---|
| Apigee organizations (Subscription or Pay-as-you-go) | Supported |
| Apigee hybrid | Supported for data residency at rest only; not for advanced data residency |
| Operations anomalies (non-hybrid Subscription organizations) | Supported |
| Monetization, API analytics, Advanced API Security, Apigee API hub | Supported |
| Data collectors | Supported for Subscription and Pay-as-you-go organizations and hybrid versions 1.14.0 and later (at rest only) |
| Data Studio Integration | Not supported |
| Preview or Beta features, such as Shadow API Discovery | Not supported |
| Eval organizations | Not supported |
| Integrated portals | Not supported |
| Apigee Adapter for Envoy | Not supported |
| End-user analysis features (Devices dashboard, Geomap dashboard) | Not supported with advanced data residency |
| Developer analysis features (Developer engagement dashboard, Traffic composition dashboard) | Not supported with advanced data residency |

### How to choose the region

| Requirement | How |
|---|---|
| Data residency at rest only | When provisioning, the Apigee admin sets the control plane location to the required region (for example `us`). |
| Advanced data residency (in use and in transit) | When creating the Assured Workloads folder, the Google Cloud admin selects a control package; during provisioning the control plane location is set automatically and other locations are filtered. |

### Regional endpoints for advanced data residency

| Location | Regional endpoint |
|---|---|
| United States (US) | `apigee.us.rep.googleapis.com` |
| European Union (EU) | `apigee.eu.rep.googleapis.com` |
| India (IN) | `apigee.in.rep.googleapis.com` |

### FedRAMP High scope (data residency enabled, Subscription or Pay-as-you-go)

| In scope | Not in scope |
|---|---|
| The regionalized organization's control plane, runtime plane and analytics; the regionalized Apigee hybrid organization's control plane and analytics | API analytics; Advanced API Security; Integrated portals; Apigee evaluation organizations; Apigee data collectors |

### Apigee hybrid

| Item | Detail |
|---|---|
| Availability | New hybrid installations can use data residency starting with hybrid version 1.12. |
| Hybrid 1.14.0 and later | With data residency enabled: Advanced API Security, Apigee API analytics and the Debug tool are supported. |

## Notes

- You can't enable data residency for an Apigee organization that is already provisioned. By default the control plane is a global entity unless you select data residency at creation. Once you select data residency and the control plane location, it can't be changed; for a different location you need a new Google Cloud project.
- Organization admins must inform users about the data residency configuration and set the location organization policy.
- Hybrid: advanced data residency is not supported; hybrid with data residency at rest doesn't support distributed trace (see the Apigee known issues).
- During provisioning you must also specify a single region (for example `us-west1`) for services that run only in a single region, such as Analytics reports. All resources (runtime instance, CMEK, endpoint attachment) must be within the region specified; for control plane location `us` they must also be within the `us` region.
- Jurisdictional console: with advanced data residency you must use the jurisdictional console (for example `console.us.cloud.google.com`); with data residency at rest only you can use the global or jurisdictional console (the org must be in a supported location). It filters region selectors and PSC options so Apigee does not connect to a private target outside the permitted region.
- Resource location constraint (`constraints/gcp.resourceLocations`): without data residency it must be `global` or provisioning fails; with data residency it must not exclude the control plane data region. It applies to the control plane, consumer data, runtime, endpoints attachment and analytics.
- VPC Service Controls: with data residency at rest use `CONTROL_PLANE_LOCATION-apigee.googleapis.com`. At this time you can't use VPC Service Controls with advanced data residency; for it, the `apigee.CONTROL_PLANE_LOCATION.rep.googleapis.com` endpoint requires a private connection between Apigee and backend target services using Private Service Connect.
- By default Google Cloud encrypts data at rest; use CMEK for specific key requirements (see [cmek-concepts.md](./cmek-concepts.md)).
- Assured Workloads is covered by `gcp-security-compliance`; VPC Service Controls by `gcp-security`; Private Service Connect by `gcp-networking`.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/drz-concepts (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [drz-provision.md](./drz-provision.md)
- [cmek-concepts.md](./cmek-concepts.md)
- [configure-hosting.md](./configure-hosting.md)
