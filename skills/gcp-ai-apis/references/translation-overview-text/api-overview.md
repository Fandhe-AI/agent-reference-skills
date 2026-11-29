---
source: https://docs.cloud.google.com/translate/docs/api-overview
---

# Overview of the Cloud Translation API

Cloud Translation API translates text for more than 100 language pairs and can detect the source language. It comes in two editions: Basic (v2 client libraries, API keys or service accounts; the Google NMT model by default, and the standard Translation LLM when its full model resource name is passed in `model`; no customized models) and Advanced (v3 client libraries, service accounts with IAM roles, choice of models, glossaries, batch and document translation).

## Signature / Usage

### Advanced (v3) text translation endpoint

Snippet taken from https://docs.cloud.google.com/translate/docs/translate-text

```text
POST https://translation.googleapis.com/v3/projects/PROJECT_NUMBER_OR_ID:translateText
```

## Options / Props

### Edition comparison

The table is the source's own. Its "Translate with the Translation LLM" row (Basic: No) conflicts with the Translating text and Translation LLM pages, which call the standard Translation LLM through Basic; customized models need Advanced (see Notes).

| Feature | Basic | Advanced |
|---|---|---|
| Translate with the NMT model | Yes | Yes |
| Translate with the Translation LLM | No | Yes |
| Translate with Adaptive Translation models | No | Yes |
| Translate with custom models | No | Yes |
| Translate multiple strings in a single request | Yes | Yes |
| Batch translations with Cloud Storage | No | Yes |
| Translate documents | No | Yes |
| Glossary support (control terminology) | No | Yes |
| Train custom models | No | Yes |
| Language Detection | Yes | Yes |
| Integrated REST API | Yes | Yes |
| Integrated gRPC API | No | Yes |
| Service Account | Yes | Yes |
| API Key | Yes | No |
| Audit logging | No | Yes |
| Supports HTML | Yes | Yes |
| Supports 100+ Languages | Yes | Yes |
| Romanization support | No | Yes |
| Transliteration support | No | Yes |
| Adaptive Translation | No | Yes |
| Multi-regional endpoint support | No | Yes |
| VPC Service Controls support | No | Yes |

### Advanced API IAM roles

| Role | Role ID | Description |
|---|---|---|
| Cloud Translation API Viewer | `roles/cloudtranslate.viewer` | Can access get and list operations. |
| Cloud Translation API User | `roles/cloudtranslate.user` | Includes the permissions of `roles/cloudtranslate.viewer`. Can translate text using Google's NMT model and custom NMT models in online and asynchronous (batch) mode. Can use Document Translation. Can detect language. Can list supported languages for NMT models. Can use glossaries for translation. |
| Cloud Translation API Editor | `roles/cloudtranslate.editor` | Includes the permissions of `roles/cloudtranslate.user`, and can create and delete glossaries, and cancel or delete long-running operations. |
| Cloud Translation API Admin | `roles/cloudtranslate.admin` | Includes the permissions of `roles/cloudtranslate.editor`, and can set IAM policies and grant IAM permissions for the Cloud Translation API. Has all IAM permissions for the Cloud Translation API. |

## Notes

- Cloud Translation API scales seamlessly and allows unlimited character translations per day. There are restrictions on content size for each request and request rates; quota limits can manage the budget. See https://docs.cloud.google.com/translate/quotas.
- No customer data or translations are used to improve Cloud Translation API models (see the Data usage FAQ, https://docs.cloud.google.com/translate/data-usage).
- Basic is a good fit for casual user-generated content such as chat, social media, or comments. For a new project the source suggests the Advanced edition, for better security, more features, and the new service improvements it will continue to make.
- Advanced features: model selection and customization; glossaries (custom dictionary, can also prevent words such as borrowed words or product names from being translated); batch requests (asynchronous, input from Cloud Storage buckets, run as a long-running operation, output written to a Cloud Storage bucket, inline requests for batch translation are not supported); Document Translation (PDF and DOCX, preserves format and layout, works with glossaries and customized NMT models); labels (user-defined key-value pairs on `TranslateText`, `BatchTranslateText` and `DetectLanguage` requests, forwarded to billing); regional endpoint.
- By default Advanced stores and processes resources in a global location, so there is no guarantee that resources remain within a particular location; use a regional endpoint to keep them within a location such as the European Union.
- Cloud Translation - Advanced API does not support API keys; add users and service accounts to one of the roles above. Custom IAM roles are possible (for example, create a glossary without deleting or updating existing glossaries).
- Pricing is per character sent, billed monthly; see https://cloud.google.com/translate/pricing (prices are not copied).
- Authentication, service accounts and IAM in general are covered by `gcp-foundation`.
- Snippet taken from https://docs.cloud.google.com/translate/docs/translate-text
- Source inconsistency: the API overview says Basic "only gives access to the unmodified Google Neural Machine Translation (NMT) model" and its edition comparison has "| Translate with the Translation LLM | No | Yes |". The Translating text page says "To use the standard `Translation LLM` model in Cloud Translation - Basic API, pass its full resource name in the `model` parameter." and "The Cloud Translation - Basic API supports only standard NMT and standard LLM models, not customized models.", and the Translation LLM page says "You can use the Cloud Translation - Basic (V2) REST API to call the standard `Translation LLM` model." So Basic can call the standard (Google-provided) NMT model and the standard Translation LLM; customized models, document translation and glossaries need Advanced.
- Source: https://docs.cloud.google.com/translate/docs/api-overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/translate/docs/translate-text (retrieved 2026-11-28)
- Source: https://docs.cloud.google.com/translate/docs/translation-llm (retrieved 2026-11-28)

## Related

- [overview.md](./overview.md)
- [translate-text.md](./translate-text.md)
- [migrate-to-v3.md](./migrate-to-v3.md)
- [access-control.md](./access-control.md)
- [endpoints.md](./endpoints.md)
