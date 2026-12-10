---
source: https://docs.cloud.google.com/sdk/gcloud/reference/logging/write
---

# gcloud logging write

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud logging write

Adapted (not in the official docs): in this help text, the `write` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud logging write - write a log entry

SYNOPSIS
    gcloud logging write LOG_NAME MESSAGE
        [--monitored-resource-labels=[KEY=VALUE, ...,...]]
        [--monitored-resource-type=MONITORED_RESOURCE_TYPE; default="global"]
        [--payload-type=PAYLOAD_TYPE; default="text"]
        [--severity=SEVERITY; default="DEFAULT"]
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Write a log entry. If the destination log does not exist, it will be
    created. By default, all log entries written with this command are written
    with the "global" resource type.

    gcloud logging write should be used for simple testing purposes. Check
    Cloud Logging agent for a proper way to send log entries:
    https://cloud.google.com/logging/docs/agent/

EXAMPLES
    To create a log entry in a given log, run:

        $ gcloud logging write LOG_NAME "A simple entry" \
            --project=PROJECT_ID

    To create a high severity log entry, run:

        $ gcloud logging write LOG_NAME "Urgent message" --severity=ALERT \
            --project=PROJECT_ID

    To create a structured log, run:

        $ gcloud logging write LOG_NAME '{"key": "value"}' \
            --payload-type=json \
            --project=PROJECT_ID

    To create a log entry with a custom resource type, run:

        $ gcloud logging write LOG_NAME "A simple entry" \
            --monitored-resource-type=gce_instance \
            --monitored-resource-labels=zone=us-centra1-a,instance_id=1234 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     LOG_NAME
        Name of the log where the log entry will be written.

     MESSAGE
        Message to put in the log entry. It can be JSON if you include
        --payload-type=json.

FLAGS
     --monitored-resource-labels=[KEY=VALUE, ...,...]
        Monitored Resource labels to add to the payload

     --monitored-resource-type=MONITORED_RESOURCE_TYPE; default="global"
        Monitored Resource type to add to the payload

     --payload-type=PAYLOAD_TYPE; default="text"
        Type of the log entry payload. PAYLOAD_TYPE must be one of: text, json.

     --severity=SEVERITY; default="DEFAULT"
        Severity level of the log entry. SEVERITY must be one of: DEFAULT,
        DEBUG, INFO, NOTICE, WARNING, ERROR, CRITICAL, ALERT, EMERGENCY.

     At most one of these can be specified:

       --billing-account=BILLING_ACCOUNT_ID
          Billing account of the log entries to write.

       --folder=FOLDER_ID
          Folder of the log entries to write.

       --organization=ORGANIZATION_ID
          Organization of the log entries to write.

       --project=PROJECT_ID
          Project of the log entries to write.

          The Google Cloud project ID to use for this invocation. If omitted,
          then the current project is assumed; the current project can be
          listed using gcloud config list --format='text(core.project)' and can
          be set using gcloud config set project PROJECTID.

          --project and its fallback core/project property play two roles in
          the invocation: they specify both the project of the resource to
          operate on, and the project for API enablement checks, quota, and
          billing. To specify a different project for quota and billing, use
          the --billing-project flag or the billing/quota_project property.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha logging write

        $ gcloud beta logging write
```

### gcloud beta logging write

```text
NAME
    gcloud beta logging write - write a log entry

SYNOPSIS
    gcloud beta logging write LOG_NAME MESSAGE
        [--monitored-resource-labels=[KEY=VALUE, ...,...]]
        [--monitored-resource-type=MONITORED_RESOURCE_TYPE; default="global"]
        [--payload-type=PAYLOAD_TYPE; default="text"]
        [--severity=SEVERITY; default="DEFAULT"]
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha logging write

```text
NAME
    gcloud alpha logging write - write a log entry

SYNOPSIS
    gcloud alpha logging write LOG_NAME MESSAGE
        [--monitored-resource-labels=[KEY=VALUE, ...,...]]
        [--monitored-resource-type=MONITORED_RESOURCE_TYPE; default="global"]
        [--payload-type=PAYLOAD_TYPE; default="text"]
        [--severity=SEVERITY; default="DEFAULT"]
        [--billing-account=BILLING_ACCOUNT_ID | --folder=FOLDER_ID
          | --organization=ORGANIZATION_ID | --project=PROJECT_ID]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud logging write` | `LOG_NAME` | POSITIONAL ARGUMENTS | Name of the log where the log entry will be written. |
| `gcloud logging write` | `MESSAGE` | POSITIONAL ARGUMENTS | Message to put in the log entry. |
| `gcloud logging write` | `--monitored-resource-labels=[KEY=VALUE, ...,...]` | FLAGS | Monitored Resource labels to add to the payload |
| `gcloud logging write` | `--monitored-resource-type=MONITORED_RESOURCE_TYPE` | FLAGS | Monitored Resource type to add to the payload. Default: "global". |
| `gcloud logging write` | `--payload-type=PAYLOAD_TYPE` | FLAGS | Type of the log entry payload. Default: "text". |
| `gcloud logging write` | `--severity=SEVERITY` | FLAGS | Severity level of the log entry. Default: "DEFAULT". |
| `gcloud logging write` | `--billing-account=BILLING_ACCOUNT_ID` | FLAGS | Billing account of the log entries to write. |
| `gcloud logging write` | `--folder=FOLDER_ID` | FLAGS | Folder of the log entries to write. |
| `gcloud logging write` | `--organization=ORGANIZATION_ID` | FLAGS | Organization of the log entries to write. |
| `gcloud logging write` | `--project=PROJECT_ID` | FLAGS | Project of the log entries to write. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `write` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/logging/write (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
