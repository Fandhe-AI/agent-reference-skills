---
source: https://docs.grok.com/build/agents-window/account/pricing/legacy-cursor-plans
---

# Legacy Grok Build plans

Plans Grok Build sold before The X Subscription: Hobby, Start, Pro, Pro+, Ultra, and Teams with Standard and Premium seats. They keep working as they are; new customers start on The X Subscription. Switching is optional and permanent.

## Signature / Usage

Snippet taken from https://docs.grok.com/build/agents-window/subagents (the page has no code; it links to that page for named third-party models in subagents):

```text
---
name: reasoning-agent
description: Handles complex architectural decisions.
model: claude-opus-5
---
```

## Options / Props

| Legacy plan | Price | Comparable plan on The X Subscription |
| --- | --- | --- |
| Hobby | Free | Free |
| Start (India only) | ₹649/mo, tax inclusive | Plus ($8/mo) |
| Pro | $20/mo | Premium ($30/mo) |
| Pro+ | $60/mo | Super ($100/mo) |
| Ultra | $200/mo | Ultra ($200/mo) |
| Teams Standard | $40/user/mo | Teams, Premium seat ($30/user/mo) |
| Teams Premium | $120/user/mo | Teams, Super seat ($100/user/mo) |

| | Legacy Grok Build plans | The X Subscription |
| --- | --- | --- |
| Included usage | Two monthly pools: First-party models and Other Models | One weekly pool for first-party models, shared with Grok |
| Usage reset | Monthly, with your billing cycle | Weekly |
| Third-party models | Included through the Other Models pool on Pro, Pro+, Ultra, and Teams | Not included; billed at API list price from prepaid credit on Premium and above |
| Extra usage | On-demand usage, billed in arrears each month | Top-ups that add prepaid credit, with optional Auto Top-up |
| Spend controls | On-demand spend limit | Monthly additional usage limit (spending cap) |
| Grok and X | Not included | Grok apps and X Premium benefits included |

## Notes

- Comparable means the closest tier. Each paid X Subscription plan includes at least twice the first-party coding usage of the legacy plan it replaces and drops the included third-party allowance. Start to Plus is an analogy only: the unify flow offers Premium and above.
- First-party models pool: Grok 4.7, Grok 4.6, Grok 4.5, and Composer 2.5 (every legacy plan). Other Models pool: third-party models drawn down at each model's API price (Pro, Pro+, Ultra, Teams; not Start or Hobby). Named third-party models in subagents draw from Other Models even when the parent chat is on Auto, Grok, or Composer; the snippet above is such a subagent (Claude Opus 5 is a third-party Anthropic model).
- On-demand usage: individual plans (Pro, Pro+, Ultra) off until enabled on the Billing page with a monthly spend limit; Teams on by default (admins can turn off or set a team-wide limit; eligible third-party requests carry the Grok Build Token Rate, with exemptions when cache-read price is strictly below $0.10 per million tokens across every tier); Start and Hobby not available (AI features pause until the pool resets).
- Hobby: Agent, Chat, and Tab with limited usage; no Cloud Agents, Bugbot, or Origin. Start: first-party pool, Cloud Agents, Grok Build for iOS, plugins, MCP servers, hooks, and skills; fixed medium effort in standard speed; no Other Models, on-demand usage, Bugbot, Auto, Automations, or SDK; purchasable only from the free plan. Pro, Pro+, Ultra: both pools, unlimited Tab, Bugbot, Cloud Agents, Automations, Origin, SDK, Fast mode; upgrades immediate, downgrades at period end. Teams: Standard includes the standard allowance, Premium 5x; allocated per seat, no transfer, resets with team billing cycle.
- On switching: eligible Grok Build and Grok subscriptions are cancelled with prorated refund (an App Store-billed subscription must be cancelled by you); un-invoiced on-demand usage is billed in a final invoice first; usage moves to one weekly pool; third-party models stay available on Premium and above at API list price; billing moves from cursor.com to grok.com/dashboard/billing. Start with https://docs.grok.com/x-subscription/overview, then cursor.com/unify (individuals) or cursor.com/unify/team (teams).
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/account/pricing/legacy-cursor-plans (retrieved 2026-12-07)

## Related

- [Team pricing](./pricing.md)
- [Billing groups](./billing-groups.md)
