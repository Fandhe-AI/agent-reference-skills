---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/target-https-proxies/set-quic-override
---

# gcloud compute target-https-proxies set-quic-override

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute target-https-proxies set-quic-override

Adapted (not in the official docs): in this help text, the `set-quic-override` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`TARGET_HTTPS_PROXY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute target-https-proxies set-quic-override - set the QUIC
        override policy for a Compute Engine target HTTPS proxy

SYNOPSIS
    gcloud compute target-https-proxies set-quic-override TARGET_HTTPS_PROXY
        --quic-override=QUIC_OVERRIDE [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Sets the QUIC override policy for the given target HTTPS proxy.

EXAMPLES
    To set the QUIC override policy to ENABLE for TARGET_HTTPS_PROXY_ID, run:

        $ gcloud compute target-https-proxies set-quic-override \
            TARGET_HTTPS_PROXY_ID --quic-override=ENABLE \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Target HTTPS proxy resource - The target HTTPS proxy to set the QUIC
     override for. This represents a Cloud resource. (NOTE) Some attributes are
     not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument target_https_proxy on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TARGET_HTTPS_PROXY
          ID of the target HTTPS proxy or fully qualified identifier for the
          target HTTPS proxy.

          To set the target_https_proxy attribute:
          + provide the argument target_https_proxy on the command line.

REQUIRED FLAGS
     --quic-override=QUIC_OVERRIDE
        QUIC policy for the TargetHttpsProxy resource. QUIC_OVERRIDE must be
        one of:

         disable
            The load balancer will not attempt to negotiate QUIC with clients.
         enable
            The load balancer will attempt to negotiate QUIC with clients.
         none
            No overrides to the default QUIC policy.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the compute/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/compute/

NOTES
    These variants are also available:

        $ gcloud alpha compute target-https-proxies set-quic-override

        $ gcloud beta compute target-https-proxies set-quic-override
```

### gcloud beta compute target-https-proxies set-quic-override

```text
NAME
    gcloud beta compute target-https-proxies set-quic-override - set the QUIC
        override policy for a Compute Engine target HTTPS proxy

SYNOPSIS
    gcloud beta compute target-https-proxies set-quic-override
        TARGET_HTTPS_PROXY --quic-override=QUIC_OVERRIDE [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute target-https-proxies set-quic-override

```text
NAME
    gcloud alpha compute target-https-proxies set-quic-override - set the QUIC
        override policy for a Compute Engine target HTTPS proxy

SYNOPSIS
    gcloud alpha compute target-https-proxies set-quic-override
        TARGET_HTTPS_PROXY --quic-override=QUIC_OVERRIDE [--async]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute target-https-proxies set-quic-override` | `TARGET_HTTPS_PROXY` | POSITIONAL ARGUMENTS | ID of the target HTTPS proxy or fully qualified identifier for the target HTTPS proxy. |
| `gcloud compute target-https-proxies set-quic-override` | `--quic-override=QUIC_OVERRIDE` | REQUIRED FLAGS | QUIC policy for the TargetHttpsProxy resource. |
| `gcloud compute target-https-proxies set-quic-override` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `set-quic-override` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`TARGET_HTTPS_PROXY_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/target-https-proxies/set-quic-override (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
