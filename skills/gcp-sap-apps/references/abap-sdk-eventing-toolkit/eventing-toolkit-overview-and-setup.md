---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/eventing-toolkit-for-sap-overview
---

# Business Eventing Toolkit for SAP: overview, installation and configuration

The Business Eventing Toolkit for SAP provides event-driven integration between SAP and Google Cloud: it publishes SAP events (BOR events, RAP events, change documents, IDoc events) to Google Cloud targets. It is shipped as a subpackage of the on-premises or any cloud edition of ABAP SDK for Google Cloud (v1.16) and is only available with that edition. It is intended for ABAP developers, SAP solution architects and cloud architects who know the ABAP SDK for Google Cloud and the CloudEvents notations and terminology.

## Signature / Usage

### What it does

Published SAP events can feed real-time data streams in Pub/Sub, trigger serverless Cloud Run functions, send real-time mobile notifications through Firebase Cloud Messaging (FCM) and be connected to third-party APIs through Integration Connectors. Events can be published as CloudEvents (CloudEvents 1.0 specification; structured and binary encoding) or as regular JSON where CloudEvents compliance is not required.

### Key components

- **CloudEvents module**: encodes and decodes CloudEvents in structured encoding (CloudEvent attributes and data serialized into a single JSON payload) and binary encoding (attributes mapped to transport headers, data sent directly). Default attribute values are stored against a unique "CloudEvent Default Attribute Key"; a developer passes that key (and optional extension attributes) to the method `ENCODE_AS_CLOUD_EVENT` of the Google Cloud API stub, and values passed in code override the defaults.
- **Publisher module**: routing rules plus an event publisher that reads them and sends event data to the target endpoint; an "Event Key" is mapped to an "Event Processor Class". Prebuilt targets: Pub/Sub, Cloud Run functions, Firebase Cloud Messaging (FCM) and Integration Connectors.
- **SAP event listeners**: capture SAP events (BOR events, RAP events, change documents, IDoc events) within standard SAP transactions or enhancement points, and map the listener configuration to an Event Key.

Publish event data programmatically to the configured targets:

```abap
/goog/cl_event_publisher=>publish_event(
     EXPORTING
        iv_event_key = 'EVENT_KEY'
        it_data      = VALUE /goog/cl_publisher_base=>tt_messages( ( data = 'Hello World!' ) )
     IMPORTING
        et_output    = DATA(lt_output)
        et_return    = DATA(lt_return)
).
```

### Install and prepare

1. Install the latest version of the on-premises or any cloud edition of the SDK: it installs the toolkit. If you use version 1.9 or earlier, update the SDK to the latest version (Update ABAP SDK for Google Cloud, `install-config#abap-sdk-update`). Before you update to version 1.16 or later, remove any `cl_http_utility=>escape_url` calls on SDK path or query parameters (the SDK now encodes them, and double encoding causes HTTP 400 or 404 errors). If you use RFC destinations, also grant `S_RFC_ADM` with `ACTVT = 03` on each configured RFC destination to the dialog and background users who call Google Cloud APIs.
2. Enable the Google Cloud APIs of the targets you use (for example the Pub/Sub API).
3. Reuse the SDK authentication setup: the service account in the client key configuration needs the IAM roles of the target service; note the client key for the toolkit configuration.

### Configure CloudEvent attributes (optional)

Default values are stored in the table `/GOOG/CE_DEFAULT`; you can also pass or override attributes in code. In SAP GUI run `/GOOG/SDK_IMG` (or `SPRO`, then **SAP Reference IMG**), go to **ABAP SDK for Google Cloud > Basic Settings > Business Eventing: Configure Context Attributes for Cloud events**, click **New Entries**, enter the fields below and save.

### Configure target Google Cloud services

Used when publishing events from SAP through the toolkit. Go to **ABAP SDK for Google Cloud > Basic Settings > Business Eventing: Configure Google Cloud Targets for an Event**, click **New Entries**, enter the fields below and save.

### Extend the publisher module

