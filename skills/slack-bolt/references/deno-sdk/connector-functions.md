---
source:
  - https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions
  - https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/google.sheets/add_spreadsheet_row
  - https://docs.slack.dev/tools/deno-slack-sdk/guides/creating-connector-functions
  - https://docs.slack.dev/tools/deno-slack-sdk/guides/controlling-permissions-for-admins
  - https://docs.slack.dev/tools/deno-slack-sdk/guides/creating-slack-functions
---

# Connector functions

Workflow steps for services outside Slack; they take inputs and are added to a workflow like Slack functions.

## Signature / Usage

Connectors behave like Slack functions, which are added with `addStep`. Their definitions come from the `deno-slack-hub` module, mapped in `import_map.json`:

```json
{
  "imports": {
    "deno-slack-hub/": "https://deno.land/x/deno_slack_hub@2.2.0/",
    "deno-slack-sdk/": "https://deno.land/x/deno_slack_sdk@2.14.2/",
    "deno-slack-api/": "https://deno.land/x/deno_slack_api@2.8.0/"
  }
}
```

Add a connector as a workflow step (excerpt: `SomeWorkflow` is defined elsewhere).

Adapted (not in the official docs): the step inputs elided in the usage example are filled with placeholder values for the required inputs.

```ts
import { Connectors } from "deno-slack-hub/mod.ts";

SomeWorkflow.addStep(
  Connectors.GoogleSheets.functions.AddSpreadsheetRow,
  {
    spreadsheet_id: "your-spreadsheet-id",
    sheet_title: "your-sheet-title",
    columns: { "0": "first cell", "1": "second cell" },
    google_access_token: { credential_source: "END_USER" },
  },
);
```

## Options / Props

Each name links to the official page with that connector's schema, inputs, and outputs.

