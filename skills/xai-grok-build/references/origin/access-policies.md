---
source: https://docs.grok.com/build/agents-window/origin/access-policies
---

# Custom access policies

A custom access policy is a named set of permissions you define for your team's codebase, for when built-in policies (Read, Write, Admin) give a person or group more or less access than needed. In preview; can change before general availability.

## Signature / Usage

Roles can also be granted from the CLI.

Snippet taken from https://docs.grok.com/build/agents-window/origin/cli/reference/commands

```bash
origin repo access policies
```

Where to find them:

- **Codebase policies**: in the Grok Dashboard (`https://grok.com/dashboard`), select **Codebase**, then **Access**; listed under **Codebase Policies**, below **Who Has Access**.
- **Repository policies**: open a repository at cursor.com/codebase, select **Settings**, then **Access**; listed under **Access Policies**, below **Repo Access**.

Codebase admins see a **New** button in both lists: select it, name the policy, and choose its permissions. The policy then appears in the grant picker with **(Custom)** after its name.

## Options / Props

| Kind | Scope |
| --- | --- |
| Codebase policies | Granted on the codebase. Can include repository permissions and codebase permissions, such as creating repositories or installing apps. |
| Repository policies | Granted on a single repository. Repository permissions only. |

## Notes

- Available on team codebases only; personal codebases don't have them. A codebase admin is anyone with the built-in **Codebase Admin** policy.
- Each list shows built-in policies first, then custom ones with a **Custom** badge.
- Source: https://docs.grok.com/build/agents-window/origin/access-policies (retrieved 2026-12-07)

## Related

- [Settings](./settings.md)
- [Origin Grants API](./api-grants.md)
