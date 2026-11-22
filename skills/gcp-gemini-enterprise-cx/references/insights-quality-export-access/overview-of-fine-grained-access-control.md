---
source: https://docs.cloud.google.com/gemini-enterprise-cx/insights/overview-of-fine-grained-access-control
---

# Fine-Grained Access Control Overview

Preview. Authorized views let an administrator grant individual users access to a specific portion of Customer Experience Insights data without access to all the data. An authorized view has full access to the data and uses a filter expression to restrict what the user can access; if each user gets access to only one authorized view, the user sees only the portion that the view's filter allows. Not in the official docs: the filter applies to requests made through the view; **No view** uses "your assigned Identity and Access Management (IAM) permissions" (use-authorized-views.md), so a user who also holds direct CX Insights permissions, for example through a project, folder or group grant, can still read the data.

## Signature / Usage

Use authorized views to: let a manager view and analyze only conversations for agents in their reporting chain; allow an agent to view only their own conversations; retrieve conversation data; perform analysis; edit feedback labels. You can't use them to: edit or import conversation data, train topic models, or create score cards.

Authorized views are resources with built-in identities and require permissions to access CX Insights data. Group them into authorized view sets to organize permissions, for example to grant a role to all authorized views in a set instead of to each view using principal identifiers for sets of resources.

Steps to grant a user fine-grained access (not in the official docs: reordered so the view exists before it is granted a role, and with a completion check; see Notes):

