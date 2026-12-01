---
source: https://docs.cloud.google.com/sap/docs/secops/overview
---

# Google SecOps for SAP: overview and log ingestion planning

Google SecOps for SAP integrates SAP telemetry into Google Security Operations (Google SecOps) so analysts can detect, investigate and respond to SAP-specific threats alongside the rest of the IT landscape, using SAP-specific standard parsers, curated YARA-L rules and SOAR playbooks. This page merges the product overview and the log ingestion planning guide. Familiarity with SIEM, SOAR, log parsing, alert management and response playbooks helps; knowing the Unified Data Model (UDM) and YARA-L is helpful but not required for initial setup.

## Signature / Usage

### Audience

SAP Basis administrators (configure SAP log extraction and the connection to Google SecOps), SecOps teams and analysts, and CISO / compliance teams.

### Supported environments and log types

Environments: SAP RISE (managed landscapes on Google Cloud or other cloud platforms), self-managed cloud, and on-premises.

| Log category | SAP log sources |
| --- | --- |
| Infrastructure | SAP HANA Audit, SAP ICM, SAP Gateway, SAP Web Dispatcher |
| Application | SAP Security Audit Logs, SAP Change Documents |

### Integration workflows

1. Log extraction: infrastructure and application logs are captured with SAP LogServ, the Application Telemetry Collector or the Bindplane agent, and moved to Google SecOps through the Bindplane server or feeds.
2. Log ingestion and parsing: Google SecOps receives logs directly or pulls them from storage buckets; SAP-specific standard parsers convert them to UDM.
3. Detect, investigate and respond: curated YARA-L rules (SIEM) and SOAR playbooks.

Automated response workflow (Preview): a predefined YARA-L rule detects a threat and Google SecOps groups the alert into a case; a SOAR playbook generates a mitigation command; Google SecOps formats it as an HTTP request and routes it to the Google SecOps remote agent; the remote agent forwards it to the SAP RFC Gateway running on Cloud Run; the gateway translates it into a Remote Function Call (RFC) and runs the action, for example locking a user, in the SAP system.

### Select your log ingestion path

| SAP environment | Log category | Ingestion path |
| --- | --- | --- |
| Managed by SAP (SAP RISE) | Infrastructure logs | SAP LogServ and Google SecOps feeds |
| Managed by SAP (SAP RISE) | Application logs | Application Telemetry Collector, Bindplane agent, and Bindplane server |
| Self-managed | Infrastructure logs | Bindplane agent and Bindplane server |
| Self-managed | Application logs | Application Telemetry Collector, Bindplane agent, and Bindplane server |

