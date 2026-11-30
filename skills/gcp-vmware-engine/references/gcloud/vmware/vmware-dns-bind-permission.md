---
source: https://docs.cloud.google.com/sdk/gcloud/reference/vmware/dns-bind-permission
---

# gcloud vmware dns-bind-permission

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud vmware dns-bind-permission describe

Adapted (not in the official docs): in this help text, the description of the `describe` example names the --project / --location flags that the example passes (Notes); the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware dns-bind-permission describe - get all users and service
        accounts having bind permission

SYNOPSIS
    gcloud vmware dns-bind-permission describe [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Gets all the users and service accounts having bind permission on the
    intranet VPC associated with the consumer project granted by the Grant API.

EXAMPLES
    To get all the users and service accounts having bind permission on the
    intranet VPC associated with the consumer project PROJECT_ID, run:

        $ gcloud vmware dns-bind-permission describe --project=PROJECT_ID

        Or:

        $ gcloud vmware dns-bind-permission describe \
            --project=PROJECT_ID

    In the second example, the project is passed with --project. When a flag is
    omitted, the project is taken from gcloud properties core/project.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud vmware dns-bind-permission grant

Adapted (not in the official docs): in this help text, the `grant` example names the target project with the `PROJECT_ID` placeholder, also in its description; the email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware dns-bind-permission grant - grants a DNS Bind Permission

SYNOPSIS
    gcloud vmware dns-bind-permission grant
        (--service-account=SERVICE_ACCOUNT | --user=USER) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Grants the bind permission to the customer provided user/service account to
    bind their DNS zone with the intranet VPC associated with the project.

EXAMPLES
    To grant the bind permission to the customer provided user user@example.com to
    bind their DNS zone with the intranet VPC associated with project
    PROJECT_ID, run:

        $ gcloud vmware dns-bind-permission grant --user=user@example.com \
            --project=PROJECT_ID

    Or:

        $ gcloud vmware dns-bind-permission grant --user=user@example.com \
            --project=PROJECT_ID

    In the second example, the project is passed with --project. When a flag is
    omitted, the project is taken from gcloud properties core/project.

    To grant the bind permission to the customer provided service account
    service-account@example.com to bind their DNS zone with the
    intranet VPC associated with project PROJECT_ID, run:

        $ gcloud vmware dns-bind-permission grant \
            --service-account=service-account@example.com \
            --project=PROJECT_ID

    Or:

        $ gcloud vmware dns-bind-permission grant \
            --service-account=service-account@example.com \
            --project=PROJECT_ID

    In the second example, the project is passed with --project. When a flag is
    omitted, the project is taken from gcloud properties core/project.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --service-account=SERVICE_ACCOUNT
          The consumer provided service account which needs to be granted
          permission to bind with the intranet VPC corresponding to the
          consumer project. If this field is not provided then the user should
          be provided.

       --user=USER
          The consumer provided user which needs to be granted permission to
          bind with the intranet VPC corresponding to the consumer project. If
          this field is not provided then the service-account should be
          provided.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

### gcloud vmware dns-bind-permission revoke

Adapted (not in the official docs): in this help text, the `revoke` example names the target project with the `PROJECT_ID` placeholder, also in its description; the email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud vmware dns-bind-permission revoke - revokes a DNS Bind Permission

SYNOPSIS
    gcloud vmware dns-bind-permission revoke
        (--service-account=SERVICE_ACCOUNT | --user=USER) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Revokes the bind permission from the customer provided user/service account
    on the intranet VPC associated with the consumer project.

EXAMPLES
    To revoke the bind permission to the customer provided user user@example.com on
    the intranet VPC associated with the consumer project PROJECT_ID, run:

        $ gcloud vmware dns-bind-permission revoke --user=user@example.com \
            --project=PROJECT_ID

    Or:

        $ gcloud vmware dns-bind-permission revoke --user=user@example.com \
            --project=PROJECT_ID

    In the second example, the project is passed with --project. When a flag is
    omitted, the project is taken from gcloud properties core/project.

    To revoke the bind permission to the customer provided service account
    service-account@example.com on the intranet VPC associated with the
    consumer project PROJECT_ID, run:

        $ gcloud vmware dns-bind-permission revoke \
            --service-account=service-account@example.com \
            --project=PROJECT_ID

    Or:

        $ gcloud vmware dns-bind-permission revoke \
            --service-account=service-account@example.com \
            --project=PROJECT_ID

    In the second example, the project is passed with --project. When a flag is
    omitted, the project is taken from gcloud properties core/project.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --service-account=SERVICE_ACCOUNT
          The consumer provided service account whose permission needs to be
          revoked on the intranet VPC corresponding to the consumer project. If
          this field is not provided then the user should be provided.

       --user=USER
          The consumer provided user whose permission needs to be revoked on
          the intranet VPC corresponding to the consumer project. If this field
          is not provided then the service-account should be provided.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud vmware dns-bind-permission grant` | `--service-account=SERVICE_ACCOUNT` | REQUIRED FLAGS | The consumer provided service account which needs to be granted permission to bind with the intranet VPC corresponding to the consumer project. |
| `gcloud vmware dns-bind-permission grant` | `--user=USER` | REQUIRED FLAGS | The consumer provided user which needs to be granted permission to bind with the intranet VPC corresponding to the consumer project. |
| `gcloud vmware dns-bind-permission grant` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud vmware dns-bind-permission revoke` | `--service-account=SERVICE_ACCOUNT` | REQUIRED FLAGS | The consumer provided service account whose permission needs to be revoked on the intranet VPC corresponding to the consumer project. |
| `gcloud vmware dns-bind-permission revoke` | `--user=USER` | REQUIRED FLAGS | The consumer provided user whose permission needs to be revoked on the intranet VPC corresponding to the consumer project. |
| `gcloud vmware dns-bind-permission revoke` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-30); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-30) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `grant` / `revoke` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Adapted from the official docs: in EXAMPLES, a sentence that says the project or location "is taken from gcloud properties" (or that the location "is taken as global") now first says which of --project / --location the example passes, because the example on this page passes those flags; the original sentence follows verbatim after "When a flag is omitted," and describes the behavior when the flag is not given.
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `user@abc.com`, `service-account@gserviceaccount.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `user@example.com` for `user@abc.com`, `service-account@example.com` for `service-account@gserviceaccount.com`.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/vmware/dns-bind-permission (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
