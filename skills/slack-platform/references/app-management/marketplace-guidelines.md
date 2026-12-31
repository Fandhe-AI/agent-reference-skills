---
source:
  - https://docs.slack.dev/slack-marketplace/slack-marketplace-app-guidelines-and-requirements
  - https://docs.slack.dev/developer-policy
  - https://docs.slack.dev/slack-marketplace/marketplace-terms-conditions
  - https://docs.slack.dev/slack-marketplace/marketplace-terms-conditions/slack-marketplace-agreement
  - https://docs.slack.dev/slack-marketplace/marketplace-terms-conditions/slack-security-review
  - https://docs.slack.dev/slack-marketplace/slack-marketplace-review-guide
---

# Marketplace requirements and developer policy

Conditions an app must meet to be listed and stay listed.

## Signature / Usage

App suggestion tag for your site's `HEAD` (shown to users who post links to your domain):

```html
<meta name="slack-app-id" content="YOUR_APP_ID_HERE">
```

## Options / Props

| Listing item | Requirement |
| --- | --- |
| Name | Unique; include an integrated service's name without infringing trademarks |
| Short description | 10 words or fewer, no formatting |
| Images | Required; 1600x1000 (8:5), jpg/jpeg/png, under 2MB, showing the app in Slack |
| Video (recommended) | 30 to 90 seconds, public YouTube, captions on, ads off |
| Pricing model | Paid, paid with trial, free and paid plans, free, or included with a subscription |
| Landing page | Public dedicated web page: overview, how it works, install path, post-install confirmation and next steps, privacy policy link |
| Support page | Public; contact route that needs no extra account; reply within 2 business days |
| Privacy policy | Data collected, use, retention, access/transfer/deletion requests, contact email or form (not only a postal address); state if data is received but unused |
| Direct Install URL | HTTP 302 to `slack.com/oauth/v2/authorize`; onboarding must handle users without an account |

Not accepted: apps that export or back up messages, have no in-Slack function, use restricted scopes (`admin.*`, `identity.*`, `search:read`, `workflow.steps:execute`, `triggers:*`) or broad ones without a clear need, are destructive, embed Slack elsewhere, only do Sign in with Slack, clone the client, over-request scopes, share sensitive personal data, bypass product or admin controls, add no value, run server commands via downloadable scripts, share third-party accounts, are beta or untested, move money or crypto/NFTs, train LLMs on Slack data, do sentiment/insight analysis without clear aggregate value, or only provide an MCP server. Coded workflows are ineligible. At least 10 active workspaces (used in 28 days, not sandboxes); the unsuitable-apps list puts it as under 10 and under 20 monthly active users (security and compliance partners using the Discovery API are exempt).

## Notes

- **Scopes:** least privilege; justify each scope by how you use it; no scopes for future features. Broad `*:history` access without a use case requiring it, `admin*` (outside partners) and unneeded user token scopes are likely refused. Do not expose data beyond the free plan's 90-day history.
- Required scopes must cover core functions; optional scopes only enhance, need a later re-authorization path and a landing-page explanation.
- Enhanced review for `search:read.*`, `*:history`, `files:read`, `canvases:read`, user `groups:write`, `groups:write.invites`, `mpim:write`, `conversations.connect:write`, `admin.*`.
- **Security:** store tokens securely, never in logs, client code or public repos; delete the app to invalidate tokens when unsupported; use `state` in OAuth; TLS 1.2+; verify requests with signing secrets or mutual TLS, not verification tokens; report incidents via the [Help Center](https://slack.com/help).
- **Privacy model:** never reveal channels, messages or actions a user could not access in Slack, including with guests and Slack Connect. No manual account mapping. Email users only with explicit consent.
- **UX:** acknowledge shortcuts within 3000ms; respond to `help` and unknown slash input, preferably ephemerally with `response_url`; unique command names; do not notify unexpected users or Slackbot, post to `#general` by default, or use @channel without a very strong reason; do not enable unused Home or Messages tabs; offer notification controls.
- The Connect button's `auth_url` must lead only to sign-in and consent, not marketing, pricing or settings pages.
- **AI apps:** disclose LLM use and possible inaccuracy (landing page and long description), model, retention, data tenancy and residency; no unexpected actions, unreviewed consequential decisions or protected-trait profiling. Agent/Assistant apps must note that a paid Slack plan is needed, work on free plans, keep the overview to 25 words or less, set a thread status and not store Slack data.
- Automation platforms: restrict installs to paid workspaces (`team.billing:read`), never expose tokens, no `*:history` or `files:read` user scopes for data collection, no shared user-token authorization. MCP apps have [extra requirements](https://docs.slack.dev/ai/slackbot-mcp-client/distributing).
- **After approval:** keep the listing current, support timely, add a collaborator, resubmit substantial changes, stay published and actively used. Broken landing or install flows, abandonment or a substantial unreviewed functional change can cause delisting without notice; no response on security issues can mean token revocation. To retire: unpublish, tell the Marketplace team and customers, revoke and delete tokens.
- **Developer policy** (effective December 10, 2024): strong encryption; no unpublished APIs or reverse engineering; no advertising or ad targeting with Slack data; no competing with core Slack features; no parallel unlisted app breaking Marketplace rules; no use by under-16s; no LLM training; no selling or sharing data with third parties; delete data within 14 business days of app deletion or discontinuation; ECCN must be EAR99 or 5D992; tell affected users and Slack immediately about breaches; notify Slack of function changes or discontinuation.
- **Marketplace Agreement** (modified July 11, 2016; applies on submission): you grant Slack a licence to use and distribute the app and its names, permit security reviews, handle support, must not imply Slack endorsement, and indemnify Slack. Either side can end distribution with 10 days' notice.
- **Security review** can cover web and network scanning, scope checks and manual testing of all parts, including your infrastructure. Supply a feature-complete app, a contact and a sample use case; for a web app component, also test accounts (one per permission role) and test data. It is not a certification.

## Related

- [Submission and review](./marketplace-submission.md)
- [Distribution](./distribution.md)
