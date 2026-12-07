---
source: https://docs.grok.com/build/agents-window/cloud-agent/private-connectivity
---

# Private connectivity

Private network connectivity for Enterprise teams that need Grok Build to work with systems not reachable from the public internet (self-hosted GitHub Enterprise Server, GitLab Enterprise, Bitbucket Data Center, Artifactory, Nexus, private source control APIs, and webhook traffic back to Grok Build). To set up, contact support@x.ai or your Grok Build sales representative.

## Signature / Usage

Customer-managed mode: AWS VPC endpoint for the `api2.cursor.sh` endpoint service, AWS-managed private DNS (recommended):

```text
resource "aws_vpc_endpoint" "cursor_api2" {
  vpc_id              = aws_vpc.app.id
  service_name        = "com.amazonaws.vpce.us-east-1.vpce-svc-054b15427d4bea2b7"
  service_region      = "us-east-1"
  vpc_endpoint_type   = "Interface"
  subnet_ids          = [for subnet in aws_subnet.app_private : subnet.id]
  private_dns_enabled = true
  security_group_ids  = [aws_security_group.cursor_api2_endpoint.id]
}
```

Example `cloudflared` configuration:

```yaml
ingress:
  - hostname: <cursor-provided-hostname>
    service: https://<your-internal-service>:443
  - service: http_status:404
```

Example run command:

```bash
docker run -d --restart=always --name cloudflared \
  -v /path/to/config.yml:/etc/cloudflared/config.yml \
  cloudflare/cloudflared:latest \
  tunnel --config /etc/cloudflared/config.yml \
  run --token <TUNNEL_TOKEN>
```

Check the private webhook path from the same network path used by GitHub Enterprise Server or GitLab Enterprise:

```bash
getent hosts api2.cursor.sh
# or, if dig is available
dig +short api2.cursor.sh
curl -sS https://api2.cursor.sh/
```

## Options / Props

Supported options:

| Option | Best for | Cloud provider | Status |
| :--- | :--- | :--- | :--- |
| AWS PrivateLink | Private connectivity between Grok Build and your Git provider or package registry, including webhook traffic back to Grok Build | AWS | Supported |
| Cloudflare Tunnel | Grok Build accessing a private origin when AWS PrivateLink is not practical | Any environment that can run `cloudflared` | Supported |

`api2.cursor.sh` endpoint service details:

| Field | Value |
| :--- | :--- |
| Service name | `com.amazonaws.vpce.us-east-1.vpce-svc-054b15427d4bea2b7` |
| Service ID | `vpce-svc-054b15427d4bea2b7` |
| Home region | `us-east-1` |
| Supported consumer regions | `us-east-1`, `us-east-2`, `us-west-2`, `eu-central-1`, `eu-west-1`, `ap-southeast-2` |
| IP address types | IPv4 only |
| Private DNS name | `api2.cursor.sh` |

Troubleshooting:

| Symptom | Likely cause | Fix |
| :--- | :--- | :--- |
| Grok Build cannot complete the private connection to your Git provider | Grok Build cannot reach or attach to the endpoint service | Confirm the endpoint service name, region, and allowed principal match the values Grok Build provided, then contact Grok Build with the timestamp |
| Grok Build reports that the endpoint connection is waiting for customer action | The endpoint service requires approval in your AWS account | Review pending endpoint connection requests for the service and approve the Grok Build request |
| Bugbot or Cloud Agents connect to GHES but fail during app setup, repo sync, or webhook processing | A proxy in front of GHES is blocking or rewriting authenticated GitHub REST or GraphQL API requests | Allow Grok Build's GitHub App integration to use authenticated GitHub REST and GraphQL APIs |
| `api2.cursor.sh` resolves to public IPs | Private DNS is not in the resolver path used by GitHub Enterprise Server or GitLab Enterprise | Enable AWS-managed private DNS, or forward DNS to the endpoint VPC resolver |
| TCP to `api2.cursor.sh:443` times out | Security group, NACL, route table, or firewall blocks traffic to endpoint ENIs | Allow TCP 443 from your Git provider network to the endpoint ENIs |
| TLS fails for `api2.cursor.sh` | DNS points to the wrong target or the client is not using SNI | Check endpoint DNS and retry with SNI enabled |
| `curl https://api2.cursor.sh/` does not return `Welcome to Cursor.` | Traffic is not reaching a healthy Grok Build backend | Send Grok Build the timestamp, source VPC, and resolved endpoint IPs |
| Cloudflare Tunnel does not connect | `cloudflared` cannot reach Cloudflare or the token/config is wrong | Check outbound firewall rules, token, and `cloudflared` logs |

