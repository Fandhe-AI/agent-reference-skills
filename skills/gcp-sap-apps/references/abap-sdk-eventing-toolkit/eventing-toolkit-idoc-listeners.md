---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/eventing-toolkit-for-sap-configuration
---

# Business Eventing Toolkit: listeners for IDoc events

Configure a listener that publishes IDoc events (inbound and outbound) to Google Cloud through the Business Eventing Toolkit for SAP (on-premises or any cloud edition v1.15), and integrate the IDoc event forwarding into your SAP IDoc processing. The listener is mapped to an Event Key from the target services configuration.

## Signature / Usage

### Configure the IDoc event listener

In `/GOOG/SDK_IMG` (or `SPRO`, then **SAP Reference IMG**) go to **ABAP SDK for Google Cloud > Basic Settings > Business Eventing: Configure Event Listeners for IDoc**, click **New Entries**, enter the fields in the table below and save.

By default, when you publish events to Pub/Sub, the listener relays these attributes (the `// ...additional IDOC segments` comment is in the source):

```text
{
  "messages": [
    {
      "attributes": {
        "idocNumber": "0000000000000134",
        "direct": "1",
        "messageType": "MATMAS",
        "basicType": "MATMAS05",
        "createdOn": "20250515",
        "createdAt": "132254",
        "updatedOn": "20250410",
        "updatedAt": "144958"
      },
      "data": [
        {
          "mandt": "100",
          "docnum": "0000000000000132",
          "segnum": "000001",
          "segnam": "E1MARAM",
          "hlevel": "02",
          "dtint2": 1000,
          "sdata": "    TEST-MATNR-IDOC-0111032025KRITIS       11032025KRITIS     KL                  ROH C01                       EA"
        },
        {
          "mandt": "100",
          "docnum": "0000000000000132",
          "segnum": "000002",
          "segnam": "E1MARA1",
          "psgnum": "000001",
          "hlevel": "03",
          "dtint2": 1000
        }
        // ...additional IDOC segments
      ]
    }
  ]
}
```

