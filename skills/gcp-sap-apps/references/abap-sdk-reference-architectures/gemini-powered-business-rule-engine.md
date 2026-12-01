---
source: https://docs.cloud.google.com/sap/docs/architectures/abap-sdk/gemini-powered-business-rule-engine
---

# Gemini-powered business rule engine for SAP

Reference architecture for a business rule engine (BRE) powered by an LLM such as Gemini that automates decision-making in SAP business applications. Rules are engineered prompts stored in Cloud Storage; a BRE module in SAP retrieves a rule with the ABAP SDK for Google Cloud (`/GOOG/CL_STORAGE_V1`) and runs it with the Agent Platform SDK for ABAP (`/GOOG/CL_GENERATIVE_MODEL`). Audience: ABAP developers, SAP solution architects and cloud architects with a basic understanding of ABAP SDK for Google Cloud, the Agent Platform SDK for ABAP and LLMs.

## Signature / Usage

### Concept

A business rule engine lets you define, deploy and execute business rules (logic statements that dictate how the business operates) instead of hardcoding them; the rules are externalized so they are easy to manage and change. A Gemini-powered BRE uses a repository of engineered prompts as the business rules: each prompt carries specific instructions and expected output formats that guide Gemini in analyzing data, identifying patterns and making decisions consistent with the predefined business logic.

### Components

| Component | Subsystem | Details |
| --- | --- | --- |
| 1 | SAP ERP | An SAP ERP system such as SAP S/4HANA that uses the BRE; you provide the BRE module with a rule ID and the necessary input data |
| 2 | BRE module | Uses the ABAP SDK for Google Cloud to retrieve configured rules from Cloud Storage and calls Gemini with the Agent Platform SDK for ABAP to process the rules |
| 3 | Rules Repository | Rules (engineered prompts) stored in Cloud Storage as text files such as `.txt` or `.prompt` with a consistent naming convention, for example `RiskShiftingClause.prompt`; a database such as Cloud SQL is an option for structured management of prompts |
| 4 | Rule Processor | The Agent Platform SDK for ABAP sends the input data (for example delivery instructions) and the retrieved rule to Gemini, which analyzes them and returns results in the specified format |

Products used: ABAP SDK for Google Cloud, Agent Platform SDK for ABAP, Cloud Storage, Agent Platform.

### Use case

Inbound purchase orders (PO) arrive as PDFs and an automated process creates sales orders in SAP. The process is extended to identify and mitigate risk-shifting clauses (terms that transfer risk from one party to another) in the delivery comments of incoming POs. The rule must identify and categorize the clause, explain why it is a potential red flag and recommend how to mitigate the risk. The BRE returns a JSON response so the SAP application can take automated decisions, trigger a process rejection or start downstream human validation.

Example clause: "Seller warrants that the products will be free from defects for a period of ten years from the date of delivery."

### Sample engineered prompt (RTF framework)

The prompt is structured with the RTF framework: Role (the persona, such as "sales expert" or "legal advisor"), Task (the specific action) and Format (the output structure such as list or JSON). The sample rule:

- Role: "You are a legal advisor for my company."
- Task: analyze the delivery instruction on a purchase order from the customer and say whether it could cause any issues to the company.
- Format: plain text JSON with 4 fields: `issue` (Yes or No), `issueCategory` (one of Indemnification Overreach, Unilateral Termination Clause, Confidentiality Overextension, Unreasonable Warranty, Ambiguous Governing Law, Unclear Dispute Resolution, Force Majeure Limitation, Unbalanced Liability, Intellectual Property Ambiguity, Compliance with Sanctions, Others or None), `explanation` (short explanation of `issue`) and `recommendation` (short mitigation recommendation); no backticks in the response.

Sample response for the example clause: `issue` Yes, `issueCategory` Unreasonable Warranty, with an explanation that a ten-year warranty is significantly longer than the industry standard and a recommendation to negotiate a shorter period or offer extended warranty at an additional cost.

### Execute a rule from ABAP

The `execute_rule` method of the BRE service class (`lcl_bre` in the sample) reads the rule file from Cloud Storage with `/GOOG/CL_STORAGE_V1`, then sends it to Gemini as the system instruction with `/GOOG/CL_GENERATIVE_MODEL`; the model returns a JSON response. In the short form of the sample, replace `CLIENT_KEY` (client key for authentication to Agent Platform and Cloud Storage) and `MODEL_KEY` (model key configured in the model generation parameters). The complete sample:

Caution: the sample calls `add_safety_settings` with `HARM_CATEGORY_DANGEROUS_CONTENT` and `BLOCK_NONE`, which turns off blocking for the dangerous-content harm category. The source gives no reason for it; review or tighten this threshold before using the sample beyond a test.

