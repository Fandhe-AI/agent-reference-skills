---
source: https://docs.cloud.google.com/sdk/gcloud/reference/audit-manager/audit-schedules
---

# gcloud audit-manager audit-schedules

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud audit-manager audit-schedules create

Adapted (not in the official docs): in this help text, example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud audit-manager audit-schedules create - create Audit Schedule

SYNOPSIS
    gcloud audit-manager audit-schedules create
        --audit-schedule-id=AUDIT_SCHEDULE_ID
        --compliance-framework=COMPLIANCE_FRAMEWORK --frequency=FREQUENCY
        --gcs-uri=GCS_URI --location=LOCATION --report-format=REPORT_FORMAT
        --start-time=START_TIME
        (--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT)
        [--display-name=DISPLAY_NAME] [--end-time=END_TIME]
        [--endpoint-mode=ENDPOINT_MODE]
        [--parameter-overrides=[PARAMETER_OVERRIDES,...]]
        [--report-export-formats=[REPORT_EXPORT_FORMAT,...]]
        [--time-zone=TIME_ZONE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new Audit Schedule. Parameter overrides are applied to every audit
    run of the schedule and cannot be changed after the schedule is created.

EXAMPLES
    To create an Audit Schedule in the us-central1 region, for a project with
    ID 123 against the compliance framework
    organizations/456/locations/global/frameworks/builtin-nist-800-53-revision5
    in odf format, run:

        $ gcloud audit-manager audit-schedules create --project=123 \
            --location=us-central1 --audit-schedule-id=my-schedule \
            --compliance-framework=organizations/456/locations/global/frameworks/builtin-nist-800-53-revision5 --report-format=odf \
            --gcs-uri=gs://testbucketauditmanager \
            --start-time="2026-03-01T00:00:00Z" --frequency=DAILY

    To create the same Audit Schedule and also export each scheduled audit
    report in pdf format, run:

        $ gcloud audit-manager audit-schedules create --project=123 \
            --location=us-central1 --audit-schedule-id=my-schedule \
            --compliance-framework=organizations/456/locations/global/frameworks/builtin-nist-800-53-revision5 --report-format=odf \
            --report-export-formats=pdf \
            --gcs-uri=gs://testbucketauditmanager \
            --start-time="2026-03-01T00:00:00Z" --frequency=DAILY

    If the compliance framework is parameterized, to create the same Audit
    Schedule while overriding cloud control parameters defined in the file
    overrides.json, run:

        $ gcloud audit-manager audit-schedules create --project=123 \
            --location=us-central1 --audit-schedule-id=my-schedule \
            --compliance-framework=organizations/456/locations/global/frameworks/builtin-nist-800-53-revision5 --report-format=odf \
            --gcs-uri=gs://testbucketauditmanager \
            --start-time="2026-03-01T00:00:00Z" --frequency=DAILY \
            --parameter-overrides=overrides.json

REQUIRED FLAGS
     --audit-schedule-id=AUDIT_SCHEDULE_ID
        ID to use for the audit schedule.

     --compliance-framework=COMPLIANCE_FRAMEWORK
        Compliance Framework against which the Report must be generated. Eg:
        FEDRAMP_MODERATE

     --frequency=FREQUENCY
        Frequency of audit runs. FREQUENCY must be one of: daily, weekly,
        monthly, quarterly, annually.

     --gcs-uri=GCS_URI
        Destination Cloud storage bucket where report and evidence must be
        uploaded. The Cloud storage bucket provided here must be selected among
        the buckets entered during the enrollment process.

     --location=LOCATION
        The location where the audit schedule should be created.

     --report-format=REPORT_FORMAT
        The format in which the audit report should be created. REPORT_FORMAT
        must be (only one value is supported): odf.

     --start-time=START_TIME
        Date and time when the first audit run is triggered in RFC 3339 format.

     Exactly one of these must be specified:

       --folder=FOLDER
          Folder Id for which to create audit schedule

       --organization=ORGANIZATION
          Organization Id for which to create audit schedule

       --project=PROJECT
          Project Id for which to create audit schedule

OPTIONAL FLAGS
     --display-name=DISPLAY_NAME
        Display name for the audit schedule.

     --end-time=END_TIME
        Date and time that the schedule stops in RFC 3339 format.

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

     --time-zone=TIME_ZONE
        Time zone for the audit schedule in IANA format (e.g.
        America/New_York).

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

        $ gcloud alpha audit-manager audit-schedules create
```

### gcloud audit-manager audit-schedules describe

Adapted (not in the official docs): in this help text, the `describe` example names the existing resources with placeholders (`PROJECT_ID`, `AUDIT_SCHEDULE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud audit-manager audit-schedules describe - describe Audit Schedule

SYNOPSIS
    gcloud audit-manager audit-schedules describe
        (AUDIT_SCHEDULE
          : --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe an Audit Schedule.

EXAMPLES
    To describe an Audit Schedule, run:

        $ gcloud audit-manager audit-schedules describe \
            projects/PROJECT_ID/locations/us-central1/auditSchedules/AUDIT_SCHEDULE_ID

    Or using flags:

        $ gcloud audit-manager audit-schedules describe AUDIT_SCHEDULE_ID \
            --project=PROJECT_ID --location=us-central1

POSITIONAL ARGUMENTS
     Audit schedule resource - The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument audit_schedule on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project. This resource can be one of the
        following types: [auditmanager.folders.locations.auditSchedules,
        auditmanager.organizations.locations.auditSchedules,
        auditmanager.projects.locations.auditSchedules].

     This must be specified.

       AUDIT_SCHEDULE
          ID of the audit_schedule or fully qualified identifier for the
          audit_schedule.

          To set the audit_schedule attribute:
          + provide the argument audit_schedule on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --folder=FOLDER
          The folder for the audit_schedule.

          To set the folder attribute:
          + provide the argument audit_schedule on the command line with a
            fully specified name;
          + provide the argument --folder on the command line. Must be
            specified for resource of type
            [auditmanager.folders.locations.auditSchedules].

       --location=LOCATION
          The location for the audit_schedule.

          To set the location attribute:
          + provide the argument audit_schedule on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          The organization for the audit_schedule.

          To set the organization attribute:
          + provide the argument audit_schedule on the command line with a
            fully specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type
            [auditmanager.organizations.locations.auditSchedules].

FLAGS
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

        $ gcloud alpha audit-manager audit-schedules describe
```

### gcloud audit-manager audit-schedules list

```text
NAME
    gcloud audit-manager audit-schedules list - list Audit Schedules

SYNOPSIS
    gcloud audit-manager audit-schedules list --location=LOCATION
        (--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT)
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Audit Schedules.

EXAMPLES
    To list Audit Schedules in the us-central1 region for project 123, run:

        $ gcloud audit-manager audit-schedules list --project=123 \
             --location=us-central1

REQUIRED FLAGS
     --location=LOCATION
        The location where audit schedules should be listed.

     Exactly one of these must be specified:

       --folder=FOLDER
          Folder Id for which to list audit schedules

       --organization=ORGANIZATION
          Organization Id for which to list audit schedules

       --project=PROJECT
          Project Id for which to list audit schedules

FLAGS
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

LIST COMMAND FLAGS
     --filter=EXPRESSION
        Apply a Boolean filter EXPRESSION to each resource item to be listed.
        If the expression evaluates True, then that item is listed. For more
        details and examples of filter expressions, run $ gcloud topic filters.
        This flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --limit=LIMIT
        Maximum number of resources to list. The default is unlimited. This
        flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --page-size=PAGE_SIZE
        Some services group resource list output into pages. This flag
        specifies the maximum number of resources per page. The default is
        determined by the service if it supports paging, otherwise it is
        unlimited (no paging). Paging may be applied before or after --filter
        and --limit depending on the service.

     --sort-by=[FIELD,...]
        Comma-separated list of resource field key names to sort by. The
        default order is ascending. Prefix a field with ``~'' for descending
        order on that field. This flag interacts with other flags that are
        applied in this order: --flatten, --sort-by, --filter, --limit.

     --uri
        Print a list of resource URIs instead of the default output, and change
        the command output to a list of URIs. If this flag is used with
        --format, the formatting is applied on this URI list. To display URIs
        alongside other keys instead, use the uri() transform.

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

        $ gcloud alpha audit-manager audit-schedules list
```

### gcloud audit-manager audit-schedules update

Adapted (not in the official docs): in this help text, the `update` example names the existing resources with placeholders (`PROJECT_ID`, `AUDIT_SCHEDULE_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud audit-manager audit-schedules update - update Audit Schedule

SYNOPSIS
    gcloud audit-manager audit-schedules update
        (AUDIT_SCHEDULE
          : --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        --state=STATE [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an Audit Schedule state.

EXAMPLES
    To pause an Audit Schedule, run:

        $ gcloud audit-manager audit-schedules update \
            projects/PROJECT_ID/locations/us-central1/auditSchedules/AUDIT_SCHEDULE_ID \
            --state=paused

    Or using flags:

        $ gcloud audit-manager audit-schedules update AUDIT_SCHEDULE_ID \
            --project=PROJECT_ID --location=us-central1 --state=paused

POSITIONAL ARGUMENTS
     Audit schedule resource - The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument audit_schedule on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project. This resource can be one of the
        following types: [auditmanager.folders.locations.auditSchedules,
        auditmanager.organizations.locations.auditSchedules,
        auditmanager.projects.locations.auditSchedules].

     This must be specified.

       AUDIT_SCHEDULE
          ID of the audit_schedule or fully qualified identifier for the
          audit_schedule.

          To set the audit_schedule attribute:
          + provide the argument audit_schedule on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --folder=FOLDER
          The folder for the audit_schedule.

          To set the folder attribute:
          + provide the argument audit_schedule on the command line with a
            fully specified name;
          + provide the argument --folder on the command line. Must be
            specified for resource of type
            [auditmanager.folders.locations.auditSchedules].

       --location=LOCATION
          The location for the audit_schedule.

          To set the location attribute:
          + provide the argument audit_schedule on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

       --organization=ORGANIZATION
          The organization for the audit_schedule.

          To set the organization attribute:
          + provide the argument audit_schedule on the command line with a
            fully specified name;
          + provide the argument --organization on the command line. Must be
            specified for resource of type
            [auditmanager.organizations.locations.auditSchedules].

REQUIRED FLAGS
     --state=STATE
        State to update the audit schedule to. STATE must be one of: active,
        paused, deleted.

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

        $ gcloud alpha audit-manager audit-schedules update
```

### gcloud alpha audit-manager audit-schedules create

```text
NAME
    gcloud alpha audit-manager audit-schedules create - create Audit Schedule

SYNOPSIS
    gcloud alpha audit-manager audit-schedules create
        --audit-schedule-id=AUDIT_SCHEDULE_ID
        --compliance-framework=COMPLIANCE_FRAMEWORK --frequency=FREQUENCY
        --gcs-uri=GCS_URI --location=LOCATION --report-format=REPORT_FORMAT
        --start-time=START_TIME
        (--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT)
        [--display-name=DISPLAY_NAME] [--end-time=END_TIME]
        [--endpoint-mode=ENDPOINT_MODE]
        [--parameter-overrides=[PARAMETER_OVERRIDES,...]]
        [--report-export-formats=[REPORT_EXPORT_FORMAT,...]]
        [--time-zone=TIME_ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha audit-manager audit-schedules describe

```text
NAME
    gcloud alpha audit-manager audit-schedules describe - describe Audit
        Schedule

SYNOPSIS
    gcloud alpha audit-manager audit-schedules describe
        (AUDIT_SCHEDULE
          : --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha audit-manager audit-schedules list

```text
NAME
    gcloud alpha audit-manager audit-schedules list - list Audit Schedules

SYNOPSIS
    gcloud alpha audit-manager audit-schedules list --location=LOCATION
        (--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT)
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha audit-manager audit-schedules update

```text
NAME
    gcloud alpha audit-manager audit-schedules update - update Audit Schedule

SYNOPSIS
    gcloud alpha audit-manager audit-schedules update
        (AUDIT_SCHEDULE
          : --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)
        --state=STATE [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud audit-manager audit-schedules create` | `--audit-schedule-id=AUDIT_SCHEDULE_ID` | REQUIRED FLAGS | ID to use for the audit schedule. |
| `gcloud audit-manager audit-schedules create` | `--compliance-framework=COMPLIANCE_FRAMEWORK` | REQUIRED FLAGS | Compliance Framework against which the Report must be generated. |
| `gcloud audit-manager audit-schedules create` | `--frequency=FREQUENCY` | REQUIRED FLAGS | Frequency of audit runs. |
| `gcloud audit-manager audit-schedules create` | `--gcs-uri=GCS_URI` | REQUIRED FLAGS | Destination Cloud storage bucket where report and evidence must be uploaded. |
| `gcloud audit-manager audit-schedules create` | `--location=LOCATION` | REQUIRED FLAGS | The location where the audit schedule should be created. |
| `gcloud audit-manager audit-schedules create` | `--report-format=REPORT_FORMAT` | REQUIRED FLAGS | The format in which the audit report should be created. |
| `gcloud audit-manager audit-schedules create` | `--start-time=START_TIME` | REQUIRED FLAGS | Date and time when the first audit run is triggered in RFC 3339 format. |
| `gcloud audit-manager audit-schedules create` | `--folder=FOLDER` | REQUIRED FLAGS | Folder Id for which to create audit schedule |
| `gcloud audit-manager audit-schedules create` | `--organization=ORGANIZATION` | REQUIRED FLAGS | Organization Id for which to create audit schedule |
| `gcloud audit-manager audit-schedules create` | `--project=PROJECT` | REQUIRED FLAGS | Project Id for which to create audit schedule |
| `gcloud audit-manager audit-schedules create` | `--display-name=DISPLAY_NAME` | OPTIONAL FLAGS | Display name for the audit schedule. |
| `gcloud audit-manager audit-schedules create` | `--end-time=END_TIME` | OPTIONAL FLAGS | Date and time that the schedule stops in RFC 3339 format. |
| `gcloud audit-manager audit-schedules create` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud audit-manager audit-schedules create` | `--parameter-overrides=[PARAMETER_OVERRIDES,...]` | OPTIONAL FLAGS | Overrides for the parameters of parameterized cloud controls, applied when the audit runs. |
| `gcloud audit-manager audit-schedules create` | `--report-export-formats=[REPORT_EXPORT_FORMAT,...]` | OPTIONAL FLAGS | Additional formats in which to export the audit report, in addition to the ODF report. |
| `gcloud audit-manager audit-schedules create` | `--time-zone=TIME_ZONE` | OPTIONAL FLAGS | Time zone for the audit schedule in IANA format (e.g. America/New\_York). |
| `gcloud audit-manager audit-schedules describe` | `AUDIT_SCHEDULE` | POSITIONAL ARGUMENTS | ID of the audit\_schedule or fully qualified identifier for the audit\_schedule. |
| `gcloud audit-manager audit-schedules describe` | `--folder=FOLDER` | POSITIONAL ARGUMENTS | The folder for the audit\_schedule. |
| `gcloud audit-manager audit-schedules describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location for the audit\_schedule. |
| `gcloud audit-manager audit-schedules describe` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The organization for the audit\_schedule. |
| `gcloud audit-manager audit-schedules describe` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud audit-manager audit-schedules list` | `--location=LOCATION` | REQUIRED FLAGS | The location where audit schedules should be listed. |
| `gcloud audit-manager audit-schedules list` | `--folder=FOLDER` | REQUIRED FLAGS | Folder Id for which to list audit schedules |
| `gcloud audit-manager audit-schedules list` | `--organization=ORGANIZATION` | REQUIRED FLAGS | Organization Id for which to list audit schedules |
| `gcloud audit-manager audit-schedules list` | `--project=PROJECT` | REQUIRED FLAGS | Project Id for which to list audit schedules |
| `gcloud audit-manager audit-schedules list` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud audit-manager audit-schedules list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud audit-manager audit-schedules list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud audit-manager audit-schedules list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud audit-manager audit-schedules list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud audit-manager audit-schedules list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud audit-manager audit-schedules update` | `AUDIT_SCHEDULE` | POSITIONAL ARGUMENTS | ID of the audit\_schedule or fully qualified identifier for the audit\_schedule. |
| `gcloud audit-manager audit-schedules update` | `--folder=FOLDER` | POSITIONAL ARGUMENTS | The folder for the audit\_schedule. |
| `gcloud audit-manager audit-schedules update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location for the audit\_schedule. |
| `gcloud audit-manager audit-schedules update` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The organization for the audit\_schedule. |
| `gcloud audit-manager audit-schedules update` | `--state=STATE` | REQUIRED FLAGS | State to update the audit schedule to. |
| `gcloud audit-manager audit-schedules update` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (placeholders for existing resources): the `describe` and `update` examples in `gcloud help` name an existing audit schedule by a full resource name with a fixed project number (`projects/123/...`), or by a short ID with `--project=123`; the examples here write the project and schedule ID as placeholders (`PROJECT_ID`, `AUDIT_SCHEDULE_ID`). The full resource name carries the project, so no `--project` flag is added to those examples; the examples that use flags have `--project=PROJECT_ID`. Replace the placeholders with your values, and check the target first with the `describe` command, with the same project, location and ID as the change.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/audit-manager/audit-schedules (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
