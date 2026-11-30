---
source: https://docs.cloud.google.com/architecture/pci-dss-compliance-in-gcp
---

# PCI DSS compliance on Google Cloud: setting up your payment-processing environment

How to set up the payment-processing environment: account isolation, access restriction, network security (firewall rules, Cloud VPN, external Application Load Balancer), a base Linux image, and secure package management. "SAQ A and SAQ A-EP don't strictly require some of the actions indicated later in this document, but Google recommends them as a baseline for secure online operations."

## Signature / Usage

### Setting up a new account

- Create a production-quality payment-processing environment fully isolated from the standard production environment and any dev and QA environments (requirement 6.5.3). Use a Google Cloud account separate from the core production account; users experienced with IAM can achieve equivalent isolation using separate projects for in-scope work.

### Restricting access to your environment

- Allow access only to individuals who deploy payment system code or manage payment system machines (section 7.2, requirement 8.2.1): the principle of least privilege.
- Use IAM roles: use roles wherever possible, grant only the permissions required, and grant the Owner role only to principals who legitimately need full root access to your services.
- Automated access to any managed service should rely on service accounts, which give a way to group VM instances with similar apps and functions under a common identity; enforce security and access control at the service-account level through IAM roles and VPC firewall rules.
- IAM rules applied to folders are inherited by everything in the folder. Default permissions are deny-all (requirement 7.2.3) and every rule that you apply only adds permissions. Important: "Access rights granted to a parent IAM folder cannot be taken away from a child folder."
- Requirement 8.3.6 gives basic password rules; NIST defines a more secure set in section 5.1.1 of NIST SP800-63B, and Google recommends following the NIST Digital Identity guidelines whenever possible.
- PCI DSS SAQ D section 12.7 requires individuals with access to the in-scope environment to pass a background check, in compliance with local laws, before access. To reduce the risk of compliance violations, consider criminal background and reference checks on each individual regardless of compliance type.

### Securing your network

- Create: Cloud Next Generation Firewall policies or Compute Engine firewall rules; a Cloud VPN tunnel; an External Application Load Balancer. Cloud NAT is also recommended for an additional layer of network security when creating the VPC.

#### Creating firewall rules

- Use Cloud NGFW policies or VPC firewall rules to restrict inbound traffic to each Compute Engine instance (requirements 1.3 and 1.4). Allow inbound traffic only from: public HTTPS (customers reach the payment page); your app network (receive responses from the third-party processor); your internal office network (audit and management).
- Restrict outbound traffic with firewall rules on individual instances (locally with iptables, or more broadly with VPC firewall rules and network tags). Allow outbound only from the payments form to the third-party processor, HTTPS-only. Test with Firewall Rules Logging (see the logging page).
- Cloud DNS private DNS zones let you securely name hosts within the CDE without leaking network topology data.

#### Establishing a secure VPN tunnel

- Use Cloud VPN to establish a secure tunnel between on-premises and the payment-processing environment (sections 2.2.7 and 4.2).

#### Creating an External Application Load Balancer

- Helps ensure incoming customer traffic is secure (sections 2.2.7 and 4.2). Needs a subdomain for the payment form (for example `payments.your-domain-name.com`) and a valid, signed SSL certificate registered for it; verify the domain's DNS settings.
- Important: "Although it's possible to configure an external Application Load Balancer to allow HTTP traffic, HTTPS traffic, or both, you must configure your load balancer to allow HTTPS traffic only."

### Creating a base Linux image

1. List the software and libraries each in-scope server must have; include only the minimum needed (requirement 2.2.4). Candidates: Google Cloud CLI, language runtimes and libraries, a web server.
2. Create a Compute Engine instance from one of the preconfigured operating system images.
3. Install the libraries and software.
4. Install and configure `ntp` to keep clocks in sync; this ensures integrity of log timestamps (section 10.6).
5. Ensure the image follows best practices for a secure Compute Engine image (all of section 2.2).
6. Create a custom Compute Engine disk image from the configured image and use it when creating VM instances.

### Using secure package management