| Service | Connectors |
| --- | --- |
| Adobe Sign | [send_agreement](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/adobe.sign/send_agreement) |
| Airtable | [add_record](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/airtable/add_record), [delete_record](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/airtable/delete_record), [select_record](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/airtable/select_record), [update_record](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/airtable/update_record) |
| Asana | [add_task_to_section](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/asana/add_task_to_section), [create_comment](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/asana/create_comment), [create_project](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/asana/create_project), [create_task](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/asana/create_task), [update_task](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/asana/update_task) |
| Atlassian Bitbucket | [create_issue](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/atlassian.bitbucket/create_issue), [merge_pull_request](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/atlassian.bitbucket/merge_pull_request), [update_issue](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/atlassian.bitbucket/update_issue) |
| Basecamp | [create_project](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/basecamp/create_project), [create_todo](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/basecamp/create_todo), [create_todo_list](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/basecamp/create_todo_list), [mark_todo_complete](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/basecamp/mark_todo_complete), [mark_todo_pending](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/basecamp/mark_todo_pending) |
| Box | [copy_file](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/box.core/copy_file), [create_folder](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/box.core/create_folder) |
| Box Sign | [create_sign_request](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/box.sign/create_sign_request) |
| Calendly | [get_meeting_link](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/calendly/get_meeting_link) |
| ClickUp | [create_task](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/clickup/create_task), [update_task](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/clickup/update_task) |
| Deel | [add_time_off_request](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/deel/add_time_off_request), [create_contract](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/deel/create_contract) |
| Dialpad | [send_sms](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/dialpad/send_sms) |
| DocuSign | [create_envelope](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/docusign/create_envelope), [send_envelope](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/docusign/send_envelope) |
| Dropbox | [copy_document](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/dropbox.core/copy_document), [create_folder](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/dropbox.core/create_folder), [create_share_link](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/dropbox.core/create_share_link), [delete_document](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/dropbox.core/delete_document), [move_document](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/dropbox.core/move_document) |
| Dropbox Sign | [send_signature_request_with_template](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/dropbox.sign/send_signature_request_with_template) |
| FireHydrant | [create_incident](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/firehydrant/create_incident), [create_task](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/firehydrant/create_task), [update_incident](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/firehydrant/update_incident), [update_task](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/firehydrant/update_task) |
| Giphy | [get_random_gif](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/giphy/get_random_gif), [get_translated_gif](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/giphy/get_translated_gif) |
| GitHub | [create_issue](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/github.cloud/create_issue), [update_issue](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/github.cloud/update_issue) |
| GitHub Enterprise Server | [create_issue](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/github.enterprise_server/create_issue) |
| GitLab | [create_issue](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/gitlab/create_issue) |
| Google Calendar | [add_to_event](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/google.calendar/add_to_event), [create_event](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/google.calendar/create_event), [update_event](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/google.calendar/update_event) |
| Google Mail | [send_email](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/google.mail/send_email) |
| Google Meet | [start_meeting](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/google.meet/start_meeting) |
| Google Sheets | [add_spreadsheet_row](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/google.sheets/add_spreadsheet_row), [delete_spreadsheet_row](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/google.sheets/delete_spreadsheet_row), [select_spreadsheet_row](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/google.sheets/select_spreadsheet_row), [update_spreadsheet_row](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/google.sheets/update_spreadsheet_row) |
| Google Tasks | [create_tasklist](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/google.tasks/create_tasklist), [insert_task](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/google.tasks/insert_task) |
| Greenhouse Onboarding | [create_pending_hire](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/greenhouse.onboarding/create_pending_hire), [fetch_employees](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/greenhouse.onboarding/fetch_employees) |
| Greenhouse Recruiting | [hire_application](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/greenhouse.recruiting/hire_application), [list_candidate_activity](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/greenhouse.recruiting/list_candidate_activity), [list_job_candidates](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/greenhouse.recruiting/list_job_candidates), [reject_application](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/greenhouse.recruiting/reject_application) |
| Guru | [add_comment](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/guru/add_comment), [create_card](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/guru/create_card), [delete_card](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/guru/delete_card), [unverify_card](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/guru/unverify_card), [update_card](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/guru/update_card), [verify_card](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/guru/verify_card) |
| Intercom | [create_article](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/intercom/create_article), [create_ticket](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/intercom/create_ticket) |
| Jira Cloud | [create_issue](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/jira.cloud/create_issue), [edit_issue](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/jira.cloud/edit_issue) |
| LaunchDarkly | [create_approval_request_update_flag](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/launchdarkly/create_approval_request_update_flag), [create_feature_flag](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/launchdarkly/create_feature_flag), [update_feature_flag_state](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/launchdarkly/update_feature_flag_state), [update_target_feature_flag](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/launchdarkly/update_target_feature_flag), [update_target_segment](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/launchdarkly/update_target_segment) |
| Lever | [create_interview](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/lever/create_interview), [create_opportunity](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/lever/create_opportunity), [create_panel](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/lever/create_panel) |
| Linear | [add_comment](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/linear/add_comment), [create_issue](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/linear/create_issue), [create_project](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/linear/create_project), [update_issue](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/linear/update_issue) |
| Loopio | [create_project](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/loopio/create_project) |
| Lucid | [create_document](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/lucid/create_document) |
| Mailchimp | [add_contact](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/mailchimp/add_contact), [create_campaign](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/mailchimp/create_campaign), [get_campaign_report](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/mailchimp/get_campaign_report), [send_campaign](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/mailchimp/send_campaign) |
| Microsoft Excel | [add_worksheet_row](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/microsoft.excel/add_worksheet_row), [delete_worksheet_row](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/microsoft.excel/delete_worksheet_row), [select_worksheet_row](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/microsoft.excel/select_worksheet_row), [update_worksheet_row](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/microsoft.excel/update_worksheet_row) |
| Microsoft OneDrive | [copy_file](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/microsoft.onedrive/copy_file), [create_file](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/microsoft.onedrive/create_file) |
| Microsoft OneNote | [create_page](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/microsoft.onenote/create_page), [update_page](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/microsoft.onenote/update_page) |
| Microsoft Outlook Calendar | [create_event](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/microsoft.outlook.calendar/create_event), [send_email](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/microsoft.outlook.email/send_email) |
| Microsoft Teams Calls | [create_meeting](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/microsoft.teams/create_meeting), [update_meeting](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/microsoft.teams/update_meeting) |
| Miro | [copy_board](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/miro/copy_board), [create_board](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/miro/create_board) |
| Monday | [archive_board](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/monday/archive_board), [create_board](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/monday/create_board), [create_group](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/monday/create_group), [create_item](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/monday/create_item) |
| Notion | [archive_page](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/notion/archive_page), [create_page](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/notion/create_page) |
| PagerDuty | [add_a_note](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/pagerduty/add_a_note), [create_incident](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/pagerduty/create_incident), [escalate_incident](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/pagerduty/escalate_incident), [resolve_incident](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/pagerduty/resolve_incident), [send_status_update](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/pagerduty/send_status_update), [update_incident](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/pagerduty/update_incident) |
| Ramp | [create_physical_card](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/ramp/create_physical_card), [create_spend_request](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/ramp/create_spend_request), [create_virtual_card](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/ramp/create_virtual_card), [get_spend_request](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/ramp/get_spend_request), [suspend_card](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/ramp/suspend_card), [terminate_card](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/ramp/terminate_card), [unlock_card](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/ramp/unlock_card) |
| RingCentral | [send_sms](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/ringcentral/send_sms) |
| Rootly | [create_alert](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/rootly/create_alert), [create_cause](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/rootly/create_cause), [update_cause](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/rootly/update_cause) |
| Salesforce | [create_record](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/salesforce/create_record), [delete_record](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/salesforce/delete_record), [read_record](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/salesforce/read_record), [run_flow](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/salesforce/run_flow), [update_record](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/salesforce/update_record) |
| ServiceNow | [create_incident](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/servicenow/create_incident), [get_incident](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/servicenow/get_incident), [update_incident](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/servicenow/update_incident) |
| SmartRecruiters | [create_candidate](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/smartrecruiters/create_candidate), [create_candidate_and_assign_to_job](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/smartrecruiters/create_candidate_and_assign_to_job), [give_candidate_review](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/smartrecruiters/give_candidate_review) |
| Smartsheet | [add_row](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/smartsheet/add_row), [delete_row](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/smartsheet/delete_row), [select_row](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/smartsheet/select_row), [update_row](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/smartsheet/update_row) |
| Snyk | [create_ignore](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/snyk/create_ignore) |
| SurveyMonkey | [copy_survey](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/surveymonkey/copy_survey), [copy_survey_from_template](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/surveymonkey/copy_survey_from_template) |
| Travis CI | [cancel_build](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/travisci/cancel_build), [restart_build](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/travisci/restart_build), [trigger_build](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/travisci/trigger_build) |
| Twilio | [send_sms](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/twilio/send_sms) |
| Typeform | [create_workspace](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/typeform/create_workspace), [duplicate_form](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/typeform/duplicate_form), [get_form](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/typeform/get_form), [get_form_insights](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/typeform/get_form_insights) |
| Webex | [create_meeting](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/webex/create_meeting) |
| Workast | [create_task](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/workast/create_task) |
| Wrike | [comment_on_a_folder](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/wrike/comment_on_a_folder), [comment_on_a_task](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/wrike/comment_on_a_task), [create_a_folder](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/wrike/create_a_folder), [create_a_task](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/wrike/create_a_task), [update_a_task](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/wrike/update_a_task) |
| Zendesk | [add_tags](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/zendesk/add_tags), [create_ticket](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/zendesk/create_ticket), [remove_tags](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/zendesk/remove_tags), [update_ticket](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/zendesk/update_ticket) |
| Zoom | [create_meeting](https://docs.slack.dev/tools/deno-slack-sdk/reference/connector-functions/zoom/create_meeting) |

## Notes

- A workflow with a connector that uses end-user authentication (`credential_source: "END_USER"`) can only be started by a link trigger.
- Connectors built by your organization block Slack Connect external users from running the workflow; a `home_team_only` warning can appear.
- Enterprise organizations can approve or deny each connector function separately from the app itself.
- Running `manifest validate` installs an approved connector function, or reports that it is denied or pending approval.
- In Enterprise organization workspaces only: if a connector needs admin approval, installing the app offers to file a request, and `N` sends none.
- Source inconsistency: `zendesk/remove_tags` has its own page but is missing from the catalog; `microsoft.outlook.email/send_email` is listed under Microsoft Outlook Calendar.

## Related

- [Security and admin approval](./security-and-admin-approval.md)
- [Workflows](./workflows.md)
