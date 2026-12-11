---
source: https://docs.grok.com/build/agents-window/origin/settings
---

# Origin settings

Repository settings (per repo, **Settings** tab) and codebase settings (team-wide, at cursor.com/codebase).

## Signature / Usage

Repository settings can also be changed from the CLI.

Snippet taken from https://docs.grok.com/build/agents-window/origin/cli/reference/commands

```bash
origin repo edit --visibility private
```

### Repository settings tabs

- Team-owned repos: **General**, **Access**, **Apps**, **Rules and Protections**, and **Advanced**
- Personal repos: **General**, **Collaborators**, **Apps**, **Rules and Protections**, and **Advanced**

- **General / Sync status**: for a mirrored repo, shows Origin as the mirror and GitHub as the source. Repositories created on Origin don't show sync status.
- **Access** (team-owned only): visibility is chosen at creation. **Internal** is visible to anyone on your Grok Build team with access to the codebase; **Private** only to members granted access. When a repo is switched to Private, the person making the change keeps admin access.
- **Collaborators** (personal repos only): invite specific users. Personal repos have no per-repo visibility control.
- **Rules and Protections**: branch rules and merge protections.
- **Apps**: apps installed for this repository; **Manage Apps** opens codebase-level Apps settings.
- **Advanced**: under **Danger Zone**, **Detach from GitHub** stops syncing and makes the Origin copy a standalone Origin-hosted repository.

### Codebase settings

- **Permissions**: any team member can claim the codebase name and enable Origin; members who can't create repositories can select **Ask Admin for Access**. Admins can create repositories, grant access, and disable Origin at any time from the dashboard.
- **Notifications**: choose which pull request events send a Slack DM from `@Build`: **Review requested**, **Pull request merged**, **Review submitted**, **Comment**, and **Mention**. **Apps and bots** includes bot activity; **Ignore drafts** skips drafts. Link Slack on the **Slack** row.
- **Scheduled personal reminders**: Slack DM digest of open review requests; **Add reminder**, then choose **Days** (**Weekdays**, **Every day**, or **Custom**), **Times**, **Time zone**, **Repositories**. **All open pull requests**, **Ignore drafts**, **Ignore approved pull requests**, and **Labels** narrow the digest.
- **Channel subscriptions**: post PR activity to a Slack channel; invite `@Build` first. Events: **Pull requests**, **Reviews**, **Comments**; add **Labels** to filter.

## Notes

- The Access, Collaborators, and Rules and Protections UIs are being redesigned; labels and layout may change during early beta.
- Grok Build doesn't post a private or internal repo's activity to a channel shared with another organization through Slack Connect; saving such a subscription fails with "This channel is shared with another organization, so it can't get updates from a private repository." (or "an internal repository").
- Source: https://docs.grok.com/build/agents-window/origin/settings (retrieved 2026-12-07; product naming re-checked against the source 2026-12-10)

## Related

- [Custom access policies](./access-policies.md)
- [Mirror a GitHub repository](./mirror-github.md)
- [Origin apps](./apps.md)