If CloudEvent attributes are configured, the payload is as follows (the same `messages` structure follows the CloudEvent attributes; the text after `//` is the source's own annotation):

```text
{
  "id": "D5D1CB352A321FD081FFF6EEA9566190",   // Auto Populated
  "source": "sap-s4hana-doc",               // Picked from CE Defaults
  "type": "pochanged",                      // Picked from CE Defaults
  "specversion": "1.0",                     // Picked from CE Defaults
  "time": "2025-04-09T16:16:38Z",           // Auto Populated
  "subject": "test-subject-A",              // Picked from CE Defaults Table
  "messages": [
    {
      "attributes": {
        "idocNumber": "0000000000000134",
        "direct": "1",
        "messageType": "MATMAS",
        "basicType": "MATMAS05",
        "createdOn": "20250515",
        "createdAt": "132254",
        "updatedOn": "20250410",
        "updatedAt": "144958"
      },
      "data": [
        {
          "mandt": "100",
          "docnum": "0000000000000132",
          "segnum": "000001",
          "segnam": "E1MARAM",
          "hlevel": "02",
          "dtint2": 1000,
          "sdata": "    TEST-MATNR-IDOC-0111032025KRITIS       11032025KRITIS     KL                  ROH C01                       EA"
        },
        {
          "mandt": "100",
          "docnum": "0000000000000132",
          "segnum": "000002",
          "segnam": "E1MARA1",
          "psgnum": "000001",
          "hlevel": "03",
          "dtint2": 1000
        }
        // ...additional IDOC segments
      ]
    }
  ]
}
```

If you configure a processor class in the listener mapping, the payload reflects your custom payload structure.

### Extend the processor class

Implement a class that inherits the interface `/GOOG/IF_IDOC_EVT_DATA_HANDLER` and implement the method `FILL_EVENT_DATA` (parameters below) to customize event data and add extension attributes to cloud events.

### Integrate IDoc event publishing with the standard IDoc process

To publish IDoc events when IDocs are created, changed or reach a specific status, integrate the toolkit's IDoc event forwarding logic into your existing IDoc processing, using one of these methods.

#### Use the `IDOC_DATA_MAPPER` BAdI

The BAdI `IDOC_DATA_MAPPER` triggers during inbound and outbound IDoc processing. To implement it:

1. Open transaction `SE18`, enter `IDOC_DATA_MAPPER` in **BAdI Name**.
2. Choose the **Implementation** menu and select **Create**.
3. In **Name of Enhancement Implementation** enter a name, for example `ZEI_IDOC_DATA_MAPPER`.
4. In the implementation, set the implementing class to `/GOOG/CL_IM_BADI_IDOC_MAPPER`.
5. Activate the BAdI implementation.

#### Use your existing enhancement exits

Insert this ABAP snippet into your enhancement exit, replacing `IDOC_CONTROL` (the IDoc control record) and `IDOC_DATA` (the IDoc data records):

```abap
DATA : lt_return TYPE bapiret2_t.

/goog/cl_idoc_event_forward=>publish_event(
      EXPORTING
        is_control = IDOC_CONTROL " Replace with your IDoc control record
        it_data    = IDOC_DATA " Replace with your IDoc data records
      IMPORTING
        et_return  = lt_return
).

" Handle errors if LT_RETURN contains erroneous records.
```

#### Use a custom function module (based on the `OWN_FUNCTION` template)

For outbound IDoc events, configure SAP IDoc processing to call a custom function module based on the standard `OWN_FUNCTION` template; it processes IDoc data and triggers event publication before the data goes to the Google Cloud target. The detailed steps are in the Business Eventing Toolkit for SAP Utilities on GitHub (https://github.com/GoogleCloudPlatform/google-cloud-abap/tree/main/abap-sdk/ZGOOG_SDK_UTILITIES/zgoog_business_evt_toolkit#configure-outbound-idoc-events); a sample Z-implementation is at https://github.com/GoogleCloudPlatform/google-cloud-abap/blob/main/abap-sdk/ZGOOG_SDK_UTILITIES/zgoog_business_evt_toolkit/src/zfg_eventing_utility.fugr.zfm_idoc_own_function.abap.

## Options / Props

### Listener mapping fields (IDoc events)

| Field | Data type | Description |
| --- | --- | --- |
| Basic Type | `CHAR` | Name of the IDoc basic type to send events for, for example `MATMAS05`. |
| IDoc Direction | `CHAR` | Direction of the IDoc: **Inbound** or **Outbound**. |
| Event Key | `CHAR` | Name of the publisher event configuration from the target services configuration. |
| Processor Class | `CHAR` | Optional. Class with additional logic to fill the event body or extend the extension attributes; it must implement `/GOOG/IF_IDOC_EVT_DATA_HANDLER`. |

### `FILL_EVENT_DATA` parameters (IDoc events)

| Name | Type | Associated type | Description |
| --- | --- | --- | --- |
| `IS_IDOC_CONTRL` | Importing | `EDIDC` | The control records of the IDoc. |
| `IT_IDOC_DATA` | Importing | `TAB_EDIDD` | Table of IDoc data records. |
| `CT_DATA` | Changing | `/GOOG/CL_PUBLISHER_BASE=>TT_MESSAGES` | Table of messages |
| `CT_CE_EXTN_ATTRIBUTES` | Changing | `/GOOG/T_CE_ATTR_VALUE` | Cloud Event: attribute name, value pair table |

## Notes

- Source (on-premises or any cloud edition v1.15): https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/eventing-toolkit-for-sap-configuration (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The two payload examples contain `//` comments and an elision, so they are kept in `text` fences exactly as the source writes them; they are not valid JSON. The `sdata` and `id` values are the source's sample values.
- The ABAP snippet for existing enhancement exits is copied with its indentation removed; `IDOC_CONTROL` and `IDOC_DATA` are placeholders, not ABAP identifiers.
- The BAdI and exit implementations run inside your IDoc processing in the SAP system; test them in a non-production system first.
- IDoc documentation named by the source: https://help.sap.com/docs/SUPPORT_CONTENT/abapconn/3354079801.html#IDocOverview-WhatisanIDoc? and the SAP BAdI documentation https://help.sap.com/viewer/46a2cfc13d25463b8b9a3d2a3c3ba0d9/LATEST/en-US/8ff2e540f8648431e10000000a1550b0.html.
- The source also shows SAP GUI click-paths (omitted).

## Related

- [eventing-toolkit-overview-and-setup.md](./eventing-toolkit-overview-and-setup.md)
- [eventing-toolkit-business-event-listeners.md](./eventing-toolkit-business-event-listeners.md)
- [eventing-toolkit-publish-events.md](./eventing-toolkit-publish-events.md)
