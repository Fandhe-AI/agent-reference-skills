---
source: https://docs.cloud.google.com/recaptcha/docs/migration-overview
---

# Migrate reCAPTCHA Classic to Google Cloud

Explains the migration of reCAPTCHA Classic to reCAPTCHA Enterprise on Google Cloud: why to migrate, the automatic process, and the impact on existing implementations. Whether you migrate your keys yourself (https://www.google.com/recaptcha/admin/migrate) or wait for the automated migration, your keys continue to function without code changes.

## Signature / Usage

Migrate a key with gcloud (example from gcloud 593.0.0 help):

```bash
gcloud recaptcha keys migrate test-key
```

### Automatic migration steps

1. A Google Cloud project is created to hold your existing keys.
2. Your project keys are associated with that project.
3. An email invitation is sent to accept ownership of the project (all owners of a key are invited to the same project). Invitations do not expire; keys keep working, but you must accept the project to create, delete, or modify keys.

### Migration timeline

All reCAPTCHA Classic customers must self-migrate or will be automatically migrated to Google Cloud:

- **Q3 2024**: New Classic keys are no longer allowed.
- **Q1 2025**: The first notification that informs customers to migrate using the self-migration tool is sent.
- **Q3 2025**: A follow-up notification is sent to customers that haven't yet migrated from Classic, which links directly to the migration tool in the Google Cloud console.
- **Q4 2025**: Begin automated migration of Classic keys.
- **Q1 2026**: Complete automated migration. API access locked for keys without a Google Cloud project.

### Over-quota behavior after migration

- `SiteVerify` requests that exceed their quota `fail open`: they return `success:true` with a score of `0.9`, and the API response includes an error message indicating that you exceeded the quota. This is designed to prevent valid users from being blocked, similar to the previous Classic reCAPTCHA policy, and is a change in API behavior for Enterprise keys.
- `CreateAssessment` requests that exceed their quota `fail closed`: the request returns a `Resource Exhausted (429)` HTTP error and no `Assessment` is created. Over-quota notifications and emails alert you about a missing billing account.

## Notes

- Free tier: 10,000 monthly assessments. Above that you must enable billing for the project; if you exceed the free tier after automigration without billing, reCAPTCHA returns an error for any new request.
- Existing v2 or v3 site keys keep working and no website code change is required, even if you do not accept the ownership invitation immediately. Migrate and create an assessment (https://docs.cloud.google.com/recaptcha/docs/using-features) to use the advanced features. The source says the team migrates your Classic accounts automatically in October if you do not.
- Google Workspace users: ask your administrator to turn on the Google Cloud service in the Google Admin console. With an existing Google Cloud organization you can migrate the created project into it, or create a new key in an existing project.
- If the administrator or owner of the Classic key is no longer active, automatic migration still proceeds and you cannot reclaim the migrated project; create a new key in a project you can access and update your integration.
- The reCAPTCHA Admin console (https://www.google.com/recaptcha/admin) stays available for historical data and Classic configuration, but key configuration changes must be made in the Google Cloud console. If you have not accepted ownership, it redirects you to accept it.
- Benefits listed: simplified technology, stronger compliance (data processor instead of data controller), access to Account defense and Password defense, and terms-of-service issues resolved.
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/recaptcha/keys/migrate (gcloud 593.0.0 help); the twin has no code.
- Source: https://docs.cloud.google.com/recaptcha/docs/migration-overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [reconcile-legacy-terminology.md](./reconcile-legacy-terminology.md)
- [migration-v1.md](./migration-v1.md)
- [create-key-website.md](./create-key-website.md)
