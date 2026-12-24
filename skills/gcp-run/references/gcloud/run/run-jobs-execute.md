---
source: https://docs.cloud.google.com/sdk/gcloud/reference/run/jobs/execute
---

# gcloud run jobs execute

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud run jobs execute

Adapted (not in the official docs): in this help text, the `execute` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud run jobs execute - execute a job

SYNOPSIS
    gcloud run jobs execute [JOB] [--container=CONTAINER]
        [--endpoint-mode=ENDPOINT_MODE] [--region=REGION]
        [--task-timeout=TASK_TIMEOUT] [--tasks=TASKS]
        [--args=[ARG,...] --update-env-vars=[KEY=VALUE,...]] [--async | --wait]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Execute a job.

EXAMPLES
    To execute a job:

        $ gcloud run jobs execute my-job \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Job resource - Job to execute. This represents a Cloud resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument JOB on the command line with a fully specified
        name;
      * specify the job name from an interactive prompt with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     [JOB]
        ID of the Job or fully qualified identifier for the Job.

        To set the jobs attribute:
        * provide the argument JOB on the command line;
        * specify the job name from an interactive prompt.

FLAGS
     --container=CONTAINER
        Specifies a container by name. Flags following --container will apply
        to the specified container.

        Flags that are not container-specific must be specified before
        --container.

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

     --region=REGION
        Region in which the resource can be found. Alternatively, set the
        property [run/region].

     --task-timeout=TASK_TIMEOUT
        The existing maximum time (deadline) a job task attempt can run for. If
        provided, an execution will be created with this value. Otherwise
        existing maximum time of the job is used. In the case of retries, this
        deadline applies to each attempt of a task. If the task attempt does
        not complete within this time, it will be killed. It is specified as a
        duration; for example, "10m5s" is ten minutes, and five seconds. If you
        don't specify a unit, seconds is assumed. For example, "10" is 10
        seconds.

     --tasks=TASKS
        Number of tasks that must run to completion for the execution to be
        considered done. If provided, an execution will be created with this
        value. Otherwise the existing task count of the job is used.

    Container Flags

        If the --container is specified the following arguments may only be specified after a --container flag.

     --args=[ARG,...]
        Comma-separated arguments passed to the command run by the container
        image. If provided, an execution will be created with the input values.
        Otherwise, the existing arguments of the job are used.

     --update-env-vars=[KEY=VALUE,...]
        List of key-value pairs to set as environment variables overrides for
        an execution of a job. If provided, an execution will be created with
        the merge result of the input values and the existing environment
        variables. New value overrides existing value if they have the same
        key. If not provided, existing environment variables are used.

     At most one of these can be specified:

       --async
          Return immediately, without waiting for the operation in progress to
          complete.

       --wait
          Wait until the execution has completed running before exiting. If not
          set, gcloud exits successfully when the execution has started.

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

        $ gcloud alpha run jobs execute

        $ gcloud beta run jobs execute
```

### gcloud beta run jobs execute

```text
NAME
    gcloud beta run jobs execute - execute a job

SYNOPSIS
    gcloud beta run jobs execute [JOB] [--container=CONTAINER]
        [--[no-]delay-execution] [--endpoint-mode=ENDPOINT_MODE]
        [--region=REGION] [--task-timeout=TASK_TIMEOUT] [--tasks=TASKS]
        [--args=[ARG,...] --update-env-vars=[KEY=VALUE,...]]
        [--async | --tail | --wait] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha run jobs execute

```text
NAME
    gcloud alpha run jobs execute - execute a job

SYNOPSIS
    gcloud alpha run jobs execute [JOB] [--container=CONTAINER]
        [--[no-]delay-execution] [--endpoint-mode=ENDPOINT_MODE]
        [--region=REGION] [--task-timeout=TASK_TIMEOUT] [--tasks=TASKS]
        [--args=[ARG,...] --update-env-vars=[KEY=VALUE,...]]
        [--async | --tail | --wait] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud run jobs execute` | `[JOB]` | POSITIONAL ARGUMENTS | ID of the Job or fully qualified identifier for the Job. |
| `gcloud run jobs execute` | `--container=CONTAINER` | FLAGS | Specifies a container by name. |
| `gcloud run jobs execute` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud run jobs execute` | `--region=REGION` | FLAGS | Region in which the resource can be found. |
| `gcloud run jobs execute` | `--task-timeout=TASK_TIMEOUT` | FLAGS | The existing maximum time (deadline) a job task attempt can run for. |
| `gcloud run jobs execute` | `--tasks=TASKS` | FLAGS | Number of tasks that must run to completion for the execution to be considered done. |
| `gcloud run jobs execute` | `--args=[ARG,...]` | FLAGS | Comma-separated arguments passed to the command run by the container image. |
| `gcloud run jobs execute` | `--update-env-vars=[KEY=VALUE,...]` | FLAGS | List of key-value pairs to set as environment variables overrides for an execution of a job. |
| `gcloud run jobs execute` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud run jobs execute` | `--wait` | FLAGS | Wait until the execution has completed running before exiting. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `execute` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/run/jobs/execute (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
