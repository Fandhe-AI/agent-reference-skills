---
source: https://docs.cloud.google.com/sap/docs/architectures/abap-sdk/data-protection-with-cloud-dlp
---

# Data protection in SAP with the Cloud DLP API (SAP BTP edition)

Reference architecture for de-identifying sensitive enterprise data such as PII in SAP with the Cloud Data Loss Prevention (DLP) API (Sensitive Data Protection), called through the SAP BTP edition of ABAP SDK for Google Cloud. A client service in the SAP BTP ABAP environment reads transformation rules from a configuration table and calls the DLP API through a DLP proxy module, using the `DEIDENTIFY_CONTENT` method of `/GOOG/CL_DLP_V2`. The sample deploys it during the creation of a business partner (person); depending on the configuration it can redact, de-identify or anonymize data. Audience: ABAP developers, SAP solution architects and cloud architects responsible for data security, processing or analytics.

## Signature / Usage

### Components

| Component | Subsystem | Details |
| --- | --- | --- |
| 1 | Input source | Entry point for data |
| 2 | Client service | An ABAP class that receives the source data, sends it to the DLP API through the ABAP SDK for processing, and stores the processed data in the SAP datastore |
| 3 | ABAP SDK for Google Cloud | The SAP BTP edition of ABAP SDK for Google Cloud, used to access the DLP API |
| 4 | DLP API | Provides transformation methods for de-identification of PII |
| 5 | Target datastore | An SAP ERP system, in the cloud or on-premises, where the data is stored after de-identification |

Use case: complying with data privacy regulations. The source names GDPR and DPDP as policies that mandate that PII is not stored under certain conditions. Before you begin: a Google Cloud account and project with billing enabled; the SAP BTP edition of ABAP SDK for Google Cloud installed and configured, with authentication to the Google Cloud APIs set up; and the DLP API (`dlp.googleapis.com`) enabled in the project.

### Rule configuration

The client service has two subcomponents: rule configuration and the DLP proxy module. In the SAP BTP ABAP environment, create a configuration table that holds the transformation rules per kind of PII field; in production a tool such as SAP Fiori can maintain it. Sample rules: an email address field is replaced with a dummy value; a phone number field is masked; comment, note or remark fields must not contain an email address; bank account details are tokenized with a crypto based de-identification method.

```text
define table zgoog_dlp_config {
 key client         : abap.clnt not null;
 key keyword        : abap.char(60) not null;
 key infotype       : abap.char(60) not null;
 surrogate_infotype : abap.char(60);
 common_alphabhet   : abap.char(20);
 masking_char       : abap.char(1);
 number_to_mask     : int4;
}
```

The sample transformation rules (the source names the table `lt_dlp_config` here, while every proxy sample below reads `mt_dlp_config`, and one comment says `lt_dlp_config`; the source does not connect the two, so load these rows into the table your proxy class reads, `mt_dlp_config`):

```abap
   lt_dlp_config = VALUE #(
      ( client = sy-mandt keyword  = 'EMAIL' infotype = 'EMAIL_ADDRESS'  )
      ( client = sy-mandt keyword  = 'PHONE NUMBER' infotype = 'PHONE_NUMBER' number_to_mask = 5 masking_char = '*' )
      ( client = sy-mandt keyword  = 'REMARKS' infotype = 'EMAIL_ADDRESS'  )
      ( client = sy-mandt keyword  = 'REMARKS' infotype = 'PHONE_NUMBER'  )
      ( client = sy-mandt keyword  = 'BANK ACCOUNT' infotype = 'FINANCIAL_ACCOUNT_NUMBER' surrogate_infotype = 'ACCOUNT' common_alphabhet = 'ALPHA_NUMERIC' )
    ).
```

### DLP proxy module

A dedicated ABAP class or REST service that de-identifies PII with the rules above through the `DEIDENTIFY_CONTENT` method of the `/GOOG/CL_DLP_V2` class. Each transformation follows the same five steps: create a client object for `/GOOG/CL_DLP_V2`, read the rule from the configuration table, set the transformation, call the DLP API, and return the output to the client service. Replace `CLIENT_KEY` (the client key configured for authentication) and `REPLACEMENT_VALUE` (for example `EMAIL_ID@EXAMPLE.COM`).

Replacement: replaces a detected sensitive value with a specified surrogate value.

