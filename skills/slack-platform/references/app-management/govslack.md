---
source: https://docs.slack.dev/govslack
---

# GovSlack

Public-sector Slack on the separate `slack-gov.com` domain, isolated from commercial Slack.

## Signature / Usage

Declare compliance levels in the manifest (on `slack-gov.com`):

```yaml
display_information:
  name: My Gov App
settings:
  org_deploy_enabled: false
  socket_mode_enabled: false
  token_rotation_enabled: false
compliance:
  fedramp_authorization: High
  dod_srg_ilx: None
  itar_compliant: No
```

## Options / Props

| Setting | Valid values |
| --- | --- |
| `fedramp_authorization` | `None`, `Low`, `Moderate`, `High`, `Customer Responsibility` |
| `itar_compliant` | `No`, `Customer Responsibility` |
| `dod_srg_ilx` | `None`, `Customer Responsibility`, `IL2`, `IL4`, `IL5`, `IL6` |

| Not available or different | Detail |
| --- | --- |
| Slack MCP server, Real-time Search (`assistant.search.context`) | Unavailable |
| Slackbot MCP client | No external MCP servers |
| Add to Slack, Code channels, `agents.conversations.*` | Unavailable |
| Slack-hosted (Deno SDK) apps, datastores | Cannot deploy or run |
| Slack CLI | Cannot authorize against GovSlack |
| Developer Program and sandboxes | Unavailable |
| Workflow Builder, custom steps, webhook triggers, connectors | Not yet available |
| Canvases (`canvases.*`, `conversations.canvases.*`), Slack AI | Not yet available |
| `plan` and `task_card` blocks, button `agent_prompt` | Not yet supported |
| `admin.analytics.getFile` | Not yet supported |
| Some Block Kit features | Condition blocks on mobile, rich text headers and dividers, `visible_to_user_ids` |
| `link_shared` | Only on send, not on paste; no composer `source`; `preview` in `unfurls` gives `cannot_parse_attachment` |

## Notes

- To offer a commercial app: create separate credentials at [api.slack-gov.com/apps](https://api.slack-gov.com/apps), and publish in the separate GovSlack Marketplace (submit to each marketplace).
- Use granular bot permissions with OAuth v2; V1 and classic apps cannot be created or installed.
- Point authorize (`https://slack-gov.com/oauth/v2/authorize`), `oauth.v2.access` and every API, webhook, `response_url` and hardcoded URL at `slack-gov.com`; set separate interactivity and event URLs; override the API root in SDKs and Bolt. One codebase with environment variables is recommended.
- Apps need not be FedRAMP High; `None` is allowed, and customers see each app's levels.
- Public distribution allows installs without a Marketplace listing; levels are defined during submission.
- Customers are Enterprise, so support org-wide apps.
- GovSlack is FedRAMP High authorized with DoD IL4; customers stay responsible for ITAR and must not send ITAR data in support requests.
- The source writes the commercial authorize URL with `http`, and its ITAR values omit `Yes`, which the [manifest reference](./manifest-basics.md) allows.

## Related

- [Manifest reference](./manifest-basics.md)
- [Distribution](./distribution.md)
- [Marketplace submission](./marketplace-submission.md)
