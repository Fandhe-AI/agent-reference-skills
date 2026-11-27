---
source: https://docs.cloud.google.com/sdk/gcloud/reference/design-center/spaces/delete
---

# gcloud design-center spaces delete

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud design-center spaces delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SPACE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud design-center spaces delete - delete a space

SYNOPSIS
    gcloud design-center spaces delete (SPACE : --location=LOCATION) [--force]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a space.

EXAMPLES
    To delete the space SPACE_ID in project PROJECT_ID and location
    us-central1, run:

        $ gcloud design-center spaces delete SPACE_ID --project=PROJECT_ID \
            --location=us-central1

    Or run:

        $ gcloud design-center spaces delete \
            projects/PROJECT_ID/locations/us-central1/spaces/SPACE_ID

    If your space contains child resources such as application templates,
    applications, catalogs, shared templates, force delete the space. To force
    delete the space SPACE_ID in project PROJECT_ID and location us-central1,
    run:

        $ gcloud design-center spaces delete SPACE_ID --project=PROJECT_ID \
            --location=us-central1 --force

POSITIONAL ARGUMENTS
     Space resource - The space name. The arguments in this group can be used
     to specify the attributes of this resource. (NOTE) Some attributes are not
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
          The location id of the space resource.

          To set the location attribute:
          + provide the argument space on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

FLAGS
     --force
        If set to true, the space's children are also deleted. If false, the
        space is only deleted if it has no children.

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

        $ gcloud alpha design-center spaces delete
```

### gcloud alpha design-center spaces delete

```text
NAME
    gcloud alpha design-center spaces delete - delete a space

SYNOPSIS
    gcloud alpha design-center spaces delete (SPACE : --location=LOCATION)
        [--force] [GCLOUD_WIDE_FLAG ...]
```

## Notes

- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`SPACE_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/design-center/spaces/delete (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
