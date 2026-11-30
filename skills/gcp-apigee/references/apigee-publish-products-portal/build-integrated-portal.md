---
source: https://docs.cloud.google.com/apigee/docs/api-platform/publish/portal/build-integrated-portal
---

# Integrated portal: features, data storage and portal management

The integrated portal is a simple-to-use portal, available to all Apigee users, to document and manage access to your APIs. It is an alternative to Drupal-based portal development. This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately). It also covers creating and managing portals (merged from the "Manage your portals" page).

## Signature / Usage

### Generate API reference documentation from an OpenAPI Specification

When you publish an API to the portal, API reference documentation is auto-generated from a snapshot of your OpenAPI Specification. The source tutorial points the portal at this URL:

Snippet taken from https://docs.cloud.google.com/apigee/docs/api-platform/publish/portal/get-started/publish-api

```text
https://raw.githubusercontent.com/apigee/api-platform-samples/master/default-proxies/helloworld/openapi/mocktarget3.0.yaml
```

### Create, build, edit, view and delete a portal

Go to Distribution > Portals in the Apigee in Cloud console. Create a portal with **+ Create** (name, read-only domain, description), open a portal to build its content, use **More > Edit** to change the name and description, **More > View live portal** to open it in a new tab, and **More > Delete** (type `DELETE` and confirm) to delete it.

## Options / Props

### Key features

| Feature | Benefits |
|---|---|
| Portal content development | Page editor, Markdown and HTML, menus for navigation. |
| Portal look-and-feel | Customize with SCSS style sheets and personalized branding. |
| API documentation | Auto-generate API reference documentation from OpenAPI Specifications. |
| Self-service registration | Self-service registration for developers to build apps. |
| Audience management | Control who can access portal content and APIs. |
| Analytics | Configure Google Analytics and custom analytics tracking. |
| Advanced customizations | Customize your domain, add custom registration fields, extend with scripts, configure email. |

### Built-in security features

| Feature | Addresses |
|---|---|
| Requires HTTPS and transport layer security (TLS) | Enforces encrypted communication |
| `apigee.io` domain registration with the Public Suffix List | Disallows "supercookies" on subdomains of `apigee.io` |
| Sanitization of form input; site-wide JavaScript injection restricted to administrators | Guards against HTML, SQL or backend injection attacks |
| `x-content-type-options: nosniff` | Disallows browsers from guessing MIME types |
| `x-frame-options: deny` | Disallows embedding portal content into an iFrame |
| `x-xss-protection: 1` | Disallows pages from loading when reflected cross-site scripting (XSS) attacks are detected |
| CSRF tokens | Guards against cross-site request forgery |
| Google Cloud data encryption at rest, Google user data and retention policies, log and debug data retention (6 weeks) | Customer data protections |

### Portal roles

| Role | Description |
|---|---|
| Portal Administrator | Full CRUD permissions for integrated portals. Not currently visible in the UI; assign it with a `gcloud projects add-iam-policy-binding` command using `--role=roles/apigee.portalAdmin`. |
| Organization Administrator | Super user with full CRUD access to resources in the organization (Apigee-specific role). |
| Read-only Organization Administrator | Read-only access to resources in the organization (Apigee-specific role). |

### Sample portal starter pages

| Page | Description |
|---|---|
| Home | Home page (`index.html`), demonstrates Angular Material components. |
| Get Started | Sample content page. |
| APIs | Auto-generated list of published APIs; not editable directly and not in the pages list; style with the portal theme editor. |
| My Apps | Auto-generated list of registered apps for an authorized user; not editable directly. |
| Sign in | Included automatically; you can customize the logo and add custom registration fields to the Create Account page. |
| Terms and Conditions | Sample terms and conditions page. |

### Portal creation fields

| Field | Description |
|---|---|
| Name | Letters, numbers, spaces, and period (.), comma (,), dash (-) or underscore (_). Must be unique across all organizations. A deleted portal's name cannot be reused immediately because the portal is stored temporarily in the Trash folder. |
| Domain | Read only; default `orgname-portalname.apigee.io` (portal name lowercased with spaces removed). The default URL cannot be modified after creation; you can create a custom domain. |
| Description | For internal use only; not displayed on the live portal. |

## Notes

- Applicability: Apigee and Apigee hybrid; Apigee Edge is documented separately.
- Integrated portals are not FedRAMP authorized.
- The portal acts as a client to Apigee: all interactions are initiated by the portal and Apigee only responds. App registration and API keys are stored on Apigee only, not on the portal; an administrator can modify them in the Apigee UI or management API.
- Developer accounts: with the built-in identity provider the account is stored in the identity provider and shown on the Users page; with the SAML identity provider a shadow record is stored at sign-in; after a user registers a developer app the account is synced to Apigee (Developers page). The email address is the primary key and must be unique; Apigee generates a unique developer ID per organization. Stored fields: first and last name, email, username, portal account status, portal role, role-based permissions, and teams (if enrolled in the Preview of the teams feature).
- Creating accounts manually in the Apigee UI on behalf of portal users is not recommended, so that accounts on the portal and Apigee stay in sync. Deleting a portal user does not delete the app developer on Apigee, and deleting a developer on Apigee does not delete the user account from the identity provider.
- Developer teams (Preview): you must enroll in the Preview of the teams feature. Team name, description, members and roles, assigned apps, audiences and creation time are stored on Apigee; a unique auto-generated email address is the primary key.
- You can create a maximum of 10 portals in your organization. When you delete a portal, existing app registrations and API keys of individual developers are not impacted, but all team-related app registrations and API keys are deleted (destructive; try it in a disposable organization first).
- The sample portal theme uses material design theming and SCSS.
- The source also shows the Console steps and screenshots.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/publish/portal/build-integrated-portal (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/publish/portal/manage-portals (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/apigee/docs/api-platform/publish/portal/get-started/publish-api (retrieved 2026-11-30; the two source pages have no fenced code of their own).

## Related

- [intro-portals.md](./intro-portals.md)
- [publish-api.md](./publish-api.md)
- [adding-developers-your-api-product.md](./adding-developers-your-api-product.md)
