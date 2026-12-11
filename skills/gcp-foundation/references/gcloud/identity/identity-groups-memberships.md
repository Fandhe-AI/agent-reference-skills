---
source: https://docs.cloud.google.com/sdk/gcloud/reference/identity/groups/memberships
---

# gcloud identity groups memberships

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud identity groups memberships add

Adapted (not in the official docs): in this help text, the `add` example names the target project with the `PROJECT_ID` placeholder; the email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud identity groups memberships add - create a new membership in an
        existing group

SYNOPSIS
    gcloud identity groups memberships add --group-email=GROUP_EMAIL
        --member-email=MEMBER_EMAIL [--expiration=EXPIRATION]
        [--roles=[ROLES,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new membership in an existing group.

EXAMPLES
    To create a new membership in a group:

        $ gcloud identity groups memberships add \
            --group-email="eng-discuss@example.com" \
            --member-email="user@example.com" \
            --project=PROJECT_ID

REQUIRED FLAGS
     --group-email=GROUP_EMAIL
        The email address of the group the new membership is being added to.

     --member-email=MEMBER_EMAIL
        The email address of the group or user being added to a group.

OPTIONAL FLAGS
     --expiration=EXPIRATION
        Optional time of expiration for the membership. This is given as a
        duration from now, for example '30d', '6m', '3y' for 30 days, 6 months,
        or 3 years respectively.

     --roles=[ROLES,...]
        A comma-separated list of roles for a member within the Group. If not
        specified, MEMBER will be used as a default value.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudidentity/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/identity/

NOTES
    These variants are also available:

        $ gcloud alpha identity groups memberships add

        $ gcloud beta identity groups memberships add
```

### gcloud identity groups memberships check-transitive-membership

Adapted (not in the official docs): in this help text, the email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud identity groups memberships check-transitive-membership - check a
        potential member for transitive membership in a group

SYNOPSIS
    gcloud identity groups memberships check-transitive-membership
        --group-email=GROUP_EMAIL --member-email=MEMBER_EMAIL
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Check a potential member for transitive membership in a group.

EXAMPLES
    To check if a potential member has a transitive membership in a group.

        $ gcloud identity groups memberships check-transitive-membership \
            --group-email=eng@example.com --member-email=eng-discuss@example.com

REQUIRED FLAGS
     --group-email=GROUP_EMAIL
        The email address of the group to check transitive membership for.

     --member-email=MEMBER_EMAIL
        The email address of the member to check transitive membership for.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudidentity/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/identity/

NOTES
    These variants are also available:

        $ gcloud alpha identity groups memberships \
            check-transitive-membership

        $ gcloud beta identity groups memberships check-transitive-membership
```

### gcloud identity groups memberships delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud identity groups memberships delete - delete a membership from an
        existing group

SYNOPSIS
    gcloud identity groups memberships delete --group-email=GROUP_EMAIL
        --member-email=MEMBER_EMAIL [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a membership from an existing group.

EXAMPLES
    To delete a memberships from a group:

        $ gcloud identity groups memberships delete \
            --group-email="eng-discuss@example.com" \
            --member-email="user@example.com" \
            --project=PROJECT_ID

REQUIRED FLAGS
     --group-email=GROUP_EMAIL
        The email address of the group the new membership is being removed
        from.

     --member-email=MEMBER_EMAIL
        The email address of the group or user being removed from the group
        identified by group-email.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudidentity/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/identity/

NOTES
    These variants are also available:

        $ gcloud alpha identity groups memberships delete

        $ gcloud beta identity groups memberships delete
```

### gcloud identity groups memberships describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud identity groups memberships describe - describe a membership in a
        group

SYNOPSIS
    gcloud identity groups memberships describe --group-email=GROUP_EMAIL
        --member-email=MEMBER_EMAIL [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a membership in a group.

EXAMPLES
    To describe a membership in a group:

        $ gcloud identity groups memberships describe \
            --group-email="eng-discuss@example.com" \
            --member-email="user@example.com" \
            --project=PROJECT_ID

REQUIRED FLAGS
     --group-email=GROUP_EMAIL
        The email address of the group whose membership is being described.

     --member-email=MEMBER_EMAIL
        The email address of the member whose membership is being described.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudidentity/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/identity/

NOTES
    These variants are also available:

        $ gcloud alpha identity groups memberships describe

        $ gcloud beta identity groups memberships describe
```

### gcloud identity groups memberships get-membership-graph

Adapted (not in the official docs): in this help text, the email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud identity groups memberships get-membership-graph - get a membership
        graph of just a member or both a member and a group

SYNOPSIS
    gcloud identity groups memberships get-membership-graph --labels=LABELS
        --member-email=MEMBER_EMAIL [--group-email=GROUP_EMAIL]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get a membership graph of just a member or both a member and a group.

EXAMPLES
    To get a membership graph of just a member.

        $ gcloud identity groups memberships get-membership-graph \
            --member-email=eng-discuss@example.com \
            --labels=cloudidentity.googleapis.com/groups.discussion_forum

    To get a membership graph between a member and a group.

        $ gcloud identity groups memberships get-membership-graph \
            --member-email=eng-discuss@example.com --group-email=eng@example.com \
            --labels=cloudidentity.googleapis.com/groups.discussion_forum

REQUIRED FLAGS
     --labels=LABELS
        The labels of the groups in the membership graph.

     --member-email=MEMBER_EMAIL
        The email address of the member to get the membership graph for.

OPTIONAL FLAGS
     --group-email=GROUP_EMAIL
        The email address of the group to constrain the membership graph with.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudidentity/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/identity/

NOTES
    These variants are also available:

        $ gcloud alpha identity groups memberships get-membership-graph

        $ gcloud beta identity groups memberships get-membership-graph
```

### gcloud identity groups memberships list

Adapted (not in the official docs): in this help text, the email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud identity groups memberships list - list memberships in an existing
        group

SYNOPSIS
    gcloud identity groups memberships list --group-email=GROUP_EMAIL
        [--page-token=PAGE_TOKEN] [--view=VIEW; default="basic"]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List memberships in an existing group.

EXAMPLES
    To list memberships of a group:

        $ gcloud identity groups memberships list \
            --group-email="eng-discuss@example.com" --limit=50

REQUIRED FLAGS
     --group-email=GROUP_EMAIL
        The email address of the group to show members for.

FLAGS
     --page-token=PAGE_TOKEN
        The next_page_token value returned from a previous list request, if
        any.

     --view=VIEW; default="basic"
        There are two possible views, 'basic' and 'full', default is 'basic'.
        VIEW must be one of:

         basic
            Response only basic information of the Groups. (e.g.
            'display_name', 'name')

         full
            Response includes all the fields of the Groups

LIST COMMAND FLAGS
     --filter=EXPRESSION
        Apply a Boolean filter EXPRESSION to each resource item to be listed.
        If the expression evaluates True, then that item is listed. For more
        details and examples of filter expressions, run $ gcloud topic filters.
        This flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --limit=LIMIT
        Maximum number of resources to list. The default is unlimited. This
        flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --page-size=PAGE_SIZE
        Some services group resource list output into pages. This flag
        specifies the maximum number of resources per page. The default is
        determined by the service if it supports paging, otherwise it is
        unlimited (no paging). Paging may be applied before or after --filter
        and --limit depending on the service.

     --sort-by=[FIELD,...]
        Comma-separated list of resource field key names to sort by. The
        default order is ascending. Prefix a field with ``~'' for descending
        order on that field. This flag interacts with other flags that are
        applied in this order: --flatten, --sort-by, --filter, --limit.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudidentity/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/identity/

NOTES
    These variants are also available:

        $ gcloud alpha identity groups memberships list

        $ gcloud beta identity groups memberships list
```

### gcloud identity groups memberships modify-membership-roles

Adapted (not in the official docs): in this help text, the `modify-membership-roles` example names the target project with the `PROJECT_ID` placeholder; the email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud identity groups memberships modify-membership-roles -
        add/remove/modify membership roles of a membership in a group

SYNOPSIS
    gcloud identity groups memberships modify-membership-roles
        --group-email=GROUP_EMAIL --member-email=MEMBER_EMAIL
        [--update-roles-params=UPDATE_ROLES_PARAMS
          | --add-roles=ADD_ROLES --remove-roles=[REMOVE_ROLES,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Add/remove/modify membership roles OR update expiry details of membership
    in a group.

EXAMPLES
    To add a new membership role to an existing group-member pair.

        $ gcloud identity groups memberships modify-membership-roles \
            --group-email="eng-discuss@example.com" \
            --member-email="user@example.com" --add-roles=OWNER \
            --project=PROJECT_ID

REQUIRED FLAGS
     --group-email=GROUP_EMAIL
        The email address of the group that member-email belongs to.

     --member-email=MEMBER_EMAIL
        The email address of the group or user that is being updated

OPTIONAL FLAGS
     At most one of these can be specified:

       --update-roles-params=UPDATE_ROLES_PARAMS
          Resource representing the parameters to update membership roles. An
          example would be --update-roles-params
          MEMBER=expiry_details.expire_time.

       Or at least one of these can be specified:

         --add-roles=ADD_ROLES
            Membership roles to be added. Currently supported MembershipRole:
            'MEMBER', 'OWNER', 'MANAGER'.

         --remove-roles=[REMOVE_ROLES,...]
            Membership role names to be removed. Currently supported
            MembershipRole: 'OWNER', 'MANAGER'. MEMBER-less owner is not
            supported so removing just MEMBER role won't be possible.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudidentity/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/identity/

NOTES
    These variants are also available:

        $ gcloud alpha identity groups memberships modify-membership-roles

        $ gcloud beta identity groups memberships modify-membership-roles
```

### gcloud identity groups memberships search-transitive-groups

Adapted (not in the official docs): in this help text, the email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud identity groups memberships search-transitive-groups - search
        transitive groups of a member

SYNOPSIS
    gcloud identity groups memberships search-transitive-groups --labels=LABELS
        --member-email=MEMBER_EMAIL [--page-size=PAGE_SIZE]
        [--page-token=PAGE_TOKEN] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Search transitive groups of a member.

EXAMPLES
    To search transitive groups of a member.

        $ gcloud identity groups memberships search-transitive-groups \
            --labels=cloudidentity.googleapis.com/groups.discussion_forum \
            --member-email=eng-discuss@example.com --page-size=10

REQUIRED FLAGS
     --labels=LABELS
        The labels of the transitive groups.

     --member-email=MEMBER_EMAIL
        The email address of the member to search transitive groups for.

OPTIONAL FLAGS
     --page-size=PAGE_SIZE
        The maximum number of results to return.

     --page-token=PAGE_TOKEN
        The next_page_token value returned from a previous search request, if
        any.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudidentity/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/identity/

NOTES
    These variants are also available:

        $ gcloud alpha identity groups memberships search-transitive-groups

        $ gcloud beta identity groups memberships search-transitive-groups
```

### gcloud identity groups memberships search-transitive-memberships

Adapted (not in the official docs): in this help text, the email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud identity groups memberships search-transitive-memberships - search
        transitive memberships of a group

SYNOPSIS
    gcloud identity groups memberships search-transitive-memberships
        --group-email=GROUP_EMAIL [--page-size=PAGE_SIZE]
        [--page-token=PAGE_TOKEN] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Search transitive memberships of a group.

EXAMPLES
    To search transitive memberships of a group.        $ gcloud identity groups memberships search-transitive-memberships \
            --group-email=eng@example.com --page-size=10

REQUIRED FLAGS
     --group-email=GROUP_EMAIL
        The email address of the group to search transitive memberships for.

OPTIONAL FLAGS
     --page-size=PAGE_SIZE
        The maximum number of results to return.

     --page-token=PAGE_TOKEN
        The next_page_token value returned from a previous search request, if
        any.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudidentity/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/identity/

NOTES
    These variants are also available:

        $ gcloud alpha identity groups memberships \
            search-transitive-memberships

        $ gcloud beta identity groups memberships \
            search-transitive-memberships
```

### gcloud beta identity groups memberships add

```text
NAME
    gcloud beta identity groups memberships add - create a new membership in an
        existing group

SYNOPSIS
    gcloud beta identity groups memberships add --group-email=GROUP_EMAIL
        --member-email=MEMBER_EMAIL [--expiration=EXPIRATION]
        [--organization=ORGANIZATION] [--roles=[ROLES,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta identity groups memberships check-transitive-membership

```text
NAME
    gcloud beta identity groups memberships check-transitive-membership - check
        a potential member for transitive membership in a group

SYNOPSIS
    gcloud beta identity groups memberships check-transitive-membership
        --group-email=GROUP_EMAIL --member-email=MEMBER_EMAIL
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta identity groups memberships delete

```text
NAME
    gcloud beta identity groups memberships delete - delete a membership from
        an existing group

SYNOPSIS
    gcloud beta identity groups memberships delete --group-email=GROUP_EMAIL
        --member-email=MEMBER_EMAIL [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta identity groups memberships describe

```text
NAME
    gcloud beta identity groups memberships describe - describe a membership in
        a group

SYNOPSIS
    gcloud beta identity groups memberships describe --group-email=GROUP_EMAIL
        --member-email=MEMBER_EMAIL [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta identity groups memberships get-membership-graph

```text
NAME
    gcloud beta identity groups memberships get-membership-graph - get a
        membership graph of just a member or both a member and a group

SYNOPSIS
    gcloud beta identity groups memberships get-membership-graph
        --labels=LABELS --member-email=MEMBER_EMAIL [--group-email=GROUP_EMAIL]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta identity groups memberships list

```text
NAME
    gcloud beta identity groups memberships list - list memberships in an
        existing group

SYNOPSIS
    gcloud beta identity groups memberships list --group-email=GROUP_EMAIL
        [--page-token=PAGE_TOKEN] [--view=VIEW; default="basic"]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta identity groups memberships modify-membership-roles

```text
NAME
    gcloud beta identity groups memberships modify-membership-roles -
        add/remove/modify membership roles of a membership in a group

SYNOPSIS
    gcloud beta identity groups memberships modify-membership-roles
        --group-email=GROUP_EMAIL --member-email=MEMBER_EMAIL
        [--update-roles-params=UPDATE_ROLES_PARAMS
          | --add-roles=ADD_ROLES --remove-roles=[REMOVE_ROLES,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta identity groups memberships search-transitive-groups

```text
NAME
    gcloud beta identity groups memberships search-transitive-groups - search
        transitive groups of a member

SYNOPSIS
    gcloud beta identity groups memberships search-transitive-groups
        --labels=LABELS --member-email=MEMBER_EMAIL [--page-size=PAGE_SIZE]
        [--page-token=PAGE_TOKEN] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta identity groups memberships search-transitive-memberships

```text
NAME
    gcloud beta identity groups memberships search-transitive-memberships -
        search transitive memberships of a group

SYNOPSIS
    gcloud beta identity groups memberships search-transitive-memberships
        --group-email=GROUP_EMAIL [--page-size=PAGE_SIZE]
        [--page-token=PAGE_TOKEN] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha identity groups memberships add

```text
NAME
    gcloud alpha identity groups memberships add - create a new membership in
        an existing group

SYNOPSIS
    gcloud alpha identity groups memberships add --group-email=GROUP_EMAIL
        --member-email=MEMBER_EMAIL [--expiration=EXPIRATION]
        [--organization=ORGANIZATION] [--roles=[ROLES,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha identity groups memberships check-transitive-membership

```text
NAME
    gcloud alpha identity groups memberships check-transitive-membership -
        check a potential member for transitive membership in a group

SYNOPSIS
    gcloud alpha identity groups memberships check-transitive-membership
        --group-email=GROUP_EMAIL --member-email=MEMBER_EMAIL
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha identity groups memberships delete

```text
NAME
    gcloud alpha identity groups memberships delete - delete a membership from
        an existing group

SYNOPSIS
    gcloud alpha identity groups memberships delete --group-email=GROUP_EMAIL
        --member-email=MEMBER_EMAIL [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha identity groups memberships describe

```text
NAME
    gcloud alpha identity groups memberships describe - describe a membership
        in a group

SYNOPSIS
    gcloud alpha identity groups memberships describe --group-email=GROUP_EMAIL
        --member-email=MEMBER_EMAIL [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha identity groups memberships get-membership-graph

```text
NAME
    gcloud alpha identity groups memberships get-membership-graph - get a
        membership graph of just a member or both a member and a group

SYNOPSIS
    gcloud alpha identity groups memberships get-membership-graph
        --labels=LABELS --member-email=MEMBER_EMAIL [--group-email=GROUP_EMAIL]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha identity groups memberships list

```text
NAME
    gcloud alpha identity groups memberships list - list memberships in an
        existing group

SYNOPSIS
    gcloud alpha identity groups memberships list --group-email=GROUP_EMAIL
        [--page-token=PAGE_TOKEN] [--view=VIEW; default="basic"]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha identity groups memberships modify-membership-roles

```text
NAME
    gcloud alpha identity groups memberships modify-membership-roles -
        add/remove/modify membership roles of a membership in a group

SYNOPSIS
    gcloud alpha identity groups memberships modify-membership-roles
        --group-email=GROUP_EMAIL --member-email=MEMBER_EMAIL
        [--update-roles-params=UPDATE_ROLES_PARAMS
          | --add-roles=ADD_ROLES --remove-roles=[REMOVE_ROLES,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha identity groups memberships search-transitive-groups

```text
NAME
    gcloud alpha identity groups memberships search-transitive-groups - search
        transitive groups of a member

SYNOPSIS
    gcloud alpha identity groups memberships search-transitive-groups
        --labels=LABELS --member-email=MEMBER_EMAIL [--page-size=PAGE_SIZE]
        [--page-token=PAGE_TOKEN] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha identity groups memberships search-transitive-memberships

```text
NAME
    gcloud alpha identity groups memberships search-transitive-memberships -
        search transitive memberships of a group

SYNOPSIS
    gcloud alpha identity groups memberships search-transitive-memberships
        --group-email=GROUP_EMAIL [--page-size=PAGE_SIZE]
        [--page-token=PAGE_TOKEN] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud identity groups memberships add` | `--group-email=GROUP_EMAIL` | REQUIRED FLAGS | The email address of the group the new membership is being added to. |
| `gcloud identity groups memberships add` | `--member-email=MEMBER_EMAIL` | REQUIRED FLAGS | The email address of the group or user being added to a group. |
| `gcloud identity groups memberships add` | `--expiration=EXPIRATION` | OPTIONAL FLAGS | Optional time of expiration for the membership. |
| `gcloud identity groups memberships add` | `--roles=[ROLES,...]` | OPTIONAL FLAGS | A comma-separated list of roles for a member within the Group. |
| `gcloud identity groups memberships check-transitive-membership` | `--group-email=GROUP_EMAIL` | REQUIRED FLAGS | The email address of the group to check transitive membership for. |
| `gcloud identity groups memberships check-transitive-membership` | `--member-email=MEMBER_EMAIL` | REQUIRED FLAGS | The email address of the member to check transitive membership for. |
| `gcloud identity groups memberships delete` | `--group-email=GROUP_EMAIL` | REQUIRED FLAGS | The email address of the group the new membership is being removed from. |
| `gcloud identity groups memberships delete` | `--member-email=MEMBER_EMAIL` | REQUIRED FLAGS | The email address of the group or user being removed from the group identified by group-email. |
| `gcloud identity groups memberships describe` | `--group-email=GROUP_EMAIL` | REQUIRED FLAGS | The email address of the group whose membership is being described. |
| `gcloud identity groups memberships describe` | `--member-email=MEMBER_EMAIL` | REQUIRED FLAGS | The email address of the member whose membership is being described. |
| `gcloud identity groups memberships get-membership-graph` | `--labels=LABELS` | REQUIRED FLAGS | The labels of the groups in the membership graph. |
| `gcloud identity groups memberships get-membership-graph` | `--member-email=MEMBER_EMAIL` | REQUIRED FLAGS | The email address of the member to get the membership graph for. |
| `gcloud identity groups memberships get-membership-graph` | `--group-email=GROUP_EMAIL` | OPTIONAL FLAGS | The email address of the group to constrain the membership graph with. |
| `gcloud identity groups memberships list` | `--group-email=GROUP_EMAIL` | REQUIRED FLAGS | The email address of the group to show members for. |
| `gcloud identity groups memberships list` | `--page-token=PAGE_TOKEN` | FLAGS | The next\_page\_token value returned from a previous list request, if any. |
| `gcloud identity groups memberships list` | `--view=VIEW` | FLAGS | There are two possible views, 'basic' and 'full', default is 'basic'. Default: "basic". |
| `gcloud identity groups memberships list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud identity groups memberships list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud identity groups memberships list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud identity groups memberships list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud identity groups memberships modify-membership-roles` | `--group-email=GROUP_EMAIL` | REQUIRED FLAGS | The email address of the group that member-email belongs to. |
| `gcloud identity groups memberships modify-membership-roles` | `--member-email=MEMBER_EMAIL` | REQUIRED FLAGS | The email address of the group or user that is being updated |
| `gcloud identity groups memberships modify-membership-roles` | `--update-roles-params=UPDATE_ROLES_PARAMS` | OPTIONAL FLAGS | Resource representing the parameters to update membership roles. |
| `gcloud identity groups memberships modify-membership-roles` | `--add-roles=ADD_ROLES` | OPTIONAL FLAGS | Membership roles to be added. |
| `gcloud identity groups memberships modify-membership-roles` | `--remove-roles=[REMOVE_ROLES,...]` | OPTIONAL FLAGS | Membership role names to be removed. |
| `gcloud identity groups memberships search-transitive-groups` | `--labels=LABELS` | REQUIRED FLAGS | The labels of the transitive groups. |
| `gcloud identity groups memberships search-transitive-groups` | `--member-email=MEMBER_EMAIL` | REQUIRED FLAGS | The email address of the member to search transitive groups for. |
| `gcloud identity groups memberships search-transitive-groups` | `--page-size=PAGE_SIZE` | OPTIONAL FLAGS | The maximum number of results to return. |
| `gcloud identity groups memberships search-transitive-groups` | `--page-token=PAGE_TOKEN` | OPTIONAL FLAGS | The next\_page\_token value returned from a previous search request, if any. |
| `gcloud identity groups memberships search-transitive-memberships` | `--group-email=GROUP_EMAIL` | REQUIRED FLAGS | The email address of the group to search transitive memberships for. |
| `gcloud identity groups memberships search-transitive-memberships` | `--page-size=PAGE_SIZE` | OPTIONAL FLAGS | The maximum number of results to return. |
| `gcloud identity groups memberships search-transitive-memberships` | `--page-token=PAGE_TOKEN` | OPTIONAL FLAGS | The next\_page\_token value returned from a previous search request, if any. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `add` / `delete` / `modify-membership-roles` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `eng-discuss@foo.com`, `user@foo.com`, `eng@foo.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `eng-discuss@example.com` for `eng-discuss@foo.com`, `user@example.com` for `user@foo.com`, `eng@example.com` for `eng@foo.com`.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/identity/groups/memberships (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