1. Create an authorized view set to group the authorized views.
2. Create an authorized view to define the data restrictions.
3. Grant a role on the project to the authorized view, to allow access to CX Insights data. Not in the official docs: the official docs give no IAM principal identifier for a single authorized view; the create-and-manage page grants the project role to every view in a set, with the member `principalSet://contactcenterinsights.googleapis.com/projects/PROJECT_NUMBER/type/AuthorizedView/ancestor.name/authorizedViewSets/editor-view-set` for the set `editor-view-set` (see Notes).
4. Grant the user a different role on the authorized view, to allow the user to perform actions through it.
5. Not in the official docs: grants inherited from a folder or organization, and grants through a group, also let the user read this project's conversations outside the view. Check where the user's access to this project comes from, for example with Policy Analyzer (https://docs.cloud.google.com/policy-intelligence/docs/analyze-iam-policies); group expansion needs "the `groups.read` Google Workspace permission", so confirm the membership of any group that the result does not expand. Change only grants that apply to this project, and before you edit a shared group or an inherited policy, check what else the change removes for the user and for other members. The setup is complete when, with the user's own credentials, the allowed view returns conversations, other views and **No view** are denied, and no project-level grant of an authorized-view role to the user remains (use-authorized-views.md: "Granting authorized view permissions and roles at the project level, rather than the authorized view level, results in agents having access to all authorized views.").

Example: to allow view access to conversations, grant the `contactcenterinsights.conversations.get` permission to the authorized view through the `roles/contactcenterinsights.viewer` role at the project level, and grant the user the corresponding `contactcenterinsights.authorizedConversations.get` permission through the `roles/contactcenterinsights.authorizedViewer` role on the authorized view. The user's access is the combination of: the user has `contactcenterinsights.authorizedConversations.get` on the authorized view; the authorized view filter doesn't restrict the conversation; the authorized view has `contactcenterinsights.conversations.get` on the project.

Reading a conversation through an authorized view (snippet borrowed from the use-authorized-views page):

Not in the official docs: the REST examples on this page use the `contactcenterinsights.googleapis.com` host, which serves the resource location `us-central1` (regionalization page: "For historical reasons, Customer Experience Insights uses the resource location ID `us-central1` for the global endpoint, instead of `global` which is used by newer APIs."). For another region, change both the host to `LOCATION_ID-contactcenterinsights.googleapis.com` and the `LOCATION_ID` in the path ("You need to change both the host of the URL and the resource location to use the regional instance."); see [regionalization.md](./regionalization.md).

Adapted (not in the official docs): The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the command runs in a subshell that starts with `set +x`, so a shell trace (`set -x`) does not print the token and `TOKEN` does not stay in your shell. `set +a; unset TOKEN;` comes next, so the new token is not exported to curl's environment even if the calling shell has `allexport` (`set -a`) on or has already exported `TOKEN`. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `-q` (the first argument) makes curl skip `.curlrc`, so a `trace` or `trace-ascii` set there cannot record the credential headers.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X GET \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     "https://contactcenterinsights.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/authorizedViewSets/AUTHORIZED_VIEW_SET_ID/authorizedViews/AUTHORIZED_VIEW_ID/conversations/CONVERSATION_ID" )
```

## Notes

- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). The subshell with `set +x` keeps the token out of `set -x` / `bash -x` traces. `set +a` turns off allexport (GNU bash 5.3 manual, `set -a`: "Each variable or function that is created or modified is given the export attribute and marked for export to the environment of subsequent commands."; zsh 5.9 `zshoptions`, `ALL_EXPORT (-a, ksh: -a)`: "All parameters subsequently defined are automatically exported."), and `unset TOKEN` (bash: "For each name, remove the corresponding variable or function.") drops a `TOKEN` inherited by the subshell together with its export attribute, so the token assigned next is not in curl's environment. `--fail-with-body` (curl 7.76.0 or later) is added so that an HTTP 4xx/5xx response exits non-zero. `-q` is placed first (`man curl` 8.7.1, `-q, --disable`: "If used as the first parameter on the command line, the curlrc config file is not read or used."), because a `trace` / `trace-ascii` in `.curlrc` ("Enables a full trace dump of all incoming and outgoing data") would write the `Authorization` header to a file.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/insights/overview-of-fine-grained-access-control (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source lists the steps as create the view set, grant a role on the project to the authorized view, create the view, grant the user; the page creates the view first. The set-level grant in step 3 works in either order, because its member is the view set.
- The create-and-manage page (Step 4: Grant project-level permissions to authorized view sets) grants `roles/contactcenterinsights.editor` with `gcloud projects add-iam-policy-binding PROJECT_ID --member="principalSet://contactcenterinsights.googleapis.com/projects/PROJECT_NUMBER/type/AuthorizedView/ancestor.name/authorizedViewSets/editor-view-set" --role="roles/contactcenterinsights.editor"`. Not in the official docs: neither that page nor the IAM page on resources with built-in identities gives a principal identifier for a single authorized view, so the page gives no per-view grant; a set-level grant applies to every view in the set.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/insights/create-and-manage-authorized-views (retrieved 2026-11-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/policy-intelligence/docs/analyze-iam-policies (Required Google Workspace permissions; retrieved 2026-11-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/iam/docs/resources-with-built-in-identities (Principal identifiers for sets of resources; retrieved 2026-11-22 JST; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-cx/insights/use-authorized-views (the source page has no code).
- Preview: the source states this feature is subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms; Pre-GA features are available "as is" and might have limited support.
- The source writes permission names both as `contactcenterinsights.authorizedConversations.get` and `contactcenterinsights.authorizedConversation.get` (singular), and also writes `contactcenterinsights.conversation.get` (singular) for `contactcenterinsights.conversations.get`, and role names as `contactcenterinsights/viewer` and `contactcenterinsights/authorizedViewer`; the use-authorized-views page lists `roles/contactcenterinsights.authorizedViewer` and `roles/contactcenterinsights.authorizeEditor`. The page uses the identifiers of the IAM roles and permissions reference, which uses the role IDs `roles/contactcenterinsights.viewer`, `roles/contactcenterinsights.authorizedViewer` and `roles/contactcenterinsights.authorizedEditor` and the plural permission `contactcenterinsights.authorizedConversations.get` (https://docs.cloud.google.com/iam/docs/roles-permissions/contactcenterinsights, retrieved 2026-11-21).
- Further pages: create and manage authorized views (https://docs.cloud.google.com/gemini-enterprise-cx/insights/create-and-manage-authorized-views) and best practices (https://docs.cloud.google.com/gemini-enterprise-cx/insights/best-practices-for-fine-grained-access-control).

## Related

- [use-authorized-views.md](./use-authorized-views.md)
