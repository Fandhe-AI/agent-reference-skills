---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/vertex-ai-sdk/use-function-calling
---

# SAP function calling on SAP BTP: consume the OData service and invoke it from Gemini

SAP BTP edition v1.1 only. After you create the OData service (see `function-calling-btp-odata-service.md`), define it as a service consumption model in your SAP BTP environment (service consumption model, HTTP outbound service, communication scenario, communication arrangement), then declare it to Gemini with `ADD_FUNCTION_DECLARATION` and the `is_connection_parameters` structure and invoke it automatically.

## Signature / Usage

### Define the OData service on SAP BTP

1. **Service consumption model:** in your ABAP project, open the context menu and select **New > Other ABAP Repository Object > Business Services > Service Consumption Model**. Upload the EDMX file you generated earlier, enter a name and description, set **Remote Consumption Mode** to **OData**, and click **Finish**.
2. **HTTP outbound service:** select your package, click **New > Other ABAP Repository Object**, set **Service Type** to **HTTP Service**, and set **Default Path Prefix** to the path prefix of your OData service in the backend SAP system (the value of **Request URI** in the **SAP Gateway Client**).
3. **Communication scenario:** select **Communication Scenario** in the ABAP project, enter a name and description, set **Communication Scenario Type** to **Customer Managed**, and on the **Outbound** tab set the values in the settings table below. Under **Outbound Services** add the outbound service you created and make sure **Default Path Prefix** is correct (otherwise click **Synchronize**). Save.
4. **Communication arrangement:** in the SAP Fiori launchpad of the BTP ABAP system where the ABAP SDK for Google Cloud is installed, open the **Communication Arrangement** app, click **New**, select your communication scenario as **Scenario**, enter an **Arrangement name**, click **Create**, select the communication system you created in the previous step in **Communication System**, and click **Save**.

### Instantiate the Gemini multimodal invoker class

```abap
DATA(lo_model) = NEW /goog/cl_generative_model( iv_model_key = 'MODEL_KEY' ).
```

### Add function declaration for an OData service

Call `ADD_FUNCTION_DECLARATION` each time you need to add an OData service as a function to the LLM context.

```abap
DATA lt_parameters TYPE /goog/cl_generative_model=>tt_parameter_properties.
DATA ls_connection_parameters TYPE /goog/cl_generative_model=>ty_connection_parameters.

APPEND VALUE #( parameter_name = 'PARAMETER_NAME'
                type           = 'PARAMETER_TYPE'
                description    = 'PARAMETER_DESCRIPTION'
                is_required    = 'PARAMETER_IS_REQUIRED' ) TO lt_parameters.

ls_connection_parameters-connection_type       = 'ODATA'.
ls_connection_parameters-comm_scenario         = 'COMMUNICATION_SCENARIO'.
ls_connection_parameters-service_id            = 'ODATA_SERVICE_ID'.
ls_connection_parameters-proxy_model_id        = 'ODATA_SERVICE_CONSUMPTION_MODEL_ID'.
ls_connection_parameters-relative_service_root = 'ODATA_ROOT_URI'.
ls_connection_parameters-entity_set_name       = 'ODATA_ENTITY_SET_NAME'.

lo_model->add_function_declaration( iv_name                  = 'FUNCTION_NAME'
                                    iv_description           = 'FUNCTION_DESCRIPTION'
                                    it_parameters            = lt_parameters
                                    is_connection_parameters = ls_connection_parameters ).
```

### Automatically invoke an OData service

With `ABAP_TRUE` in the `IV_AUTO_INVOKE` importing parameter, the SDK invokes the OData service and includes its response in the LLM context to generate the final response.

```abap
lo_model->set_auto_invoke_sap_function( abap_true ).
```

### Generate content and get the selected function

Adapted (not in the official docs): a space is added after `iv_prompt_text =`; the source has none.

```abap
DATA(lv_response) = lo_model->generate_content( iv_prompt_text = 'PROMPT'
                           )->get_text( ).
```

Adapted (not in the official docs): this snippet and the code sample below use `lo_model`, the variable that the sample declares (`NEW /goog/cl_generative_model( ... )`); the official text writes `lo_model_key` in both places.

```abap
DATA(lo_response) = lo_model->set_auto_invoke_sap_function( abap_true
                               )->generate_content( iv_prompt_text = 'PROMPT' ).
lo_response->get_function_call( IMPORTING ev_function_name       = DATA(lv_function_name)
                                          et_function_parameters = DATA(lt_function_parameters) ).
```

### Code sample (OData function calling)

