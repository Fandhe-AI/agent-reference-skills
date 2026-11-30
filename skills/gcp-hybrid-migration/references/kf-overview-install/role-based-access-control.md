---
source: https://docs.cloud.google.com/migrate/kf/docs/2.11/concepts/role-based-access-control
---

# Kf role-based access control (concepts)

Kf provides a set of Kubernetes roles that let multiple teams share a Kf cluster (Kf 2.11 documentation). The roles give access to individual Kf Spaces. Kf roles control objects inside a Kubernetes cluster; subjects also need an IAM role to authenticate to the cluster.

## Signature / Usage

### Assign a Space role

Assign the Space Developer role to a user (the concepts page has no code of its own; see [rbac.md](./rbac.md) for the commands):

```bash
kf set-space-role alice@example.com SpaceDeveloper
```

### When to use Kf roles

Use Kf roles to share access to a cluster if all of these are true:

- The cluster is used by trusted teams.
- Workloads on the cluster share the same assumptions about the level of security provided by the environment.
- The cluster exists in a Google Cloud project that is tightly controlled.

Kf roles will not protect your cluster from untrusted developers or workloads, provide isolation for your workloads, prevent additional Kubernetes roles from being defined that interact with Kf, or prevent access from administrators who have access to the Google Cloud project or cluster.

### Map Cloud Foundry roles to Kf

Cloud Foundry roles assigned by the User Account and Authentication (UAA) subsystem are most similar to project-scoped IAM roles; roles granted within the Cloud Controller API (CAPI) are most similar to Kf roles granted within a cluster to subjects that have the `roles/container.viewer` IAM role on the owning project.

## Options / Props

### Predefined Kf roles

Each predefined role can be bound to a subject within a Kubernetes Namespace managed by a Kf Space. Some Kf resources are defined at the cluster scope; Kf watches for changes to subjects in the Namespace and grants additional, limited roles at the cluster scope.

| Role | Title | Description | Scope |
|------|-------|-------------|-------|
| `space-auditor` | Space Auditor | Allows read-only access to a Space. | Space |
| `space-developer` | Space Developer | Allows application developers to deploy and manage applications within a Space. | Space |
| `space-manager` | Space Manager | Allows administration and the ability to manage auditors, developers, and managers in a Space. | Space |
| `SPACE_NAME-manager` | Dynamic Space Manager | Provides write access to a single Space object, automatically granted to all subjects with the `space-manager` role within the named Space. | Cluster |
| `kf-cluster-reader` | Cluster Reader | Allows read-only access to cluster-scoped Kf objects, automatically granted to all `space-auditor`, `space-developer`, and `space-manager`. | Cluster |

### IAM roles to authenticate to the cluster

| Subject | IAM role | Purpose |
|---------|----------|---------|
| Platform administrators | `roles/container.admin` | Install, upgrade and delete Kf; create and delete cluster-scoped Kf objects such as Spaces or ClusterServiceBrokers |
| Kf end-users | `roles/container.viewer` | Authenticate to a cluster with limited permissions that can be expanded using Kf roles |

The Kf RBAC steps page grants Kf users `roles/container.clusterViewer` instead, the role with `container.clusters.get` and no read access to resources within the cluster ([rbac.md](./rbac.md)).

### Cloud Foundry roles and the closest Kf / IAM role

| Cloud Foundry role | Closest equivalent |
|--------------------|--------------------|
| UAA Admin | `roles/container.admin` IAM role |
| UAA Admin read-only | No read-only IAM role matches directly; `roles/container.viewer` gives read-only access without Secrets, and read access that includes Secrets needs a custom IAM role |
| UAA Global auditor (read access to all API endpoints except secrets) | No equivalent IAM role; create a custom IAM role with similar permissions |
| CAPI Space auditor | `space-auditor` Kf role |
| CAPI Space developer | `space-developer` Kf role |
| CAPI Space manager | `space-manager` Kf role |

## Notes

- Snippet taken from https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/rbac
- The source also lists GKE IAM predefined roles and service agent roles (for example `roles/container.cloudKmsKeyUser`, `roles/container.defaultNodeServiceAccount`) in two permission tables; they are not repeated here. Service agent roles should only be granted to service agents.
- Permissive: `roles/container.admin` for platform administrators is a broad GKE administrator role, as the source recommends.
- Corrected from the official docs: the source says "**Admin read-only** users in Cloud Foundry can access all Cloud Foundry API endpoints. The role is most similar to the `roles/container.admin` IAM role." Kubernetes Engine Admin (`roles/container.admin`) is the role this page gives platform administrators to install, upgrade and delete Kf, so it would give read-only users write and delete access. Kubernetes Engine Viewer (`roles/container.viewer`, "Provides read-only access to resources within GKE clusters, such as nodes, pods, and GKE API objects.") has no `container.secrets.*` permission and no create, update or delete permission other than `container.tokenReviews.create` (https://docs.cloud.google.com/iam/docs/roles-permissions/container, retrieved 2026-11-14), so no predefined read-only role covers all endpoints including Secrets; the source makes the same point for UAA Global auditor ("There is no equivalent IAM role, but you can create a custom role with similar permissions").
- Policy rules of each predefined role: the Kf roles reference (https://docs.cloud.google.com/migrate/kf/docs/2.11/reference/kubernetes-roles).
- Distance line: GKE IAM roles and RBAC in general are covered by `gcp-gke` and `gcp-foundation`.
- Source inconsistency: this page lists `roles/container.viewer` for Kf end-users, while the RBAC steps page (https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/rbac) grants `roles/container.clusterViewer` ("at least the `container.clusters.get` IAM permission"). Kubernetes Engine Cluster Viewer "Provides access to get and list GKE clusters."; Kubernetes Engine Viewer "Provides read-only access to resources within GKE clusters, such as nodes, pods, and GKE API objects." (https://docs.cloud.google.com/iam/docs/roles-permissions/container, `gcp-gke`). The text states both.
- Source: https://docs.cloud.google.com/migrate/kf/docs/2.11/concepts/role-based-access-control (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [rbac.md](./rbac.md)
- [security-overview.md](./security-overview.md)
- [kf-dependencies.md](./kf-dependencies.md)
