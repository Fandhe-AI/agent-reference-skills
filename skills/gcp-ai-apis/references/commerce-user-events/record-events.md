---
source: https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/record-events
---

# Record real-time user events

How to record real-time user events for AI Commerce Search (formerly Vertex AI Search for commerce / Retail Search), which uses them to generate recommendations and search results. The procedures apply to both recommendations and search; events recorded once are usable by both. Methods: JavaScript pixel, Google Analytics 4 with Tag Manager (recommended), direct `userEvents.write` from a backend, Tag Manager alone, and server-side tagging.

## Signature / Usage

### JavaScript pixel (`detail-page-view`)

Adapted (not in the official docs): `experimentIds` is a list of strings in the Discovery document (`UserEvent.experimentIds`) and the same page's `write` example uses `['321']`, so the value is written as an array; the source has a bare string.

```javascript
  var user_event = {
    "eventType" : "detail-page-view",
    "visitorId": "visitor-id",
    "userInfo": {
        "userId": "user-id"
    },
    "experimentIds": ["experiment-id"],
    "productDetails": [
        {
          "product": {"id": "123"}
        }
    ]
  };
  var _gre = _gre || [];
  // Credentials for project.
  _gre.push(['apiKey', 'api-key']);
  _gre.push(['logEvent', user_event]);
  _gre.push(['projectId', 'project-id']);
  _gre.push(['locationId', 'global']);
  _gre.push(['catalogId', 'default_catalog']);
  (function() {
    var gre = document.createElement('script'); gre.type = 'text/javascript'; gre.async = true;
    gre.src = 'https://www.gstatic.com/retail/v2_event.js';
    var s = document.getElementsByTagName('script')[0]; s.parentNode.insertBefore(gre, s);
  })();
```

### `userEvents.write` from a backend

Adapted (not in the official docs): the source passes single-quoted JSON inside a double-quoted shell string, which is not valid JSON; the body is a double-quoted JSON object inside single quotes, with no other change.

```bash
export GOOGLE_APPLICATION_CREDENTIALS=/tmp/my-key.json
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     --data '{
         "eventType": "detail-page-view",
         "visitorId": "visitor0",
         "eventTime": "2020-01-01T03:33:33.000001Z",
         "experimentIds": ["321"],
         "attributionToken": "ABC",
         "attributes": {
            "example_text_attribute": {
              "text": ["text_1", "text_2"]
            },
            "example_number_attribute": {
               "numbers": [3.14, 42, 1.2345]
            }
         },
         "productDetails": [{
           "product": {
             "id": "abc"
           }
          }],
         "userInfo": {
           "userId": "abc",
           "ipAddress": "8.8.8.8",
           "userAgent": "Mozilla/5.0",
           "directUserRequest": true
         },
         "uri": "http://example",
         "referrerUri": "http://example",
         "pageViewId": "currentPageUri"
}' \
"https://retail.googleapis.com/v2/projects/PROJECT_ID/locations/global/catalogs/default_catalog/userEvents:write"
```

### `cloud_retail` data layer (Tag Manager)

```javascript
  dataLayer = dataLayer || [];
  dataLayer.push({
    'cloud_retail': {
      'eventType': 'home-page-view',
      'visitorId': 'visitor_a',
      'userInfo': {
        'userId': '789'
      },
    }
  });
```

## Options / Props

### Google Analytics Ecommerce to AI Commerce Search event mapping

| Google Analytics 4 | Enhanced Ecommerce | AI Commerce Search |
|---|---|---|
| `add_to_cart` | `add` | `add-to-cart` |
| `purchase` | `purchase` | `purchase-complete` |
| `view_item` | `detail` | `detail-page-view` |
| `view_item_list` or `view_search_results` | `impressions` | `search` (if combined with field `searchQuery`) |

## Notes

