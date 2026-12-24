---
source: https://docs.cloud.google.com/sdk/gcloud/reference/run/worker-pools/update-instance-split
---

# gcloud run worker-pools update-instance-split

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud run worker-pools update-instance-split

Adapted (not in the official docs): in this help text, the `update-instance-split` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud run worker-pools update-instance-split - adjust the instance
        assignments for a Cloud Run worker-pool

SYNOPSIS
    gcloud run worker-pools update-instance-split
        [[WORKER_POOL] --region=REGION] [--async] [--breakglass=JUSTIFICATION]
        [--endpoint-mode=ENDPOINT_MODE]
        [--to-latest | --to-revisions=[REVISION-NAME=PERCENTAGE,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Adjust the instance assignments for a Cloud Run worker-pool.

EXAMPLES
    To assign 10% of instances to revision my-worker-pool-s5sxn and 90% of
    instances to revision my-worker-pool-cp9kw run:

        $ gcloud run worker-pools update-instance-split my-worker-pool \
          --to-revisions=my-worker-pool-s5sxn=10,my-worker-pool-cp9kw=90 \
          --project=PROJECT_ID

    To increase the instances to revision my-worker-pool-s5sxn to 20% and by
    reducing the instances to revision my-worker-pool-cp9kw to 80% run:

        $ gcloud run worker-pools update-instance-split my-worker-pool \
          --to-revisions=my-worker-pool-s5sxn=20 \
          --project=PROJECT_ID

    To rollback to revision my-worker-pool-cp9kw run:

        $ gcloud run worker-pools update-instance-split my-worker-pool \
          --to-revisions=my-worker-pool-cp9kw=100 \
          --project=PROJECT_ID

    To assign 100% of instances to the current or future LATEST revision run:

        $ gcloud run worker-pools update-instance-split my-worker-pool \
          --to-latest \
          --project=PROJECT_ID

    You can also refer to the current or future LATEST revision in
    --to-revisions by the string "LATEST". For example, to set 10% of instances
    to always float to the latest revision:

        $ gcloud run worker-pools update-instance-split my-worker-pool \
          --to-revisions=LATEST=10 \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     WorkerPool resource - WorkerPool to update instance split of. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument WORKER_POOL on the command line with a fully
        specified name;
      * specify the workerpool name from an interactive prompt with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     [WORKER_POOL]
        ID of the WorkerPool or fully qualified identifier for the WorkerPool.

        To set the worker-pool attribute:
        * provide the argument WORKER_POOL on the command line;
        * specify the workerpool name from an interactive prompt.

     --region=REGION
        The Cloud region for the WorkerPool. Overrides the default run/region
        property value for this command invocation.

        To set the region attribute:
        * provide the argument WORKER_POOL on the command line with a fully
          specified name;
        * specify the workerpool name from an interactive prompt with a fully
          specified name;
        * provide the argument --region on the command line;
        * set the property run/region;
        * specify the region from an interactive prompt.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --breakglass=JUSTIFICATION
        Justification to bypass Binary Authorization policy constraints and
        allow the operation. See
        https://cloud.google.com/binary-authorization/docs/using-breakglass for
        more information. Next update or deploy command will automatically
        clear existing breakglass justification.

     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

     At most one of these can be specified:

       --to-latest
          True to assign 100 percent of instances to the 'latest' revision of
          this service. Note that when a new revision is created, it will
          become the 'latest' and instances will be fully assigned to it unless
          configured otherwise using --[no-]promote flag. Defaults to False.
          Synonymous with '--to-revisions=LATEST=100'.

       --to-revisions=[REVISION-NAME=PERCENTAGE,...]
          Comma separated list of instance assignments in the form
          REVISION-NAME=PERCENTAGE. REVISION-NAME must be the name for a
          revision for the worker as returned by 'gcloud run workers revisions
          list --worker=WORKER' . PERCENTAGE must be an integer percentage
          between 0 and 100 inclusive. Ex worker-nw9hs=10,worker-nw9hs=20 Up to
          100 percent of instances may be assigned. If the total of 100 percent
          of instances is assigned, the Worker instance split is updated as
          specified. If under 100 percent of instance split is assigned, the
          Worker instance split is updated as specified for revisions with
          assignments and instance split is scaled up or down proportionally as
          needed for revision that are currently serving workload but that do
          not have new assignments. For example assume revision-1 is serving 40
          percent of workload and revision-2 is serving 60 percent. If
          revision-1 is assigned 45 percent of instances and no assignment is
          made for revision-2, the worker is updated with revsion-1 assigned 45
          percent of instances and revision-2 scaled down to 55 percent. You
          can use "LATEST" as a special revision name to always put the given
          percentage of instance split on the latest ready revision.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    These variants are also available:

        $ gcloud alpha run worker-pools update-instance-split

        $ gcloud beta run worker-pools update-instance-split
```

### gcloud beta run worker-pools update-instance-split

```text
NAME
    gcloud beta run worker-pools update-instance-split - adjust the instance
        assignments for a Cloud Run worker-pool

SYNOPSIS
    gcloud beta run worker-pools update-instance-split
        [[WORKER_POOL] --region=REGION] [--async] [--breakglass=JUSTIFICATION]
        [--endpoint-mode=ENDPOINT_MODE]
        [--to-latest | --to-revisions=[REVISION-NAME=PERCENTAGE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha run worker-pools update-instance-split

```text
NAME
    gcloud alpha run worker-pools update-instance-split - adjust the instance
        assignments for a Cloud Run worker-pool

SYNOPSIS
    gcloud alpha run worker-pools update-instance-split
        [[WORKER_POOL] --region=REGION] [--async] [--breakglass=JUSTIFICATION]
        [--endpoint-mode=ENDPOINT_MODE]
        [--to-latest | --to-revisions=[REVISION-NAME=PERCENTAGE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud run worker-pools update-instance-split` | `[WORKER_POOL]` | POSITIONAL ARGUMENTS | ID of the WorkerPool or fully qualified identifier for the WorkerPool. |
| `gcloud run worker-pools update-instance-split` | `--region=REGION` | POSITIONAL ARGUMENTS | The Cloud region for the WorkerPool. |
| `gcloud run worker-pools update-instance-split` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud run worker-pools update-instance-split` | `--breakglass=JUSTIFICATION` | FLAGS | Justification to bypass Binary Authorization policy constraints and allow the operation. |
| `gcloud run worker-pools update-instance-split` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud run worker-pools update-instance-split` | `--to-latest` | FLAGS | True to assign 100 percent of instances to the 'latest' revision of this service. |
| `gcloud run worker-pools update-instance-split` | `--to-revisions=[REVISION-NAME=PERCENTAGE,...]` | FLAGS | Comma separated list of instance assignments in the form REVISION-NAME=PERCENTAGE. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update-instance-split` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (the help text above differs only where marked Adapted): the `--to-revisions` description says to take revision names from `gcloud run workers revisions list --worker=WORKER`; that command does not exist in gcloud 593.0.0, and worker pool revisions are listed with `gcloud run worker-pools revisions list --worker-pool=WORKER_POOL` (see the `run-worker-pools-revisions.md` page).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/run/worker-pools/update-instance-split (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