Adapted (not in the official docs): the model instance is called through `lo_model` throughout; the official sample declares `lo_model` but calls `lo_model_key`. A space is added after `iv_prompt_text =`, as above.

```abap
DATA lt_parameters TYPE /goog/cl_generative_model=>tt_parameter_properties.
DATA ls_connection_parameters TYPE /goog/cl_generative_model=>ty_connection_parameters.
TRY.
     DATA(lo_model) = NEW /goog/cl_generative_model( iv_model_key = 'MODEL_KEY' ).
     APPEND VALUE #( parameter_name = 'PARAMETER_NAME'
                     type           = 'PARAMETER_TYPE'
                     description    = 'PARAMETER_DESCRIPTION'
                     is_required    = 'PARAMETER_IS_REQUIRED' ) TO lt_parameters.

     ls_connection_parameters-connection_type       = 'ODATA'.
     ls_connection_parameters-comm_scenario         = 'COMMUNICATION_SCENARIO'.
     ls_connection_parameters-service_id            = 'ODATA_SERVICE_ID'.
     ls_connection_parameters-proxy_model_id        = 'ODATA_SERVICE_CONSUMPTION_MODEL_ID'.
     ls_connection_parameters-relative_service_root = 'ODATA_ROOT_URI'.
     ls_connection_parameters-entity_set_name       = 'ODATA_ENTITY_SET_NAME'.

     DATA(lv_response) = lo_model->add_function_declaration(
                                         iv_name                  = 'FUNCTION_NAME'
                                         iv_description           = 'FUNCTION_DESCRIPTION'
                                         it_parameters            = lt_parameters
                                         is_connection_parameters = ls_connection_parameters
                                   )->set_auto_invoke_sap_function( abap_true
                                   )->generate_content( iv_prompt_text = 'PROMPT'
                          )->get_text( ).
        IF lv_response IS NOT INITIAL.
          out->write( lv_response ).

      ENDIF.

  CATCH /goog/cx_sdk INTO DATA(lo_cx_sdk).
      out->write( lo_cx_sdk->get_text( ) ).
ENDTRY.
```

## Options / Props

### Communication scenario outbound settings

| Field | Value |
| --- | --- |
| Communication Scenario Type | **Customer Managed** |
| Allowed Instances | **One instance per scenario & communication system** |
| Supported Authentication methods | **Basic**, **X.509** and **OAuth 2.0** |
| OAuth 2.0 Grant Type | **SAML 2.0 Bearer Assertion** |

### Placeholders

| Placeholder | Meaning |
| --- | --- |
| `PARAMETER_TYPE` | The data type of the parameter, such as `string`, `integer`, or `boolean` |
| `PARAMETER_IS_REQUIRED` | If the parameter is mandatory for the function to operate, pass the `ABAP_TRUE` value |
| `COMMUNICATION_SCENARIO` | The ID of the communication scenario that you created |
| `ODATA_SERVICE_ID` | The ID of the outbound service that you created for the OData service |
| `ODATA_SERVICE_CONSUMPTION_MODEL_ID` | The ID of the service consumption model that you created for the OData service |
| `ODATA_ROOT_URI` | The root URI of the OData service in the backend SAP system |
| `ODATA_ENTITY_SET_NAME` | The entity set name of the OData service to be declared as a function |
| `FUNCTION_NAME` / `FUNCTION_DESCRIPTION` | Name and description of the function declared for the OData service |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/vertex-ai-sdk/use-function-calling (SAP BTP edition v1.1; retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The Console / ADT click-paths are reduced to the settings above. The communication system selected in the communication arrangement is the one the twin says you created "in the previous step"; the twin does not show its creation steps.
- Source inconsistency: the twin's "Automatically invoke an OData service" section refers to defining "your function module" by the schema in "Create an SAP function module"; for OData use the schema on `function-calling-btp-odata-service.md`.
- Corrected from the official docs: the sample declares `lo_model` but calls `lo_model_key`, and the `get_function_call` snippet uses `lo_model_key`; both use `lo_model` above.
- Corrected from the official docs: both `generate_content` calls write `iv_prompt_text ='PROMPT'` without a space after `=`; the space is added.
- Suspected source error left verbatim: the twin says to upload the EDMX file in the **Package** field.
- The communication scenario allows Basic, X.509 and OAuth 2.0 authentication methods for the outbound OData call; choose and protect credentials in the communication system and arrangement, not in ABAP code.
- Boundary: SAP BTP, ABAP environment communication management is an SAP topic.

## Related

- [function-calling-btp-odata-service.md](./function-calling-btp-odata-service.md)
- [function-calling-sap-function-modules.md](./function-calling-sap-function-modules.md)
