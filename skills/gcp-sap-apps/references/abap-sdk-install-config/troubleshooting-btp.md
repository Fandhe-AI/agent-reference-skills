---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/troubleshooting
---

# Troubleshooting the SAP BTP edition

Troubleshoot the SAP BTP edition (v1.1) of ABAP SDK for Google Cloud. First work out whether the problem comes from your infrastructure, the SAP BTP environment and tools, or the SDK itself. For SDK problems use SAP application logs and error messages; for problems in your SAP environment or tools contact SAP. Check the installation prerequisites (see `install-config-prerequisites.md`) and, with an SAP user account, the SAP Notes and Knowledge Base Articles in the SAP ONE Support Launchpad (https://launchpad.support.sap.com).

## Signature / Usage

### View logs, debug and trace

- Logs: in the SAP Fiori launchpad of the BTP ABAP system, open **Google SDK: Application Logs Display**, filter by **From**, **To**, **Log objects**, **Log subobject** and **Service name**, **Go**, then open a log header for item-level messages with severity and timestamp. A message normally has **Entering** (code location, usable as a breakpoint) and **Error message** entries.
- Debugging: with the required authorization, set a breakpoint in the constructor of class `/GOOG/CL_HTTP_CLIENT` or in the method you use, then run your program.
- HTTP trace: check the HTTP call trace in SAP Monitor System Outbound Connections ("Monitoring System Outbound Communication in General" on help.sap.com).

### Errors returned by Google Cloud APIs

Each API client stub has exporting parameters `ev_ret_code` (HTTP status; `4XX` on an API error) and `ev_err_resp` (error category and message). Example for creating a Pub/Sub topic that already exists: `ERROR_TEXT` `Conflict`, `ERROR_DESCRIPTION` `Resource already exists in the project (resource=SAMPLE_TOPIC_01)`. Check the API's public documentation for such errors.

### Enable the target API

For `/GOOG/MSG: 503 - HTTP Communication Failure exception occurred during the request sending`, the source's resolution is to enable the target APIs in the Google Cloud project you access them from:

```bash
gcloud services enable my-consumed-service
```

## Options / Props

### Common operational issues

| Message | Cause | Resolution |
|---|---|---|
| `/GOOG/MSG: 503 - HTTP Communication Failure exception occurred during the request sending` | Connectivity issues. | Enable the target APIs in the Google Cloud project. |
| `/GOOG/MSG:400 - Error generating STS token:Bad Request-invalid_request-Invalid value for " audience". ...` | WIF or Secret Manager API key setup is missing configuration. | In **Communication Arrangement**, update the WIF pool ID and provider ID; in **Google SDK: Main Configuration**, update the project ID and project number of the client key. |
| `/GOOG/MSG:400 - Error generating STS token:Bad Request-invalid_scope-Invalid scope provided in the request` | Invalid **Google Cloud Scope**. | Set **Google Cloud Scope** in the communication map to `https://www.googleapis.com/auth/cloud-platform`. |
| `/GOOG/MSG:461 - API Key not valid. Please pass a valid API Key` | Invalid API key in the communication arrangement. | Maintain a valid secret name and version in the arrangement and a valid API key in the secret. |
| `/GOOG/MSG: 461 - Communication Map entry for authentication service not maintained` | No communication map for the authentication service. | In **Google SDK: Main Configuration** create a communication map with the correct **Authentication type**. |
| `/GOOG/MSG: 461 - Communication Scenario not valid for default Google Authentication` | Invalid entry for the authentication service. | Make sure the communication map's arrangement uses the correct scenario and system. |
| `/GOOG/MSG:400 - Error generating IDP token: Not found` | XSUAA host name URL or path invalid in the communication system. | Fix the host name URL in the communication system (or its BTP destination) and a valid path in the arrangement. |
| `/GOOG/MSG:400 - Error generating STS token: Not found` | The STS communication system is invalid. | Same checks for the STS service's communication system and arrangement path. |
| `/GOOG/MSG:400 - Error generating IAM token: Not found` | The IAM communication map or system is invalid. | Same checks for the IAM service's communication system and arrangement path. |

### Configuration validation errors (Check connection)

| Code | Cause | Resolution |
|---|---|---|
| `G001 \| Check communication scenario` | Scenario not supported with the default authorization class `/GOOG/CL_AUTH_GOOGLE`. | Use `/GOOG/COM_SDK_WIF` (Workload Identity Federation) or `/GOOG/COM_SDK_APIKSM` (API key using Secret Manager). |
| `W001 \| Check Comm. arrangement for WIF` | Arrangement cannot be identified from the scenario and system in **Google SDK: Main Configuration**. | Use a valid scenario and system in the authentication arrangement. |
| `W002 \| Fetch XSUAA token` | XSUAA token retrieval failed. | Check the XSUAA service instance. |
| `W003 \| Fetch WIF Pool ID` | Pool ID missing in the arrangement. | Use `/GOOG/COM_SDK_WIF` with a valid pool ID. |
| `W004 \| Fetch WIF Provider ID` | Provider ID missing in the arrangement. | Use `/GOOG/COM_SDK_WIF` with a valid provider ID. |
| `W005 \| Fetch STS token` | STS token retrieval failed. | Check the project number in the communication map; check pool and provider IDs in the arrangement; if an `sts:v1` entry exists, its arrangement must be valid and use the same scenario and system as the SDK configuration app. |
| `W006 \| Fetch IAM credential token` | IAM credentials token retrieval failed. | Check the project number; if an `iamcredentials:v1` entry exists, its arrangement must be valid with the same scenario and system. |
| `V001 \| Check Comm. Arr. for API Key(SM)` | Arrangement cannot be identified. | Use a valid arrangement with the same scenario and system as in the SDK configuration app. |
| `V002 \| Fetch Secret Name` | Secret name missing. | Use `/GOOG/COM_SDK_APIKSM` with a valid secret. |
| `V003 \| Fetch Secret Version` | **Secret version** invalid. | Use `/GOOG/COM_SDK_APIKSM` with a valid secret version. |
| `V004 \| Fetch Token from Secret Manager` | Secret Manager failed to return the secret holding the API key. | Check the service account's permission on the secret, the project identifier and the WIF pool and provider IDs in the arrangement, and the secret name and version. |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/troubleshooting (SAP BTP edition v1.1; retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0).
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/services/enable (gcloud 593.0.0 help); the source enables the APIs in the console. The source also shows screenshots and console click-paths (omitted). Replace the placeholder service name.
- The full text of the STS audience error is truncated in the table at the `...`; the source continues "This value should be the full resource name of the Identity Provider."
- Community and support: https://discuss.google.dev/tags/c/google-cloud/14/abap-sdk; collect diagnostics (https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/getting-support-diag-info) and contact Cloud Customer Care (https://docs.cloud.google.com/sap/docs/getting-support).
- Authentication setup behind these errors is in `authentication-btp.md` of the authentication category.

## Related

- [troubleshooting-on-premises-or-any-cloud.md](./troubleshooting-on-premises-or-any-cloud.md)
- [install-btp.md](./install-btp.md)
- [config-endpoints-and-service-map.md](./config-endpoints-and-service-map.md)
