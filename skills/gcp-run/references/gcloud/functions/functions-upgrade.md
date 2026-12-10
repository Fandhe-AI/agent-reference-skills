---
source: https://docs.cloud.google.com/sdk/gcloud/reference/functions/upgrade
---

# gcloud functions upgrade

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud functions upgrade

Adapted (not in the official docs): in this help text, the `upgrade` example names the target project with the `PROJECT_ID` placeholder, and adds `--region=REGION`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud functions upgrade - upgrade a 1st gen Cloud Function to the Cloud
        Run function

SYNOPSIS
    gcloud functions upgrade (NAME : --region=REGION)
        [--abort | --redirect-traffic | --rollback-traffic
          | --commit --skip-detach | --max-instances=MAX_INSTANCES
          --runtime=RUNTIME
          --setup-config --trigger-service-account=TRIGGER_SERVICE_ACCOUNT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Upgrade a 1st gen Cloud Function to the Cloud Run function.

EXAMPLES
    To start the upgrade process for a 1st gen function foo and create a Cloud
    Run function copy, run:

        $ gcloud functions upgrade foo --setup-config \
            --project=PROJECT_ID \
            --region=REGION

    Once you are ready to redirect traffic to the Cloud Run function copy, run:

        $ gcloud functions upgrade foo --redirect-traffic \
            --project=PROJECT_ID \
            --region=REGION

    If you find you need to do more local testing you can rollback traffic to
    the 1st gen copy:

        $ gcloud functions upgrade foo --rollback-traffic \
            --project=PROJECT_ID \
            --region=REGION

    Once you're ready to finish upgrading and delete the 1st gen copy, run:

        $ gcloud functions upgrade foo --commit \
            --project=PROJECT_ID \
            --region=REGION

    You can abort the upgrade process at any time by running:

        $ gcloud functions upgrade foo --abort \
            --project=PROJECT_ID \
            --region=REGION

POSITIONAL ARGUMENTS
     Function resource - The Cloud Function name to upgrade. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument NAME on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NAME
          ID of the function or fully qualified identifier for the function.

          To set the function attribute:
          + provide the argument NAME on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The Cloud region for the function. Overrides the default
          functions/region property value for this command invocation.

          To set the region attribute:
          + provide the argument NAME on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property functions/region.

FLAGS
     Upgrade a 1st gen Cloud Function to a Cloud Run Function. You must specify
     one of the following flags:
      * --setup-config and optionally --trigger-service-account,
      * --redirect-traffic,
      * --rollback-traffic,
      * --commit and optionally --skip-detach,
      * --abort.

     At most one of these can be specified:

       --abort
          Undoes all steps of the upgrade process done so far. All traffic will
          point to the original 1st gen function copy and the 2nd gen function
          copy will be deleted.

       --redirect-traffic
          Redirects production traffic to the 2nd gen copy of the function.

       --rollback-traffic
          Rolls back production traffic to the original 1st gen copy of the
          function. The 2nd gen copy will still be available for testing.

       Or at least one of these can be specified:

         --commit
            Finishes the upgrade process and permanently deletes the original
            1st gen copy of the function.

         --skip-detach
            The function will not be detached when committing the upgrade to
            allow continued use of the Cloud Functions v2 API. You can detach
            the function to Cloud Run afterward
            https://docs.cloud.google.com/run/docs/functions/comparison#detach_your_function.
            This flag is only valid when used with the --commit flag.

       Or at least one of these can be specified:

         --max-instances=MAX_INSTANCES
            Sets the maximum number of instances for the function. A function
            execution that would exceed max-instances times out.

         --runtime=RUNTIME
            Runtime in which to run the function.

            Required when deploying a new function; optional when updating an
            existing function.

            For a list of available runtimes, run gcloud functions runtimes
            list.

         --setup-config
            Sets up the function upgrade config by creating a 2nd gen copy of
            the function's code and configuration.

         --trigger-service-account=TRIGGER_SERVICE_ACCOUNT
            The email address of the IAM service account associated with the
            Eventarc trigger for the function. This is used for authenticated
            invocation.

            If not provided, the function will use the project's default
            service account for Compute Engine.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha functions upgrade

        $ gcloud beta functions upgrade
```

### gcloud beta functions upgrade

```text
NAME
    gcloud beta functions upgrade - upgrade a 1st gen Cloud Function to the
        Cloud Run function

SYNOPSIS
    gcloud beta functions upgrade (NAME : --region=REGION)
        [--abort | --redirect-traffic | --rollback-traffic
          | --commit --skip-detach | --max-instances=MAX_INSTANCES
          --runtime=RUNTIME
          --setup-config --trigger-service-account=TRIGGER_SERVICE_ACCOUNT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha functions upgrade

```text
NAME
    gcloud alpha functions upgrade - upgrade a 1st gen Cloud Function to the
        Cloud Run function

SYNOPSIS
    gcloud alpha functions upgrade (NAME : --region=REGION)
        [--abort | --redirect-traffic | --rollback-traffic
          | --commit --skip-detach | --max-instances=MAX_INSTANCES
          --runtime=RUNTIME
          --setup-config --trigger-service-account=TRIGGER_SERVICE_ACCOUNT]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud functions upgrade` | `NAME` | POSITIONAL ARGUMENTS | ID of the function or fully qualified identifier for the function. |
| `gcloud functions upgrade` | `--region=REGION` | POSITIONAL ARGUMENTS | The Cloud region for the function. |
| `gcloud functions upgrade` | `--abort` | FLAGS | Undoes all steps of the upgrade process done so far. |
| `gcloud functions upgrade` | `--redirect-traffic` | FLAGS | Redirects production traffic to the 2nd gen copy of the function. |
| `gcloud functions upgrade` | `--rollback-traffic` | FLAGS | Rolls back production traffic to the original 1st gen copy of the function. |
| `gcloud functions upgrade` | `--commit` | FLAGS | Finishes the upgrade process and permanently deletes the original 1st gen copy of the function. |
| `gcloud functions upgrade` | `--skip-detach` | FLAGS | The function will not be detached when committing the upgrade to allow continued use of the Cloud Functions v2 API. |
| `gcloud functions upgrade` | `--max-instances=MAX_INSTANCES` | FLAGS | Sets the maximum number of instances for the function. |
| `gcloud functions upgrade` | `--runtime=RUNTIME` | FLAGS | Runtime in which to run the function. |
| `gcloud functions upgrade` | `--setup-config` | FLAGS | Sets up the function upgrade config by creating a 2nd gen copy of the function's code and configuration. |
| `gcloud functions upgrade` | `--trigger-service-account=TRIGGER_SERVICE_ACCOUNT` | FLAGS | The email address of the IAM service account associated with the Eventarc trigger for the function. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `upgrade` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Examples that omit the `--region` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--region=REGION`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/functions/upgrade (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
