---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/eventing-toolkit-for-sap-publish-events
---

# Publish events through the Business Eventing Toolkit for SAP

Publish event data from ABAP code to the Google Cloud targets configured in the Business Eventing Toolkit for SAP (on-premises or any cloud edition v1.15): Pub/Sub, Cloud Run functions, Firebase Cloud Messaging (FCM) and Integration Connectors. The target service is derived from the configured target Google Cloud services.

## Signature / Usage

### Publish to the configured targets

Signature as shown on the publish-events page (`eventing-toolkit-for-sap-publish-events`): the table type is `/goog/cl_publisher_base=>tt_messages` and the return table is `et_return`. Replace `EVENT_KEY` with the event key configured for your target Google Cloud service.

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

To send the event as a CloudEvent, configure a **Cloud Event Default Attribute Key** and attach it to your **Event Key** in the target services configuration; the toolkit then picks up the default attribute values.

### Publish to Pub/Sub, Cloud Run functions, FCM or Integration Connectors

Signature as shown on the four target pages (Pub/Sub, Cloud Run functions, FCM, Integration Connectors): the table type is `/goog/if_ce_publisher=>tt_messages` and the return values are `ev_ret_code` and `ev_err_text` instead of `et_return`. The two forms differ from the one above (different table type, different return parameters); the sources do not say which signature is authoritative, so check the method definition in your SDK version in `SE24`. The four target pages share this call; only the prerequisites and the event parameters differ (see the tables below). The target pages introduce the code with "call the `publish()` method", but the code calls `publish_event`.

```abap
DATA: lt_data TYPE /goog/if_ce_publisher=>tt_messages.

" Write logic to populate LT_DATA.
lt_data = VALUE #( ( data = 'Hello World!' ) ).

/goog/cl_event_publisher=>publish_event(
      EXPORTING
        iv_event_key = 'EVENT_KEY'
        it_data      = lt_data
      IMPORTING
        et_output    = DATA(lt_output)
    ev_ret_code  = DATA(lv_ret_code)
ev_err_text  = DATA(lv_err_text)
).
```

### Publish an API request as a CloudEvent with default values

```abap
lo_api_client->encode_as_cloud_event(
   EXPORTING
      iv_ce_key         = 'CLOUD_EVENT_ATTRIBUTE_KEY'
).
```

Replace `CLOUD_EVENT_ATTRIBUTE_KEY` with the **Cloud Event Default Attribute Key** configured in the CloudEvent attributes configuration.

### Publish an API request as a CloudEvent overriding the defaults

Pass specific CloudEvent attribute values to `ENCODE_AS_CLOUD_EVENT`:

Adapted (not in the official docs): the source writes `'my_ext_value1')` without a space before the closing parenthesis, which ABAP rejects; a space is added.

```abap
lo_api_client->encode_as_cloud_event(
   EXPORTING
      "mandatory attributes
      iv_source         = 'SAP'
      iv_type           = 'ce.structured-ce'
      " add optional attributes
      iv_subject        = 'test'
      " extension attributes -> key,value
      it_extension_attr = VALUE #( ( name = 'my_ext_attr1' value = 'my_ext_value1' )
                                   ( name = 'my_ext_attr2' value = 'my_ext_value2' ) )
      iv_encoding       = /goog/if_ce_spec_version=>c_ce_encoding-binary
).
```

## Options / Props

### Target prerequisites and event parameters

Common prerequisites: the target API is enabled, a client key for authentication is configured, and the service account of the client key has the role below. The target services configuration sets **Event Processor Class**, **Google Cloud Key Name** and the event parameters.

| Target | Event Processor Class | Required role of the client key's service account | Event Parameter 1 | Event Parameter 2 | Event Parameter 3 |
| --- | --- | --- | --- | --- | --- |
| Pub/Sub | `/GOOG/CL_PUBLISHER_PUBSUB` | Pub/Sub Publisher (`roles/pubsub.publisher`) | Name of the Pub/Sub topic | — | — |
| Cloud Run functions | `/GOOG/CL_PUBLISHER_CLOUDFUNC` | gen-1: Cloud Functions Invoker (`roles/cloudfunctions.invoker`); gen-2: Cloud Run Invoker (`roles/run.invoker`) | Name of the Cloud Run functions | Location of the Cloud Run functions | Optional. HTTP method, for example `GET`, `POST`; default `GET` |
| Firebase Cloud Messaging | `/GOOG/CL_PUBLISHER_FCM` | Firebase Cloud Messaging API Admin (`roles/firebasecloudmessaging.admin`; the source writes `roles/firebasenotifications.admin`, see Notes) | Name of the FCM topic | Optional. Name of the FCM notification title | — |
| Integration Connectors | `/GOOG/CL_PUBLISHER_CONNECTORS` | Connector Event Listener (`roles/connectors.listener`) | Connection ID of the Integration Connectors | Location of the Integration Connectors | — |

