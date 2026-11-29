---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/integration/sip-trunk/cloud-setup
---

# SIP Trunk: Google Cloud Project Setup

Steps to configure a Google Cloud project for the telephony (SIP trunk) integration: select or create a project, grant permissions, request phone number API access, and create a Conversational AI conversation profile with a Google Telephony Platform (GTP) phone number using a Colab Enterprise notebook.

## Signature / Usage

### Conversation profile and phone number via notebook

1. Go to Colab Enterprise. If prompted, enable the Compute Engine, Dataform, and Vertex APIs.
2. Select **Import notebooks**, choose **URL**, enter `https://github.com/GoogleCloudPlatform/dialogflow-integrations/blob/master/tools/SIP_SIPREC_integration_Dialogflow_CURL_commands_with_SIP_TRUNK_management.ipynb`, and import.
3. Fill `PROJECT_ID` (the Google Cloud project ID to associate with the integration), `REGION` (your chosen region; all Dialogflow regions are supported) and optionally `JWT` (leave as is or enter your value; if blank, SSO is used by default); run the **Project** section and allow the notebook to access your Google credentials.
4. Under **Configuring Conversational AI for SIP/SIPREC**, run the **Create a dummy Dialogflow ES agent...** code without changes. It creates a dummy Dialogflow ES agent and sets its tier to Enterprise.
5. In the **Script to create a `ConversationProfile`...** section, set `CONVERSATION_PROFILE_NAME` (any string; default or your own), `SECURITY_SETTINGS` (any string; default or your own), `PHONE_NUMBER_COUNTRY_CODE` (country code for your GTP phone number) and `CX_AGENT_NAME` (the Dialogflow CX agent the generated conversation profile is associated with), then run it. The output includes the generated `ConversationProfile` name, security settings, and GTP phone number.
6. Verify in the Dialogflow ES console (agent `Dummy_ES_agent`, correct project, upgraded to the **Essentials** edition), the Agent Assist console (**Conversation profiles**: a profile with your `CONVERSATION_PROFILE_NAME`), and the Conversational AI Insights console (transcripts of your Dialogflow CX agent imported).

### SIP header that refers to this project

The SIP trunk concepts page states that the conversation profile created in this setup has `sipConfig.createConversationOnTheFly` set to `true`, and that the SBC sets the conversation ID in the SIP INVITE with the project ID from this setup, for example:

```text
Call-Info: <http://dialogflow.googleapis.com/v2beta1/projects/gcp-project-id-12345/conversations/CID-297363723_79131759_799783510>;purpose=Goog-ContactCenter-Conversation
```

## Notes

- The GitHub link `https://github.com/GoogleCloudPlatform/dialogflow-integrations/blob/master/tools/SIP_SIPREC_integration_Dialogflow_CURL_commands_with_SIP_TRUNK_management.ipynb` is the source's own link to the repository's default branch (`master`), not to a commit or tag; no commit is pinned here, so the linked files can change after the retrieval date (2026-11-28).
- Create a project: you need the Project Creator role (`roles/resourcemanager.projectCreator`), which contains the `resourcemanager.projects.create` permission. Selecting a project doesn't require a specific IAM role.
- Permissions: in **IAM & Admin** > **IAM**, select or create a service account and assign the **`Dialogflow API Admin`** role (`roles/dialogflow.admin`); this role is required for telephony integration.
- Phone number API access: using the phone number API methods requires special access; contact your Google representative.
- A SIP trunk is connected to a project for communication reasons only; its effect is not limited to that project. If the same SIP trunk serves development, testing and production projects, only the first request to create the trunk succeeds and the rest of the requests to create the SIP trunk in the same region and hostname fail. You can use a separate project solely to manage SIP trunks and establish SBC groups per environment in the trunk UI.
- A dummy Dialogflow ES agent is required to access Dialogflow API endpoints; each Google Cloud project can have a single Dialogflow ES agent. Try the notebook in a disposable project first, because it creates an agent and a conversation profile.
- Optional quota: Dialogflow ES Essentials and Dialogflow CX come with standard quotas; if you use only Agent Assist, Transcription or Call Recording, the default is the Dialogflow ES Essentials quota. The standard quota is usually enough for setup and testing, but runtime applications require an increase (see the Dialogflow quotas page).
- Optional: enable audit logging for `dialogflow.googleapis.com` (Admin Read, Data Read, Data Write) to see the individual Conversational AI API calls and the credentials used.
- Distance: IAM in general and service accounts are covered by `gcp-foundation`.
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/integration/sip-trunk/cloud-setup (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/dialogflow/cx/docs/concept/integration/sip-trunk/concepts-troubleshooting

## Related

- [sip-trunk-overview.md](./sip-trunk-overview.md)
- [sip-trunk-concepts-troubleshooting.md](./sip-trunk-concepts-troubleshooting.md)
- [sip-trunk-concepts-troubleshooting-headers.md](./sip-trunk-concepts-troubleshooting-headers.md)
