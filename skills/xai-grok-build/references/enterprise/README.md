# enterprise

| Name | Description | Path |
| --- | --- | --- |
| Enterprise overview | Two Grok Build surfaces (Agents Window and TUI) with their own sign-in, policy files, and hosts | [overview.md](./overview.md) |
| Admin setup guide | Key actions to set up an organization from the Grok Build Admin Dashboard | [admin-setup-guide.md](./admin-setup-guide.md) |
| Identity and access management | Controlling who can use Grok Build through authentication, user provisioning, and device-management policies | [identity-and-access-management.md](./identity-and-access-management.md) |
| Privacy and data governance | How data flows through Grok Build, with encryption, data residency, Zero Data Retention, and HIPAA BAA support | [privacy-and-data-governance.md](./privacy-and-data-governance.md) |
| Security and privacy hardening | Control-by-control hardening checklist with a recommendation for each control | [security-hardening.md](./security-hardening.md) |
| Tenancy restriction | Limiting allowed organizations and teams with the `x-cursor-allowed-tenants` HTTP header | [tenancy-restriction.md](./tenancy-restriction.md) |
| Endpoint security configuration | Exclusions so endpoint security software does not block Grok Build startup, and how to check for interference | [endpoint-security.md](./endpoint-security.md) |
| Organizations | The top-level container for Enterprise customers, with identity model and pooled usage | [organizations.md](./organizations.md) |
| Organization groups | Org-level cohorts that apply settings and power teams, and how their settings merge | [organization-groups.md](./organization-groups.md) |
| Compliance and monitoring | Audit logs of who changed what, their payloads, and streaming to compliance systems | [compliance-and-monitoring.md](./compliance-and-monitoring.md) |
| Audit log event types | All audit log `event_type` values, when they fire, and their `event_data` fields | [audit-log-event-types.md](./audit-log-event-types.md) |
| LLM safety and controls | Deterministic security controls and LLM steering, such as auto-run limits, hooks, and `.cursorignore` | [llm-safety-and-controls.md](./llm-safety-and-controls.md) |
| Model and integration management | Controlling model access, MCP server trust, repository blocklists, and Slack, GitHub, and Linear integrations | [model-and-integration-management.md](./model-and-integration-management.md) |
| Deployment patterns | Deploying the Agents Window and the TUI (`grok`) to developer machines, with network and minimum version notes | [deployment-patterns.md](./deployment-patterns.md) |
| Editor deployment with MDM | Enforcing policies through Windows Group Policy, macOS profiles, and a Linux JSON policy file | [mdm-deployment.md](./mdm-deployment.md) |
| Network configuration | Proxies, firewalls, and the hosts Grok Build needs to reach backend services and AI providers | [network-configuration.md](./network-configuration.md) |
| OpenTelemetry export | Configuring the OTLP export of usage metrics and logs to a team-run collector | [opentelemetry-export.md](./opentelemetry-export.md) |
| OpenTelemetry export wire reference | Every exported metric, log event, attribute, enum value, and presence rule | [opentelemetry-export-wire.md](./opentelemetry-export-wire.md) |
| Per-repository controls | Where each control lives (repository, repository group, team, device, organization) and how scopes combine | [per-repository-controls.md](./per-repository-controls.md) |
| Teams vs Enterprise | Side-by-side comparison of the Teams and Enterprise plans across usage, identity, data controls, audit, and marketplace | [teams-vs-enterprise.md](./teams-vs-enterprise.md) |
| Controls by surface | Where each enterprise control lives in the Agents Window and the Grok Build TUI | [controls-by-surface.md](./controls-by-surface.md) |
| Custom roles | Custom roles and their permissions | [custom-roles.md](./custom-roles.md) |
