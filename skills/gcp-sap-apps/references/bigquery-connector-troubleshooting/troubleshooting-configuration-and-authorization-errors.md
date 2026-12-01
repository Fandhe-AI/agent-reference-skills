---
source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/troubleshooting
---

# Common configuration issues: client key, RFC destination, SSL, scope and permission errors

Causes and resolutions for `/GOOG/MSG` 400 / 401 / 403 / 404 / 418 / 110 errors raised during initial setup of the BigQuery Connector for SAP (version 2.15, latest). Most of them are fixed by checking the `/GOOG/CLIENT_KEY`, `/GOOG/SERVIC_MAP` and `SM59` RFC destination settings.

## Signature / Usage

### Find the Google Cloud Key Name and RFC destinations (used by most fixes)

1. In the SAP GUI, enter the `/GOOG/SLT_SETTINGS` transaction preceded by `/n`:

```text
/n/GOOG/SLT_SETTINGS
```

2. For the mass transfer ID that failed in `LTRC`, note the **Google Cloud Key Name**.
3. Transaction `SM30`: open table `/GOOG/CLIENT_KEY` (client key settings) or table `/GOOG/SERVIC_MAP` (RFC destination names for that key name).
4. Transaction `SM59`: open the RFC destination (HTTP connections to External Servers, type `G`).

An alternative lookup in some issues: transaction `SE38`, report `/GOOG/R_SLT_SETTINGS`, open the mass transfer ID of the `LTRC` transaction and note the **Google Cloud Key Name** column.

### OS command for access token not working in SAP LT Replication Server

Cause: most likely missing environment variables required by the OS command. Resolution: confirm the OS command is configured correctly; run `printenv` from the OS as `SID_LCadm` and from SAP transaction `SM69` and compare the output. If variables from `SM69` are incomplete, restart SAP LT Replication Server to register the variables.

### `/GOOG/MSG: 400 - Bad Request Request contains an invalid argument`

