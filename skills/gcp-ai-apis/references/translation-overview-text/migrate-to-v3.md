---
source: https://docs.cloud.google.com/translate/docs/migrate-to-v3
---

# Migrate to Advanced from Basic

Existing Cloud Translation - Basic (v2) users who want newer features such as glossaries and AutoML models must migrate to Cloud Translation - Advanced (v3). Migration means using IAM, service accounts and the Advanced client libraries, which require resource names that include the project and location.

## Signature / Usage

### Migration steps

1. Take inventory of Google Cloud projects, applications, and users that access the Basic API; provide service accounts and update them to use the Advanced client libraries.
2. Set up service accounts and authentication for the application.
3. Use IAM roles to set permissions on service accounts.
4. Enable Cloud Translation - Advanced for the project. If AutoML models are used with Advanced, enable AutoML as well (see the Setup guide).
5. Use the Advanced client libraries and methods. Requests must include the project number (or project ID) and the project location, such as `global` or `us-central1`.
6. Check that the size of translation requests to Advanced does not exceed the limit (see Notes).
7. Plan translation request quota monitoring. Both versions of the API share the same daily and monthly quotas.
8. Review any potential changes in billing.

### Resource names

```text
projects/MY_PROJECT/locations/us-central1/...
```

```text
https://translation.googleapis.com/v3/projects/my-project/locations/us-central1/supportedLanguages
```

## Notes

- Authentication: Basic accepts API keys or service accounts. Advanced has features that require customer-managed resources with IAM role and permissions management, so API keys cannot be used; use service accounts.
- IAM: for Basic, service accounts are used for authentication only, and any call works regardless of the service account's permissions; for Advanced the permissions apply (for example, assign `roles/cloudtranslate.user` to translate text).
- Models: Basic uses a pre-trained NMT model by default and can also call the standard Translation LLM (no customized models; see [translate-text-models-transliteration.md](./translate-text-models-transliteration.md)); Advanced can use the pre-trained NMT model, the Translation LLM, or a custom AutoML Translation model.
- Client libraries: the Advanced client libraries and methods differ from Basic; calls to Advanced require resource names (a qualified name that includes the project and its location).
- Content limit per request: the recommended maximum is 5K characters (code points); the more characters, the higher the response latency. The maximum for Advanced is 30K code points per request; Basic has a maximum request size of 100K bytes.
- All resources in a single Advanced request must have the same location. Currently only `global` and `us-central1` locations are supported. All custom resources (AutoML models, glossaries, long-running operations) must use `us-central1`; `us-central1` can also be used with general translation models and language detection; `global` can only be used with general translation models and language detection.
- Advanced also provides multi-regional endpoints such as `translate-eu.googleapis.com` to keep data handling within the EU. This is a unique endpoint for EU and not a location setting on the global API.
- Requests larger than the maximum are rejected with `400 INVALID_ARGUMENT` regardless of the available quota.
- Service accounts used for translation requests need permissions to access the NMT and AutoML models, which can be located in different projects (for example a central project holding the models). AutoML models or Cloud Storage features also need the roles of those services.
- AutoML mentions on this page are kept as the source writes them; this page's source does not state their current status (the AutoML Translation deprecations page does, see the Deprecated line below).
- Pricing: see https://cloud.google.com/translate/pricing.
- The source also links an Advanced translate text quickstart and the Advanced "Translating text" page.
- Deprecated: "| Feature | Deprecated date | Shutdown date | Details |" and "| AutoML Translation | September 16, 2024 | September 30, 2025 | Migrate your applications to Cloud Translation - Advanced to replicate the functionality of AutoML Translation. |" Source: https://docs.cloud.google.com/translate/automl/docs/deprecations (retrieved 2026-11-28)
- Source inconsistency: this page says "When you request a translation by using Cloud Translation - Basic, Google uses a pre-trained Neural Machine Translation (NMT) model."; the Translating text page says "To use the standard `Translation LLM` model in Cloud Translation - Basic API, pass its full resource name in the `model` parameter." and "The Cloud Translation - Basic API supports only standard NMT and standard LLM models, not customized models." The Models line above follows the Translating text page.
- Source: https://docs.cloud.google.com/translate/docs/migrate-to-v3 (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/translate/docs/translate-text (retrieved 2026-11-28)

## Related

- [api-overview.md](./api-overview.md)
- [access-control.md](./access-control.md)
- [endpoints.md](./endpoints.md)