Adapted (not in the official docs): the source leaves the error branch of the rule download empty (`" Handle error`) and then calls Gemini with an empty system instruction; here the method returns an empty response instead, also when the downloaded rule file is empty, so the caller can tell that no rule was evaluated.

```abap
REPORT zra_bre_example.

" Local class definition
CLASS lcl_bre DEFINITION FINAL.

  PUBLIC SECTION.
    METHODS constructor
      IMPORTING iv_key_name  TYPE /goog/keyname
                iv_model_key TYPE /goog/model_key
      RAISING   /goog/cx_sdk.

    METHODS convert_xstring_to_string
      IMPORTING iv_xstring       TYPE xstring
      RETURNING VALUE(iv_string) TYPE string.

    METHODS execute_rule
      IMPORTING iv_rule_id              TYPE string
                iv_data                 TYPE string
      RETURNING VALUE(rv_response_text) TYPE string
      RAISING   /goog/cx_sdk.

  PRIVATE SECTION.
    DATA mo_storage TYPE REF TO /goog/cl_storage_v1.
    DATA mo_model   TYPE REF TO /goog/cl_generative_model.
ENDCLASS.

" Local class implementation
CLASS lcl_bre IMPLEMENTATION.
  METHOD constructor.
    mo_storage = NEW /goog/cl_storage_v1( iv_key_name = iv_key_name ).
    mo_model = NEW /goog/cl_generative_model( iv_model_key = iv_model_key ).
  ENDMETHOD.

  METHOD convert_xstring_to_string.
DATA lv_file_length TYPE i.
    DATA lt_bin_data    TYPE STANDARD TABLE OF char1024.

    " Call function module to convert xstring to binary format
    CALL FUNCTION 'SCMS_XSTRING_TO_BINARY'
      EXPORTING buffer        = iv_xstring
      IMPORTING output_length = lv_file_length
      TABLES    binary_tab    = lt_bin_data.
    IF sy-subrc <> 0.
      " Handle error
    ENDIF.

    " Call function module to convert from binary to string format
    CALL FUNCTION 'SCMS_BINARY_TO_STRING'
      EXPORTING input_length = lv_file_length
      IMPORTING text_buffer  = iv_string
      TABLES    binary_tab   = lt_bin_data.
    IF sy-subrc <> 0.
      " Handle error
    ENDIF.
  ENDMETHOD.

  METHOD execute_rule.
    DATA lv_xdata       TYPE xstring.
    DATA lv_instruction TYPE string.

    " Get the rule file from rule repository(cloud storage)
    mo_storage->add_common_qparam( iv_name  = 'alt'
                                   iv_value = 'media' ).

    mo_storage->get_objects( EXPORTING iv_p_bucket = 'gemini-bre-repo'
                                       iv_p_object = iv_rule_id
                             IMPORTING es_output   = DATA(ls_output)
                                       ev_ret_code = DATA(lv_ret_code)
                                       ev_err_text = DATA(lv_err_text)
                                       es_err_resp = DATA(ls_err_resp)
                                       es_raw      = lv_xdata ).

    IF mo_storage->is_success( lv_ret_code ) = abap_true.
      " Set the instruction for Gemini as per the configured rule
      lv_instruction = convert_xstring_to_string( iv_xstring = lv_xdata ).
      IF lv_instruction IS INITIAL.
        " An empty rule file is not a rule: do not call the model
        CLEAR rv_response_text.
        RETURN.
      ENDIF.
    ELSE.
      " Do not call the model without the rule: return an empty response
      CLEAR rv_response_text.
      RETURN.
    ENDIF.

    " Set the text to be analyzed
    DATA(lv_prompt) = |Please analyze the Delivery Instruction:{ cl_abap_char_utilities=>newline }{ iv_data }|.

    " Call Gemini to process the rule and identify Risk-Shifting clauses
    rv_response_text = mo_model->set_system_instructions( iv_text = lv_instruction
                      )->add_safety_settings( iv_harm_category        = 'HARM_CATEGORY_DANGEROUS_CONTENT'
                                              iv_harm_block_threshold = 'BLOCK_NONE'
                      )->generate_content( iv_prompt_text = lv_prompt
                      )->get_text( ).
  ENDMETHOD.
ENDCLASS.

START-OF-SELECTION.
  TRY.
      DATA(lo_bre) = NEW lcl_bre( iv_key_name  = 'DEMO_AIPLATFORM'
                                  iv_model_key = 'gemini-flash' ).

      " Sample delivery text
 DATA(lv_delivery_text) = |Seller warrants that the products will be free from defects for| &&
                             |a period of ten years from the date of delivery.|.

      " Execute the rule for identifying Risk-Shifting clauses.
      DATA(lv_response) = lo_bre->execute_rule( iv_rule_id = 'RiskShiftingClause-Rule-001.prompt'
                                                iv_data    = lv_delivery_text ).
      " JSON response
      cl_demo_output=>display_json( lv_response ).

    CATCH /goog/cx_sdk INTO DATA(lo_exception).
      DATA(lv_msg) = lo_exception->get_text( ).
      " Handle error
  ENDTRY.
```

