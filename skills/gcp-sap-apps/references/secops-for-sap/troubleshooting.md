---
source: https://docs.cloud.google.com/sap/docs/secops/troubleshooting
---

# Troubleshoot SAP log ingestion and response

Resolution steps for common configuration and connectivity problems when ingesting SAP logs or configuring the automated response (SAP RFC Gateway) integration in Google SecOps.

## Signature / Usage

### Approach

Areas to check: infrastructure (network, host availability, IAM, Cloud Storage, Secret Manager), the SAP system (Basis configuration, service user authorizations, log generation), the Application Telemetry Collector, the SAP RFC Gateway, the Bindplane agent and server, and Google SecOps (feed status, SIEM search for UDM logs, ingestion labels). Involve the SAP Basis team (RFC connections, service user permissions, log generation), the cloud or network team (VPC peering, firewall rules, host health, IAM) and the SOC team (logs visible and normalized). Start by checking that the collector extracts data from SAP: look in the collector's container logs for messages such as `Retrieved`, `Extracted` or `Finished sending`; with heartbeat metrics enabled, also check Monitoring.

Where to find logs: the collector with `docker logs` (or the method for your orchestration), the Bindplane agent in `/var/log/bindplane-agent/bindplane-agent.log` (Linux) or `C:\Program Files\BindPlane Agent\bindplane-agent.log` (Windows), and Google SecOps feeds under SIEM Settings > Feeds, Last Run Status.

The `COLLECTOR_GCS_BUCKET` variable that several of the issues below concern is set in the `docker run` command. Snippet taken from https://docs.cloud.google.com/sap/docs/secops/ingest-sap-rise-logs (external-host collector command):

```bash
docker run -d \
    --name sap-telemetry-collector \
    --restart always \
    --network host \
    -v /etc/sap-collector:/tmp/keys:ro \
    -e GOOGLE_APPLICATION_CREDENTIALS=/tmp/keys/creds.json \
    -e COLLECTOR_GCS_BUCKET=gs://BUCKET_NAME \
    -e LOCK_LEASE_TIMEOUT_MINUTES=LEASE_TIMEOUT \
    -e LOCK_HEARTBEAT_INTERVAL_MINUTES=HEARTBEAT_INTERVAL \
    IMAGE_PATH
```

## Options / Props

### Collector and ingestion issues

| Issue | Cause | Resolution |
| --- | --- | --- |
| SAP Java Connector (JCo) libraries missing; the collector fails to start | The collector image does not include the SAP JCo libraries | Get `sapjco3.jar` and `libsapjco3.so` from the SAP Support Portal; upload them to the `jco/` folder of the configuration bucket (`gs://BUCKET_NAME/jco/`); set `COLLECTOR_GCS_BUCKET` to your bucket name |
| `File not found in GCS: gs://BUCKET_NAME/jco/` | The collector cannot find the JCo libraries or configuration file in the bucket path | Check both files are inside a directory named `jco/`; give the collector's service account `roles/storage.objectViewer` on the bucket |
| Another collector instance is already running | A file lock allows one instance at a time to prevent duplicate ingestion | Check that multiple instances are not running for the same configuration; if a crashed instance left a stale lock, delete the `.lock` file from the temporary directory or the state location in Cloud Storage |
| `COLLECTOR_GCS_BUCKET` environment variable is not set | Variable missing from the deployment environment | Define it in the Docker run command, Kubernetes ConfigMap or VM environment |
| Invalid Cloud Storage bucket path format | Malformed value | Use the format `gs://BUCKET_NAME` without trailing slashes or internal directory paths |
| Failed to read configuration file from Cloud Storage | File missing, wrongly named or the service account lacks permissions | Name it exactly `collector_config.json` in a `config/` folder; check the JSON syntax; check `roles/storage.objectViewer` |
| Invalid secret version name format | Wrong resource name in `collector_config.json` | Use `projects/PROJECT_ID/secrets/SECRET_NAME/versions/VERSION`; check `roles/secretmanager.secretAccessor` |
| `Failed to get or ping JCoDestination for system SYSTEM_ID` | Network connectivity or incorrect SAP connection parameters | Check Host, System Number and Client in `collector_config.json`; check firewalls, Cloud VPN or VPC peering allow traffic on the RFC port, which is usually `33INSTANCE_NUMBER`; check the SAP application server is online and look for SAP error codes such as `WSAEWOULDBLOCK` (network blocked) |
| SAP logon rejected or user locked | Invalid credentials or a locked service user | Check the credentials in Secret Manager; in transaction `SU01` check the user is not locked and is a System or Communication user |
| Failed to read or write state file | The collector cannot access the state (high-watermark) file in Cloud Storage; it may restart extraction from the beginning and create duplicates | Give the service account `roles/storage.objectAdmin` or `roles/storage.objectUser` on the configuration bucket |
| Invalid SAP timezone specified | The `timezone` parameter uses an unsupported format | Use a standard IANA timezone identifier, for example `Europe/Berlin` or `UTC` |
| Skipping extraction | A previous extraction is still running (high log volume or short polling interval) | Increase the polling interval in `collector_config.json`; check SAP system performance |
| Function module `RSAU_API_GET_LOG_DATA` not found | Missing in your SAP release | Ask the SAP Basis team to apply the SAP Notes that backport it, such as SAP Note 2926298, or upgrade the SAP release |
| Error extracting Security Audit Logs | The RFC connection works but the service user lacks authorizations | Use transaction `SU53` to check failures; check `S_RFC` for the required function groups and `S_SAL` (or `S_ADMI_FCD` for older releases) |
| Error extracting Change Documents | `/GOOG/READ_CHANGE_DOCUMENTS` missing or no table read permission | With the custom module: import the Google transport and check `S_RFC` for `/GOOG/READ_CHANGE_DOCUMENTS`. With the `RFC_READ_TABLE` fallback: check `S_RFC` for the module and `S_TABU_DIS` (group `&NC&`) or `S_TABU_NAM` for tables `CDHDR` and `CDPOS` |
| Logs are not appearing in Google SecOps | Network egress issues or an incorrect OTLP endpoint configuration | Check the OTLP or Bindplane endpoint URL; check VPC egress or Cloud NAT allows outbound HTTPS to the ingestion endpoint; check the collector output for `Error flushing OTel logs` |

