---
source: https://docs.cloud.google.com/sdk/gcloud/reference/builds/triggers/run
---

# gcloud builds triggers run

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud builds triggers run

Adapted (not in the official docs): in this help text, the `run` example names the target project with the `PROJECT_ID` placeholder, and adds `--region=REGION`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud builds triggers run - run a build trigger

SYNOPSIS
    gcloud builds triggers run (TRIGGER : --region=REGION)
        [--substitutions=[KEY=VALUE,...]]
        [--branch=BRANCH | --sha=SHA | --tag=TAG] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Run a build trigger.

EXAMPLES
    To run a build trigger, run:

        $ gcloud builds triggers run MY-TRIGGER --branch=master \
            --project=PROJECT_ID \
            --region=REGION

POSITIONAL ARGUMENTS
     Trigger resource - Build Trigger. The arguments in this group can be used
     to specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument TRIGGER on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TRIGGER
          ID of the trigger or fully qualified identifier for the trigger.

          To set the trigger attribute:
          + provide the argument TRIGGER on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The Cloud location for the trigger.

          To set the region attribute:
          + provide the argument TRIGGER on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property builds/region.

FLAGS
     --substitutions=[KEY=VALUE,...]
        Parameters to be substituted in the build specification. For example:

            $ gcloud builds triggers run ... \
                --substitutions _FAVORITE_COLOR=blue,_NUM_CANDIES=10

        This will result in a build where every occurrence of
        ${_FAVORITE_COLOR} in certain fields is replaced by "blue", and
        similarly for ${_NUM_CANDIES} and "10".

        Substitutions can be applied to user-defined variables (starting with
        an underscore) and to the following built-in variables: REPO_NAME,
        BRANCH_NAME, TAG_NAME, REVISION_ID, COMMIT_SHA, SHORT_SHA.

        For more details, see:
        https://cloud.google.com/build/docs/configuring-builds/substitute-variable-values

     At most one of these can be specified:

       --branch=BRANCH
          Branch to run.

       --sha=SHA
          SHA to run.

       --tag=TAG
          Tag to run.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha builds triggers run

        $ gcloud beta builds triggers run
```

### gcloud beta builds triggers run

```text
NAME
    gcloud beta builds triggers run - run a build trigger

SYNOPSIS
    gcloud beta builds triggers run (TRIGGER : --region=REGION)
        [--substitutions=[KEY=VALUE,...]]
        [--branch=BRANCH | --sha=SHA | --tag=TAG] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha builds triggers run

```text
NAME
    gcloud alpha builds triggers run - run a build trigger

SYNOPSIS
    gcloud alpha builds triggers run (TRIGGER : --region=REGION)
        [--substitutions=[KEY=VALUE,...]]
        [--branch=BRANCH | --sha=SHA | --tag=TAG] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud builds triggers run` | `TRIGGER` | POSITIONAL ARGUMENTS | ID of the trigger or fully qualified identifier for the trigger. |
| `gcloud builds triggers run` | `--region=REGION` | POSITIONAL ARGUMENTS | The Cloud location for the trigger. |
| `gcloud builds triggers run` | `--substitutions=[KEY=VALUE,...]` | FLAGS | Parameters to be substituted in the build specification. |
| `gcloud builds triggers run` | `--branch=BRANCH` | FLAGS | Branch to run. |
| `gcloud builds triggers run` | `--sha=SHA` | FLAGS | SHA to run. |
| `gcloud builds triggers run` | `--tag=TAG` | FLAGS | Tag to run. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `run` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Examples that omit the `--region` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--region=REGION`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/builds/triggers/run (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
