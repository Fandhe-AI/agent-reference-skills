---
source:
  - https://docs.slack.dev/workflows
  - https://docs.slack.dev/workflows/workflow-steps
  - https://docs.slack.dev/workflows/workflow-builder
  - https://docs.slack.dev/workflows/comparing-workflows-apps
  - https://docs.slack.dev/workflows/run-on-slack-infrastructure
---

# Workflows and workflow steps

No-code Workflow Builder workflows, custom steps (functions) supplied by apps, and Slack-hosted infrastructure.

## Signature / Usage

Bolt apps subscribe to `function_executed` in the app manifest:

```yaml
settings:
  # ...
  event_subscriptions:
    bot_events:
      - function_executed
```

A step `update_report` as reflected in the manifest:

```yaml
functions:
  update_report:
    title: Update report
    description: ""
    input_parameters:
      report_date:
        type: slack#/types/date
        title: Report Date
        description: ""
        is_required: true
        name: report_date
      report_update:
        type: string
        title: Report Update
        description: ""
        is_required: true
        name: report_update
    output_parameters: {}
```

Deno Slack SDK apps register the definition in the manifest:

```ts
// /manifest.ts

// Import the function
import { GreetingFunctionDefinition } from "./functions/greeting_function.ts"

// ...

export default Manifest({
  //...
  functions: [GreetingFunctionDefinition],
  //...
});
```

Every step must end with `functions.completeSuccess` or `functions.completeError` (Bolt `complete` / `fail`; Deno returns `outputs`/`completed` or `error`).

## Options / Props

| Framework | Languages | Hosting | Data |
| --- | --- | --- | --- |
| Bolt | Python, JavaScript, Java | Self-hosted | Any external database |
| Deno Slack SDK | TypeScript | Slack-hosted | Slack datastores; connector steps |

| Capability | Workflow Builder | Bolt app | Deno SDK app |
| --- | --- | --- | --- |
| Events API | No | Yes | Subset via event triggers |
| App Home | No | Yes | No |
| Slash commands | No | Yes | Invocation only |
| Incoming webhooks (send) | No | Yes | Yes |
| Slack-hosted | Yes (paid) | No | Yes (paid) |
| Self-host or Marketplace listing | No | Yes | No |
| Admin, SCIM, Discovery, Legal Holds, Audit Logs APIs | No | Yes (Enterprise, or Business+ for SCIM) | No |

| Run On Slack Infrastructure (ROSI) | Detail |
| --- | --- |
| Runtime | Deno (JavaScript / TypeScript) on AWS Lambda, per-app isolation |
| Datastores | DynamoDB-backed, optimized for 1GB; not relational, not file storage |
| Outbound ports | 80, 443, 25, 465, 587; domains listed as outgoing domains in the manifest |
| Logs | Kept 7 days; `slack activity` (`apps.activities.list`) |
| CLI token | `xoxp`, 12 hour lifetime, refreshed automatically; datastore access only. Login ticket expires in 5 minutes |
| Workflow token | `xwfp`, cannot be refreshed; ends after 15 minutes or when the step completes or errors |

## Notes

- Workflow Builder and custom steps require a paid plan; the [Developer Program](https://api.slack.com/developer-program) offers a sandbox.
- For Bolt, app settings are the source of truth for the manifest; add steps under **Workflow Steps** (`callback_id`, input and output parameters). Apps with steps must be org-ready. Deno apps are managed only with the CLI.
- Not possible: importing whole coded workflows into Workflow Builder (only functions), running a workflow on another workflow's execution, publishing steps to the Marketplace or distributing them publicly.
- In a standalone workspace, step apps work only there; in an Enterprise org they must be org-installed and granted to at least one workspace.
- External Slack Connect users cannot run workflows containing your org's custom or connector steps (`home_team_only`).
- A second workflow with a link trigger can be connected through Workflow Buttons.
- ROSI supports EKM and data residency for app datastores, developer logs, execution payloads, secrets and third-party auth; listed compliance includes ISO 27001, SOC 2 Type 2, HITRUST, HIPAA and FedRAMP Moderate. Third-party systems connect via OAuth2.
- The source text mentions adding Deno definitions to `manifest.json`, while its example file is `manifest.ts`.

## Related

- [Handling interactions](./user-interaction.md)
- [Workflow Builder help](https://slack.com/help/articles/360035692513-Guide-to-Slack-Workflow-Builder)
- [Deno Slack SDK](https://docs.slack.dev/tools/deno-slack-sdk)
