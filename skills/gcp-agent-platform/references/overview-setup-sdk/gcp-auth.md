---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/gcp-auth
---

# Set up application default credentials for Gemini

To use Gemini on Agent Platform, authenticate with a Google Cloud API key or with application default credentials (ADC). The source recommends an API key for testing and ADC for production. Before you begin: select a project, enable billing, enable the Agent Platform API, and install the gcloud CLI.

## Signature / Usage

### Local shell

If you're using a local shell, create local authentication credentials for your user account (not needed in Cloud Shell):

```bash
gcloud auth application-default login
```

### Set up ADC with the helper script

Adapted (not in the official docs): the source runs `bash <(curl -sSL ...)`; here the script is downloaded with `-f` (`-q` skips `.curlrc`) into a new temporary directory and shown, and `ADC_SCRIPT` is set only if both succeed (Notes).

```bash
unset ADC_SCRIPT
ADC_DIR="$(mktemp -d)" &&
curl -q -fsSL -o "$ADC_DIR/setup_adc.sh" https://storage.googleapis.com/cloud-samples-data/adc/setup_adc.sh &&
cat "$ADC_DIR/setup_adc.sh" &&
ADC_SCRIPT="$ADC_DIR/setup_adc.sh"
```

Review the script, and continue only if it is what you expect (not in the official docs).

Adapted (not in the official docs): the reviewed file is run as a separate step; `:?` stops if `ADC_SCRIPT` is unset.

```bash
bash "${ADC_SCRIPT:?}"
```

## Notes

- If an authentication error is returned and you use an external identity provider (IdP), confirm that you have signed in to the gcloud CLI with your federated identity (https://docs.cloud.google.com/iam/docs/workforce-log-in-gcloud).
- ADC can also be set up for a resource with an attached service account, containerized environments, on-premises or other clouds, and Google Cloud-based development environments: https://docs.cloud.google.com/docs/authentication/provide-credentials-adc.
- Adapted from the official docs: the source command is `bash <(curl -sSL https://storage.googleapis.com/cloud-samples-data/adc/setup_adc.sh)`, which runs a downloaded script without inspection. Here the same URL is saved with `-q -fsSL -o` (`-q` first, so `.curlrc` is not read) in a new `mktemp -d` directory and shown, and `ADC_SCRIPT` is set only after both succeed, so a partial file from a failed transfer is never run; running is a separate step.
- Next step in the source: make your first request in the API quickstart (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/express-mode/express-mode-api-quickstart). It uses an express mode API key, so to check ADC run the "quickstart with all Google Cloud capabilities" in [sdks-overview.md](./sdks-overview.md).
- The general ADC and service account topics belong to the `gcp-foundation` skill.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/gcp-auth (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [api-keys.md](./api-keys.md)
- [authentication.md](./authentication.md)
- [sdks-overview.md](./sdks-overview.md)
