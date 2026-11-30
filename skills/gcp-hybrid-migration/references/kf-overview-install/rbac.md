---
source: https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/rbac
---

# Configure RBAC in a Kf Space

Steps to configure role-based access control (RBAC) in a Kf Space (Kf 2.11 documentation): grant IAM access to the cluster, manage Space membership as SpaceManager, develop apps as SpaceDeveloper, and verify permissions with impersonation flags. Follow the [GKE RBAC guide](https://docs.cloud.google.com/kubernetes-engine/docs/how-to/role-based-access-control) first (`gcp-gke`).

## Signature / Usage

### Configure IAM

Users, groups or service accounts must be able to view GKE clusters at the project level (at least the `container.clusters.get` IAM permission in the project containing the cluster). This permission is included in `container.clusterViewer` and in more privileged roles. Assign `container.clusterViewer` to a user or group:

Adapted (not in the official docs): `--role="container.clusterViewer"` → `--role="roles/container.clusterViewer"`, because `--role` takes the complete path of a predefined role. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud projects add-iam-policy-binding "${CLUSTER_PROJECT_ID}" \
  --role="roles/container.clusterViewer" \
  --member="${MEMBER}"
```

Example `MEMBER` values: `user:test-user@example.com`, `group:admins@example.com`, `serviceAccount:test123@PROJECT_ID.iam.gserviceaccount.com`.

The Kf RBAC concepts page lists `roles/container.viewer` for Kf end-users instead ([role-based-access-control.md](./role-based-access-control.md)). `roles/container.clusterViewer` has only `container.clusters.connect`, `container.clusters.get`, `container.clusters.list` and project read permissions, while `roles/container.viewer` also gives read-only access to resources within GKE clusters (`gcp-gke`); the Kf roles then grant access in each Space.

### Manage Space membership as SpaceManager

The cluster admin role, or members with the SpaceManager role, can assign a role to a user, group or service account:

Adapted (not in the official docs): `ROLE` is added after `MEMBER`, as in the `kf set-space-role` examples on this page and the CLI reference.

```text
kf set-space-role MEMBER ROLE -t [Group|ServiceAccount|User]
```

and remove a member from a role:

Adapted (not in the official docs): `ROLE` is added after `MEMBER`, as in the `kf unset-space-role` CLI reference.

```text
kf unset-space-role MEMBER ROLE -t [Group|ServiceAccount|User]
```

View members and their roles within a Space:

```bash
kf space-users
```

Assign the SpaceDeveloper role to a user, a group and a Service Account:

```bash
kf set-space-role alice@example.com SpaceDeveloper
```

```bash
kf set-space-role devs@example.com SpaceDeveloper -t Group
```

Adapted (not in the official docs): `sa-dev@example.domain.com` is changed to `sa-dev@example.com`.

```bash
kf set-space-role sa-dev@example.com SpaceDeveloper -t ServiceAccount
```

### App development as SpaceDeveloper

Members with the SpaceDeveloper role can perform Kf App development operations within the Space. Push an App:

```text
kf push app_name -p [PATH_TO_APP_ROOT_DIRECTORY]
```

To view logs of an App run `kf logs app_name`; to SSH into a Kubernetes Pod running the App run `kf ssh app_name`. View available service brokers:

```bash
kf marketplace
```

### View Apps and Spaces

Members with the SpaceManager or SpaceAuditor role can view available Apps within the Space:

```bash
kf apps
```

All roles (SpaceManager, SpaceDeveloper and SpaceAuditor) can view available Kf Spaces within a cluster:

```bash
kf spaces
```

### Impersonation flags

A more privileged member can test another member's permissions with `--as` and `--as-group`. As a cluster admin, verify that user `bob` can push an App:

```bash
kf push APP_NAME --as bob
```

Verify a group (`manager-group@example.com`) has permission to assign permission to other members, impersonating a test user (`TEST_USER`) together with the group:

Adapted (not in the official docs): `--as TEST_USER` is added; impersonating a group also requires a user to impersonate.

```bash
kf set-space-role bob SpaceDeveloper --as TEST_USER --as-group manager-group@example.com
```

## Options / Props

| Role | What the page shows it can do |
|------|-------------------------------|
| SpaceManager | Assign and remove Space roles (`kf set-space-role`, `kf unset-space-role`); view Apps and Spaces |
| SpaceDeveloper | `kf push`, `kf logs`, `kf ssh`, `kf marketplace`; view Spaces |
| SpaceAuditor | View Apps (`kf apps`) and Spaces (`kf spaces`) |

## Notes

- Corrected from the official docs: the source verifies the group with `kf set-space-role bob SpaceDeveloper --as-group manager-group@example.com`, without `--as`. In Kubernetes client impersonation a group is impersonated together with a user: kubectl v1.33.9 describes `--as` as "Username to impersonate for the operation" and `--as-group` as "Group to impersonate for the operation, this flag can be repeated to specify multiple groups", and with `--as-group` alone it stops before contacting the API server with "requesting uid, groups or user-extra for ... without impersonating a user". The example adds `--as TEST_USER`; the operation is then checked with the permissions of that user and the group. The `kf` CLI itself was not run.
- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Corrected from the official docs: the source writes the generic forms as `kf set-space-role MEMBER -t [Group|ServiceAccount|User]` and `kf unset-space-role MEMBER -t [Group|ServiceAccount|User]`, without the role. The Kf CLI reference gives the synopses `kf set-space-role SUBJECT_NAME ROLE [flags]` (https://docs.cloud.google.com/migrate/kf/docs/2.11/cli/kf-set-space-role, retrieved 2026-11-30) and `kf unset-space-role SUBJECT_NAME ROLE [flags]` (https://docs.cloud.google.com/migrate/kf/docs/2.11/cli/kf-unset-space-role, retrieved 2026-11-30), with examples such as `kf unset-space-role my-group SpaceAuditor -t Group`, and describes `-t, --type` as "Type of subject, valid values are Group|ServiceAccount|User(default)". `ROLE` is added to both forms; the examples on this page (`kf set-space-role alice@example.com SpaceDeveloper`) also pass the role after the member.
- The two generic `kf set-space-role` / `kf unset-space-role` forms and the `kf push ... -p [PATH_TO_APP_ROOT_DIRECTORY]` form are usage patterns with bracketed alternatives and placeholders, so they are in `text` fences.
- `CLUSTER_PROJECT_ID` is the project that contains the cluster (the variable exported in [install.md](./install.md)); `MEMBER` takes the example values shown after the command.
- The `kf logs` and `kf ssh` commands appear in the source as mangled inline code (`posix-terminal` text), so they are given inline.
- Corrected from the official docs: `--role="container.clusterViewer"`. The gcloud 593.0.0 help for `gcloud projects add-iam-policy-binding` says of `--role`: "The role name is the complete path of a predefined role, such as roles/logging.viewer, or the role ID for a custom role", so the example uses `roles/container.clusterViewer`. The Kf concepts page ([role-based-access-control.md](./role-based-access-control.md)) also names IAM roles with the `roles/` prefix (for example `roles/container.viewer`).
- Distance line: GKE RBAC and IAM are covered by `gcp-gke` and `gcp-foundation`.
- Adapted from the official docs: the source's example members `user:test-user@gmail.com` and `serviceAccount:test123@example.domain.com` and the subject `sa-dev@example.domain.com` use domains that others can own; the examples use `example.com` and the service account form `SA_NAME@PROJECT_ID.iam.gserviceaccount.com`.
- Source inconsistency: this page grants `roles/container.clusterViewer` ("at least the `container.clusters.get` IAM permission"), while the Kf RBAC concepts page (https://docs.cloud.google.com/migrate/kf/docs/2.11/concepts/role-based-access-control) lists `roles/container.viewer` for Kf end-users. Kubernetes Engine Cluster Viewer "Provides access to get and list GKE clusters."; Kubernetes Engine Viewer "Provides read-only access to resources within GKE clusters, such as nodes, pods, and GKE API objects." (https://docs.cloud.google.com/iam/docs/roles-permissions/container, `gcp-gke`). The text states both.
- Source: https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/rbac (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [role-based-access-control.md](./role-based-access-control.md)
- [security-overview.md](./security-overview.md)
