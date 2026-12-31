---
source:
  - https://docs.slack.dev/enterprise-search
  - https://docs.slack.dev/enterprise-search/developing-apps-with-search-features
  - https://docs.slack.dev/enterprise-search/enterprise-search-access-control
---

# Enterprise Search apps

Custom steps that let Slack search external sources in real time.

## Signature / Usage

Manifest `features.search`:

```json
{
"features": {
    "search": {
        "search_function_callback_id": "id123456",
        "search_filters_function_callback_id": "id987654"
    }
}
}
```

Manifest settings:

```json
{
  "settings": {
      "org_deploy_enabled": true,
      "event_subscriptions": {
          "bot_events": [
              "function_executed",
              "entity_details_requested"
          ]
      },
      "app_type": "remote",
      "function_runtime": "remote"
  }
}
```

## Options / Props

| `features.search` key | Required | Meaning |
| --- | --- | --- |
| `search_function_callback_id` | Yes | Function returning results |
| `search_filters_function_callback_id` | No | Function returning filters |

Search function parameters:

| Name | Direction | Type | Notes |
| --- | --- | --- | --- |
| `query` | input, required | string | Rewritten by Slack; may differ from typed text |
| `filters` | input | object | Selected filter key-value pairs |
| any name of type `slack#/types/user_context` | input | user_context | Searching user |
| `search_results` | output, required | `slack#/types/search_results` | Up to 50 items; other outputs ignored |

Result item:

| Field | Required | Notes |
| --- | --- | --- |
| `external_ref` | Yes | `id` (required; same as Work Objects) and optional `type` |
| `title` | Yes | Headline |
| `description` | Yes | Shown cropped; fed whole to AI answers |
| `link` | Yes | Source URI |
| `date_updated` | Yes | `"YYYY-MM-DD"` |
| `content` | No | Extra text for AI answers |

Filters function: output `filter` of type `slack#/types/search_filters`, at most 5 objects:

| Field | Required | Notes |
| --- | --- | --- |
| `name` | Yes | Machine name |
| `display_name` | Yes | UI label |
| `display_name_plural` | No | `multi_select` label for several choices |
| `type` | Yes | `multi_select` or toggle |
| `options` | For `multi_select` | Each has `name` and `value`, both required |

Bolt settings for manual `ack()`:

| Setting | Notes |
| --- | --- |
| `auto_acknowledge=False` | Call `ack()` yourself |
| `ack_timeout=10` | Python: raise default 3 s to 10 s |

## Notes

- The app must be org-ready, installed on the org and granted to workspaces. It cannot be publicly distributed or listed in the Slack Marketplace.
- Handle `function_executed` synchronously: call `functions.completeSuccess` or `functions.completeError` (Bolt `complete` / `fail`), then acknowledge; finish within 10 seconds. The error text is shown to the user.
- Completion invalidates the workflow token; bot tokens still work.
- Results and AI answers are cached up to 3 minutes per user and query; filters are cached per user for up to 3 minutes and not refetched within a search context.
- End users get nothing until the org admin enables the app for them, and must belong to a workspace it is granted to. They can disable it via Manage or the sidebar menu.
- Templates: [Python](https://github.com/slack-samples/bolt-python-search-template), [TypeScript](https://github.com/slack-samples/bolt-ts-search-template).
- The source shows Python-style `auto_acknowledge=False` under Bolt for Node too.

## Related

- [Connection reporting](./enterprise-search-connection-reporting.md)
- [Organization-ready apps](./organization-ready-apps.md)
- [Work Objects support](../messaging/work-objects-overview.md)
