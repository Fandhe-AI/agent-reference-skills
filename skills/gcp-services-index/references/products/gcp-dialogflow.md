---
source: https://docs.cloud.google.com/iam/docs/roles-permissions
---

# Products owned by gcp-dialogflow

## Signature / Usage

Owner skill: `gcp-dialogflow` (status: 収録済み). gcloud groups: `dialogflow`.

| Product | REST service (Discovery) | Overview | gcloud group | IAM role prefix | Roles | Former name | Lifecycle | Docs | Status |
|---|---|---|---|---|---|---|---|---|---|
| Dialogflow | `dialogflow.googleapis.com` (v2, v2beta1, v3, v3beta1) | Builds conversational interfaces (for example, chatbots, and voice-powered apps and devices). | `dialogflow` | `dialogflow.` | 22 | — | Deprecated (some features only: the Dialogflow CX console, gemini-2.5-flash / gemini-2.5-flash-lite in generative features, Legacy Dialogflow Messenger, and the Agent Assist features Article suggestion, FAQ assist and Smart compose; Dialogflow ES / CX and Agent Assist continue) | https://cloud.google.com/dialogflow/ | 収録済み |

```bash
gcloud --help
```

The command shows the top-level help, which lists the GA command groups. Every top-level group, including the alpha- and beta-only groups, is listed with its owner skill in `../gcloud-groups/assignment.md` (from `gcloud meta list-commands`).

## Notes

- Product list: IAM roles-permissions service pages (329 services) as of 2026-11-14.
- REST service, version list, Overview and Docs come from Discovery documents (googleapis/google-api-python-client@ff2498706a01); products without a Discovery document show "—".
- gcloud groups from `gcloud meta list-commands` (593.0.0); the column is filled only where the group name equals the IAM service name. The full group assignment is in `references/gcloud-groups/assignment.md`.
- Lifecycle (Dialogflow): Deprecated (some features only: the Dialogflow CX console, gemini-2.5-flash / gemini-2.5-flash-lite in generative features, Legacy Dialogflow Messenger, and the Agent Assist features Article suggestion, FAQ assist and Smart compose; Dialogflow ES / CX and Agent Assist continue). Dates: Dialogflow CX console "will be deprecated on **October 31, 2025**" (then routed to the Conversational Agents console); gemini-2.5-flash and gemini-2.5-flash-lite "will be deprecated by Dec 23, 2026"; Agent Assist Article suggestion and FAQ assist: no new conversation profiles August 21, 2025, deprecated April 1, 2026, shutdown April 1, 2026; Smart compose "will be permanently removed in October 2025". Successor: Conversational Agents console (for the CX console); newer Gemini models such as gemini-3.1-flash-lite (for generative features); the new Dialogflow CX Messenger (for Legacy Dialogflow Messenger); Generative smart reply (for Smart compose). Source: https://docs.cloud.google.com/dialogflow/docs/release-notes.md.txt (retrieved 2026-11-28).
- Lifecycle information covers only products confirmed against official pages as of 2026-11-14 (Dialogflow: 2026-11-28) (see `../lifecycle/shutdown-and-deprecated.md`); a product without a Lifecycle entry is not confirmed to be available. Check the official product page before use.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions (retrieved 2026-11-14; content licensed under CC BY 4.0, code samples under Apache 2.0, https://developers.google.com/site-policies).

## Related

- [assignment.md](../gcloud-groups/assignment.md)
- [renamed-products.md](../renames/renamed-products.md)
