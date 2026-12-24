---
source: https://docs.cloud.google.com/sdk/gcloud/reference/audit-manager/audit-reports
---

# gcloud audit-manager audit-reports

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud audit-manager audit-reports generate

Adapted (not in the official docs): in this help text, example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud audit-manager audit-reports generate - generate Audit Report

SYNOPSIS
    gcloud audit-manager audit-reports generate
        --compliance-framework=COMPLIANCE_FRAMEWORK --gcs-uri=GCS_URI
        --location=LOCATION --report-format=REPORT_FORMAT
        (--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT)
        [--endpoint-mode=ENDPOINT_MODE]
        [--parameter-overrides=[PARAMETER_OVERRIDES,...]]
        [--report-export-formats=[REPORT_EXPORT_FORMAT,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Generate a new Audit Report.

EXAMPLES
    To generate an Audit Report in the us-central1 region, for a project with
    ID 123 against the compliance framework
    organizations/456/locations/global/frameworks/builtin-nist-800-53-revision5
    in odf format and store it in gs://testbucketauditmanager bucket, run:

        $ gcloud audit-manager audit-reports generate --project=123 \
            --location=us-central1 \
            --compliance-framework=organizations/456/locations/global/frameworks/builtin-nist-800-53-revision5 --report-format=odf \
            --gcs-uri=gs://testbucketauditmanager

    To generate the same Audit Report and also export it in pdf format, run:

        $ gcloud audit-manager audit-reports generate --project=123 \
            --location=us-central1 \
            --compliance-framework=organizations/456/locations/global/frameworks/builtin-nist-800-53-revision5 --report-format=odf \
            --report-export-formats=pdf \
            --gcs-uri=gs://testbucketauditmanager

    If the compliance framework is parameterized, to generate the same Audit
    Report while overriding cloud control parameters defined in the file
    overrides.json, run:

        $ gcloud audit-manager audit-reports generate --project=123 \
            --location=us-central1 \
            --compliance-framework=organizations/456/locations/global/frameworks/builtin-nist-800-53-revision5 --report-format=odf \
            --gcs-uri=gs://testbucketauditmanager \
            --parameter-overrides=overrides.json

REQUIRED FLAGS
     --compliance-framework=COMPLIANCE_FRAMEWORK
        Compliance Framework against which the Report must be generated. Eg:
        FEDRAMP_MODERATE

     --gcs-uri=GCS_URI
        Destination Cloud storage bucket where report and evidence must be
        uploaded. The Cloud storage bucket provided here must be selected among
        the buckets entered during the enrollment process.

     --location=LOCATION
        The location where the report should be generated.

     --report-format=REPORT_FORMAT
        The format in which the audit report should be created. REPORT_FORMAT
        must be (only one value is supported): odf.

     Exactly one of these must be specified:

       --folder=FOLDER
          Folder Id for which to generate audit report

       --organization=ORGANIZATION
          Organization Id for which to generate audit report

       --project=PROJECT
          Project Id for which to generate audit report

OPTIONAL FLAGS
     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

     --parameter-overrides=[PARAMETER_OVERRIDES,...]
        Overrides for the parameters of parameterized cloud controls, applied
        when the audit runs. Map from cloud control resource name to the
        overrides for that cloud control.

         KEY
            Full resource name of the cloud control, for example
            organizations/123/locations/global/cloudControls/my-control, as
            returned by gcloud compliance-manager cloud-controls list.

         VALUE
            Parameter overrides for the cloud control.

             parameters
                Parameters to override.

                 name
                    Name of the parameter.

                 parameterValue
                    Value of the parameter. Set exactly one of the following
                    fields.

                     boolValue
                        A boolean value.

                     numberValue
                        A numeric value.

                     oneofValue
                        The selected sub-parameter of a oneOf parameter, with
                        its own name and parameterValue. Can be nested up to 3
                        levels.

                         name
                            Name of the parameter.

                         parameterValue
                            Value of the parameter. Set exactly one of the
                            following fields.

                             boolValue
                                A boolean value.

                             numberValue
                                A numeric value.

                             stringListValue
                                A list of strings.

                                 values
                                    The strings in the list.

                             stringValue
                                A string value.

                     stringListValue
                        A list of strings.

                         values
                            The strings in the list.

                     stringValue
                        A string value.

        Shorthand Example:

            --parameter-overrides=string={parameters=[{name=string,parameterValue={boolValue=boolean,numberValue=float,oneofValue={name=string,parameterValue={boolValue=boolean,numberValue=float,stringListValue={values=[string]},stringValue=string}},stringListValue={values=[string]},stringValue=string}}]}

        JSON Example:

            --parameter-overrides='{"string": {"parameters": [{"name": "string", "parameterValue": {"boolValue": boolean, "numberValue": float, "oneofValue": {"name": "string", "parameterValue": {"boolValue": boolean, "numberValue": float, "stringListValue": {"values": ["string"]}, "stringValue": "string"}}, "stringListValue": {"values": ["string"]}, "stringValue": "string"}}]}}'

        File Example:

            --parameter-overrides=path_to_file.(yaml|json)

     --report-export-formats=[REPORT_EXPORT_FORMAT,...]
        Additional formats in which to export the audit report, in addition to
        the ODF report. REPORT_EXPORT_FORMAT must be (only one value is
        supported): pdf.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    This variant is also available:

        $ gcloud alpha audit-manager audit-reports generate
```

### gcloud alpha audit-manager audit-reports generate

```text
NAME
    gcloud alpha audit-manager audit-reports generate - generate Audit Report

SYNOPSIS
    gcloud alpha audit-manager audit-reports generate
        --compliance-framework=COMPLIANCE_FRAMEWORK --gcs-uri=GCS_URI
        --location=LOCATION --report-format=REPORT_FORMAT
        (--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT)
        [--endpoint-mode=ENDPOINT_MODE]
        [--parameter-overrides=[PARAMETER_OVERRIDES,...]]
        [--report-export-formats=[REPORT_EXPORT_FORMAT,...]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud audit-manager audit-reports generate` | `--compliance-framework=COMPLIANCE_FRAMEWORK` | REQUIRED FLAGS | Compliance Framework against which the Report must be generated. |
| `gcloud audit-manager audit-reports generate` | `--gcs-uri=GCS_URI` | REQUIRED FLAGS | Destination Cloud storage bucket where report and evidence must be uploaded. |
| `gcloud audit-manager audit-reports generate` | `--location=LOCATION` | REQUIRED FLAGS | The location where the report should be generated. |
| `gcloud audit-manager audit-reports generate` | `--report-format=REPORT_FORMAT` | REQUIRED FLAGS | The format in which the audit report should be created. |
| `gcloud audit-manager audit-reports generate` | `--folder=FOLDER` | REQUIRED FLAGS | Folder Id for which to generate audit report |
| `gcloud audit-manager audit-reports generate` | `--organization=ORGANIZATION` | REQUIRED FLAGS | Organization Id for which to generate audit report |
| `gcloud audit-manager audit-reports generate` | `--project=PROJECT` | REQUIRED FLAGS | Project Id for which to generate audit report |
| `gcloud audit-manager audit-reports generate` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud audit-manager audit-reports generate` | `--parameter-overrides=[PARAMETER_OVERRIDES,...]` | OPTIONAL FLAGS | Overrides for the parameters of parameterized cloud controls, applied when the audit runs. |
| `gcloud audit-manager audit-reports generate` | `--report-export-formats=[REPORT_EXPORT_FORMAT,...]` | OPTIONAL FLAGS | Additional formats in which to export the audit report, in addition to the ODF report. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/audit-manager/audit-reports (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
