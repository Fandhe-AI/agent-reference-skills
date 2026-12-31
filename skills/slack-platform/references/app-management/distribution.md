---
source:
  - https://docs.slack.dev/app-management/distribution
  - https://docs.slack.dev/app-management/onboarding-users-to-your-app
---

# Distribution, app types and onboarding

Undistributed, unlisted and Marketplace apps, how to enable distribution, automatic uninstalls, CI/CD and onboarding.

## Signature / Usage

Enable unlisted distribution at [your apps](https://api.slack.com/apps): **Manage Distribution** > **Share Your App with Other Workspaces**, complete the checklist, then **Activate Public Distribution**. You get an Add to Slack button, a shareable install URL and an app-suggestion meta tag.

CI/CD with the Slack CLI: put a deploy hook in `.slack/hooks.json`:

```json
{
  "hooks": {
    "get-hooks": "npx -q --no-install -p @slack/cli-hooks slack-cli-get-hooks",
    "deploy": "git push heroku main"
  }
}
```

`slack deploy` applies `manifest.json` changes, reinstalls if needed, then runs the hook. In CI (CLI installation steps not shown):

Adapted (not in the official docs): the token variable is quoted.

```yaml
      - name: Deploy to Slack and Heroku
        env:
          SLACK_SERVICE_TOKEN: ${{ secrets.SLACK_SERVICE_TOKEN }}
          HEROKU_API_KEY: ${{ secrets.HEROKU_API_KEY }}
        run: slack deploy -s --token "${SLACK_SERVICE_TOKEN}"
```

## Options / Props

| Feature | Internal | Unlisted | Marketplace |
| --- | --- | --- | --- |
| `conversations.history` / `conversations.replies` | Tier 3 | Tier 1, max 15 messages per request (installs after May 29, 2025) | Tier 3 |
| [Real-time Search API](https://docs.slack.dev/apis/web-api/real-time-search-api) | Available | Not available | Available |
| [Slack MCP server](https://docs.slack.dev/ai/slack-mcp-server) | Available | Not available | Available |

| Type | Definition |
| --- | --- |
| Internal | Installed in the workspace or org that created it (undistributed apps always are) |
| Unlisted | Installed elsewhere without a Marketplace listing |
| Marketplace | Listed after review; an approved app keeps Tier 3 even if later delisted |

| Automatic uninstall | When |
| --- | --- |
| Only `bot`, `incoming-webhook`, `commands`, `identify` scopes | Generally never; in the home workspace, when the last creator or collaborator leaves or becomes a guest |
| Any other scope | When the installing user leaves or becomes a guest |

## Notes

- Corrected from the official docs: the source workflow expands the service token unquoted.
- A single-workspace app gets one token from **Install App to Workspace**. Installing elsewhere, or acting for other users, needs [OAuth 2.0](https://docs.slack.dev/authentication/installing-with-oauth).
- A distributed app may be installed in an [Enterprise org](https://docs.slack.dev/enterprise/developing-for-enterprise-orgs).
- Distributed apps need SSL on OAuth redirect URLs, interaction request URLs (components, shortcuts, slash commands), options load URLs and Events API URLs.
- Workspaces may restrict installs to admins or to Marketplace apps, or require approval; request only necessary permissions.
- Commercial apps should be submitted to the Marketplace; unlisted distribution suits pilots.
- **Deactivate Public Distribution** removes the app from every workspace except the home one. A published Marketplace app must instead be delisted first ([guidelines](./marketplace-guidelines.md)).
- Subscribe to [`app_uninstalled`](https://docs.slack.dev/reference/events/app_uninstalled) to learn of uninstalls.
- Onboarding: trigger on events such as `app_home_opened` or a first slash command, not unsolicited DMs. DM only the installer (not the whole team) with a short welcome and clear call to action; greet a new channel with usage and settings; make deeper tutorials skippable.
- Offer help via something like `/myapp help`, replies to unrecognized DMs and `app_mention`; add a feedback route only if you will review it.
- Discovery (Marketplace apps): app suggestions and a Direct Install URL ([submission](./marketplace-submission.md)).

## Related

- [Reinstall rules](./reinstall.md)
- [Marketplace guidelines](./marketplace-guidelines.md)
- [Quickstart, sandboxes and hosting](./quickstart.md)
