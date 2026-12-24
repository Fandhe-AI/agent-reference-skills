---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_dbqms.html
---

# Database Query Metadata Service IAM actions, resources and condition keys (`dbqms`)

## Signature / Usage

Use `dbqms:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `dbqms` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `dbqms:CreateFavoriteQuery` | Grants permission to create a new favorite query | Write | not listed | not listed |
| `dbqms:CreateQueryHistory` | Grants permission to add a query to the history | Write | not listed | not listed |
| `dbqms:CreateTab` | Grants permission to create a new query tab | Write | not listed | not listed |
| `dbqms:DeleteFavoriteQueries` | Grants permission to delete saved queries | Write | not listed | not listed |
| `dbqms:DeleteQueryHistory` | Grants permission to delete a historical query | Write | not listed | not listed |
| `dbqms:DeleteTab` | Grants permission to delete query tab | Write | not listed | not listed |
| `dbqms:DescribeFavoriteQueries` | Grants permission to list saved queries and associated metadata | List | not listed | not listed |
| `dbqms:DescribeQueryHistory` | Grants permission to list history of queries that were run | List | not listed | not listed |
| `dbqms:DescribeTabs` | Grants permission to list query tabs and associated metadata | List | not listed | not listed |
| `dbqms:GetQueryString` | Grants permission to retrieve favorite or history query string by id | Read | not listed | not listed |
| `dbqms:UpdateFavoriteQuery` | Grants permission to update saved query and description | Write | not listed | not listed |
| `dbqms:UpdateQueryHistory` | Grants permission to update the query history | Write | not listed | not listed |
| `dbqms:UpdateTab` | Grants permission to update query tab | Write | not listed | not listed |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_dbqms.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: the service's own guide (`https://docs.aws.amazon.com/qldb/latest/developerguide/`) could not be searched: its table of contents and full-text Markdown return HTTP 404 (checked 2026-12-24). The Amazon Aurora User Guide, the guide of another service, has an example that names `dbqms:`: https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/query-editor.html (not copied here).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
