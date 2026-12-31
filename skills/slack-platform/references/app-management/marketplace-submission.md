---
source:
  - https://docs.slack.dev/slack-marketplace
  - https://docs.slack.dev/slack-marketplace/slack-marketplace-review-guide
  - https://docs.slack.dev/slack-marketplace/app-update-notifications
---

# Marketplace submission, updates and update notifications

The review process, changing a published app, and asking admins to approve new permissions.

## Signature / Usage

Submit from **Submit to the Slack Marketplace** in [app settings](https://api.slack.com/apps). To get app suggestions once listed:

```html
<html lang="en">
    <head>
        <meta charset="utf-8">
        <meta name="slack-app-id" content="YOUR_APP_ID_HERE">
        <title>Beforebot highlights bots before it</title>
    </head>
</html>
```

## Options / Props

| Stage | Detail |
| --- | --- |
| Prerequisites | Working, public, installable and uninstallable on a non-development workspace; 10+ active workspaces (not required for Discovery API security and compliance partners) |
| Preliminary review | Listing, links, scope reasons, access; feedback up to 10 business days; resubmitting resets the queue |
| Functional review | Install and test; up to 10 weeks new, 6 weeks for updates; queue kept on resubmit |
| Demo video | Required for new apps and added functions or scopes; new apps show install, OAuth, setup, use and uninstall, updates show the new functionality; no code, terminal, marketing or unfinished features |
| Test access | Provide accounts (dummy data, paid or long trial) for your and third-party services; reviewers cannot access your Slack workspaces |

| Change to a published app | Video demo or test app |
| --- | --- |
| Name, descriptions, icon, pricing, languages, existing URLs | Not needed |
| New functionality or scopes | Needed |

Update notifications (**Published App Settings** > **Notify Admins of This Release** > **Send Update Notification**) require:

| Condition | Detail |
| --- | --- |
| App | Published, distributed and listed, with an HTTPS direct install URL on published and dev versions |
| State | At least one install; a collaborator sends it |
| Release | First notification: any release; later ones need new bot scopes, user scopes or MCP server domains since the last sent one (identity scopes excluded); once per release |
| Recipients | Workspaces/orgs that require app approval, had approved the app, lack the new permissions, have the setting on, with no other open request already covering the update and no earlier cancellation; never your own org |

## Notes

- The live app is locked: configuration, feature and scope changes need review. New scopes or redirect URLs work only after publishing, and OAuth URLs must then be updated manually.
- For substantial changes, provide a distributable staging app identical to the published one apart from the changes (your manifest can be used to copy it); it is not reviewed itself.
- Approval lets you publish when you choose. You cannot speed up review. You may charge and offer paid plans before approval.
- Publishing never notifies anyone. Requests roll out gradually and admins see only new permissions.
- Approval does not change the install: someone must reinstall through your direct install URL. The approving admin is messaged, then the installer after a day (immediately if the admin cannot reinstall). No message if only user scopes were added: each user must reauthorize.
- Keep working with old permissions, check scopes and handle `missing_scope`; make the direct install URL request every bot scope; save tokens and scopes on reinstall.
- Upgrading a classic app (umbrella `bot` scope) to granular permissions is irreversible; switch to [OAuth v2](https://docs.slack.dev/authentication/installing-with-oauth) and request the minimum scopes; users must reinstall.
- Legacy scopes named by the review guide also include `read`, `post`, `client`.

## Related

- [Requirements and developer policy](./marketplace-guidelines.md)
- [Reinstall rules](./reinstall.md)