- Before you begin: a Google Cloud project with authentication set up, and a valid API key (for JavaScript Pixel or Tag Manager), or a valid service account with the Retail Editor Role (`roles/retail.editor`) assigned if using the API to write directly. Required components: attribution tokens (enable performance metrics for recorded events to capture first-time interactions based on previously provided recommendations or search results) and visitor IDs (required when recording user events).
- Tag Manager **User Event Data Source**: **Data Layer** (recommended; reuses the Google Analytics Ecommerce data layer, using the Google Analytics 4 schema if present and otherwise UA Enhanced Ecommerce, or a manually populated data layer; only `add-to-cart`, `purchase-complete`, `detail-page-view` and `search` events can be recorded), **Variable > Cloud Retail** (a Tag Manager variable with the required fields; when switching from the legacy **Data Layer > Cloud Retail** option, also create a **Data Layer > Variable** with key `cloud_retail`) or **Variable > Ecommerce** (Google Analytics Ecommerce schema from a custom variable chosen in **Read Ecommerce Data from User Variable**). The legacy options **Data Layer > Ecommerce** and **Data Layer > Cloud Retail** aren't available in new tags.
- Fields that can be overwritten on the Tag Manager tag: `visitorId`, `userInfo.userId`, `attributionToken` and `experimentIds`.
- Limits and thresholds: a bulk user event import can take up to 24 hours; each file must be 2 GB or smaller and at most 100 files can be included in a single import request. Having a few unjoined events is expected; at 5% or more of total user events, make sure the catalog is up to date, rejoin events and investigate why unjoined events are created. The **Events** tab of the console **Data** page shows events written or imported in the last year; metrics can take up to 24 hours to appear.
- Use `eventTime` in RFC 3339 format with an accurate timestamp per event, and avoid sequential events with identical timestamps. Keep event data continuous; gaps reduce model quality.
- Rejoin events recorded before or during the catalog import once it completes. Only successfully joined events are used for training; events for products missing from the catalog are discarded or mis-associated. Older products can be marked `OUT_OF_STOCK` instead of being removed from the catalog.
- `visitorId` must be consistent when recording events, importing events and sending prediction requests; inconsistent IDs return no error but degrade personalization. Use a consistent visitor ID source (client ID or `_ga` cookie) for historical and real-time events.
- Use a secure form of a unique identifier to keep users anonymous; you are responsible for redacting PII (such as email or home addresses).
- Real-time streaming has downsides: events are hard to reingest after errors or malformed data, custom analysis usually needs an export to BigQuery, and retrospective debugging is limited without a staging area.
- Search events from Google Analytics 4 are built by combining `view_item_list` and `search_term`; purchase events need a currency code.
- Mobile apps: no Swift or Kotlin client libraries are provided. Recommended: a backend proxy (such as a Google Cloud function or your own server) calling `userEvents.write`, which keeps API credentials off the device; or GA4 on the app streaming to a server-side Tag Manager container. The Cloud Retail server-side tag is a legacy tag whose data source is the Google tag stream in the GA4 schema.
- JavaScript pixel and Tag Manager use an API key in the page. The setup page says not to add website application restrictions (some privacy settings do not pass the referrer URL) and to add an API restriction to `https://retail.googleapis.com/*`; add that restriction to real keys (https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/setting-up). Single-page applications aren't officially supported by the JavaScript pixel.
- Google Analytics 4: record an event by passing URL-encoded raw GA4 JSON to `userEvents.collect` with `prebuilt_rule=ga4_bq`; the source's example sends the API key in the URL query (`?key=EXAMPLEKEY1`), so restrict the key as above. The example is omitted, and so is the abbreviated Google Analytics 360 snippet that sets `visitorId` from `tracker.get('clientId')` (if you imported events with Google Analytics 360, set `visitorID` to the Google Analytics client ID, which is only part of the full _ga cookie name).
- The `write` sample sets `GOOGLE_APPLICATION_CREDENTIALS=/tmp/my-key.json`, a service account key file path from the source; see the `gcp-foundation` skill for credentials in general.
- Errors: check the Monitoring page of the console or, in Chrome DevTools, the `userEvent:collect` request (`200` is healthy; a `400` such as "'visitorId' is required, and cannot be empty" needs debugging). Set up Cloud Monitoring alerts for recording outages.
- Corrected from the official docs: the `write` example writes the body between `--data "{` and `}" \` with single-quoted keys and values such as `'eventType': 'detail-page-view',`, which is not valid JSON.
- Corrected from the official docs: the JavaScript pixel example sets `"experimentIds": "experiment-id",` (a string).
- Left out: the single-page-application HTML example, the Java `userEvents.write` example, the Tag Manager custom JavaScript variable and `onclick` data layer examples, and a `detail-page-view` data layer example that contains a `...` elision and mismatched brackets in the twin. Console and Tag Manager click-paths are summarized only. Tag Manager and Google Analytics themselves are products outside this skill.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/record-events (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [import-user-events.md](./import-user-events.md)
- [manage-user-events.md](./manage-user-events.md)
- [ingest-user-events-overview.md](./ingest-user-events-overview.md)
