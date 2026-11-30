---
source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/one-click
---

# Enable required APIs and provision with one click

This page merges two short console steps: enabling the APIs that Apigee needs, and provisioning a new Apigee Pay-as-you-go organization with one click and smart default settings. It applies to **Apigee**, but not to **Apigee hybrid**. Apigee Edge is documented separately.

## Signature / Usage

### Enable the required APIs

In the first console step the page lists the APIs that must be enabled to provision and use Apigee; a green check mark appears next to those already enabled. Click **Enable APIs** to enable the rest; a blue check mark appears next to **Enable required APIs** on success. It may take a few moments.

If an API is not enabled, creating the organization returns an error such as the following (copied from the installation troubleshooting page; the project number and the staging API name are the source's example).

```text
Apigee API (staging) has not been used in project 59387731598 before or it is disabled.
Enable it by visiting https://console.developers.google.com/apis/api/staging-apigee.sandbox.googleapis.com/overview?project=59387731598 then retry.
If you enabled this API recently, wait a few minutes for the action to propagate to our systems and retry.
```

### Provision with one click

1. Review the prerequisites and the console "get started" topics, and make sure a VPC network is available in the project.
2. Open the **Welcome to Apigee API management** page in the Google Cloud console and click **Set up with defaults**.
3. Monitor the **Provisioning Apigee** page. Once the required APIs show **Enabled** you can leave the page; a notification appears when provisioning completes, then the **Apigee Dashboard** page displays.

The source also shows the Console links and screenshots.

## Options / Props

### APIs that must be enabled

| API Name | Location | Description |
|---|---|---|
| Apigee | `apigee.googleapis.com` | Provides communications between your project and other services and Cloud APIs. |
| API hub | `apihub.googleapis.com` | Used to manage your API hub instance. |
| Service Networking | `servicenetworking.googleapis.com` | Enables your managed services on internal IP addresses to connect to service consumers. |
| Compute Engine | `compute.googleapis.com` | Used for managing your Apigee runtime. |
| Cloud Key Management Service (KMS) | `cloudkms.googleapis.com` | Manages keys and performs cryptographic operations for direct use by other Cloud resources. |

### What "Set up with defaults" creates

| Resource | Kind | Details |
|---|---|---|
| Required APIs | Enabled | Apigee API, API Hub API, Compute Engine API, Cloud Key Management Service (KMS) API, Service Networking API. |
| Default networking | Configurable | Uses the default authorized network and subnetwork in your Google Cloud project and automatically allocates IP ranges for network peering and runtime IPs. |
| Google-managed domain | Configurable | Includes the `nip.io` wildcard DNS service and a Google-managed SSL certificate. |
| Google-managed encryption key | Permanent | Encryption keys for runtime database and runtime disk encryption. |
| API hub instance | Permanent | Created in the same project and region as your Apigee organization. |

## Notes

- Provisioning may take up to **one hour**.
- The Google-managed encryption key is permanent: "you cannot go back and change the encryption key selections. Apigee does not support updating the encryption key selections after provisioning is complete." You cannot change to Customer-managed encryption later.
- If you need API hub with customer-managed encryption keys, you must delete the auto-provisioned API hub instance and create a new API hub instance in the same project and region as your Apigee organization. Deleting resources is destructive; try it in a disposable project first.
- Troubleshooting: the one-click error appears if there is no available VPC network in the project, or if your Google Cloud organization has a policy restricting resource creation in the region used for Apigee provisioning. Click **Customize your setup** to customize the required resources.
- Required permissions: a predefined Apigee provisioner role or the API enablement permissions listed in the Apigee permissions page.
- Snippet taken from https://docs.cloud.google.com/apigee/docs/api-platform/get-started/troubleshooting-install
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/one-click (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/enable-apis (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [configure-service-networking.md](./configure-service-networking.md)
- [terraform-overview.md](./terraform-overview.md)
- [troubleshooting-install.md](./troubleshooting-install.md)
