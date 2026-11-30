---
source: https://docs.cloud.google.com/apigee/docs/api-platform/system-administration/spaces/create-spaces
---

# Apigee Spaces: overview and managing Spaces

This page applies to Apigee and Apigee hybrid. Apigee Spaces provides identity-based isolation and grouping of API proxies, shared flows and API products within an Apigee organization, with IAM policies set per Space; resources created under a Space inherit its policies. Spaces work with Subscription and Pay-as-you-go organizations (including hybrid-enabled and data-residency organizations); Apigee hybrid must be version 1.13 or higher.

Data residency: send the Apigee API requests on this page to `https://REGIONAL_ENDPOINT/v1/...` instead of `https://apigee.googleapis.com/v1/...`, where `REGIONAL_ENDPOINT` is `CONTROL_PLANE_LOCATION-apigee.googleapis.com` (data residency at rest only) or `apigee.CONTROL_PLANE_LOCATION.rep.googleapis.com` (advanced data residency); see drz-concepts.md in the `apigee-provisioning` category.

## Signature / Usage

Authenticate first:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
export TOKEN="$(gcloud auth print-access-token)"
```

### Create a Space

Needs `apigee.spaces.create` (included in `Apigee Organization Admin`).

```bash
curl -X POST -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
    "https://apigee.googleapis.com/v1/organizations/ORG_NAME/spaces" \
    --data-raw '{
       "name":"SPACE_NAME",
       "displayName":"DISPLAY_NAME"
    }'
```

### Add a member and role

Needs `apigee.spaces.setIamPolicy`. Use the `group:` prefix instead of `user:` for a Google Group.

Caution: the source says that calling `setIamPolicy` on a space "creates a new IAM policy that replaces the existing policy", so after this request the space has only the binding it sends. To add a member to an existing space, read the current policy with `getIamPolicy` (under "Remove a member") and send it back with the new member added. The Apigee v1 Discovery document says that systems "are expected to put that etag in the request to `setIamPolicy` to ensure that their change will be applied to the same version of the policy"; without it, a change made by someone else after your `getIamPolicy` is overwritten.

```bash
curl -X POST -H "Authorization: Bearer $TOKEN" -H "Content-type: application/json" \
    "https://apigee.googleapis.com/v1/organizations/ORG_NAME/spaces/SPACE_NAME:setIamPolicy" -d \
      '{
        "policy":{
          "bindings":[
            {
              "members": ["user:USER_EMAIL"],
              "role": "roles/IAM_ROLE"
            }
          ]
        }
      }'
```

### Remove a member

`setIamPolicy` replaces the existing policy, so read the current policy first, then post the revised member list. Caution: The Apigee v1 Discovery document says that systems "are expected to put that etag in the request to `setIamPolicy` to ensure that their change will be applied to the same version of the policy"; without it, a change made by someone else after your `getIamPolicy` is overwritten.

```bash
curl -X GET -H "Authorization: Bearer $TOKEN" \
  "https://apigee.googleapis.com/v1/organizations/acme/spaces/blue:getIamPolicy"
```

```bash
curl -X POST -H "Authorization: Bearer $TOKEN" -H "Content-type: application/json" \
  "https://apigee.googleapis.com/v1/organizations/acme/spaces/blue:setIamPolicy" -d \
    '{
      "policy":{
        "bindings":[
          {
            "members": [
              "group:blue-team@acme.com",
              "user:user-a@acme.com",
              "user:user-c@acme.com"
            ],
            "role": "roles/apigee.spaceContentEditor"
          }
        ]
      }
    }'
```

### List, update and delete

```bash
curl -X GET -H "Authorization: Bearer $TOKEN" \
    "https://apigee.googleapis.com/v1/organizations/ORG_NAME/spaces"
```

```bash
curl -X PATCH -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
    "https://apigee.googleapis.com/v1/organizations/ORG_NAME/spaces/SPACE_NAME" \
      --data-raw '{
        "displayName":"DISPLAY_NAME"
      }'
```

```bash
curl -X DELETE -H "Authorization: Bearer $TOKEN" \
    "https://apigee.googleapis.com/v1/organizations/ORG_NAME/spaces/SPACE_NAME"
```

Deleting a Space that still has resources fails:

```text
{
  "error": {
    "code": 400,
    "message": "Space \"red\" has resources associated with it. Please delete the resources before deleting the space.",
    "status": "FAILED_PRECONDITION"
  }
}
```

## Options / Props

| Item | Description |
|---|---|
| `name` | Unique identifier, fewer than 63 characters, starts with a lowercase letter, lowercase characters only (see AIP-122: Resource names). Cannot be changed after creation. |
| `displayName` | Optional human-readable label; can be updated. |
| Maximum Spaces | 20 per Apigee organization |
| List QPS limit | 10 queries per second for `list` operations on API proxy, API product and shared flow endpoints |
| `apigee.spaces.create` / `.setIamPolicy` / `.list` / `.get` / `.update` / `.delete` | Permission needed for each operation; `Apigee Organization Admin` includes create. |
| `apigee.spaceContentEditor` | Contains many of the permissions to manage Space resources; recommended at a minimum for Space users. UI roles: **Content Editor**, **Content Viewer**. |

## Notes

- Adapted from the official docs: the source shows only `apigee.googleapis.com`; organizations created with data residency use the regional endpoints given in https://docs.cloud.google.com/apigee/docs/api-platform/get-started/drz-concepts (retrieved 2026-11-30).
- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Deleting a Space immediately removes Space members' access to the API proxies, shared flows and API products it owns and cannot be undone; delete or move its resources first. Try it in a disposable project first.
- `setIamPolicy` creates a new policy that replaces the existing one; to remove a member of a group, remove them from the group and rerun `setIamPolicy`.
- With the `resourcemanager.projects.setIamPolicy` permission, new UI members are automatically granted the **Apigee Space Console User** role at project level; otherwise a project administrator must grant it.
- The source also shows the Console steps and the `getIamPolicy` sample output, a single-Space `GET`, and the IAM role check/grant steps; they are omitted here. Limits: https://docs.cloud.google.com/apigee/docs/api-platform/reference/limits#spaces.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/system-administration/spaces/create-spaces and https://docs.cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Distance: IAM in general is covered by `gcp-foundation`; API proxies, shared flows and API products by `gcp-apigee`.

## Related

- [users-and-roles.md](./users-and-roles.md)
- [apigee-roles-and-iam-conditions.md](./apigee-roles-and-iam-conditions.md)
