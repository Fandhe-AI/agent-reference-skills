---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/quickstart-address-validation
---

# Quickstart: validate addresses

Create an ABAP program (on-premises or any cloud edition v1.15) or an ABAP class (SAP BTP edition v1.1) that validates an address by using the Address Validation API, through the client stub `/GOOG/CL_ADDRVALDN_V1`.

## Signature / Usage

Before you begin (both editions): a Google Cloud account and project with billing enabled; the ABAP SDK for Google Cloud installed and configured; authentication to Google Cloud APIs set up; the Address Validation API enabled in the project (API library `addressvalidation.googleapis.com`).

### On-premises or any cloud edition

In the SAP system, create an executable program in your custom namespace (for example `Z` or `Y`) with transaction `SE38` (for example `ZDEMO_ADDRESS_VALIDATION`, type `Executable Program`, saved as a **Local Object**), and add the following code in the ABAP Editor. Replace `DEMO_ADDR_VAL` with the client key name.

```abap
REPORT zr_qs_validate_address.

* data declarations
DATA: lv_ret_code          TYPE i,
      lv_err_text          TYPE string,
      ls_input             TYPE /goog/cl_addrvaldn_v1=>ty_012,
      ls_output            TYPE /goog/cl_addrvaldn_v1=>ty_013,
      ls_err_resp          TYPE /goog/err_resp,
      lo_exception         TYPE REF TO /goog/cx_sdk,
      lo_address_validator TYPE REF TO /goog/cl_addrvaldn_v1.

* instantiate api client stub
TRY.
    CREATE OBJECT lo_address_validator
      EXPORTING
        iv_key_name = 'DEMO_ADDR_VAL'.

* pass the address to be validated
    ls_input-address-region_code = 'US'.
    ls_input-address-locality = 'Mountain View'.
    APPEND '1600, Amphitheatre, Parkway' TO ls_input-address-address_lines.

* call the api method to validate address
    CALL METHOD lo_address_validator->validate_address
      EXPORTING
        is_input    = ls_input
      IMPORTING
        es_output   = ls_output
        ev_ret_code = lv_ret_code
        ev_err_text = lv_err_text
        es_err_resp = ls_err_resp.
    IF lo_address_validator->is_success( lv_ret_code ) = abap_true AND
      ls_output-result-verdict-address_complete = abap_true.
      WRITE: / 'Address is complete'.
    ENDIF.

  CATCH /goog/cx_sdk INTO lo_exception.
* write code here to handle exceptions
ENDTRY.
```

Run the program in `SE38`. If successful, the following output displays:

```text
'Address is complete'
```

### SAP BTP edition

Prerequisites specific to this edition: access to the SAP BTP, ABAP environment; the latest ABAP Development Tools (ADT) on the latest Eclipse platform; an ABAP Cloud Project. In ADT, create the package `ZABAPSDK_TEST` (description `ABAP SDK Test Package`; skip if you already have a package) with a transport request, then create an ABAP class named `ZCL_QS_VALIDATE_ADDRESS` (description `Quick start for Address Validation API`). The class name must equal the class that the code below defines (`zcl_qs_validate_address`); the official text names the class `ZGOOG_CL_QS_ADDRESS_VALIDATION`, which does not match the code. Replace the default code with the following. Replace `DEMO_ADDR_VAL` with the client key name.

Adapted (not in the official docs): the ADT class name above is changed from `ZGOOG_CL_QS_ADDRESS_VALIDATION` to the name the code defines.

```abap
CLASS zcl_qs_validate_address DEFINITION
  PUBLIC FINAL
  CREATE PUBLIC.

  PUBLIC SECTION.
    INTERFACES if_oo_adt_classrun.
ENDCLASS.



CLASS ZCL_QS_VALIDATE_ADDRESS IMPLEMENTATION.


  METHOD if_oo_adt_classrun~main.

    DATA ls_input             TYPE /goog/cl_addrvaldn_v1=>ty_012.
    DATA lo_address_validator TYPE REF TO /goog/cl_addrvaldn_v1.

    TRY.
        " Open HTTP connection
        " The client key DEMO_ADDR_VAL is an example, replace this with actual value
        lo_address_validator = NEW #( iv_key_name = 'DEMO_ADDR_VAL' ).

        " Pass the address to be validated
        ls_input-address-region_code = 'US'.
        ls_input-address-locality    = 'Mountain View'.
        APPEND '1600, Amphitheatre, Parkway' TO ls_input-address-address_lines.

        " Call the API Method to validate address
        lo_address_validator->validate_address( EXPORTING is_input    = ls_input
                                                IMPORTING es_output   = DATA(ls_output)
                                                          ev_ret_code = DATA(lv_ret_code)
                                                          ev_err_text = DATA(lv_err_text)
                                                          es_err_resp = DATA(ls_err_resp) ).

        IF     lo_address_validator->is_success( lv_ret_code ) = abap_true
           AND ls_output-result-verdict-address_complete       = abap_true.
          out->write( 'Address is complete' ).
        ENDIF.

      CATCH /goog/cx_sdk INTO DATA(lo_exception).
        " Handle exception here
    ENDTRY.
  ENDMETHOD.
ENDCLASS.
```

Save and activate, then select the class and click **Run > Run As > ABAP Application (Console)** (or press `F9`). If successful, the output is `'Address is complete'`.

## Options / Props

| Item | On-premises or any cloud edition v1.15 | SAP BTP edition v1.1 |
| --- | --- | --- |
| Artifact | Executable program in `SE38` | ABAP class implementing `if_oo_adt_classrun` |
| Client key placeholder | `DEMO_ADDR_VAL` | `DEMO_ADDR_VAL` |
| Input type / output type | `/goog/cl_addrvaldn_v1=>ty_012` / `ty_013` | `ty_012` (output through inline `DATA(ls_output)`) |
| Output | `WRITE: / 'Address is complete'.` | `out->write( 'Address is complete' ).` |

## Notes

- Source (on-premises or any cloud edition v1.15): https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/quickstart-address-validation (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source (SAP BTP edition v1.1): https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/quickstart-address-validation (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Both code blocks omit the Apache 2.0 license-header comment that the source shows before `REPORT` / `CLASS`; the remaining lines are copied with the common indentation removed. The source also shows the SAP GUI and ADT click-paths (omitted here beyond the summary above).
- Source inconsistency: the SAP BTP edition source tells you to create the ABAP class `ZGOOG_CL_QS_ADDRESS_VALIDATION`, but its code defines the class `zcl_qs_validate_address`.
- Further quickstarts: https://github.com/GoogleCloudPlatform/google-cloud-abap/tree/main/abap-sdk/ZGOOG_SDK_QUICKSTART ; code samples https://docs.cloud.google.com/sap/docs/abap-sdk/samples/all-samples . Authentication setup is covered by the category `abap-sdk-authentication`, installation by `abap-sdk-install-config` in this skill.

## Related

- [quickstart-pubsub.md](./quickstart-pubsub.md)
- [quickstart-doc-processing.md](./quickstart-doc-processing.md)
- [quickstart-translation.md](./quickstart-translation.md)
- [quickstart-cloud-functions.md](./quickstart-cloud-functions.md)
