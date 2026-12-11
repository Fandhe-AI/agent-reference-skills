---
source: https://docs.cloud.google.com/sdk/gcloud/reference/design-center/spaces/application-templates/create
---

# gcloud design-center spaces application-templates create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud design-center spaces application-templates create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SPACE_ID`, `VALUE`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud design-center spaces application-templates create - create an
        application template

SYNOPSIS
    gcloud design-center spaces application-templates create
        (APPLICATION_TEMPLATE : --location=LOCATION --space=SPACE)
        [--application-parameters=[key=KEY],[value=VALUE]]
        [--composition-type=COMPOSITION_TYPE] [--description=DESCRIPTION]
        [--display-name=DISPLAY_NAME]
        [--root-input-variables=[componentUri=COMPONENTURI],
          [variable=VARIABLE]]
        [--root-output-variables=[componentUri=COMPONENTURI],
          [variable=VARIABLE]]
        [--saas-runtime-context-names=[SAAS_RUNTIME_CONTEXT_NAMES,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create an application template.

EXAMPLES
    To create the application template my-app-template in space SPACE_ID,
    project PROJECT_ID and location us-central1, run:

        $ gcloud design-center spaces application-templates create \
            my-app-template --space=SPACE_ID --project=PROJECT_ID \
            --location=us-central1

    Or run:

        $ gcloud design-center spaces application-templates create \
            projects/PROJECT_ID/locations/us-central1/spaces/SPACE_ID/applicationTemplates/my-app-template

    To create the application template my-app-template with a display name of
    My App Template and description of My app template description, run:

        $ gcloud design-center spaces application-templates create \
            my-app-template --space=SPACE_ID --project=PROJECT_ID \
            --location=us-central1 --display-name="My App Template" \
            --description="My app template description"

    To create the application template my-app-template with application
    parameters key-value pair of project_id:my-project and region:us-central1,
    run the following shorthand example:

        $ gcloud design-center spaces application-templates create \
            my-app-template --space=SPACE_ID --project=PROJECT_ID \
            --location=us-central1 \
            --application-parameters=key=project_id,value=VALUE \
            --application-parameters=key=region,value=us-central1

    Or run the following JSON example:

        $ gcloud design-center spaces application-templates create \
            my-app-template --space=SPACE_ID --project=PROJECT_ID \
            --location=us-central1 \
            --application-parameters='[{"key": "project_id", "value":
         "my-project"}, {"key": "region", "value": "us-central1"}]'

    Or create a YAML or JSON file with the parameters and run the following
    file example:

        $ gcloud design-center spaces application-templates create \
            my-app-template --space=SPACE_ID --project=PROJECT_ID \
            --location=us-central1 \
            --application-parameters=my-parameters.yaml

POSITIONAL ARGUMENTS
     ApplicationTemplate resource - Identifier. Application template name. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument application_template on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       APPLICATION_TEMPLATE
          ID of the applicationTemplate or fully qualified identifier for the
          applicationTemplate.

          To set the application_template attribute:
          + provide the argument application_template on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the applicationTemplate resource.

          To set the location attribute:
          + provide the argument application_template on the command line
            with a fully specified name;
          + provide the argument --location on the command line.

       --space=SPACE
          The space id of the applicationTemplate resource.

          To set the space attribute:
          + provide the argument application_template on the command line
            with a fully specified name;
          + provide the argument --space on the command line.

