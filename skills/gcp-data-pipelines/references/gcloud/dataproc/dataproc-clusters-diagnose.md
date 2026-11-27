---
source: https://docs.cloud.google.com/sdk/gcloud/reference/dataproc/clusters/diagnose
---

# gcloud dataproc clusters diagnose

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud dataproc clusters diagnose

Adapted (not in the official docs): in this help text, the `diagnose` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLUSTER_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataproc clusters diagnose - run a detailed diagnostic on a cluster

SYNOPSIS
    gcloud dataproc clusters diagnose (CLUSTER : --region=REGION)
        [--end-time=END_TIME] [--job-ids=JOB_IDS] [--start-time=START_TIME]
        [--tarball-access=TARBALL_ACCESS] [--tarball-gcs-dir=TARBALL_GCS_DIR]
        [--yarn-application-ids=YARN_APPLICATION_IDS] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Run a detailed diagnostic on a cluster.

EXAMPLES
    To diagnose a cluster, run:

        $ gcloud dataproc clusters diagnose CLUSTER_ID --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Cluster resource - The name of the cluster to diagnose. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument cluster on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CLUSTER
          ID of the cluster or fully qualified identifier for the cluster.

          To set the cluster attribute:
          + provide the argument cluster on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Dataproc region for the cluster. Each Dataproc region constitutes an
          independent resource namespace constrained to deploying instances
          into Compute Engine zones inside the region. Overrides the default
          dataproc/region property value for this command invocation.

          To set the region attribute:
          + provide the argument cluster on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property dataproc/region.

FLAGS
     --end-time=END_TIME
        Time instant to stop the diagnosis at (in %Y-%m-%dT%H:%M:%S.%fZ
        format).

     --job-ids=JOB_IDS
        A list of jobs on which to perform the diagnosis.

     --start-time=START_TIME
        Time instant to start the diagnosis from (in %Y-%m-%dT%H:%M:%S.%fZ
        format).

     --tarball-access=TARBALL_ACCESS
        Target access privileges for diagnostic tarball. TARBALL_ACCESS must be
        one of: GOOGLE_CLOUD_SUPPORT, GOOGLE_DATAPROC_DIAGNOSE.

     --tarball-gcs-dir=TARBALL_GCS_DIR
        The output Cloud Storage directory for the diagnostic tarball. If not
        specified, a task-specific directory in the cluster's staging bucket
        will be used.

     --yarn-application-ids=YARN_APPLICATION_IDS
        A list of yarn applications on which to perform the diagnosis.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dataproc clusters diagnose

        $ gcloud beta dataproc clusters diagnose
```

### gcloud beta dataproc clusters diagnose

```text
NAME
    gcloud beta dataproc clusters diagnose - run a detailed diagnostic on a
        cluster

SYNOPSIS
    gcloud beta dataproc clusters diagnose (CLUSTER : --region=REGION)
        [--end-time=END_TIME] [--job-ids=JOB_IDS] [--start-time=START_TIME]
        [--tarball-access=TARBALL_ACCESS] [--tarball-gcs-dir=TARBALL_GCS_DIR]
        [--yarn-application-ids=YARN_APPLICATION_IDS] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataproc clusters diagnose

```text
NAME
    gcloud alpha dataproc clusters diagnose - run a detailed diagnostic on a
        cluster

SYNOPSIS
    gcloud alpha dataproc clusters diagnose (CLUSTER : --region=REGION)
        [--end-time=END_TIME] [--job-ids=JOB_IDS] [--start-time=START_TIME]
        [--tarball-access=TARBALL_ACCESS] [--tarball-gcs-dir=TARBALL_GCS_DIR]
        [--yarn-application-ids=YARN_APPLICATION_IDS] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud dataproc clusters diagnose` | `CLUSTER` | POSITIONAL ARGUMENTS | ID of the cluster or fully qualified identifier for the cluster. |
| `gcloud dataproc clusters diagnose` | `--region=REGION` | POSITIONAL ARGUMENTS | Dataproc region for the cluster. |
| `gcloud dataproc clusters diagnose` | `--end-time=END_TIME` | FLAGS | Time instant to stop the diagnosis at (in %Y-%m-%dT%H:%M:%S.%fZ format). |
| `gcloud dataproc clusters diagnose` | `--job-ids=JOB_IDS` | FLAGS | A list of jobs on which to perform the diagnosis. |
| `gcloud dataproc clusters diagnose` | `--start-time=START_TIME` | FLAGS | Time instant to start the diagnosis from (in %Y-%m-%dT%H:%M:%S.%fZ format). |
| `gcloud dataproc clusters diagnose` | `--tarball-access=TARBALL_ACCESS` | FLAGS | Target access privileges for diagnostic tarball. |
| `gcloud dataproc clusters diagnose` | `--tarball-gcs-dir=TARBALL_GCS_DIR` | FLAGS | The output Cloud Storage directory for the diagnostic tarball. |
| `gcloud dataproc clusters diagnose` | `--yarn-application-ids=YARN_APPLICATION_IDS` | FLAGS | A list of yarn applications on which to perform the diagnosis. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `diagnose` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`CLUSTER_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/dataproc/clusters/diagnose (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
