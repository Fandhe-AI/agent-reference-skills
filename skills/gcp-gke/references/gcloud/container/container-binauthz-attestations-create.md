---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/binauthz/attestations/create
---

# gcloud container binauthz attestations create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud container binauthz attestations create

Adapted (not in the official docs): in this help text, example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container binauthz attestations create - create a Binary
        Authorization attestation

SYNOPSIS
    gcloud container binauthz attestations create --artifact-url=ARTIFACT_URL
        --public-key-id=PUBLIC_KEY_ID --signature-file=SIGNATURE_FILE
        [--payload-file=PAYLOAD_FILE]
        [[--note=NOTE : --note-project=NOTE_PROJECT]
          | --validate [--attestor=ATTESTOR
          : --attestor-project=ATTESTOR_PROJECT]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command creates a Binary Authorization attestation for your project.
    The attestation is created for the specified artifact (e.g. a gcr.io
    container URL), associate with the specified attestor, and stored under the
    specified project.

EXAMPLES
    To create an attestation in the project "my_proj" as the attestor with
    resource path "projects/foo/attestors/bar", run:

        $ gcloud container binauthz attestations create --project=my_proj \
          --artifact-url='gcr.io/example-project/example-image@sha256:abcd' --attestor=projects/foo/attestors/bar \
            --signature-file=signed_artifact_attestation.pgp.sig \
            --public-key-id=AAAA0000000000000000FFFFFFFFFFFFFFFFFFFF

    To create an attestation in the project "my_proj" in note
    "projects/foo/notes/bar", run:

        $ gcloud container binauthz attestations create --project=my_proj \
          --artifact-url='gcr.io/example-project/example-image@sha256:abcd' --note=projects/foo/notes/bar \
            --signature-file=signed_artifact_attestation.pgp.sig \
            --public-key-id=AAAA0000000000000000FFFFFFFFFFFFFFFFFFFF

REQUIRED FLAGS
     --artifact-url=ARTIFACT_URL
        Container URL. May be in the gcr.io/repository/image format, or may
        optionally contain the http or https scheme

     --public-key-id=PUBLIC_KEY_ID
        The ID of the public key that will be used to verify the signature of
        the created Attestation. This ID must match the one found on the
        Attestor resource(s) which will verify this Attestation.

        For PGP keys, this must be the version 4, full 160-bit fingerprint,
        expressed as a 40 character hexadecimal string. See
        https://tools.ietf.org/html/rfc4880#section-12.2 for details.

     --signature-file=SIGNATURE_FILE
        Path to file containing the signature to store, or - to read signature
        from stdin.

OPTIONAL FLAGS
     --payload-file=PAYLOAD_FILE
        Path to file containing the payload over which the signature was
        calculated.

        This defaults to the output of the standard payload command:

            $ gcloud container binauthz create-signature-payload

        NOTE: If you sign a payload with e.g. different whitespace or
        formatting, you must explicitly provide the payload content via this
        flag.

     At most one of these can be specified:

       Note resource - The Container Analysis Note which will be used to host
       the created attestation. In order to successfully attach the
       attestation, the active gcloud account (core/account) must have the
       containeranalysis.notes.attachOccurrence permission for the Note
       (usually via the containeranalysis.notes.attacher role). The arguments
       in this group can be used to specify the attributes of this resource.

       --note=NOTE
          ID of the note or fully qualified identifier for the note.

          To set the note attribute:
          + provide the argument --note on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --note-project=NOTE_PROJECT
          The Container Analysis project for the note.

          To set the project attribute:
          + provide the argument --note on the command line with a fully
            specified name;
          + provide the argument --note-project on the command line.

       --validate
          Whether to validate that the Attestation can be verified by the
          provided Attestor.

       Attestor resource - The Attestor whose Container Analysis Note will be
       used to host the created attestation. In order to successfully attach
       the attestation, the active gcloud account (core/account) must be able
       to read this attestor and must have the
       containeranalysis.notes.attachOccurrence permission for the Attestor's
       underlying Note resource (usually via the
       containeranalysis.notes.attacher role). The arguments in this group can
       be used to specify the attributes of this resource.

       --attestor=ATTESTOR
          ID of the attestor or fully qualified identifier for the attestor.

          To set the name attribute:
          + provide the argument --attestor on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --attestor-project=ATTESTOR_PROJECT
          Project ID of the Google Cloud project for the attestor.

          To set the project attribute:
          + provide the argument --attestor on the command line with a fully
            specified name;
          + provide the argument --attestor-project on the command line;
          + provide the argument --project on the command line;
          + set the property core/project.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container binauthz attestations create

        $ gcloud beta container binauthz attestations create
```

### gcloud beta container binauthz attestations create

```text
NAME
    gcloud beta container binauthz attestations create - create a Binary
        Authorization attestation

SYNOPSIS
    gcloud beta container binauthz attestations create
        --artifact-url=ARTIFACT_URL --public-key-id=PUBLIC_KEY_ID
        --signature-file=SIGNATURE_FILE [--payload-file=PAYLOAD_FILE]
        [[--note=NOTE : --note-project=NOTE_PROJECT]
          | --validate [--attestor=ATTESTOR
          : --attestor-project=ATTESTOR_PROJECT]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container binauthz attestations create

```text
NAME
    gcloud alpha container binauthz attestations create - create a Binary
        Authorization attestation

SYNOPSIS
    gcloud alpha container binauthz attestations create
        --artifact-url=ARTIFACT_URL --public-key-id=PUBLIC_KEY_ID
        --signature-file=SIGNATURE_FILE [--payload-file=PAYLOAD_FILE]
        [[--note=NOTE : --note-project=NOTE_PROJECT]
          | --validate [--attestor=ATTESTOR
          : --attestor-project=ATTESTOR_PROJECT]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud container binauthz attestations create` | `--artifact-url=ARTIFACT_URL` | REQUIRED FLAGS | Container URL. |
| `gcloud container binauthz attestations create` | `--public-key-id=PUBLIC_KEY_ID` | REQUIRED FLAGS | The ID of the public key that will be used to verify the signature of the created Attestation. |
| `gcloud container binauthz attestations create` | `--signature-file=SIGNATURE_FILE` | REQUIRED FLAGS | Path to file containing the signature to store, or - to read signature from stdin. |
| `gcloud container binauthz attestations create` | `--payload-file=PAYLOAD_FILE` | OPTIONAL FLAGS | Path to file containing the payload over which the signature was calculated. |
| `gcloud container binauthz attestations create` | `--note=NOTE` | OPTIONAL FLAGS | ID of the note or fully qualified identifier for the note. |
| `gcloud container binauthz attestations create` | `--note-project=NOTE_PROJECT` | OPTIONAL FLAGS | The Container Analysis project for the note. |
| `gcloud container binauthz attestations create` | `--validate` | OPTIONAL FLAGS | Whether to validate that the Attestation can be verified by the provided Attestor. |
| `gcloud container binauthz attestations create` | `--attestor=ATTESTOR` | OPTIONAL FLAGS | ID of the attestor or fully qualified identifier for the attestor. |
| `gcloud container binauthz attestations create` | `--attestor-project=ATTESTOR_PROJECT` | OPTIONAL FLAGS | Project ID of the Google Cloud project for the attestor. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/binauthz/attestations/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
