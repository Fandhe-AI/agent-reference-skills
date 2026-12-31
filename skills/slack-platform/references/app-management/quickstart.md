---
source:
  - https://docs.slack.dev/quickstart
  - https://docs.slack.dev/app-management/hosting-slack-apps
  - https://docs.slack.dev/tools/developer-sandboxes
  - https://docs.slack.dev/tools/partner-sandboxes
  - https://docs.slack.dev/tools/sandbox-template-demos
---

# Quickstart, sandboxes and hosting

Creating and running a first Bolt app or agent with the Slack CLI, where to test it, and where to host it.

## Signature / Usage

With the [Slack CLI](https://docs.slack.dev/tools/slack-cli) installed, `slack create agent` scaffolds the Support Agent sample. For a plain app, `slack create first-slack-app` asks you to pick "Starter App" and then Bolt for Python or JavaScript:

```sh
slack login
slack create agent
slack create first-slack-app
```

Run it, choose "Create a new app", and inspect or edit settings:

```sh
$ cd first-slack-app
$ slack run
$ slack app settings
```

The agent sample has one folder per framework (`claude-agent-sdk/`, `openai-agents-sdk/`; Python also `pydantic-ai/`). Create `.env` from the sample file and add the key:

```sh
$ cp .env.sample .env
```

Then set the key in `.env`, and keep that file out of version control:

```text
ANTHROPIC_API_KEY=...
```

Add a listener (Bolt for Python, `app.py`):

```python
import random

@app.message("goodbye")
def message_goodbye(say):
    responses = ["Adios", "Au revoir", "Farewell"]
    parting = random.choice(responses)
    say(f"{parting}!")
```

## Options / Props

Developer sandboxes (Enterprise org test environments from the Slack Developer Program, free):

| Item | Value |
| --- | --- |
| Eligibility | Every program member gets a basic sandbox; a paid plan (workspace at least 30 days old, unless Enterprise) or a payment method on file unlocks more, without charge |
| Lifespan | 6 months, extendable 6 months at a time; basic: 1 month |
| Count | Up to 10 provisioned per 30 days; 2 active at once |
| Workspaces | Up to 5 per sandbox; basic: 2 |
| Users | 8 full members, 2 guests, 2 frontline members; basic: no guests or frontline members |
| Slack Connect | Up to 3 teams, sandbox to sandbox only; none on basic |
| Messages and files | Same restrictions as the Free plan |
| Integrations | 20 per workspace, 60 per sandbox (app integrations and published workflows) |
| Datastores | 10,000 writes and 40,000 reads per datastore per day |
| Distribution | Cannot be used to distribute third-party apps or workflows |
| Basic also lacks | Public file links, Slack-hosted functions, coded workflows, datastores, custom SAML, custom domains |
| Not available | Discovery API (partner program only); admin analytics only partly supported |

Sandbox status:

| Status | Behavior |
| --- | --- |
| Active | Usable until the lifespan ends; an email warns 30 days ahead |
| Archived | No access; no workflows run, scheduled and webhook ones included; data kept 3 months (message and file limits apply), then deleted; can be unarchived in that window |
| Deleted | All data is unrecoverable |

Partner sandboxes (require Salesforce Partner Program membership and Developer Program enrolment; [request form](https://slack.com/enterprise/demo)):

| Item | Value |
| --- | --- |
| Users / workspaces | 45 / 10 |
| Active sandboxes | 8 per partner developer |
| Limits | No message, file or automation limits |
| Custom templates | 3 active per developer; up to 3 workspaces, 5 channels each, 10 users, preinstalled granular-permission apps (own or free Marketplace ones) |
| Slack templates | Marketing, Sales, IT incident management, HR, Finance, Customer support |
| Pilot features | Enabled per partner by Slack on request via the partner contact; usually needs the Unified Pilot Research Agreement |

Hosting a self-hosted app: the docs name Vercel (Slack Agent template), Heroku, AWS Lambda, Google Cloud Platform, Microsoft Azure and IBM Cloud. Bolt for JavaScript has [Heroku](https://docs.slack.dev/tools/bolt-js/deployments/heroku) and [AWS Lambda](https://docs.slack.dev/tools/bolt-js/deployments/aws-lambda) guides.

## Notes

- The starter and agent samples use Socket Mode, so no public URL is needed. Socket Mode apps cannot be listed in the Slack Marketplace; use [HTTP request URLs](https://docs.slack.dev/apis/events-api/using-http-request-urls) in production.
- The project manifest is `manifest.json`. Without an uploaded icon the app gets one of five default bot icons.
- A new sandbox is either empty (1 workspace, 1 demo user) or loaded from a template with fake users, channels and messages.
- Enterprise org members may need Org Admin approval before provisioning, and the Org Admin can archive, extend or delete the sandbox.
- The source says to sign in to a new sandbox with email and a password just created, while also describing passwordless email-code sign-in for sandboxes.
- The source gives basic sandbox lifespan as one month in one place and as archival after a month of inactivity in another.

## Related

- [Creating an app from app settings](./create-app-from-settings.md)
- [App manifests](./app-manifests.md)
- [Distribution](./distribution.md)