Adapted (not in the official docs): the source sets `ev_output_value` in the `ELSE` branch of `is_success( lv_ret_code )` and returns the unmasked input when no configuration row is found; here the de-identified value is returned only on success, an SDK exception message is kept instead of being overwritten by the empty `lv_err_text`, all configuration rows of the input type are read with `LOOP AT ... WHERE` (the source's table expression reads only the first row, so a second infoType such as `PHONE_NUMBER` for `REMARKS` is not inspected), and a missing configuration clears the output and sets `ev_message`. The source joins the `INSERT` statement and the next assignment on one line without a space; they are split onto two lines.

```abap
DATA:    ls_input           TYPE /goog/cl_dlp_v2=>ty_055,
         ls_transformations TYPE /goog/cl_dlp_v2=>ty_100.

TRY.
   DATA(lo_client) = NEW /goog/cl_dlp_v2( iv_key_name = 'CLIENT_KEY' ).
   DATA(lv_p_projects_id) = CONV string( lo_client->gv_project_id ).

   "As a developer, you need to read the configuration into mt_dlp_config
   "As a developer, you need to read the configuration
    LOOP AT mt_dlp_config INTO DATA(ls_dlp_config) WHERE keyword = iv_input_type.
        "Populate the input parameters to DLP API for replacement
INSERT VALUE #( name = ls_dlp_config-infotype ) INTO TABLE ls_input-inspect_config-info_types.
    ENDLOOP.
    IF ls_input-inspect_config-info_types IS INITIAL.
        CLEAR ev_output_value.
        ev_message = |No DLP configuration for input type { iv_input_type }|.
    ELSE.
ls_transformations-primitive_transformation-replace_config-new_value-string_value  = 'REPLACEMENT_VALUE'.
INSERT ls_transformations INTO TABLE ls_input-deidentify_config-info_type_transformations-transformations.
        ls_input-item-value = iv_input_value.
        "Call DLP API client stub
        TRY.
            lo_client->deidentify_content(
               EXPORTING
                   iv_p_projects_id = lv_p_projects_id
                   is_input         = ls_input
               IMPORTING
                   es_output        = DATA(ls_output)
                   ev_ret_code      = DATA(lv_ret_code)
                   ev_err_text      = DATA(lv_err_text)
                ).
        CATCH /goog/cx_sdk INTO DATA(lx_sdk_exception).
             ev_message = lx_sdk_exception->get_text( ).
        ENDTRY.
        IF lo_client->is_success( lv_ret_code ).
            ev_output_value = ls_output-item-value.
        ELSEIF ev_message IS INITIAL.
             ev_message = lv_err_text.
        ENDIF.
    ENDIF.
"Close the http client
lo_client->close_http_client( ).
CATCH /goog/cx_sdk INTO DATA(lx_sdk).
   ev_message = lx_sdk->get_text(  ).
ENDTRY.
```

Crypto-based tokenization encrypts the original value with a cryptographic key. Create a crypto key and a wrapped key first; the guide uses format-preserving encryption, which creates a token with the same length and characters as the input. Replace `CLIENT_KEY`, `CRYPTO_KEY_NAME` and `WRAPPED_KEY_NAME`.

Adapted (not in the official docs): the source sets `ev_output_value` in the `ELSE` branch of `is_success( lv_ret_code )` and returns the unmasked input when no configuration row is found; here the de-identified value is returned only on success, an SDK exception message is kept instead of being overwritten by the empty `lv_err_text`, all configuration rows of the input type are read with `LOOP AT ... WHERE` (the source's table expression reads only the first row, so a second infoType such as `PHONE_NUMBER` for `REMARKS` is not inspected), and a missing configuration clears the output and sets `ev_message`; the four statements that the source puts on one line of about 500 characters, over the 255-character ABAP line limit, are on separate lines.

```abap
DATA:    ls_input               TYPE /goog/cl_dlp_v2=>ty_055,
         ls_transformations     TYPE /goog/cl_dlp_v2=>ty_100,
         ls_kms_wrapped_key     TYPE /goog/cl_dlp_v2=>ty_123,
         ls_crypto_key          TYPE /goog/cl_dlp_v2=>ty_040,
         ls_crypto_hash_config  TYPE /goog/cl_dlp_v2=>ty_039.

TRY.
   DATA(lo_client) = NEW /goog/cl_dlp_v2( iv_key_name = 'CLIENT_KEY' ).
   DATA(lv_p_projects_id) = CONV string( lo_client->gv_project_id ).

   "As a developer, you need to read the configuration into lt_dlp_config
   "As a developer, you need to populate the crypto key name and wrapped key

   ls_kms_wrapped_key-crypto_key_name = 'CRYPTO_KEY_NAME'. "Crypto_key_name.
   ls_kms_wrapped_key-wrapped_key = 'WRAPPED_KEY_NAME'. "Wrapped_key.
   ls_crypto_key-kms_wrapped = ls_kms_wrapped_key.
   ls_crypto_hash_config-crypto_key = ls_crypto_key.
"Read the configuration
   LOOP AT mt_dlp_config INTO DATA(ls_dlp_config) WHERE keyword = iv_input_type.
    CLEAR ls_transformations.
    "Populate the input parameters to DLP API for cryptographic encryption
INSERT VALUE #( name = ls_dlp_config-infotype ) INTO TABLE ls_input-inspect_config-info_types.
INSERT VALUE #( name = ls_dlp_config-infotype ) INTO TABLE ls_transformations-info_types.
ls_transformations-primitive_transformation-crypto_replace_ffx_fpe_config-crypto_key-kms_wrapped = ls_kms_wrapped_key.
ls_transformations-primitive_transformation-crypto_replace_ffx_fpe_config-surrogate_info_type-name = ls_dlp_config-surrogate_infotype.
ls_transformations-primitive_transformation-crypto_replace_ffx_fpe_config-common_alphabet = ls_dlp_config-common_alphabhet.
INSERT ls_transformations INTO TABLE ls_input-deidentify_config-info_type_transformations-transformations.
   ENDLOOP.
   IF ls_input-inspect_config-info_types IS INITIAL.
        CLEAR ev_output_value.
        ev_message = |No DLP configuration for input type { iv_input_type }|.
   ELSE.
        ls_input-item-value = iv_input_value.
    "Add the info type identification string to map the subsequent value to relevant infotype
CONCATENATE 'Bank Account' ls_input-item-value INTO ls_input-item-value SEPARATED BY space.
"Call DLP API client stub
TRY.
                lo_client->deidentify_content(
                        EXPORTING
                            iv_p_projects_id = lv_p_projects_id
                            is_input         = ls_input
                        IMPORTING
                            es_output        = DATA(ls_output)
                            ev_ret_code      = DATA(lv_ret_code)
                            ev_err_text      = DATA(lv_err_text)
                 ).
CATCH /goog/cx_sdk INTO DATA(lx_sdk_exception).
                        ev_message = lx_sdk_exception->get_text( ).
                ENDTRY.
         IF lo_client->is_success( lv_ret_code ).
"Removing the info type identification string added earlier and keeping only the encrypted value
    REPLACE ALL OCCURRENCES OF SUBSTRING 'Bank Account' IN ls_output-item-value WITH ''.
    REPLACE ALL OCCURRENCES OF SUBSTRING 'ACCOUNT(10):' IN ls_output-item-value WITH ''.
        ev_output_value  = ls_output-item-value.
         ELSEIF ev_message IS INITIAL.
            ev_message = lv_err_text.
        ENDIF.
   ENDIF.
 "Close the http client
   lo_client->close_http_client( ).
CATCH /goog/cx_sdk INTO DATA(lx_sdk).
   ev_message = lx_sdk->get_text(  ).
ENDTRY.
```

### Call the DLP proxy module

Transmit the input from the source (an API call, a frontend UI application, a local file, a third party application or any other source) to the client service, which calls the proxy module:

Adapted (not in the official docs): the source assigns `lv_output` to the business fields without checking the result; here `lv_output` and `ev_message` are cleared before each call, processing returns before anything is saved when a call sets `ev_message`, and otherwise the field takes the result, including an empty value from a full redaction.

```abap
 DATA : lv_input  TYPE string,
            lv_output TYPE String.

"As a developer, you need to populate input data into relevant fields
"Redaction: Deletes all or part of a detected sensitive value
" - Remarks
lv_input = lv_email_address.
CLEAR: lv_output, ev_message.
zgoog_cl_dlp_proxy=>call_dlp( EXPORTING iv_input_value  = lv_input iv_input_type = 'EMAIL'
                              IMPORTING ev_output_value = lv_output ev_message = ev_message ).
IF ev_message IS NOT INITIAL. RETURN. ENDIF.
ls_bupa_email_address-email_address = lv_output.

"Masking: Replaces a number of characters of a sensitive value with a specified surrogate character, such as a hash (#) or asterisk (*).
" - Phone Number
lv_input = lv_phone_number.
CLEAR: lv_output, ev_message.
zgoog_cl_dlp_proxy=>call_dlp( EXPORTING iv_input_value = lv_input iv_input_type = 'PHONE NUMBER'
                              IMPORTING ev_output_value = lv_output ev_message = ev_message ).
IF ev_message IS NOT INITIAL. RETURN. ENDIF.
ls_bupa_phone_number-phone_number = lv_output.

"Replacement: Replaces a detected sensitive value with a specified surrogate value.
" - Email ID
lv_input = lv_address_comm_remarks.
CLEAR: lv_output, ev_message.
zgoog_cl_dlp_proxy=>call_dlp( EXPORTING iv_input_value  = lv_input iv_input_type = 'REMARKS'
                              IMPORTING ev_output_value = lv_output ev_message = ev_message ).
IF ev_message IS NOT INITIAL. RETURN. ENDIF.
ls_bupa_email_address-address_comm_remarks = lv_output.

"Crypto-based tokenization: Encrypts the original sensitive data value by using a cryptographic key. Sensitive Data Protection supports several types of tokenization,
"including transformations that can be reversed, or "re-identified."
" - Bank account number
lv_input = lv_bank_account.
CLEAR: lv_output, ev_message.
zgoog_cl_dlp_proxy=>call_dlp( EXPORTING iv_input_value  = lv_input iv_input_type = 'BANK ACCOUNT'
                              IMPORTING ev_output_value = lv_output ev_message = ev_message ).
IF ev_message IS NOT INITIAL. RETURN. ENDIF.
ls_bupa_bank_details-bank_account = lv_output.
```

After de-identification, the client service saves the data to the target storage, which can be a Cloud Storage service or your on-premises SAP system.

## Options / Props

### Transformation methods in the sample

| Method | What it does | Configuration columns used |
| --- | --- | --- |
| Replacement | Replaces a detected sensitive value with a specified surrogate value (`replace_config`) | `infotype` |
| Redaction | Deletes all or part of a detected sensitive value (`redact_config`) | `infotype` |
| Masking | Replaces a number of characters with a specified character such as `#` or `*` (`character_mask_config`) | `infotype`, `masking_char`, `number_to_mask` |
| Crypto-based tokenization | Format-preserving encryption with a KMS wrapped key (`crypto_replace_ffx_fpe_config`) | `infotype`, `surrogate_infotype`, `common_alphabhet` |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/architectures/abap-sdk/data-protection-with-cloud-dlp (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0). Edition: SAP BTP edition of ABAP SDK for Google Cloud (class reference: https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/reference/googcl_dlp_v2; not collected). Design alternative from the source: the on-premises or any cloud edition gives similar results and lets you keep the de-identified data in your on-premises SAP system.
- The ABAP samples are indented code blocks in the source (not fenced); they are fenced here with the 4-space indent removed. The redaction and masking samples (same structure as replacement, with `redact_config` and `character_mask_config`) are omitted; the source's GitHub sample `GoogleCloudPlatform/abapsdk-btp-samples` under `src/zgoog_sdk_btp_dlp_recipe` deploys the full solution. Source inconsistency: the rules sample assigns `lt_dlp_config`, while the proxy samples read `mt_dlp_config` (one comment mentions `lt_dlp_config`). Kept verbatim; the source gives no declaration for either. The table column is spelled `common_alphabhet` in the configuration table and in the samples, while the DLP field is `common_alphabet`; the source's spelling is kept.
- Source inconsistency: in the proxy-module call sample, the comments label the `EMAIL` call "Redaction ... Remarks" and the `REMARKS` call "Replacement ... Email ID", which do not match the configuration rules; the comments are kept as written. Corrected from the official docs: in the replacement and encryption samples the source runs `ev_message = lv_err_text` when `is_success( lv_ret_code )` is true and sets the output value in the `ELSE` branch, both return `iv_input_value` unchanged when no configuration row matches, and both read only the first configuration row of the input type (`mt_dlp_config[ keyword = iv_input_type ]`); the samples above loop over all rows of the input type, return the de-identified value only on success, and the call sample returns before the save when a call sets a message and otherwise stores the result, including an empty one. The encryption sample's four statements on one source line (over the 255-character ABAP line limit) are split into one line each.
- The crypto-based sample prepends the text `Bank Account` to the value and removes `Bank Account` and `ACCOUNT(10):` from the result; the source gives no further explanation. The crypto key and wrapped key are shown as the placeholders `CRYPTO_KEY_NAME` and `WRAPPED_KEY_NAME`; see "create a crypto key and a wrapped key" in the Sensitive Data Protection documentation. Boundaries: Sensitive Data Protection (DLP API, infoTypes, transformations) is covered by the gcp-sdp-fraud-defense skill; Cloud KMS wrapped keys by gcp-security. The source also shows a diagram, which is omitted.

## Related

- [gemini-powered-business-rule-engine.md](./gemini-powered-business-rule-engine.md)
- [google-chat-apps-for-sap.md](./google-chat-apps-for-sap.md)
