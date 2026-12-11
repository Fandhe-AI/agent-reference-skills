---
source: https://docs.cloud.google.com/sdk/gcloud/reference/design-center/spaces/application-templates/revisions/delete
---

# gcloud design-center spaces application-templates revisions delete

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud design-center spaces application-templates revisions delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`APPLICATION_TEMPLATE_ID`, `REVISION_ID`, `SPACE_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud design-center spaces application-templates revisions delete - delete
        an application template revision

SYNOPSIS
    gcloud design-center spaces application-templates revisions delete
        (REVISION : --application-template=APPLICATION_TEMPLATE
          --location=LOCATION --space=SPACE) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete an application template revision.

EXAMPLES
    To delete the application template revision REVISION_ID in application
    template APPLICATION_TEMPLATE_ID, space SPACE_ID, project PROJECT_ID and location
    us-central1, run:

        $ gcloud design-center spaces application-templates revisions \
            delete REVISION_ID --application-template=APPLICATION_TEMPLATE_ID \
            --space=SPACE_ID --project=PROJECT_ID --location=us-central1

    Or run:

        $ gcloud design-center spaces application-templates revisions \
            delete \
            projects/PROJECT_ID/locations/us-central1/spaces/SPACE_ID/applicationTemplates/APPLICATION_TEMPLATE_ID/revisions/REVISION_ID

POSITIONAL ARGUMENTS
     Revision resource - The application template revision name. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument revision on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       REVISION
          ID of the revision or fully qualified identifier for the revision.

          To set the revision attribute:
          + provide the argument revision on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --application-template=APPLICATION_TEMPLATE
          The applicationTemplate id of the revision resource.

          To set the application-template attribute:
          + provide the argument revision on the command line with a fully
            specified name;
          + provide the argument --application-template on the command line.

       --location=LOCATION
          The location id of the revision resource.

          To set the location attribute:
          + provide the argument revision on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --space=SPACE
          The space id of the revision resource.

          To set the space attribute:
          + provide the argument revision on the command line with a fully
            specified name;
          + provide the argument --space on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the designcenter/v1 API. The full documentation for this
    API can be found at: http://cloud.google.com/application-design-center/docs

NOTES
    This variant is also available:

        $ gcloud alpha design-center spaces application-templates \
            revisions delete
```

### gcloud alpha design-center spaces application-templates revisions delete

```text
NAME
    gcloud alpha design-center spaces application-templates revisions delete -
        delete an application template revision

SYNOPSIS
    gcloud alpha design-center spaces application-templates revisions delete
        (REVISION : --application-template=APPLICATION_TEMPLATE
          --location=LOCATION --space=SPACE) [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud design-center spaces application-templates revisions delete` | `REVISION` | POSITIONAL ARGUMENTS | ID of the revision or fully qualified identifier for the revision. |
| `gcloud design-center spaces application-templates revisions delete` | `--application-template=APPLICATION_TEMPLATE` | POSITIONAL ARGUMENTS | The applicationTemplate id of the revision resource. |
| `gcloud design-center spaces application-templates revisions delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the revision resource. |
| `gcloud design-center spaces application-templates revisions delete` | `--space=SPACE` | POSITIONAL ARGUMENTS | The space id of the revision resource. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`APPLICATION_TEMPLATE_ID`, `REVISION_ID`, `SPACE_ID`), also in their descriptions.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/design-center/spaces/application-templates/revisions/delete (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
