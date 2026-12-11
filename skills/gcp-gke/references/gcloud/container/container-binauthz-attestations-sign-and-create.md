---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/container/binauthz/attestations/sign-and-create
---

# gcloud container binauthz attestations sign-and-create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta container binauthz attestations sign-and-create

Adapted (not in the official docs): in this help text, example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta container binauthz attestations sign-and-create - sign and
        create a Binary Authorization Attestation using a Cloud KMS key

SYNOPSIS
    gcloud beta container binauthz attestations sign-and-create
        --artifact-url=ARTIFACT_URL
        (--keyversion=KEYVERSION : --keyversion-key=KEYVERSION_KEY
          --keyversion-keyring=KEYVERSION_KEYRING
          --keyversion-location=KEYVERSION_LOCATION
          --keyversion-project=KEYVERSION_PROJECT)
        [--dsse-type=DSSE_TYPE;
          default="application/vnd.dev.cosign.simplesigning.v1+json"]
        [--pae-encode-payload]
        [--public-key-id-override=PUBLIC_KEY_ID_OVERRIDE]
        [[--note=NOTE : --note-project=NOTE_PROJECT]
          | --validate [--attestor=ATTESTOR
          : --attestor-project=ATTESTOR_PROJECT]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To sign and create an attestation in the project "my_proj" as the attestor
    with resource path "projects/foo/attestors/bar" with the key
    "projects/foo/locations/us-west1/keyRings/aring/cryptoKeys/akey/cryptoKeyVersions/1",
    run:

        $ gcloud beta container binauthz attestations sign-and-create \
          --project=my_proj \
          --artifact-url='gcr.io/example-project/example-image@sha256:abcd' --attestor=projects/foo/attestors/bar --keyversion-project=foo \
            --keyversion-location=us-west1 --keyversion-keyring=aring \
            --keyversion-key=akey --keyversion=1

    To sign and create an attestation in the project "my_proj" in note "bar"
    with the key
    "projects/foo/locations/us-west1/keyRings/aring/cryptoKeys/akey/cryptoKeyVersions/1",
    run:

        $ gcloud beta container binauthz attestations sign-and-create \
          --project=my_proj \
          --artifact-url='gcr.io/example-project/example-image@sha256:abcd' --note=projects/my_proj/notes/bar --keyversion-project=foo \
            --keyversion-location=us-west1 --keyversion-keyring=aring \
            --keyversion-key=akey --keyversion=1
```

### gcloud alpha container binauthz attestations sign-and-create

```text
NAME
    gcloud alpha container binauthz attestations sign-and-create - sign and
        create a Binary Authorization Attestation using a Cloud KMS key

SYNOPSIS
    gcloud alpha container binauthz attestations sign-and-create
        --artifact-url=ARTIFACT_URL
        (--keyversion=KEYVERSION : --keyversion-key=KEYVERSION_KEY
          --keyversion-keyring=KEYVERSION_KEYRING
          --keyversion-location=KEYVERSION_LOCATION
          --keyversion-project=KEYVERSION_PROJECT)
        [--dsse-type=DSSE_TYPE;
          default="application/vnd.dev.cosign.simplesigning.v1+json"]
        [--pae-encode-payload]
        [--public-key-id-override=PUBLIC_KEY_ID_OVERRIDE]
        [[--note=NOTE : --note-project=NOTE_PROJECT]
          | --validate [--attestor=ATTESTOR
          : --attestor-project=ATTESTOR_PROJECT]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta container binauthz attestations sign-and-create` | `--artifact-url=ARTIFACT_URL` | REQUIRED FLAGS | Container URL. |
| `gcloud beta container binauthz attestations sign-and-create` | `--keyversion=KEYVERSION` | REQUIRED FLAGS | ID of the CryptoKeyVersion or fully qualified identifier for the CryptoKeyVersion. |
| `gcloud beta container binauthz attestations sign-and-create` | `--keyversion-key=KEYVERSION_KEY` | REQUIRED FLAGS | The key of the CryptoKeyVersion. |
| `gcloud beta container binauthz attestations sign-and-create` | `--keyversion-keyring=KEYVERSION_KEYRING` | REQUIRED FLAGS | The keyring of the CryptoKeyVersion. |
| `gcloud beta container binauthz attestations sign-and-create` | `--keyversion-location=KEYVERSION_LOCATION` | REQUIRED FLAGS | The location of the CryptoKeyVersion. |
| `gcloud beta container binauthz attestations sign-and-create` | `--keyversion-project=KEYVERSION_PROJECT` | REQUIRED FLAGS | Project ID of the Google Cloud project for the CryptoKeyVersion. |
| `gcloud beta container binauthz attestations sign-and-create` | `--dsse-type=DSSE_TYPE` | OPTIONAL FLAGS | DSSE type used for pae encoding. Default: "application/vnd.dev.cosign.simplesigning.v1+json". |
| `gcloud beta container binauthz attestations sign-and-create` | `--pae-encode-payload` | OPTIONAL FLAGS | Whether to pae-encode the payload before signing. |
| `gcloud beta container binauthz attestations sign-and-create` | `--public-key-id-override=PUBLIC_KEY_ID_OVERRIDE` | OPTIONAL FLAGS | If provided, the ID of the public key that will be used to verify the Attestation instead of the default generated one. |
| `gcloud beta container binauthz attestations sign-and-create` | `--note=NOTE` | OPTIONAL FLAGS | ID of the note or fully qualified identifier for the note. |
| `gcloud beta container binauthz attestations sign-and-create` | `--note-project=NOTE_PROJECT` | OPTIONAL FLAGS | The Container Analysis project for the note. |
| `gcloud beta container binauthz attestations sign-and-create` | `--validate` | OPTIONAL FLAGS | Whether to validate that the Attestation can be verified by the provided Attestor. |
| `gcloud beta container binauthz attestations sign-and-create` | `--attestor=ATTESTOR` | OPTIONAL FLAGS | ID of the attestor or fully qualified identifier for the attestor. |
| `gcloud beta container binauthz attestations sign-and-create` | `--attestor-project=ATTESTOR_PROJECT` | OPTIONAL FLAGS | Project ID of the Google Cloud project for the attestor. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/container/binauthz/attestations/sign-and-create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
