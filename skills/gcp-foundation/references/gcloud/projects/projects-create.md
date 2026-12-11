---
source: https://docs.cloud.google.com/sdk/gcloud/reference/projects/create
---

# gcloud projects create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud projects create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`FOLDER_ID`, `ORGANIZATION_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud projects create - create a new project

SYNOPSIS
    gcloud projects create [PROJECT_ID] [--no-enable-cloud-apis]
        [--folder=FOLDER_ID] [--labels=[KEY=VALUE,...]] [--name=NAME]
        [--organization=ORGANIZATION_ID] [--set-as-default]
        [--tags=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Creates a new project with the given project ID. By default, projects are
    not created under a parent resource. To do so, use either the
    --organization or --folder flag.

EXAMPLES
    The following command creates a project with ID example-foo-bar-1, name
    Happy project and label type=happy:

        $ gcloud projects create example-foo-bar-1 --name="Happy project" \
            --labels=type=happy \
            --project=PROJECT_ID

    By default, projects are not created under a parent resource. The following
    command creates a project with ID example-2 with parent folders/12345:

        $ gcloud projects create example-2 --folder=FOLDER_ID

    The following command creates a project with ID example-3 with parent
    organizations/2048:

        $ gcloud projects create example-3 --organization=ORGANIZATION_ID

POSITIONAL ARGUMENTS
     [PROJECT_ID]
        ID for the project you want to create.

        Project IDs are immutable and can be set only during project creation.
        They must start with a lowercase letter and can have lowercase ASCII
        letters, digits or hyphens. Project IDs must be between 6 and 30
        characters.

FLAGS
     --enable-cloud-apis
        Enable cloudapis.googleapis.com during creation. Enabled by default,
        use --no-enable-cloud-apis to disable.

     --folder=FOLDER_ID
        ID for the folder to use as a parent

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --name=NAME
        Name for the project you want to create. If not specified, will use
        project id as name.

     --organization=ORGANIZATION_ID
        ID for the organization to use as a parent

     --set-as-default
        Set newly created project as [core/project] property.

     --tags=[KEY=VALUE,...]
        List of tags KEY=VALUE pairs to bind. Each item must be expressed as
        <tag-key-namespaced-name>=<tag-value-short-name>.

        Example: 123/environment=production,123/costCenter=marketing

        Note: Currently this field is in Preview.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

SEE ALSO
    See https://support.google.com/cloud/answer/6251787 for information on
    creating or deleting projects from the Google Cloud Platform Console.

NOTES
    These variants are also available:

        $ gcloud alpha projects create

        $ gcloud beta projects create
```

### gcloud beta projects create

```text
NAME
    gcloud beta projects create - create a new project

SYNOPSIS
    gcloud beta projects create [PROJECT_ID] [--no-enable-cloud-apis]
        [--folder=FOLDER_ID] [--labels=[KEY=VALUE,...]] [--name=NAME]
        [--organization=ORGANIZATION_ID] [--set-as-default]
        [--tags=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha projects create

```text
NAME
    gcloud alpha projects create - create a new project

SYNOPSIS
    gcloud alpha projects create [PROJECT_ID] [--no-enable-cloud-apis]
        [--folder=FOLDER_ID] [--labels=[KEY=VALUE,...]] [--name=NAME]
        [--organization=ORGANIZATION_ID] [--set-as-default]
        [--tags=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud projects create` | `[PROJECT_ID]` | POSITIONAL ARGUMENTS | ID for the project you want to create. |
| `gcloud projects create` | `--enable-cloud-apis` | FLAGS | Enable cloudapis.googleapis.com during creation. |
| `gcloud projects create` | `--folder=FOLDER_ID` | FLAGS | ID for the folder to use as a parent |
| `gcloud projects create` | `--labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud projects create` | `--name=NAME` | FLAGS | Name for the project you want to create. |
| `gcloud projects create` | `--organization=ORGANIZATION_ID` | FLAGS | ID for the organization to use as a parent |
| `gcloud projects create` | `--set-as-default` | FLAGS | Set newly created project as \[core/project\] property. |
| `gcloud projects create` | `--tags=[KEY=VALUE,...]` | FLAGS | List of tags KEY=VALUE pairs to bind. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) are written as placeholders (`FOLDER_ID`, `ORGANIZATION_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/projects/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
