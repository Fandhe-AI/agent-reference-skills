---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/eventing-toolkit-for-sap-configuration
---

# Business Eventing Toolkit: listeners for business object (BOR) and RAP events

Configure listeners that publish SAP business object (BOR) events and RAP events to Google Cloud through the Business Eventing Toolkit for SAP (on-premises or any cloud edition v1.15). A listener is mapped to an Event Key from the target services configuration.

## Signature / Usage

### BOR events: create a business event linkage

Create one event listener for each business object whose changes you want to publish. In SAP GUI:

1. Run transaction `SWETYPV` and click **New Entries**.
2. Specify the business object category and business object type, and the event to listen to and forward.
3. In **Receiver Type** enter `Google_Cloud` or `Google`.
4. In **Linkage Setting (Receiver)** set **Receiver Call** to **Method** and **Class Name** to `/GOOG/CL_BO_EVENT_FORWARD`.
5. Select **Linkage Activated** and save.

### BOR events: map the listener to an event key

In `/GOOG/SDK_IMG` (or `SPRO`, then **SAP Reference IMG**) go to **ABAP SDK for Google Cloud > Basic Settings > Business Eventing: Configure Event Listeners for Business Objects**, click **New Entries**, enter the fields in the table below and save.

By default, when you publish events to Pub/Sub, the listener relays these attributes from the business event container:

```json
{
  "EVENT_OBJECT": "BUS2012",
  "EVENT_OBJECT_KEY": "450000011",
  "EVENT_NAME": "CHANGED",
  "EVENT_CREATOR": "USER-ID",
  "EVENT_CREATION_DATE": "20250321",
  "EVENT_CREATION_TIME": "135050",
  "EVENT_CREATION_TIMESTAMP": "20250321135050",
  "EVENT_CREATION_LANGUAGE": "EN"
}
```

