---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/ssl-policies/delete
---

# gcloud compute ssl-policies delete

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute ssl-policies delete

```text
NAME
    gcloud compute ssl-policies delete - delete Compute Engine SSL policies

SYNOPSIS
    gcloud compute ssl-policies delete SSL_POLICY [SSL_POLICY ...]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute ssl-policies delete is used to delete one or more Compute
    Engine SSL policies. SSL policies can only be deleted when no other
    resources (e.g., Target HTTPS proxies, Target SSL proxies) refer to them.

    An SSL policy specifies the server-side support for SSL features. An SSL
    policy can be attached to a TargetHttpsProxy or a TargetSslProxy. This
    affects connections between clients and the load balancer. SSL policies do
    not affect the connection between the load balancers and the backends. SSL
    policies are used by Application Load Balancers and proxy Network Load
    Balancers.

POSITIONAL ARGUMENTS
     SSL_POLICY [SSL_POLICY ...]
        Names of the SSL policies to delete.

FLAGS
     At most one of these can be specified:

       --global
          If set, the SSL policies are global.

       --region=REGION
          Region of the SSL policies to delete. Overrides the default
          compute/region property value for this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute ssl-policies delete

        $ gcloud beta compute ssl-policies delete
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud compute ssl-policies delete SSL_POLICY_ID
```

### gcloud beta compute ssl-policies delete

```text
NAME
    gcloud beta compute ssl-policies delete - delete Compute Engine SSL
        policies

SYNOPSIS
    gcloud beta compute ssl-policies delete SSL_POLICY [SSL_POLICY ...]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute ssl-policies delete

```text
NAME
    gcloud alpha compute ssl-policies delete - delete Compute Engine SSL
        policies

SYNOPSIS
    gcloud alpha compute ssl-policies delete SSL_POLICY [SSL_POLICY ...]
        [--global | --region=REGION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute ssl-policies delete` | `SSL_POLICY [SSL_POLICY ...]` | POSITIONAL ARGUMENTS | Names of the SSL policies to delete. |
| `gcloud compute ssl-policies delete` | `--global` | FLAGS | If set, the SSL policies are global. |
| `gcloud compute ssl-policies delete` | `--region=REGION` | FLAGS | Region of the SSL policies to delete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud compute ssl-policies delete` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values); optional arguments are left out. Before running `gcloud compute ssl-policies delete`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/ssl-policies/delete (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
