---
source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/model-training
---

# Model training and allowlist management

Train and deploy a Smart Reply model using the Agent Assist Console, test its performance, and manage the model's allowlist. All runtime operations must be carried out by calling the API directly (see the Agent Assist how-to guides).

## Signature / Usage

### Create and train a new model

In the Agent Assist Console select the Smart Reply card and click **Get started**. The tutorial walks you through creating a dataset, training and deploying a Smart Reply model, and creating a conversation profile, using a model you create (trained on your own data or the public conversation dataset) or a demo model. The source has no code. The following Cloud Storage URIs are the conversation data examples from the conversation dataset page, which describes creating a conversation dataset manually:

```text
gs://mydata/conversationjsons/conv0*.json
gs://mydatabucket/test/conv.json
```

### Model allowlist management

When a Smart Reply model is created in the console, the process also generates the **allowlist**: all possible suggestions generated using your selected conversation dataset. Open **Models** > the model's name > **Details**; tabs: **Unreviewed**, **Allowed**, **Blocked**. Select messages in **Unreviewed messages** and use **MOVE TO ALLOWED** / **MOVE TO BLOCKED**, or the three-dot menu of an individual message.

## Notes

- Allowlist sections: each message belongs to one of **Unreviewed**, **Allowed** or **Blocked**. Blocked suggestions cannot be suggested to agents at runtime. Only suggestions on the **Allowed** and **Unreviewed** lists are surfaced during a conversation. By default, all suggestions on the allowlist are set to **Unreviewed** when a model is created.
- An allowlist might have 50,000+ messages; Agent Assist automatically groups messages with similar meaning (**Show (X) similar messages**). You can search with the **search entries** bar.
- Editing: edit only for spelling and grammar and do not change the meaning of the message; the more the edited text deviates from the meaning in the model, the less likely that message is to be surfaced. Messages created with **+Add a message** are likewise less likely to be surfaced at runtime.
- Next step: use your deployed model to create a conversation profile.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/conversation-dataset
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/model-training (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [conversation-dataset.md](./conversation-dataset.md)
- [conversation-data-format.md](./conversation-data-format.md)
- [regionalization.md](./regionalization.md)
