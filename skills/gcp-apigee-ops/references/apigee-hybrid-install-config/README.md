# Apigee Hybrid Install and Configuration

| Name | Description | Path |
|------|-------------|------|
| Create TLS certificates | Self-signed TLS credentials for the runtime ingress gateway | [install-create-tls-certificates.md](./install-create-tls-certificates.md) |
| Download Helm charts | Pull the Apigee hybrid charts from Artifact Registry | [install-download-charts.md](./install-download-charts.md) |
| Expose the ingress gateway | Custom or default Kubernetes service for the ingress | [install-expose-apigee-ingress.md](./install-expose-apigee-ingress.md) |
| Deploy a test proxy | Create and call `myproxy` through the ingress | [install-deploy-proxy.md](./install-deploy-proxy.md) |
| About service accounts | Service accounts and roles used by hybrid components | [sa-about.md](./sa-about.md) |
| Service account authentication methods | Secrets, key files, Vault, Workload Identity Federation | [sa-authentication-methods.md](./sa-authentication-methods.md) |
| Service account validation | `validateServiceAccounts` and failure troubleshooting | [sa-validation.md](./sa-validation.md) |
| create-service-account tool | Flags and accounts created by the tool | [create-service-account.md](./create-service-account.md) |
| Create environments | Attach, define in overrides, install `apigee-env` | [environment-create.md](./environment-create.md) |
| About environments | Environments, environment groups, routing, limits per environment | [environments-about.md](./environments-about.md) |
| Manage environments | Create, edit, delete environments and the per-organization limit | [manage-environments.md](./manage-environments.md) |
| Configure virtual hosts | `virtualhosts` property and `apigee-virtualhost` chart | [base-path-routing.md](./base-path-routing.md) |
| TLS and mTLS on ingress | One-way TLS and mTLS via files or Kubernetes secrets | [ingress-tls.md](./ingress-tls.md) |
| Helm charts reference | Chart list, upgrade order, chart service accounts | [helm-reference.md](./helm-reference.md) |
| apigeectl deprecation | apigeectl replaced by Helm | [cli-reference.md](./cli-reference.md) |
| Secure ports usage | Internal and external ports and firewall guidance | [ports.md](./ports.md) |
