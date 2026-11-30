# VMware solution (VCF)

| Name | Description | Path |
|------|-------------|------|
| VMware solution on Google Cloud overview | BYOL VCF on bare-metal nodes, model comparison, shared responsibility, host maintenance | [overview.md](./overview.md) |
| Architecture, VCF components, and NSX routing | Z3 hosts, VCF appliances, underlay and overlay, NSX Edge static and BGP routing | [architecture.md](./architecture.md) |
| Underlay networking, Layer 2 MAC learning, DNS, appliance load balancing | VLAN subnets, ARP broadcast modes, IPAM, DNS, NEGs and GARP_RA | [node-networking.md](./node-networking.md) |
| Nodes, clusters, placement policies, node capacity | Machine type, quota, availability domains, add and decommission nodes | [capacity-management.md](./capacity-management.md) |
| Deployment options and console deployment | Console vs Terraform, workflow stages, Cloud DNS sync script | [deploy.md](./deploy.md) |
| Deploy nodes and VCF with Terraform and toolkit | E2E Terraform modules, IAM, authentication, outputs, offline depot | [deploy-terraform.md](./deploy-terraform.md) |
| Add VCF appliances with Terraform | appliance_addition mode, mgmt_ip_values, load balancers and DNS | [vcf-appliance-addition.md](./vcf-appliance-addition.md) |
| Known issues | HCL check, IP mismatches, MTU, NSX switch mode, DNS resolver workarounds | [known-issues.md](./known-issues.md) |
