---
source: https://docs.cloud.google.com/resource-manager/docs/manage-capability-configs
---

# Management Boundaries and Capability Configurations (Preview)

Management boundaries group projects of an organization or folder, by tag value or as a whole, so that one management project can discover and govern resources across them. A capability configuration links boundaries to the management project and states what is managed. The supported capability is agent management for Agent Registry.

## Signature / Usage

Enable the Resource Manager API:

```bash
gcloud services enable cloudresourcemanager.googleapis.com \
  --project=PROJECT_ID
```

### Folder-wide or organization-wide boundary (no tag filter)

All descendant projects are included. Only two commands are needed: create the boundary, then the capability configuration. For an organization, use `--organization=ORGANIZATION_ID` instead of `--folder`.

```bash
gcloud resource-manager boundaries create BOUNDARY_ID \
  --folder=FOLDER_ID \
  --display-name="Production Boundary"
```

```bash
gcloud resource-manager capability-configs create \
  CAPABILITY_CONFIG_ID \
  --folder=FOLDER_ID \
  --types=agent-management \
  --boundaries=folders/FOLDER_ID/boundaries/BOUNDARY_ID \
  --display-name="DISPLAY_NAME"
```

### Tag-based boundary

1. Set the tag key that partitions the projects. `TAG_KEY_NAME` has the form `ORGANIZATION_ID/TAG_KEY_SHORT_NAME`:

   ```bash
   gcloud resource-manager boundary-configs update \
     --folder=FOLDER_ID \
     --tag-key=TAG_KEY_NAME
   ```

2. Create the boundary for one tag value (short name, such as `prod`):

   ```bash
   gcloud resource-manager boundaries create BOUNDARY_ID \
     --folder=FOLDER_ID \
     --display-name="Production Boundary" \
     --tag-key=TAG_KEY_NAME \
     --tag-value=TAG_VALUE_SHORT_NAME
   ```

3. Create the capability configuration with the command shown for the folder-wide boundary.

4. Bind the tag value to each member project. `TAG_VALUE_NAME` is the full name, such as `123456789012/env/prod`:

   ```bash
   gcloud resource-manager tags bindings create \
     --tag-value=TAG_VALUE_NAME \
     --parent=//cloudresourcemanager.googleapis.com/projects/PROJECT_NUMBER
   ```

### Inspect and change capability configurations

```bash
gcloud resource-manager capability-configs list \
  --folder=FOLDER_ID
```

```bash
gcloud resource-manager capability-configs describe \
  CAPABILITY_CONFIG_ID \
  --folder=FOLDER_ID
```

```bash
gcloud resource-manager capability-configs update \
  CAPABILITY_CONFIG_ID \
  --folder=FOLDER_ID \
  --boundaries=folders/FOLDER_ID/boundaries/BOUNDARY_ID_1,folders/FOLDER_ID/boundaries/BOUNDARY_ID_2
```

### Delete a capability configuration

Detach the boundaries first; a configuration with attached boundaries can't be deleted.

```bash
gcloud resource-manager capability-configs update \
  CAPABILITY_CONFIG_ID \
  --folder=FOLDER_ID \
  --clear-boundaries
```

```bash
gcloud resource-manager capability-configs delete \
  CAPABILITY_CONFIG_ID \
  --folder=FOLDER_ID
```

## Options / Props

### Resources

| Resource | Defined on | Purpose |
| --- | --- | --- |
| `BoundaryConfig` | Organization or folder | Holds the partitioning tag key. By default no tag key is set, and a boundary under that parent includes all descendant projects |
| `Boundary` | Organization or folder | The set of projects whose effective tag value matches, or all descendant projects when no tag key is set |
| `CapabilityConfig` | Organization, folder, or project | Links boundaries to a management project and lists the enabled capabilities. On a project, it enables capabilities for that standalone project without boundaries |

### Required roles

