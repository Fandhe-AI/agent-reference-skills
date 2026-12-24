---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/install-config
---

# Google Cloud API endpoints: RFC destinations, proxy, Private Service Connect, service map

How the SDK finds Google Cloud API endpoints. By default each API client class holds the global HTTP endpoints of the supported APIs. Use RFC destinations (on-premises or any cloud edition v1.16) or custom endpoints through communication management (SAP BTP edition v1.1) for proxies, Private Service Connect, HTTP compression or region-specific endpoints.

## Signature / Usage

### On-premises or any cloud edition: RFC destinations

Use RFC destinations if you route through a proxy server, want the SDK to reach APIs through Private Service Connect endpoints in your VPC network, want HTTP compression, or need a region-specific API endpoint. Without RFC destinations the SDK uses the default endpoints in the API client stubs.

1. In `SM59`, create destinations by copying the sample RFC destinations shipped in the transports (table below). Do not modify the samples; importing a new SDK transport overwrites them.
2. **Connection Type** `G - HTTP connection to external server`.
3. **Technical Settings**: **Target Host** the API hostname (for example `translation.googleapis.com`), **Path Prefix** the resource path (for example `/language/translate/`), **Service No.** `443`.
4. **Logon & Security**: **SSL Certificate** set to the option `DFAULT SSL Client (Standard)` (spelled this way in the source).
5. Optional: proxy, compression, Private Service Connect (below). Save.
6. Map the destinations to a client key in the service mapping table: `/GOOG/SDK_IMG` (or `SPRO`) > **ABAP SDK for Google Cloud > Basic Settings > Configure Service Mapping** > **New Entries**; for example `Cloud Pub/Sub API v1`.

Version 1.16 and later (on-premises or any cloud edition): the SDK checks authorization object `S_RFC_ADM` with `ACTVT = 03` (display) on each configured `RFCDEST`, so grant it to the dialog and background users who call Google Cloud APIs.

To get the host and path for a service: **ABAP SDK for Google Cloud > Utilities > Get RFC Settings for Google Cloud Services**, specify the Google Cloud service name and **Execute**.

Proxy: in the destination's **Technical Settings** fill **HTTP Proxy Options**; do this for each API.

HTTP compression: recommended if the SAP system is not on Google Cloud; test the benefit in your landscape first (compression adds overhead; SAP Note [1037677 - HTTP compression compresses certain documents only](https://launchpad.support.sap.com/#/notes/1037677)). In the destination open **Special Options**, set **HTTP Version** to **HTTP 1.1** and choose a **Compression** value.

Private Service Connect: create the endpoints in your Google Cloud project, then in the RFC destinations for the API and for IAM set **Target Host** to the endpoint name, **Service No.** `443`, and **SSL Certificate** `DFAULT SSL Client (Standard)`. Add IAM and the other APIs to the service mapping table. The SDK keeps using the public default endpoints if you skip this. The command below only reserves the internal IP address for an endpoint; it does not create the endpoint. The forwarding rule that makes it a Private Service Connect endpoint for Google APIs uses `gcloud compute forwarding-rules create` with `--target-google-apis-bundle` (`all-apis` or `vpc-sc`); the gcloud help has no example for it and the source gives no commands, so see the `gcp-networking` skill for the full procedure.

```bash
gcloud compute addresses create psc-address-1 --global \
    --addresses=10.110.0.10 --purpose=PRIVATE_SERVICE_CONNECT \
    --network=default
```

### SAP BTP edition: custom endpoints

Default endpoints are global constants in each API class, with no configuration. A custom endpoint (for a regional endpoint for regulatory or latency reasons, or an API that only has regional endpoints such as the Agent Platform API) uses communication scenario `/GOOG/COM_SDK_SRV` ("Outbound Communication for any API"). Example for the Pub/Sub regional endpoint `https://asia-east1-pubsub.googleapis.com`:

1. Fiori launchpad > **All spaces > Administration > Communication Management**. **Communication Systems** app: **New**, **System ID** and **System name**; **Host name** your custom endpoint, **Port** `443`; outbound user **Authentication method** **None**; **Create** and **Save**.
2. **Communication Arrangement** app: **Scenario** `Outbound Communication for any API` (`/GOOG/COM_SDK_SRV`), name, the communication system; **User name** **None** under **Outbound communication**; **Save**.
3. **Google SDK: Main Configuration** app: select an existing client key (a client key and authentication communication map must already exist), **Create**, pick the service name (for example `pubsub:v1`), **Continue**, choose the arrangement in the communication map, **Apply**, **Save**, then **Check connection** (green check means success).

## Options / Props

### Sample RFC destinations (shipped with the transports)

| Sample RFC destination name | Notes |
|---|---|
| `GOOG_IAMCREDENTIALS` | Targets the IAM API. |
| `GOOG_OAUTH2_TOKEN` | Targets the Google Cloud endpoint for token-based authentication. |
| `GOOG_PUBSUB_V1` | Targets the Pub/Sub API. |
| `GOOG_TRANSLATION_EU_V3` | Targets the Cloud Translation v3 API. |

### Service mapping table `/GOOG/SERVIC_MAP`

| Field | Data type | Length | Description |
|---|---|---|---|
| **Google Cloud Key Name** | CHAR | 20 | Name of the client key configuration. |
| **Google Service Name** | CHAR | 255 | Name of the Google Cloud service; use the search help. |
| **RFC Destination** | CHAR | 32 | Name of the RFC destination; use the search help. |

Depending on the authentication method the table has mandatory and recommended entries (see the authentication category). The destination mapped to a client key is used when a client library class is instantiated and called.

## Notes

- Source (on-premises or any cloud edition v1.16): https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/install-config (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0).
- Source (SAP BTP edition v1.1): https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/install-config (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0).
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/compute/addresses/create (gcloud 593.0.0 help); it reserves a Private Service Connect address and its name and IP are the help's examples. The source creates the endpoints in the Google Cloud project without showing commands. The source also shows console click-paths (omitted).
- For the SAP system on Google Cloud, an RFC destination to the metadata server must use service number `80` (see `troubleshooting-on-premises-or-any-cloud.md`).
- Private Service Connect belongs to `gcp-networking`.
- Source inconsistency (host name format): in the SAP BTP edition authentication page the communication system **Host name** is the service key `url` without `https://`, while the regional endpoint example in the SAP BTP edition install page is written `https://asia-east1-pubsub.googleapis.com`. For the custom endpoint above, the source enters this value as **Host name** with that `https://` prefix; the source does not explain the difference, so check the **Check connection** result after saving.
- The RFC destination steps come from the on-premises or any cloud edition page; the SAP BTP edition page documents only default and custom endpoints.
- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/whats-new#version-1-16 (What's new, version 1.16; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0).

## Related

- [install-config-prerequisites.md](./install-config-prerequisites.md)
- [install-on-premises-or-any-cloud.md](./install-on-premises-or-any-cloud.md)
- [install-btp.md](./install-btp.md)
- [config-tables-logging-and-token-cache.md](./config-tables-logging-and-token-cache.md)
