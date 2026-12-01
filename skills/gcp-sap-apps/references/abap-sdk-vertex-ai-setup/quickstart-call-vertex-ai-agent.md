---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/quickstart-call-vertex-ai-agent
---

# Quickstart: call an Agent Platform AI agent from ABAP (on-premises or any cloud edition v1.15)

This quickstart shows how to call an AI agent, built with the Agent Development Kit (ADK) and deployed to a managed agent runtime, from an ABAP program by using the on-premises or any cloud edition of ABAP SDK for Google Cloud (v1.15). It does not cover creating or deploying the agent. You deploy the agent first, note its `REASONING_ENGINE_ID`, and then run an ABAP report that calls the `streamQuery` method of the reasoning engine through `/GOOG/CL_AIPLATFORM_V1`.

## Signature / Usage

### Before you begin

- A Google Cloud account and project with billing enabled.
- The on-premises or any cloud edition of ABAP SDK for Google Cloud installed and configured, and authentication to Google Cloud APIs set up (client key).
- The Agent Platform API enabled in your project.
- A Cloud Storage bucket to store the agent deployment files.

### Deploy the agent

Create, test and deploy your agent (this quickstart uses a weather and time agent) by following the ADK guide sections "Create your agent", "Try your agent locally" and "Deploy your agent to Agent Engine" (https://google.github.io/adk-docs/deploy/agent-engine/). Grant the deployed agent the required permissions to use managed sessions (https://google.github.io/adk-docs/deploy/agent-engine/#grant-the-deployed-agent-permissions).

After deployment you get a resource identifier like the following; note the `REASONING_ENGINE_ID` (for example `6384464913570601984`):

```text
AgentEngine created. Resource name: projects/project_id/locations/us-central1/reasoningEngines/REASONING_ENGINE_ID
```

### Create the ABAP program

In transaction `SE38` create an executable program in your custom namespace (for example `ZDEMO_CALL_AGENT`, title `Call Agent Platform AI Agent`, type **Executable Program**), save it as a **Local Object**, and add this code in the ABAP Editor:

Adapted (not in the official docs): the source deserializes only `lt_result_event_tab[ 3 ]` as the final response and reads `content-parts[ 1 ]` without a check; `stream_query` returns a variable number of events (for example one per tool call), so the program deserializes every event, keeps the last one that carries text, and stops with a message when no event has text.

```abap
  REPORT zdemo_call_agent.

  DATA lv_p_projects_id          TYPE string.
  DATA lv_p_locations_id         TYPE string.
  DATA lv_p_reasoning_engines_id TYPE string.
  DATA ls_input                  TYPE /goog/cl_aiplatform_v1=>ty_1072.

  TYPES: BEGIN OF ty_agent_input,
          message    TYPE string,
          session_id TYPE string,
          user_id    TYPE string,
        END OF ty_agent_input.

  DATA ls_agent_input TYPE ty_agent_input.

  TYPES: BEGIN OF ty_response,
          content TYPE /goog/cl_aiplatform_v1=>ty_695,
        END OF ty_response.
  DATA ls_agent_response TYPE ty_response.

  TRY.

      " Open HTTP Connection
      DATA(lo_client) = NEW /goog/cl_aiplatform_v1( iv_key_name = 'DEMO_AIPLATFORM' ).
      DATA lv_agent_response_txt TYPE string.

      " Populate relevant parameters
      lv_p_projects_id = lo_client->gv_project_id.
      lv_p_locations_id = 'LOCATION_ID'.
      lv_p_reasoning_engines_id = 'REASONING_ENGINE_ID'.

      ls_agent_input-message = 'What is the weather in New York'. "Prompt
      ls_agent_input-user_id = 'use-101'.
      ls_input-class_method = 'stream_query'.
      GET REFERENCE OF ls_agent_input INTO ls_input-input.

      lo_client->add_json_name_mapping( iv_abap = 'CLASS_METHOD' iv_json = 'class_method' ).
      lo_client->add_json_name_mapping( iv_abap = 'SESSION_ID'  iv_json = 'session_id' ).
      lo_client->add_json_name_mapping( iv_abap = 'USER_ID' iv_json = 'user_id' ).

      " Call API method: aiplatform.projects.locations.reasoningEngines.streamQuery
      lo_client->stream_query_reasoning_engi( EXPORTING iv_p_projects_id          = lv_p_projects_id
                                                        iv_p_locations_id         = lv_p_locations_id
                                                        iv_p_reasoning_engines_id = lv_p_reasoning_engines_id
                                                        is_input                  = ls_input
                                              IMPORTING es_raw                    = lv_agent_response_txt
                                                        ev_ret_code               = DATA(lv_ret_code)
                                                        ev_err_text               = DATA(lv_err_text)
                                                        es_err_resp               = DATA(ls_err_resp) ).

      " Handle the output
      IF lo_client->is_success( lv_ret_code ).
        SPLIT lv_agent_response_txt AT cl_abap_char_utilities=>newline INTO TABLE DATA(lt_result_event_tab).

        DATA ls_event TYPE ty_response.
        LOOP AT lt_result_event_tab INTO DATA(lv_event) WHERE table_line IS NOT INITIAL.
          CLEAR ls_event.
          " Deserialize each event; keep the last event that carries text
          /goog/cl_json_util=>deserialize_json( EXPORTING iv_json        = lv_event
                                                          iv_pretty_name = /ui2/cl_json=>pretty_mode-extended
                                                IMPORTING es_data        = ls_event ).
          LOOP AT ls_event-content-parts INTO DATA(ls_part) WHERE text IS NOT INITIAL.
            ls_agent_response = ls_event.
            EXIT.
          ENDLOOP.
        ENDLOOP.

        IF ls_agent_response-content-parts IS INITIAL.
          MESSAGE 'No text response from agent' TYPE 'E'.
        ENDIF.
        LOOP AT ls_agent_response-content-parts INTO ls_part WHERE text IS NOT INITIAL.
          cl_demo_output=>display( ls_part-text ).
        ENDLOOP.

      ELSE.
        MESSAGE lv_err_text TYPE 'E'.
      ENDIF.

      " Close HTTP Connection
      lo_client->close( ).

    CATCH /goog/cx_sdk INTO DATA(lo_exception).
      MESSAGE lo_exception->get_text( ) TYPE 'E'.
  ENDTRY.
```

Run the program in `SE38` and check that the result is consistent with the local run of the agent:

```text
Example response: OK. The weather in New York is sunny with a temperature of 25 degrees Celsius (41 degrees Fahrenheit).
```

## Options / Props

### Placeholders to replace in the program

| Placeholder | Meaning |
| --- | --- |
| `DEMO_AIPLATFORM` | The client key for authentication to Google Cloud |
| `LOCATION_ID` | The location where the agent is deployed; you specify it when you initialize the agent (https://google.github.io/adk-docs/deploy/agent-engine/#initialization) |
| `REASONING_ENGINE_ID` | The resource identifier of the agent that you noted after deployment |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/quickstart-call-vertex-ai-agent (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Edition: on-premises or any cloud edition v1.15. The twin's edition switcher also lists the SAP BTP edition v1.1 page at https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/quickstart-call-vertex-ai-agent (not collected).
- Names: the page text says "Agent Runtime" and "Agent Platform", while the section heading and the ADK links say "Vertex AI Agent Engine" / "Agent Engine"; both are copied as the twin writes them. The program title in the source is `Call Agent Platform AI Agent`.
- The ABAP block was dedented by the 6-space indent of its fence in the twin; the 2-space indent inside the block is the twin's own. The fenced ABAP is copied whole; the example output line is the twin's own text (the sample answer reports `25 degrees Celsius (41 degrees Fahrenheit)` as written).
- Adapted from the official docs: the source reads `lt_result_event_tab[ 3 ]`, the third line of the streamed response, as the final agent event without explaining the choice; the number of events depends on the agent (tool calls add events), so the program above takes the last event that carries text instead, and ends with a message instead of an uncaught `CX_SY_ITAB_LINE_NOT_FOUND` when there is none.
- Running this program calls a deployed agent with the permissions of the client key's service account and incurs Agent Platform charges; try it with a test agent. Creating and deploying the agent (ADK, Agent Runtime) is covered by the gcp-agent-platform skill and the ADK documentation https://google.github.io/adk-docs; Cloud Storage buckets: https://docs.cloud.google.com/storage/docs/creating-buckets; billing check: https://docs.cloud.google.com/billing/docs/how-to/verify-billing-enabled.
- Other quickstarts: https://github.com/GoogleCloudPlatform/google-cloud-abap/tree/main/abap-sdk/ZGOOG_SDK_QUICKSTART; code samples: https://docs.cloud.google.com/sap/docs/abap-sdk/samples/all-samples#on-premises-or-any-cloud-edition; developer guide: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/developer.
- Authentication setup is in the abap-sdk-authentication category (https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/authentication); the SDK installation is in abap-sdk-install-config; other ABAP quickstarts are in abap-sdk-quickstarts.

## Related

- [vertex-ai-sdk-overview.md](./vertex-ai-sdk-overview.md)
- [install-configure-on-premises-or-any-cloud.md](./install-configure-on-premises-or-any-cloud.md)
