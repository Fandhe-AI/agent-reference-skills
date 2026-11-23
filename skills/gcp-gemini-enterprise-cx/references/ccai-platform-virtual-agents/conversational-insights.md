---
source: https://docs.cloud.google.com/contact-center/ccai-platform/docs/conversational-insights
---

# Customer Experience Insights with CCAI Platform

Customer Experience Insights (CX Insights) detects and visualizes patterns in contact center data: it runs machine learning analytics (agent and caller sentiment, entity identification, call topics) and lets you review a conversation with audio playback, transcript synchronization and analytics annotations. It can import conversations from Dialogflow CX and Agent Assist. Quality AI builds on CX Insights for quality evaluations of individual conversations, live agents, and virtual agents. This page covers setting CCAI Platform up to send call recordings and chat transcripts to CX Insights.

## Signature / Usage

### Before you begin

- Enable CX Insights on a Google Cloud project (https://docs.cloud.google.com/contact-center/insights/docs/before-you-begin). You must enable the **Speech-to-Text** API (to generate transcripts from call audio recordings) and the **Cloud Storage API** (to access stored call recordings and transcripts; you can use an existing bucket or create a new one). Google recommends creating a new Cloud Storage bucket specifically for CX Insights, with its own service account key.
- Not in the official docs: decide where the integration account's Storage Admin and CX Insights editor grants apply before you create the key. The key is long-lived and is entered in the CCAI Platform portal. Storage Admin (`roles/storage.admin`) "Grants full control of objects and buckets"; granted on a project, it covers every bucket and object in that project, even when CX Insights has its own bucket. `roles/contactcenterinsights.editor` "Grants read and write access to all Contact Center AI Insights resources."; granted on a project, it covers the CX Insights data already there. Create the key only if all of that project's buckets and existing CX Insights data may fall within this account's access (for example a project used only for CCAI Platform and CX Insights); putting CX Insights in a different project from CCAI Platform is not covered by the official docs (see step 4). The source also says "You can either use a pre-existing Cloud Storage bucket or create a new one.", but its portal steps below only show **New Google Cloud Storage**; how to use an existing bucket in the portal, whether a grant on one bucket is enough, and whether **New Google Cloud Storage** creates the bucket itself are not stated in the official docs. This page follows the documented steps, with the role granted in the project as described above.
- Create a Google Cloud service account and key in the project where you use CX Insights (the integration service account whose key you enter in CCAI Platform), and grant it these IAM roles (the source says "grant the following IAM roles to your service account" and does not say on which resource): Storage Admin (`roles/storage.admin`) and Contact Center AI Insights editor (`roles/contactcenterinsights.editor`). The source also lists the Cloud Speech-to-Text Service Agent role (`roles/speech.serviceAgent`), but the IAM reference warns "Do not grant service agent roles to any principals except service agents.", so this page leaves that role out for the account you hold a key for (see Source inconsistency in Notes). The minimum permissions for the integration account are not stated in the official docs.

### Configure CX Insights

1. In the CCAI Platform portal, click **Settings > Developer Settings**.
2. Go to the **Customer Experience Insights** pane, and click **Setup Insights**. The **Enable Customer Experience Insights** dialog appears.
3. Turn on **Enable Customer Experience Insights**.
4. In **Customer Experience Insights Project ID**, enter your CCAI Platform project ID (the source's wording). Use lowercase letters. These steps assume CCAI Platform and CX Insights use the same project, where you enabled CX Insights and created the service account, so that one project ID applies. The official docs do not cover CX Insights in a different project from CCAI Platform; before enabling such a setup, confirm with Google (for example your account team or Support) that it is supported and which project ID this field expects (see Notes).
5. In **Region**, select the region.
6. To send call recordings, turn on **Send call recordings**. To send chat transcripts, turn on **Send chat transcripts**.
   Not in the official docs: before you turn either on, confirm what is sent (call recordings, chat transcripts and the session metadata described below), where it is stored (the Cloud Storage bucket and CX Insights), who can view it (IAM on the bucket and on CX Insights) and how long it is kept; the source states no retention period for this data. If any of these does not meet your data policy, do not turn it on.
7. For **Server Setup**, select **New Google Cloud Storage**.
8. In **GCS Bucket Name**, enter a name for your Cloud Storage bucket.
9. In **Service Account Key**, enter the service account key you created.
10. Optional: in **Folder Path**, edit the folder path. Your edits appear in the paths in the **File Destinations** section. Variables are described in https://docs.cloud.google.com/contact-center/ccai-platform/docs/external-storage#dynamic-folder-path-and-file-names.
11. Click **Save**.
   Not in the official docs: after you have saved and confirmed that the integration works, delete the local key file. When you rotate the key, create the new key, enter it in **Service Account Key** (step 9), click **Save**, and confirm that new conversation data is ingested with the new key; replacing a key in the portal does not revoke the old key in IAM, so only then disable or delete the old key with `gcloud iam service-accounts keys disable KEY_ID --iam-account=SA_EMAIL` or `gcloud iam service-accounts keys delete KEY_ID --iam-account=SA_EMAIL` (both in gcloud 593.0.0), as on [create-a-dialogflow-agent.md](./create-a-dialogflow-agent.md).

### View CX Insights data

View data in the CX Insights Console (https://ccai.cloud.google.com/insights/projects). The conversation ID in CX Insights is either the CCAI Platform call or chat ID, for example `call-123` or `chat-987`. Session metadata is passed when the conversation is uploaded and appears as labels in the CX Insights information section. The session metadata files that CCAI Platform stores in Cloud Storage can also carry SIP header data, for example (from the pass data parameters page):

```text
"sip_headers": {
  "header 1": "value 1",
  "header 2": "value 2"
}
```

## Options / Props

### Imported labels

| Metadata key | Calls | Chats | Description |
|---|---|---|---|
| hold_duration | ✔ |   | Duration that the end-user was put on hold for in seconds. |
| customer_phone_number | ✔ |   | The phone number of the end-user. |
| outbound_number | ✔ |   | The phone number that the outbound call was placed from (outbound calls only). |
| transfers | ✔ | ✔ | The number of times the call was transferred. |
| has_feedback | ✔ | ✔ | Whether the conversation had a feedback response. |
| fail_reason | ✔ | ✔ | The reason for the failure of the conversation. |
| out_ticket_id | ✔ | ✔ | The ticket ID of the conversation. |
| agent_assist_conversation_id_X\* | ✔ | ✔ | The Agent Assist conversation ID of the conversation. |
| dialogflow_conversation_id_X\* | ✔ | ✔ | The Dialogflow CX conversation ID of the conversation. |
| queue_priority_level | ✔ | ✔ | The priority level of the conversation. |
| answer_type | ✔ | ✔ | The type of the answer. |
| session_type_v2 | ✔ | ✔ | The type of the session. |
| menu | ✔ | ✔ | The menu of the conversation. |

### Other metadata values used within CX Insights

| Metadata key | Calls | Chats | Description |
|---|---|---|---|
| id | ✔ | ✔ | The call or chat ID of the session used for the conversation ID. |
| agent_name | ✔ | ✔ | The name of the human agent that handled the conversation. |
| agent_id | ✔ | ✔ | The internal CCaaS ID that identified the human agent. |
| virtual_agent_id | ✔ | ✔ | The internal CCaaS ID that identified the virtual agent. |

## Notes

- `X` in the `agent_assist_conversation_id_X` and `dialogflow_conversation_id_X` keys is a number based on the leg of the conversation where multiple Agent Assist or Dialogflow CX sessions existed.
- You can't use the same CX Insights instance to consume conversations from multiple Google Cloud Contact Center as a Service instances. This leads to duplicate conversation IDs, which is not supported. Conversations with duplicate conversation IDs fail to be uploaded to CX Insights.
- Session metadata stored in Cloud Storage is updated 15 minutes after completion of the session.
- Failure to grant the correct IAM roles prevents CX Insights from functioning correctly. Follow https://docs.cloud.google.com/iam/docs/best-practices-for-managing-service-account-keys for the service account key.
- A dedicated bucket in the same project does not limit a project-level grant, which is why the Before you begin steps above check the project's buckets and CX Insights data before the key is created. The Storage Admin and editor quotes are from the IAM roles references. A bucket-level grant for an existing bucket is not described, because the source's portal steps only show **New Google Cloud Storage** (not in the official docs).
- The role names in the source are the display names Storage Admin, Contact Center AI Insights editor and Cloud Speech-to-Text Service Agent; the IAM role IDs come from the IAM role links in the source (`storage.admin`, `contactcenterinsights.editor`, `speech.serviceAgent`). Contact Center AI Insights is the former name of Customer Experience Insights (API `contactcenterinsights`).
- Source inconsistency: the source lists Cloud Speech-to-Text Service Agent (`roles/speech.serviceAgent`) as the third role to grant to the service account you create and key; it is not granted here because the IAM roles reference describes it as "Gives Speech-to-Text service account access to Cloud Storage resources." with the warning "Do not grant service agent roles to any principals except service agents.", and granting it to a keyed integration account would let anyone holding the key use a service agent's role. Its six permissions (`storage.buckets.get`, `storage.buckets.list`, `storage.objects.create`, `storage.objects.get`, `storage.objects.list`, `storage.objects.update`) are all included in Storage Admin (`roles/storage.admin`), which the source also lists. The Google-managed Speech-to-Text service agent is a different principal from the integration account; whether CCAI Platform or CX Insights needs anything more for the integration account is not stated in the official docs.
- Source inconsistency: step 4 of the source says "In the **Customer Experience Insights Project ID** field, enter your CCAI Platform project ID.", while its Before you begin section enables CX Insights on a Google Cloud project and creates the service account "in the project where you will be using CX Insights". The two agree when CCAI Platform and CX Insights use the same project. The source does not address separate projects, so the page gives the steps for the same-project setup only; whether a separate-project setup is supported, and which project ID the field expects in it, is not stated in the official docs.
- Snippet taken from https://docs.cloud.google.com/contact-center/ccai-platform/docs/va-pass-data-parameters
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/service-accounts/keys/disable and https://docs.cloud.google.com/sdk/gcloud/reference/iam/service-accounts/keys/delete (checked against the gcloud 593.0.0 help; retrieved 2026-11-22 JST)
- Source: https://docs.cloud.google.com/contact-center/ccai-platform/docs/conversational-insights (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/contactcenterinsights (retrieved 2026-11-14; editor role)
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/speech (retrieved 2026-11-14; Cloud Speech-to-Text Service Agent role and its permissions)
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/storage (retrieved 2026-11-14; Storage Admin permissions)

## Related

- [create-a-dialogflow-agent.md](./create-a-dialogflow-agent.md)
- [va-pass-data-parameters.md](./va-pass-data-parameters.md)
