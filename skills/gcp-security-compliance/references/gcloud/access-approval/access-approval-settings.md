---
source: https://docs.cloud.google.com/sdk/gcloud/reference/access-approval/settings
---

# gcloud access-approval settings

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud access-approval settings delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud access-approval settings delete - delete Access Approval settings

SYNOPSIS
    gcloud access-approval settings delete
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete the Access Approval settings associated with a project, a folder, or
    organization.

EXAMPLES
    To delete the settings for the current project use

        $ gcloud access-approval settings delete \
            --project=PROJECT_ID

    To delete the settings for folder f1 use

        $ gcloud access-approval settings delete --folder=f1

FLAGS
     At most one of these can be specified:

       --folder=FOLDER
          Folder number. Only one of --project, --folder, or --organization can
          be provided. If none are provided then it uses config property
          [core/project].

       --organization=ORGANIZATION
          Organization number. Either --project, --folder, or --organization
          must be provided. If none are provided then it uses config property
          [core/project].

       --project=PROJECT
          Project number or id. Only one of --project, --folder, or
          --organization can be provided. If none are provided then it uses
          config property [core/project].

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha access-approval settings delete

        $ gcloud beta access-approval settings delete
```

### gcloud access-approval settings get

Adapted (not in the official docs): in this help text, the `get` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud access-approval settings get - get Access Approval settings

SYNOPSIS
    gcloud access-approval settings get
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get the Access Approval settings associated with a project, a folder, or
    organization.

EXAMPLES
    To get the settings for the current project use

        $ gcloud access-approval settings get \
            --project=PROJECT_ID

    To get the settings for folder f1 use

        $ gcloud access-approval settings get --folder=f1

FLAGS
     At most one of these can be specified:

       --folder=FOLDER
          Folder number. Only one of --project, --folder, or --organization can
          be provided. If none are provided then it uses config property
          [core/project].

       --organization=ORGANIZATION
          Organization number. Either --project, --folder, or --organization
          must be provided. If none are provided then it uses config property
          [core/project].

       --project=PROJECT
          Project number or id. Only one of --project, --folder, or
          --organization can be provided. If none are provided then it uses
          config property [core/project].

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha access-approval settings get

        $ gcloud beta access-approval settings get
```

### gcloud access-approval settings update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud access-approval settings update - update Access Approval settings

SYNOPSIS
    gcloud access-approval settings update
        [--active_key_version=ACTIVE_KEY_VERSION]
        [--approval_policy=APPROVAL_POLICY]
        [--enrolled_services=ENROLLED_SERVICES]
        [--notification_emails=NOTIFICATION_EMAILS]
        [--notification_pubsub_topic=NOTIFICATION_PUBSUB_TOPIC]
        [--prefer_no_broad_approval_requests=PREFER_NO_BROAD_APPROVAL_REQUESTS]
        [--preferred_request_expiration_days=PREFERRED_REQUEST_EXPIRATION_DAYS]
        [--request_scope_max_width_preference=REQUEST_SCOPE_MAX_WIDTH_PREFERENCE]
        [--require_customer_visible_justification=REQUIRE_CUSTOMER_VISIBLE_JUSTIFICATION]
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update the Access Approval settings associated with a project, a folder, or
    organization. Partial updates are supported (for example, you can update
    the notification emails without modifying the enrolled services).

EXAMPLES
    Update notification emails associated with project PROJECT_ID, run:

        $ gcloud access-approval settings update --project=PROJECT_ID \
          --notification_emails='foo@example.com, bar@example.com'

    Enable Access Approval enforcement for folder f1:

        $ gcloud access-approval settings update --folder=f1 \
          --enrolled_services=all

    Enable Access Approval enforcement for organization org1 for only Cloud
    Storage and Compute products and set the notification emails at the same
    time:

        $ gcloud access-approval settings update --organization=org1 \
          --enrolled_services='storage.googleapis.com,compute.googleapis.com' --notification_emails='security_team@example.com'

    Update active key version for project PROJECT_ID:

        $ gcloud access-approval settings update --project=PROJECT_ID \
          --active_key_version='projects/PROJECT_ID/locations/global/keyRings/signing-keys/cryptoKeys/signing-key/cryptoKeyVersions/1'

    Update preferred request expiration days for project PROJECT_ID:

        $ gcloud access-approval settings update --project=PROJECT_ID \
          --preferred_request_expiration_days=5

    Enable prefer no broad approval requests for project PROJECT_ID:

        $ gcloud access-approval settings update --project=PROJECT_ID \
          --prefer_no_broad_approval_requests=true

    Update notification pubsub topic for project PROJECT_ID:

        $ gcloud access-approval settings update --project=PROJECT_ID \
          --notification_pubsub_topic='exampleTopic'

    Update request scope max width preference for project PROJECT_ID:

        $ gcloud access-approval settings update --project=PROJECT_ID \
          --request_scope_max_width_preference=PROJECT

    Update approval policy for project PROJECT_ID:

        $ gcloud access-approval settings update --project=PROJECT_ID \
          --approval_policy=transparency