### Other prerequisites per target

| Target | Prerequisite |
| --- | --- |
| Pub/Sub | A Pub/Sub topic is created. |
| Integration Connectors | An RFC destination with the Integration Connectors endpoint as host; in the Service mapping configuration the **Google Service Name** must be `connectors:v1`. |

## Notes

- Source (on-premises or any cloud edition v1.15): https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/eventing-toolkit-for-sap-publish-events (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source (Pub/Sub target): https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/eventing-toolkit-for-sap-publish-events-pubsub (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source (Cloud Run functions target): https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/eventing-toolkit-for-sap-publish-events-cloud-functions (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source (FCM target): https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/eventing-toolkit-for-sap-publish-events-fcm (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source (Integration Connectors target): https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/eventing-toolkit-for-sap-publish-events-integration-connectors (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The four target pages carry the same code block; it is kept once, with the irregular indentation of its last lines as in the source. The Pub/Sub, Cloud Run functions, FCM and Integration Connectors pages differ only in prerequisites; the source's per-target prerequisites also repeat links to enabling APIs and authentication.
- Source inconsistency: the publish-events page shows `publish_event` with `/goog/cl_publisher_base=>tt_messages` and `et_return`; the four target pages show `publish_event` with `/goog/if_ce_publisher=>tt_messages`, `ev_ret_code` and `ev_err_text`, and describe it as "call the `publish()` method". Both are kept as written, each labeled by its source page.
- Source inconsistency: the page header of the Integration Connectors source links the SAP BTP / on-premises editions of the FCM page (`...publish-events-fcm`) instead of its own URL; the URL used here is the page's own address.
- Corrected from the official docs: the source's override example writes `( name = 'my_ext_attr1' value = 'my_ext_value1')`; ABAP requires a blank before a closing parenthesis, so this page writes `'my_ext_value1' )`.
- Corrected from the official docs: the FCM row of the source names "Firebase Cloud Messaging API Admin (`roles/firebasenotifications.admin`)". In the IAM roles reference (https://docs.cloud.google.com/iam/docs/roles-permissions/firebasecloudmessaging, retrieved 2026-11-14) Firebase Cloud Messaging API Admin is `roles/firebasecloudmessaging.admin`, which contains `cloudmessaging.messages.create` (used by FCM HTTP v1 sends), while `roles/firebasenotifications.admin` is "Firebase Cloud Messaging Admin" with `firebasenotifications.*` permissions only. Both are admin roles; grant the role only to the dedicated client-key service account. IAM roles are covered by the owning skill (Firebase is not covered by a gcp-* skill).
- The toolkit's configuration (targets, event keys, CloudEvent attributes) is in `eventing-toolkit-overview-and-setup.md`; the SDK's service mapping and RFC destinations are in the category `abap-sdk-install-config` of this skill (https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/install-config#service_mapping_config, https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/install-config#create_rfc_destinations).
- On-premises or any cloud edition 1.16 and later: dialog and background users who call Google Cloud APIs need authorization object `S_RFC_ADM` with `ACTVT = 03` (display) on each configured RFC destination. Only this point was added from the newer source; the rest of the page is as of its own retrieval date.
- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/install-config (RFC destination authorization, v1.16; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0).

## Related

- [eventing-toolkit-overview-and-setup.md](./eventing-toolkit-overview-and-setup.md)
- [eventing-toolkit-cloudevents-support.md](./eventing-toolkit-cloudevents-support.md)
- [eventing-toolkit-business-event-listeners.md](./eventing-toolkit-business-event-listeners.md)
- [eventing-toolkit-idoc-listeners.md](./eventing-toolkit-idoc-listeners.md)
