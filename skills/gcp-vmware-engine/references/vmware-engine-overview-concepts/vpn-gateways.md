---
source: https://docs.cloud.google.com/vmware-engine/docs/concepts-vpn-gateways
---

# VPN gateways

VPN gateways provide secure connectivity between on-premises data centers, Google Cloud VPC networks and VMware Engine private clouds; traffic is encrypted because the connections traverse the internet. Each gateway supports multiple connections, and all VPN tunnels on one gateway share its bandwidth.

## Signature / Usage

### List subnets for the encryption domain

After setting up a point-to-site VPN gateway, extend the encryption domain to include both the management and NSX subnets of the private cloud (subnets may be summarized or grouped). The source gets the list from the console (**Subnets** page, copy the ranges from the **Subnet** column); the command below lists the subnets of a private cloud.

```bash
gcloud vmware private-clouds subnets list \
    --private-cloud=my-privatecloud --location=us-east2-b \
    --project=my-project
```

### Gateway types

- **Point-to-site VPN gateways:** connect from a client computer to your private cloud, including vCenter and workload VMs. Choose a marketplace vendor solution and deploy it as VMs on a VPC network connected to the private cloud, or deploy gateway VMs in VMware Engine and expose and secure them with the VMware Engine public IP service and external firewall rules.
- **Cloud VPN or Cloud Interconnect:** site-to-site connections, for example on-premises network to private cloud.

### Example: OpenVPN Access Server

OpenVPN Access Server is a marketplace VPN gateway solution. After activating the appliance, deploy a host VM for the gateway that allows transit to VMware Engine networks. In its administrator panel go to **Configuration > VPN Settings > Routing** and enter your subnet ranges in the field "Specify the private subnets to which all clients should be given access".

## Notes

- Source: https://docs.cloud.google.com/vmware-engine/docs/concepts-vpn-gateways (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/vmware/private-clouds/subnets/list (gcloud 593.0.0 help)
- Exposing VPN gateway VMs through the VMware Engine public IP service opens them to the internet: secure them with external firewall rules as the source says.
- Connecting with the gateway: https://docs.cloud.google.com/vmware-engine/docs/networking/howto-vpn-connect.
- Distance: Cloud VPN and Cloud Interconnect are in `gcp-networking`.

## Related

- [vlans-subnets.md](./vlans-subnets.md)
- [security.md](./security.md)
