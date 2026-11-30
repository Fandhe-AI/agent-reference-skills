---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/mart-service-account
---

# Configure the MART service account

MART and Apigee Connect in Apigee hybrid v1.17 need a Google Cloud service account for authentication. This page shows how to find or create the `apigee-mart` (production) or `apigee-non-prod` key file, reference it in `overrides.yaml` and apply it with Helm. It applies to **Apigee hybrid** v1.17.

## Signature / Usage

`apigee` in the commands on this page is the default Apigee namespace; replace it if you installed Apigee hybrid in another namespace.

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

`create-service-account` is not on your `PATH`; call it by its location in the charts tree above. `APIGEE_HELM_CHARTS_HOME` must be set to the Helm charts directory first (the Download the Helm charts step sets it with `export APIGEE_HELM_CHARTS_HOME="${PWD}"`; see the `apigee-hybrid-install-config` category).

`PATH_TO_apigee-org_CHART_DIR` is the `apigee-org` chart directory, that is `${APIGEE_HELM_CHARTS_HOME}/apigee-org`; the key file is written there so that `serviceAccountPath` below can name it relative to that chart.

Production:

Adapted (not in the official docs): `--env prod --profile apigee-mart` replaced by `--prod apigee-mart`, because the `create-service-account` reference documents no `--env` or `--profile` flag and creates a single production service account from the name passed to `--prod`. The bare `create-service-account` is replaced by its path under `${APIGEE_HELM_CHARTS_HOME}`.

```bash
"${APIGEE_HELM_CHARTS_HOME}/apigee-operator/etc/tools/create-service-account" \
  --prod apigee-mart \
  --dir PATH_TO_apigee-org_CHART_DIR
```

Non-production:

Adapted (not in the official docs): `--env non-prod` replaced by `--non-prod` and `--profile apigee-mart` removed, because the `create-service-account` reference documents no `--env` or `--profile` flag and `--non-prod` creates the single `apigee-non-prod` service account. Also, `$HYBRID_FILES/tools/create-service-account` (`HYBRID_FILES` is not defined for Helm installations) is replaced by the tool's path under `${APIGEE_HELM_CHARTS_HOME}`.

```bash
"${APIGEE_HELM_CHARTS_HOME}/apigee-operator/etc/tools/create-service-account" \
  --non-prod \
  --dir PATH_TO_apigee-org_CHART_DIR/
```

### Reference the key in `overrides.yaml` (production)

`serviceAccountPath` is relative to the `apigee-org` chart directory, so give only the file name of the key that `create-service-account` wrote into that directory with `--dir` (or `service-accounts/FILE_NAME.json` if you put it in a subdirectory). Do not include the chart directory itself.

Adapted (not in the official docs): the key path is `PROJECT_ID-apigee-mart.json`, the file the `create-service-account` command above downloads into the `apigee-org` chart directory, instead of `path_to_apigee-mart.json`.

```yaml
connectAgent:
  serviceAccountPath: PROJECT_ID-apigee-mart.json

mart:
  serviceAccountPath: PROJECT_ID-apigee-mart.json
```

For non-production use `PROJECT_ID-apigee-non-prod.json` in both properties.

### Apply

Run the command from `${APIGEE_HELM_CHARTS_HOME}`, because `apigee-org/` is relative to the Helm charts directory.

```bash
helm upgrade ORG_NAME apigee-org/ \
  --namespace apigee \
  --atomic \
  -f OVERRIDES_FILE.yaml
```

## Options / Props

| Installation | Key file | Location |
|---|---|---|
| PROD | `PROJECT_ID-apigee-mart.json` | `apigee-org` directory or a subdirectory |
| NON-PROD | `PROJECT_ID-apigee-non-prod.json` | `apigee-org` directory or a subdirectory |

| Overrides property | Value |
|---|---|
| `connectAgent.serviceAccountPath` | Path to the MART key file, relative to the `apigee-org` chart directory |
| `mart.serviceAccountPath` | Path to the MART key file, relative to the `apigee-org` chart directory |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Corrected from the official docs: the source runs the production command as a bare `create-service-account` (not on `PATH`) and the non-production command as `$HYBRID_FILES/tools/create-service-account`, but the page never defines `HYBRID_FILES` and its own tree places the tool in `APIGEE_HELM_CHARTS_HOME/apigee-operator/etc/tools/`; both commands call `"${APIGEE_HELM_CHARTS_HOME}/apigee-operator/etc/tools/create-service-account"`, with `APIGEE_HELM_CHARTS_HOME` set as in https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-download-charts (retrieved 2026-11-30).
- Applies to Apigee hybrid v1.17. Installations on AKS, EKS, or GKE using Workload Identity Federation for GKE do not require a Google Cloud service account key file (`.json`).
- Credential handling: the key file is a service account private key kept inside the chart directory; protect it, or store it in a Kubernetes secret or avoid it with Workload Identity (see the other pages in this category).
- If you see `Error: UPGRADE FAILED: "*ORG_NAME*" has no deployed releases`, replace `upgrade` with `install` and retry.
- Source inconsistency: the source links to https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/enable-workload-identity-federated, while the AKS/EKS page is https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/enable-workload-identity-federation; the latter is used here.
- Corrected from the official docs: the source wrote `--env prod` and `--env non-prod` in the two `create-service-account` commands; the `create-service-account` reference has no `--env` flag (its flags are `--dir`, `--prod`, `--non-prod`, `--name`, `--skip-key-download`, `--help`, `--project-id`).
- Corrected from the official docs: the source also passes `--profile apigee-mart`, which is not in the `create-service-account` flag table either. That reference says a single production service account is named after the name passed to `--prod` ("`--prod apigee-cassandra` creates a service account named `apigee-cassandra`"), and that `--non-prod` "creates a single service account with all the IAM roles bound to it" named `apigee-non-prod` (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/create-service-account). The production command therefore uses `--prod apigee-mart`, and the non-production command drops `--profile`.
- Corrected from the official docs: the source names the key files `apigee-mart.json` and `apigee-non-prod.json` (and uses `path_to_apigee-mart.json` in the overrides), but the `create-service-account` reference lists the files it downloads as `PROJECT_ID-apigee-mart.json` (production) and `PROJECT_ID-apigee-non-prod.json` (non-production) (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/create-service-account, retrieved 2026-11-30); the table and overrides use those names.
- Left out: the source's example block that begins with a `...` line and shows `serviceAccountPath: /apigee/hybrid/helm-charts/apigee-org/apigee-mart.json`.
- Source inconsistency: that example gives an absolute path that includes the chart directory, while the overrides page says "Provide the names with the path relative to the chart directory" and comments `mart.serviceAccountPath` with "Provide the path relative to the apigee-org chart directory." (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-create-overrides, retrieved 2026-11-30). This page follows the relative-path rule.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/mart-service-account (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [enable-workload-identity-federation.md](./enable-workload-identity-federation.md)
- [storing-sa-keys-in-k8s-secrets.md](./storing-sa-keys-in-k8s-secrets.md)
- [synchronizer-access.md](./synchronizer-access.md)
