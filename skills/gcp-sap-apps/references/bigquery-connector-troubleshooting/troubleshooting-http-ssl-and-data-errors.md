---
source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/troubleshooting
---

# HTTP 413 / 503, SSL handshake, JWT and certificate errors, data conversion and configuration lookup errors

Causes and resolutions for chunk-size, HTTP communication, TLS / SNI, JWT signing, root CA certificate, dataset / mass transfer / client key lookup and field conversion errors of the BigQuery Connector for SAP (version 2.15, latest).

## Signature / Usage

### SAP LT Replication Server support for database data types

Depending on your SAP software versions, SAP LT Replication Server might not support some data types in a source database. See the *Important Considerations* section of SAP Note 1605140 - SAP Landscape Transformation Replication Server (SLT) (https://launchpad.support.sap.com/#/notes/1605140).

### `/GOOG/MSG: 413 - Request Entity Too Large`

Cause: the byte size of the chunk sent by the connector exceeded the maximum byte size for HTTP requests that BigQuery accepts (large table records or lots of data per record). Resolution: reduce the chunk size for your table by running transaction `/GOOG/SLT_SETTINGS`, or enable dynamic chunk size to adjust it automatically. See "Chunk size in BigQuery Connector for SAP" (https://docs.cloud.google.com/sap/docs/bq-connector/latest/planning#chunk-size-bqc4sap) and "Dynamic chunk size" (https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations#dynamic-chunk-size).

### `/GOOG/MSG: 503 - HTTP Communication Failure - SSL client SSL Client (Standard)`

Cause: for an SAP workload on Google Cloud, **Target Host** in the RFC destinations (https://docs.cloud.google.com/sap/docs/bq-connector/latest/planning#rfc_destinations) is incorrect. Resolution: follow the "RFC is not configured correctly" steps for `/GOOG/MSG: 418` in the configuration errors page of this category.

### `/GOOG/MSG: 503 - HTTP Communication Failure exception occurred during the request sending`

Cause: connection or network issues. Resolution: validate your connection and make sure the network is set up correctly, runs without errors, and is not congested.

### `/GOOG/MSG: 503 - HTTP Communication Failure exception occurred during the response receiving`

Possible causes:

- SSL is not activated in your RFC destinations: see the resolution of `/GOOG/MSG: 403 - SSL is required to perform this operation` (configuration errors page).
- SSL handshake failed: the certificate presented by the TLS server is not valid for the target hostname supplied by SAP LT Replication Server, possibly because client-side sending of the optional TLS extension SNI is not implemented on your NetWeaver kernel. In transaction `SMICM`, look for the return code `SSLERR_SERVER_CERT_MISMATCH`. If you find it, enable sending of TLS extension SNI and make sure your NetWeaver kernel implements client-side sending of the optional TLS extension SNI. Set the profile parameter `icm/HTTPS/client_sni_enabled` or `ssl/client_sni_enabled` to `TRUE`, depending on your NetWeaver kernel version. SAP references:
  - SAP Note 510007 - Additional considerations for setting up SSL on Application Server ABAP (https://launchpad.support.sap.com/#/notes/510007)
  - SAP Note 2582368 - SapSSL update for client-side sending of TLS extension SNI by saphttp, sapkprotp (https://launchpad.support.sap.com/#/notes/2582368)
  - SAP Note 2124480 - ICM / Web Dispatcher: TLS Extension Server Name Indication (SNI) as client (https://launchpad.support.sap.com/#/notes/2124480)
- The chunk byte size exceeded the maximum for HTTP requests that BigQuery accepts: resolve as for `413` above.

### Authentication error due to root CA certificates not being valid

Symptoms: `/GOOG/MSG: 421 - SSL handshake with iamcredentials.googleapis.com: 443 failed: SSSLERR_PEER_CERT_UNTRUSTED` (spelled as in the source); in `SMICM`: `ERROR: The chain of certificates is incomplete or untrusted, missing certificate of CN-GTS Root R4.`

Cause: the latest Google root CA certificates are not correctly installed in `STRUST`. Resolution: download all latest root CA certificates from the Google Trust Services repository (https://pki.goog/repository/) and upload them in `STRUST`; do not use existing certificates. See "Authenticate with JSON Web Tokens: Set up TLS/SSL certificates" (https://docs.cloud.google.com/sap/docs/bq-connector/latest/authentication-jwt#jwt-set-up-ssl) or "Authenticate with access tokens: Set up TLS/SSL certificates" (https://docs.cloud.google.com/sap/docs/bq-connector/latest/authentication-access-token#set_up_tlsssl_certificates_and_https).

### JWT errors (SAP workloads outside Google Cloud)

- `` DESCRIPTION_OF_ISSUE while signing JWT using profile KEY_FILE_NAME.pse. Check JWT config in `STRUST` ``: the JWT configuration and service account key settings in `STRUST` are not correct. Confirm them as in "Authenticate using JWT to obtain access tokens" (https://docs.cloud.google.com/sap/docs/bq-connector/latest/authentication-jwt).
- `Bad Request invalid_grant. Invalid JWT Signature`: the PSE or P12 key file imported into `STRUST` does not belong to the service account used to sign the JWT. Import the correct key file ("Import the service account key into STRUST": https://docs.cloud.google.com/sap/docs/bq-connector/latest/authentication-jwt#jwt-import-service-account-key-strust).
- `/GOOG/MSG : 400 - Bad Request invalid_grant Invalid grant: account not found` (cannot connect to Google Cloud APIs): the service account used for JWT signing is incorrect or lacks permissions. Make sure the service account is maintained against the parameter `JWT_SERVC_ACCT` in table `/GOOG/BQ_PARAM` ("Enable JWT signing for the service account on the SAP LT Replication Server host": https://docs.cloud.google.com/sap/docs/bq-connector/latest/authentication-jwt#jwt-enable-jwt-signing-service-account).
- `` OAuth RFC HTTP Destination not maintained in `/GOOG/SERVIC_MAP` ``: the RFC destination for OAuth 2.0 is missing in `/GOOG/SERVIC_MAP`. Update it and rerun the load ("Specify RFC destinations in `/GOOG/SERVIC_MAP`": https://docs.cloud.google.com/sap/docs/bq-connector/latest/authentication-jwt#configure_rfc_destinations).

### `/GOOG/MSG: 404 - Not found: Dataset DATASET_NAME`

When validating Google Cloud security or loading data into a BigQuery table. Causes: the BigQuery dataset was not created yet; the dataset name in the mass transfer configuration is wrong; the replication configuration in SAP LT Replication Server needs to be activated. Resolutions: confirm the dataset exists in BigQuery; check that the dataset name in the mass transfer configuration equals the BigQuery dataset name; run `LTRC` and deactivate and reactivate the replication configuration.

### `Mass Transfer Key can not be found for Mass Transfer ID XXX`

Message: `/GOOG/SLT: Mass Transfer Key can not be found for Mass Transfer ID XXX`. Causes: no mass transfer configuration exists for the mass transfer ID; the corresponding replication configuration is not active. Resolution, one of: run the `/GOOG/SLT_SETTINGS` transaction and confirm the mass transfer ID is correctly specified; run `LTRC` and deactivate and reactivate the replication configuration.

Enter the settings transaction in the SAP GUI as:

```text
/n/GOOG/SLT_SETTINGS
```

### `/GOOG/MSG : Client key is not found in /GOOG/CLIENT_KEY table`

A load or replication does not start. Cause: the client key does not exist or was specified incorrectly in the mass transfer configuration of `/GOOG/SLT_SETTINGS`. Resolution: create the client key with `SM30`, or correct the client key value in the mass transfer configuration in `/GOOG/SLT_SETTINGS`.

### `/GOOG/SLT : Unable to interpret VALUE as a BOOLEAN`

Cause: a source table field is mapped to the BigQuery data type `BOOLEAN`, but the source data does not resolve to a boolean. Resolution: in `/GOOG/SLT_SETTINGS`, change the data type the source field is mapped to, or remove the data type mapping and accept the default data type.

### `/GOOG/SLT: Failed to convert field SAP_FIELD_NAME value to field BIGQUERY_FIELD_NAME: ERROR_DETAILS`

Cause: the source field contains an invalid value, or it is mapped to a BigQuery data type that is not valid for its data. Resolution: in `/GOOG/SLT_SETTINGS`, change the data type mapping or remove it and accept the default mapping.

### `/GOOG/MSG: DESCRIPTION_OF_ISSUE error occurred in chunk ranging START_INDEX_OF_FAILED_CHUNK - END_INDEX_OF_FAILED_CHUNK`

Cause: more than one is possible, including `Invalid JSON Payload`, `Quota Exceeded`, `Request Entity Too Large` or `HTTP Communication Failure`. The message shows the start and end index of the chunk that failed. It is shown when the `BREAK` flag is not set in `/GOOG/SLT_SETTINGS`: without `BREAK`, the connector keeps sending the next chunk even after an error.

Resolutions:

- For `Quota Exceeded`, `Request Entity Too Large` or `HTTP Communication Failure`, follow the `413` and the two `503 - HTTP Communication Failure` entries above.
- Stop the current load, delete the target table from BigQuery, and restart a fresh load.
- To stop sending data to BigQuery and terminate the replication job when a chunk with an error is encountered, set the `BREAK` flag (recommended in production environments). See "Specify table creation and other general attributes" (https://docs.cloud.google.com/sap/docs/bq-connector/latest/config-with-bq-streaming-api#configure-connection).

### Garbled field descriptions in CSV upload (non-English logon languages)

When you upload BigQuery target table field types and descriptions with the file upload option (https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations#edit-field-definitions-in-csv) under a non-English logon language, the descriptions contain garbled characters. Cause: the upload utility cannot interpret the characters in the CSV file. Resolution: save the CSV file in UTF-8 encoding with Byte Order Mark (BOM) and upload it.

## Notes

- Source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/troubleshooting (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sap/docs/bq-connector/latest/troubleshooting (the `/n/GOOG/SLT_SETTINGS` entry used in several resolutions); the source has no other code block in these sections.
- Source typo kept verbatim: `SSSLERR_PEER_CERT_UNTRUSTED` in the 421 message.
- "Delete the target table from BigQuery and restart a fresh load" and reactivating a replication configuration change a running replication; try them in a non-production environment first.
- SAP Note contents are not described here (S-user login required); numbers and links are as the source writes them.
- Boundary: BigQuery tables and datasets are covered by the gcp-bigquery skill; Google Trust Services root certificates and service account keys by gcp-security and gcp-foundation.

## Related

- [troubleshooting-configuration-and-authorization-errors.md](./troubleshooting-configuration-and-authorization-errors.md)
- [troubleshooting-pubsub-and-cloud-storage-errors.md](./troubleshooting-pubsub-and-cloud-storage-errors.md)
- [troubleshooting-operational-issues.md](./troubleshooting-operational-issues.md)
- [troubleshooting-overview-logging-and-support.md](./troubleshooting-overview-logging-and-support.md)
