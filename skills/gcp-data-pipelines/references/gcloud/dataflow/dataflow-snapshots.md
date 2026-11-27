---
source: https://docs.cloud.google.com/sdk/gcloud/reference/dataflow/snapshots
---

# gcloud dataflow snapshots

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud dataflow snapshots create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataflow snapshots create - creates a snapshot for a Cloud Dataflow
        job

SYNOPSIS
    gcloud dataflow snapshots create --job-id=JOB_ID --region=REGION_ID
        [--snapshot-sources=SNAPSHOT_SOURCES]
        [--snapshot-ttl=DURATION; default="7d"] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Creates a snapshot for a Cloud Dataflow job.

EXAMPLES
    To create a Cloud Dataflow snapshot with sources for a running job, run:

        $ gcloud dataflow snapshots create --job-id=JOB_ID \
            --region=JOB_REGION --snapshot-sources=true --snapshot-ttl=7d \
            --project=PROJECT_ID

REQUIRED FLAGS
     --job-id=JOB_ID
        The job ID to snapshot.

     --region=REGION_ID
        The region ID of the snapshot and job's regional endpoint.

OPTIONAL FLAGS
     --snapshot-sources=SNAPSHOT_SOURCES
        If true, snapshots will also be created for the Cloud Pub/Sub sources
        of the Cloud Dataflow job.

     --snapshot-ttl=DURATION; default="7d"
        Time to live for the snapshot.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dataflow snapshots create

        $ gcloud beta dataflow snapshots create
```

### gcloud dataflow snapshots delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataflow snapshots delete - delete a Cloud Dataflow snapshot

SYNOPSIS
    gcloud dataflow snapshots delete SNAPSHOT_ID --region=REGION_ID
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Cloud Dataflow snapshot.

EXAMPLES
    To delete an existing Cloud Dataflow snapshot, run:

        $ gcloud dataflow snapshots delete SNAPSHOT_ID \
            --region=SNAPSHOT_REGION \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     SNAPSHOT_ID
        ID of the Cloud Dataflow snapshot.

REQUIRED FLAGS
     --region=REGION_ID
        Region ID of the snapshot regional endpoint.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dataflow snapshots delete

        $ gcloud beta dataflow snapshots delete
```

### gcloud dataflow snapshots describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataflow snapshots describe - describe a Cloud Dataflow snapshot

SYNOPSIS
    gcloud dataflow snapshots describe SNAPSHOT_ID --region=REGION_ID
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Cloud Dataflow snapshot.

EXAMPLES
    To see details about a Cloud Dataflow snapshot, run:

        $ gcloud dataflow snapshots describe SNAPSHOT_ID \
            --region=SNAPSHOT_REGION \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     SNAPSHOT_ID
        ID of the Cloud Dataflow snapshot.

REQUIRED FLAGS
     --region=REGION_ID
        Region ID of the snapshot regional endpoint.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dataflow snapshots describe

        $ gcloud beta dataflow snapshots describe
```

### gcloud dataflow snapshots list

```text
NAME
    gcloud dataflow snapshots list - list all Cloud Dataflow snapshots in a
        project in the specified region, optionally filtered by job ID

SYNOPSIS
    gcloud dataflow snapshots list --region=REGION_ID [--job-id=JOB_ID]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all Cloud Dataflow snapshots in a project in the specified region,
    optionally filtered by job ID.

EXAMPLES
    To list all Cloud Dataflow snapshots in the us-central1 region, run:

        $ gcloud dataflow snapshots list --region=us-central1

    To list all Cloud Dataflow snapshots for a job, run:

        $ gcloud dataflow snapshots list --job-id=JOB_ID --region=JOB_REGION

REQUIRED FLAGS
     --region=REGION_ID
        The region ID of the snapshot and job's regional endpoint.

OPTIONAL FLAGS
     --job-id=JOB_ID
        The job ID to use to filter the snapshots list.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dataflow snapshots list

        $ gcloud beta dataflow snapshots list
