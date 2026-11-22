---
source: https://docs.cloud.google.com/gemini/enterprise/docs/use-vpc-service-controls
---

# Use VPC Service Controls with Gemini Enterprise

To secure a Gemini Enterprise app and mitigate data exfiltration you must configure a VPC Service Controls perimeter that restricts the Discovery Engine API, and you can gate access further with Access Context Manager access levels.

## Signature / Usage

Set up the perimeter: use a new or existing perimeter, add the project that contains the Gemini Enterprise app to its protected resources, and add the Discovery Engine API (`discoveryengine.googleapis.com`) to its restricted services. Google recommends using dry run mode to test the perimeter before enforcing it.

The command below uses the gcloud flags "for creating dry-run spec for an **existing** Service Perimeter" (gcloud CLI 593.0.0 help of `gcloud access-context-manager perimeters dry-run create`). For a new perimeter, the same command takes the "Arguments for creating a dry-run spec for a new Service Perimeter." instead, such as `--perimeter-title`, `--perimeter-type`, `--perimeter-resources`, `--perimeter-access-levels` and `--perimeter-restricted-services` (see the help for the full list). Replace `ACCESS_POLICY_ID` with the ID of the access policy that contains the perimeter, and use access levels of that same policy ("access levels (in the same policy)").

Adapted (not in the official docs): `--restricted-services` names `discoveryengine.googleapis.com` instead of the gcloud help example's `storage.googleapis.com`, so that the dry run tests the Discovery Engine API that the step above restricts; `--policy=ACCESS_POLICY_ID` is added (the help: "`--policy=POLICY` The ID of the access policy."), so the command does not depend on the `access_context_manager/policy` property, and the access level path uses the same `ACCESS_POLICY_ID` instead of the help example's `a_policy`; the other values are the help example's.

```bash
gcloud access-context-manager perimeters dry-run create \
    my-perimeter --policy=ACCESS_POLICY_ID --resources="projects/0123456789" \
    --access-levels="accessPolicies/ACCESS_POLICY_ID/accessLevels/a_level" \
    --restricted-services="discoveryengine.googleapis.com"
```

## Notes

- After the perimeter is enabled and the Discovery Engine API is listed as a restricted service: the `discoveryengine.googleapis.com` API can no longer be accessed from the public internet (for the project that you added "to the list of protected resources within the service perimeter", subject to the ingress rules; for existing data stores the source does not say which traffic is controlled, see the item on existing data stores below, so check the controls on the actual traffic path before relying on them); access to the Gemini Enterprise user interface is blocked, except where allowed by ingress rules; and creating new data stores (which back Gemini Enterprise actions) is blocked until an administrator adds the required data sources and egress domains to the corresponding managed organization policy constraints. Existing data stores continue to work without any further action.
- To let administrators create a new data store inside the perimeter, add the data source to the **Restrict allowed data sources for data connectors** managed organization policy constraint (this automatically permits its well-known essential domains, for example `graph.microsoft.com` and `api.atlassian.com`). If the data store needs domains unique to your organization (for example `cymbal.atlassian.net` or `cymbal.com`), add them to the **Restrict egress domains for data connectors** managed organization policy constraint.
- To gate access with Access Context Manager, the source creates a basic access level in the console (Basic mode, title `corp-public-block`, return TRUE when the condition is met, IP Subnetworks set to Public IP with your external IP address range).
- Enforcing a VPC Service Controls perimeter on a project with existing data stores is not supported: delete and then recreate the data store to apply the service controls. Not in the official docs: delete an existing data store only after you have confirmed that you can recreate it inside the perimeter (the required data sources and egress domains are allowed in the managed organization policy constraints, the ingestion source is still available, and you have recorded the data store settings and ACLs to restore), and after you have identified the apps connected to it and confirmed how each one gets the recreated data store back, or that the app can be recreated: an app connected to a single data store can't replace its data store through `engines.patch` (see `references/gemini-enterprise-overview-apps/apps-data-stores.md` of this skill); if neither is confirmed, don't delete the data store. Otherwise search over that data is unavailable until the data store is restored. Deleting a data store is destructive; try it in a disposable project first. The source also says that existing data stores "continue to work without any further action", and that recreating one "applies the service controls and lets traffic flow correctly." It does not say which traffic is controlled for existing data stores; it says "Enforcing a VPC Service Controls perimeter on a project with existing data stores is not supported." If you need the perimeter enforced on a data store, follow its delete-and-recreate steps.
- Data stores created before the perimeter was enabled, and services previously enabled by request through a Google representative, keep working; only creating new ones is gated because new data stores (which back actions such as sending an email or creating a Jira ticket) are potential exfiltration paths.
- Gemini Enterprise apps are publicly accessible by default but require authentication and authorization. Access levels can restrict requests by device type and operating system (needs a Chrome Enterprise Premium license), IP address and user identity. The reference architecture in the source uses a public IP subnetwork access level to build the access policy.
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/access-context-manager/perimeters/dry-run/create (gcloud 593.0.0 help): it creates a dry-run configuration for an existing perimeter with protected resources and restricted services. Its values are the help's generic examples except `--restricted-services`, which the help writes as `"storage.googleapis.com"` and which is `discoveryengine.googleapis.com` here, the added `--policy=ACCESS_POLICY_ID`, and the policy in the access level path; for Gemini Enterprise, the protected resource is the project that contains the app. The source page itself shows no command.
- Adapted from the official docs: the dry-run command from the gcloud CLI 593.0.0 help restricts `discoveryengine.googleapis.com` instead of the help example's `storage.googleapis.com`, matching the restricted service of the step above, and names the access policy with `--policy=ACCESS_POLICY_ID` (the help lets the policy come from a fully specified perimeter name, `--policy` or the `access_context_manager/policy` property); parsed with that gcloud CLI.
- Source: https://docs.cloud.google.com/gemini/enterprise/docs/use-vpc-service-controls (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [security-overview.md](./security-overview.md)
- [org-policy-custom-constraints.md](./org-policy-custom-constraints.md)
