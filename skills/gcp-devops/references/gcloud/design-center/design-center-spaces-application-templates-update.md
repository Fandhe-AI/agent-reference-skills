---
source: https://docs.cloud.google.com/sdk/gcloud/reference/design-center/spaces/application-templates/update
---

# gcloud design-center spaces application-templates update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud design-center spaces application-templates update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`APPLICATION_TEMPLATE_ID`, `SPACE_ID`, `VALUE`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud design-center spaces application-templates update - update an
        application template

SYNOPSIS
    gcloud design-center spaces application-templates update
        (APPLICATION_TEMPLATE : --location=LOCATION --space=SPACE)
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--application-parameters=[key=KEY],[value=VALUE]
          | --add-application-parameters=[key=KEY],[value=VALUE]
          --clear-application-parameters
          | --remove-application-parameters=[key=KEY],[value=VALUE]]
        [--clear-saas-runtime-context
          --saas-runtime-context-names=[SAAS_RUNTIME_CONTEXT_NAMES,...]
          | --add-saas-runtime-context-names=[ADD_SAAS_RUNTIME_CONTEXT_NAMES,
          ...] --clear-saas-runtime-context-names
          | --remove-saas-runtime-context-names=[REMOVE_SAAS_RUNTIME_CONTEXT_NAMES,
          ...]]
        [--root-input-variables=[componentUri=COMPONENTURI],[variable=VARIABLE]
          | --add-root-input-variables=[componentUri=COMPONENTURI],
          [variable=VARIABLE] --clear-root-input-variables
          | --remove-root-input-variables=[componentUri=COMPONENTURI],
          [variable=VARIABLE]]
        [--root-output-variables=[componentUri=COMPONENTURI],
          [variable=VARIABLE]
          | --add-root-output-variables=[componentUri=COMPONENTURI],
          [variable=VARIABLE] --clear-root-output-variables
          | --remove-root-output-variables=[componentUri=COMPONENTURI],
          [variable=VARIABLE]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an application template.

EXAMPLES
    To update the display name to My New App Template Name for the application
    template APPLICATION_TEMPLATE_ID in space SPACE_ID, project PROJECT_ID and location
    us-central1, run:

        $ gcloud design-center spaces application-templates update \
            APPLICATION_TEMPLATE_ID --space=SPACE_ID --project=PROJECT_ID \
            --location=us-central1 --display-name="My New App Template Name"

    Or run:

        $ gcloud design-center spaces application-templates update \
            projects/PROJECT_ID/locations/us-central1/spaces/SPACE_ID/applicationTemplates/APPLICATION_TEMPLATE_ID \
            --display-name="My New App Template Name"

    To clear the application parameters for the application template
    APPLICATION_TEMPLATE_ID in space SPACE_ID, project PROJECT_ID and location
    us-central1, run:

        $ gcloud design-center spaces application-templates update \
            APPLICATION_TEMPLATE_ID --space=SPACE_ID --project=PROJECT_ID \
            --location=us-central1 --clear-application-parameters

    To add an application parameter key-value pair of project_id:new-project to
    the application template APPLICATION_TEMPLATE_ID in space SPACE_ID, project
    PROJECT_ID and location us-central1, run:

        $ gcloud design-center spaces application-templates update \
            APPLICATION_TEMPLATE_ID --space=SPACE_ID --project=PROJECT_ID \
            --location=us-central1 \
            --add-application-parameters=key=project_id,value=new-project

    To remove an application parameter key-value pair of project_id:new-project
    from the application template APPLICATION_TEMPLATE_ID in space SPACE_ID, project
    PROJECT_ID and location us-central1, run:

        $ gcloud design-center spaces application-templates update \
            APPLICATION_TEMPLATE_ID --space=SPACE_ID --project=PROJECT_ID \
            --location=us-central1 \
            --remove-application-parameters=key=project_id,value=VALUE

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
     --description=DESCRIPTION
        Application template description.

     --display-name=DISPLAY_NAME
        Application template display name.

     Update application_parameters.

     At most one of these can be specified:

       --application-parameters=[key=KEY],[value=VALUE]
          Set application_parameters to new value. Parameters to apply to all
          components in an application. You can specify projectID and region.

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

       Or at least one of these can be specified:

         --add-application-parameters=[key=KEY],[value=VALUE]
            Add new value to application_parameters list. Parameters to apply
            to all components in an application. You can specify projectID and
            region.

             key
                The key of the parameter.

             value
                The value of the parameter.

            Shorthand Example:

                --add-application-parameters=key=string,value={...} --add-application-parameters=key=string,value={...}

            JSON Example:

                --add-application-parameters='[{"key": "string", "value": {...}}]'

            File Example:

                --add-application-parameters=path_to_file.(yaml|json)

         At most one of these can be specified:

           --clear-application-parameters
              Clear application_parameters value and set to empty list.

           --remove-application-parameters=[key=KEY],[value=VALUE]
              Remove existing value from application_parameters list.
              Parameters to apply to all components in an application. You can
              specify projectID and region.

               key
                  The key of the parameter.

               value
                  The value of the parameter.

              Shorthand Example:

                  --remove-application-parameters=key=string,value={...} --remove-application-parameters=key=string,value={...}

              JSON Example:

                  --remove-application-parameters='[{"key": "string", "value": {...}}]'

              File Example:

                  --remove-application-parameters=path_to_file.(yaml|json)

     SaaS runtime context.

     --clear-saas-runtime-context
        Set applicationTemplate.saasRuntimeContext back to default value.

     Update saas_runtime_context_names.

     At most one of these can be specified:

       --saas-runtime-context-names=[SAAS_RUNTIME_CONTEXT_NAMES,...]
          Set saas_runtime_context_names to new value.

       Or at least one of these can be specified:

         --add-saas-runtime-context-names=[ADD_SAAS_RUNTIME_CONTEXT_NAMES,...]
            Add new value to saas_runtime_context_names list.

         At most one of these can be specified:

           --clear-saas-runtime-context-names
              Clear saas_runtime_context_names value and set to empty list.

           --remove-saas-runtime-context-names=[REMOVE_SAAS_RUNTIME_CONTEXT_NAMES,...]
              Remove existing value from saas_runtime_context_names list.

     Update root_input_variables.

     At most one of these can be specified:

       --root-input-variables=[componentUri=COMPONENTURI],[variable=VARIABLE]
          Set root_input_variables to new value. Root level input variables of
          the application template.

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

       Or at least one of these can be specified:

         --add-root-input-variables=[componentUri=COMPONENTURI],[variable=VARIABLE]
            Add new value to root_input_variables list. Root level input
            variables of the application template.

             componentUri
                Component to which this variable belongs.

             variable
                Name of the variable.

            Shorthand Example:

                --add-root-input-variables=componentUri=string,variable=string --add-root-input-variables=componentUri=string,variable=string

            JSON Example:

                --add-root-input-variables='[{"componentUri": "string", "variable": "string"}]'

            File Example:

                --add-root-input-variables=path_to_file.(yaml|json)

         At most one of these can be specified:

           --clear-root-input-variables
              Clear root_input_variables value and set to empty list.

           --remove-root-input-variables=[componentUri=COMPONENTURI],[variable=VARIABLE]
              Remove existing value from root_input_variables list. Root level
              input variables of the application template.

               componentUri
                  Component to which this variable belongs.

               variable
                  Name of the variable.

              Shorthand Example:

                  --remove-root-input-variables=componentUri=string,variable=string --remove-root-input-variables=componentUri=string,variable=string

              JSON Example:

                  --remove-root-input-variables='[{"componentUri": "string", "variable": "string"}]'

              File Example:

                  --remove-root-input-variables=path_to_file.(yaml|json)

     Update root_output_variables.

     At most one of these can be specified:

       --root-output-variables=[componentUri=COMPONENTURI],[variable=VARIABLE]
          Set root_output_variables to new value. Root level output variables
          of the application template.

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

       Or at least one of these can be specified:

         --add-root-output-variables=[componentUri=COMPONENTURI],[variable=VARIABLE]
            Add new value to root_output_variables list. Root level output
            variables of the application template.

             componentUri
                Component to which this variable belongs.

             variable
                Name of the variable.

            Shorthand Example:

                --add-root-output-variables=componentUri=string,variable=string --add-root-output-variables=componentUri=string,variable=string

            JSON Example:

                --add-root-output-variables='[{"componentUri": "string", "variable": "string"}]'

            File Example:

                --add-root-output-variables=path_to_file.(yaml|json)

         At most one of these can be specified:

           --clear-root-output-variables
              Clear root_output_variables value and set to empty list.

           --remove-root-output-variables=[componentUri=COMPONENTURI],[variable=VARIABLE]
              Remove existing value from root_output_variables list. Root level
              output variables of the application template.

               componentUri
                  Component to which this variable belongs.

               variable
                  Name of the variable.

              Shorthand Example:

                  --remove-root-output-variables=componentUri=string,variable=string --remove-root-output-variables=componentUri=string,variable=string

              JSON Example:

                  --remove-root-output-variables='[{"componentUri": "string", "variable": "string"}]'

              File Example:

                  --remove-root-output-variables=path_to_file.(yaml|json)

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

        $ gcloud alpha design-center spaces application-templates update
```

### gcloud alpha design-center spaces application-templates update

```text
NAME
    gcloud alpha design-center spaces application-templates update - update an
        application template

SYNOPSIS
    gcloud alpha design-center spaces application-templates update
        (APPLICATION_TEMPLATE : --location=LOCATION --space=SPACE)
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--[no-]inputs-as-root-module-variables]
        [--application-parameters=[key=KEY],[value=VALUE]
          | --add-application-parameters=[key=KEY],[value=VALUE]
          --clear-application-parameters
          | --remove-application-parameters=[key=KEY],[value=VALUE]]
        [--clear-saas-runtime-context
          --saas-runtime-context-names=[SAAS_RUNTIME_CONTEXT_NAMES,...]
          | --add-saas-runtime-context-names=[ADD_SAAS_RUNTIME_CONTEXT_NAMES,
          ...] --clear-saas-runtime-context-names
          | --remove-saas-runtime-context-names=[REMOVE_SAAS_RUNTIME_CONTEXT_NAMES,
          ...]]
        [--root-input-variables=[componentUri=COMPONENTURI],[variable=VARIABLE]
          | --add-root-input-variables=[componentUri=COMPONENTURI],
          [variable=VARIABLE] --clear-root-input-variables
          | --remove-root-input-variables=[componentUri=COMPONENTURI],
          [variable=VARIABLE]]
        [--root-output-variables=[componentUri=COMPONENTURI],
          [variable=VARIABLE]
          | --add-root-output-variables=[componentUri=COMPONENTURI],
          [variable=VARIABLE] --clear-root-output-variables
          | --remove-root-output-variables=[componentUri=COMPONENTURI],
          [variable=VARIABLE]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud design-center spaces application-templates update` | `APPLICATION_TEMPLATE` | POSITIONAL ARGUMENTS | ID of the applicationTemplate or fully qualified identifier for the applicationTemplate. |
| `gcloud design-center spaces application-templates update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the applicationTemplate resource. |
| `gcloud design-center spaces application-templates update` | `--space=SPACE` | POSITIONAL ARGUMENTS | The space id of the applicationTemplate resource. |
| `gcloud design-center spaces application-templates update` | `--description=DESCRIPTION` | FLAGS | Application template description. |
| `gcloud design-center spaces application-templates update` | `--display-name=DISPLAY_NAME` | FLAGS | Application template display name. |
| `gcloud design-center spaces application-templates update` | `--application-parameters=[key=KEY],[value=VALUE]` | FLAGS | Set application\_parameters to new value. |
| `gcloud design-center spaces application-templates update` | `--add-application-parameters=[key=KEY],[value=VALUE]` | FLAGS | Add new value to application\_parameters list. |
| `gcloud design-center spaces application-templates update` | `--clear-application-parameters` | FLAGS | Clear application\_parameters value and set to empty list. |
| `gcloud design-center spaces application-templates update` | `--remove-application-parameters=[key=KEY],[value=VALUE]` | FLAGS | Remove existing value from application\_parameters list. |
| `gcloud design-center spaces application-templates update` | `--clear-saas-runtime-context` | FLAGS | Set applicationTemplate.saasRuntimeContext back to default value. |
| `gcloud design-center spaces application-templates update` | `--saas-runtime-context-names=[SAAS_RUNTIME_CONTEXT_NAMES,...]` | FLAGS | Set saas\_runtime\_context\_names to new value. |
| `gcloud design-center spaces application-templates update` | `--add-saas-runtime-context-names=[ADD_SAAS_RUNTIME_CONTEXT_NAMES,...]` | FLAGS | Add new value to saas\_runtime\_context\_names list. |
| `gcloud design-center spaces application-templates update` | `--clear-saas-runtime-context-names` | FLAGS | Clear saas\_runtime\_context\_names value and set to empty list. |
| `gcloud design-center spaces application-templates update` | `--remove-saas-runtime-context-names=[REMOVE_SAAS_RUNTIME_CONTEXT_NAMES,...]` | FLAGS | Remove existing value from saas\_runtime\_context\_names list. |
| `gcloud design-center spaces application-templates update` | `--root-input-variables=[componentUri=COMPONENTURI],[variable=VARIABLE]` | FLAGS | Set root\_input\_variables to new value. |
| `gcloud design-center spaces application-templates update` | `--add-root-input-variables=[componentUri=COMPONENTURI],[variable=VARIABLE]` | FLAGS | Add new value to root\_input\_variables list. |
| `gcloud design-center spaces application-templates update` | `--clear-root-input-variables` | FLAGS | Clear root\_input\_variables value and set to empty list. |
| `gcloud design-center spaces application-templates update` | `--remove-root-input-variables=[componentUri=COMPONENTURI],[variable=VARIABLE]` | FLAGS | Remove existing value from root\_input\_variables list. |
| `gcloud design-center spaces application-templates update` | `--root-output-variables=[componentUri=COMPONENTURI],[variable=VARIABLE]` | FLAGS | Set root\_output\_variables to new value. |
| `gcloud design-center spaces application-templates update` | `--add-root-output-variables=[componentUri=COMPONENTURI],[variable=VARIABLE]` | FLAGS | Add new value to root\_output\_variables list. |
| `gcloud design-center spaces application-templates update` | `--clear-root-output-variables` | FLAGS | Clear root\_output\_variables value and set to empty list. |
| `gcloud design-center spaces application-templates update` | `--remove-root-output-variables=[componentUri=COMPONENTURI],[variable=VARIABLE]` | FLAGS | Remove existing value from root\_output\_variables list. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is), including the values of keys such as `name` and `network` in `--remove-application-parameters=key=value,...` are written as placeholders (`APPLICATION_TEMPLATE_ID`, `SPACE_ID`, `VALUE`), also in their descriptions.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/design-center/spaces/application-templates/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
