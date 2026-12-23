---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-helm-charts
---

# Install the Apigee hybrid runtime components with Helm (overview)

This page applies to **Apigee hybrid v1.17**. It describes the Helm step of the Apigee hybrid installation: the components that are installed, the required install order, the pre-installation notes (Helm version, guardrails, `--dry-run=server`) and the supported versions. The step-by-step commands depend on how the hybrid installation authenticates service accounts and are split into one page per variant (see Related). Apigee Edge is not covered.

## Signature / Usage

### Components and install order

The source installs these components with Helm, one environment at a time. The sequence in which you install the components matters.

1. Apigee operator (chart `apigee-operator/`, release `operator`)
2. Apigee datastore (chart `apigee-datastore/`, release `datastore`)
3. Apigee telemetry (chart `apigee-telemetry/`, release `telemetry`)
4. Apigee Redis (chart `apigee-redis/`, release `redis`)
5. Apigee Valkey (chart `apigee-valkey/`, release `valkey`; version 1.17.4 and later)
6. Apigee ingress manager (chart `apigee-ingress-manager/`, release `ingress-manager`)
7. Apigee organization (chart `apigee-org/`, release `$ORG_NAME`)
8. Your Apigee environment(s) (chart `apigee-env/`, one environment at a time)
9. Environment groups (chart `apigee-virtualhost/`, one environment group at a time)

### Helm guardrails output

Apigee hybrid uses Helm guardrails to verify the configuration before installing or upgrading a chart. You may see guardrail-specific information in the output of each of the commands, for example:

```yaml
# Source: apigee-operator/templates/apigee-operators-guardrails.yaml
apiVersion: v1
kind: Pod
metadata:
  name: apigee-hybrid-helm-guardrail-operator
  namespace:  APIGEE_NAMESPACE
  annotations:
    helm.sh/hook: pre-install,pre-upgrade
    helm.sh/hook-delete-policy: before-hook-creation,hook-succeeded
  labels:
    app: apigee-hybrid-helm-guardrail
```

If any of the `helm upgrade` commands fail, you can use the guardrails output to help diagnose the cause. See [Diagnosing issues with guardrails](https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/guardrails).

### Dry run before every command

Before executing any of the Helm upgrade/install commands, use the Helm dry-run feature by adding `--dry-run=server` at the end of the command. See `helm install -h` to list supported commands, options, and usage. With `helm upgrade`, also add `--hide-secret`: the dry run prints all rendered manifests, including Secrets (see Notes).

### Choose the variant

Select the instructions for the service account authentication type in your hybrid installation:

| Authentication type | Page |
| --- | --- |
| Kubernetes Secrets, JSON files, Vault | [install-steps-secrets-json-vault.md](./install-steps-secrets-json-vault.md) |
| WIF for GKE | [wif-gke-datastore-telemetry.md](./wif-gke-datastore-telemetry.md), [wif-gke-org.md](./wif-gke-org.md), [wif-gke-env-virtualhost.md](./wif-gke-env-virtualhost.md) |
| WIF on other platforms | [wif-other-platforms-datastore-telemetry.md](./wif-other-platforms-datastore-telemetry.md), [wif-other-platforms-org.md](./wif-other-platforms-org.md), [wif-other-platforms-env-virtualhost.md](./wif-other-platforms-env-virtualhost.md) |

## Options / Props

### Prerequisites and conditions

| Item | Value in the source |
| --- | --- |
| Helm | 3.17.0 through 3.x.x for hybrid 1.17 (supported platforms page; this page says v3.14.2+). If not installed, see [Installing Helm](https://helm.sh/docs/intro/install/) |
| Working directory | `APIGEE_HELM_CHARTS_HOME` (run the commands from that directory) |
| Operator step | Requires elevated cluster permissions; run `helm -h` or `helm install -h` for details |
| Dry-run flag | `--dry-run=server` (with `helm upgrade`, add `--hide-secret`) |

### Documented hybrid versions

| Group | Versions |
| --- | --- |
| Supported versions | v1.17 (latest), v1.16, v1.15 |
| Unsupported versions | v1.14, v1.13, v1.12, v1.11, v1.10, v1.9, v1.8, v1.7, v1.6, v1.5, v1.4, v1.3, v1.2, v1.1 |

## Notes

- The Helm v3 `helm upgrade` reference says "The --dry-run flag will output all generated chart manifests, including Secrets which can contain sensitive values. To hide Kubernetes Secrets use the --hide-secret flag." (https://github.com/helm/helm-www/blob/894e9827b5f52e0a547c6f754317cb9304f85bbe/versioned_docs/version-3/helm/helm_upgrade.md, retrieved 2026-11-30).
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-helm-charts (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- The source lists the list of supported versions at https://docs.cloud.google.com/apigee/docs/hybrid/supported-platforms#supported-versions.
- The source ends the step with "You've successfully installed and configured the Apigee hybrid runtime plane." and points to the next step, "Step 1: Expose Apigee ingress": https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-expose-apigee-ingress (then https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-deploy-proxy).
- Try the installation in a disposable cluster first; the `helm upgrade --install` commands create cluster resources.
- Valkey (1.17.4 and later): keep the `apigee-redis` chart installed; skip the Valkey step for an earlier 1.17 version. If the overrides file has a `redis` block, add a `valkey` block with the same properties and values, without the `redis.image` properties. The chart's default `valkey.auth.password` is public: set your own password, or a Kubernetes secret in `valkey.auth.secret`.
- Valkey capacity: by default the chart adds 2 pods on the `apigee-runtime` node pool, each requesting 500m CPU and 6Gi of memory (1 CPU and 12Gi in total). Without room, a Valkey pod stays `Pending`, the `ApigeeValkey` resource stays `releasing`, and Helm reports no error; `valkey.resources.requests.memory` lowers the memory request. The commands are in [install-steps-secrets-json-vault.md](./install-steps-secrets-json-vault.md).
- Corrected from the official docs: "If you have not already installed Helm v3.14.2+, follow the instructions in Installing Helm"; the Apigee hybrid supported platforms page lists Helm "3.17.0 through 3.x.x" for hybrid 1.17 (https://docs.cloud.google.com/apigee/docs/hybrid/supported-platforms, retrieved 2026-11-30; see supported-platforms.md in the `apigee-hybrid-overview-install` category).
- Corrected from the official docs: "See `helm install --h`"; Helm's help flag is `-h` (or `--help`), as the source itself writes in "run `helm -h` or `helm install -h`".
- Source inconsistency: the source writes the environment-group chart as `apigee-virtualhost/` in the commands and as "the `apigee-virtualhosts` chart" in prose.
- The source's service-account authentication choices are configured in the hybrid step "Set up service account authentication": https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-sa-authentication. Distance line: Cloud-wide IAM and Workload Identity Federation in general belong to `gcp-foundation`; GKE itself belongs to `gcp-gke`.

## Related

- [install-steps-secrets-json-vault.md](./install-steps-secrets-json-vault.md)
- [wif-gke-datastore-telemetry.md](./wif-gke-datastore-telemetry.md)
- [wif-gke-org.md](./wif-gke-org.md)
- [wif-gke-env-virtualhost.md](./wif-gke-env-virtualhost.md)
- [wif-other-platforms-datastore-telemetry.md](./wif-other-platforms-datastore-telemetry.md)
- [wif-other-platforms-org.md](./wif-other-platforms-org.md)
- [wif-other-platforms-env-virtualhost.md](./wif-other-platforms-env-virtualhost.md)
