---
source: https://docs.cloud.google.com/sdk/gcloud/reference/functions/add-invoker-policy-binding
---

# gcloud functions add-invoker-policy-binding

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud functions add-invoker-policy-binding

Adapted (not in the official docs): in this help text, the email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud functions add-invoker-policy-binding - adds an invoker binding to
        the IAM policy of a Google Cloud Function

SYNOPSIS
    gcloud functions add-invoker-policy-binding (NAME : --region=REGION)
        --member=PRINCIPAL [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Adds an invoker role IAM policy binding that allows the specified member to
    invoke the specified function.

    For Cloud Functions (1st gen), this adds the Cloud Functions Invoker
    binding to the IAM policy of the specified function.

    For Cloud Functions (2nd gen), this adds the Cloud Run Invoker binding to
    the IAM policy of the specified function's underlying Cloud Run service.

EXAMPLES
    To add the invoker role policy binding for FUNCTION-1 for member MEMBER-1
    run:

        $ gcloud functions add-invoker-policy-binding FUNCTION-1 \
            --member=MEMBER-1

POSITIONAL ARGUMENTS
     Function resource - The Cloud Function name to add the invoker binding to.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument NAME on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NAME
          ID of the function or fully qualified identifier for the function.

          To set the function attribute:
          + provide the argument NAME on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          The Cloud region for the function. Overrides the default
          functions/region property value for this command invocation.

          To set the region attribute:
          + provide the argument NAME on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property functions/region.

REQUIRED FLAGS
     --member=PRINCIPAL
        The principal to add to the IAM policy. Should be of the form
        user|group|serviceAccount:email or domain:domain.

        Examples: user:test-user@example.com, group:admins@example.com,
        serviceAccount:SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com, or
        domain:example.com.

        Some resources also accept the following special values:
        * allUsers - Special identifier that represents anyone who is on the
          internet, with or without a Google account.
        * allAuthenticatedUsers - Special identifier that represents anyone
          who is authenticated with a Google account or a service account.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha functions add-invoker-policy-binding

        $ gcloud beta functions add-invoker-policy-binding
```

### gcloud beta functions add-invoker-policy-binding

```text
NAME
    gcloud beta functions add-invoker-policy-binding - adds an invoker binding
        to the IAM policy of a Google Cloud Function

SYNOPSIS
    gcloud beta functions add-invoker-policy-binding (NAME : --region=REGION)
        --member=PRINCIPAL [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha functions add-invoker-policy-binding

```text
NAME
    gcloud alpha functions add-invoker-policy-binding - add an invoker binding
        to the IAM policy of a Google Cloud Function

SYNOPSIS
    gcloud alpha functions add-invoker-policy-binding (NAME : --region=REGION)
        --member=PRINCIPAL [GCLOUD_WIDE_FLAG ...]
```

## Notes

- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `test-user@gmail.com`, `test123@example.domain.com`, `domain:example.domain.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `test-user@example.com` for `test-user@gmail.com`, `SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com` for `test123@example.domain.com`, `domain:example.com` for `domain:example.domain.com`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/functions/add-invoker-policy-binding (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
