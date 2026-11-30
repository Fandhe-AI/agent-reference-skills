---
source: https://docs.cloud.google.com/apigee/docs/api-platform/publish/intro-portals
---

# Developer portal solutions

Apigee supports three developer portal solutions, from simple turn-key to fully customizable: the Apigee integrated portal, Drupal 10 modules, and a do-it-yourself portal built on Apigee APIs. This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

### Build your own portal with Apigee APIs

A custom portal reads developers, apps, keys and products through the Apigee API. For example, listing the developers of an organization:

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/apigee/developers/list (gcloud 593.0.0 help)

```bash
gcloud apigee developers list --organization=my-org --format=json
```

## Options / Props

### Solutions

| Apigee solution | Features | Hosted by Apigee? | Support (Requires licensed subscription) |
|---|---|---|---|
| Apigee integrated portal | Simple self-service portal development. | Yes | Apigee 24/7 support |
| Drupal 10 modules | Fully customizable option, based on an open source CMS integrated with Apigee using modules. | No | Apigee 24/7 support for break-fix issues |
| Do-it-yourself (DIY) | Fully customizable portal development using Apigee APIs. | No | Apigee 24/7 support for Apigee APIs only |

### Apigee APIs for a DIY portal

| Category | Apigee APIs | Description |
|---|---|---|
| Analytics | Stats (`organizations.environments.stats`) | View analytics for your APIs. |
| API Keys | Developer App Keys (`organizations.developers.apps.keys`) | Manage API keys used to authorize the usage of APIs in apps. |
| API Products | API Products (`organizations.apiproducts`) | Manage the API products that you publish to the developer portal. |
| Applications | Apps (`organizations.apps`), Developer Apps (`organizations.developers.apps`) | Manage the applications registered by developers. |
| Developers | Developers (`organizations.developers`) | Manage the developers registered on your developer portal. |

### Integrated portal vs Drupal

Both: Markdown and HTML content, API reference rendered from OpenAPI specifications (OpenAPI Specification version 3), live requests from the API reference, custom theme, menus, third-party tags such as Google Analytics, custom JavaScript, custom domain name, HTTPS, terms and conditions for account creation, mobile display optimization, SMTP and email template configuration, CAPTCHA, roles and permissions for developer/consumer accounts, federated login.

| Feature | Integrated portal | Drupal |
|---|---|---|
| FedRAMP compliant | No (not FedRAMP authorized) | Possible to implement a FedRAMP-compliant Drupal portal as a custom open-source CMS solution |
| Integration with custom scripts and script tags | Yes | Not stated |
| Search configuration | Not out of the box; add a Google custom search engine | Yes |
| Blog and forums | Not out of the box; use services such as Google Blogger, Google Groups, StackOverflow or Medium added through menus | Yes |
| Content management APIs | No | Using Drupal |
| Monetization | No | Yes |
| Page templates, app analytics on the portal, rules-based event management, add-on modules, custom app and developer registration flows, portal logs, link checker | No | Yes |
| Microsoft Internet Explorer/Microsoft Edge support | Microsoft Edge only | Yes |
| Regional hosting | `us-west1` only | Yes (a custom Drupal portal can be hosted in the regions of your choice) |

## Notes

- Applicability: Apigee and Apigee hybrid; Apigee Edge is documented separately.
- When you build a custom developer portal using Apigee APIs, all features are do-it-yourself.
- Consider the integrated portal if you plan to support common use cases, such as standard registration and app creation flows, and more stylistic than functional changes. Drupal-based portals require more time and effort; Apigee and Apigee hybrid support Drupal 10 (Drupal documentation is external).
- The source describes the integrated portal as created in the UI under Distribution > Portals (see the integrated portal page).
- The Apigee Client Library for PHP simplifies writing PHP modules that use these APIs (see the apigee-client-php repository on GitHub).
- The source also shows a decision-tree diagram.
- Suspected error left as written: the source's footnote for the search row says "At this time, the portal does provide a search solution out of the box; however, you can add a Google custom search engine"; the "however" suggests it means "does not", which is how the table row above reads it.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/publish/intro-portals (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/apigee/developers/list (gcloud 593.0.0 help; the source page has no code of its own).

## Related

- [build-integrated-portal.md](./build-integrated-portal.md)
- [publish-api.md](./publish-api.md)
- [publishing-overview.md](./publishing-overview.md)
