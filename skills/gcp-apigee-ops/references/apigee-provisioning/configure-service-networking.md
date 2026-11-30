---
source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/configure-service-networking
---

# Configure service networking (console provisioning)

In this step you configure Service Networking, which automates the private connectivity setup (using VPC Network Peering) between your network, Apigee, and Google Cloud services. It applies to **Apigee**, but not to **Apigee hybrid**. Apigee Edge is documented separately.

## Signature / Usage

### Choose the network and ranges

1. In **Authorized network**, select the `default` VPC network or an existing VPC network in the project (the list shows all VPC networks, including custom ones without peering connections; if the chosen network has no connection yet you are prompted to allocate a peering range). With Shared VPC you can select the shared network used to peer with Apigee.
2. If prompted, in **Allocated peering ranges** choose **Automatically allocate IP range** or select or create existing ranges.
3. In **Select runtime IP range** choose **Automatic (Recommended)** or **Custom**.
4. Click **Allocate and connect**, then **Next**.

The source also shows the Console click-by-click steps.

### Verify the peering connection

After the range exists, list the VPC peerings of the network. This command is taken from the installation troubleshooting page; `PROJECT_ID` is your Google Cloud project ID.

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud services vpc-peerings list \
           --network="${NETWORK_NAME}" \
           --service=servicenetworking.googleapis.com \
           --project="${PROJECT_ID}"
```

## Options / Props

### Peering range options

| Option | Behavior |
|---|---|
| Automatically allocate IP range | Google Cloud manages the IP range. Two ranges are allocated, one of length /22 and one of length /28, named `google-managed-services-NETWORK_NAME-PREFIX_LENGTH`. Not recommended with dynamic routes (such as Cloud Router) or a network from a host project. |
| Select one or more existing IP ranges or create a new one | Select a /21 CIDR range from **Select or create an IP range**, or click **Allocate a new IP range** and enter a name and an address range that can hold a /21 CIDR length. |

### Runtime IP range

| Option | Behavior |
|---|---|
| Automatic (Recommended) | Apigee selects an available CIDR range with a prefix size of /22. |
| Custom | Enter custom IP ranges, one with a prefix size of /22 and one with a prefix size of /28, available as part of a private connection between your project and Apigee. |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Google recommends not using `default` in a production environment; create a custom VPC for your Apigee account instead. See Network sizing in the Apigee peering ranges documentation.
- To select or allocate an IP range smaller than a /21 CIDR range, use the command-line interface as described in the CLI installation guide.
- Caution from the source: when you submit the completed configuration for provisioning (at the end of the routing step), you cannot go back and change the network service configuration. Apigee does not support updating or changing the network configuration once provisioning is complete.
- Source inconsistency: the source links the next step as "Step 4: Configure hosting and encryption", while the hosting page itself is numbered Step 3 and its next step is "Step 4: Customize access routing".
- Allocating ranges and changing peering alters your VPC network; try it in a disposable project first. VPC and peering are covered by `gcp-networking`.
- Required permissions: a predefined Apigee provisioner role or the service networking permissions listed in the Apigee permissions page.
- Snippet taken from https://docs.cloud.google.com/apigee/docs/api-platform/get-started/troubleshooting-install. Flags checked against the gcloud 593.0.0 help for `gcloud services vpc-peerings list`.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/configure-service-networking (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [configure-hosting.md](./configure-hosting.md)
- [configure-routing.md](./configure-routing.md)
- [troubleshooting-install.md](./troubleshooting-install.md)
