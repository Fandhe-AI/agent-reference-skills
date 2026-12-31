---
source: https://docs.slack.dev/reference/methods/admin.workflows.search
---

# admin.workflows.search

Searches workflows in a team or enterprise.

## Signature / Usage

```http
POST https://slack.com/api/admin.workflows.search
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.workflows.search` |
| JavaScript (Bolt) | `app.client.admin.workflows.search` |
| Python (Bolt) | `app.client.admin_workflows_search` |
| Java (Bolt) | `app.client().adminWorkflowsSearch` |

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin.workflows:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `query` | string | no | — | Text matched against workflow names or descriptions. Example: `Time off`. |
| `app_id` | — | no | — | Return workflows belonging to this parent app ID. Example: `A12345`. |
| `cursor` | string | no | — | Pass the previous call's `next_cursor` to get the next page. Example: `dXNlcjpVMDYxTkZUVDI=`. |
| `limit` | integer | no | `20` | Number of results per call, from 1 to 50. Example: `20`. |
| `no_collaborators` | boolean | no | — | Return only workflows that have no collaborators. Default `false`. |
| `collaborator_ids` | array | no | — | Return only workflows in which every listed user is a manager or collaborator. |
| `num_trigger_ids` | integer | no | `10` | How many trigger IDs to fetch per workflow; default `10`, maximum `100`. |
| `is_sales_elevate` | boolean | no | — | Filter by Sales Elevate status. |
| `source` | string | no | — | Filter by the source a workflow was created from. Values: `code`, `workflow_builder`, `sales_home`, `agent`. |
| `sort` | string | no | `name` | Field used to order the results. Values: `name`. |
| `sort_dir` | string | no | `desc` | Sort direction: `asc` (ascending, 1 to 3 or a to c) or `desc` (descending). Values: `asc`, `desc`. |
| `trigger_type_id` | string | no | — | Return only workflows that have this trigger type. |
| `publish_status` | string | no | `published` | Filter by published status. Values: `all`, `published`, `unpublished`. |
| `step_function_ids` | array | no | — | Return only workflows that use every one of these step function IDs. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `invalid_cursor` | The `cursor` is invalid or has stopped being valid. |
| `not_allowed` | Access to this API method is denied for the user. |

## Notes

- Covers all workflows in the caller's top-level team, with filters such as app ID and name.
- The caller needs permission to manage apps for the workspace or enterprise.
- Trigger data such as `trigger_types` or `trigger_ids` may cover only some triggers when a workflow has very many. `num_trigger_ids` fetches more, up to a capped maximum.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.workflows methods](./README.md)
- [Scopes](../../scopes/README.md)
