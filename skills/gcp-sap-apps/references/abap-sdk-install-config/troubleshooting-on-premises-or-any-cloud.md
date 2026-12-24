---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/troubleshooting
---

# Troubleshooting the on-premises or any cloud edition

Troubleshoot the on-premises or any cloud edition (v1.16) of ABAP SDK for Google Cloud with SAP application logs and error messages. Check software requirements and prerequisites first (see `install-config-prerequisites.md`); with an SAP user account, SAP Notes and Knowledge Base Articles in the SAP ONE Support Launchpad (https://launchpad.support.sap.com) often resolve SAP software issues.

## Signature / Usage

### Logs, debugging and HTTP trace

- Logs: run `SLG1`, enter the log object and subobject, a date and time range, and run. A message normally has two entries: **Entering** (the code location of the error, usable as a debugging breakpoint) and **Error message**.
- Debugging: with the required authorization, set a breakpoint in the constructor of class `/GOOG/CL_HTTP_CLIENT`, or in the method you use, and run your program.
- HTTP trace: enable it in `SMICM` or `ST05`; disable it as soon as you are done to limit the performance impact.

### Errors returned by Google Cloud APIs

Every API client stub has exporting parameters `ev_ret_code` (HTTP status code; `4XX` on an API error) and `ev_err_resp` (error category and message). Example when creating a Pub/Sub topic that already exists: `ERROR_TEXT` `Conflict`, `ERROR_DESCRIPTION` `Resource already exists in the project (resource=SAMPLE_TOPIC_01)`. For API errors read the API's own documentation.

### Object names that break requests

- `Error in HTTP Request: Invalid version (44)` when deleting a Cloud Storage object with `DELETE_OBJECTS` of [`/GOOG/CL_STORAGE_V1`](https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/reference/googcl_storage_v1): the object name contains spaces. The source says this issue affects version 1.15 and earlier.
  - Fix: upgrade to version 1.16 or later. From 1.16, all API client stubs call `cl_http_utility=>escape_url` on path and query parameters automatically. Don't call it before `DELETE_OBJECTS`: pre-escaping causes double-encoding `HTTP 400` or `HTTP 404` errors.
  - Version 1.15 and earlier: call `cl_http_utility=>escape_url( OBJECT_NAME )` first (spaces become `%20`) and pass the result to `DELETE_OBJECTS`.
- `/GOOG/MSG: 405 - Error in HTTP Request: Invalid request line(9):` when creating a Pub/Sub topic with `CREATE_TOPICS` of [`/GOOG/CL_PUBSUB_V1`](https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/reference/googcl_pubsub_v1): the topic name contains spaces. A topic name must start with a letter, not begin with `GOOG`, contain no space, be 3 to 255 characters, and use only letters `[A-Za-z]`, numbers `[0-9]`, dashes `(-)`, periods `.`, underscores `_`, tildes `~`, percent signs `%` and plus signs `+`.

### Enable the target API

The source's resolution for the `Google API_NAME API has not been used in project PROJECT_ID before or it is disabled` error (see the table) is to create the OAuth 2.0 client ID in the project where the API is enabled, not to enable the API; enabling the API does not fix that error. The command below is only a general aid for a Google Cloud API that is disabled in the project your client ID belongs to (not from the source's resolution); with gcloud:

```bash
gcloud services enable my-consumed-service
```

## Options / Props

### Configuration and authentication errors

