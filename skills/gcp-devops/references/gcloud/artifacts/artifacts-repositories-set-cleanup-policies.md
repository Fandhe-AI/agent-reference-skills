---
source: https://docs.cloud.google.com/sdk/gcloud/reference/artifacts/repositories/set-cleanup-policies
---

# gcloud artifacts repositories set-cleanup-policies

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud artifacts repositories set-cleanup-policies

Adapted (not in the official docs): in this help text, the `set-cleanup-policies` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`REPOSITORY_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts repositories set-cleanup-policies - set or update cleanup
        policies for an Artifact Registry repository

SYNOPSIS
    gcloud artifacts repositories set-cleanup-policies
        (REPOSITORY : --location=LOCATION) (--dry-run --policy=POLICY)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Set or update cleanup policies for an Artifact Registry repository.

    This command can fail for the following reasons:
      o The given repository does not exist.
      o The active account does not have permission to update repositories.
      o A valid cleanup policy format was not provided.
      o The repository exceeds the maximum number of cleanup policies.

    See
    https://cloud.google.com/artifact-registry/docs/repositories/cleanup-policy
    for details of the cleanup policy file format and contents.

EXAMPLES
    To create a cleanup policy from a file with the name policy.json in the
    repository REPOSITORY_ID, run:

        $ gcloud artifacts repositories set-cleanup-policies REPOSITORY_ID \
            --policy=policy.json \
            --project=PROJECT_ID \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Repository resource - The parent Artifact Registry repository for the list
     of cleanup policies. The arguments in this group can be used to specify
     the attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument repository on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       REPOSITORY
          ID of the repository or fully qualified identifier for the
          repository.

          To set the repository attribute:
          + provide the argument repository on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the repository. Overrides the default artifacts/location
          property value for this command invocation. To configure the default
          location, use the command: gcloud config set artifacts/location.

          To set the location attribute:
          + provide the argument repository on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property artifacts/location.

REQUIRED FLAGS
     At least one of these must be specified:

       --dry-run
          Disable deleting images according to cleanup policies.

       --policy=POLICY
          Path to a local JSON formatted file containing valid cleanup
          policies.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the artifactregistry/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/artifacts/docs/
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud artifacts repositories set-cleanup-policies` | `REPOSITORY` | POSITIONAL ARGUMENTS | ID of the repository or fully qualified identifier for the repository. |
| `gcloud artifacts repositories set-cleanup-policies` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the repository. |
| `gcloud artifacts repositories set-cleanup-policies` | `--dry-run` | REQUIRED FLAGS | Disable deleting images according to cleanup policies. |
| `gcloud artifacts repositories set-cleanup-policies` | `--policy=POLICY` | REQUIRED FLAGS | Path to a local JSON formatted file containing valid cleanup policies. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `set-cleanup-policies` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`REPOSITORY_ID`), also in their descriptions. Examples that omit the `--location` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/artifacts/repositories/set-cleanup-policies (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
