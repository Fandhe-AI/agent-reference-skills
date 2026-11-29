---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/access-control/access-control-iam
---

# Access Control with IAM

Sensitive Data Protection uses Identity and Access Management (IAM) to control access: you grant principals roles that give permissions on Sensitive Data Protection resources, usually through allow policies.

## Signature / Usage

### Grant a single role on a project, folder or organization

Replace `RESOURCE_TYPE` (`projects`, `resource-manager folders` or `organizations`), `RESOURCE_ID`, `PRINCIPAL` (for example `user:my-user@example.com`), `ROLE_NAME` and `CONDITION` (use `None` for no condition).

```bash
gcloud RESOURCE_TYPE add-iam-policy-binding RESOURCE_ID \
    --member=PRINCIPAL --role=ROLE_NAME \
    --condition=CONDITION
```

### Revoke a single role

```bash
gcloud RESOURCE_TYPE remove-iam-policy-binding RESOURCE_ID \
    --member=PRINCIPAL --role=ROLE_NAME
```

Example: revoke the Project Creator role from a service account for the project `example-project`.

```bash
gcloud projects remove-iam-policy-binding example-project \
      --member=serviceAccount:example-service-account@example-project.iam.gserviceaccount.com \
      --role=roles/resourcemanager.projectCreator
```

## Notes

- Placeholders: `RESOURCE_TYPE` is `projects`, `resource-manager folders`, or `organizations`; `RESOURCE_ID` is the project, folder or organization ID (project IDs are alphanumeric, like `my-project`; folder and organization IDs are numeric, like `123456789012`); `PRINCIPAL` usually has the form `PRINCIPAL_TYPE:ID`, for example `user:my-user@example.com` or `principalSet://iam.googleapis.com/locations/global/workforcePools/example-pool/group/example-group@example.com` (`user:` takes the email address of a Google Account, including `gmail.com` addresses and addresses with other domains; `domain:` takes a Google Workspace account or Cloud Identity domain; full list: https://docs.cloud.google.com/iam/docs/principal-identifiers); `ROLE_NAME` is `roles/SERVICE.IDENTIFIER` for predefined roles, `projects/PROJECT_ID/roles/IDENTIFIER` for project-level custom roles, or `organizations/ORG_ID/roles/IDENTIFIER` for organization-level custom roles; `CONDITION` is the condition to add to the role binding, or `None` for no condition. The `add-iam-policy-binding` response contains the updated IAM allow policy.
- Corrected from the official docs: the source says "For the principal type `user`, the domain name in the identifier must be a Google Workspace domain or a Cloud Identity domain." The IAM principals overview (https://docs.cloud.google.com/iam/docs/principals-overview, retrieved 2026-11-28) says "Any email address that's associated with a Google Account, also called a *managed user account*, can be used as a principal. This includes `gmail.com` email addresses and email addresses with other domains.", and describes a domain principal as "A Google Workspace account or Cloud Identity domain that represents a virtual group."; the Workspace / Cloud Identity condition applies to `domain:`, not to `user:`.
- Choose a role that includes only the permissions the principal needs.
- To grant the Owner role (`roles/owner`) on a project to a user outside your organization, or on a project not in an organization, use the Google Cloud console, not the gcloud CLI.
- Granting to an email alias or secondary domain can show the primary email address or primary domain in the allow policy.
- Inherited roles cannot be edited on the child resource; edit them where granted.
- To help avoid revoking any necessary roles, you can enable change risk recommendations (https://docs.cloud.google.com/recommender/docs/change-risk-recommendations), which generate warnings when you try to revoke project-level roles that Google Cloud has identified as important.
- Conditional access: conditions cannot be granted directly on Sensitive Data Protection resources; grant roles on a container (project, folder or organization) with conditions on the binding, and they are inherited. Condition attributes are resource attributes (service, type, name) and request attributes (time, access level, destination IP and port, URL path).
- The source also shows Console procedures and Windows PowerShell / cmd.exe variants of the commands (omitted).
- Roles and permissions: https://docs.cloud.google.com/sensitive-data-protection/docs/access-control/roles-permissions . IAM in general is in the `gcp-foundation` skill.
- Name: Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP); IAM roles stay `roles/dlp.*`.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/access-control/access-control-iam (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [service-accounts.md](./service-accounts.md)
