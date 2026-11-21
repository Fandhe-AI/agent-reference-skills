---
source: https://docs.cloud.google.com/agent-registry/setup
---

# Set up Agent Registry

To register and discover agents, MCP servers, standalone skills and endpoints in Agent Registry you must enable the Agent Registry API in a Google Cloud project, which becomes your governance project. You can set it up in a single project, or across several projects by configuring a management boundary whose management project is the governance project.

## Signature / Usage

### Set up the gcloud CLI environment

Update the gcloud CLI to the most recent version (not in the official docs: `gcloud components update` and `gcloud components install alpha` below work only when the gcloud CLI component manager is enabled; "gcloud CLI component manager is disabled" when the CLI was installed with a package manager such as APT or `yum`, so update it and add components with that package manager instead, https://docs.cloud.google.com/sdk/docs/components):

```bash
gcloud components update
```

To use Preview features, install the `alpha` component:

```bash
gcloud components install alpha
```

### Enable the Agent Registry API (single project)

```bash
gcloud services enable agentregistry.googleapis.com \
    --project=PROJECT_ID
```

### Enable the Resource Manager API (multiple projects with a management boundary)

Adapted (not in the official docs): `--project=PROJECT_ID` is written as `--project=CALLER_PROJECT_ID`. `--project` is the project that the API is enabled in, and the source says to enable the Resource Manager API on "the project that you use for configuration". To identify it, take the project that your configuration commands charge quota to: `--billing-project` if you pass it, otherwise the `billing/quota_project` property, otherwise the current project (gcloud 593.0.0: `billing/quota_project` "When unset, the default is [CURRENT_PROJECT]", and "If both billing/quota_project and --billing-project are specified, --billing-project takes precedence"). It is the same as `PROJECT_ID` only when you run the commands from the management project.

```bash
gcloud services enable cloudresourcemanager.googleapis.com \
    --project=CALLER_PROJECT_ID
```

`PROJECT_ID` is the ID of your standalone governance project, or of the project you want to use as the management project for your management boundary.

### Disable the Agent Registry API

Not in the official docs: run this only on a test project or a project you are retiring; on a management project in use, it stops registration and search for the clients that use it. When moving to another project, set up the new project and switch clients first (Notes).

```bash
gcloud services disable agentregistry.googleapis.com \
    --project=PROJECT_ID
```

## Options / Props

### Roles required to set up Agent Registry (on your project)

| Role | Purpose |
|---|---|
| Service Usage Admin (`roles/serviceusage.serviceUsageAdmin`) | Enable the Agent Registry API. |
| Project IAM Admin (`roles/resourcemanager.projectIamAdmin`) | Grant roles for using the Agent Registry API. |

### Role for managing the whole registry

| Role | Purpose |
|---|---|
| Agent Registry API Admin (`roles/agentregistry.admin`) | Get full access to Agent Registry API resources. |

### Agent Registry roles to grant to users

| Role | Description |
|---|---|
| Agent Registry API Viewer (`roles/agentregistry.viewer`) | View and search agents, MCP servers, tools, standalone skills, skill revisions, publishers, endpoints and bindings. |
| Agent Registry API Editor (`roles/agentregistry.editor`) | View and edit Agent Registry resources, including registering, updating and deleting agents, MCP servers, tools, endpoints, standalone skills and skill revisions. |
| Agent Registry API Admin (`roles/agentregistry.admin`) | Perform all actions on Agent Registry resources, including registering and managing agents, MCP servers, tools, endpoints, standalone skills, skill revisions, security findings, bindings and skill IAM policies. |
| Agent Registry User (`roles/agentregistry.user`) | View all Agent Registry resources, and create, update and delete standalone skills, skill revisions and security scan settings, without edit access to agents, MCP servers or endpoints. |

## Notes

- Single project: enable the Agent Registry API on the governance project, grant permissions, and no management boundary is needed.
- Multiple projects (management boundary, Preview): enable the Resource Manager API on the project you use to run configuration commands. Define the boundary in Resource Manager (see https://docs.cloud.google.com/resource-manager/docs/manage-capability-configs). When you create a `CapabilityConfig` resource with `agent-management`, Resource Manager automatically enables `agentregistry.googleapis.com` on the management project. Afterwards, enable the API on member projects if needed for local operations and grant roles on the management project (https://docs.cloud.google.com/agent-registry/roles-permissions#boundary-roles). The management boundary is subject to the "Pre-GA Offerings Terms"; Pre-GA features are available "as is" and might have limited support.
- Listing or searching in a location on the management project aggregates auto-discovered resources in that location from all member projects, alongside registered `Service` resources created directly in that location on the management project. Each returned resource name preserves the component's ID and uses the project specified in the request.
- To enable APIs you need `serviceusage.services.enable` (included in Owner, `roles/owner`, or Service Usage Admin).
- If you integrate with Agent Gateway for policy enforcement, also enable the Identity-Aware Proxy API; the gateway uses it to authenticate and authorize egress traffic from your agents to external destinations.
- Agent Registry and Agent Gateway have limited support for Workforce Identity Federation. If you hit loading or authorization errors in the console, use a standard Google Account managed through Cloud Identity or Google Workspace.
- Changing project (order not in the official docs): enable the API in the new project and recreate your resources there first, check permissions and search there, switch clients to it, and only then disable the API in the old project, because resources are not migrated automatically. The source writes: disable the API in the old project, then enable it in another one. Your data isn't migrated and you must recreate your resources in the new project. Disabling the API on a project is a destructive step; try it in a disposable project first.
- The source also shows Console steps (Cloud Shell activation, enable and disable API pages).
- Source: https://docs.cloud.google.com/agent-registry/setup (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Role scope (not in the official docs): the roles on this page are granted on the project unless stated otherwise, and project-level grants apply to all resources in the project.

- Required roles: the source lists three roles under Required roles: "Enable the Agent Registry API: Service Usage Admin (`roles/serviceusage.serviceUsageAdmin`)", "Grant roles for using the Agent Registry API: Project IAM Admin (`roles/resourcemanager.projectIamAdmin`)" and "Get full access to Agent Registry API resources: Agent Registry API Admin (`roles/agentregistry.admin`)". The tables above keep the first two as the setup roles and list `roles/agentregistry.admin` separately (not in the official docs): it lets a principal "perform all actions on Agent Registry resources, including ... skill IAM policies", which setting up the API does not need, so grant it only to people who manage the whole registry.
- Management boundary roles (not in the official docs): the source lists no roles or permissions for creating a management boundary or a `CapabilityConfig`; after the boundary exists it says to "Grant the required roles and permissions to users and service accounts on the management project" (https://docs.cloud.google.com/agent-registry/roles-permissions#boundary-roles). Before you start, check that you can create resources at the organization or folder that the boundary is defined on.
- Adapted from the official docs: the source enables the Resource Manager API "on the project that you use for configuration" with `--project=PROJECT_ID`, and defines `PROJECT_ID` as "your standalone governance project, or the project that you want to use as the management project for your management boundary"; the Resource Manager example uses `CALLER_PROJECT_ID` for "the project that you use for configuration", the project that `gcloud services enable --project` enables the API in; identifying it by the quota project of your configuration commands follows the gcloud 593.0.0 help of `billing/quota_project` (`gcloud topic configurations`) and `--billing-project` (not in the official docs).
## Related

- [overview.md](./overview.md)
- [quickstart-register-agent.md](./quickstart-register-agent.md)
- [search-agents-and-tools.md](./search-agents-and-tools.md)
