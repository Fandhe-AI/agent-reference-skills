---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-create-overrides
---

# Apigee hybrid v1.17: Step 7, Create the overrides file

This page applies to **Apigee hybrid** v1.17 (the install guide for v1.17, listed as the latest version; v1.14 to v1.17 are the supported versions and v1.13 and earlier are unsupported versions in the source's version list). Apigee Edge is not covered here. Step 7 of the Helm-based install writes `overrides.yaml`, the file that provides the configuration for your Apigee hybrid installation. The installer uses defaults for many settings, but a few settings have no defaults and you must provide them. The `overrides.yaml` file is used during upgrades, expansions and any time you change the hybrid runtime configuration, so Apigee recommends storing it in a source control repository with version control.

## Signature / Usage

### Before you begin (optional scenarios to review first)

- Multiple regions: read the Multi-region deployment page before continuing.
- Apigee hybrid provides default passwords for the Cassandra users. Apigee recommends changing the default user passwords (see Configuring TLS for Cassandra).
- Cassandra storage and heap settings: see Configure storage and heap settings.
- For production installations, configure persistent solid state disk (SSD) storage for Cassandra. Apigee does not support using local SSDs for Apigee hybrid.
- Private image repository with a registry mirror that uses custom namespaces: make sure your cluster's mirror registry configuration and the image paths in `overrides.yaml` do not conflict or duplicate paths. If your cluster's registry endpoint requires a `v2/namespace` prefix, do not duplicate the `v2/` or the namespace in the global `hub` parameter or in individual `image.url` properties. Duplicated paths can produce a malformed URL and cause `ErrImagePull` or `401 UNAUTHORIZED` errors.

### Create the file

1. Create a new file named `overrides.yaml` in your `$APIGEE_HELM_CHARTS_HOME` directory.
2. Add the required property values. Choose the template that matches the service account authentication you chose in Step 4 (create service accounts) and Step 5 (set up service account authentication), and whether the install is Production or Non-prod (demo, evaluation or proof of concept).

### Kubernetes Secrets, Production template

The source shows the same template for every authentication method with only the service-account properties differing. Values in `UPPER_CASE` are the properties you must provide (the source marks them in red, bold italics).

Adapted (not in the official docs): Removed the italic asterisks that the source leaves inside the `# For example:` comment values, so the example values can be copied as they are; italics in the other comments (such as `*false*`) are left as the source writes them.

```yaml
instanceID: UNIQUE_INSTANCE_IDENTIFIER
namespace: APIGEE_NAMESPACE # Usually "apigee"

gcp:
  projectID: PROJECT_ID
  region: ANALYTICS_REGION

k8sCluster:
  name: CLUSTER_NAME
  region: CLUSTER_LOCATION # Closest Google Cloud region to your cluster.

org: ORG_NAME

# Required for Enhanced per-environment proxy limits:
enhanceProxyLimits: true

# Required if using data residency with hybrid:
contractProvider: https://CONTROL_PLANE_LOCATION-apigee.googleapis.com

envs:
- name: ENVIRONMENT_NAME
  serviceAccountSecretRefs:
    synchronizer: SYNCHRONIZER_SERVICE_ACCOUNT_SECRET
      # For example: "apigee-synchronizer-svc-account"
    runtime: RUNTIME_SERVICE_ACCOUNT_SECRET
      # For example: "apigee-runtime-svc-account"

cassandra:
  hostNetwork: false
    # Set to *false* for single region installations and  for multi-region
    # installations with connectivity between pods in different clusters,
    # like GKE.
    # Set to *true* for multi-region installations with no communication
    # between pods in different clusters, for example Google Distributed
    # Cloud on VMware or bare metal, AKS, EKS, and OpenShift.
    # See Multi-region deployment: Prerequisites
  replicaCount: 3
    # Use multiples of 3 for production.
    # See Configure Cassandra for production for guidelines.
  storage:
    storageSize: 500Gi
  resources:
    requests:
      cpu: 7
      memory: 15Gi
  maxHeapSize: 8192M
  heapNewSize: 1200M
    # Minimum storage requirements for a production environment.
    # See Configure Cassandra for production.

ingressGateways:
- name: INGRESS_NAME # maximum 17 characters.
  replicaCountMin: 2
  replicaCountMax: 10
  svcAnnotations:  # optional. If you are on AKS, see Known issue #260772383
    SVC_ANNOTATIONS_KEY: SVC_ANNOTATIONS_VALUE

virtualhosts:
- name: ENVIRONMENT_GROUP_NAME
  selector:
    app: apigee-ingressgateway
    ingress_name: INGRESS_NAME
  sslCertPath: PATH_TO_CERT_FILE
  sslKeyPath: PATH_TO_KEY_FILE

guardrails:
  serviceAccountRef: GUARDRAILS_SERVICE_ACCOUNT_SECRET
    # For example: "apigee-guardrails-svc-account"

mart:
  serviceAccountRef: MART_SERVICE_ACCOUNT_SECRET
    # For example: "apigee-mart-svc-account"

connectAgent:
  serviceAccountRef: MART_SERVICE_ACCOUNT_SECRET
    # Use the same secret for mart and connectAgent
    # For example: "apigee-mart-svc-account"

logger:
  enabled: true
    # enabled by default
    # See *apigee-logger* in Service accounts and roles used by hybrid components.
  serviceAccountRef: LOGGER_SERVICE_ACCOUNT_SECRET
    # For example: "apigee-logger-svc-account"

metrics:
  serviceAccountRef: METRICS_SERVICE_ACCOUNT_SECRET
    # For example: "apigee-metrics-svc-account"

watcher:
  serviceAccountRef: WATCHER_SERVICE_ACCOUNT_SECRET
    # For example: "apigee-watcher-svc-account"

# Required if using Monetization for Apigee hybrid (v1.15.1 and later)
runtime:
  image:
    url: "gcr.io/apigee-release/hybrid/apigee-runtime"
    tag: "1.17.5" # Must be 1.15.1 or higher.

mintTaskScheduler: # Required for Monetization for Apigee hybrid
  serviceAccountRef: MINT_TASK_SCHEDULER_SERVICE_ACCOUNT_SECRET
    # For example: "apigee-mint-task-scheduler-svc-account"
```

The same template ends with this block for message payloads larger than 10MB (shown as a second fence because the source repeats the top-level `runtime` key in one block):

```yaml
# If using message payloads larger than 10MB.
# See configure large message payload support:
runtime:
  cwcAppend:
    bin_setenv_max_mem: 4096m   # Increase max heap size to 4 gigs
  resources:
    requests:
      memory: 4Gi
    limits:
      memory: 6Gi
```

### Non-prod difference (Kubernetes Secrets)

```text
envs:
- name: ENVIRONMENT_NAME
  serviceAccountSecretRefs:
    synchronizer: NON_PROD_SERVICE_ACCOUNT_SECRET
      # For example: "apigee-non-prod-svc-account"
    runtime: NON_PROD_SERVICE_ACCOUNT_SECRET
      # For example: "apigee-non-prod-svc-account"

cassandra:
  hostNetwork: false
    # Set to *false* for single region installations and  for multi-region
    # installations with connectivity between pods in different clusters,
    # like GKE.
    # Set to *true* for multi-region installations with no communication
    # between pods in different clusters, for example Google Distributed
    # Cloud on VMware or bare metal, AKS, EKS, and OpenShift.
    # See Multi-region deployment: Prerequisites
  replicaCount: 1
    # Use 1 for non-prod installations and multiples of 3 for production.
    # See Configure Cassandra for production for guidelines.
```

### Other authentication methods: parts of the template that differ

JSON files (paths are relative to the chart directory of the component; Production):

```text
envs:
- name: ENVIRONMENT_NAME
  serviceAccountPaths:
    # Provide the path relative to the apigee-env chart directory.
    synchronizer: SYNCHRONIZER_SERVICE_ACCOUNT_FILEPATH
      # For example: "PROJECT_ID-apigee-synchronizer.json"
    runtime: RUNTIME_SERVICE_ACCOUNT_FILEPATH
      # For example: "PROJECT_ID-apigee-runtime.json"
```

Adapted (not in the official docs): `apigee-F chart directory` replaced by `apigee-telemetry chart directory` (no `apigee-F` chart exists; the logger belongs to the `apigee-telemetry` chart), and the italic asterisks inside the `# For example:` values removed.

```text
logger:
  enabled: true
    # enabled by default
    # See *apigee-logger* in Service accounts and roles used by hybrid components.
  serviceAccountPath: LOGGER_SERVICE_ACCOUNT_FILEPATH
    # Provide the path relative to the apigee-telemetry chart directory.
    # For example: "PROJECT_ID-apigee-logger.json"

guardrails:
  serviceAccountPath: GUARDRAILS_SERVICE_ACCOUNT_FILEPATH
    # Provide the path relative to the apigee-operator chart directory.
    # For example: "PROJECT_ID-apigee-guardrails.json"
```

File name only, or a relative path (for `FILE_NAME.json` in `apigee-env/` or in `apigee-env/service-accounts/`):

```yaml
synchronizer:  "FILE_NAME.json"
```

```yaml
synchronizer:  "service-accounts/FILE_NAME.json"
```

Vault (Production): the org and each environment reference a SecretProviderClass (the Vault template has no per-component `serviceAccountRef` / `serviceAccountPath` entries):

```text
org: ORG_NAME

serviceAccountSecretProviderClass: apigee-orgsakeys-spc

# Required for Enhanced per-environment proxy limits:
enhanceProxyLimits: true

# Required if using data residency with hybrid:
contractProvider: https://CONTROL_PLANE_LOCATION-apigee.googleapis.com

envs:
- name: ENVIRONMENT_NAME
  serviceAccountSecretProviderClass: apigee-envsakeys-ENVIRONMENT_NAME-spc
```

Workload Identity Federation for GKE (Production): Google service account (GSA) emails, and Cassandra backup enabled to create the Cassandra Kubernetes service accounts:

```text
gcp:
  projectID: PROJECT_ID
  region: ANALYTICS_REGION
  workloadIdentity:
    enabled: true
```

```text
envs:
- name: ENVIRONMENT_NAME
  gsa:
    synchronizer: SYNCHRONIZER_SERVICE_ACCOUNT_EMAIL
      # For example: "apigee-synchronizer@PROJECT_ID.iam.gserviceaccount.com"
    runtime: RUNTIME_SERVICE_ACCOUNT_EMAIL
      # For example: "apigee-runtime@PROJECT_ID.iam.gserviceaccount.com"
```

```text
  backup:
    enabled: true # Required to create the Cassandra Kubernetes service accounts
                  # for Workload Identity Federation for GKE
                  # See Cassandra backup overview.
```

Adapted (not in the official docs): Removed the italic asterisks that the source leaves inside the `# For example:` email values.

```text
guardrails:
  gsa: GUARDRAILS_SERVICE_ACCOUNT_EMAIL
    # For example: "apigee-guardrails@PROJECT_ID.iam.gserviceaccount.com"

mart:
  gsa: MART_SERVICE_ACCOUNT_EMAIL
    # For example: "apigee-mart@PROJECT_ID.iam.gserviceaccount.com"
```

Workload Identity Federation on other platforms, with Kubernetes secrets (Production):

```text
gcp:
  projectID: PROJECT_ID
  region: ANALYTICS_REGION
  workloadIdentity:
    enabled: false # Must be set to *false* to use
      # Workload Identity Federation on other platforms.
  federatedWorkloadIdentity:
    enabled: true
    audience: "AUDIENCE"
    credentialSourceFile: "/var/run/service-account/token"
```

```text
logger:
  enabled: false
    # apigee-logger does not support Workload Identity Federation.
    # See Known issue #341099433.
    # If you want to enable the apigee-logger component, create a
    # Kubernetes secret for apigee-logger by following the steps
    # under Kubernetes secrets in
    # Step 5: Set up service account authentication.
    # Provide a reference to the secret with the
    # logger.serviceAccountRef property.
```

Workload Identity Federation on other platforms, with Vault (Production): the same `gcp` block as above, and a different logger comment:

```text
logger:
  enabled: false
    # apigee-logger does not support Workload Identity Federation.
    # See Known issue #341099433.
    # If you want to enable the apigee-logger component, add
    # a "logger" : "value" entry in the *orgsakeys* vault secret
    # using the contents of the apigee-logger key file for the
    # value. See Step 5: Set up service account authentication.
```

## Options / Props

### Authentication method to template and properties

| Authentication method (tab) | Service account properties used |
|---|---|
| Kubernetes Secrets | `envs[].serviceAccountSecretRefs.synchronizer` / `.runtime`, `guardrails.serviceAccountRef`, `logger.serviceAccountRef`, `connectAgent.serviceAccountRef`, `mart.serviceAccountRef`, `metrics.serviceAccountRef`, `mintTaskScheduler.serviceAccountRef`, `watcher.serviceAccountRef` |
| JSON files | `envs[].serviceAccountPaths.synchronizer` / `.runtime`, `guardrails.serviceAccountPath`, `logger.serviceAccountPath`, `connectAgent.serviceAccountPath`, `mart.serviceAccountPath`, `metrics.serviceAccountPath`, `mintTaskScheduler.serviceAccountPath`, `watcher.serviceAccountPath` |
| Vault | `serviceAccountSecretProviderClass` (org level: `apigee-orgsakeys-spc`), `envs[].serviceAccountSecretProviderClass` (`apigee-envsakeys-ENVIRONMENT_NAME-spc`) |
| WIF for GKE | `gcp.workloadIdentity.enabled: true`, `envs[].gsa.synchronizer` / `.runtime`, `guardrails.gsa`, `logger.gsa`, `connectAgent.gsa`, `mart.gsa`, `metrics.gsa`, `mintTaskScheduler.gsa`, `watcher.gsa`, `cassandra.backup.enabled: true` |
| WIF on other platforms (secrets) | `gcp.workloadIdentity.enabled: false`, `gcp.federatedWorkloadIdentity.enabled: true` / `.audience` / `.credentialSourceFile`, then the `serviceAccountSecretRefs` / `serviceAccountRef` properties with `*-workload-identity-secret` secrets; `logger.enabled: false` |
| WIF on other platforms (files) | Same `gcp.*` block, then `serviceAccountPaths` / `serviceAccountPath` pointing to credential configuration files (for example `apigee-synchronizer-credential-configuration.json`); `logger.enabled: false` |
| WIF on other platforms (Vault) | Same `gcp.*` block, then `serviceAccountSecretProviderClass`; `logger.enabled: false` |

### Values you must provide

| Variable | Description |
|---|---|
| `UNIQUE_INSTANCE_IDENTIFIER` | `instanceID`. A unique string, any combination of letters and numbers up to 63 characters. You can create multiple organizations in the same cluster, but the `instanceID` must be the same for all orgs in the same Kubernetes cluster. For multi-region installations each region requires its own cluster (clusters do not span regions). |
| `APIGEE_NAMESPACE` | `namespace`. The Kubernetes namespace for the hybrid components. Default `apigee`. |
| `PROJECT_ID` | `gcp.projectID`. The Google Cloud project where `apigee-logger` and `apigee-metrics` push their data. |
| `ANALYTICS_REGION` | `gcp.region`. In GKE, the same region where the cluster is running. On all other platforms, the closest analytics region to your cluster that has Analytics support (see Part 1, Step 2: Create an organization). |
| `CLUSTER_NAME` | `k8sCluster.name`. Your Kubernetes cluster name. |
| `CLUSTER_LOCATION` | `k8sCluster.region` in the template (`k8sCluster.location` in the property reference). The region where the cluster is running. For zonal clusters specify the region, for example `us-central1` for a cluster in the `us-central1-a` zone. |
| `ORG_NAME` | `org`. The ID of your Apigee hybrid organization. |
| `CONTROL_PLANE_LOCATION` | `contractProvider` (`https://CONTROL_PLANE_LOCATION-apigee.googleapis.com`). Required if you use data residency with Apigee hybrid: the location where customer core content such as proxy bundles is stored (value from Step 2: Create an organization). |
| `ENVIRONMENT_NAME` | `envs[].name`. The same name you used when you created the environment (Part 1, Step 3). |
| `ENVIRONMENT_GROUP_NAME` | `virtualhosts[].name`. The environment group your environments are assigned to. With cluster instances in multiple regions, include the same environment group configuration in each cluster instance's overrides file. |
| `INGRESS_NAME` | `ingressGateways[].name` and `virtualhosts[].selector.ingress_name`. Maximum 17 characters; only lowercase alphanumeric characters, `-` or `.`; start and end with an alphanumeric character. |
| `PATH_TO_CERT_FILE`, `PATH_TO_KEY_FILE` | `virtualhosts[].sslCertPath` / `sslKeyPath`. Path and file name of the TLS certificate and key from Step 6, located in `APIGEE_HELM_CHARTS_HOME/apigee-virtualhost/certs` (the directory that Step 6 creates). Example for the Step 6 file names: `certs/keystore_ENV_GROUP.pem`, `certs/keystore_ENV_GROUP.key`. |
| `SVC_ANNOTATIONS_KEY`: `SVC_ANNOTATIONS_VALUE` | `ingressGateways[].svcAnnotations`, optional. Annotations on the default ingress service (for example internal or external load balancer); they vary by platform. Not needed if you create your own Kubernetes service for ingress (Expose Apigee ingress gateway). Comment out or delete the section if unused. |
| `<component>_SERVICE_ACCOUNT_SECRET` | Name of the Kubernetes secret holding the service account key from Step 5. Production defaults: `apigee-cassandra-svc-account`, `apigee-guardrails-svc-account`, `apigee-logger-svc-account`, `apigee-mart-svc-account`, `apigee-metrics-svc-account`, `apigee-mint-task-scheduler-svc-account`, `apigee-runtime-svc-account`, `apigee-synchronizer-svc-account`, `apigee-watcher-svc-account`. Non-prod: `apigee-non-prod-svc-account`. |
| `<component>_SERVICE_ACCOUNT_FILEPATH` | JSON key file path relative to the component's chart directory. Non-prod default file: `PROJECT_ID-apigee-non-prod.json` (the name the `create-service-account` tool writes). |
| `<component>_SERVICE_ACCOUNT_EMAIL` | WIF for GKE only: the GSA email you created in Step 4. List them with `gcloud iam service-accounts list --project "${PROJECT_ID}" --filter "apigee"`. |
| `<component>_WORKLOAD_IDENTITY_SECRET` | WIF on other platforms (secrets): Kubernetes secret with the credential configuration. Production defaults: `cassandra-workload-identity-secret`, `guardrails-workload-identity-secret`, `logger-workload-identity-secret`, `mart-workload-identity-secret`, `metrics-workload-identity-secret`, `mint-task-scheduler-workload-identity-secret`, `runtime-workload-identity-secret`, `synchronizer-workload-identity-secret`, `watcher-workload-identity-secret`. Non-prod: `non-prod-workload-identity-secret`. |
| `AUDIENCE` | `gcp.federatedWorkloadIdentity.audience`. The allowed audience of the Workload Identity Provider, found as `audience` in any credential configuration file (same in every file); it looks like `//iam.googleapis.com/projects/123456789012/locations/global/workloadIdentityPools/POOL_ID/providers/WORKLOAD_PROVIDER_ID` (without line breaks). |

### Default service account JSON file names and chart directories (JSON files, Production)

| Service account file name | Chart directory |
|---|---|
| `PROJECT_ID-apigee-cassandra.json` | `apigee-datastore/` |
| `PROJECT_ID-apigee-guardrails.json` | `apigee-operator/` |
| `PROJECT_ID-apigee-logger.json` (when the logger is enabled) | `apigee-telemetry/` |
| `PROJECT_ID-apigee-mart.json` | `apigee-org/` |
| `PROJECT_ID-apigee-metrics.json` | `apigee-telemetry/` |
| `PROJECT_ID-apigee-mint-task-scheduler.json` | `apigee-org/` |
| `PROJECT_ID-apigee-runtime.json` | `apigee-env/` |
| `PROJECT_ID-apigee-synchronizer.json` | `apigee-env/` |
| `PROJECT_ID-apigee-watcher.json` | `apigee-org/` |

For Non-prod the single file `PROJECT_ID-apigee-non-prod.json` is used in `apigee-datastore/`, `apigee-operator/`, `apigee-telemetry/`, `apigee-org/` and `apigee-env/`. Both `mart` and `connectAgent` use the `apigee-mart` service account.

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-create-overrides (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Applicability: Apigee hybrid v1.17 installation with Helm charts (Step 7 of 11). Apigee Edge is documented separately.
- Source inconsistency: every template and example in the source has two top-level `runtime:` keys in one block (the Monetization image and the large-payload settings). A YAML parser would keep only one of them, so the page shows the large-payload part as a second fence; merge the two `runtime` mappings yourself if you need both.
- Monetization for Apigee hybrid needs `runtime.image.tag` of 1.15.1 or higher (v1.15.1 and later); the template shows `"1.17.5"`. `mintTaskScheduler` is required for Monetization.
- Message payloads larger than 10MB: the source sets `cwcAppend.bin_setenv_max_mem: 4096m` (heap increased to 4 gigs) and runtime memory requests 4Gi, limits 6Gi (see "configure large message payload support").
- `cassandra.hostNetwork`: `false` for single-region installations and multi-region installations with connectivity between pods in different clusters (like GKE); `true` for multi-region installations with no communication between pods in different clusters (Google Distributed Cloud on VMware or bare metal, AKS, EKS, OpenShift). `replicaCount` is 1 for non-prod and multiples of 3 for production; the production template minimums are `storageSize: 500Gi`, cpu 7, memory 15Gi, `maxHeapSize: 8192M`, `heapNewSize: 1200M`.
- Known issue #260772383 applies to `svcAnnotations` on AKS; Known issue #341099433: `apigee-logger` does not support Workload Identity Federation (on other platforms), so `logger.enabled` is `false` unless you supply a key (secret, file or Vault entry as shown).
- Credentials: the page contains only placeholders and secret / file names. The key authentication choices in the source are Kubernetes Secrets, service account JSON key files in chart directories, Vault, WIF for GKE and WIF on other platforms; the source says you can delete the credential configuration files after you copy the audience value. Do not commit key files.
- Source inconsistency: the source's tip in the WIF files tab says "You can delete the credential configuration files after you copy the audience value.", while the same tab's template points `serviceAccountPaths` / `serviceAccountPath` at those credential configuration files (see the table above). Keep the files while `overrides.yaml` references them.
- Corrected from the official docs: the JSON files template says "Provide the path relative to the apigee-F chart directory." for the logger file; there is no `apigee-F` chart, and the Helm charts reference puts Logger and Metrics in `apigee-telemetry` (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/helm-reference, retrieved 2026-11-30).
- Corrected from the official docs: the `# For example:` comments of the templates carry the source's italic asterisks inside the values (for example `"*apigee-guardrails-svc-account*"`, `"PROJECT_ID*-apigee-logger.json*"`, `"*apigee-guardrails@*PROJECT_ID*.iam.gserviceaccount.com*"`); the source's own Example block writes `serviceAccountRef: "apigee-guardrails-svc-account"`, so the asterisks are removed.
- Corrected from the official docs: the property table says the Non-prod JSON file is "`PROJECT_ID-non-prod.json` by default"; the `create-service-account` tool writes `PROJECT_ID-apigee-non-prod.json` (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/create-service-account, retrieved 2026-11-30), as do the source's own Non-prod JSON template examples. The table and the Non-prod sentence above use that name.
- Corrected from the official docs: the property table says the certificate files "must be located in the `APIGEE_HELM_CHARTS_HOME/apigee-virtualhosts/certs` directory" with the example `certs/keystore.crt` / `certs/keystore.key`; Step 6 creates `$APIGEE_HELM_CHARTS_HOME/apigee-virtualhost/certs/` and the files `keystore_$ENV_GROUP.pem` / `keystore_$ENV_GROUP.key` (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-create-tls-certificates, retrieved 2026-11-30; see install-create-tls-certificates.md in the `apigee-hybrid-install-config` category). The source's template examples write `certs/keystore.pem`.
- Source inconsistency (not changed): the watcher comment points to `apigee-telemetry` while the table lists `PROJECT_ID-apigee-watcher.json` under `apigee-org/`.
- Source inconsistency: the `<component>_WORKLOAD_IDENTITY_SECRET` defaults include `logger-workload-identity-secret`, while the WIF templates say "apigee-logger does not support Workload Identity Federation." (Known issue #341099433).
- Corrected from the official docs: the source's Non-prod chart directory list names `apigee-datastore/`, `apigee-operator/`, `apigee-org/` and `apigee-telemetry/` and leaves out `apigee-env/`, where the `envs[].serviceAccountPaths` of the same template point. The service account creation page creates the Non-prod file in `apigee-datastore` and copies it with `cp $APIGEE_HELM_CHARTS_HOME/apigee-datastore/SA_FILE_NAME` into `apigee-operator/`, `apigee-telemetry/`, `apigee-org/` and `apigee-env/` (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-service-accounts, retrieved 2026-11-30), and the Workload Identity Federation page lists `apigee-non-prod` for "`apigee-operator/` `apigee-datastore/` `apigee-telemetry/` `apigee-org/` `apigee-env/`" (see enable-workload-identity-federation.md in the `apigee-hybrid-identity-secrets` category); `apigee-env/` is added.
- Corrected from the official docs: the source's Production table has no row for the logger key file, although the JSON files template sets `logger.serviceAccountPath` with the comment "Provide the path relative to the apigee-F chart directory." (corrected to `apigee-telemetry`, see the `apigee-F` note) and its example uses `serviceAccountPath: "my-project-apigee-logger.json"` and the service account creation page writes `apigee-logger` with `--dir $APIGEE_HELM_CHARTS_HOME/apigee-telemetry` (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-service-accounts, retrieved 2026-11-30); the row is added. The service accounts page says `apigee-logger` is "Only required for non-GKE cluster installations" (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/sa-about, retrieved 2026-11-30).
- Omitted: the Example and Non-prod blocks of every authentication method (they repeat the same structure), the Non-prod WIF variants, the WIF files and WIF Vault variants beyond the excerpts above, and the sample credential configuration JSON inside the `AUDIENCE` row (the source's copy is malformed and cannot be repaired from the page alone).
- This page is the final configuration step before enabling control plane access (Step 8). To protect the cluster and related Cloud services with a security perimeter, the source points to Google Cloud VPC Service Controls with Apigee and Apigee hybrid (`gcp-security` covers VPC Service Controls). The Configuration property reference page holds every property in detail.
- Boundary: IAM service accounts and Workload Identity Federation in general belong to `gcp-foundation`; Cassandra and the Helm chart installation steps are covered by other categories of this skill.

## Related

- [install-download-charts.md](../apigee-hybrid-install-config/install-download-charts.md)
- [create-service-account.md](../apigee-hybrid-install-config/create-service-account.md)
- [install-create-tls-certificates.md](../apigee-hybrid-install-config/install-create-tls-certificates.md)
- [install-helm-charts.md](../apigee-hybrid-install-helm-charts/install-helm-charts.md)