FLAGS
     --active_key_version=ACTIVE_KEY_VERSION
        The asymmetric crypto key version to use for signing approval requests.
        Use '' to remove the custom signing key.

     --approval_policy=APPROVAL_POLICY
        The preference to configure the approval policy for access requests.
        APPROVAL_POLICY must be one of: transparency, streamlined-support,
        access-approval, inherit-policy-from-parent.

     --enrolled_services=ENROLLED_SERVICES
        Comma-separated list of services to enroll for Access Approval or 'all'
        for all supported services. Note for project and folder enrollments,
        only 'all' is supported. Use '' to clear all enrolled services.

     --notification_emails=NOTIFICATION_EMAILS
        Comma-separated list of email addresses to which notifications relating
        to approval requests should be sent or '' to clear all saved
        notification emails.

     --notification_pubsub_topic=NOTIFICATION_PUBSUB_TOPIC
        The pubsub topic to publish notifications to when approval requests are
        made.

     --prefer_no_broad_approval_requests=PREFER_NO_BROAD_APPROVAL_REQUESTS
        If set to true it will communicate the preference to Google personnel
        to request access with as targeted a resource scope as possible.

     --preferred_request_expiration_days=PREFERRED_REQUEST_EXPIRATION_DAYS
        The default expiration time for approval requests. This value must be
        between 1 and 30. Note that this can be overridden at time of Approval
        Request creation and modified by the customer at approval time.

     --request_scope_max_width_preference=REQUEST_SCOPE_MAX_WIDTH_PREFERENCE
        The preference for the broadest scope of access for access requests
        without a specific method. REQUEST_SCOPE_MAX_WIDTH_PREFERENCE must be
        one of: ORGANIZATION, FOLDER, PROJECT.

     --require_customer_visible_justification=REQUIRE_CUSTOMER_VISIBLE_JUSTIFICATION
        The preference to configure if a customer visible justification (i.e.
        Vector Case) is required for a Googler to create an Access Ticket to
        send to the customer when attempting to access customer resources.

     At most one of these can be specified:

       --folder=FOLDER
          Folder number. Only one of --project, --folder, or --organization can
          be provided. If none are provided then it uses config property
          [core/project].

       --organization=ORGANIZATION
          Organization number. Either --project, --folder, or --organization
          must be provided. If none are provided then it uses config property
          [core/project].

       --project=PROJECT
          Project number or id. Only one of --project, --folder, or
          --organization can be provided. If none are provided then it uses
          config property [core/project].

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha access-approval settings update

        $ gcloud beta access-approval settings update
```

### gcloud beta access-approval settings delete

```text
NAME
    gcloud beta access-approval settings delete - delete Access Approval
        settings

SYNOPSIS
    gcloud beta access-approval settings delete
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta access-approval settings get

```text
NAME
    gcloud beta access-approval settings get - get Access Approval settings

SYNOPSIS
    gcloud beta access-approval settings get
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta access-approval settings update

```text
NAME
    gcloud beta access-approval settings update - update Access Approval
        settings

SYNOPSIS
    gcloud beta access-approval settings update
        [--active_key_version=ACTIVE_KEY_VERSION]
        [--approval_policy=APPROVAL_POLICY]
        [--enrolled_services=ENROLLED_SERVICES]
        [--notification_emails=NOTIFICATION_EMAILS]
        [--notification_pubsub_topic=NOTIFICATION_PUBSUB_TOPIC]
        [--prefer_no_broad_approval_requests=PREFER_NO_BROAD_APPROVAL_REQUESTS]
        [--preferred_request_expiration_days=PREFERRED_REQUEST_EXPIRATION_DAYS]
        [--request_scope_max_width_preference=REQUEST_SCOPE_MAX_WIDTH_PREFERENCE]
        [--require_customer_visible_justification=REQUIRE_CUSTOMER_VISIBLE_JUSTIFICATION]
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha access-approval settings delete

