---
source: https://docs.cloud.google.com/dialogflow/es/docs/knowledge-connectors
---

# Dialogflow ES Knowledge Connectors

Knowledge connectors complement defined intents: they parse knowledge documents (for example FAQs or articles) to find automated responses. This feature is Preview (subject to the "Pre-GA Offerings Terms"; Pre-GA features are available "as is" and might have limited support). Knowledge connectors offer less response precision and control than intents; define intents for complex requests and let knowledge connectors handle simple ones.

## Signature / Usage

### Detect intent with a knowledge base (REST, `v2beta1`)

Replace `PROJECT_ID` and `KNOWLEDGE_BASE_ID`. Knowledge bases named in the request override the enabled / disabled settings.

```text
POST https://dialogflow.googleapis.com/v2beta1/projects/PROJECT_ID/agent/sessions/123456789:detectIntent
```

```json
{
 "queryInput": {
   "text": {
     "text": "How do I sign up?",
     "languageCode": "en-US"
   }
 },
 "queryParams": {
   "knowledgeBaseNames": ["projects/PROJECT_ID/knowledgeBases/KNOWLEDGE_BASE_ID"]
 }
}
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "x-goog-user-project: PROJECT_ID" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://dialogflow.googleapis.com/v2beta1/projects/PROJECT_ID/agent/sessions/123456789:detectIntent"
```

### Detect intent with a knowledge base (Python)

```python
def detect_intent_knowledge(
    project_id, session_id, language_code, knowledge_base_id, texts
):
    """Returns the result of detect intent with querying Knowledge Connector.

    Args:
    project_id: The GCP project linked with the agent you are going to query.
    session_id: Id of the session, using the same `session_id` between requests
              allows continuation of the conversation.
    language_code: Language of the queries.
    knowledge_base_id: The Knowledge base's id to query against.
    texts: A list of text queries to send.
    """
    from google.cloud import dialogflow_v2beta1 as dialogflow

    session_client = dialogflow.SessionsClient()

    session_path = session_client.session_path(project_id, session_id)
    print("Session path: {}\n".format(session_path))

    for text in texts:
        text_input = dialogflow.TextInput(text=text, language_code=language_code)

        query_input = dialogflow.QueryInput(text=text_input)

        knowledge_base_path = dialogflow.KnowledgeBasesClient.knowledge_base_path(
            project_id, knowledge_base_id
        )

        query_params = dialogflow.QueryParameters(
            knowledge_base_names=[knowledge_base_path]
        )

        request = dialogflow.DetectIntentRequest(
            session=session_path, query_input=query_input, query_params=query_params
        )
        response = session_client.detect_intent(request=request)

        print("=" * 20)
        print("Query text: {}".format(response.query_result.query_text))
        print(
            "Detected intent: {} (confidence: {})\n".format(
                response.query_result.intent.display_name,
                response.query_result.intent_detection_confidence,
            )
        )
        print("Fulfillment text: {}\n".format(response.query_result.fulfillment_text))
        print("Knowledge results:")
        knowledge_answers = response.query_result.knowledge_answers
        for answers in knowledge_answers.answers:
            print(" - Answer: {}".format(answers.answer))
            print(" - Confidence: {}".format(answers.match_confidence))
```

## Notes

- Region: the knowledge connectors feature is only available for the `global` region. Supported languages: see the Knowledge Connectors column in the languages reference (https://docs.cloud.google.com/dialogflow/docs/reference/language).
- Responses: by default a knowledge base is configured with a single default text response populated with the best matching knowledge answer; you can change it and add rich response messages. Knowledge responses may contain up to three answers per knowledge base; reference them with `$Knowledge.Question[1]` and `$Knowledge.Answer[1]` (the index starts at 1; increase it for more responses).
- Response fields: `queryParams.knowledgeBaseNames` names the knowledge bases for the request (overriding the enabled / disabled settings). The selected match is in `DetectIntentResponse.queryResult`, other potential matches in `DetectIntentResponse.alternativeQueryResults` (both `QueryResult` messages). If a knowledge base provides a potential match, `QueryResult.knowledgeAnswers` lists potential knowledge answers ordered by decreasing match confidence, and if rich responses are defined for the knowledge base, `QueryResult.fulfillmentMessages` contains them.
- Enable **Beta Features** in the agent settings (**General** tab) in the Dialogflow ES console first, then create a knowledge base and document (see `knowledge-bases.md`).
- Enable or disable knowledge bases under **Knowledge** in the console; enabled ones are considered for all intent matching requests that do not specify knowledge bases. The **Adjust Knowledge Results Preference** slider sets how strongly knowledge results are preferred over intents when both match.
- Knowledge connector settings are not currently included when exporting, importing, or restoring agents.
- If the number of defined responses is greater than the number N of knowledge connector response matches, only N responses are returned; three responses are recommended when possible. The behavior for multiple response variants is a known issue (once corrected: one variant chosen at random within a single Text Response or Simple Response box, and one variant from each rich response box).
- If both an intent and a knowledge base are potential matches, the match confidence of each and the knowledge results preference decide the selected match.
- If the knowledge query fails, defined intents are selected, so the detect intent request does not fail; knowledge query errors are in `DetectIntentResponse.alternativeQueryResults[i].diagnosticInfo`.
- Omitted: the source also shows Web UI steps, PowerShell, APIs Explorer, Java and Node.js samples, and a long detect intent response example (with `knowledgeAnswers` entries carrying `answer`, `matchConfidenceLevel` and `matchConfidence`) that elides fields with `...`.
- Source: https://docs.cloud.google.com/dialogflow/es/docs/knowledge-connectors (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- This page covers Dialogflow ES knowledge connectors.

## Related

- [knowledge-bases.md](./knowledge-bases.md)
- [region.md](./region.md)
