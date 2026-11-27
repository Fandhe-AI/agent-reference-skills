---
source: https://docs.cloud.google.com/sdk/gcloud/reference/composer/environments/run
---

# gcloud composer environments run

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud composer environments run

Adapted (not in the official docs): in this help text, the examples, and the example in the `[-- CMD_ARGS ...]` description, add `--project=PROJECT_ID` and `--location=LOCATION` (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud composer environments run - run an Airflow sub-command remotely in a
        Cloud Composer environment

SYNOPSIS
    gcloud composer environments run (ENVIRONMENT : --location=LOCATION)
        SUBCOMMAND [SUBCOMMAND_NESTED] [GCLOUD_WIDE_FLAG ...] [-- CMD_ARGS ...]

DESCRIPTION
    Executes an Airflow CLI sub-command remotely in an environment. If the
    sub-command takes flags, separate the environment name from the sub-command
    and its flags with ``--''. This command waits for the sub-command to
    complete; its exit code will match the sub-command's exit code.

    Note: Airflow CLI sub-command syntax differs between Airflow 1 and Airflow
    2. Refer to the Airflow CLI reference documentation for more details.

EXAMPLES
    The following command in environments with Airflow 2:

        gcloud composer environments run myenv dags trigger --project=PROJECT_ID --location=LOCATION -- some_dag --run_id=foo

    is equivalent to running the following command from a shell inside the
    my-environment environment:

        airflow dags trigger --run_id=foo some_dag

    The same command, but for environments with Airflow 1.10.14+:

        gcloud composer environments run myenv trigger_dag --project=PROJECT_ID --location=LOCATION -- some_dag --run_id=foo

    is equivalent to running the following command from a shell inside the
    my-environment environment:

        airflow trigger_dag some_dag --run_id=foo

    The following command (for environments with Airflow 1.10.14+):

        gcloud composer environments run myenv dags list --project=PROJECT_ID --location=LOCATION

    is equivalent to running the following command from a shell inside the
    my-environment environment:

        airflow dags list

POSITIONAL ARGUMENTS
     Environment resource - The environment in which to run an Airflow command.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument environment on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ENVIRONMENT
          ID of the environment or fully qualified identifier for the
          environment.

          To set the environment attribute:
          + provide the argument environment on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Region where Composer environment runs or in which to create the
          environment.

          To set the location attribute:
          + provide the argument environment on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property composer/location.

     SUBCOMMAND
        The Airflow CLI subcommand to run. Available subcommands include
        (listed with Airflow versions that support): backfill [**, 3.4.0),
        clear [**, 2.0.0), config [2.11.0, 3.4.0), connections [**, 3.4.0),
        dag_state [**, 2.0.0), dags [1.10.14, 3.4.0), db [2.3.0, 3.4.0),
        delete_dag [1.10.1, 2.0.0), kerberos [**, 3.4.0), kubernetes [2.1.4,
        3.4.0), list-import-errors [**, 3.0.0), list_dag_runs [1.10.2, 2.0.0),
        list_dags [**, 2.0.0), list_tasks [**, 2.0.0), next_execution [1.10.2,
        2.0.0), pause [**, 2.0.0), pool [**, 2.0.0), pools [1.10.14, 3.4.0),
        render [**, 2.0.0), roles [2.0.0, 3.4.0), run [**, 2.0.0), sync-perm
        [1.10.14, 3.4.0), sync_perm [1.10.2, 2.0.0), task_failed_deps [**,
        2.0.0), task_state [**, 2.0.0), tasks [1.10.14, 3.4.0), test [**,
        2.0.0), trigger_dag [**, 2.0.0), unpause [**, 2.0.0), upgrade_check
        [1.10.15, 2.0.0), users [1.10.14, 3.4.0), variables [**, 3.4.0),
        version [**, 3.4.0) (see
        https://airflow.apache.org/docs/apache-airflow/stable/cli-and-env-variables-ref.html
        for more info).

     [SUBCOMMAND_NESTED]
        Additional subcommand in case it is nested. The following is a list of
        allowed nested subcommands:
        * config: lint
        * db: check, trim
        * all other subcommands: all nested subcommands are allowed

     [-- CMD_ARGS ...]
        Command line arguments to the subcommand.

        The '--' argument must be specified between gcloud specific args on the
        left and CMD_ARGS on the right. Example:

        gcloud composer environments run myenv trigger_dag --project=PROJECT_ID --location=LOCATION -- some_dag
        --run_id=foo

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha composer environments run

        $ gcloud beta composer environments run
```

### gcloud beta composer environments run

```text
NAME
    gcloud beta composer environments run - run an Airflow sub-command remotely
        in a Cloud Composer environment

SYNOPSIS
    gcloud beta composer environments run (ENVIRONMENT : --location=LOCATION)
        SUBCOMMAND [SUBCOMMAND_NESTED] [GCLOUD_WIDE_FLAG ...] [-- CMD_ARGS ...]
```

### gcloud alpha composer environments run

```text
NAME
    gcloud alpha composer environments run - run an Airflow sub-command
        remotely in a Cloud Composer environment

SYNOPSIS
    gcloud alpha composer environments run (ENVIRONMENT : --location=LOCATION)
        SUBCOMMAND [SUBCOMMAND_NESTED] [GCLOUD_WIDE_FLAG ...] [-- CMD_ARGS ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud composer environments run` | `ENVIRONMENT` | POSITIONAL ARGUMENTS | ID of the environment or fully qualified identifier for the environment. |
| `gcloud composer environments run` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Region where Composer environment runs or in which to create the environment. |
| `gcloud composer environments run` | `SUBCOMMAND` | POSITIONAL ARGUMENTS | The Airflow CLI subcommand to run. |
| `gcloud composer environments run` | `[SUBCOMMAND_NESTED]` | POSITIONAL ARGUMENTS | Additional subcommand in case it is nested. |
| `gcloud composer environments run` | `[-- CMD_ARGS ...]` | POSITIONAL ARGUMENTS | Command line arguments to the subcommand. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `run` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Examples that omit the `--location` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Corrected from the official docs: the examples of `gcloud composer environments run` (the three in EXAMPLES and the one in the `[-- CMD_ARGS ...]` description) are lines without `$ `, which name the environment by the short ID `myenv` and pass neither `--location` nor the project; the SYNOPSIS is `(ENVIRONMENT : --location=LOCATION)`, and the help lists for the location attribute only a fully specified name, `--location` or the property `composer/location`. This page adds `--project=PROJECT_ID` and `--location=LOCATION` before `--` (or at the end), as for the other examples that change resources (Adapted).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: alpha, beta, ga.
- Lifecycle (Managed Airflow (Legacy Gen 1) environments and Managed Airflow (Gen 2) 2.0.x environments only, not the whole service): the Managed Service for Apache Airflow documentation says "On September 15, 2026 , all Managed Airflow (Legacy Gen 1) environments will reach their planned end of life, and you won't be able to use them." and "On September 15, 2026 , versions 2.0.x of Managed Airflow (Gen 2) will reach their planned end of life, and you won't be able to use them. Versions 2.1.x and later aren't affected by this change." (https://docs.cloud.google.com/composer/docs/composer-versioning-overview (retrieved 2026-11-28); the page still uses the future tense after that date, and no later statement was found). Managed Airflow (Gen 3) and Managed Airflow (Gen 2) 2.1.x and later are not affected; the successor is Managed Airflow (Gen 3) (formerly Cloud Composer 3), or a later Managed Airflow (Gen 2) version.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/composer/environments/run (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
