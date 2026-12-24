---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/install-config
---

# Install, update and secure the on-premises or any cloud edition

Install and update the on-premises or any cloud edition (v1.16) of ABAP SDK for Google Cloud by importing transport files into SAP NetWeaver, then configure SAP and Google Cloud security settings. The SAP BTP edition is installed differently: see `install-btp.md`.

## Signature / Usage

### Install

1. Download the installation package with the transport files from the download portal (https://bq-slt-connector.appspot.com/abapsdk).
2. Copy the transport files into the SAP server transport import directories:
   - Core SDK functionality (client library classes, solutions and accelerators, authentication classes for tokens, API keys and Workload Identity Federation): `/usr/sap/trans/cofiles/K900612.GM1` and `/usr/sap/trans/data/R900612.GM1`.
   - OAuth 2.0 client credentials authentication only: `/usr/sap/trans/cofiles/K900614.GM1` and `/usr/sap/trans/data/R900614.GM1`. They add nothing else; import the core transport first, then this one. The SAP system must support OAuth 2.0 (SAP Note [3041322 - OAuth 2.0 Client: Downport of grant type Client Credentials](https://me.sap.com/notes/3041322)).
3. Import with transaction `STMS_IMPORT` or `STMS`.
4. In `SE80`, select package `/GOOG/ABAP_SDK`, right-click it and choose **Check > Package Check > Package Objects (Including Subpackages)**, then **Switch to List View**. A green check in **Result of Package Check** means all objects are active and consistent.

If the import fails with `Requests do not match the component version of the target system`, re-import with **Ignore Invalid Component Version** selected on the **Options** tab of **Import Transport Request**. For transport review or import queue problems, contact Cloud Customer Care.

### Update

Before you update to version 1.16 or later (source caution):

- Remove manual URL encoding: if custom ABAP code calls `cl_http_utility=>escape_url` on SDK path or query parameters, remove those calls. Version 1.16 and later encode these parameters automatically, so leaving the calls causes double-encoding `HTTP 400` or `HTTP 404` errors.
- Update RFC destination authorizations: if you use RFC destinations, make sure the roles of dialog and background users include authorization object `S_RFC_ADM` with `ACTVT = 03` for display access to each configured RFC destination.

1. Stop background jobs that use existing API client stubs and applications that use BigQuery Toolkit for SAP components (for example batch jobs).
2. Download the package and copy these files into the transport directories:
   - Updating from SDK version `1`, `1.5` or `1.6`: also `/usr/sap/trans/cofiles/K900616.GM1` and `/usr/sap/trans/data/R900616.GM1`, which remove artifacts of deprecated features. From `1.7` or later, skip them.
   - Core: `K900612.GM1` / `R900612.GM1` (paths as above).
   - OAuth 2.0 client credentials: `K900614.GM1` / `R900614.GM1` (paths as above).
3. Import with `STMS_IMPORT` or `STMS`. After validating the import and object activation, resume the background jobs.

### Configure SAP security settings

TLS/SSL certificates: download all root CA certificates from the Google Trust Services repository (https://pki.goog/repository/) at a minimum, in a format your SAP system accepts (`PEM` or `DER`; to convert see SAP Note [2755238 - How to convert a certificate into the appropriate format with OpenSSL](https://me.sap.com/notes/2755238/E)). In `STRUST`, change mode, double-click **SSL client SSL Client (Standard)**, **Certificate > Import**, confirm with the green check, **Edit > Add to certificate list**, and save (SAP Note [3238733 - How to Import a Certificate Into a STRUST PSE's Certificate List In a NetWeaver AS ABAP](https://me.sap.com/notes/0003238733)). Update the root certificate store every six months and watch https://pki.goog/updates/ (RSS available).

Outbound egress: the SAP application server must connect to the Google Cloud APIs over HTTPS. Confirm that firewall rules and proxies allow the HTTPS connection (from servers outside Compute Engine VM instances) and that access to the APIs is not restricted from a networking perspective. If a proxy is used, add `*.googleapis.com` and `*.gserviceaccount.com` to its allowlist.

Authorizations: the transports include authorization object `ZGOOG_SDK` and authorization group `ZSGC`. In `PFCG` define a role granting `ZGOOG_SDK` the authorization `Activity 16` to use the SDK transactions. To limit access to the SDK configuration tables, define a role that excludes group `ZSGC` in the authorization object `S_TABU_DIS`. Control access to the SDK components (Settings, Utilities and Demos) in line with your security policies, to keep unauthorized users from reaching your Google Cloud resources.

### Post-quantum cryptography (PQC) support

PQC for TLS connections to Google Cloud APIs is optional; without it the SDK keeps working with standard TLS/SSL, and you don't need to modify your code or upgrade the SDK. For PQC on outbound TLS connections the SAP system needs:

- SAP Kernel 793 or later with TLS 1.3 support (SAP Note 3318423).
- CommonCryptoLib (`SAPCRYPTOLIB`) 8.6.2 or later (SAP Notes 3685428 and 1848999).
- TLS 1.3 enabled through the `ssl/client_ciphersuites` profile parameter in transaction `RZ10` (SAP Note 3346659). With CommonCryptoLib 8.6.2 or later, hybrid PQC key exchange (`EC_X25519MLKEM768`) is then enabled automatically.

### Set up Google Cloud security (SAP hosted on Google Cloud)

On the host Compute Engine VM: create an IAM service account for the host VM and grant it `Service Account Token Creator`; attach it to the VM with access scope `cloud-platform` so the VM's IAM permissions are determined by the roles granted to its service account; create a dedicated service account for API access and grant it the required roles with least privilege. Authentication details: see the authentication category (`authentication-access-token.md`).

```bash
gcloud iam service-accounts create some-account-name \
    --display-name="My Service Account"
```

## Options / Props

### Transport files

| Purpose | cofile | data file |
|---|---|---|
| Core SDK | `/usr/sap/trans/cofiles/K900612.GM1` | `/usr/sap/trans/data/R900612.GM1` |
| OAuth 2.0 client credentials authentication | `/usr/sap/trans/cofiles/K900614.GM1` | `/usr/sap/trans/data/R900614.GM1` |
| Cleanup of deprecated features (updating from `1`, `1.5` or `1.6`) | `/usr/sap/trans/cofiles/K900616.GM1` | `/usr/sap/trans/data/R900616.GM1` |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/install-config (v1.16; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0).
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/iam/service-accounts/create (gcloud 593.0.0 help); the source creates the service accounts in the console. The source also shows console click-paths and a screenshot (omitted).
- Importing transports and changing `STRUST`, `PFCG` roles and background jobs affect a production SAP system; try the steps in a non-production system first.
- Do not modify the sample RFC destinations the transport ships: importing a new transport overwrites them (see `config-endpoints-and-service-map.md`).
- Compute Engine VM and IAM details belong to `gcp-compute` and `gcp-foundation`.
- Source: https://docs.cloud.google.com/feeds/gcp-release-notes.xml (SAP on Google Cloud, December 22, 2026: PQC without an SDK upgrade; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0).
- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/whats-new#version-1-16 (What's new, version 1.16; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0).

## Related

- [install-config-prerequisites.md](./install-config-prerequisites.md)
- [config-endpoints-and-service-map.md](./config-endpoints-and-service-map.md)
- [config-tables-logging-and-token-cache.md](./config-tables-logging-and-token-cache.md)
