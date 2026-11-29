---
source: https://docs.cloud.google.com/recaptcha/docs/manage-keys
---

# Edit or delete reCAPTCHA keys

Edit some attributes of a reCAPTCHA key or delete a key from the Google Cloud console, gcloud or the REST API. Requires `roles/recaptchaenterprise.admin`.

## Signature / Usage

### Edit a key

In the console: **reCAPTCHA** page, **Keys** tab, **View key actions**, **Edit key**, edit the fields and click **Update key**. Otherwise use `gcloud recaptcha keys update` or the `projects.keys.patch` REST method (https://docs.cloud.google.com/recaptcha/docs/reference/rest/v1/projects.keys/patch). Example (gcloud 593.0.0 help):

```bash
gcloud recaptcha keys update test-key --labels="foo=bar" --web \
    --domains=test.com.mx
```

### Delete a key

In the console: **reCAPTCHA** page, **Keys** tab, **View key actions**, **Delete key**, then enter `DELETE` in the confirmation dialog and click **Delete**. Otherwise use `gcloud recaptcha keys delete` or the `projects.keys.delete` REST method (https://docs.cloud.google.com/recaptcha/docs/reference/rest/v1/projects.keys/delete). Example (gcloud 593.0.0 help):

```bash
gcloud recaptcha keys delete test-key
```

## Notes

- Only some attributes can be edited. The platform type cannot be changed (a website key cannot become an Android or iOS key). Changes to key settings or the allowed domain list can take up to 30 minutes to take effect.
- Deleting a key used by an active integration can cause the website or mobile application to show errors to users, and reCAPTCHA API calls return errors. Deleted keys cannot be recovered. Try deletion in a disposable project first.
- The **Keys** tab has **Table** and **Cards** views; with many keys only **Table** is available.
- Snippets taken from https://docs.cloud.google.com/sdk/gcloud/reference/recaptcha/keys/update and https://docs.cloud.google.com/sdk/gcloud/reference/recaptcha/keys/delete (gcloud 593.0.0 help); the manage-keys twin has no code.
- To check a key's version (`v2` or `v3`) or retrieve the legacy secret key, see reconcile-legacy-terminology.md.
- Source: https://docs.cloud.google.com/recaptcha/docs/manage-keys (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-key-website.md](./create-key-website.md)
- [create-key-mobile.md](./create-key-mobile.md)
- [reconcile-legacy-terminology.md](./reconcile-legacy-terminology.md)