| Message | Cause | Resolution |
|---|---|---|
| `/GOOG/MSG 461: Insufficient privileges for execution` | User lacks SDK authorizations. | Find the missing authorizations with `SU53`; ask your SAP security administrators. |
| ``/GOOG/MSG: 403 - Permission `iam.serviceAccountTokenCreator` denied on resource (or it may not exist)`` | Typically cross-project: the VM's service account (caller) cannot create tokens for the service account in `/GOOG/CLIENT_KEY` (identity to impersonate). | Grant the source service account `Service Account Token Creator` on the target service account; set the source VM scope to `https://www.googleapis.com/auth/cloud-platform` (restart the VM after a change); check the client key's **Google Cloud Service Account Name** and **Google Cloud Project Identifier** hold the target values. |
| `Node text not found` in the `SPRO` menu of version 1.13 | Product bundle 1.13 included an unreferenced, non-functional node. | Import the deletion transport request from the Cloud Storage bucket named in the source (https://storage.googleapis.com/cloudsapdeploy/connectors/abapsdk/hotfix/Unreferenced%20SPRO%20Node%20Deletion%20TR.zip; see its `README.md`), before or after updating to 1.14. Versions 1.12 or earlier are not affected: update directly to 1.14 with the main and OAuth transport requests. |
| `/GOOG/MSG : 461 - Bad Request: Client key is not found in /GOOG/CLIENT_KEY table` | No valid client key. | Maintain a valid client key; pass it in `iv_key_name` when instantiating the stub. |
| `/GOOG/MSG : 461 - Log Object not maintained in TCode SLG0` / `Log SubObject not maintained in TCode SLG0` | Invalid default log object or subobject in `/GOOG/LOG_CONFIG`, or an invalid one passed in `iv_log_object` / `iv_log_subobject`. | Make sure a valid log object or subobject exists in the SAP system. |
| `/GOOG/MSG : 461 - Destination does not exist exception occurred in reading RFC destination` | In `/GOOG/SERVIC_MAP`, the RFC destination for the client key does not exist. | Create the RFC destinations. |
| `/GOOG/MSG : 461 - Invalid RFC Destination GOOGLE_API exception occurred in reading RFC destination` | Connection type not `G - HTTP connection to external server`, service number `443` missing, or Default SSL Client (Standard) inactive; in version 1.16 or later, also a dialog or background user without `S_RFC_ADM` with `ACTVT = 03` (display) on the configured `RFCDEST`. | Fix those (for the authorization, add it to the roles of those users); for a metadata server destination on SAP on Google Cloud the service number is `80`. |
| `/GOOG/MSG : 461 - ERROR_MESSAGE exception occurred during the request creation` | The SAP system cannot create an HTTP client object. | Configure ICM for HTTP communication with external servers. |
| `/GOOG/MSG: 461 - Secret Manager Client Key not maintained in table /GOOG/CLIENT_KEY ERROR_MESSAGE` | `Authorization Parameter 1` or `2` missing for class `/GOOG/CL_AUTH_API_KEY_SM`. | Set the missing parameter. |
| `/GOOG/MSG: 461 - SSF Application APPLICATION_NAME is not set up in the system ERROR_MESSAGE` | `Authorization Parameter 1` missing for class `/GOOG/CL_AUTH_API_KEY_SSF`. | Set it. |
| `/GOOG/MSG: 461 - Method call of /GOOG/IF_AUTH~GET_ACCESS_TOKEN failed; the class CLASS_NAME does not exist` | Wrong `Authorization Class`. | Maintain the correct class. |
| `/GOOG/MSG: 404 - Not Found` | RFC destinations misconfigured (for example an invalid endpoint). | Check the RFC destinations. |
| `DESCRIPTION_OF_ISSUE while signing JWT using profile KEY_FILE_NAME.pse. Check JWT config in STRUST` | JWT configuration or service account key wrong in `STRUST`. | Re-check the JWT setup. |
| `Bad Request invalid_grant. Invalid JWT Signature` | The PSE or P12 key imported in `STRUST` does not belong to the service account set for JWT signing (`JWT_SERVC_ACCT`). | Import the correct key file. |
| `/GOOG/MSG : 417 - Direct connect to googleapis.com/oauth:443 failed: NIEHOST_UNKNOWN (-2)` | The authentication RFC destination has an invalid target host. | Create a destination from sample `GOOG_OAUTH2_TOKEN` with **Host** `oauth2.googleapis.com` and **Path Prefix** `/token`; add proxy details if needed. |
| `OAuth RFC HTTP Destination not maintained in /GOOG/SERVIC_MAP` | OAuth 2.0 destination missing from the service mapping. | Add it to `/GOOG/SERVIC_MAP`. |
| `/GOOG/MSG: 421 - SSL handshake with iamcredentials.googleapis.com: 443 failed: SSSLERR_PEER_CERT_UNTRUSTED` (and in `SMICM`: `The chain of certificates is incomplete or untrusted, missing certificate of CN-GTS Root R4.`) | Latest Google root CA certificates not correctly installed in `STRUST`. | Download all latest root CA certificates from the Google Trust Services repository and upload them to `STRUST`; do not reuse existing ones. |
| `/GOOG/MSG: 503 - HTTP Communication Failure - SSL client SSL Client (Standard)` | On Google Cloud: wrong **Target Host** in an RFC destination from `/GOOG/SERVIC_MAP`. | Check the destinations. |
| `/GOOG/MSG: 503 - HTTP Communication Failure exception occurred during the request sending` | Connectivity issues. | Validate the network; check the ICM trace in `SMICM` (SAP Note [2351619 - How to take SMICM trace?](https://me.sap.com/notes/0002351619)). |
| `/GOOG/MSG: 503 - HTTP Communication Failure exception occurred during the response receiving` | SSL not activated in the RFC destinations, or SSL handshake failed. | For handshake failure `SSLERR_SERVER_CERT_MISMATCH` in `SMICM`, enable client-side TLS SNI: set profile parameter `icm/HTTPS/client_sni_enabled` or `ssl/client_sni_enabled` to `TRUE` (depends on your NetWeaver kernel; the kernel must support it). SAP Notes [510007](https://launchpad.support.sap.com/#/notes/510007), [2582368](https://launchpad.support.sap.com/#/notes/2582368), [2124480](https://launchpad.support.sap.com/#/notes/2124480). |
| `The caller does not have permission` | Authenticated, but no permission on the API resource. | Make sure the resource is shared with your Google account credentials and retry the request. |
| `Google API_NAME API has not been used in project PROJECT_ID before or it is disabled` | OAuth 2.0 client ID from one project used for an API enabled in another project (not allowed even in one organization). | Create the client ID in the project where the API is enabled. |
| `/GOOG/MSG : 461 - OAuth 2.0 Client Profile CLIENT_PROFILE_NAME is assigned to multiple OAuth 2.0 clients` | `Authorization Parameter 2` empty although the profile has several clients. | Give each client a unique configuration name and set it in `Authorization Parameter 2`. |
| `/GOOG/MSG : 461 - No refresh token available for current user` | OAuth refresh token not granted for the client ID. | Request tokens for the client ID (`OA2C_GRANT`). |
| `Access blocked: This app's request is invalid (Error 400: redirect_uri_mismatch)` | Authorized redirect URI wrong or missing in the OAuth client ID credentials. | Read the **Redirection URI** from `OA2C_CONFIG` and enter it under **Authorized redirect URIs** of the Web application client ID. |
| `/GOOG/MSG : 406 - IcmIConnCheckClientEnabled: Connect for protocol HTTP denied by configuration HTTP Response` | HTTP port missing. | Both HTTP and HTTPS ports must exist and be active (`SMICM` > **Goto > Services**); the metadata server is reachable only over HTTP. |
| `/GOOG/MSG: 403 - Request had insufficient authentication scopes` | On Google Cloud: the VM service account lacks the scope. | Stop the VM, edit the service account's **Access scopes** to full access to all Cloud APIs, save and start the VM. |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/troubleshooting (v1.16; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0).
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/services/enable (gcloud 593.0.0 help); the source does not offer this command; its resolution for the "API has not been used" error is a client ID in the project where the API is enabled (Adapted from the official docs: decoupled from that error). The source also shows console click-paths (omitted). Replace the placeholder service name.
- The RFC destination default-certificate option is written `DFAULT SSL Client (Standard)` in the source.
- Community help: https://discuss.google.dev/tags/c/google-cloud/14/abap-sdk; with diagnostics (https://docs.cloud.google.com/sap/docs/abap-sdk/latest/getting-support-diag-info) contact Cloud Customer Care (https://docs.cloud.google.com/sap/docs/getting-support). A JWT community article is linked in the source: https://medium.com/google-cloud/setting-up-jwt-based-authentication-in-abap-sdk-for-google-cloud-e42eb4ff1432.
- Changing VM scopes, importing certificates in `STRUST` and changing ICM profile parameters affects a production SAP system; test in a non-production system first.

## Related

- [troubleshooting-btp.md](./troubleshooting-btp.md)
- [install-config-prerequisites.md](./install-config-prerequisites.md)
- [config-tables-logging-and-token-cache.md](./config-tables-logging-and-token-cache.md)
