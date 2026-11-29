---
source: https://docs.cloud.google.com/dialogflow/docs/editions
---

# Dialogflow Agent Types and Editions

Dialogflow offers two agent types (Dialogflow CX and Dialogflow ES) and several editions, each with different features, pricing, and quotas. CX agents use a graph of flows and pages; ES agents use a flat structure of intents.

## Signature / Usage

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/alpha/dialogflow/agent/describe (gcloud 593.0.0 help). The command describes the Dialogflow ES agent of a project (the ES agent type compared on this page).

```bash
gcloud alpha dialogflow agent describe --project="my-project"
```

## Options / Props

### Agent types

| X | Item |
|---|---|
| Dialogflow CX agent | Advanced agent type for large or complex applications. Supports a generative design with Playbooks and a deterministic approach based on Flows. |
| Dialogflow ES agent | Standard agent type for small to medium, moderately complex applications. Intents are the building blocks and Contexts control conversation paths. |

### ES versus CX

| Category | Dialogflow ES agent | Dialogflow CX agent |
|----------|---------------------|---------------------|
| Editions | Dialogflow ES Trial Edition, Dialogflow ES Essentials Edition | Dialogflow CX Edition |
| Agent building blocks | Flat structure of intents | Graph structure of flows and pages |
| Conversation control | Linear paths simulating nonlinear paths using intents as nodes and contexts to control paths | State machine model; pages as nodes and state handlers control paths |
| Console user experience | Mostly text forms | Visual graphs showing conversation paths and text forms for configurations |
| Intent reusability | Intents are coupled with fulfillment, events, and responses; difficult to reuse | Intents are simplified to remove this coupling and made highly reusable |
| Webhook error handling | Errors quietly ignored by agent, passed to API caller if present | Explicit built-in error event handling |
| Event handling | Invoked events trigger intent matches | Event handlers are built-in types with powerful controls |
| Conditional response messages | Requires webhook calls | Static in fulfillment, static conditions for a route, or webhook calls |
| Parameter scope | Intent, context, or event | Intent, form, or session |
| Built-in testing | Not provided | Provided |
| Redaction | Not provided | Provided |
| Conditional logic | Not provided | Provided |
| DTMF input | Not provided | Provided |
| System functions for advanced responses and conditions | Not provided | Provided |
| Advanced NLU | Not provided | Provided |
| Agents per project | 1 | 1000 |
| Recommended agent size | Up to medium size agents | Up to very large |
| Recommended agent complexity | Up to moderately complex agents | Up to highly complex |
| Learning curve to design a simple agent | Basic | Moderate |
| Learning curve to design a complex agent | High | Moderate |
| Pricing and quotas | Granular | Simplified |

### Editions

| X | Item |
|---|---|
| Dialogflow ES Trial Edition | No-cost edition with most features of the standard ES agent type. Limited quota; support by community and email. For experimenting with Dialogflow ES. |
| Dialogflow ES Essentials Edition | Pay-as-you-go edition of the standard ES agent type. Production-ready quotas and Google Cloud support. |
| Dialogflow CX Edition | Pay-as-you-go edition of the advanced CX agent type. Production-ready quotas and Google Cloud support. |

### Dialogflow CX Edition

| Feature | Dialogflow CX Edition |
|---------|-----------------------|
| Text (includes all DetectIntent, StreamingDetectIntent, and FulfillIntent requests that do not contain audio) | 1200 requests per minute |
| Audio input/output (speech recognition, speech-to-text, STT, speech synthesis, text-to-speech, TTS, telephony) | 600 requests per minute |
| Service Level Agreement | SLA (https://cloud.google.com/dialogflow/sla) |
| Support | Eligible for Cloud Support packages with committed response times |
| Terms of Service | Google Cloud Platform ToS |

### Dialogflow ES Trial and Essentials Editions

| Feature | Trial Edition | Essentials Edition |
|---------|---------------|--------------------|
| Text (includes all DetectIntent and StreamingDetectIntent requests that do not contain audio) | Production-ready quota, no charge | Production-ready quota |
| Audio input (also known as speech recognition, speech-to-text, STT) | Limited quota, no charge | Production-ready quota |
| Audio output (also known as speech synthesis, text-to-speech, TTS) | Limited quota, no charge | Production-ready quota |
| Knowledge connectors (Beta) | Limited quota, no charge | Production-ready quota, no charge |
| Sentiment analysis | Not available | Unlimited quota |
| Dialogflow ES phone gateway Includes audio input and output. | Toll-free number not available; limited quota, no charge | Production-ready quota |
| Mega agent | Limited quota, no charge | Unlimited quota |
| Service Level Agreement | None | SLA |
| Support | Community support and via email | Eligible for Cloud Support packages with committed response times |
| Terms of Service | Dialogflow ES Trial Edition ToS | Google Cloud Platform ToS |

## Notes

- The source edition tables also list per-request, per-minute and per-character prices for the pay-as-you-go editions; they are not copied here. See https://cloud.google.com/products/conversational-agents/pricing and https://docs.cloud.google.com/dialogflow/quotas.
- The example is a Dialogflow ES (API v2) command; no CX example exists for this topic in the source.
- For a detailed ES to CX comparison, the source points to "Migrating from Dialogflow ES to Dialogflow CX" (https://docs.cloud.google.com/dialogflow/cx/docs/how/migrate).
- Source: https://docs.cloud.google.com/dialogflow/docs/editions (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/alpha/dialogflow/agent/describe (gcloud 593.0.0 help)

## Related

- [basics.md](./basics.md)
- [agent.md](./agent.md)
