---
source: https://docs.cloud.google.com/sdk/gcloud/reference/workstations/set-iam-policy
---

# gcloud workstations set-iam-policy

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud workstations set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud workstations set-iam-policy - set the IAM policy for a workstation

SYNOPSIS
    gcloud workstations set-iam-policy
        (WORKSTATION : --cluster=CLUSTER --config=CONFIG --region=REGION)
        POLICY_FILE [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Sets the IAM policy for the given workstation as defined in a JSON or YAML
    file.

EXAMPLES
    See https://cloud.google.com/iam/docs/managing-policies for details of the
    policy file format and contents.

POSITIONAL ARGUMENTS
     Workstation resource - The workstation for which to display the IAM
     policy. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument workstation on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       WORKSTATION
          ID of the workstation or fully qualified identifier for the
          workstation.

          To set the workstation attribute:
          + provide the argument workstation on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --cluster=CLUSTER
          The name of the cluster containing the workstation.

          To set the cluster attribute:
          + provide the argument workstation on the command line with a fully
            specified name;
          + provide the argument --cluster on the command line;
          + set the property workstations/cluster.

       --config=CONFIG
          The name of the config containing the workstation.

          To set the config attribute:
          + provide the argument workstation on the command line with a fully
            specified name;
          + provide the argument --config on the command line;
          + set the property workstations/config.

       --region=REGION
          The name of the region of the workstation.

          To set the region attribute:
          + provide the argument workstation on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property workstations/region.

     POLICY_FILE
        Path to a local JSON or YAML formatted file containing a valid policy.

        The output of the get-iam-policy command is a valid file, as is any
        JSON or YAML file conforming to the structure of a Policy
        (https://cloud.google.com/iam/reference/rest/v1/Policy).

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

API REFERENCE
    This command uses the workstations/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/workstations

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    These variants are also available:

        $ gcloud alpha workstations set-iam-policy

        $ gcloud beta workstations set-iam-policy
```

### gcloud beta workstations set-iam-policy

```text
NAME
    gcloud beta workstations set-iam-policy - set the IAM policy for a
        workstation

SYNOPSIS
    gcloud beta workstations set-iam-policy
        (WORKSTATION : --cluster=CLUSTER --config=CONFIG --region=REGION)
        POLICY_FILE [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha workstations set-iam-policy

```text
NAME
    gcloud alpha workstations set-iam-policy - set the IAM policy for a
        workstation

SYNOPSIS
    gcloud alpha workstations set-iam-policy
        (WORKSTATION : --cluster=CLUSTER --config=CONFIG --region=REGION)
        POLICY_FILE [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

## Notes

- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To see the current policy, use the `get-iam-policy` command of the same group where it exists. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`.
- Text taken verbatim (except the examples marked Adapted (see the Removed line above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Removed line above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/workstations/set-iam-policy (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