For SAP Business Technology Platform (BTP) security and audit logs deploy a separate Cloud Run collection script (https://docs.cloud.google.com/chronicle/docs/ingestion/default-parsers/sap-btp).

RISE infrastructure: SAP LogServ writes logs to cloud storage (Cloud Storage, Amazon S3 or Azure Blob Storage), triggers an event-driven notification, and Google SecOps feeds pull the logs and normalize them with the standard SAP parsers. RISE application logs: the Application Telemetry Collector connects over RFC, forwards to the Bindplane server, which batches and sends to Google SecOps. Self-managed infrastructure: the Bindplane agent on each SAP host tails local logs and forwards to the central Bindplane server. Self-managed application logs follow the same collector path as RISE.

Snippet taken from https://docs.cloud.google.com/sap/docs/secops/ingest-sap-rise-logs (the `log_sources` entries show how a SAP log type from the table below is named in the collector configuration):

```json
{
  "systems": [
    {
      "system_id": "PRD-HANA",
      "connection": {
        "host": "sap-prd.example.com",
        "client": "100",
        "system_number": "00",
        "language": "en"
      },
      "auth": {
        "basic": {
          "username_secret": "projects/SAP_PROJECT_ID/secrets/SAP_COLLECTOR_USER/versions/latest",
          "password_secret": "projects/SAP_PROJECT_ID/secrets/SAP_COLLECTOR_PASS/versions/latest"
        }
      },
      "log_sources": [
        {
          "log_type": "SAP_SECURITY_AUDIT",
          "interval": "60s"
        },
        {
          "log_type": "SAP_CHANGE_DOCUMENT",
          "interval": "300s",
          "change_document_object_classes": ["PFCG", "IDENTITY"]
        }
      ],
      "initial_lookback_window": "86400s",
      "sap_timezone": "UTC"
    },
    {
      "system_id": "DEV-HANA-SNC",
      "connection": {
        "host": "10.128.0.50",
        "client": "200",
        "system_number": "01",
        "language": "en"
      },
      "auth": {
        "x509": {
          "snc_name": "p:CN=SAP-Collector, O=MyCompany, C=US",
          "snc_partner_name": "p:CN=SAP-Server-DEV, O=MyCompany, C=US",
          "snc_qop": "3",
          "x509_cert_secret": "projects/SAP_PROJECT_ID/secrets/SAP_X509_CERT/versions/latest"
        }
      },
      "log_sources": [
        {
          "log_type": "SAP_SECURITY_AUDIT",
          "interval": "120s"
        }
      ],
      "initial_lookback_window": "3600s",
      "sap_timezone": "UTC"
    }
  ],
  "bindplane_host": "127.0.0.1",
  "bindplane_port": 4317,
  "heartbeat_enabled": true,
  "heartbeat_interval": "30s",
  "heartbeat_metric_name": "custom/sap/collector_heartbeat",
  "jco_pse_secret": "projects/SAP_PROJECT_ID/secrets/SAP_COLLECTOR_PSE/versions/latest",
  "jco_cred_secret": "projects/SAP_PROJECT_ID/secrets/SAP_COLLECTOR_CRED/versions/latest"
}
```

## Options / Props

### SAP log sources and SecOps log types

The Log location column gives paths on self-managed hosts; in SAP RISE, SAP ECS manages extraction and delivery to your storage bucket.

| Log category | SAP log source | Log location (self-managed) | SecOps log type |
| --- | --- | --- | --- |
| Infrastructure | SAP ICM Logs | `/usr/sap/SID/DINSTANCE_NUMBER/work/dev_icm` | `SAP_ICM` |
| Infrastructure | SAP Gateway Logs | `/usr/sap/SID/DINSTANCE_NUMBER/work/dev_rd` | `SAP_GATEWAY` |
| Infrastructure | SAP Web Dispatcher Logs | `/usr/sap/SID/WINSTANCE_NUMBER/work/dev_webdisp` | `SAP_WEBDISP` |
| Infrastructure | SAP HANA Audit Logs | `/usr/sap/SID/HDBINSTANCE_NUMBER/HOSTNAME/trace/audit_log_backup.csv` | `SAP_HANA_AUDIT` |
| Application | Change Document Logs | Database tables `CDHDR` and `CDPOS` | `SAP_CHANGE_DOCUMENT` |
| Application | Security Audit Logs | File system | `SAP_SECURITY_AUDIT` |

### System and version requirements

| Component | Minimum version | Notes |
| --- | --- | --- |
| SAP NetWeaver | SAP_BASIS 7.00 | Required to ingest infrastructure logs |
| SAP NetWeaver | SAP_BASIS 7.50 | Required to ingest application logs |

### Infrastructure requirements

Deploy the collector on Compute Engine, AWS EC2, Azure VM, on-premises Linux servers or persistent pods on Google Kubernetes Engine. The collector needs an always-on runtime: avoid serverless platforms with request-based timeouts such as Cloud Run for the collector.

| Requirement | Specification | Notes |
| --- | --- | --- |
| Operating system | Debian 11 or later, Ubuntu 22.04 or later | Supported OS for the log collector and agents |
| Container runtime | Docker Engine 20.10 or later | Required for the containerized log collector |

Automated response (Preview): the SAP RFC Gateway is a containerized Java application deployed as a Cloud Run service; a Google SecOps Remote Agent must reside in the same Google Cloud project and use the same VPC network as the Cloud Run service; provision a Cloud Storage bucket for the gateway configuration file and the SAP Java Connector (JCo) libraries; use Secret Manager for SAP credentials or X.509 certificates.

### Network and connectivity

| Connection | Requirement |
| --- | --- |
| Collector and gateway to SAP application servers | Direct connection (VPC network, Cloud Interconnect or VPN for the collector; Direct VPC egress for the Cloud Run gateway). Outbound ports `32INSTANCE_NUMBER` (standard SAP Gateway) and `33INSTANCE_NUMBER` (SAP Gateway for secured communication, required with Secure Network Communication) |
| Bindplane agents to Bindplane server | Outbound to the server on port `3001` (OpAMP) for configuration, updates and health |
| Collector to Bindplane agent | Port 4317 (gRPC OTLP) or 4318 (HTTP OTLP). On the same host, enable the IPv4 loopback (`127.0.0.1`) and IPv6 loopback (`::1`) |
| Ingress to the SAP RFC Gateway | HTTP on port `8080` carrying execution payloads from Google SecOps webhooks |

Outbound HTTPS on port 443 to Google Cloud endpoints, over the public internet or Private Google Access:

| Service | Purpose | Endpoint |
| --- | --- | --- |
| Cloud Storage API | Read configuration and JCo libraries, write ingestion state | `storage.googleapis.com` |
| Google SecOps API | Send logs | `malachiteingestion-pa.googleapis.com` |
| Secret Manager API | Retrieve SAP or API credentials | `secretmanager.googleapis.com` |
| Cloud Monitoring API | Collector health and performance metrics | `monitoring.googleapis.com` |

### SAP authorizations (summary)

Ingestion: import the Google-provided SAP transport (recommended; contains `/GOOG/READ_CHANGE_DOCUMENTS`; without it the collector falls back to `RFC_READ_TABLE`, which is not optimized for continuous extraction and can cause significant log fetch latency); a dedicated service user; a custom role with `S_RFC` limited to `RSAU_API_GET_LOG_DATA` and either `/GOOG/READ_CHANGE_DOCUMENTS` or `RFC_READ_TABLE`; Secure Network Communication (recommended). Automated response: `S_RFC` limited to `BAPI_USER_LOCK`, `TH_DELETE_USER` and `/GOOG/ACTIVATE_SEC_AUDIT_LOG`. Details are in `prepare-environment.md`.

### Components, pricing and versioning

| Component | Notes |
| --- | --- |
| Google SecOps | SaaS SIEM and SOAR; available in packages, pricing based on ingestion (https://cloud.google.com/security/products/security-operations#pricing) |
| Bindplane (Google Edition) | Ingestion pipeline; included at no additional cost for Google SecOps customers; you pay the host infrastructure |
| Application Telemetry Collector | Docker-based collector for Security Audit Logs and Change Documents; image free, you pay hosting and Google Cloud services |
| SAP RFC Gateway | Containerized HTTP-to-RFC bridge on Cloud Run (Preview); image free, you pay hosting |
| Google Cloud services | Cloud Storage (LogServ logs, collector dependencies), Pub/Sub (SAP RISE notifications), Secret Manager (SAP credentials), Cloud Run (gateway) |
| SAP RISE (LogServ) | Managed by SAP; delivers logs to a bucket with an event-driven notification such as Pub/Sub; contact your SAP account representative for access and pricing |

Versioning: update the collector by pulling the latest General Availability (GA) image tag (such as `1.1` or `latest`) from Artifact Registry; update the gateway by deploying the latest image tag; re-import the SAP transport when function modules (`/GOOG/READ_CHANGE_DOCUMENTS`, `/GOOG/ACTIVATE_SEC_AUDIT_LOG`) change; Google SecOps parsers and UDM mappings are updated by Google automatically; updated SAP YARA-L rules on GitHub must be downloaded and imported by you.

## Notes

- Source: https://docs.cloud.google.com/sap/docs/secops/overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/secops/plan-log-ingestion (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Neither source page has a code block; the JSON above is borrowed from the RISE ingestion page to show how the log types are named in the collector configuration. The collector setup is in `collector-config-and-ingestion.md`.
- Preview: the automated response workflow and the SAP RFC Gateway are Preview, subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms (https://docs.cloud.google.com/terms/service-terms#1); Pre-GA features are available "as is" and might have limited support.
- Licensing: the downloadable components (Application Telemetry Collector, SAP RFC Gateway) are "Software" under the Google Cloud Platform agreement and Service Specific Terms, and the source says you may not modify or distribute them without express written permission from Google. They include no license to SAP software (such as the SAP Java Connector) or third-party solutions (such as Bindplane); procure those separately.
- Support: Google SecOps issues go to Google SecOps support (https://docs.cloud.google.com/chronicle/docs/getting-support); SAP systems and LogServ issues go to SAP support; Bindplane and other third-party issues go to the vendor.
- Google SecOps itself is documented at https://docs.cloud.google.com/chronicle/docs/secops/secops-overview; no skill in this repository covers it, so Google SecOps concepts (feeds, rules, SOAR) are outside this skill. Cloud Run is covered by `gcp-run`, Secret Manager by `gcp-security`, Cloud Monitoring by `gcp-observability`, Cloud Storage by `gcp-storage`.
- The UDM field reference for each log type is in the `secops-udm-mapping` category (https://docs.cloud.google.com/sap/docs/secops/udm-mapping-overview).

## Related

- [prepare-environment.md](./prepare-environment.md)
- [collector-config-and-ingestion.md](./collector-config-and-ingestion.md)
- [collector-deploy.md](./collector-deploy.md)
- [configure-sap-response-integration.md](./configure-sap-response-integration.md)
- [detect-sap-threats.md](./detect-sap-threats.md)
- [troubleshooting.md](./troubleshooting.md)
