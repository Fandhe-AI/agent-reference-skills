---
source: https://docs.cloud.google.com/sdk/gcloud/reference/artifacts/repositories/update
---

# gcloud artifacts repositories update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud artifacts repositories update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`REPOSITORY_ID --location=LOCATION --project=PROJECT_ID`); the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`REPOSITORY_ID`), and adds `--location=LOCATION`, which the SYNOPSIS requires, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud artifacts repositories update - update an Artifact Registry
        repository

SYNOPSIS
    gcloud artifacts repositories update (REPOSITORY : --location=LOCATION)
        [--description=DESCRIPTION] [--disable-remote-validation]
        [--immutable-tags]
        [--remote-password-secret-version=REMOTE_PASSWORD_SECRET_VERSION]
        [--remote-username=REMOTE_USERNAME] [--severity=SEVERITY]
        [--update-labels=[KEY=VALUE,...]] [--upstream-policy-file=FILE]
        [--allow-vulnerability-scanning | --disable-vulnerability-scanning]
        [--clear-labels | --remove-labels=[KEY,...]]
        [--clear-platform-logs | --disable-platform-logs
          | --enable-platform-logs] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update the description or labels for an Artifact Registry repository.

    This command can fail for the following reasons:
      o A repository with this name does not exist.
      o The active account does not have permission to update repositories.

EXAMPLES
    To update a repository with the name REPOSITORY_ID under the current project,
    run:

        $ gcloud artifacts repositories update REPOSITORY_ID \
            --description="New description" \
            --project=PROJECT_ID \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Repository resource - The Artifact Registry repository to update. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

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

FLAGS
     --description=DESCRIPTION
        Description for the repository.

     --disable-remote-validation
        Do not make an HTTP request to validate the remote upstream. Not
        recommended when setting a custom remote upstream unless you are
        absolutely sure your upstream URI and any auth is valid.

     --immutable-tags
        (Docker only) Prevent changes to tagged images in the repository. Tags
        cannot be deleted or moved to a different image digest, and tagged
        images cannot be deleted.

     --remote-password-secret-version=REMOTE_PASSWORD_SECRET_VERSION
        Secret Manager secret version that contains password for the remote
        repository upstream.

     --remote-username=REMOTE_USERNAME
        Remote Repository upstream registry username.

     --severity=SEVERITY
        The minimum severity level of logs to generate. This flag is only
        applicable when using --enable-platform-logs. SEVERITY must be one of:

         error
            Log events with severity ERROR or higher.
         info
            Log events with severity INFO or higher.

     --update-labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to update. If a label exists, its value
        is modified. Otherwise, a new label is created.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --upstream-policy-file=FILE
        (Virtual Repositories only) is the upstreams for the Virtual
        Repository. Example of the file contents: [ { "id": "test1",
        "repository": "projects/p1/locations/us-central1/repositories/repo1",
        "priority": 1 }, { "id": "test2", "repository":
        "projects/p2/locations/us-west2/repositories/repo2", "priority": 2 } ]

     At most one of these can be specified:

       --allow-vulnerability-scanning
          Allow vulnerability scanning on the repository.

       --disable-vulnerability-scanning
          Disable vulnerability scanning on the repository.

     At most one of these can be specified:

       --clear-labels
          Remove all labels. If --update-labels is also specified then
          --clear-labels is applied first.

          For example, to remove all labels:

              $ gcloud artifacts repositories update REPOSITORY_ID --location=LOCATION --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud artifacts repositories update REPOSITORY_ID --location=LOCATION --project=PROJECT_ID --clear-labels \
                --update-labels foo=bar,baz=qux

       --remove-labels=[KEY,...]
          List of label keys to remove. If a label does not exist it is
          silently ignored. If --update-labels is also specified then
          --update-labels is applied first.

     At most one of these can be specified:

       --clear-platform-logs
          Clear platform logging settings for the repository to fall back to
          project settings.

       --disable-platform-logs
          Disable platform logging for the repository.

       --enable-platform-logs
          Enable platform logging for the repository.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the artifactregistry/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/artifacts/docs/

NOTES
    These variants are also available:

        $ gcloud alpha artifacts repositories update

        $ gcloud beta artifacts repositories update
```

### gcloud beta artifacts repositories update

```text
NAME
    gcloud beta artifacts repositories update - update an Artifact Registry
        repository

SYNOPSIS
    gcloud beta artifacts repositories update
        (REPOSITORY : --location=LOCATION) [--description=DESCRIPTION]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha artifacts repositories update

```text
NAME
    gcloud alpha artifacts repositories update - update an Artifact Registry
        repository

SYNOPSIS
    gcloud alpha artifacts repositories update
        (REPOSITORY : --location=LOCATION) [--description=DESCRIPTION]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud artifacts repositories update` | `REPOSITORY` | POSITIONAL ARGUMENTS | ID of the repository or fully qualified identifier for the repository. |
| `gcloud artifacts repositories update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the repository. |
| `gcloud artifacts repositories update` | `--description=DESCRIPTION` | FLAGS | Description for the repository. |
| `gcloud artifacts repositories update` | `--disable-remote-validation` | FLAGS | Do not make an HTTP request to validate the remote upstream. |
| `gcloud artifacts repositories update` | `--immutable-tags` | FLAGS | (Docker only) Prevent changes to tagged images in the repository. |
| `gcloud artifacts repositories update` | `--remote-password-secret-version=REMOTE_PASSWORD_SECRET_VERSION` | FLAGS | Secret Manager secret version that contains password for the remote repository upstream. |
| `gcloud artifacts repositories update` | `--remote-username=REMOTE_USERNAME` | FLAGS | Remote Repository upstream registry username. |
| `gcloud artifacts repositories update` | `--severity=SEVERITY` | FLAGS | The minimum severity level of logs to generate. |
| `gcloud artifacts repositories update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud artifacts repositories update` | `--upstream-policy-file=FILE` | FLAGS | (Virtual Repositories only) is the upstreams for the Virtual Repository. |
| `gcloud artifacts repositories update` | `--allow-vulnerability-scanning` | FLAGS | Allow vulnerability scanning on the repository. |
| `gcloud artifacts repositories update` | `--disable-vulnerability-scanning` | FLAGS | Disable vulnerability scanning on the repository. |
| `gcloud artifacts repositories update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud artifacts repositories update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |
| `gcloud artifacts repositories update` | `--clear-platform-logs` | FLAGS | Clear platform logging settings for the repository to fall back to project settings. |
| `gcloud artifacts repositories update` | `--disable-platform-logs` | FLAGS | Disable platform logging for the repository. |
| `gcloud artifacts repositories update` | `--enable-platform-logs` | FLAGS | Enable platform logging for the repository. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`REPOSITORY_ID`), also in their descriptions. Examples that omit the `--location` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud artifacts repositories update` (added: `REPOSITORY_ID --location=LOCATION --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/artifacts/repositories/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
