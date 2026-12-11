---
source: https://docs.cloud.google.com/sdk/gcloud/reference/design-center/spaces/test-iam-permissions
---

# gcloud design-center spaces test-iam-permissions

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud design-center spaces test-iam-permissions

```text
NAME
    gcloud design-center spaces test-iam-permissions - test IAM permissions for
        a Design Center space

SYNOPSIS
    gcloud design-center spaces test-iam-permissions
        (SPACE : --location=LOCATION) --permissions=[PERMISSION,...]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Tests the IAM permissions that a caller has on a Design Center space.

    Returns an empty set of permissions if the space does not exist.

    Note: This operation is designed to be used for building permission-aware
    UIs and command-line tools, not for authorization checking. This operation
    may "fail open" without warning.

EXAMPLES
    To test if the caller has the designcenter.spaces.get and
    designcenter.spaces.update permissions on the Space my-space in project
    my-project and location us-central1, run:

        $ gcloud design-center spaces test-iam-permissions my-space \
            --location=us-central1 --project=my-project \
            --permissions=designcenter.spaces.get,designcenter.spaces.update

POSITIONAL ARGUMENTS
     Space resource - The Space ID. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument space on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SPACE
          ID of the space or fully qualified identifier for the space.

          To set the space attribute:
          + provide the argument space on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The Cloud location for the space.

          To set the location attribute:
          + provide the argument space on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     --permissions=[PERMISSION,...]
        The set of permissions to check for the resource.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the designcenter/v1alpha API. The full documentation for
    this API can be found at:
    http://cloud.google.com/application-design-center/docs

NOTES
    This variant is also available:

        $ gcloud alpha design-center spaces test-iam-permissions
```

### gcloud alpha design-center spaces test-iam-permissions

```text
NAME
    gcloud alpha design-center spaces test-iam-permissions - test IAM
        permissions for a Design Center space

SYNOPSIS
    gcloud alpha design-center spaces test-iam-permissions
        (SPACE : --location=LOCATION) --permissions=[PERMISSION,...]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud design-center spaces test-iam-permissions` | `SPACE` | POSITIONAL ARGUMENTS | ID of the space or fully qualified identifier for the space. |
| `gcloud design-center spaces test-iam-permissions` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Cloud location for the space. |
| `gcloud design-center spaces test-iam-permissions` | `--permissions=[PERMISSION,...]` | REQUIRED FLAGS | The set of permissions to check for the resource. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/design-center/spaces/test-iam-permissions (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
