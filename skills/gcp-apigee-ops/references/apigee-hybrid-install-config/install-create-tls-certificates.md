---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-create-tls-certificates
---

# Create TLS Certificates for the Apigee Hybrid Runtime Ingress Gateway

Applies to **Apigee hybrid** v1.17. This installation step creates the TLS credentials that the runtime ingress gateway needs. For a non-production trial installation the gateway can accept self-signed credentials generated with `openssl`; production needs signed certificates (a certificate and key pair or a Kubernetes secret).

## Signature / Usage

### Create the credentials directory

Helm charts cannot read files outside the chart directory, and the TLS credentials are managed with the `apigee-virtualhost` chart, so create the directory inside `$APIGEE_HELM_CHARTS_HOME/apigee-virtualhost/`.

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing. Added `-p`, so the command does not fail when the directory already exists (for example when you repeat this step for another environment group).

```bash
mkdir -p "${APIGEE_HELM_CHARTS_HOME}/apigee-virtualhost/certs/"
```

### Generate a self-signed certificate and key

The command uses the shell variables `DOMAIN` (the hostname of the environment group) and `ENV_GROUP` (the name of that environment group); see the table below. The source does not set them, so set them first; with empty values the files would be named `keystore_.key` / `keystore_.pem` and the certificate would have an empty common name:

Adapted (not in the official docs): the source does not set `DOMAIN` and `ENV_GROUP`; this step sets them. Replace `MY_DOMAIN` and `MY_ENV_GROUP` with your values.

```bash
export DOMAIN=MY_DOMAIN
export ENV_GROUP=MY_ENV_GROUP
```

Adapted (not in the official docs): the private key is written to a new mode 600 file created by `mktemp` (`KEY_TMP`) and then renamed to `keystore_${ENV_GROUP}.key`, so the key file is mode 600 even if it already existed. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
KEY_TMP="$(mktemp "${APIGEE_HELM_CHARTS_HOME}/apigee-virtualhost/certs/keystore_${ENV_GROUP}.key.XXXXXX")" && \
openssl req  -nodes -new -x509 -keyout "${KEY_TMP}" -out \
    "${APIGEE_HELM_CHARTS_HOME}/apigee-virtualhost/certs/keystore_${ENV_GROUP}.pem" -subj "/CN=${DOMAIN}" -days 3650 && \
mv -f "${KEY_TMP}" "${APIGEE_HELM_CHARTS_HOME}/apigee-virtualhost/certs/keystore_${ENV_GROUP}.key"
```

If you have additional environment groups with unique domain names, repeat this step for each environment group. You reference these groups and certificates in the cluster configuration step (Step 7: Create the overrides).

### Check the files

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
ls "${APIGEE_HELM_CHARTS_HOME}/apigee-virtualhost/certs"
```

## Options / Props

| Variable / file | Description |
|---|---|
| `DOMAIN` | The domain you provided as the hostname for the environment group you created in "Create an environment group". |
| `ENV_GROUP` | The name of the environment group where the domain is specified as a hostname. Including the environment group name in the key and keystore name avoids accidentally reusing the same domain value for multiple environment groups. |
| `keystore_ENV_GROUP.pem` or `keystore_ENV_GROUP.crt` | The self-signed TLS certificate file. |
| `keystore_ENV_GROUP.key` | The key file. |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Adapted from the official docs: `mkdir $APIGEE_HELM_CHARTS_HOME/apigee-virtualhost/certs/` became `mkdir -p ...`, because the source says to repeat the step for each additional environment group and `mkdir` without `-p` fails when the directory exists.
- Adapted from the official docs: the source uses `$DOMAIN` and `$ENV_GROUP` in the `openssl` command without a step that sets them (no v1.17 installation page exports them); the page adds an `export` step with placeholder values. The environment-group Helm chart step and the test proxy call use the same variables.
- Applies to Apigee hybrid v1.17. The source lists v1.14 to v1.17 as supported versions and v1.13 and earlier as unsupported.
- The self-signed pair is for the quickstart (non-production trial) only. In production use signed certificates (a certificate and key pair or a Kubernetes secret); the source points to "Obtain TLS credentials: An example" (Let's Encrypt).
- The `openssl` command uses `-nodes`, so the generated private key is not encrypted. Keep the key file protected and out of source control.
- Adapted from the official docs: the source writes the key directly with `-keyout .../keystore_$ENV_GROUP.key`; the page writes it to a file created by `mktemp` in the same directory and renames it to that name. `mktemp` creates a new file that only the owner can read and write (mode 600), and the rename keeps that mode; writing to an existing key file keeps that file's mode. The certificate is valid for 3650 days (`-days 3650`).
- Step 6 of the Apigee hybrid Helm installation; the next step is "Step 7: Create the overrides". The source also lists the other steps (create cluster, download charts, create namespace, service accounts, authentication, enable control plane access, cert-manager, CRDs, Helm charts).
- Distance line: Certificate Manager, Secret Manager and Cloud KMS are covered by `gcp-security`.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-create-tls-certificates (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [ingress-tls.md](./ingress-tls.md)
- [base-path-routing.md](./base-path-routing.md)
- [install-download-charts.md](./install-download-charts.md)