To reach other Google Cloud services or custom targets: in transaction `SE24` create a class that inherits from `/GOOG/CL_PUBLISHER_BASE` and implement `PUBLISH_EVENT` (your logic for sending event data to the target: map the input parameters, transmit the data and populate the output structure with the target's response) and `VALIDATE_PARAMS` (verify that all necessary parameters are configured in the table `/GOOG/CE_ROUTER`; if required values are missing raise an exception of type `/GOOG/CX_SDK`). At runtime the Publisher class reads the configuration from this table.

## Options / Props

### CloudEvent default attribute fields (`/GOOG/CE_DEFAULT`)

| Field | Data type | Description |
| --- | --- | --- |
| Cloud Event Default Attribute Key | `String` | Name for the default CloudEvent attribute configuration, for example `CLOUD_EVENT_ATTRIBUTE_KEY`. |
| Source | `String` | URI-reference that identifies the context in which an event occurred. |
| ID | `String` | Unique identifier for the event. Producers must ensure that Source + ID is unique for each distinct event. |
| Specification version | `String` | Version of the CloudEvents specification the event uses; if blank the system uses 1.0. |
| Type | `String` | Type of event that occurred; often used for routing, observability and policy enforcement. |
| Data content type | `String` | Content-type of the data value. |
| Data schema | `String` | URI that identifies the schema the data adheres to. |
| Subject | `String` | Subject of the event in the context of the event producer. |

### Target service fields

| Field | Data type | Description |
| --- | --- | --- |
| Event Key | `String` | Name of the publisher event configuration, for example `EVENT_KEY`. |
| Event Processor Class | `String` | `/GOOG/CL_PUBLISHER_PUBSUB` (Pub/Sub), `/GOOG/CL_PUBLISHER_CLOUDFUNC` (Cloud Run functions), `/GOOG/CL_PUBLISHER_FCM` (Firebase Cloud Messaging), `/GOOG/CL_PUBLISHER_CONNECTORS` (Integration Connectors API). |
| Google Cloud Key Name | `String` | The client key configured for authentication to Google Cloud. |
| Event Parameter 1 / 2 / 3 | `String` | Additional attributes required by the target service (see `eventing-toolkit-publish-events.md`). |
| Cloud Event Default Attribute Key | `String` | To send the event as a CloudEvent, the default attribute key configured above. |
| Cloud Event: Encoding | `String` | **Structured**: CloudEvent attributes are passed in the request body. **Binary**: CloudEvent attributes are passed in the request header. Leave blank to send raw event data directly, bypassing the CloudEvents specification. |

## Notes

- Source (on-premises or any cloud edition v1.16): https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/eventing-toolkit-for-sap-overview (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source (on-premises or any cloud edition v1.16): https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/eventing-toolkit-for-sap-configuration (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/install-config (update cautions, v1.16; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/eventing-toolkit-for-sap-publish-events (the overview and setup pages have no code of their own).
- Edition: the source states that the Business Eventing Toolkit for SAP is only available with the on-premises or any cloud edition of ABAP SDK for Google Cloud; only those pages are collected.
- Source inconsistency: this page says to update the SDK if you use "version 1.9 or earlier", while the BigQuery Toolkit pages (category `abap-sdk-bigquery-toolkit`) say "version 1.8 or earlier" must update and that 1.9 installs the toolkit by default. The sources do not reconcile the two; both are kept as written.
- Pricing: the toolkit is offered at no cost; you are responsible for the charges for the Google Cloud services you use (Pricing calculator: https://cloud.google.com/products/calculator).
- Custom publisher classes and processor classes run in your SAP system; test them in a non-production system first.
- Listener configuration is split: BOR / RAP events in `eventing-toolkit-business-event-listeners.md`, IDoc events in `eventing-toolkit-idoc-listeners.md`.
- Pub/Sub, Cloud Run functions and Integration Connectors are covered by the gcp-messaging-workflows, gcp-run and gcp-integration skills; Firebase is not covered by a gcp skill. They are not described here. The ABAP SDK itself (install, authentication) is in the categories `abap-sdk-install-config` and `abap-sdk-authentication` of this skill (https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/install-config, https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/authentication).
- The source also shows SAP GUI click-paths, an architecture diagram and community links (omitted).

## Related

- [eventing-toolkit-cloudevents-support.md](./eventing-toolkit-cloudevents-support.md)
- [eventing-toolkit-publish-events.md](./eventing-toolkit-publish-events.md)
- [eventing-toolkit-business-event-listeners.md](./eventing-toolkit-business-event-listeners.md)
- [eventing-toolkit-idoc-listeners.md](./eventing-toolkit-idoc-listeners.md)
