---
source: https://docs.cloud.google.com/sdk/gcloud/reference/identity/groups/create
---

# gcloud identity groups create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud identity groups create

```text
NAME
    gcloud identity groups create - create a new group

SYNOPSIS
    gcloud identity groups create EMAIL
        (--customer=CUSTOMER | --organization=ORGANIZATION)
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--dynamic-user-query=DYNAMIC_USER_QUERY]
        [--with-initial-owner=WITH_INITIAL_OWNER]
        [--group-type=GROUP_TYPE; default="discussion" | --labels=LABELS]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new group.

EXAMPLES
    To quickly create a new Google Groups discussion group with default
    settings:

        $ gcloud identity groups create eng-discuss@example.com \
            --organization="example.com"

    To create a new Google Groups discussion group with a display name and
    descripton:

        $ gcloud identity groups create eng-discuss@example.com \
            --organization="example.com" --display-name="Engineer Discuss" \
            --description="Group for engineering discussions"

    To create a new security group:

        $ gcloud identity groups create security-group@example.com \
            --organization="example.com" --group-type="security" \
            --display-name="Security Group" \
            --description="Description of Security Group"

POSITIONAL ARGUMENTS
     EMAIL
        The email address of the group to be created.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --customer=CUSTOMER
          The customer ID for the customer\'s G Suite account. Example of
          customer: "C01k1e9nw"

       --organization=ORGANIZATION
          The organization the Group being created belongs to. This can be
          specified either as an ID ("123456789") or as the associated domain
          ("example.com").

OPTIONAL FLAGS
     --description=DESCRIPTION
        An extended description to help users determine the purpose of a Group.
        For example, you can include information about who should join the
        Group, the types of messages to send to the Group, links to FAQs about
        the Group, or related Groups. Maximum length is 4,096 characters.

     --display-name=DISPLAY_NAME
        The Group's display name.

     --dynamic-user-query=DYNAMIC_USER_QUERY
        Query that determines the memberships of the dynamic group.

        Example of a query:
        --dynamic-user-query="user.organizations.exists(org,org.title=='SWE')"

     --with-initial-owner=WITH_INITIAL_OWNER
        If specified the user making the request will be added as the initial
        owner of the group being created. WITH_INITIAL_OWNER must be one of:

         empty
            The creator of the group will not be the owner of the group. This
            is the default for dynamic groups.

         with-initial-owner
            The creator of the group will be the owner of the group. This is
            the default for non-dynamic groups.

     At most one of these can be specified:

       --group-type=GROUP_TYPE; default="discussion"
          The type of group to create. Setting group-type will add the
          appropriate labels for the type of group being created. GROUP_TYPE
          must be one of:

           discussion
              Creates a Google Groups discussion group.
           dynamic
              Creates a dynamic group.
           security
              Creates a security group.

       --labels=LABELS
          Labels for group resource. Example of labels "--labels
          cloudidentity.googleapis.com/groups.discussion_forum"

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

        $ gcloud alpha identity groups create

        $ gcloud beta identity groups create
```

### gcloud beta identity groups create

```text
NAME
    gcloud beta identity groups create - create a new group

SYNOPSIS
    gcloud beta identity groups create EMAIL --organization=ORGANIZATION
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--dynamic-user-query=DYNAMIC_USER_QUERY]
        [--with-initial-owner=WITH_INITIAL_OWNER]
        [--group-type=GROUP_TYPE; default="discussion" | --labels=LABELS]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha identity groups create

```text
NAME
    gcloud alpha identity groups create - create a new group

SYNOPSIS
    gcloud alpha identity groups create EMAIL --organization=ORGANIZATION
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--dynamic-user-query=DYNAMIC_USER_QUERY]
        [--with-initial-owner=WITH_INITIAL_OWNER]
        [--group-type=GROUP_TYPE; default="discussion" | --labels=LABELS]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud identity groups create` | `EMAIL` | POSITIONAL ARGUMENTS | The email address of the group to be created. |
| `gcloud identity groups create` | `--customer=CUSTOMER` | REQUIRED FLAGS | The customer ID for the customer\\'s G Suite account. |
| `gcloud identity groups create` | `--organization=ORGANIZATION` | REQUIRED FLAGS | The organization the Group being created belongs to. |
| `gcloud identity groups create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | An extended description to help users determine the purpose of a Group. |
| `gcloud identity groups create` | `--display-name=DISPLAY_NAME` | OPTIONAL FLAGS | The Group's display name. |
| `gcloud identity groups create` | `--dynamic-user-query=DYNAMIC_USER_QUERY` | OPTIONAL FLAGS | Query that determines the memberships of the dynamic group. |
| `gcloud identity groups create` | `--with-initial-owner=WITH_INITIAL_OWNER` | OPTIONAL FLAGS | If specified the user making the request will be added as the initial owner of the group being created. |
| `gcloud identity groups create` | `--group-type=GROUP_TYPE` | OPTIONAL FLAGS | The type of group to create. Default: "discussion". |
| `gcloud identity groups create` | `--labels=LABELS` | OPTIONAL FLAGS | Labels for group resource. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/identity/groups/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
