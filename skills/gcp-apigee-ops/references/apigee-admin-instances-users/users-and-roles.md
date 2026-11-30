---
source: https://docs.cloud.google.com/apigee/docs/api-platform/system-administration/users-roles-overview
---

# Users and roles, environment access, global users and Workforce Identity Federation

This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately). A user is an authenticated account that can access an organization and its entities (environments, API proxies, keystores). You grant access first in the Google Cloud project (broad, all environments) and then, optionally, in the Apigee UI per environment. Roles are IAM roles; permissions cannot be granted directly.

Data residency: send the Apigee API requests on this page to `https://REGIONAL_ENDPOINT/v1/...` instead of `https://apigee.googleapis.com/v1/...`, where `REGIONAL_ENDPOINT` is `CONTROL_PLANE_LOCATION-apigee.googleapis.com` (data residency at rest only) or `apigee.CONTROL_PLANE_LOCATION.rep.googleapis.com` (advanced data residency); see drz-concepts.md in the `apigee-provisioning` category.

## Signature / Usage

`TOKEN` in the commands on this page is your OAuth 2.0 access token; set it with `TOKEN="$(gcloud auth print-access-token)"`, which stores the token without printing it.

### Grant an IAM role on an Apigee resource (API form)

The pages in this group use the console and the Apigee UI (**Apigee > Management > Environments** > environment > **Access** tab > **+Grant Access** > enter the email, pick role(s), **Grant**). The pages merged here contain no API example of their own; the example below is the Spaces `setIamPolicy` call from the Spaces page, which shows the member and role binding shape.

Caution: the source says that calling `setIamPolicy` on a space "creates a new IAM policy that replaces the existing policy", so after this request the space has only the binding it sends; read the current policy with `getIamPolicy` and send it back with the new binding added. The Apigee v1 Discovery document says that systems "are expected to put that etag in the request to `setIamPolicy` to ensure that their change will be applied to the same version of the policy"; without it, a change made by someone else after your `getIamPolicy` is overwritten.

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

### Workforce Identity Federation

Before using the Apigee APIs or the gcloud CLI as a Workforce Identity Federation user, obtain a short-lived token from the Security Token Service (STS); after that no additional steps are needed. UI sign-in methods: an SSO link, the console (federated), or IdP-initiated sign-in (ask your Apigee administrator which one to use).

## Options / Props

### Where a role is assigned

| Level | Effect |
|---|---|
| Google Cloud project (Console) | The user has that role on all Apigee resources: all environments and resources within them (the project is the parent in the resource hierarchy). |
| Environment (Apigee UI) | Additive: the user's environment roles are a union with the Cloud roles, never superseding them. You do not need the same role per environment as at project level. The role list displays only predefined roles. |

Environment-level roles only affect resources under the hierarchy that includes Apigee Environment resources (for example `organizations.environments.deployments`).

### Account types accepted in **Grant Access**

| Account type | Example |
|---|---|
| Google account | `fred@gmail.com` |
| Google Group alias | `address@googlegroups.com` |
| Service account | `address@example.gserviceaccount.com` |
| Google Workspace domain | `address@example.com` |

### Global users (Apigee user model)

| Item | Description |
|---|---|
| User definition | First name, last name, email address, password (email and password are the credentials for the Apigee UI and API requests). |
| Predefined organization roles | Organization Administrator, Read-only Organization Administrator, Operations Administrator, Business User, User; custom roles with custom permissions can also be created. |
| Administrator roles | Read-only administrator and organization administrator. Organization administrators can create organizations and environments, add components, configure TLS/SSL, create additional administrators and perform all other administrative tasks. |
| Organization users vs developers | Organization users (global users in an organization with a role) build and maintain APIs. Developers build apps that consume the APIs, are not global users and cannot log in to the Apigee UI. App users are not defined or controlled by Apigee. |

### Workforce Identity Federation

| Item | Detail |
|---|---|
| Identity providers | Any IdP that supports OpenID Connect (OIDC) or SAML 2.0 (for example Azure AD, AD FS, Okta). |
| Supported organizations | Subscription and Pay-as-you-go organizations, including Apigee hybrid-enabled organizations; federated users can also create and manage evaluation organizations. |
| Preview features | Some Preview features may not be available to federated users; all GA features accessible in the Apigee UI are. |
| Unsupported | Cloud Code and VS Code for local development of Apigee APIs and proxies; the Apigee Connect API (`apigeeconnect.googleapis.com`) for Apigee hybrid organizations. |

## Notes

- Adapted from the official docs: the source shows only `apigee.googleapis.com`; organizations created with data residency use the regional endpoints given in https://docs.cloud.google.com/apigee/docs/api-platform/get-started/drz-concepts (retrieved 2026-11-30).
- Role recommendation from the source: when adding a normal user, set a role with a minimal permission set in the Console (for example `API Admin`), then add environment-scoped roles in the Apigee UI. This is not necessary for super users or administrators.
- Removing a user at the environment level does not remove project-level access. To revoke access entirely, also remove the user from the Google Cloud project. To change environment roles use **Actions > Edit** in the **Access** tab, then **OK** and **Update**; to remove use **Actions > Remove** and **Remove Access**. Before adding a user in the UI, grant that user access to the Google Cloud project.
- The `about-global-users` page defines organization roles by names (such as Operations Administrator and Business User) that differ from the IAM role names on the roles page; both are copied as the sources write them.
- Snippet taken from https://docs.cloud.google.com/apigee/docs/api-platform/system-administration/spaces/create-spaces (the pages merged here contain no code of their own).
- The source also shows the Console / Apigee UI steps for adding, removing and changing environment access; they are summarized above.
- Distance: IAM roles in general, Workforce Identity Federation setup and service accounts are covered by `gcp-foundation`.
- Sources, all retrieved 2026-11-30 (CC BY 4.0, code samples Apache 2.0):
  - https://docs.cloud.google.com/apigee/docs/api-platform/system-administration/users-roles-overview
  - https://docs.cloud.google.com/apigee/docs/api-platform/system-administration/manage-users
  - https://docs.cloud.google.com/apigee/docs/api-platform/system-administration/about-global-users
  - https://docs.cloud.google.com/apigee/docs/api-platform/system-administration/workforce-identity-federation-apigee

## Related

- [apigee-roles-and-iam-conditions.md](./apigee-roles-and-iam-conditions.md)
- [spaces.md](./spaces.md)
