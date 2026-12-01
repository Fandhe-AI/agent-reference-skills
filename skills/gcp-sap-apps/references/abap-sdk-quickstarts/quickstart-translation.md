---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/quickstart-translation
---

# Quickstart: translate text with Cloud Translation

Create an ABAP program (on-premises or any cloud edition v1.15) or an ABAP class (SAP BTP edition v1.1) that translates text from English to German by using the Cloud Translation API v2, through the client stub `/GOOG/CL_TRANSLATION_V2`.

## Signature / Usage

Before you begin (both editions): a Google Cloud account and project with billing enabled; the ABAP SDK for Google Cloud installed and configured (matching edition); authentication set up; the Cloud Translation API enabled in the project.

### On-premises or any cloud edition

Create an executable program in your custom namespace (for example `ZDEMO_TRANSLATE`, title `Translate from English to German`, type `Executable Program`, saved as a **Local Object**) with transaction `SE38` and add the code below in the ABAP Editor. Replace `DEMO_TRANSLATE` with the client key name, then run the program in `SE38`.

```abap
REPORT zr_qs_translate_texts.

* data declarations
      data: lv_text         type string,
            lv_msg          type string,
            lv_ret_code     type i,
            lv_err_text     type string,
            ls_err_resp     type /goog/err_resp,
            ls_input        type /goog/cl_translation_v2=>ty_006,
            ls_output       type /goog/cl_translation_v2=>ty_007,
            lt_translations type /goog/cl_translation_v2=>ty_translations,
            ls_texts        type /goog/cl_translation_v2=>ty_008,
            lo_translate    type ref to /goog/cl_translation_v2,
            lo_exception    type ref to /goog/cx_sdk.

TRY.
* instantiate api client stub
          create object lo_translate
            exporting
              iv_key_name = 'DEMO_TRANSLATE'.

* pass the text to be translated to the required parameter
          lv_text = 'The Earth is the third planet from the Sun'.
    APPEND lv_text TO ls_input-q.

    ls_input-format = 'text'.
    ls_input-source = 'en'.
    ls_input-target = 'de'.

* call the api method to translate text
          call method lo_translate->translate_translations
            exporting
              is_input    = ls_input
            importing
              es_output   = ls_output
              ev_ret_code = lv_ret_code
              ev_err_text = lv_err_text
              es_err_resp = ls_err_resp.
    IF lo_translate->is_success( lv_ret_code ) = abap_true.
      lt_translations = ls_output-data.
      READ TABLE lt_translations-translations INTO ls_texts INDEX 1.
      WRITE: / 'Translation Successful'.
      WRITE: / 'Translated Text is: ', ls_texts-translated_text.
    ENDIF.

* close the http connection
          lo_translate->close( ).

  CATCH /goog/cx_sdk INTO lo_exception.
* write code here to handle exceptions
          endtry.
```

If successful, the program prints:

```text
'Translation Successful'
'Translated Text is: Die Erde ist der dritte Planet von der Sonne'
```

### SAP BTP edition

Prerequisites specific to this edition: access to the SAP BTP, ABAP environment; the latest ABAP Development Tools (ADT) on the latest Eclipse platform; an ABAP Cloud Project. In ADT create the package `ZABAPSDK_TEST` (description `ABAP SDK Test Package`; skip if you already have a package) and an ABAP class named `ZCL_QS_TRANSLATE_TEXT` (description `Quick start for Translation API`), then replace the default code with the following. The class name must equal the class the code defines (`ZCL_QS_TRANSLATE_TEXT`); the official text names it `ZGOOG_CL_QS_TRANSLATION`, which does not match the code. Replace `DEMO_TRANSLATE` with the client key name. Save and activate, select the class and run it with **Run > Run As > ABAP Application (Console)** (or `F9`); the output is the same two lines as above.

```abap
class ZCL_QS_TRANSLATE_TEXT definition
  public
  final
  create public .

public section.

  interfaces IF_OO_ADT_CLASSRUN .
ENDCLASS.



CLASS ZCL_QS_TRANSLATE_TEXT IMPLEMENTATION.


  METHOD IF_OO_ADT_CLASSRUN~MAIN.
    DATA ls_input        TYPE /goog/cl_translation_v2=>ty_006.
    DATA lt_translations TYPE /goog/cl_translation_v2=>ty_translations.
    DATA ls_texts        TYPE /goog/cl_translation_v2=>ty_008.
    DATA lo_translate    TYPE REF TO /goog/cl_translation_v2.

    TRY.
        " Open HTTP Connection
        " The client key DEMO_TRANSLATE is an example, replace this with actual value
        lo_translate = NEW #( iv_key_name = 'DEMO_TRANSLATE' ).

        " Pass the text to be translated to the required parameter
        ls_input = VALUE #( format = 'text'
                            source = 'en'
                            target = 'de'
                            q      = VALUE #( ( |The Earth is the third planet from the Sun| ) ) ).

        " Call the API method to translate text
        lo_translate->translate_translations( EXPORTING is_input    = ls_input
                                              IMPORTING es_output   = DATA(ls_output)
                                                        ev_ret_code = DATA(lv_ret_code)
                                                        ev_err_text = DATA(lv_err_text)
                                                        es_err_resp = DATA(ls_err_resp) ).
        IF lo_translate->is_success( lv_ret_code ) = abap_true.
          lt_translations = ls_output-data.
          TRY.
              ls_texts = lt_translations-translations[ 1 ].
              out->write( |Translation Successful| ).
              out->write( |Translated Text is:  { ls_texts-translated_text }| ).
            CATCH cx_sy_itab_line_not_found.
              out->write( |Translation not fetched| ).
          ENDTRY.
        ENDIF.

        " Close HTTP connection
        lo_translate->close( ).

      CATCH /goog/cx_sdk INTO DATA(lo_exception).
        " Handle exception here
    ENDTRY.
  ENDMETHOD.
ENDCLASS.
```

## Options / Props

| Item | Value |
| --- | --- |
| API | Cloud Translation API v2 (client stub `/GOOG/CL_TRANSLATION_V2`) |
| Method | `TRANSLATE_TRANSLATIONS` |
| Input type | `/goog/cl_translation_v2=>ty_006` (fields `q`, `format`, `source`, `target`) |
| Output types | `/goog/cl_translation_v2=>ty_007`, `ty_translations`, `ty_008` (`translated_text`) |
| Client key placeholder | `DEMO_TRANSLATE` |

## Notes

- Source (on-premises or any cloud edition v1.15): https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/quickstart-translation (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source (SAP BTP edition v1.1): https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/quickstart-translation (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Both code blocks omit the Apache 2.0 license-header comment shown by the source; the remaining lines are copied with the common indentation removed (the irregular indentation inside the on-premises block is the source's own). The source also shows SAP GUI / ADT click-paths (omitted).
- Source inconsistency: the SAP BTP edition source tells you to create the class `ZGOOG_CL_QS_TRANSLATION`, but its code defines `ZCL_QS_TRANSLATE_TEXT`.
- The Cloud Translation API itself is described in the gcp-ai-apis skill and is not described here.

## Related

- [quickstart-address-validation.md](./quickstart-address-validation.md)
- [quickstart-pubsub.md](./quickstart-pubsub.md)
- [quickstart-doc-processing.md](./quickstart-doc-processing.md)
- [quickstart-cloud-functions.md](./quickstart-cloud-functions.md)
