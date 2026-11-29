---
source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/backend-basics
---

# Agent Assist backend modules

Backend modules are an out-of-the-box option for integrating Agent Assist into your system. They include a Cloud Pub/Sub interceptor service and a UI connector service: the interceptor processes feature-related event notifications from Dialogflow using Cloud Pub/Sub topics, and the UI connector pushes them to the agent desktop UI. UI connectors also support feedback signals from the agent desktop and send them to Dialogflow.

## Signature / Usage

### Code repository directory structure

Contact your Google representative for permissions if you are not able to access the repository.

```text
.
├── cloud-pubsub-interceptor
│   ├── Dockerfile: Docker-image creation for Cloud Pub/Sub Interceptor deployment on Cloud Run
│   ├── main.py: A starter for flask app
│   ├── requirements.txt: Python packages for running Cloud Pub/Sub Interceptor service
│   └── unit_test.py: Unit test code for Cloud Pub/Sub Interceptor
├── cloudbuild.yaml: An example configuration file for Cloud Build
├── deploy.sh: An automated deployment script
├── images
├── readme.md
└── ui-connector
    ├── Dockerfile: Builds Docker image for UI Connector deployment on Cloud Run
    ├── auth.py: JWT validation and registration handling
    ├── auth_options.py: Support for authentication through different identity providers
    ├── config.py: Configuration for variables about authentication, logging, and CORS origins
    ├── dialogflow.py: With Dialogflow utilities for runtime-conversation handling
    ├── main.py: A starter for flask app
    ├── requirements.txt: Python packages for running UI Connector
    ├── templates
    │   └── index.html: A simple interactive demo
    └── unit_test.py: Unit test code for UI Connector
```

## Notes

- Components: Cloud Pub/Sub, Cloud Pub/Sub interceptor, Memorystore for Redis, UI connector; the UI connector's JWT secret key is stored in Secret Manager.
- Cloud Pub/Sub: topics are configured in conversation profiles. Agent Assist publishes suggestions, new messages, new recognition-result notifications, and conversation lifecycle-related events to the topic. Suggestions are `HumanAgentAssistantEvent`; new messages and conversation lifecycle events are `ConversationEvent`. For each conversation profile, these four kinds of event messages are published to different topics. For example, a conversation lifecycle event message might be `{"conversation":"projects/your-project-id/locations/global/conversations/your-conversation-id","type":"CONVERSATION_STARTED"}`, which indicates the start of a conversation.
- Cloud Pub/Sub interceptor: deployed on Cloud Run; every container instance (server) is identical. It processes event messages posted by Cloud Pub/Sub topics using HTTP requests, and publishes the messages received to Redis Pub/Sub channels specific to the conversation name and the UI connector server ID. The channel format is `{connector_id}:{conversation_name}`.
- Redis (Memorystore for Redis): records the UI connector server ID for each conversation in the mapping `<conversation_name, connector_id>`, and forwards event notifications published by the interceptor to the corresponding UI connector server using the Redis Pub/Sub mechanism.
- UI connector: an application deployed on Cloud Run that exposes a RESTful Dialogflow API proxy and a SocketIO WebSocket endpoint to stream Dialogflow messages originating from Agent Assist. Because WebSocket connections are stateful, the agent desktop stays connected to the same container throughout the lifespan of the connection, so every UI connector server handles different conversations and subscribes to distinct Redis Pub/Sub channels (`{connector_id}:*`).
- UI connector server tasks: support a customized authentication method for agent desktops; generate a temporary JWT after authenticating the agent desktop's customized token (requests to the Dialogflow API or the WebSocket connection are validated against the attached JWT instead of the original agent token); establish a SocketIO WebSocket connection with the authenticated agent desktop based on a given conversation name; subscribe event messages to Redis Pub/Sub channels for the conversations it handles; push Agent Assist events to the desktop UI as they are received.
- Secret Manager: the UI connector needs a JWT secret key to generate temporary JWTs for authenticated agent desktops; the key is stored in Secret Manager.
- Pricing and quotas: Agent Assist integrations include services with their own pricing and quota limits. Agent Assist: https://cloud.google.com/agent-assist/pricing, https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/quotas. Pub/Sub: https://cloud.google.com/pubsub/pricing, https://docs.cloud.google.com/pubsub/quotas. Memorystore: https://cloud.google.com/memorystore/docs/redis/pricing, https://docs.cloud.google.com/memorystore/docs/redis/quotas. Cloud Run: https://cloud.google.com/run/pricing, https://docs.cloud.google.com/run/quotas.
- The source points to the latest instructions in https://github.com/GoogleCloudPlatform/agent-assist-integrations/tree/b00b1c1438d655d0cb37848382f3ac7039433bfb/aa-integration-backend and to the backend modules installation guide https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/backend-module-install.
- Distance: Pub/Sub itself is covered by `gcp-messaging-workflows`; Secret Manager by `gcp-security`.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/backend-basics (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [pub-sub.md](./pub-sub.md)
- [custom-events.md](./custom-events.md)
- [feedback.md](./feedback.md)