| Task | Role | Granted on |
| --- | --- | --- |
| Create, update, delete boundaries and capability configurations | Resource Manager Editor (`roles/resourcemanager.editor`) | Target folder or organization, and the management project if you provide your own |
| View them | Resource Manager Viewer (`roles/resourcemanager.viewer`) | Target folder or organization |
| Attach tags to member projects | Tag User (`roles/resourcemanager.tagUser`) | Both the tag value and the member projects, directly or through a parent (see Notes) |
| Create and manage the tag keys and values | Tag Administrator (`roles/resourcemanager.tagAdmin`) | Organization or project that holds the tag key |

### Management project

| Case | Behavior |
| --- | --- |
| `--management-project` omitted | Resource Manager provisions a dedicated management project directly under the parent folder or organization |
| `--management-project=projects/PROJECT_NUMBER` | Uses an existing project. It must be directly under the same parent as the `CapabilityConfig`, be `ACTIVE`, and not already be a management project; otherwise the command fails |
| Single standalone project | Run `capability-configs create` with `--project=PROJECT_NUMBER` and `--management-project=projects/PROJECT_NUMBER`, without `--folder` and `--boundaries` |

Creating a `CapabilityConfig` enables the matching service APIs on the management project, such as `agentregistry.googleapis.com` for `agent-management`.

## Notes

- Preview: the Pre-GA Offerings Terms apply, and support might be limited.
- Membership is dynamic. A project joins when a matching tag value is bound to it or inherited from a parent, and also when it is created in, undeleted in, or moved into the folder or organization and matches. It leaves when the tag is unbound or changed, or when it is deleted or moved out. Leaving a boundary doesn't delete the infrastructure.
- Changing tags therefore changes what the management project can discover and manage. Tags on a folder or organization are inherited by child projects unless a project overrides them with a different value.
- Within one parent, boundaries are mutually exclusive: a project belongs to at most one boundary per parent node. With boundaries on several ancestors, it can belong to one at each level.
- A `Boundary` can't be deleted while it is attached to a `CapabilityConfig`.
- To go back from a tag key to an untagged boundary, run `boundary-configs update` with `--clear-tag-key`, when no boundaries exist under the parent.
- You can't create a boundary or capability configuration on a folder that already has the legacy `app-management` (an app-enabled folder) enabled.
- The guide lists only `AGENT_MANAGEMENT` (`agent-management`) as a supported capability, while the `gcloud` help for `--types` also accepts `app-management`.
- Tag roles, corrected from the official docs: the guide lists both Tag User and Tag Administrator under "Attach tags to member projects". The tags guide gives Tag User, on the tag value and the target resource, for attaching and removing tags, and Tag Administrator for tag definitions. The permissions listed for `roles/resourcemanager.tagAdmin` include no `createTagBinding` permission.
- Not in the official docs: management boundaries are not principal access boundary policies, which limit the resources that principals can access.
- Source: https://docs.cloud.google.com/resource-manager/docs/manage-capability-configs
- Source: https://docs.cloud.google.com/resource-manager/docs/boundaries-and-capabilities-overview
- Source: https://docs.cloud.google.com/resource-manager/docs/tags/tags-creating-and-managing (tag roles)
- Source: https://docs.cloud.google.com/resource-manager/docs/tags/tags-overview (where tag keys can be created)
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/resourcemanager (tag role permissions)
- Source: https://docs.cloud.google.com/resource-manager/docs/release-notes (October 30, 2026 entry)
- Retrieved 2026-12-24. Content is CC BY 4.0; code samples are Apache 2.0.

## Related

- [organization-resource.md](./organization-resource.md)
- [../projects-folders/resource-hierarchy.md](../projects-folders/resource-hierarchy.md)
- [../../gcloud/resource-manager/resource-manager-boundaries.md](../../gcloud/resource-manager/resource-manager-boundaries.md)
- [../../gcloud/resource-manager/resource-manager-capability-configs.md](../../gcloud/resource-manager/resource-manager-capability-configs.md)
- gcp-agent-platform (Agent Registry)
