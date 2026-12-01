---
source: https://docs.cloud.google.com/sap/docs/secops/ingest-sap-rise-logs
---

# Set up SAP log ingestion: infrastructure logs and the collector configuration

Ingestion setup for SAP RISE and self-managed SAP systems. Infrastructure logs use SAP LogServ feeds (RISE) or Bindplane agents (self-managed); application logs (Security Audit Logs and Change Documents) use the Application Telemetry Collector with its `collector_config.json`. The two source pages share the application-log procedure; differences are listed in Notes. Deployment of the collector container is in `collector-deploy.md`.

## Signature / Usage

### SAP RISE: infrastructure logs through LogServ and feeds

Create a separate Google SecOps feed for each log type (https://docs.cloud.google.com/chronicle/docs/administration/feed-management#configure-your-feeds). Before that, coordinate with your SAP ECS representative to enable LogServ and provision the bucket and notification mechanism. For RISE on Google Cloud, LogServ writes to subdirectories of your bucket, a subset of commonly ingested logs being `gs://BUCKET_NAME/logserv/webdispatcher/` (SAP Web Dispatcher), `gs://BUCKET_NAME/logserv/hana/hanaaudit/` (SAP HANA Audit), `gs://BUCKET_NAME/logserv/abap/gateway/` (SAP Gateway) and `gs://BUCKET_NAME/logserv/abap/icm/` (SAP ICM); LogServ might also deliver OS, DNS, proxy or Java logs.

To verify: SIEM Settings > Feeds shows the feed Active and a successful Last Run Status; search with a UDM query such as `metadata.log_type = "SAP_ICM"`; open the Event Viewer and check fields such as `principal.host.hostname`.

### Self-managed: infrastructure logs through the Bindplane agent

1. Install the Bindplane agent on each SAP host with the command generated in the Bindplane UI (https://docs.bindplane.com/readme/install-your-first-collector); confirm Connected in the Agents tab.
2. Create a configuration (example `sap-infra-logs`, Agent Type BDOT 1.x (Stable), Platform Linux). For SAP ICM, SAP Gateway and SAP Web Dispatcher add a File source with the log path and Log Type. For SAP HANA Audit sent through syslog add a Syslog source: Listening IP Address (example `0.0.0.0`), Listening Port (example `5140`), Protocol `rfc3164`, Transport Protocol `tcp` or `udp`, Log Type `SAP_HANA_AUDIT`.
3. Add the destination Bindplane Gateway: hostname of the Bindplane server, port `4317`, protocol `grpc`.
4. Add the Google SecOps Standardization processor with the log type for each source (table below), then deploy the configuration to the SAP host agents.
5. Create a second configuration on the Bindplane server (example `sap-forwarder-secops`) with a Bindplane Gateway source (Listen Address `0.0.0.0`, Port `4317`), a Batch processor (recommended defaults, usually `8192` units or a `200ms` timeout) and the Google SecOps destination (customer ID from SIEM Settings > Profile; ingestion authentication file from SIEM Settings > Collection Agent for gRPC, or, for HTTPS, a service account in the project linked to Google SecOps with the Chronicle Editor role).
6. Verify with Recent Logs in Bindplane and a UDM query such as `metadata.log_type = "SAP_ICM"` in Google SecOps.

### Application logs: collector configuration

Create `collector_config.json`, add more entries to the `systems` array to monitor several SAP systems (each needs a unique `system_id`), and upload it to the `config/` folder of the Cloud Storage bucket.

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

### Bindplane gateway for application logs

On the collector host install the Bindplane agent. On the Bindplane server create a configuration (example `sap-app-logs`, BDOT 1.x (Stable), Linux) with a Bindplane Gateway source (Listen Address `0.0.0.0`, Port `4317` (gRPC); make sure the host firewall allows it), a Batch processor, a Google SecOps destination (example `secops-destination`; use the same customer ID (SIEM Settings > Profile) and the same Google SecOps ingestion authentication file (SIEM Settings > Collection Agent; for HTTPS a service account with the Chronicle Editor role) as in step 5 above, entered in the Customer ID and Credentials fields) and a Google Cloud Monitoring destination (Project ID; Authentication Auto if the Bindplane server runs on a Google Cloud instance, otherwise service account credentials). Then Add Agents and apply the configuration to the agent on the collector host. Verify with a UDM query such as `metadata.log_type = "SAP_SECURITY_AUDIT"` (or `SAP_CHANGE_DOCUMENT`).

## Options / Props

### Feed parameters (SAP RISE)

| Cloud | Source type | Parameters |
| --- | --- | --- |
| Google Cloud (Cloud Storage, Pub/Sub) | `Cloud Storage Event Driven` | Log type (for example `SAP_ICM`); Storage bucket URI including the log source path, for example `gs://sap-logserv-bucket/logserv/abap/icm/`; Pub/Sub subscription name provided by SAP |
| AWS (Amazon S3, Amazon SQS) | `Amazon SQS V2` | Log type; S3 URI provided by SAP; Queue name (SQS queue URL or name) provided by SAP |
| Azure (Blob Storage, Azure Storage Queue) | `Microsoft Azure Blob Storage` | Log type; Azure URI; Connection string (token or connection string provided by SAP) |

### Log type for the Google SecOps Standardization processor

| SAP log source | SecOps log type |
| --- | --- |
| SAP ICM Logs | `SAP_ICM` |
| SAP Gateway Logs | `SAP_GATEWAY` |
| SAP Web Dispatcher Logs | `SAP_WEBDISP` |
| SAP HANA Audit Logs | `SAP_HANA_AUDIT` |

### collector_config.json fields

| Section | Field | Description |
| --- | --- | --- |
| `systems` | `system_id` | Unique name of your SAP system within the collector configuration, for example `PRD-HANA` |
| `systems` | `sap_timezone` | Timezone of the SAP application server, for example `UTC`; critical for accurate log querying |
| `systems` | `initial_lookback_window` | How far back the collector looks on its first run, for example `86400s` for 24 hours |
| `systems` | `connection` | `host` (FQDN or IP of the SAP server), `client` (3-digit client), `system_number` (2-digit instance number), `language` (logon language, defaults to `en`) |
| `auth` | `basic` | `username_secret` and `password_secret`: full Secret Manager paths holding the SAP service user's credentials |
| `auth` | `x509` (SNC) | `snc_name` (collector's SNC identity), `snc_partner_name` (SNC identity of the SAP application server), `snc_qop` (optional; QoP level required by the SAP server, `3` for end-to-end data privacy and payload encryption), `x509_cert_secret` (optional; Secret Manager path of the collector's public X.509 certificate) |
| `log_sources` | `log_type` | `SAP_SECURITY_AUDIT` or `SAP_CHANGE_DOCUMENT` |
| `log_sources` | `interval` | Polling frequency for this log source, for example `30s` |
| `log_sources` | `change_document_object_classes` | Optional, only for `SAP_CHANGE_DOCUMENT`: list of SAP object classes to track, for example `["MATERIAL", "USER"]` |
| global | `bindplane_host` | Hostname or IP of your Bindplane agent, such as `localhost` or `10.0.0.5`; deploy the Bindplane agent on the same host as the collector and set `localhost` |
| global | `bindplane_port` | Port the Bindplane server listens on; default `4317` |
| global | `heartbeat_enabled` | Boolean; toggles a "stay-alive" metric |
| global | `heartbeat_interval` | How often the heartbeat is sent to Monitoring through Bindplane; a string ending in "s", for example `30s`; defaults to `60s` |
| global | `heartbeat_metric_name` | Optional name in your monitoring dashboard; defaults to `sap_appl_telemetry_collector_heartbeat` |
| global | `jco_pse_secret` | Full Secret Manager path of the secret with the binary `.pse` file (for example `sapcrypto.pse`) |
| global | `jco_cred_secret` | Full Secret Manager path of the secret with the binary credentials file (`cred_v2`) |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/secops/ingest-sap-rise-logs (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/secops/ingest-self-managed-sap-logs (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The source also shows the Bindplane UI and Google SecOps console click-paths; they are summarized. The SAP Telemetry Collector Setup Wizard on GitHub (https://github.com/chronicle/ingestion-scripts/blob/main/sap_telemetry_collector_setup_wizard/README.md) can install and configure the collector in a guided web interface and generates reproducible Terraform scripts for the infrastructure including the Bindplane agents and collectors.
- Differences between the two sources: the RISE page uses LogServ feeds for infrastructure logs and opens egress from the collector host to the SAP Gateway ports `32INSTANCE_NUMBER` or `33INSTANCE_NUMBER` over a connection such as VPC peering or Cloud Interconnect; the self-managed page uses Bindplane agents and requires the Bindplane server to receive port `4317` (gRPC) from all agents and each Bindplane agent to receive port `4317` from the collector. The JSON, field table and gateway steps are the same on both pages.
- What this opens: the `0.0.0.0` listen addresses accept traffic on every interface of the host, so restrict the port `4317` / syslog port by firewall. The service account key and SAP credentials are not placed in this file; it only references Secret Manager versions.
- The `sap_timezone` field is described as critical for accurate querying; the Troubleshooting page refers to a `timezone` parameter (see `troubleshooting.md`).
- Boundary: Secret Manager is covered by `gcp-security`, Cloud Monitoring by `gcp-observability`, Cloud Storage and Pub/Sub by `gcp-storage` and `gcp-messaging-workflows`.

## Related

- [collector-deploy.md](./collector-deploy.md)
- [prepare-environment.md](./prepare-environment.md)
- [overview-and-planning.md](./overview-and-planning.md)
- [troubleshooting.md](./troubleshooting.md)