## Notes

- Source: https://docs.grok.com/build/agents-window/cloud-agent/private-connectivity (retrieved 2026-12-07)
- The same setup serves Cloud Agents, Bugbot, Security Review, Vulnerability Remediation, and Grok Build backend services.
- Prerequisites: a Grok Build Enterprise workspace; a self-hosted GitHub Enterprise Server, GitLab Enterprise, Bitbucket Data Center, or private package registry reachable over HTTPS on port 443; a publicly trusted TLS certificate for the hostname; DNS ownership for it; AWS permissions to create endpoint services or interface VPC endpoints (PrivateLink); permission to run `cloudflared` (Tunnel). Self-signed certificates, unencrypted connections, SSH, custom ports, and IPv6-only endpoint services are not supported. If you run a proxy in front of GitHub Enterprise Server, it must allow Grok Build's GitHub App integration to use authenticated GitHub REST and GraphQL APIs.
- How to choose: AWS PrivateLink when the Git provider or registry is in AWS or can sit behind an AWS Network Load Balancer (preferred for GHES and GitLab Enterprise); Cloudflare Tunnel when you cannot publish an AWS endpoint service. Grok Build doesn't offer a customer-facing Google Private Service Connect; contact Grok Build to scope the requirement.
- **Direction 1 (Grok Build to your Git provider or registry)**: create a Network Load Balancer in front of the HTTPS endpoint and publish it as an AWS VPC endpoint service (enable cross-region access if outside `us-east-1`); send Grok Build the endpoint service name, AWS region, hostname, whether AWS-managed private DNS is enabled, and whether your NLB preserves client IPs or your backend filters source IPs. Add the exact AWS principal Grok Build provides to the allowed principals (form `arn:aws:iam::<cursor-aws-account-id>:root`); a missing or mismatched principal returns `InvalidServiceName`. If client IPs are preserved or source IPs filtered, allow the PrivateLink subnet CIDRs `10.2.8.0/21`, `10.2.24.0/21`, `10.2.40.0/21`. Accept the endpoint connection if manual acceptance is required. DNS: with AWS-managed private DNS Grok Build enables it on its interface endpoint; otherwise it creates private DNS on its side. Use the same hostname as on the TLS certificate.
- **Direction 2 (your Git provider to `api2.cursor.sh`)**: create an interface VPC endpoint in your AWS account and enable private DNS so `api2.cursor.sh` resolves to private IPs from your Git provider network. Mode 1 (recommended): `private_dns_enabled = true` (no Route 53 record needed). Mode 2: customer-managed private hosted zone with `private_dns_enabled = false` plus a Route 53 zone and alias A record for `api2.cursor.sh` (see the official page for the full Terraform). If GHES / GitLab uses DNS outside the endpoint VPC, forward `api2.cursor.sh` queries to the VPC resolver; do not create a public DNS override.
- **Cloudflare Tunnel**: Grok Build creates the tunnel and shares a public hostname under Grok Build-controlled DNS, a tunnel token through a secure 1Password share, and a sample `cloudflared` configuration. Your network runs `cloudflared` with outbound connections only. Keep the tunnel token secret. Admins can also create a tunnel for MCP servers on a private network from **Integrations** → **Private Network Tunnels** (https://grok.com/dashboard/integrations): **Add Tunnel**, enter each MCP host's **Private Hostname** and **Service URL**, copy the **Connector Token** (shown once), run `cloudflared tunnel run --token <TOKEN>`. **Rotate Token** issues a new token; **Delete Tunnel** removes it.
- After private networking, complete the source control setup in the GitHub, GitLab, or Bitbucket integration pages using the same hostname. Every resolved IP for `api2.cursor.sh` should be inside your consumer VPC CIDR; the `curl` should return HTTP `200` with a body starting `Welcome to Cursor.`.
- The Terraform blocks are verbatim in `text` form from the source.

## Related

- [security-network.md](./security-network.md)
- [setup-network-recipes.md](./setup-network-recipes.md)
- [self-hosted.md](./self-hosted.md)