```

### gcloud beta dataflow snapshots create

```text
NAME
    gcloud beta dataflow snapshots create - creates a snapshot for a Cloud
        Dataflow job

SYNOPSIS
    gcloud beta dataflow snapshots create --job-id=JOB_ID --region=REGION_ID
        [--snapshot-sources=SNAPSHOT_SOURCES]
        [--snapshot-ttl=DURATION; default="7d"] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dataflow snapshots delete

```text
NAME
    gcloud beta dataflow snapshots delete - delete a Cloud Dataflow snapshot

SYNOPSIS
    gcloud beta dataflow snapshots delete SNAPSHOT_ID --region=REGION_ID
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dataflow snapshots describe

```text
NAME
    gcloud beta dataflow snapshots describe - describe a Cloud Dataflow
        snapshot

SYNOPSIS
    gcloud beta dataflow snapshots describe SNAPSHOT_ID --region=REGION_ID
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dataflow snapshots list

```text
NAME
    gcloud beta dataflow snapshots list - list all Cloud Dataflow snapshots in
        a project in the specified region, optionally filtered by job ID

SYNOPSIS
    gcloud beta dataflow snapshots list --region=REGION_ID [--job-id=JOB_ID]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataflow snapshots create

```text
NAME
    gcloud alpha dataflow snapshots create - creates a snapshot for a Cloud
        Dataflow job

SYNOPSIS
    gcloud alpha dataflow snapshots create --job-id=JOB_ID --region=REGION_ID
        [--snapshot-sources=SNAPSHOT_SOURCES]
        [--snapshot-ttl=DURATION; default="7d"] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataflow snapshots delete

```text
NAME
    gcloud alpha dataflow snapshots delete - delete a Cloud Dataflow snapshot

SYNOPSIS
    gcloud alpha dataflow snapshots delete SNAPSHOT_ID --region=REGION_ID
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataflow snapshots describe

```text
NAME
    gcloud alpha dataflow snapshots describe - describe a Cloud Dataflow
        snapshot

SYNOPSIS
    gcloud alpha dataflow snapshots describe SNAPSHOT_ID --region=REGION_ID
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataflow snapshots list

```text
NAME
    gcloud alpha dataflow snapshots list - list all Cloud Dataflow snapshots in
        a project in the specified region, optionally filtered by job ID

SYNOPSIS
    gcloud alpha dataflow snapshots list --region=REGION_ID [--job-id=JOB_ID]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud dataflow snapshots create` | `--job-id=JOB_ID` | REQUIRED FLAGS | The job ID to snapshot. |
| `gcloud dataflow snapshots create` | `--region=REGION_ID` | REQUIRED FLAGS | The region ID of the snapshot and job's regional endpoint. |
| `gcloud dataflow snapshots create` | `--snapshot-sources=SNAPSHOT_SOURCES` | OPTIONAL FLAGS | If true, snapshots will also be created for the Cloud Pub/Sub sources of the Cloud Dataflow job. |
| `gcloud dataflow snapshots create` | `--snapshot-ttl=DURATION` | OPTIONAL FLAGS | Time to live for the snapshot. Default: "7d". |
| `gcloud dataflow snapshots delete` | `SNAPSHOT_ID` | POSITIONAL ARGUMENTS | ID of the Cloud Dataflow snapshot. |
| `gcloud dataflow snapshots delete` | `--region=REGION_ID` | REQUIRED FLAGS | Region ID of the snapshot regional endpoint. |
| `gcloud dataflow snapshots describe` | `SNAPSHOT_ID` | POSITIONAL ARGUMENTS | ID of the Cloud Dataflow snapshot. |
| `gcloud dataflow snapshots describe` | `--region=REGION_ID` | REQUIRED FLAGS | Region ID of the snapshot regional endpoint. |
| `gcloud dataflow snapshots list` | `--region=REGION_ID` | REQUIRED FLAGS | The region ID of the snapshot and job's regional endpoint. |
| `gcloud dataflow snapshots list` | `--job-id=JOB_ID` | OPTIONAL FLAGS | The job ID to use to filter the snapshots list. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/dataflow/snapshots (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
