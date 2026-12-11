---
source: https://docs.cloud.google.com/sdk/gcloud/reference/design-center/spaces/catalogs/templates/update
---

# gcloud design-center spaces catalogs templates update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud design-center spaces catalogs templates update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CATALOG_ID`, `SPACE_ID`, `TEMPLATE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud design-center spaces catalogs templates update - update a catalog
        template

SYNOPSIS
    gcloud design-center spaces catalogs templates update
        (TEMPLATE : --catalog=CATALOG --location=LOCATION --space=SPACE)
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--template-category=TEMPLATE_CATEGORY] [--type=TYPE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a catalog template.

EXAMPLES
    To update the display name to My New Template Name for the catalog template
    TEMPLATE_ID in catalog CATALOG_ID, space SPACE_ID, project PROJECT_ID and
    location us-central1, run:

        $ gcloud design-center spaces catalogs templates update \
            TEMPLATE_ID --catalog=CATALOG_ID --space=SPACE_ID \
            --project=PROJECT_ID --location=us-central1 \
            --display-name="My New Template Name"

POSITIONAL ARGUMENTS
     Template resource - Identifier. The catalog template name in following
     format:
     projects/$project/locations/$location/spaces/$space/catalogs/$catalog/templates/$template
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument template on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TEMPLATE
          ID of the template or fully qualified identifier for the template.

          To set the template attribute:
          + provide the argument template on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --catalog=CATALOG
          The catalog id of the template resource.

          To set the catalog attribute:
          + provide the argument template on the command line with a fully
            specified name;
          + provide the argument --catalog on the command line.

       --location=LOCATION
          The location id of the template resource.

          To set the location attribute:
          + provide the argument template on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --space=SPACE
          The space id of the template resource.

          To set the space attribute:
          + provide the argument template on the command line with a fully
            specified name;
          + provide the argument --space on the command line.

FLAGS
     --description=DESCRIPTION
        The catalog template description.

     --display-name=DISPLAY_NAME
        The display name of a catalog template.

     --template-category=TEMPLATE_CATEGORY
        The category of the Application Design Center application template.
        TEMPLATE_CATEGORY must be one of:

         application-template
            Application template.
         component-template
            Component template.
         composite-solution-template
            Imported as a single, complex unit without disassembling into
            components.
         instance-template
            Instance template.

     --type=TYPE
        The Application Design Center application template type. TYPE must be
        one of:

         application
            An application template is a composition of workload/service/asset
            templates.
         asset
            An asset template can be used to provision resources that are not
            services or workloads.
         composite-application-template
            A composite application template.
         helm-application
            A helm chart based template.
         helm-chart
            A helm chart based template.
         jss-solution
            A Jumpstart Solution template.
         service
            A service template is an App Hub service.
         service-data-source
            A service data source template.
         standard-application-template
            A standard application template.
         workload
            A workload template is an App Hub workload.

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

        $ gcloud alpha design-center spaces catalogs templates update
```

### gcloud alpha design-center spaces catalogs templates update

```text
NAME
    gcloud alpha design-center spaces catalogs templates update - update a
        catalog template

SYNOPSIS
    gcloud alpha design-center spaces catalogs templates update
        (TEMPLATE : --catalog=CATALOG --location=LOCATION --space=SPACE)
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--template-category=TEMPLATE_CATEGORY] [--type=TYPE]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud design-center spaces catalogs templates update` | `TEMPLATE` | POSITIONAL ARGUMENTS | ID of the template or fully qualified identifier for the template. |
| `gcloud design-center spaces catalogs templates update` | `--catalog=CATALOG` | POSITIONAL ARGUMENTS | The catalog id of the template resource. |
| `gcloud design-center spaces catalogs templates update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the template resource. |
| `gcloud design-center spaces catalogs templates update` | `--space=SPACE` | POSITIONAL ARGUMENTS | The space id of the template resource. |
| `gcloud design-center spaces catalogs templates update` | `--description=DESCRIPTION` | FLAGS | The catalog template description. |
| `gcloud design-center spaces catalogs templates update` | `--display-name=DISPLAY_NAME` | FLAGS | The display name of a catalog template. |
| `gcloud design-center spaces catalogs templates update` | `--template-category=TEMPLATE_CATEGORY` | FLAGS | The category of the Application Design Center application template. |
| `gcloud design-center spaces catalogs templates update` | `--type=TYPE` | FLAGS | The Application Design Center application template type. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`CATALOG_ID`, `SPACE_ID`, `TEMPLATE_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/design-center/spaces/catalogs/templates/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
