---
source: https://docs.cloud.google.com/sap/docs/secops/prepare-environment-ingestion
---

# Prepare your environment for SAP log ingestion

Onboard to Google SecOps, set up the Bindplane server, and prepare Google Cloud resources, the SAP application layer, authentication and (Preview) automated response before you configure ingestion for your environment.

## Signature / Usage

### Onboard to Google SecOps

Provision and configure a Google SecOps instance first. A Google Cloud project is the control layer for the instance (logs, audit logs and instance-level data are stored there). Onboarding involves preparing the Google Cloud environment, setting up an identity provider and deploying the instance through an activation link. Guides: Onboarding Overview (https://docs.cloud.google.com/chronicle/docs/onboard), Configure Google Cloud project (https://docs.cloud.google.com/chronicle/docs/onboard/configure-cloud-project), Link a Google SecOps instance to Google Cloud (https://docs.cloud.google.com/chronicle/docs/onboard/link-chronicle-cloud), Configure third-party identity (https://docs.cloud.google.com/chronicle/docs/onboard/configure-authentication), Configure Google Cloud identity (https://docs.cloud.google.com/chronicle/docs/onboard/configure-cloud-authentication), Access a Google SecOps instance (https://docs.cloud.google.com/chronicle/docs/onboard/log-in-to-new-instance). Required roles: https://docs.cloud.google.com/chronicle/docs/onboard#required-roles.

### Set up the Bindplane server

The Bindplane server is the centralized ingestion point for all application logs and self-managed infrastructure logs. Install PostgreSQL (https://docs.bindplane.com/deployment/virtual-machine/bindplane/postgresql/postgres-installation), install the Bindplane server (https://bindplane.com/download), and make sure you can sign in to the Bindplane UI (https://docs.bindplane.com/readme/access-bindplane-ui).

### Prepare for infrastructure logs

- SAP RISE (LogServ): ask your SAP account team to enable LogServ; give your SAP ECS representative the service account that the Google SecOps feed uses (find it under SIEM Settings > Feeds, select the feed, listed as Service Account); SAP ECS provisions the destination storage and notifications and grants roles such as Storage Object Viewer (Cloud Storage) or S3 Bucket Policy updates (AWS). Obtain from SAP: Google Cloud storage bucket URI and Pub/Sub subscription name; AWS S3 bucket URI and SQS queue ARN; Azure storage account name, container name and storage queue URI.
- Self-managed: complete the Bindplane server step; the agents are installed during ingestion setup.

### Google Cloud resources for application logs

Enable these APIs: Secret Manager API (`secretmanager.googleapis.com`), Cloud Storage API (`storage.googleapis.com`), Cloud Monitoring API (`monitoring.googleapis.com`).

Create a service account for the collector with these roles:

| Role | Purpose |
| --- | --- |
| Storage Object Admin (`roles/storage.objectAdmin`) | Read configuration and libraries, maintain application state |
| Secret Manager Secret Accessor (`roles/secretmanager.secretAccessor`) | Retrieve SAP credentials, PSE files and certificates |
| Monitoring Metric Writer (`roles/monitoring.metricWriter`) | Required if `heartbeat_enabled` is `true` |

For collector hosts outside Google Cloud create and download a service account key (JSON). Create a Cloud Storage bucket with a `jco/` folder containing `sapjco3.jar` and `libsapjco3.so` (Linux 64-bit, ARM or x86 matching the host, from the SAP Support Portal, https://support.sap.com/en/product/connectors/jco.html); if you use SNC also `libslcryptokernel.so` and `libsapcrypto.so` (extract the `.SAR` file with `sapcar`); and a `config/` folder for the collector and RFC gateway configuration files.

### Prepare the SAP application layer

- Import the Google-provided SAP transport: download `google-secops-for-sap-1.0.zip` from https://storage.googleapis.com/cloudsapdeploy/secops/google-secops-for-sap-1.0.zip, extract it and import it with your standard transport procedure, such as transaction `STMS` or `STMS_IMPORT`. It contains `/GOOG/READ_CHANGE_DOCUMENTS` (change documents `CDHDR` and `CDPOS`) and (Preview) `/GOOG/ACTIVATE_SEC_AUDIT_LOG`.
- Create the SAP service user: transaction `SU01`; User Type System or Communication (not usable for interactive logons); a secure password; note the user ID and password; recommended with SNC: configure X.509 certificates on the SNC tab with Quality of Protection (QoP) Privacy (Level 3).
- Recommended: a custom role such as `Z_GOOGLE_SECOPS_COLLECTOR`.
- Enable security audit logging: transaction `SM19`, or `RSAU_CONFIG` in newer versions, status Active, with filters for the events you want to monitor.

### Authentication

Basic authentication: store the SAP user name and password as two Secret Manager secrets and note each fully qualified version name `projects/PROJECT_ID/secrets/SECRET_NAME/versions/VERSION`.

SNC with X.509 (recommended; protects credentials and encrypts log data in transit): run these `sapgenpse` commands on a secure Linux machine where you downloaded the SAP Crypto library. Create the PSE file:

```bash
sapgenpse get_pse -p PSE_NAME SNC_NAME
```

Create the credentials file (`cred_v2`):

```bash
sapgenpse seclogin -p PSE_NAME -O OS_USER
```

Export the public certificate:

```bash
sapgenpse export_own_cert -p PSE_NAME -o collector_cert.crt
```

Then create a Secret Manager secret for each of the `.pse` file, the `cred_v2` file and `collector_cert.crt`, and note each secret version name.

### Prepare for automated response (Preview)

Complete the shared steps first (bucket with JCo and Crypto libraries, credentials in Secret Manager, imported transport with `/GOOG/ACTIVATE_SEC_AUDIT_LOG`). Then enable the Cloud Run API and create a service account for the Cloud Run service with `roles/storage.objectAdmin` (access the bucket) and `roles/secretmanager.secretAccessor` (access SAP secrets).

## Options / Props

### Placeholders for the sapgenpse commands

| Placeholder | Meaning |
| --- | --- |
| `PSE_NAME` | Name of the PSE file, for example `sapcrypto.pse` |
| `SNC_NAME` | SNC name of the Application Telemetry Collector or the SAP RFC Gateway as configured in SAP |
| `OS_USER` | Operating system user that runs the collector container or the gateway container |

### SAP authorizations for log ingestion

| Authorization object | Field | Value |
| --- | --- | --- |
| `S_RFC` | `RFC_TYPE` | `FUNC` (Function module) |
| `S_RFC` | `RFC_NAME` | `RSAU_API_GET_LOG_DATA` and either `/GOOG/READ_CHANGE_DOCUMENTS` (recommended) or `RFC_READ_TABLE` (fallback) |
| `S_RFC` | `ACTVT` | `16` (Execute) |
| `S_SAL` | `SAL_ACTVT` | `SHOW_LOG` (primary object for Security Audit Logs) |
| `S_ADMI_FCD` | `S_ADMI_FCD` | `AUDD` (fallback for older SAP releases) |
| `S_TABU_DIS` | `DICBERCLS` | `&NC&` (or the specific group for `CDHDR` / `CDPOS`) |
| `S_TABU_NAM` | `TABLE` | `CDHDR`, `CDPOS` |
| `S_TABU_DIS` | `ACTVT` | `03` (Display) |

If `RSAU_API_GET_LOG_DATA` is missing, ask the SAP Basis team to apply SAP Note 2926298 (https://launchpad.support.sap.com/#/notes/2926298).

### SAP authorizations for automated response (Preview)

| Authorization object | Field | Value |
| --- | --- | --- |
| `S_RFC` | `RFC_TYPE` | `FUNC` (Function module) |
| `S_RFC` | `RFC_NAME` | `BAPI_USER_LOCK`, `TH_DELETE_USER`, and `/GOOG/ACTIVATE_SEC_AUDIT_LOG` (included in the Google-provided SAP transport) |
| `S_RFC` | `ACTVT` | `16` (Execute) |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/secops/prepare-environment-ingestion (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The source also shows Console and UI click-paths and links to the SAP and Bindplane documentation; they are summarized.
- Preview: the automated response preparation is Pre-GA (https://docs.cloud.google.com/terms/service-terms#1); available "as is" and might have limited support.
- What these open: `roles/storage.objectAdmin` allows read and write of objects in the bucket; the SAP service user can read audit logs and change documents. Service account keys for external hosts authenticate as the service account; protect them (https://docs.cloud.google.com/iam/docs/keys-create-delete). SAP credentials and SNC artifacts are kept in Secret Manager, not in plaintext configuration; the source recommends SNC with X.509 certificates to avoid static passwords.
- The transport import and `SU01` / `SM19` changes run against a production SAP system when used there; test them in a non-production system first.
- SAP Note 2926298 is copied as the source writes it; it needs an S-user login and was not checked.
- Roles belong to other skills: `gcp-storage` (`storage`), `gcp-security` (`secretmanager`), `gcp-observability` (`monitoring`). Google SecOps onboarding itself is outside this skill (see the Google SecOps documentation).

## Related

- [overview-and-planning.md](./overview-and-planning.md)
- [collector-config-and-ingestion.md](./collector-config-and-ingestion.md)
- [configure-sap-response-integration.md](./configure-sap-response-integration.md)
