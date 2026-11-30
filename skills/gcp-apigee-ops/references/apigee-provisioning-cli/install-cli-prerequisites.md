---
source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/install-cli
---

# Provision Apigee with the CLI: variables, APIs and service identity

Steps 1 to 3 of the command-line provisioning of Apigee with VPC peering: define environment variables, enable the required Google Cloud APIs and create the Apigee service identity. The steps apply to both Subscription and Pay-as-you-go paid organizations, with or without data residency. This page applies to **Apigee**, but not to **Apigee hybrid**; Apigee Edge is documented separately. The source also lists Terraform as an alternative (see the Terraform overview) and says the Console wizard is a separate path.

## Signature / Usage

### Step 1: Define environment variables

Complete the prerequisites, install and initialize the Cloud SDK (the project you created must be the default project for `gcloud`), then define the variables for your organization type. Save them in a text file so you can restore them.

No data residency:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
AUTH="$(gcloud auth print-access-token)"
PROJECT_ID="YOUR_PROJECT_ID"
PROJECT_NUMBER=$(gcloud projects describe "${PROJECT_ID}" --format="value(projectNumber)")
RUNTIME_LOCATION="YOUR_RUNTIME_LOCATION"
ANALYTICS_REGION="YOUR_ANALYTICS_REGION"
BILLING_TYPE="YOUR_BILLING_TYPE"
```

Data residency:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
AUTH="$(gcloud auth print-access-token)"
PROJECT_ID="YOUR_PROJECT_ID"
PROJECT_NUMBER=$(gcloud projects describe "${PROJECT_ID}" --format="value(projectNumber)")
RUNTIME_LOCATION="YOUR_RUNTIME_LOCATION"
CONTROL_PLANE_LOCATION="YOUR_CONTROL_PLANE_LOCATION"
CONSUMER_DATA_REGION="YOUR_CONSUMER_DATA_REGION"
BILLING_TYPE="YOUR_BILLING_TYPE"
```

### Step 2: Enable APIs

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud services enable apigee.googleapis.com \
    servicenetworking.googleapis.com \
    apihub.googleapis.com \
    compute.googleapis.com \
    cloudkms.googleapis.com --project="${PROJECT_ID}"
```

Optional check of the enabled APIs:

Adapted (not in the official docs): adds `--project="${PROJECT_ID}"`, as in the `gcloud services enable` command above.

```bash
gcloud services list --project="${PROJECT_ID}"
```

### Step 3: Create the Apigee service identity

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud beta services identity create --service=apigee.googleapis.com \
  --project="${PROJECT_ID}"
```

Expected response:

```text
Service identity created: service-1234567890@gcp-sa-apigee.iam.gserviceaccount.com
```

## Options / Props

### Variables

| Name | Meaning |
|------|---------|
| `AUTH` | `Authentication` header bearer token for Apigee API calls. It expires after a period of time; regenerate it with the same command. |
| `PROJECT_ID` | Cloud project ID from the prerequisites. |
| `PROJECT_NUMBER` | Cloud project number from the prerequisites. |
| `RUNTIME_LOCATION` | Physical location of the Apigee instance you create later. Use a region name, not a zone name (`us-west1` is a region, `us-west1-a` is a zone). See Apigee locations. |
| `ANALYTICS_REGION` | Physical location where Apigee analytics data is stored (no data residency). It can be the same region as `RUNTIME_LOCATION` but does not have to be. |
| `CONTROL_PLANE_LOCATION` | Data residency: location of Apigee control plane data. The runtime location must be within it. |
| `CONSUMER_DATA_REGION` | Data residency: a sub-region of the control plane region. You must specify both `CONTROL_PLANE_LOCATION` and `CONSUMER_DATA_REGION`. |
| `BILLING_TYPE` | `PAYG` for Pay-as-you-go organizations; `SUBSCRIPTION` for Subscription organizations. |

## Notes

- Adapted from the official docs: the optional `gcloud services list` check passes no `--project` in the source; `--project="${PROJECT_ID}"` is added so it lists the APIs of the project enabled above, not of the gcloud default project.
- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/install-cli (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Resource location constraint: if the project has an organization policy resource location constraint, the source says to confirm it is set to `global`, because the Apigee control plane is global by default and provisioning fails if a constraint other than `global` is applied.
- Data residency: "When using data residency, the control plane location is the containing region. All other regions must be within the control plane location; when the control plane location is `us`, the consumer data region and the runtime location must also be within `us`. For example, `us-west1` is acceptable, where `europe-west1` is not."
- CMEK organization policy constraint: not every Apigee feature uses CMEK for sensitive data; the source points to "Using organization policy constraints in Apigee" and "Organization policy constraints".
- Each task needs permissions; the source points to the Apigee predefined roles and the "API enablement permissions" section of the permissions page.
- Warning kept from the source: service accounts "are special accounts required by Apigee to provision your runtime instances. Deleting service accounts will render your runtime instances unusable."
- `gcloud beta services identity create` is a beta command as the source writes it. Flags checked against the gcloud 593.0.0 help for `gcloud projects describe`, `gcloud services enable`, `gcloud services list` and `gcloud beta services identity create`.
- Omitted from the source: the optional `echo` check blocks and their sample outputs (both variants) and the Console steps.
- Distance lines: Service Usage and service identities are covered by `gcp-foundation`; Terraform provisioning of Apigee is covered by `gcp-iac`.

## Related

- [install-cli-service-networking.md](./install-cli-service-networking.md)
- [install-cli-organization.md](./install-cli-organization.md)