## Options / Props

### Sample risk-shifting clauses in inbound purchase orders

| Issue category | Example clause (Delivery instructions) | Potential issues |
| --- | --- | --- |
| Indemnification overreach | Seller shall indemnify the buyer against all claims, losses, damages, and expenses, including but not limited to attorney's fees, arising from or related to the products. | Problematic if too broad and holds the seller liable for unforeseen events or customer misuse |
| Confidentiality overextension | All information disclosed by buyer to seller, including but not limited to pricing, specifications, and marketing plans, shall be considered confidential and proprietary to buyer. | Could hinder the seller's ability to use general industry knowledge or work with other clients |
| Ambiguous governing law | This agreement shall be governed by the laws of the location, for example, the State of Illinois. | Could lead to conflicts of law if buyer and seller are in different jurisdictions |
| Force majeure limitation | Seller shall not be excused from performance under this agreement due to any force majeure event, including acts of God, war, or terrorism. | Could hold the seller liable for events beyond their control |
| Intellectual property ambiguity | All intellectual property rights in the products shall belong to the buyer. | Could be a red flag if the seller is from a sanctioned country or has ties to one |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/architectures/abap-sdk/gemini-powered-business-rule-engine (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Edition: the page targets the on-premises or any cloud edition of ABAP SDK for Google Cloud. Design alternative from the source: the SAP BTP edition gives similar results, but the Agent Platform SDK for ABAP is not available for the SAP BTP environment; you can adjust the sample code of the on-premises edition for SAP BTP.
- Source inconsistency: the statement above conflicts with the SAP BTP edition (v1.1) Agent Platform SDK for ABAP guides in this skill (for example the use-feature-store guide at https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/vertex-ai-sdk/use-feature-store and the generate-embeddings page of abap-sdk-vertex-ai-search), which describe installing and using the Agent Platform SDK for ABAP in SAP BTP. This page's statement may predate that availability; no source settles it. Check the SAP BTP edition guides before relying on either.
- The sample code is an indented code block in the source (not fenced); it is fenced here with the 4-space indent removed. The shorter calling snippet (`NEW lcl_bre( iv_key_name = 'CLIENT_KEY' iv_model_key = 'MODEL_KEY' )` and `execute_rule`) repeats the `START-OF-SELECTION` part of the complete sample and is omitted.
- The sample calls `add_safety_settings` with `HARM_CATEGORY_DANGEROUS_CONTENT` and `BLOCK_NONE`, which turns off blocking for the dangerous-content harm category. The source gives no reason; review this setting before using the sample beyond a test. The bucket `gemini-bre-repo`, the client key `DEMO_AIPLATFORM` and the model key `gemini-flash` are the sample's own values.
- The prompt is shown in the source as one table cell (a Prompt / Input data / Response layout); it is summarized above rather than fenced. The source states that the document does not show RAG to ground the rule in enterprise-specific content (for example legal policies); this can be added with a context retrieval module passed as context when calling Gemini, and Gemini's pre-trained capabilities are used for the explanation and recommendation.
- Shared responsibility, data governance and pricing links in the source: Gemini Enterprise Agent Platform shared responsibility, "How Gemini for Google Cloud uses your data", and the Pricing Calculator.
- Boundaries: Agent Platform and Gemini models are covered by the gcp-agent-platform skill; Cloud Storage by gcp-storage; Cloud SQL by gcp-databases-relational.
- The source also shows a diagram, which is omitted.
- Corrected from the official docs: in `execute_rule` the source's `ELSE` branch after `get_objects` only contains the comment `" Handle error`, so a failed rule download (for example HTTP 403 or 404) still calls the model with an empty instruction and returns its answer as a normal result; the sample above returns an empty `rv_response_text` instead. Callers should treat an empty response as "rule not evaluated".

## Related

- [data-protection-with-cloud-dlp.md](./data-protection-with-cloud-dlp.md)
- [serving-subsystem-sap.md](./serving-subsystem-sap.md)
