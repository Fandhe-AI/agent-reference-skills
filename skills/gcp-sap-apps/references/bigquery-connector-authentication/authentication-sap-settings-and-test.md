---
source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/authentication-access-token
---

# SAP-side authentication settings: TLS, /GOOG/CLIENT_KEY, RFC destinations and test

SAP-side settings shared by the access token, JWT and JWT project-specific authentication methods of the BigQuery Connector for SAP: TLS/SSL and HTTPS, the `/GOOG/CLIENT_KEY` client key record, RFC destinations with the `/GOOG/SERVIC_MAP` mapping, proxy, HTTP compression, Private Service Connect endpoints, ICM ports (access token method only), and the access token test (access token method).

## Signature / Usage

### Set up TLS/SSL certificates and HTTPS

1. Follow the Google Trust Services advice (https://pki.goog/faq/#connecting-to-google); at a minimum download all root CA certificates from the Google Trust Services repository (https://pki.goog/repository/). Update the system root certificate store every six months; changes are announced at https://pki.goog/updates/ (RSS feed available).
2. In the SAP GUI, use transaction `STRUST` to import the root CA certificates into the `SSL client SSL Client (Standard)` PSE folder (SAP Help: https://help.sap.com/viewer/e73bba71770e4c0ca5fb2a3c17e8e229/LATEST/en-US/49250a3467cd3895e10000000a421937.html).
3. On the SAP LT Replication Server host, make sure firewall rules or proxies allow HTTPS egress to the Google Cloud API endpoints of your path (table below).

### Specify access settings in `/GOOG/CLIENT_KEY`

In the SAP GUI enter transaction `SM30`, select the `/GOOG/CLIENT_KEY` configuration table and enter the field values (table below). The settings are stored as one record in `/GOOG/CLIENT_KEY`.

### Configure RFC destinations

Use RFC destinations (transaction `SM59`) to connect to Google Cloud; create new destinations by copying the sample destinations and note their names.

1. For each destination set **Connection Type** to `G - HTTP connection to external server`.
2. **Technical Settings** tab: **Target Host** is the Google Cloud API hostname; **Path Prefix** is the resource path (the required prefixes are in the "RFC destinations" section of the planning guide, category bigquery-connector-planning, https://docs.cloud.google.com/sap/docs/bq-connector/latest/planning#rfc_destinations); **Service No.** `443`.
3. **Logon & Security** tab: **SSL Certificate** is **DFAULT SSL Client (Standard)**.
4. Optionally configure proxy settings, HTTP compression and Private Service Connect endpoints. Save.
5. Click **Connection Test**. A response containing `404 Not Found` is acceptable and expected because the endpoint corresponds to a Google Cloud service and not a specific resource; it indicates the service is reachable.
6. In transaction `SM30`, note the **Name** of the `/GOOG/CLIENT_KEY` record and create the `/GOOG/SERVIC_MAP` entries (table below). Replace `CLIENT_KEY_NAME` with that name.

### Configure proxy settings, HTTP compression and Private Service Connect

- Proxy: `SM59`, select the RFC destination that targets IAM, **Technical Settings** tab, fill **HTTP Proxy Options**; repeat for the destination that targets BigQuery.
- HTTP compression: `SM59`, destination that targets BigQuery, **Special Options** tab, **HTTP Version** `HTTP 1.1`, choose a **Compression** value.
- Private Service Connect: create the endpoints for BigQuery and IAM in your project; in the respective RFC destinations enter the endpoint name as **Target Host**, keep **Service No.** `443` and **SSL Certificate** **DFAULT SSL Client (Standard)**. Skip this to keep the default public API endpoints. The planning guide says Private Service Connect is not supported for a connector running on a host outside Google Cloud, although the JWT authentication guides (hosts outside Google Cloud) give these steps; see the Source inconsistency note below and in the planning category.

### Validate the HTTP and HTTPS ports in ICM (access token method, SAP on Compute Engine)

This check appears only in the access token source; the JWT and JWT project-specific sources have no such step. VM metadata is stored on a metadata server that is only reachable through an HTTP port, so an HTTP port and an HTTPS port must both be active. In the SAP GUI enter `SMICM`, then **Goto** > **Services**; a green check in the **Actv** column indicates the ports are active (https://help.sap.com/doc/saphelp_nw73ehp1/7.31.19/en-US/4c/5bdafa97817511e10000000a42189b/frameset.htm).

### Test Google Cloud authentication and authorization (access token method)

From the SAP LT Replication Server host VM, in a command-line shell as the `sidadm` user:

1. Request the first access token from the metadata server of the host VM:

```bash
curl "http://metadata.google.internal/computeMetadata/v1/instance/service-accounts/default/token" -H "Metadata-Flavor: Google"
```

The response is similar to the following; copy `ACCESS_TOKEN_STRING_1` into the next command:

```json
{"access_token":"ACCESS_TOKEN_STRING_1",
"expires_in":3599,"token_type":"Bearer"}
```

2. Request the second access token from the IAM API, replacing `SERVICE_ACCOUNT` (the service account created for the connector) and `ACCESS_TOKEN_STRING_1`:

Adapted (not in the official docs): the `--data` value is quoted with single quotes; the source writes it as `"{"scope":...}"`, whose inner double quotes end the shell string.

```bash
curl --request POST \
"https://iamcredentials.googleapis.com/v1/projects/-/serviceAccounts/SERVICE_ACCOUNT:generateAccessToken" \
  --header "Authorization: Bearer ACCESS_TOKEN_STRING_1" \
  --header "Accept: application/json" \
  --header "Content-Type: application/json" \
  --data '{"scope":["https://www.googleapis.com/auth/bigquery"],"lifetime":"300s"}' \
  --compressed
```

The response, similar to the following, holds the second token; copy the `accessToken` value (`ACCESS_TOKEN_STRING_2`) into the next command:

Adapted (not in the official docs): the source shows this response with the metadata server's fields (`access_token`, `expires_in`, `token_type`); `generateAccessToken` returns `accessToken` and `expireTime`.

```json
{"accessToken":"ACCESS_TOKEN_STRING_2","expireTime":"EXPIRE_TIME"}
```

3. Retrieve information about the BigQuery dataset, replacing `PROJECT_ID`, `DATASET_NAME` and `ACCESS_TOKEN_STRING_2` (skip this step for replication to Cloud Storage):

```bash
curl "https://bigquery.googleapis.com/bigquery/v2/projects/PROJECT_ID/datasets/DATASET_NAME" \
-H "Accept: application/json" -H "Authorization: Bearer ACCESS_TOKEN_STRING_2"
```

If authentication is configured correctly, information about the dataset is returned. Otherwise see the BigQuery Connector for SAP troubleshooting guide (https://docs.cloud.google.com/sap/docs/bq-connector/latest/troubleshooting).

## Options / Props

### API endpoints the SAP LT Replication Server host must reach

| Replication path | Endpoints |
|---|---|
| CDC replication through Pub/Sub | `https://pubsub.googleapis.com`, `https://bigquery.googleapis.com`, `https://iamcredentials.googleapis.com` |
| Streaming data replication | `https://bigquery.googleapis.com`, `https://iamcredentials.googleapis.com` |
| File-based replication to Cloud Storage | `https://storage.googleapis.com`, `https://iamcredentials.googleapis.com` |

### `/GOOG/CLIENT_KEY` fields

| Field | Data type | Access token | JWT | JWT project-specific |
|---|---|---|---|---|
| Name | String | Descriptive unique name such as `BQC_CKEY`; identifies the access configuration | same | same |
| Service Account Name | String | Email address of the service account created for the connector, e.g. `sap-example-svc-acct@example-project-123456.iam.gserviceaccount.com` | same (service account for authorization) | Email address of the project-specific service account |
| Scope | String | `https://www.googleapis.com/auth/cloud-platform` (as recommended by Compute Engine, https://docs.cloud.google.com/compute/docs/access/service-accounts#scopes_best_practice); corresponds to **Allow full access to all Cloud APIs** on the host VM | `https://www.googleapis.com/auth/cloud-platform` | `https://www.googleapis.com/auth/cloud-platform` |
| Project ID | String | ID of the project that contains the target BigQuery dataset | same | same |
| Command name | String | Leave blank | Leave blank | Leave blank |
| Authorization Class | String | `/GOOG/CL_GCP_AUTH_GOOGLE` | `/GOOG/CL_GCP_AUTH_JWT` | `/GOOG/CL_GCP_AUTH_JWT` |
| Authorization Field | Not applicable | Leave blank | Leave blank | Leave blank |
| Token Caching | Boolean | Whether tokens retrieved from Google Cloud are cached; enable after configuration and connection test | Leave blank | Leave blank |
| Token Refresh Seconds | Integer | Seconds before a token expires and must be refreshed; default `3500`; `1` to `3599` overrides the default, `0` uses the default; the default can be changed with the `CMD_SECS_DEFLT` parameter in the advanced settings (https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations#advanced-settings) | Leave blank | Leave blank |
| Authorization Parameter 1 | String | Leave blank | Leave blank | Name of the SSF application created for the project |
| Authorization Parameter 2 | String | Leave blank | Leave blank | Leave blank |

### `/GOOG/SERVIC_MAP` entries

| Google Cloud Key Name | Google Service Name | RFC Destination (sample name for testing) | Methods |
|---|---|---|---|
| `CLIENT_KEY_NAME` | `bigquery.googleapis.com` | RFC destination that targets BigQuery (`GOOG_BIGQUERY`) | all |
| `CLIENT_KEY_NAME` | `pubsub:v1` | RFC destination that targets Pub/Sub (`GOOG_PUBSUB`) | all |
| `CLIENT_KEY_NAME` | `storage.googleapis.com` | RFC destination that targets Cloud Storage (`GOOG_STORAGE`) | all |
| `CLIENT_KEY_NAME` | `iamcredentials.googleapis.com` | RFC destination that targets IAM (`GOOG_IAMCREDENTIALS`) | all |
| `CLIENT_KEY_NAME` | `googleapis.com/oauth2` | RFC destination that targets the Google OAuth 2.0 Token endpoint, used for exchanging JWTs for access tokens (`GOOG_OAUTH2_TOKEN`) | JWT, JWT project-specific |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/authentication-access-token (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/authentication-jwt (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/authentication-jwt-project-specific-sa (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the source writes the IAM request as `--data "{"scope":["https://www.googleapis.com/auth/bigquery"],"lifetime":"300s"}"`, which breaks the shell quoting; the same applies to the Windows variant. The Windows (PowerShell) variants of the three `curl` commands and the Google Cloud console forms are omitted.
- The sample RFC destinations `GOOG_IAMCREDENTIALS` and `GOOG_BIGQUERY` (access token) and `GOOG_OAUTH2_TOKEN`, `GOOG_IAMCREDENTIALS`, `GOOG_BIGQUERY` (JWT) are imported with the connector transport; copy them rather than editing them. The project-specific JWT source does not name the imported samples but lists the same `SERVIC_MAP` rows.
- For CDC replication through Pub/Sub, create an RFC destination for the regional Pub/Sub endpoint (https://docs.cloud.google.com/pubsub/docs/reference/service_apis_overview#list_regional_endpoints) where the SAP system and BigQuery dataset are located to avoid inter-region data transfer costs.
- Private Service Connect for BigQuery and IAM is configured only in the RFC destinations; see the planning notes for the limitation on hosts outside Google Cloud.
- Source inconsistency: the planning source (https://docs.cloud.google.com/sap/docs/bq-connector/latest/planning) says Private Service Connect is not supported for a connector on a host outside Google Cloud, but the JWT authentication sources, which are for such hosts, give Private Service Connect steps for BigQuery and IAM. No source settles it; confirm with Cloud Customer Care before relying on it from outside Google Cloud.
- The metadata server request in the test uses plain HTTP because the metadata server is only reachable through an HTTP port; the `Authorization: Bearer` tokens are short-lived: the metadata server token reports `expires_in` 3599 seconds, and the IAM token is requested with `"lifetime":"300s"` and returns its expiry as `expireTime`.
- Corrected from the official docs: the source shows the `generateAccessToken` response as `{"access_token":...,"expires_in":3599,"token_type":"Bearer"}`; the IAM Service Account Credentials API returns `accessToken` and `expireTime` (`GenerateAccessTokenResponse`, covered by the gcp-foundation skill).
- SAP Notes, copied as written in the source: [SAP Note 510007 - Additional considerations for setting up TLS/SSL on Application Server ABAP](https://launchpad.support.sap.com/#/notes/510007); [SAP Note 1037677 - HTTP compression compresses certain documents only](https://launchpad.support.sap.com/#/notes/1037677) (analyze the profile parameters that affect compression in a test environment before enabling it in production).
- Changing `/GOOG/CLIENT_KEY`, `SM59` destinations and host VM settings affects a running replication; try changes in a non-production system first.
- Boundary: Private Service Connect and Cloud Interconnect belong to the gcp-networking skill; Secret handling and service account keys to gcp-security / gcp-foundation.

## Related

- [access-token-authentication.md](./access-token-authentication.md)
- [jwt-authentication.md](./jwt-authentication.md)
- [jwt-project-specific-service-accounts.md](./jwt-project-specific-service-accounts.md)