Cause: for an SAP workload on Google Cloud, the access scope in `/GOOG/CLIENT_KEY` is not valid. Resolution: in `/GOOG/CLIENT_KEY` for the noted key name, make sure the **Scope** field matches the access scope given in "Specify access settings in `/GOOG/CLIENT_KEY`" (https://docs.cloud.google.com/sap/docs/bq-connector/latest/authentication-access-token#specify-clientkey-table), with no space in the field. Rerun replication.

### `/GOOG/MSG : 400 - ICM_HTTP_CONNECTION_FAILED`

Cause: in the RFC destinations used for Google Cloud APIs (https://docs.cloud.google.com/sap/docs/bq-connector/latest/planning#rfc_destinations), **Path Prefix** or **Target Host** is incorrect. Resolution: in `/GOOG/SERVIC_MAP` note the RFC destination names; in `SM59` open each destination, **Technical Settings** tab, verify **Target Host** and **Path Prefix**, and make sure **Path Prefix** has leading and trailing forward slashes (`/`) where applicable. Rerun replication or initial load.

### `/GOOG/MSG : 401 - Unauthorized Request is missing required authentication credential. Expected OAuth 2 access to ken, login coo` and `/GOOG/MSG: 110 - HTTPIO_PLG_CANCELED`

Cause: the HTTP port configuration is missing. Both HTTP and HTTPS ports must be created and active in the SAP system, because VM metadata is on a metadata server reachable only over an HTTP port (https://docs.cloud.google.com/compute/docs/metadata/overview). Resolution: in `SMICM` choose **Goto** > **Services** and make sure the HTTP and HTTPS ports are created and active (a green check in **Actv**). Rerun replication. HTTP(S) settings in ICM: https://help.sap.com/doc/saphelp_nw73ehp1/7.31.19/en-US/4c/5bdafa97817511e10000000a42189b/frameset.htm.

### `/GOOG/MSG : 401 - ICM_HTTP_CONNECTION_BROKEN`, `/GOOG/MSG: 403 - SSL is required to perform this operation`

Cause: for an SAP workload on Google Cloud, SSL is not activated in the RFC destinations. Resolution: for each RFC destination from `/GOOG/SERVIC_MAP`, in `SM59` open the **Logon and Security** tab, make sure **SSL Certificate** is **DFAULT SSL Client (Standard)** (spelled as in the source) and **Service No.** is `443`. Rerun replication.

### `/GOOG/MSG: 403 - Request had insufficient authentication scopes`

Cause: for a workload on Google Cloud, the service account in `/GOOG/CLIENT_KEY` lacks the scope to access BigQuery. Resolution: make sure **Service Account Name** in `/GOOG/CLIENT_KEY` is `default`; in the Compute Engine **VM instances** page stop the VM that hosts SAP LT Replication Server, click **Edit**, edit the service account **Access scopes** to enable BigQuery access, save, start the VM, make sure SAP LT Replication Server is running, and rerun replication.

### `/GOOG/MSG: 403 - Access Denied: Dataset PROJECT_ID:DATASET_NAME: Permission bigquery.tables.created denied on dataset`

Cause: the service account in `/GOOG/CLIENT_KEY` lacks permissions for the BigQuery API. Resolution: note **Service Account Name** in `/GOOG/CLIENT_KEY`, open it on the IAM **Service accounts** page and ensure it has the IAM roles the connector requires (https://docs.cloud.google.com/sap/docs/bq-connector/latest/planning#security-gcp-iam). Rerun replication.

### `/GOOG/MSG: 404 - Not Found`

Cause: the path prefix in the RFC destinations is not correct, so SAP calls a non-existent endpoint on the Google Cloud API host. Resolution: as for `ICM_HTTP_CONNECTION_FAILED` (verify **Target Host** and **Path Prefix**, with leading and trailing `/`). Rerun replication.

### `/GOOG/MSG: 404 - Table PROJECT_ID:DATASET_NAME.TABLE_NAME not found`

Cause: **Target Host** in the RFC destinations does not match any DNS name in Cloud DNS. Resolution: note the key name and RFC destination names (via `SE38` report `/GOOG/R_SLT_SETTINGS`, `SM30` and `/GOOG/SERVIC_MAP`), note **Target Host** of the destinations for the BigQuery and IAM APIs in `SM59`, then on the Cloud DNS page open the private zone with the DNS records for the Private Service Connect endpoints created for the connector and ensure a record with a matching **DNS name** exists for each target host. Rerun replication.

### `/GOOG/MSG: 404 - Not Found Requested entity was not found`

Cause: for a workload on Google Cloud, the service account in `/GOOG/CLIENT_KEY` is not valid. Resolution: make sure **Service Account Name** is the email address of the service account created for the connector in "Create a service account" (https://docs.cloud.google.com/sap/docs/bq-connector/latest/authentication-access-token#create-service-account-target-project). Rerun replication.

### `/GOOG/MSG: 418` - Data transfer failed with error message from SAP (for example `No OS command defined for the key`)

The source introduces the causes as applying to an SAP workload that is not running on Google Cloud: an OS command that prints the access token not configured correctly, or an RFC not configured correctly. Its RFC subsection, however, says the RFC cause applies to a workload that is running on Google Cloud (see Notes).

- OS command: you created an OS command to print the token but did not add it to the access settings in `/GOOG/CLIENT_KEY`, or the `SM69` command failed to get a token from Google Cloud. Resolution: make the **Command name** field in `/GOOG/CLIENT_KEY` match the command you created.
- RFC (workload on Google Cloud): the **Target Host** value in the RFC destinations is incorrect. Resolution: via `SE38` report `/GOOG/R_SLT_SETTINGS` note the key name, in `SM30` display `/GOOG/CLIENT_KEY`, find the RFC destination names in `/GOOG/SERVIC_MAP`, in `SM59` correct **Target Host**, and rerun replication.

## Notes

- Source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/troubleshooting (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The `/n/GOOG/SLT_SETTINGS` block appears in many issues in the source and is given once here. Several steps (restarting SAP LT Replication Server, stopping the VM that hosts it, changing access scopes) affect a running SAP system; try them in a non-production environment first.
- Source inconsistency: for the `418` error, the source's introduction says the causes apply to an SAP workload "that is not running on Google Cloud", while its "RFC is not configured correctly" subsection says "For your SAP workload that is running on Google Cloud". Both are kept as written; the RFC `Target Host` check is listed with its subsection's condition (workload on Google Cloud), and no source settles which applies.
- Source typo kept verbatim: "DFAULT SSL Client (Standard)". The 401 message text "access to ken, login coo" is the error message as the source writes it.
- Boundary: VM access scopes and service accounts are covered by the gcp-compute and gcp-foundation skills; Private Service Connect and Cloud DNS by gcp-networking; IAM roles for BigQuery by gcp-bigquery.

## Related

- [troubleshooting-http-ssl-and-data-errors.md](./troubleshooting-http-ssl-and-data-errors.md)
- [troubleshooting-overview-logging-and-support.md](./troubleshooting-overview-logging-and-support.md)
- Authentication (category `bigquery-connector-authentication`): https://docs.cloud.google.com/sap/docs/bq-connector/latest/authentication