- Per section 2.2 you must implement industry-accepted hardening standards. Unless you use Container-Optimized OS, you likely have RPM, Yum or Apt; your app might also use NPM, PyPi or Composer and download dependencies on first run.
- If the app can fetch updates from the internet, treat update sources as a potential security risk (supply-side or upstream attacks in publicly hosted packages are becoming more common).
- Mitigate: create a safe list of packages and verify they match; keep a list of tested and approved version numbers with hash or signature; make the package manager validate the hash or signature before installing or updating.
- If possible, launch your own private package management server hosting only tested and approved software, and lock down the package manager so it cannot reach other servers for updates.
- Ideally the build process fetches and validates all packages and creates a custom disk image revision containing everything needed: servers launch and scale up with no installer delay, there is a reduced chance of random errors at launch, and any previous version can be relaunched exactly as it was in production for diagnostics and forensics.

## Options / Props

### Network traffic to restrict

| Source | Destination | Port | Direction and reason |
|---|---|---|---|
| Public load balancer | Third-party payments form | tcp:443 | Inbound Public access to the payment-processing app |
| Third-party payment form | Third-party payment processor | tcp:443 | Outbound Forwarding AUTH requests to payment service provider |
| Third-party payment processor | Your payment-processing app | tcp:5480 | Inbound Accepting AUTH requests from payment systems (does not contain any cardholder data) |
| Your company's office network | vpn-gateway | tcp:8000 | Inbound Access to payment-processing environment for access to logs and development machines |

### Traffic inside the payment-processing app internal network

| Source | Destination | Port | Reason |
|---|---|---|---|
| Card form | PCI proxy | tcp:5480 | Exchange of encrypted card data for payment instrument token |
| All hosts | Google NTP servers | udp:123 | Time synchronization |
| VPN gateway | All hosts | tcp:22 | Secure Shell (SSH) connections |

## Notes

- Source inconsistency: the source's table lists "Your company's office network | vpn-gateway | tcp:8000 | Inbound Access to payment-processing environment for access to logs and development machines" while the same page uses Cloud VPN for that connection; the Cloud VPN documentation (https://docs.cloud.google.com/network-connectivity/docs/vpn/concepts/overview, retrieved 2026-11-30) states that Classic VPN and HA VPN gateways use external IPv4 addresses and "Only ESP, UDP 500, and UDP 4500 traffic is permitted to these addresses", and that a firewall in front of the peer VPN gateway must "pass ESP (IPsec) protocol and IKE (UDP 500 and UDP 4500) traffic". Allow ESP, UDP 500 and UDP 4500 between the office VPN gateway and the Cloud VPN gateway to establish the tunnel; tcp:8000 can only describe the management traffic that goes through the tunnel to hosts in the payment-processing environment, which you restrict with VPC firewall rules. Cloud VPN is covered by gcp-networking.
- Source: https://docs.cloud.google.com/architecture/pci-dss-compliance-in-gcp (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Owner role: the source's wording is "only granting the Owner role to principals who legitimately need full root access to your services"; it is a least-privilege restriction, not a recommendation to grant it broadly.
- Source inconsistency: the source says "Access rights granted to a parent IAM folder cannot be taken away from a child folder"; the IAM documentation (https://docs.cloud.google.com/iam/docs/deny-overview, retrieved 2026-11-30) states that deny policies attach to a project, folder, or organization and are inherited by all descendants, that IAM always checks deny policies before allow policies, and that Principal Access Boundary policies can restrict which resources a principal is eligible to access. An implementer must not assume inherited allow grants are unremovable in effect; deny policies and Principal Access Boundary policies can block them. IAM is covered by gcp-foundation.
- Firewall, VPN, NAT, DNS and load balancer setup details belong to gcp-networking and gcp-load-balancing; IAM to gcp-foundation; image creation to gcp-compute (plain-text references only).

## Related

- [pci-dss-compliance-in-gcp-overview.md](./pci-dss-compliance-in-gcp-overview.md)
- [pci-dss-compliance-in-gcp-deployment-logging.md](./pci-dss-compliance-in-gcp-deployment-logging.md)