### SAP response integration issues (Preview)

| Issue | Cause | Resolution |
| --- | --- | --- |
| JCo libraries missing or `GATEWAY_GCS_BUCKET` not set; the gateway fails to start | The gateway image does not include the JCo and SNC libraries | Get `sapjco3.jar`, `libsapjco3.so` and `libsapcrypto.so` from the SAP Support Portal; upload them to the `jco/` folder; check `GATEWAY_GCS_BUCKET` is set to the correct bucket in the Cloud Run deployment |
| SAP logon rejected or gateway user locked | Invalid gateway service user credentials or a locked user | Check the Secret Manager credentials are correct and readable by the Cloud Run service account; check `SU01` that the user is not locked and is a System or Communication user |
| RFC target function doesn't exist or authorization missing; a generic gateway exception | The SAP release does not support the requested BAPI, or `S_RFC` authorizations are missing | Check the release supports the function module (for example `BAPI_USER_LOCK` or `/GOOG/ACTIVATE_SEC_AUDIT_LOG`); check `SU53` for missing `S_RFC` assignments |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/secops/troubleshooting (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The source page has no code block; the `docker run` command above is borrowed from the RISE ingestion page because the variable it sets is the subject of several issues.
- Source inconsistency: the Invalid SAP timezone issue refers to "The `timezone` parameter in the configuration", while the `collector_config.json` field is named `sap_timezone` (see `collector-config-and-ingestion.md`).
- Source inconsistency: the connection issue says the RFC port is "usually `33INSTANCE_NUMBER`", while the planning guide lists `32INSTANCE_NUMBER` (standard SAP Gateway) and `33INSTANCE_NUMBER` (secured communication, required with SNC).
- The `.lock` file the "Another collector instance is already running" issue refers to is `sap_app_telemetry_collector.lock` in the root folder of the Cloud Storage bucket (see `collector-deploy.md`); the source troubleshooting page itself names only "the temporary directory or the state location in Cloud Storage".
- Deleting the `.lock` file lets another instance start, which may duplicate ingestion if the old instance is still running. The `S_RFC`, `SU01` and `SAP Note 2926298` references are copied as written; the SAP Note needs an S-user login and was not checked.
- The `roles/storage.objectViewer`, `roles/storage.objectAdmin` and `roles/storage.objectUser` roles belong to `gcp-storage`; `roles/secretmanager.secretAccessor` to `gcp-security`.

## Related

- [collector-deploy.md](./collector-deploy.md)
- [collector-config-and-ingestion.md](./collector-config-and-ingestion.md)
- [prepare-environment.md](./prepare-environment.md)
- [configure-sap-response-integration.md](./configure-sap-response-integration.md)
