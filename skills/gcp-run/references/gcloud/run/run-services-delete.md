---
source: https://docs.cloud.google.com/sdk/gcloud/reference/run/services/delete
---

# gcloud run services delete

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud run services delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud run services delete - delete a service

SYNOPSIS
    gcloud run services delete (SERVICE : --namespace=NAMESPACE) [--[no-]async]
        [--endpoint-mode=ENDPOINT_MODE] [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a service.

EXAMPLES
    To delete a service:

        $ gcloud run services delete <service-name> \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Service resource - Service to delete. The arguments in this group can be
     used to specify the attributes of this resource.

     This must be specified.

       SERVICE
          ID of the service or fully qualified identifier for the service.

          To set the service attribute:
          + provide the argument SERVICE on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --namespace=NAMESPACE
          Specific to Cloud Run for Anthos: Kubernetes namespace for the
          service.

          To set the namespace attribute:
          + provide the argument SERVICE on the command line with a fully
            specified name;
          + provide the argument --namespace on the command line;
          + set the property run/namespace;
          + For Cloud Run on Kubernetes Engine, defaults to "default".
            Otherwise, defaults to project ID.;
          + provide the argument project on the command line;
          + set the property core/project.

FLAGS
     --[no-]async
        Return immediately, without waiting for the operation in progress to
        complete. Defaults to --no-async. Use --async to enable and --no-async
        to disable.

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

     --region=REGION
        Region in which the resource can be found. Alternatively, set the
        property [run/region].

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
    These variants are also available:

        $ gcloud alpha run services delete

        $ gcloud beta run services delete
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud run services delete SERVICE_ID \
    --project=PROJECT_ID
```

### gcloud beta run services delete

```text
NAME
    gcloud beta run services delete - delete a service

SYNOPSIS
    gcloud beta run services delete (SERVICE : --namespace=NAMESPACE)
        [--[no-]async] [--dry-run] [--endpoint-mode=ENDPOINT_MODE]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha run services delete

```text
NAME
    gcloud alpha run services delete - delete a service

SYNOPSIS
    gcloud alpha run services delete (SERVICE : --namespace=NAMESPACE)
        [--[no-]async] [--dry-run] [--endpoint-mode=ENDPOINT_MODE]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud run services delete` | `SERVICE` | POSITIONAL ARGUMENTS | ID of the service or fully qualified identifier for the service. |
| `gcloud run services delete` | `--namespace=NAMESPACE` | POSITIONAL ARGUMENTS | Specific to Cloud Run for Anthos: Kubernetes namespace for the service. |
| `gcloud run services delete` | `--[no-]async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud run services delete` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud run services delete` | `--region=REGION` | FLAGS | Region in which the resource can be found. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`SERVICE_ID`), also in their descriptions.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `<service-name>` placeholder is a shell redirection when pasted into bash, and gcloud validates Cloud Run resource names and rejects upper-case ones such as `SERVICE_NAME` ("Invalid resource name [SERVICE_NAME]. The name must use only lowercase alphanumeric characters and dashes"); the runnable form uses the placeholder `SERVICE_ID` instead, which you replace with your own lowercase service ID before running it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/run/services/delete (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
