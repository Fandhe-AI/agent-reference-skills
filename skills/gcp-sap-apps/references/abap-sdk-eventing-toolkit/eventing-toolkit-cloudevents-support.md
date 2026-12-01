---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/eventing-toolkit-for-sap-cloudevents-support
---

# Send and receive SAP events as CloudEvents

Send and receive SAP events as CloudEvents (structured or binary encoding) for integration with third-party systems. This feature is supported with the on-premises or any cloud edition of ABAP SDK for Google Cloud (v1.15), independent of the Business Eventing Toolkit for SAP.

## Signature / Usage

### Send an event with structured encoding

Steps: prepare your event data; create a client object for the target Google Cloud API; encode the data as a CloudEvent (required context attributes, optional attributes, extension attributes); transmit the resulting payload to the API method. In the sample (a material creation event) the custom extension attribute `MATNR` is set to `12345`, the required `source` and `type` attributes are provided, and `id` and `time` are generated automatically.

```abap
" 1. Prepare your event data: Populate the LS_MARA structure with your material data.

" 2. Create a client object: Instantiate the API client you want to use
DATA(lo_client) = NEW API_CLASS_NAME( iv_key_name = 'CLIENT_KEY' ).

" 3. Encode data as a CloudEvent: Provide cloud event attributes: context, optional and Extension attributes
lo_client->encode_as_cloud_event(
       EXPORTING iv_source = 'SAP'
                 iv_type   = 'sap.s4hana.material.created'
 iv_subject = 'Material created'
                 it_extension_attr = VALUE #( ( name = 'matnr' value = '12345' ) )
 iv_encoding = /goog/if_ce_spec_version=>c_ce_encoding-structured
         ir_data     = REF #( ls_mara )
       IMPORTING ev_data     = lv_data_payload ).

* 4. Send the Payload: Use the lv_data_payload in your subsequent API method call.
lo_client->API_METHOD ...
```

### Send an event with binary encoding

The event data is sent as the raw payload (not wrapped in a JSON object); the CloudEvent attributes are added to the HTTP header of the API request. Steps: prepare event data; create a client object; populate the CloudEvent header; send the raw data payload with the headers in an API method call. The same sample attributes apply.

```abap
" 1. Prepare your event data: Populate the LS_MARA structure with your material data.

" 2. Create a client object: Instantiate the API client you want to use (e.g., lo_client).
DATA(lo_client) = NEW API_CLASS_NAME( iv_key_name = 'CLIENT_KEY' ).

" 3. Populate the CloudEvent header: Provide cloud event attributes: context, optional and Extension attributes
lo_client->encode_as_cloud_event(
EXPORTING iv_source = 'SAP'
                  iv_type   = 'sap.s4hana.material.created'
  iv_subject = 'Material created'
                  it_extension_attr = VALUE #( ( name = 'matnr' value = '12345' ) )
  iv_encoding = /goog/if_ce_spec_version=>c_ce_encoding-binary ).

* 4. Send the Payload: Call API method with payload as LS_MARA
CALL METHOD lo_client->API_METHOD ...
```

In both samples replace `CLIENT_KEY` (the client key configured during authentication setup), `API_CLASS_NAME` (the class of the API to call, for Pub/Sub `/GOOG/CL_PUBSUB_V1`; see the SDK reference documentation for supported API classes) and `API_METHOD` (the API method, for example `PUBLISH_TOPICS`).

### Receive an event with structured encoding

Steps: define a data structure for the payload; receive the incoming JSON message and parse it; decode the parsed JSON into CloudEvent attributes and the data payload.

```abap
" 1. Define data structure: Create type for holding CloudEvent Data
TYPES: BEGIN OF ty_cloud_event.
         " Declare cloud event attributes
 INCLUDE TYPE /goog/s_cloudevent_attr.
 " Declare Data
TYPES:   data       TYPE ty_name,
 " Declare Additional Extension attributes
         risk_score TYPE string,
         reason     TYPE string,
       END OF ty_cloud_event.

DATA: lv_json    TYPE string,
      ls_ce_data TYPE ty_cloud_event.

" 2. Receive and parse Input JSON: Populate Input JSON to be decoded into CloudEvent attributes
lv_json = '{"id":"1234567890","source":"SAP-TEST","type":"ce.structured-ce","specversion":"1.0","riskScore":"80","reason":"Fraud","data":{"first_Name":"John","last_Name":"Doe"}}'.

" 3. Decode Structured CloudEvent into CloudEvent attributes:
/goog/cl_ce_utility=>decode_structured_cloud_event(
     EXPORTING
       iv_json           = lv_json
     IMPORTING
       er_data           = ls_ce_data
       et_extension_attr = DATA(lt_ext_attr)
       es_context_attr   = DATA(ls_context_attr)
 ).
```

### Receive an event with binary encoding

The CloudEvent attributes are in the headers and the data is the raw payload. Steps: receive the headers and the raw data payload; process the payload according to its content-type; extract the CloudEvent attributes from the headers.

```abap
" 1. Extract CloudEvent attributes from headers: Provide the HTTP request object as input.
/goog/cl_ce_utility=>decode_binary_cloud_event(
          EXPORTING
            io_request        = server->request
          IMPORTING
            et_extension_attr = DATA(lt_extension_attr)
            es_context_attr   = DATA(ls_context_attr)

        ).
```

## Options / Props

### Parameters returned when decoding

| Parameter | Structured | Binary | Description |
| --- | --- | --- | --- |
| `er_data` | yes | no | The data payload, for example `"first_Name":"John","last_Name":"Doe"`. |
| `et_extension_attr` | yes | yes | Anything in the payload that is not part of the CloudEvent specification, for example `"riskScore":"80","reason":"Fraud"`. |
| `es_context_attr` | yes | yes | The CloudEvent context attributes, for example `id":"1234567890","source":"SAP-TEST" "type":"ce.structured-ce","specversion"` (as the source writes it). |

## Notes

- Source (on-premises or any cloud edition v1.15): https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/eventing-toolkit-for-sap-cloudevents-support (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the text says the extension attribute is called `MATNR`, but both send samples pass `name = 'matnr'`. The samples are kept as written; the irregular indentation is the source's own.
- Suspected source error, kept verbatim: the structured-decoding sample declares `data TYPE ty_name` but never defines `ty_name`; the send samples end with `lo_client->API_METHOD ...` and `CALL METHOD lo_client->API_METHOD ...` as placeholders.
- The class of the API you call and the SDK class reference are not collected here; for the on-premises or any cloud edition see https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/reference/overview. Authentication setup: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/authentication (category `abap-sdk-authentication` of this skill).
- CloudEvents 1.0 specification: https://github.com/cloudevents/spec/tree/v1.0.

## Related

- [eventing-toolkit-overview-and-setup.md](./eventing-toolkit-overview-and-setup.md)
- [eventing-toolkit-publish-events.md](./eventing-toolkit-publish-events.md)
