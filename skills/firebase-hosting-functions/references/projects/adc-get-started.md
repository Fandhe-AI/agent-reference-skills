---
source: https://firebase.google.com/docs/projects/adc/get-started
---

# Application Design Center (Preview)

Application Design Center (ADC) lets a platform team publish templates for infrastructure, and developers deploy Firebase projects from them. On this page, ADC does **not** mean Application Default Credentials.

## Signature / Usage

An ADC "application" corresponds to a Firebase project.

1. **Platform engineer: set up ADC.** Follow the [setup guide](https://docs.cloud.google.com/application-design-center/docs/setup), share the space with the team, create projects with a billing account in the folder, and configure a service account for the deployment.
2. **Platform engineer: create a template.** Add Firebase components in the [design canvas](https://docs.cloud.google.com/application-design-center/docs/design-application-templates#design_your_template), test the template, and add it to the shared catalog.
3. **Developer: use the template.** Configure an application draft, and deploy it to one of the prepared projects.
4. **Developer: write the app.** Add the Firebase configuration to the code, and publish Security Rules that fit the data model.

List the spaces that you can use:

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/design-center/spaces/list

```bash
gcloud design-center spaces list --project=my-project --location=us-central1
```

## Options / Props

| Role | On | Allows |
| --- | --- | --- |
| `roles/designcenter.admin` | Management project | Everything: spaces, catalogs, templates, deployment |
| `roles/designcenter.user` | Management project | Create templates; configure and deploy applications |
| `roles/iam.serviceAccountCreator` | Management project | Create the service account for the deployment |
| `roles/resourcemanager.projectIamAdmin` | Deployment project | Give the service account access |
| `roles/designcenter.applicationAdmin` | Management project | Full lifecycle of applications |
| `roles/designcenter.applicationEditor` | Management project | Configure and deploy from existing templates |

## Notes

- Supported Firebase products: AI Logic, Authentication, App Check, Cloud Firestore, and Security Rules.
- Members also need [Firebase IAM roles](./iam-overview.md) for the Firebase products and the console.
- In the official example template, Security Rules deny all access requests at first; the developer then changes them to fit the access model of the app.
- Templates cannot contain policies, such as allowed regions or IAM roles. Set regions on the folder or organization.
- The Firebase console and CLI do not list projects that ADC deployed. Open `https://console.firebase.google.com/project/PROJECT_ID/overview` directly.
- ADC uses Terraform. You can always get the Terraform code of an application.
- Source: https://firebase.google.com/docs/projects/adc/get-started (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Terraform](./terraform-get-started-1.md)
- [Environments in a development workflow](./dev-workflows-overview-environments.md)
