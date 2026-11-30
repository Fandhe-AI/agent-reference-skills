---
source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/basic-concepts
---

# Apigee terminology

Basic Apigee terms: organization, environment, environment group, runtime instance, control plane and data residency terms, proxy and target endpoints. Applies to Apigee and Apigee hybrid; Apigee Edge is documented separately. The source points to the Apigee glossary for further terms.

## Signature / Usage

### List Apigee organizations and their paired Cloud Platform projects

```bash
gcloud apigee organizations list
```

## Options / Props

### Terms

| Term | Definition |
|---|---|
| analytics region | The physical location where analytics data is hosted when data residency is disabled. |
| API consumer data region | A single-region location that Apigee uses for service infrastructure when the control plane location is multi-region. Some Google Cloud services can run only in a single region, so Apigee needs to know in which region they should run. Relevant only when the control plane location selected during provisioning is multi-region. |
| API proxy | An interface between incoming requests and backend services. The proxy executes policies to process all incoming requests and outgoing responses from the backend. |
| control plane | Part of the infrastructure for configuration of API proxies/environments and underlying infrastructures that support Apigee functions (like analytics). It supervises and directs the behavior of the data plane and other Apigee functions. |
| control plane data | Any customer data handled directly or indirectly by the control plane: analytics data, API proxies, target servers, truststores and keystores, and anything else shared across runtimes. |
| control plane location | The physical location in which control plane data is stored. |
| data residency | Lets you specify the geographic locations (regions) where Apigee customer/PII data is stored and processed, to meet compliance and regulatory requirements. |
| deploy | You deploy an API proxy to an environment to make it accessible to clients, publicly or privately depending on your network configuration. |
| encryption key | Protects data; you can use a Google-managed or customer-managed (CMEK) encryption key. |
| environment | An isolated software execution context, within an organization, where you deploy API proxies. It can scale to meet the demands of the proxies deployed there; an organization can have multiple environments. |
| environment group | A group of Apigee environments with one or more hostnames. The hostname is part of the URL used to call API proxies deployed to any environment in the group. |
| Google Cloud projects | Let you create and use Google Cloud services. You need a Google Cloud project before you can create and provision an Apigee organization. |
| organization | A container for everything related to Apigee in your Google Cloud project (API proxies, services, and supporting resources), created during provisioning. An Apigee organization is not the same as a Google Cloud organization. |
| policy | A processing step executed by an API proxy; Apigee provides many pre-defined policies, for example to transform message formats or enforce access control. |
| provisioning | The process of installing and configuring Apigee. |
| proxy endpoint | Defines the way your API proxy interacts with client apps. You configure it with a basepath; the URL has the form `https://hostname/basepath/pathsuffixes`. |
| region | A specific geographical location where you can host your resources. |
| runtime database | The internal database where runtime data is stored: data related to API requests, data in the database, OAuth tokens, API keys, and so on. |
| runtime disk | The disk used by GKE nodes where runtime data is stored. |
| runtime instance | A deployment of the Apigee software, created during provisioning; more instances can be added later. Instances correspond to Google Cloud regions, and there can only be one runtime instance per Cloud region. |
| runtime plane | Part of the infrastructure for API creation, security, management, and operations. All API traffic passes through and is processed within the runtime plane. |
| target endpoint | Defines the way your API proxy interacts with your backend services: forwarding requests to the right backend, security settings, HTTP or HTTPS, and other connection settings. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/basic-concepts (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/apigee/organizations/list (gcloud 593.0.0 help); the source page has no code.
- The gcloud help states that Apigee organizations are distinct from Cloud Platform organizations and usually have a one-to-one relationship with Cloud Platform projects.
- `gcp-foundation` covers Google Cloud organizations, projects, and IAM in general.

## Related

- [organization-structure.md](./organization-structure.md)
- [environments-overview.md](./environments-overview.md)
- [api-proxies-concepts.md](./api-proxies-concepts.md)
