---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/mart-service-account
---

# Configure the MART service account

MART and Apigee Connect in Apigee hybrid v1.17 need a Google Cloud service account for authentication. This page shows how to find or create the `apigee-mart` (production) or `apigee-non-prod` key file, reference it in `overrides.yaml` and apply it with Helm. It applies to **Apigee hybrid** v1.17.

## Signature / Usage

### Create the key file with `create-service-account`

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
echo "${PROJECT_ID}"
```

```bash
export PROJECT_ID=my-project-id
```

```text
APIGEE_HELM_CHARTS_HOME/
└── apigee-operator/
    └── etc/
        └── tools/
            └── create-service-account
```

Production:

Adapted (not in the official docs): `--env prod --profile apigee-mart` replaced by `--prod apigee-mart`, because the `create-service-account` reference documents no `--env` or `--profile` flag and creates a single production service account from the name passed to `--prod`.

```bash
create-service-account \
  --prod apigee-mart \
  --dir PATH_TO_apigee-org_CHART_DIR
```

Non-production:

Adapted (not in the official docs): `--env non-prod` replaced by `--non-prod` and `--profile apigee-mart` removed, because the `create-service-account` reference documents no `--env` or `--profile` flag and `--non-prod` creates the single `apigee-non-prod` service account. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
"${HYBRID_FILES}/tools/create-service-account" \
  --non-prod \
  --dir PATH_TO_apigee-org_CHART_DIR/
```

### Reference the key in `overrides.yaml` (production)

```yaml
connectAgent:
  serviceAccountPath: path_to_apigee-mart.json

mart:
  serviceAccountPath: path_to_apigee-mart.json
```

For non-production use `path_to_apigee-non-prod.json` in both properties.

### Apply

```bash
helm upgrade ORG_NAME apigee-org/ \
  --namespace apigee \
  --atomic \
  -f OVERRIDES_FILE.yaml
```

## Options / Props

| Installation | Key file | Location |
|---|---|---|
| PROD | `apigee-mart.json` | `apigee-org` directory or a subdirectory |
| NON-PROD | `apigee-non-prod.json` | `apigee-org` directory or a subdirectory |

| Overrides property | Value |
|---|---|
| `connectAgent.serviceAccountPath` | Path to the MART key file |
| `mart.serviceAccountPath` | Path to the MART key file |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Applies to Apigee hybrid v1.17. Installations on AKS, EKS, or GKE using Workload Identity Federation for GKE do not require a Google Cloud service account key file (`.json`).
- Credential handling: the key file is a service account private key kept inside the chart directory; protect it, or store it in a Kubernetes secret or avoid it with Workload Identity (see the other pages in this category).
- If you see `Error: UPGRADE FAILED: "*ORG_NAME*" has no deployed releases`, replace `upgrade` with `install` and retry.
- Source inconsistency: the source links to https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/enable-workload-identity-federated, while the AKS/EKS page is https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/enable-workload-identity-federation; the latter is used here.
- Corrected from the official docs: the source wrote `--env prod` and `--env non-prod` in the two `create-service-account` commands; the `create-service-account` reference has no `--env` flag (its flags are `--dir`, `--prod`, `--non-prod`, `--name`, `--skip-key-download`, `--help`, `--project-id`).
- Corrected from the official docs: the source also passes `--profile apigee-mart`, which is not in the `create-service-account` flag table either. That reference says a single production service account is named after the name passed to `--prod` ("`--prod apigee-cassandra` creates a service account named `apigee-cassandra`"), and that `--non-prod` "creates a single service account with all the IAM roles bound to it" named `apigee-non-prod` (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/create-service-account). The production command therefore uses `--prod apigee-mart`, and the non-production command drops `--profile`.
- The key file names in the table are as the source writes them; the `create-service-account` reference lists the files it downloads as `PROJECT_ID-apigee-mart.json` (production) and `PROJECT_ID-apigee-non-prod.json` (non-production).
- Left out: the source's example block that begins with a `...` line and shows `serviceAccountPath: /apigee/hybrid/helm-charts/apigee-org/apigee-mart.json`.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/mart-service-account (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [enable-workload-identity-federation.md](./enable-workload-identity-federation.md)
- [storing-sa-keys-in-k8s-secrets.md](./storing-sa-keys-in-k8s-secrets.md)
- [synchronizer-access.md](./synchronizer-access.md)
