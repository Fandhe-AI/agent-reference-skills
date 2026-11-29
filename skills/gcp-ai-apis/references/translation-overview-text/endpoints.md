---
source: https://docs.cloud.google.com/translate/docs/advanced/endpoints
---

# Global and multi-regional endpoints

Cloud Translation - Advanced offers a global endpoint and EU and US multi-regional endpoints. With a multi-regional endpoint, data at rest and machine learning processing stay within the continental boundaries of the EU or US, which matters when data location must be controlled for local regulatory requirements. Without a specified endpoint, the global endpoint is used.

## Signature / Usage

### Translate text through a multi-regional endpoint (REST)

`ENDPOINT` is for example `translate-eu.googleapis.com`; `LOCATION` must be a region inside the continental boundary of the endpoint (for the EU endpoint, a region in Europe such as `europe-west1`).

```text
POST https://ENDPOINT/v3/projects/PROJECT_NUMBER_OR_ID/locations/LOCATION:translateText
```

```json
{
  "model": "projects/PROJECT_NUMBER_OR_ID/locations/LOCATION/models/general/base",
  "sourceLanguageCode": "en",
  "targetLanguageCode": "de",
  "contents": ["Come here!"]
}
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "x-goog-user-project: PROJECT_NUMBER_OR_ID" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://ENDPOINT/v3/projects/PROJECT_NUMBER_OR_ID/locations/LOCATION:translateText"
```

The response from the source:

```text
{
  "translations": [
    {
      "translatedText": "Komm her!",
      "model": "projects/PROJECT_NUMBER_OR_ID/locations/LOCATION/models/general/base"
    }
  ]
}
```

## Notes

- Endpoints: `translate.googleapis.com` (global, used by default when no endpoint is specified), `translate-eu.googleapis.com`, `translate-us.googleapis.com`.
- Differences of multi-regional endpoints from the global endpoint: text translations that use custom AutoML models are not supported (only the pre-trained NMT model can be used); features that are not GA (still in Preview) are not supported; calls through the global endpoint cannot access resources created by using a multi-regional endpoint, and calls through a multi-regional endpoint cannot access resources created by using the global endpoint.
- Organization policy administrators can restrict the regions available for Cloud Translation - Advanced resources by creating a resource locations constraint; if set, users can create resources only in a particular location.
- With client libraries, set the API endpoint as part of the client options. The source points to the Cloud Natural Language API guide "Setting the location using client libraries" for examples (https://docs.cloud.google.com/natural-language/docs/locations#setting_the_location_using_client_libraries).
- The source's multi-regional example uses the model `.../models/general/base` as written.
- The source also shows a PowerShell variant of the request.
- Source: https://docs.cloud.google.com/translate/docs/advanced/endpoints (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [api-overview.md](./api-overview.md)
- [migrate-to-v3.md](./migrate-to-v3.md)
- [translate-text.md](./translate-text.md)