FLAGS
     --application-parameters=[key=KEY],[value=VALUE]
        Parameters to apply to all components in an application. You can
        specify projectID and region.

         key
            The key of the parameter.

         value
            The value of the parameter.

        Shorthand Example:

            --application-parameters=key=string,value={...} --application-parameters=key=string,value={...}

        JSON Example:

            --application-parameters='[{"key": "string", "value": {...}}]'

        File Example:

            --application-parameters=path_to_file.(yaml|json)

     --composition-type=COMPOSITION_TYPE
        The composition type of the applicationTemplate: STANDARD OR COMPOSITE.
        This is a create time only param. COMPOSITION_TYPE must be one of:

         composite
            ApplicationCompositionType is COMPOSITE. The template is composed
            of STANDARD applicationTemplate(s) and might be having multiple
            root modules in terraform code.
         standard
            ApplicationCompositionType is STANDARD. The applicationTemplate or
            application is composed of components only of type
            service/workload/asset and has a single root module in terraform
            code.

     --description=DESCRIPTION
        Application template description.

     --display-name=DISPLAY_NAME
        Application template display name.

     --root-input-variables=[componentUri=COMPONENTURI],[variable=VARIABLE]
        Root level input variables of the application template.

         componentUri
            Component to which this variable belongs.

         variable
            Name of the variable.

        Shorthand Example:

            --root-input-variables=componentUri=string,variable=string --root-input-variables=componentUri=string,variable=string

        JSON Example:

            --root-input-variables='[{"componentUri": "string", "variable": "string"}]'

        File Example:

            --root-input-variables=path_to_file.(yaml|json)

     --root-output-variables=[componentUri=COMPONENTURI],[variable=VARIABLE]
        Root level output variables of the application template.

         componentUri
            Component to which this variable belongs.

         variable
            Name of the variable.

        Shorthand Example:

            --root-output-variables=componentUri=string,variable=string --root-output-variables=componentUri=string,variable=string

        JSON Example:

            --root-output-variables='[{"componentUri": "string", "variable": "string"}]'

        File Example:

            --root-output-variables=path_to_file.(yaml|json)

     SaaS runtime context.

     --saas-runtime-context-names=[SAAS_RUNTIME_CONTEXT_NAMES,...]
        The SaaS names. Format for each SaaS:
        projects/{project}/locations/{location}/saas/{saas}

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

        $ gcloud alpha design-center spaces application-templates create
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud design-center spaces application-templates create projects/PROJECT_ID/locations/us-central1/spaces/SPACE_ID/applicationTemplates/my-app-template

gcloud design-center spaces application-templates create my-app-template \
    --space=SPACE_ID \
    --project=PROJECT_ID \
    --location=us-central1 \
    --application-parameters='[{"key": "project_id", "value": "my-project"}, {"key": "region", "value": "us-central1"}]'
```

### gcloud alpha design-center spaces application-templates create

```text
NAME
    gcloud alpha design-center spaces application-templates create - create an
        application template

SYNOPSIS
    gcloud alpha design-center spaces application-templates create
        (APPLICATION_TEMPLATE : --location=LOCATION --space=SPACE)
        [--application-parameters=[key=KEY],[value=VALUE]]
        [--composition-type=COMPOSITION_TYPE] [--description=DESCRIPTION]
        [--display-name=DISPLAY_NAME] [--inputs-as-root-module-variables]
        [--root-input-variables=[componentUri=COMPONENTURI],
          [variable=VARIABLE]]
        [--root-output-variables=[componentUri=COMPONENTURI],
          [variable=VARIABLE]]
        [--saas-runtime-context-names=[SAAS_RUNTIME_CONTEXT_NAMES,...]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud design-center spaces application-templates create` | `APPLICATION_TEMPLATE` | POSITIONAL ARGUMENTS | ID of the applicationTemplate or fully qualified identifier for the applicationTemplate. |
| `gcloud design-center spaces application-templates create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the applicationTemplate resource. |
| `gcloud design-center spaces application-templates create` | `--space=SPACE` | POSITIONAL ARGUMENTS | The space id of the applicationTemplate resource. |
| `gcloud design-center spaces application-templates create` | `--application-parameters=[key=KEY],[value=VALUE]` | FLAGS | Parameters to apply to all components in an application. |
| `gcloud design-center spaces application-templates create` | `--composition-type=COMPOSITION_TYPE` | FLAGS | The composition type of the applicationTemplate: STANDARD OR COMPOSITE. |
| `gcloud design-center spaces application-templates create` | `--description=DESCRIPTION` | FLAGS | Application template description. |
| `gcloud design-center spaces application-templates create` | `--display-name=DISPLAY_NAME` | FLAGS | Application template display name. |
| `gcloud design-center spaces application-templates create` | `--root-input-variables=[componentUri=COMPONENTURI],[variable=VARIABLE]` | FLAGS | Root level input variables of the application template. |
| `gcloud design-center spaces application-templates create` | `--root-output-variables=[componentUri=COMPONENTURI],[variable=VARIABLE]` | FLAGS | Root level output variables of the application template. |
| `gcloud design-center spaces application-templates create` | `--saas-runtime-context-names=[SAAS_RUNTIME_CONTEXT_NAMES,...]` | FLAGS | The SaaS names. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is), including the values of keys such as `name` and `network` in `--application-parameters=key=value,...` are written as placeholders (`SPACE_ID`, `VALUE`), also in their descriptions.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/design-center/spaces/application-templates/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
