---
source: https://docs.cloud.google.com/sap/docs/secops/configure-sap-response-integration
---

# Configure the SAP response integration (Preview)

The SAP response integration in Google SecOps SOAR lets security teams automate incident response and threat containment inside SAP systems. It uses the SAP RFC Gateway, a containerized HTTP-to-RFC bridge that exposes SAP Remote Function Call (RFC) capabilities as REST endpoints that Google SecOps can trigger. This feature is subject to the "Pre-GA Offerings Terms"; Pre-GA features are available "as is" and might have limited support.

## Signature / Usage

### Prerequisites

Complete "Prepare for automated response" (see `prepare-environment.md`). You need: an active Google SecOps instance with SOAR configured; a Google Cloud project with billing enabled, attached to a VPC network with a direct connection to your SAP application servers; a Google SecOps remote agent in the same project and VPC network as your SAP instance and the Cloud Run service (https://docs.cloud.google.com/chronicle/docs/soar/working-with-remote-agents/what-is-a-remote-agent); a dedicated SAP service user with the required authorizations; a Cloud Storage bucket with the SAP JCo libraries and SAP Crypto library; SAP credentials in Secret Manager; and a service account for the Cloud Run service.

### Create the gateway configuration file

Create `gateway_config.json` and upload it to the `config/` folder of the bucket. The `instance_name` of each SAP system must match the server name in the UDM fields of your exported SAP security logs. To manage several SAP instances with one gateway add entries to `systems`; each instance must be in the same Google Cloud project as the gateway and have a unique `instance_name`.

```json
{
  "systems": [
    {
      "instance_name": "sap-prd_PRD_00",
      "connection": {
        "host": "sap-prd.example.com",
        "client": "100",
        "system_number": "00"
      },
      "auth": {
        "basic": {
          "username_secret": "projects/SAP_PROJECT_ID/secrets/SAP_RFC_USER/versions/latest",
          "password_secret": "projects/SAP_PROJECT_ID/secrets/SAP_RFC_PASS/versions/latest"
        }
      }
    },
    {
      "instance_name": "sap-dev_DEV_01",
      "connection": {
        "host": "10.128.0.50",
        "client": "200",
        "system_number": "01"
      },
      "auth": {
        "x509": {
          "snc_name": "p:CN=SAP-Gateway, O=MyCompany, C=US",
          "snc_partner_name": "p:CN=SAP-Server-DEV, O=MyCompany, C=US",
          "snc_qop": "3",
          "x509_cert_secret": "projects/SAP_PROJECT_ID/secrets/SAP_X509_CERT/versions/latest"
        }
      }
    }
  ],
  "jco_pse_secret": "projects/SAP_PROJECT_ID/secrets/SAP_GATEWAY_PSE/versions/latest",
  "jco_cred_secret": "projects/SAP_PROJECT_ID/secrets/SAP_GATEWAY_CRED/versions/latest"
}
```

### Deploy the SAP RFC Gateway to Cloud Run

Deploy the image as a Cloud Run service connected to the VPC network that contains your SAP systems, using direct VPC egress or a Serverless VPC Access connector, then note the generated service URL.

```bash
gcloud run deploy sap-rfc-gateway \
    --image=IMAGE_PATH \
    --region=REGION \
    --service-account=SERVICE_ACCOUNT_EMAIL \
    --set-env-vars=GATEWAY_GCS_BUCKET=gs://BUCKET_NAME \
    --vpc-egress=all-traffic \
    --network=VPC_NETWORK_NAME \
    --subnet=VPC_SUBNET_NAME \
    --port=8080
```

### Grant invocation permissions

Cloud Run services require authentication by default. Grant the Cloud Run Invoker (`roles/run.invoker`) role to the service account attached to the remote agent's host VM (Console path: select the service checkbox, Permissions, Add principal). With gcloud:

```bash
gcloud run services add-iam-policy-binding sap-rfc-gateway \
    --member="serviceAccount:REMOTE_AGENT_SERVICE_ACCOUNT" \
    --role="roles/run.invoker" \
    --region=REGION
```

### Configure the integration in Google SecOps

Response > Integrations Setup > select the environment > Create a new instance > choose SAP ERP > Save; then set Instance Name (example `SapErp_1`), Cloud Run Service URL (the URL generated at deployment) and select Run Remotely with the remote agent deployed in the same project and VPC network. Optionally click Test, then Save.

## Options / Props

### Placeholders

| Placeholder | Description |
| --- | --- |
| `IMAGE_PATH` | Gateway image in Artifact Registry |
| `REGION` | Region to deploy the service (also used for the IAM binding) |
| `SERVICE_ACCOUNT_EMAIL` | Dedicated Google Cloud service account created for the gateway |
| `BUCKET_NAME` | Bucket with the SAP JCo libraries, SAP Crypto library and `gateway_config.json`, for example `sap-gateway-config` |
| `VPC_NETWORK_NAME` | VPC network with connectivity to your SAP environment |
| `VPC_SUBNET_NAME` | Subnet that handles outbound traffic to your SAP instances |
| `REMOTE_AGENT_SERVICE_ACCOUNT` | Service account attached to the VM hosting the Google SecOps remote agent |

### Gateway image paths

| Region | Path |
| --- | --- |
| US | `us-docker.pkg.dev/sap-core-eng-products/sap-rfc-gateway/google-cloud-sap-rfc-gateway:TAG` |
| Europe | `europe-docker.pkg.dev/sap-core-eng-products/sap-rfc-gateway/google-cloud-sap-rfc-gateway:TAG` |
| Asia | `asia-docker.pkg.dev/sap-core-eng-products/sap-rfc-gateway/google-cloud-sap-rfc-gateway:TAG` |

`TAG` is the image version, for example `latest`.

### gateway_config.json fields

| Section | Field | Description |
| --- | --- | --- |
| `systems` | `instance_name` | The actual server name of your SAP system, for example `sap-prd_PRD_00`. In the SAP GUI: System > Status, Host data, Server name. Must match the instance name in logs exported from SAP so that SOAR playbooks can populate it when calling the response API |
| `systems` | `connection` | `host` (FQDN or IP), `client` (3-digit client), `system_number` (2-digit instance number) |
| `auth` | `basic` | `username_secret` and `password_secret`: full Secret Manager paths of the SAP service user's credentials |
| `auth` | `x509` (SNC) | `snc_name` (gateway's SNC identity), `snc_partner_name` (SNC identity of the SAP application server), `snc_qop` (optional; `3` for end-to-end data privacy and payload encryption), `x509_cert_secret` (optional; Secret Manager path of the gateway's public X.509 certificate) |
| global | `jco_pse_secret` | Full Secret Manager path of the secret with the binary `.pse` file (for example `sapcrypto.pse`) |
| global | `jco_cred_secret` | Full Secret Manager path of the secret with the binary credentials file (`cred_v2`) |

### Prebuilt SAP mitigation actions

| Action | Effect | Function module |
| --- | --- | --- |
| Lock compromised users | Locks an SAP user account to prevent further unauthorized access | `BAPI_USER_LOCK` |
| Terminate sessions | Terminates active interactive SAP sessions to halt in-progress attacks | `TH_DELETE_USER` |
| Activate audit logging | Activates the SAP Security Audit Log during an incident | `/GOOG/ACTIVATE_SEC_AUDIT_LOG` (in the Google-provided SAP transport) |

The playbook reads the SAP user name and the SAP System ID or instance name from the alert's UDM fields. For custom YARA-L rules for SAP, make sure the rule maps the SAP instance details and the target user name to the alert's UDM fields; otherwise the playbook cannot route the mitigation command to the correct SAP instance.

## Notes

- Source: https://docs.cloud.google.com/sap/docs/secops/configure-sap-response-integration (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Preview: subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms (https://docs.cloud.google.com/terms/service-terms#1).
- Production safety: the mitigation actions lock users and terminate sessions in the SAP system; run playbooks against a non-production SAP system first.
- What this opens: `--vpc-egress=all-traffic` routes all outbound traffic of the service through the VPC network. Granting `roles/run.invoker` allows the remote agent's service account to call the gateway, which can then run the authorized function modules. The deployment has no `--allow-unauthenticated`; the source says services require authentication by default.
- Credentials: SAP credentials and SNC artifacts are Secret Manager references in `gateway_config.json`; the Cloud Run service account needs `roles/secretmanager.secretAccessor` and `roles/storage.objectAdmin`.
- The `gcloud run deploy` and `gcloud run services add-iam-policy-binding` commands and flags were checked against the gcloud 593.0.0 help. Cloud Run is covered by the `gcp-run` skill, Secret Manager by `gcp-security`, VPC by `gcp-networking`.
- The source also shows the Console steps for granting the role and for the integration instance.

## Related

- [prepare-environment.md](./prepare-environment.md)
- [overview-and-planning.md](./overview-and-planning.md)
- [troubleshooting.md](./troubleshooting.md)
- [detect-sap-threats.md](./detect-sap-threats.md)