```text
NAME
    gcloud alpha access-approval settings delete - delete Access Approval
        settings

SYNOPSIS
    gcloud alpha access-approval settings delete
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha access-approval settings get

```text
NAME
    gcloud alpha access-approval settings get - get Access Approval settings

SYNOPSIS
    gcloud alpha access-approval settings get
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha access-approval settings update

```text
NAME
    gcloud alpha access-approval settings update - update Access Approval
        settings

SYNOPSIS
    gcloud alpha access-approval settings update
        [--active_key_version=ACTIVE_KEY_VERSION]
        [--approval_policy=APPROVAL_POLICY]
        [--enrolled_services=ENROLLED_SERVICES]
        [--notification_emails=NOTIFICATION_EMAILS]
        [--notification_pubsub_topic=NOTIFICATION_PUBSUB_TOPIC]
        [--prefer_no_broad_approval_requests=PREFER_NO_BROAD_APPROVAL_REQUESTS]
        [--preferred_request_expiration_days=PREFERRED_REQUEST_EXPIRATION_DAYS]
        [--request_scope_max_width_preference=REQUEST_SCOPE_MAX_WIDTH_PREFERENCE]
        [--require_customer_visible_justification=REQUIRE_CUSTOMER_VISIBLE_JUSTIFICATION]
        [--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud access-approval settings delete` | `--folder=FOLDER` | FLAGS | Folder number. |
| `gcloud access-approval settings delete` | `--organization=ORGANIZATION` | FLAGS | Organization number. |
| `gcloud access-approval settings delete` | `--project=PROJECT` | FLAGS | Project number or id. |
| `gcloud access-approval settings get` | `--folder=FOLDER` | FLAGS | Folder number. |
| `gcloud access-approval settings get` | `--organization=ORGANIZATION` | FLAGS | Organization number. |
| `gcloud access-approval settings get` | `--project=PROJECT` | FLAGS | Project number or id. |
| `gcloud access-approval settings update` | `--active_key_version=ACTIVE_KEY_VERSION` | FLAGS | The asymmetric crypto key version to use for signing approval requests. |
| `gcloud access-approval settings update` | `--approval_policy=APPROVAL_POLICY` | FLAGS | The preference to configure the approval policy for access requests. |
| `gcloud access-approval settings update` | `--enrolled_services=ENROLLED_SERVICES` | FLAGS | Comma-separated list of services to enroll for Access Approval or 'all' for all supported services. |
| `gcloud access-approval settings update` | `--notification_emails=NOTIFICATION_EMAILS` | FLAGS | Comma-separated list of email addresses to which notifications relating to approval requests should be sent or '' to clear all saved notification emails. |
| `gcloud access-approval settings update` | `--notification_pubsub_topic=NOTIFICATION_PUBSUB_TOPIC` | FLAGS | The pubsub topic to publish notifications to when approval requests are made. |
| `gcloud access-approval settings update` | `--prefer_no_broad_approval_requests=PREFER_NO_BROAD_APPROVAL_REQUESTS` | FLAGS | If set to true it will communicate the preference to Google personnel to request access with as targeted a resource scope as possible. |
| `gcloud access-approval settings update` | `--preferred_request_expiration_days=PREFERRED_REQUEST_EXPIRATION_DAYS` | FLAGS | The default expiration time for approval requests. |
| `gcloud access-approval settings update` | `--request_scope_max_width_preference=REQUEST_SCOPE_MAX_WIDTH_PREFERENCE` | FLAGS | The preference for the broadest scope of access for access requests without a specific method. |
| `gcloud access-approval settings update` | `--require_customer_visible_justification=REQUIRE_CUSTOMER_VISIBLE_JUSTIFICATION` | FLAGS | The preference to configure if a customer visible justification (i.e. Vector Case) is required for a Googler to create an Access Ticket to send to the customer when attempting to access customer resources. |
| `gcloud access-approval settings update` | `--folder=FOLDER` | FLAGS | Folder number. |
| `gcloud access-approval settings update` | `--organization=ORGANIZATION` | FLAGS | Organization number. |
| `gcloud access-approval settings update` | `--project=PROJECT` | FLAGS | Project number or id. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` / `get` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. The folder and organization examples do not add `--project`, because `--project`, `--folder` and `--organization` are mutually exclusive.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Example error: the `--folder=f1` and `--organization=org1` examples of `delete`, `get` and `update` pass values that gcloud 593.0.0 rejects ("Invalid value for [folder]: f1", "Invalid value for [organization]: org1"); the FLAGS describe `--folder` as "Folder number." and `--organization` as "Organization number.", so pass the numbers.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/access-approval/settings (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
