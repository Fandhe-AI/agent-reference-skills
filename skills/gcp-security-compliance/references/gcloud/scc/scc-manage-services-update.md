---
source: https://docs.cloud.google.com/sdk/gcloud/reference/scc/manage/services/update
---

# gcloud scc manage services update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud scc manage services update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud scc manage services update - update a Security Command Center
        service

SYNOPSIS
    gcloud scc manage services update SERVICE_NAME
        (--enablement-state=ENABLEMENT_STATE --module-config-file=PATH_TO_FILE)
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID | --parent=PARENT
          | --project=PROJECT_ID_OR_NUMBER) [--validate-only]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update the enablement state of the Security Center service and its
    corresponding modules for the specified folder, project or organization.

EXAMPLES
    To update a Security Center Service with name sha for organization 123,
    run:

        $ gcloud scc manage services update sha \
          --organization=organizations/123 --enablement-state="ENABLED" \
          --project=PROJECT_ID

    To update a Security Center Service with name sha and its modules for
    organization 123, run:

        $ gcloud scc manage services update sha \
          --organization=organizations/123 --enablement-state="ENABLED" \
          --module-config-file=module_config.yaml \
          --project=PROJECT_ID

    To validate an update of Security Center Service with name sha and its
    modules for organization 123, run:

        $ gcloud scc manage services update sha \
          --organization=organizations/123 --enablement-state="ENABLED" \
          --module-config-file=module_config.yaml --validate-only \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     SERVICE_NAME
        The service name, provided either in lowercase hyphenated form (e.g.
        security-health-analytics), or in abbreviated form (e.g. sha) if
        applicable.

        The list of supported services is:

        * security-health-analytics (can be abbreviated as sha)

        * event-threat-detection (can be abbreviated as etd)

        * container-threat-detection (can be abbreviated as ctd)

        * vm-threat-detection (can be abbreviated as vmtd)

        * web-security-scanner (can be abbreviated as wss)

        * vm-threat-detection-aws (can be abbreviated as vmtd-aws)

        * cloud-run-threat-detection (can be abbreviated as crtd)

        * external-exposure (can be abbreviated as ee)

        * vm-manager (can be abbreviated as vmm)

        * ec2-vulnerability-assessment (can be abbreviated as ec2-va)

        * gce-vulnerability-assessment (can be abbreviated as gce-va)

        * azure-vulnerability-assessment (can be abbreviated as azure-va)

        * notebook-security-scanner (can be abbreviated as nss)

        * agent-engine-threat-detection (can be abbreviated as aetd)

REQUIRED FLAGS
     At least one of these must be specified:

       --enablement-state=ENABLEMENT_STATE
          Sets the enablement state of the Security Center service. Valid
          options are ENABLED, DISABLED, OR INHERITED. The INHERITED state is
          only valid when setting the enablement state at the project or folder
          level.

       --module-config-file=PATH_TO_FILE
          Path to a JSON or YAML file that contains the module config to set
          for the given module and service.

          The file should contain a map where keys are module names (e.g.,
          "DISK_CMEK_DISABLED") and values are objects with an
          "intended_enablement_state" field. Valid states are "ENABLED",
          "DISABLED", or "INHERITED".

          To find the available module names for a specific service and
          resource, use the gcloud scc manage services describe <SERVICE_NAME>
          --parent=<RESOURCE> command and look for the keys in the "modules"
          section of the output.

          Example YAML format:

              DISK_CMEK_DISABLED:
                intended_enablement_state: DISABLED
              SQL_WEAK_ROOT_PASSWORD:
                intended_enablement_state: ENABLED

          Example JSON format:

              {
                "DISK_CMEK_DISABLED": {
                  "intended_enablement_state": "DISABLED"
                },
                "SQL_WEAK_ROOT_PASSWORD": {
                  "intended_enablement_state": "ENABLED"
                }
              }
          .

          Use a full or relative path to a local file containing the value of
          module_config_file.

     Exactly one of these must be specified:

       --folder=FOLDER_ID
          Folder associated with the custom module.

       --organization=ORGANIZATION_ID
          Organization associated with the custom module.

       --parent=PARENT
          Parent associated with the custom module. Can be one of
          organizations/<id>, projects/<id or name>, folders/<id>

       --project=PROJECT_ID_OR_NUMBER
          Project associated with the custom module.

OPTIONAL FLAGS
     --validate-only
        If present, the request is validated (including IAM checks) but no
        action is taken.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha scc manage services update
```

### gcloud alpha scc manage services update

```text
NAME
    gcloud alpha scc manage services update - update a Security Command Center
        service

SYNOPSIS
    gcloud alpha scc manage services update SERVICE_NAME
        (--enablement-state=ENABLEMENT_STATE --module-config-file=PATH_TO_FILE)
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID | --parent=PARENT
          | --project=PROJECT_ID_OR_NUMBER) [--validate-only]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud scc manage services update` | `SERVICE_NAME` | POSITIONAL ARGUMENTS | The service name, provided either in lowercase hyphenated form (e.g. security-health-analytics), or in abbreviated form (e.g. sha) if applicable. |
| `gcloud scc manage services update` | `--enablement-state=ENABLEMENT_STATE` | REQUIRED FLAGS | Sets the enablement state of the Security Center service. |
| `gcloud scc manage services update` | `--module-config-file=PATH_TO_FILE` | REQUIRED FLAGS | Path to a JSON or YAML file that contains the module config to set for the given module and service. |
| `gcloud scc manage services update` | `--folder=FOLDER_ID` | REQUIRED FLAGS | Folder associated with the custom module. |
| `gcloud scc manage services update` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | Organization associated with the custom module. |
| `gcloud scc manage services update` | `--parent=PARENT` | REQUIRED FLAGS | Parent associated with the custom module. |
| `gcloud scc manage services update` | `--project=PROJECT_ID_OR_NUMBER` | REQUIRED FLAGS | Project associated with the custom module. |
| `gcloud scc manage services update` | `--validate-only` | OPTIONAL FLAGS | If present, the request is validated (including IAM checks) but no action is taken. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/scc/manage/services/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
