---
source: https://docs.cloud.google.com/recaptcha/docs/prepare-environment
---

# Prepare your environment for Fraud Defense

Select or create a Google Cloud project, enable the reCAPTCHA Enterprise API, and get the IAM roles needed to set up Google Cloud Fraud Defense.

## Signature / Usage

### Select or create a project

Sign up for a Google Account, then select or create a Google Cloud project on the project selector page of the Google Cloud console.

- Select a project: selecting a project doesn't require a specific IAM role; you can select any project that you've been granted a role on.
- Create a project: you need the Project Creator role (`roles/resourcemanager.projectCreator`), which contains the `resourcemanager.projects.create` permission.

### Enable the API with gcloud

Set the project (replace `PROJECT_ID` with your project ID):

```bash
gcloud config set project PROJECT_ID
```

Enable the reCAPTCHA Enterprise API:

```bash
gcloud services enable recaptchaenterprise.googleapis.com
```

Verify that the API is listed among the enabled APIs:

```bash
gcloud services list --enabled
```

### Configure roles and permissions

Ask your administrator to grant you the following IAM roles on the project:

- reCAPTCHA Enterprise Admin (`roles/recaptchaenterprise.admin`)
- reCAPTCHA Enterprise Agent (`roles/recaptchaenterprise.agent`)

## Notes

- Enabling Fraud Defense does not require billing on the project. Enabling billing is recommended so the site remains protected after you exceed the free monthly usage limit.
- Permissions may also come from custom roles or other predefined roles.
- What the two roles open (IAM roles reference, https://docs.cloud.google.com/iam/docs/roles-permissions/recaptchaenterprise): reCAPTCHA Enterprise Admin gives "Access to view and modify reCAPTCHA Enterprise keys" (it includes `recaptchaenterprise.*`, for example `recaptchaenterprise.keys.delete` and `recaptchaenterprise.keys.retrievelegacysecretkey`); reCAPTCHA Enterprise Agent gives "Access to create and annotate reCAPTCHA Enterprise assessments".
- The console path is the Google Cloud console **reCAPTCHA Enterprise API** page and **Enable**; Cloud Shell can be used for the gcloud commands.
- General IAM and project administration belong to the `gcp-foundation` skill.
- Source: https://docs.cloud.google.com/recaptcha/docs/prepare-environment (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [keys.md](./keys.md)
- [implementation-workflow.md](./implementation-workflow.md)
