---
source: https://docs.grok.com/build/agents-window/cloud-agent/apps
---

# Apps

Cloud Agents can build a working web app (dashboard, portal, microsite). You describe what you want; Grok Build handles hosting, database, auth, and secrets. Not supported locally; use a cloud agent.

## Signature / Usage

Send the app token in the `x-cursor-app-token` header on every request:

```bash
curl -H "x-cursor-app-token: $CURSOR_API_KEY" https://<your-app-url>
```

Sample prompts: "Build an app that shows our weekly signups as a dashboard, with a chart and a table I can filter by plan." / "Build an internal app where my team can submit bug reports and track their status." / "Build a microsite for our product launch with a sign-up form that collects emails." / "Deploy this repo as an app."

## Options / Props

Sharing:

| Visibility | Who can open it |
| :--------- | :-------------- |
| People you invite | Only you or specific team members and groups that are signed into Grok Build |
| Team | You and your entire Grok Build team, signed in to Grok Build |
| Public | Anyone with the link |

Roles:

| Role | What they can do |
| :--- | :--------------- |
| Viewer | Open the app while it's private |
| Editor | Open the app and republish it from their agents |

## Notes

- Source: https://docs.grok.com/build/agents-window/cloud-agent/apps (retrieved 2026-12-07)
- Be explicit that you want Grok Build to build an app. You can start from scratch (new repository on Grok Build Origin) or ask Grok Build to deploy an app from an existing GitHub repository. When the app is prepared, a tray lets you preview and publish; you pick the app's URL (changeable later) and Grok Build runs deterministic and agentic security checks. If all pass, it returns a live link; otherwise it lists what to fix. Nothing goes live before you choose to publish.
- **Hosting**: each app is deployed in a dedicated account created for your team (or for you on an individual plan), isolated from other teams and users. **Database**: a Postgres database is provisioned automatically if needed. **Auth**: private and team apps sit behind Grok Build sign-in; users on individual plans can share apps publicly. **Secrets**: Grok Build prompts for needed secrets and the agent never sees the values; team admins create team secrets in the Apps dashboard (https://grok.com/dashboard/shared-resources/apps/security/secrets). To give a published app a saved secret, open its **Secrets** section and click **Add secret** (**Widen and add** if limited to other apps).
- Public sharing is disabled by default for Teams and Enterprise; a team admin can turn it on in the Apps dashboard. Change access in the **Access** section of the app's page (**Who can access**, **Add people or groups**). Editors can change the app's code, including code that uses your secrets and API keys; only the owner can change settings.
- API keys: personal keys open the apps their owner can open; team keys open only team apps they've been given access to; public apps open for either. A key that isn't allowed gets the sign-in redirect. The key only works as a header (no query parameter, no cookie). Requests made with a key are marked as automated. API keys tied to apps: https://grok.com/dashboard/shared-resources/apps/security/api-keys
- Four always-on checks before every publish: block secrets written in app files; block credential files; never publish `.env` files; never publish source maps. An AI security review additionally blocks serious issues; admins can add instructions to the review prompt but cannot remove built-in checks.
- Team admins can turn Apps on or off, allow or disallow public apps (disallowing moves existing public apps to team visibility), allow or disallow API keys opening apps, approve publishes the review blocked (except malicious code, hardcoded secrets, or exposed credentials), and on Enterprise set an app retention period of 60 to 365 days under **Data retention** (inactive apps are unpublished, owner emailed 30 days before; an unpublished app's secrets and database can't be recovered). Setting changes are recorded in the team's audit log.
- Availability: all paid plans with access to cloud agents. The source states: "SpaceXSI only provides technology and tools for you to use, does not provide any reps or warranties, and is not responsible for your apps, including your prompts and any outputs. Publication of an app does not constitute endorsement by SpaceXSI." Hosting is "as is" and "as available"; subdomain, account, or apps may be revoked for violating terms or the Acceptable Use Policy (https://cursor.com/acceptable-use-policy).

## Related

- [overview.md](./overview.md)
- [setup.md](./setup.md)
- [security.md](./security.md)
