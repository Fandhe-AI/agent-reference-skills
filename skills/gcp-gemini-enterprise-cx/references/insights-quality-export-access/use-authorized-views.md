---
source: https://docs.cloud.google.com/gemini-enterprise-cx/insights/use-authorized-views
---

# Use Authorized Views

Preview. Use an authorized view to retrieve conversation data, perform analysis, or edit feedback labels within the data scope the view defines. You can't use authorized views to edit or import conversation data, train topic models, or create scorecards. Choose **No view** in the console to use your assigned IAM permissions (the default state).

## Signature / Usage

Placeholders: `PROJECT_ID`, `LOCATION` / `LOCATION_ID` (the location of your Customer Experience Insights data), `AUTHORIZED_VIEW_SET_ID` (a user-defined identifier, or the wildcard `-` when searching), `AUTHORIZED_VIEW_ID`, `CONVERSATION_ID`, `OPERATION_ID`.

### Search your authorized views

Retrieves all authorized views you have access to. Not in the official docs: the example searches only within the given `AUTHORIZED_VIEW_SET_ID` and filters by display name with `query`; omitting `query` returns all the views in that set. To search all sets, use `-` as the set ID (the `contactcenterinsights.v1` Discovery document, `authorizedViews.search` `parent`: "If the parent is set to `-`, all AuthorizedViews under the location will be returned."). Query parameters: `PAGE_SIZE` (maximum views to return; zero lets the service choose a default; a non-empty `next_page_token` in the response means more data), `PAGE_TOKEN` (from the last `SearchAuthorizedViewsResponse`; not in the official docs: the first search below sends no page token, and for later pages you add `--data-urlencode "pageToken=NEXT_PAGE_TOKEN"` with the previous response's `nextPageToken`), `QUERY` (the source calls it `FILTER`: a filter expression on the fields `authorized_view_id`, `display_name`, `conversation_filter`, `create_time`, `update_time`; arbitrary and/or expressions; regular expressions for string fields) and `ORDER_BY` (examples `create_time`, `update_time desc`). Filter examples from the source: `display_name = "My View"`, `conversation_filter =~ ".*agent-1.*"`, `create_time > "2022-01-01T00:00:00Z"`, `display_name =~ ".*View.*"`, `create_time > "2022-01-01T00:00:00Z" AND create_time <= "2022-01-02T00:00:00Z"`.

Not in the official docs: the REST examples on this page use the `contactcenterinsights.googleapis.com` host, which serves the resource location `us-central1` (regionalization page: "For historical reasons, Customer Experience Insights uses the resource location ID `us-central1` for the global endpoint, instead of `global` which is used by newer APIs."). For another region, change both the host to `LOCATION_ID-contactcenterinsights.googleapis.com` and the `LOCATION_ID` in the path ("You need to change both the host of the URL and the resource location to use the regional instance."); see [regionalization.md](./regionalization.md).

Adapted (not in the official docs): the filter query parameter is `query` (the `contactcenterinsights.v1` Discovery document has no `filter` parameter on `authorizedViews.search`), so `filter=FILTER` became `query`, whose value is read from the shell variable `QUERY` (set on its own line in single quotes, here to the source's filter example `display_name = "My View"`; replace it with your filter) and passed as `--data-urlencode "query=${QUERY}"`. The query parameters (`pageSize`, `query` and `orderBy`; add `pageToken` for later pages) are passed with `-G` and `--data-urlencode` instead of being written into the URL, so a value with spaces or quotes such as `display_name = "My View"` is URL-encoded; `pageToken` is left out of this first search, because the token comes from a previous response; and the parameter names are the `contactcenterinsights.v1` Discovery document's `pageSize`, `orderBy` and `pageToken` instead of the source's `page_size`, `order_by` and `page_token` (`man curl` 8.7.1, `-G`: "When used, this option makes all data specified with -d, --data, --data-binary or --data-urlencode to be used in an HTTP GET request instead of the POST request that otherwise would be used. The data is appended to the URL with a '?' separator."). Also, the access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the command runs in a subshell that starts with `set +x`, so a shell trace (`set -x`) does not print the token and `TOKEN` does not stay in your shell. `set +a; unset TOKEN;` comes next, so the new token is not exported to curl's environment even if the calling shell has `allexport` (`set -a`) on or has already exported `TOKEN`. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `-q` (the first argument) makes curl skip `.curlrc`, so a `trace` or `trace-ascii` set there cannot record the credential headers.

```bash
QUERY='display_name = "My View"'
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -G -X GET \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     --data-urlencode "pageSize=PAGE_SIZE" \
     --data-urlencode "query=${QUERY}" \
     --data-urlencode "orderBy=ORDER_BY" \
     "https://contactcenterinsights.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/authorizedViewSets/AUTHORIZED_VIEW_SET_ID/authorizedViews:search" )
```

Response from the source, paired with the request above without its `query` line (not in the official docs: that request returns every view in the set):

```json
{
  "authorizedViews": [
    {
      "name": "projects/my-project/locations/us-central1/authorizedViewSets/my-view-set/authorizedViews/my-view-1",
      "displayName": "My First View",
      "conversationFilter": "agent_id = \"agent-1\"",
      "createTime": "2022-01-01T00:00:00.000000Z",
      "updateTime": "2022-01-01T00:00:00.000000Z"
    },
    {
      "name": "projects/my-project/locations/us-central1/authorizedViewSets/my-view-set/authorizedViews/my-view-2",
      "displayName": "My Second View",
      "conversationFilter": "agent_id = \"agent-2\"",
      "createTime": "2022-01-01T00:00:00.000000Z",
      "updateTime": "2022-01-01T00:00:00.000000Z"
    }
  ],
  "nextPageToken": "next-page-token"
}
```

### Get an authorized conversation

Requires `contactcenterinsights.authorizedConversations.get`.

Adapted (not in the official docs): The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the command runs in a subshell that starts with `set +x`, so a shell trace (`set -x`) does not print the token and `TOKEN` does not stay in your shell. `set +a; unset TOKEN;` comes next, so the new token is not exported to curl's environment even if the calling shell has `allexport` (`set -a`) on or has already exported `TOKEN`. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `-q` (the first argument) makes curl skip `.curlrc`, so a `trace` or `trace-ascii` set there cannot record the credential headers.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X GET \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     "https://contactcenterinsights.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/authorizedViewSets/AUTHORIZED_VIEW_SET_ID/authorizedViews/AUTHORIZED_VIEW_ID/conversations/CONVERSATION_ID" )
```

### List authorized conversations

Requires `contactcenterinsights.authorizedConversations.list`. `PAGE_SIZE` is the number of conversations per page. Not in the official docs: for later pages, add `-G --data-urlencode "pageToken=NEXT_PAGE_TOKEN"` per `nextPageToken`.

Adapted (not in the official docs): The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the command runs in a subshell that starts with `set +x`, so a shell trace (`set -x`) does not print the token and `TOKEN` does not stay in your shell. `set +a; unset TOKEN;` comes next, so the new token is not exported to curl's environment even if the calling shell has `allexport` (`set -a`) on or has already exported `TOKEN`. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `-q` (the first argument) makes curl skip `.curlrc`, so a `trace` or `trace-ascii` set there cannot record the credential headers.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X GET \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     "https://contactcenterinsights.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/authorizedViewSets/AUTHORIZED_VIEW_SET_ID/authorizedViews/AUTHORIZED_VIEW_ID/conversations?pageSize=PAGE_SIZE" )
```

### Get an authorized operation

Requires `contactcenterinsights.authorizedOperations.get`.

Adapted (not in the official docs): the URL uses the authorized view's operations path (`projects.locations.authorizedViewSets.authorizedViews.operations.get` in the `contactcenterinsights.v1` Discovery document) instead of the source's project-level `.../locations/LOCATION_ID/operations/OPERATION_ID`, to match the list example below. Also, the access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the command runs in a subshell that starts with `set +x`, so a shell trace (`set -x`) does not print the token and `TOKEN` does not stay in your shell. `set +a; unset TOKEN;` comes next, so the new token is not exported to curl's environment even if the calling shell has `allexport` (`set -a`) on or has already exported `TOKEN`. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `-q` (the first argument) makes curl skip `.curlrc`, so a `trace` or `trace-ascii` set there cannot record the credential headers.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X GET \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     "https://contactcenterinsights.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/authorizedViewSets/AUTHORIZED_VIEW_SET_ID/authorizedViews/AUTHORIZED_VIEW_ID/operations/OPERATION_ID" )
```

### List authorized operations

Requires `contactcenterinsights.authorizedOperations.list`. Not in the official docs: page as above.

Adapted (not in the official docs): removed the trailing `/` after `operations` to match the `authorizedViews.operations.list` path. Also, the access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the command runs in a subshell that starts with `set +x`, so a shell trace (`set -x`) does not print the token and `TOKEN` does not stay in your shell. `set +a; unset TOKEN;` comes next, so the new token is not exported to curl's environment even if the calling shell has `allexport` (`set -a`) on or has already exported `TOKEN`. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `-q` (the first argument) makes curl skip `.curlrc`, so a `trace` or `trace-ascii` set there cannot record the credential headers.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X GET \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     "https://contactcenterinsights.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/authorizedViewSets/AUTHORIZED_VIEW_SET_ID/authorizedViews/AUTHORIZED_VIEW_ID/operations" )
```

## Options / Props

### Permissions for authorized conversations

| Permission | Description |
|---|---|
| `contactcenterinsights.authorizedConversations.get` | Use an authorized view to get a conversation. |
| `contactcenterinsights.authorizedConversations.list` | Use an authorized view to list conversations. |

### Permissions for authorized operations

| Permission | Description |
|---|---|
| `contactcenterinsights.authorizedOperations.get` | Use an authorized view to get an operation. |
| `contactcenterinsights.authorizedOperations.list` | Use an authorized view to list operations. |

### Predefined roles

| Role | Description |
|---|---|
| `roles/contactcenterinsights.authorizedEditor` | Contact Center AI Insights authorized editor: "Grants read and write access to Authorized resources." (the source: "Provides read/write access to all authorized Customer Experience Insights resources.") |
| `roles/contactcenterinsights.authorizedViewer` | Contact Center AI Insights authorized viewer: "Grants read access to Authorized resources." (the source: "Provides full access to all Customer Experience Insights authorized resources."; see Notes) |

## Notes

- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). The subshell with `set +x` keeps the token out of `set -x` / `bash -x` traces. `set +a` turns off allexport (GNU bash 5.3 manual, `set -a`: "Each variable or function that is created or modified is given the export attribute and marked for export to the environment of subsequent commands."; zsh 5.9 `zshoptions`, `ALL_EXPORT (-a, ksh: -a)`: "All parameters subsequently defined are automatically exported."), and `unset TOKEN` (bash: "For each name, remove the corresponding variable or function.") drops a `TOKEN` inherited by the subshell together with its export attribute, so the token assigned next is not in curl's environment. `--fail-with-body` (curl 7.76.0 or later) is added so that an HTTP 4xx/5xx response exits non-zero. `-q` is placed first (`man curl` 8.7.1, `-q, --disable`: "If used as the first parameter on the command line, the curlrc config file is not read or used."), because a `trace` / `trace-ascii` in `.curlrc` ("Enables a full trace dump of all incoming and outgoing data") would write the `Authorization` header to a file.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/insights/use-authorized-views (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://contactcenterinsights.googleapis.com/$discovery/rest?version=v1 (Discovery document `contactcenterinsights.v1`, revision 20261104)
- Preview: the source states this feature is subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms; Pre-GA features are available "as is" and might have limited support.
- Corrected from the official docs: the source describes `roles/contactcenterinsights.authorizedViewer` as "Provides full access to all Customer Experience Insights authorized resources."; the IAM roles and permissions reference titles it "Contact Center AI Insights authorized viewer" and describes it as "Grants read access to Authorized resources.", and lists write permissions such as `contactcenterinsights.authorizedAnalyses.create` and `.delete` for `roles/contactcenterinsights.authorizedEditor` ("Grants read and write access to Authorized resources.") but not for the viewer role. The table quotes the IAM reference first.
- The source's Predefined roles table writes `roles/contactcenterinsights.authorizeEditor`; the table above uses the role ID from the IAM roles and permissions reference, `roles/contactcenterinsights.authorizedEditor` (https://docs.cloud.google.com/iam/docs/roles-permissions/contactcenterinsights, retrieved 2026-11-21).
- Managers and agents need view access on the project (`resourcemanager.projects.get`) to use the console; the source suggests `roles/browser` for basic access. Authorized view users only need `contactcenterinsights.authorizedViews.get` plus the corresponding `authorized` permissions. Grant these on specific authorized views with the `SetIamPolicy` methods.
- Warning from the source: "Granting authorized view permissions and roles at the project level, rather than the authorized view level, results in agents having access to all authorized views." Also: "Don't give agents permissions to manage authorized views."
- Corrected from the official docs: the source's search URL uses the query parameters `page_size`, `page_token` and `order_by`; the `contactcenterinsights.v1` Discovery document defines `authorizedViews.search` with `pageSize` ("The maximum number of view to return in the response."), `pageToken` and `orderBy` ("The order by expression to order authorized views listed in the response."), so the example sends those names.
- Corrected from the official docs: the search example used `filter=FILTER`, but the `contactcenterinsights.v1` Discovery document lists the query parameters `orderBy`, `pageSize`, `pageToken` and `query` for `authorizedViews.search`. The list operations example used `.../authorizedViews/AUTHORIZED_VIEW_ID/operations/` (trailing slash), which does not match the Discovery path of `authorizedViews.operations.list` (`.../authorizedViews/{authorizedViewsId}/operations`).
- Adapted from the official docs: the source's get authorized operation URL `.../locations/LOCATION_ID/operations/OPERATION_ID` is the project-level `projects.locations.operations.get` path, not the authorized view path; the page uses the Discovery document's `projects.locations.authorizedViewSets.authorizedViews.operations.get` (`GET v1/projects/{projectsId}/locations/{locationsId}/authorizedViewSets/{authorizedViewSetsId}/authorizedViews/{authorizedViewsId}/operations/{operationsId}`), which matches the list example. That this path is the one that checks `contactcenterinsights.authorizedOperations.get` is not stated in the official docs.
- The source also shows PowerShell forms and a list-conversations response sample that is not valid JSON (it contains a trailing comma and an empty entry), so it was left out.
- Source inconsistency: the response's `My First View` and `My Second View` do not match the filter `display_name = "My View"`; both kept as in the source.

## Related

- [overview-of-fine-grained-access-control.md](./overview-of-fine-grained-access-control.md)