If CloudEvent attributes are configured, the payload is as follows (the text after each value is the source's own annotation):

```text
{
  "eventObjectType": "BUS2012", - Picked from Event Container
  "eventObjectKey": "450000011", - Picked from Event Container
  "eventName": "RELEASED", - Picked from Event Container
  "eventCreator": "USER", - Picked from Event Container
  "eventCreationDate": "20250321", -Picked from Event Container
  "eventCreationTime": "135850", - Picked from Event Container
  "eventCreationTimestamp": "20250321135850", - Picked from Event Container
  "id": "D5D1CB352A321FD081FFF6EEA9566190", - Auto Populated
  "source": "sap-s4hana-doc",  - Picked from CE Defaults
  "type": "pochanged", - Picked from CE Defaults
  "specversion": "1.0", - Picked from CE Defaults
  "time": "2025-04-09T16:16:38Z", - Auto Populated
  "subject": "test-subject-A" - Picked from CE Defaults Table
}
```

If you configure a processor class in the listener mapping, the payload reflects your custom payload structure.

### BOR events: extend the processor class

Implement a class that inherits the interface `/GOOG/IF_BOR_EVNT_DATA_HANDLER` and implement the method `FILL_EVENT_DATA` (parameters below) to set the data and add extension attributes to cloud events. Sample implementation for business object `BUS2012` (Purchase Order) that includes the PO header information as the cloud event body:

```abap
TYPES: BEGIN OF ty_event_attributes,
            ekgrp TYPE ekgrp,
            werks TYPE werks_d,
            stlnr TYPE stnum,
            stlal TYPE mast-stlal,
            stlty TYPE stko-stlty,
          END OF ty_event_attributes.
   DATA: ls_po_header TYPE bapimepoheader.

   DATA: ls_event_attributes TYPE ty_event_attributes,
         lv_json             TYPE string.

   DATA ls_data TYPE /goog/cl_publisher_base=>ty_message.

   CALL FUNCTION 'BAPI_PO_GETDETAIL1'
     EXPORTING
       purchaseorder = '4500000007'
     IMPORTING
       poheader      = ls_po_header.

   /ui2/cl_json=>serialize(
     EXPORTING
       data   = ls_po_header
     RECEIVING
       r_json = lv_json
   ).

   ls_data-data = lv_json.
   APPEND ls_data TO ct_data.
```

### RAP events: create an event handler class

For each RAP event to send to Google Cloud, create an event handler class that acts as the listener for that RAP event. To create it programmatically, the community resource on GitHub (https://github.com/GoogleCloudPlatform/google-cloud-abap/tree/main/abap-sdk/ZGOOG_SDK_UTILITIES/zgoog_business_evt_toolkit) generates the classes from the RAP entity details. To create it manually:

1. In ADT right-click your ABAP package, select **New > ABAP Class**, enter a name (for example `ZCL_PRODUCT_EXT`) and description (for example `Event handler for RAP events`) and click **Finish**.
2. Update the class definition:

```abap
  class CLASS_NAME definition
  public
  abstract
  final
  for events of RAP_ENTITY_NAME .

    public section.
    protected section.
    private section.
    ENDCLASS.

CLASS CLASS_NAME IMPLEMENTATION.
ENDCLASS.
```

3. On the **Local Types** tab create a local implementation:

```abap
CLASS lcl_event_extension DEFINITION INHERITING FROM cl_abap_behavior_event_handler.

PRIVATE SECTION.
  METHODS on_EVENT_NAME FOR ENTITY EVENT
     created FOR RAP_ENTITY_NAME~EVENT_NAME.
ENDCLASS.

CLASS lcl_event_extension IMPLEMENTATION.

  METHOD on_EVENT_NAME.
    TRY.
        /goog/cl_event_publisher=>publish_event(
          EXPORTING
            iv_event_key = 'EVENT_KEY'
            it_data      = VALUE #( FOR <ls_created> IN created (
                                    data = /goog/cl_json=>serialize( data = <ls_created> ) ) )
          IMPORTING
            et_output    = DATA(lt_output)
        ).
      CATCH /goog/cx_sdk INTO DATA(lo_exp).
"Error handling logic here
    ENDTRY.
  ENDMETHOD.
ENDCLASS.
```

Replace `CLASS_NAME` (name of the class, for example `ZCL_PRODUCT_EXT`), `RAP_ENTITY_NAME` (name of the RAP entity, for example `R_PRODUCT`), `EVENT_NAME` (name of the event, for example `CREATED`) and `EVENT_KEY` (the event key that has the target configuration).

## Options / Props

### Listener mapping fields (BOR events)

| Field | Data type | Description |
| --- | --- | --- |
| Object Type | `CHAR` | Name of the business object configured in transaction `SWETYPV`. |
| Event | `CHAR` | Name of the event linked to the business object. |
| Name of Receiver | `CHAR` | Name of the receiver configured in `SWETYPV` for the combination of Object Type and Event. |
| Event Key | `CHAR` | Name of the publisher event configuration from the target services configuration. |
| Processor Class | `CHAR` | Optional. Class with additional logic to fill the event body or extend the extension attributes; it must implement `/GOOG/IF_BOR_EVNT_DATA_HANDLER`. |

### `FILL_EVENT_DATA` parameters (BOR events)

| Name | Type | Associated type | Description |
| --- | --- | --- | --- |
| `SENDER` | Importing | `SIBFLPORB` | Local persistent object reference: BOR compatible |
| `EVENT` | Importing | `SIBFEVENT` | Event |
| `EVENT_CONTAINER` | Importing | Type Ref To `IF_SWF_IFS_PARAMETER_CONTAINER` | Container for transfer of parameters |
| `RECTYPE` | Importing | `SWFERECTYP` | Name of the receiver type |
| `HANDLER` | Importing | `SIBFLPORB` | Local persistent object reference: BOR compatible |
| `CT_DATA` | Changing | `/GOOG/CL_PUBLISHER_BASE=>TT_MESSAGES` | Table of messages |
| `CT_CE_EXTN_ATTRIBUTES` | Changing | `/GOOG/T_CE_ATTR_VALUE` | Cloud Event: attribute name, value pair table |

## Notes

- Source (on-premises or any cloud edition v1.15): https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/eventing-toolkit-for-sap-configuration (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: in the RAP "Replace the following" list the source gives `ZCL_PRODUCT_EXT` as an example of `RAP_ENTITY_NAME`, while the class definition step uses `R_PRODUCT` as the RAP entity example and `ZCL_PRODUCT_EXT` as the class name; the list above follows the class definition step.
- The three code blocks of the RAP and PO samples are copied with the common indentation removed; the irregular indentation inside is the source's own. In the RAP class definition the source indents the first lines deeper than the `CLASS ... IMPLEMENTATION.` line.
- The default payload example uses the attribute names `EVENT_OBJECT` / `EVENT_NAME` and the CloudEvent-configured example uses `eventObjectType` / `eventName`; both are shown as the source writes them.
- The samples read purchase order `4500000007` and publish its header to a configured target; custom listener and processor code runs in your SAP system and should be tested in a non-production system first.
- RAP event objects: SAP Business Accelerator Hub https://api.sap.com/content-type/Events/events/events.
- The source also shows ADT / SAP GUI click-paths (omitted).

## Related

- [eventing-toolkit-overview-and-setup.md](./eventing-toolkit-overview-and-setup.md)
- [eventing-toolkit-idoc-listeners.md](./eventing-toolkit-idoc-listeners.md)
- [eventing-toolkit-publish-events.md](./eventing-toolkit-publish-events.md)
