---
source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/permissions
---

# Permissions required to provision Apigee

Google Cloud IAM roles and permissions needed to provision Apigee: predefined roles (sufficient but broader than needed) or a custom role built from the least-privilege permission lists below. Applies to Apigee, but not to Apigee hybrid; Apigee Edge is documented separately. The owner of the Google Cloud project already has permission for all basic provisioning steps; Shared VPC needs extra permissions in the Shared VPC project.

## Signature / Usage

### List the Apigee organizations your credentials can access

```bash
gcloud apigee organizations list
```

### Granting access

- Predefined role: in the Cloud console go to IAM & Admin > IAM, click **Grant access**, enter the principal, select a role such as `Apigee Organization Admin`, and save.
- Custom role: in IAM & Admin > Roles click **Create role**, add permissions from the tables below (paste a permission such as `apigee.environments.create` into the filter, or search a partial string such as `apigee.environments` and select several), then **Create**.
- Shared VPC: a user with administrative privileges in the Shared VPC project must peer the Shared VPC project with Apigee before the service networking and access routing steps. The Apigee admin then needs `compute.projects.get` in the project where Apigee is installed and the Compute Network User role (`compute.networkUser`) in the Shared VPC host project.

## Options / Props

### Predefined roles

| Role | Required for steps | Account type | Purpose |
|---|---|---|---|
| Apigee Organization Admin `apigee.admin` | Start Apigee provisioning; create an organization; create an environment; create an Apigee instance | Paid and eval | Full access to all Apigee resource features |
| Service Usage Admin `serviceusage.serviceUsageAdmin` | Enable APIs | Paid and eval | Enable, disable, and inspect service states, inspect operations, consume quota and billing for a consumer project |
| Cloud KMS Admin `cloudkms.admin` | Create an organization; configure a runtime instance | Paid only | Creating Cloud KMS keys and keyrings |
| Compute Admin `compute.admin` | Create an organization; configure a runtime instance; configure service networking; configure access routing (external HTTPS load balancer) | Paid and eval | Listing Compute regions, setting up service networking, creating the external HTTPS load balancer |

### Custom role permissions

| Step | Permissions | Account type |
|---|---|---|
| UI-based Apigee management (all users managing an organization through the Apigee UI) | `apigee.projectorganizations.get` | Paid and eval |
| Start provisioning | `apigee.entitlements.get` `apigee.environments.create` `apigee.environments.get` `apigee.environments.list` `apigee.envgroups.create` `apigee.envgroups.get` `apigee.envgroups.list` `apigee.envgroups.update` `apigee.envgroupattachments.create` `apigee.envgroupattachments.list` `apigee.instances.create` `apigee.instances.get` `apigee.instances.list` `apigee.instanceattachments.create` `apigee.instanceattachments.get` `apigee.instanceattachments.list` `apigee.operations.get` `apigee.operations.list` `apigee.organizations.create` `apigee.organizations.get` `apigee.organizations.update` `apigee.projectorganizations.get` `apigee.projects.update` `apigee.setupcontexts.get` `apigee.setupcontexts.update` | Paid and eval |
| Enable APIs | `serviceusage.services.get` `serviceusage.services.list` `serviceusage.services.enable` | Paid and eval |
| Organization creation, analytics hosting location (paid) | `compute.regions.list` | Paid only |
| Organization creation, select runtime database encryption key | `cloudkms.cryptoKeys.list` `cloudkms.locations.list` `cloudkms.keyRings.list` | Paid only |
| Organization creation, create runtime database encryption key | `cloudkms.cryptoKeys.create` `cloudkms.keyRings.create` | Paid only |
| Organization creation, grant the Apigee service account use of an encryption key | `cloudkms.cryptoKeys.getIamPolicy` `cloudkms.cryptoKeys.setIamPolicy` | Paid only |
| Organization creation, select analytics and runtime hosting regions (eval) | `compute.regions.list` | Eval organizations only |
| Service networking | `compute.globalAddresses.createInternal` `compute.globalAddresses.get` `compute.globalAddresses.list` `compute.globalAddresses.use` `compute.networks.get` `compute.networks.list` `compute.networks.use` `compute.projects.get` `servicenetworking.operations.get` `servicenetworking.services.addPeering` `servicenetworking.services.get` | Paid and eval |
| Runtime instance, select runtime hosting location | `compute.regions.list` | Paid only |
| Runtime instance, select runtime disk encryption key | `cloudkms.cryptoKeys.list` `cloudkms.locations.list` `cloudkms.keyRings.list` | Paid only |
| Runtime instance, create runtime disk encryption key | `cloudkms.cryptoKeys.create` `cloudkms.keyRings.create` | Paid only |
| Runtime instance, grant the Apigee service account use of an encryption key | `cloudkms.cryptoKeys.getIamPolicy` `cloudkms.cryptoKeys.setIamPolicy` | Paid only |
| Access routing (basic) | `compute.autoscalers.create` `compute.backendServices.create` `compute.backendServices.use` `compute.disks.create` `compute.globalAddresses.create` `compute.globalAddresses.get` `compute.globalAddresses.list` `compute.globalAddresses.use` `compute.globalForwardingRules.create` `compute.globalOperations.get` `compute.firewalls.create` `compute.firewalls.get` `compute.healthChecks.create` `compute.healthChecks.useReadOnly` `compute.images.get` `compute.images.useReadOnly` `compute.instances.create` `compute.instances.setMetadata` `compute.instanceGroups.use` `compute.instanceGroupManagers.create` `compute.instanceGroupManagers.use` `compute.instanceTemplates.get` `compute.instanceTemplates.create` `compute.instanceTemplates.useReadOnly` `compute.networks.get` `compute.networks.list` `compute.networks.updatePolicy` `compute.networks.use` `compute.regionOperations.get` `compute.regionNetworkEndpointGroups.create` `compute.regionNetworkEndpointGroups.delete` `compute.regionNetworkEndpointGroups.use` `compute.sslCertificates.create` `compute.sslCertificates.get` `compute.subnetworks.get` `compute.subnetworks.list` `compute.subnetworks.setPrivateIpGoogleAccess` `compute.subnetworks.use` `compute.targetHttpsProxies.create` `compute.targetHttpsProxies.use` `compute.urlMaps.create` `compute.urlMaps.use` | Paid and eval |

### Shared VPC permissions

| Step | Permission or role | Where |
|---|---|---|
| Service networking | `compute.projects.get` | In the project where Apigee is installed; lets the admin view the Shared VPC host project ID |
| Service networking | Compute Network User role (`compute.networkUser`) | In the Shared VPC host project; lets the admin view and select the Shared VPC network in the Apigee provisioning UI |
| Access routing | `compute.networkUser` role | In the Shared VPC project |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/permissions (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/apigee/organizations/list (gcloud 593.0.0 help); the source page has no code.
- Predefined roles may give the Apigee administrator more permissions than needed (`roles/*.admin` style roles such as Compute Admin and Cloud KMS Admin are broad); use a custom role for least privilege.
- The source also shows the Console click paths for adding users and creating custom roles.
- IAM in general, Service Usage, and Shared VPC: `gcp-foundation` and `gcp-networking`; Cloud KMS keys: `gcp-security`; Apigee roles for day-to-day administration: `gcp-apigee-ops`.

## Related

- [provisioning-overview.md](./provisioning-overview.md)
- [eval-organizations.md](./eval-organizations.md)
