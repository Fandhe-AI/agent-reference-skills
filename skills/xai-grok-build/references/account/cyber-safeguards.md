---
source: https://docs.grok.com/build/agents-window/account/enterprise/cyber-safeguards
---

# Cyber safeguards

Anthropic applies cyber safeguards to its latest Opus models, which can limit responses to some legitimate security tasks. Through Anthropic's Cyber Verification Program (CVP), approved organizations can use eligible models without those safeguards. Settings are on the Enterprise plan and configured per Organization Group at Organization -> Groups.

## Signature / Usage

Example group name for the dedicated Organization Group (alternative: `Security`):

```text
CVP
```

Apply (dashboard): Organization -> Groups -> open or create a group (for example `Security` or `CVP`) -> Cyber Safeguards Models Settings -> Apply -> read the Apply for Cyber Verification Program dialog -> I understand -> Save.

## Options / Props

| Item | Detail |
| --- | --- |
| Supported models | Opus 4.7, Opus 4.8, and Opus 5 (Mythos is not part of the program) |
| Who can apply | Only Organization admins (a group must exist first) |
| Status refresh | Grok Build rechecks approval every two hours and shows Approved once cleared |
| Pricing | Same as the base model |

## Notes

- The CVP belongs to Anthropic: you apply with Anthropic, any agreement is between your organization and Anthropic, and Grok Build is not a party, sets no terms, and takes on no obligations. Blocks you see come from Anthropic's API, not Grok Build. Read Anthropic's terms in full before applying; applying confirms you are an authorized representative.
- Privacy: Anthropic sets the privacy policy for cyber-verified models; today zero data retention is off for them. With cyber safeguards off, Privacy Mode is off for that model only; Grok Build can't honor zero data retention or your team's Privacy Mode for those requests. Other models and other requests keep normal Privacy Mode settings; turning Cyber on for a group does not disable Privacy Mode organization-wide.
- Application is only at the Organization Group level, so access stays with the people who need it; turning Cyber on in a group grants it to that group's members only. After approval, turn on the Cyber option in the same group's model access settings.
- These are not billing groups or SCIM directory groups (an Okta-synced directory group doesn't work for CVP; use Organization Groups). If you see only Spend Limit Overrides and Auto-Run Controls, you are in team directory or billing groups. Status in real time: Anthropic portal (https://portal.anthropic.com).
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/account/enterprise/cyber-safeguards (retrieved 2026-12-07)

## Related

- [Organization groups](../enterprise/organization-groups.md)
- [Organizations](../enterprise/organizations.md)
- [Privacy and data governance](../enterprise/privacy-and-data-governance.md)
- [Billing groups](./billing-groups.md)
