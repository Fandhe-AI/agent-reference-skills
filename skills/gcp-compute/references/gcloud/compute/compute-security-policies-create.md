---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/security-policies/create
---

# gcloud compute security-policies create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute security-policies create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute security-policies create - create a Compute Engine security
        policy

SYNOPSIS
    gcloud compute security-policies create NAME [--description=DESCRIPTION]
        [--file-format=FILE_FORMAT]
        [--file-name=FILE_NAME | --type=SECURITY_POLICY_TYPE]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute security-policies create is used to create security
    policies. A security policy policy is a set of rules that controls access
    to various resources.

EXAMPLES
    To create a security policy with a given type and description, run:

        $ gcloud compute security-policies create NAME_ID \
            --type=CLOUD_ARMOR_EDGE --description="policy description" \
            --project=PROJECT_ID

    To create a security from an input file, run:

        $ gcloud compute security-policies create NAME_ID \
            --file-name=my-file-name \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the security policy to create.

FLAGS
     --description=DESCRIPTION
        An optional, textual description for the security policy.

     --file-format=FILE_FORMAT
        The format of the file to create the security policy config from.
        Specify either yaml or json. Defaults to yaml if not specified. Will be
        ignored if --file-name is not specified. FILE_FORMAT must be one of:
        json, yaml.

     Creation options.

     At most one of these can be specified:

       --file-name=FILE_NAME
          The name of the JSON or YAML file to create a security policy config
          from.

       --type=SECURITY_POLICY_TYPE
          The type indicates the intended use of the security policy.
          SECURITY_POLICY_TYPE must be one of: CLOUD_ARMOR, CLOUD_ARMOR_EDGE,
          CLOUD_ARMOR_NETWORK.

     At most one of these can be specified:

       --global
          If set, the security policy is global.

       --region=REGION
          Region of the security policy to create. Overrides the default
          compute/region property value for this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute security-policies create

        $ gcloud beta compute security-policies create
```

### gcloud beta compute security-policies create

```text
NAME
    gcloud beta compute security-policies create - create a Compute Engine
        security policy

SYNOPSIS
    gcloud beta compute security-policies create NAME
        [--description=DESCRIPTION] [--file-format=FILE_FORMAT]
        [--file-name=FILE_NAME | --type=SECURITY_POLICY_TYPE]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute security-policies create

```text
NAME
    gcloud alpha compute security-policies create - create a Compute Engine
        security policy

SYNOPSIS
    gcloud alpha compute security-policies create NAME
        [--description=DESCRIPTION] [--file-format=FILE_FORMAT]
        [--file-name=FILE_NAME | --type=SECURITY_POLICY_TYPE]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute security-policies create` | `NAME` | POSITIONAL ARGUMENTS | Name of the security policy to create. |
| `gcloud compute security-policies create` | `--description=DESCRIPTION` | FLAGS | An optional, textual description for the security policy. |
| `gcloud compute security-policies create` | `--file-format=FILE_FORMAT` | FLAGS | The format of the file to create the security policy config from. |
| `gcloud compute security-policies create` | `--file-name=FILE_NAME` | FLAGS | The name of the JSON or YAML file to create a security policy config from. |
| `gcloud compute security-policies create` | `--type=SECURITY_POLICY_TYPE` | FLAGS | The type indicates the intended use of the security policy. |
| `gcloud compute security-policies create` | `--global` | FLAGS | If set, the security policy is global. |
| `gcloud compute security-policies create` | `--region=REGION` | FLAGS | Region of the security policy to create. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; the name that a `create` example gives to the new resource is also written as a placeholder) are written as placeholders (`NAME_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/security-policies/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
