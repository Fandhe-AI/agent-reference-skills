---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/vertex-ai-sdk/use-function-calling
---

# SAP function calling on SAP BTP: create the OData service

SAP BTP edition v1.1 only. Besides SAP function modules, the Agent Platform SDK for ABAP in your SAP BTP, ABAP environment can pass an OData (Open Data Protocol) service name to Gemini as a function declaration and invoke the OData service automatically when calling the model. The flow is the same seven steps as for function modules, with the SDK calling the OData service in step 4 and the model answering with the OData service output. This page covers building the OData service in the backend SAP system; consumption on SAP BTP is on `function-calling-btp-odata-declare-invoke.md`.

Prerequisites: Agent Platform API enabled; Agent Platform SDK for ABAP installed; authentication set up; model generation parameters configured (category `abap-sdk-vertex-ai-setup`, https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/vertex-ai-sdk/install-configure-vertex-ai-sdk-abap).

## Signature / Usage

### OData service schema

Create an OData service for automatic invocation by the SDK as a function by using this schema:

```json
{
    "UserRequest": "Input Prompt as user request",
    "FunctionResponse": null,
    "ModifiedUserRequest": null,
    "ContextParameters": [
        {
            "ParameterName": "Parameter 1",
            "ParameterValue": "Value 1"
        },
        {
            "ParameterName": "Parameter 2",
            "ParameterValue": "Value 2"
        }
    ]
}
```

### Create the OData service entities

1. Create an entity by using the schema above. It accepts the user request as a prompt, forwards it to Gemini, and is declared as a function by using the Agent Platform SDK for ABAP. It also carries back the OData function response from the backend SAP system to BTP, which is then added to the Gemini model context. Set an appropriate name and the attributes in the first table below (keep defaults for all other attributes). To place more entities in the same OData service, create them with the same schema.
2. Create another entity named `ContextParameters` with the attributes in the second table below. It contains the function parameters and the values that the Gemini model provides.
3. Create entity sets for all the entities you created.
4. Create an association between each entity from step 1 and `ContextParameters`: set a name; **Principal Entity** = the step 1 entity; **Principal Entity Cardinality** = `M`; **Dependent Entity** = `ContextParameters`; **Dependent Entity Cardinality** = `M`; save and generate the OData runtime artifacts.
5. Add the created OData service in SAP Gateway and activate the ICF node.
6. Generate the EDMX file for the OData metadata: go to TCode `/iwfnd/maint_services`, get the metadata for the OData service, and save the formatted XML with the `.edmx` file extension.

### Write the OData function logic

In the generated `MPC_EXT` class, add and activate a deep entity type:

```abap
TYPES:
  BEGIN OF ts_function_deep_entity,
    user_request          TYPE string,
    function_response     TYPE string,
    modified_user_request TYPE string,
    context_parameters    TYPE TABLE OF ts_contextparameters WITH DEFAULT KEY,

  END OF ts_function_deep_entity.
```

Then redefine the `CREATE_DEEP_ENTITY` method of the generated `DPC_EXT` class: add a `CASE` statement for each OData entity if you created more than one; write the ABAP logic to get or prepare the response that augments the context for Gemini in the BTP application; set the response in **FUNCTION_RESPONSE**; set the modified prompt in **MODIFIED_USER_REQUEST**; bind the overall response in the message with the `COPY_DATA_TO_REF` OData method. Sample ABAP logic:

```abap
TRY.
     DATA: ls_request TYPE <z*_mpc_ext>=>ts_function_deep_entity.

     CASE io_tech_request_context->get_entity_type_name( ).
       WHEN <z*_mpc_ext>=>gc_ENTITY_NAME.
         CALL METHOD io_data_provider->read_entry_data
           IMPORTING
             es_data = ls_request.

 <ABAP logic to formulate OData function response>

         ls_request-modified_user_request = 'MODIFIED_GEMINI_PROMPT'.
         ls_request-function_response = 'ODATA_FUNCTION_RESPONSE'.

         CALL METHOD me->copy_data_to_ref
           EXPORTING
             is_data = ls_request
           CHANGING
             cr_data = er_deep_entity.
 ENDCASE.
     CATCH /iwbep/cx_mgw_busi_exception.
     CATCH /iwbep/cx_mgw_tech_exception.
 ENDTRY.
```

If you have more than one field, or a nested structure or table, to pass as the function response, serialize the ABAP type into a string by using the `SERIALIZE_JSON` method of the `/GOOG/CL_JSON_UTIL` class of the SDK.

## Options / Props

### Schema fields

| Schema field | Field type | Input/Output mode | Description |
| --- | --- | --- | --- |
| `UserRequest` | `String` | Input only | The input prompt that the user enters |
| `FunctionResponse` | `String` | Output only | The output of the OData service. It can be a single value or a serialized JSON string |
| `ModifiedUserRequest` | `String` | Output only | The modified `UserRequest` field, which is fed to Gemini as the prompt |
| `ContextParameters` | `Table of parameters` | Input only | The table of parameters, which includes parameter names and values |
| `ParameterName` | `String` | Input only | Name of the function parameter |
| `ParameterValue` | `String` | Input only | Value of the function parameter, as suggested by Gemini |

### Step 1 entity attributes

| Name | Is key? | EDM core type | ABAP field name |
| --- | --- | --- | --- |
| `UserRequest` | Yes | `Edm.String` | `USER_REQUEST` |
| `FunctionResponse` | No | `Edm.String` | `FUNCTION_RESPONSE` |
| `ModifiedUserRequest` | No | `Edm.String` | `MODIFIED_USER_REQUEST` |

### `ContextParameters` entity attributes

| Name | Is key? | EDM core type | ABAP field name |
| --- | --- | --- | --- |
| `ParameterName` | Yes | `Edm.String` | `PARAMETER_NAME` |
| `ParameterValue` | Yes | `Edm.String` | `PARAMETER_VALUE` |

### Placeholders in the sample logic

| Placeholder | Meaning |
| --- | --- |
| `ENTITY_TYPE` | The name of the OData entity that you created in step 1 |
| `MODIFIED_GEMINI_PROMPT` | The modified prompt provided by Gemini |
| `ODATA_FUNCTION_RESPONSE` | The response provided by the OData service |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/vertex-ai-sdk/use-function-calling (SAP BTP edition v1.1; retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Edition: the OData variant is documented only on the BTP twin. The on-premises or any cloud edition v1.15 twin documents SAP function modules, Claude, Gemma, thought signatures and chaining instead.
- Source inconsistency: the placeholder list names `ENTITY_TYPE`, while the sample uses `<z*_mpc_ext>=>gc_ENTITY_NAME`; the `<ABAP logic to formulate OData function response>` line is a placeholder in the twin's block, not elided by this page. The twin's block sits in a 4-backtick fence with a stray inner fence line after `ENDTRY.`; the range here ends at `ENDTRY.` and removes the 3-space indent.
- Omitted: the Console / ADT click-path detail beyond the settings kept above.
- The OData service runs in the backend SAP system with the SDK-supplied `ContextParameters`; validate parameter values in the `CREATE_DEEP_ENTITY` logic before reading SAP data.
- Boundary: SAP Gateway and OData service development are SAP topics; Agent Platform itself is covered by the gcp-agent-platform skill.

## Related

- [function-calling-btp-odata-declare-invoke.md](./function-calling-btp-odata-declare-invoke.md)
- [function-calling-sap-function-modules.md](./function-calling-sap-function-modules.md)
