---
source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/sa-overview
---

# Supervisor assist overview

Supervisor assist monitors the interaction when an end user connects through the bidirectional API to either a Dialogflow CX playbook live agent or a generative agent, and escalates the conversation to human supervisors for review and intervention. This feature has limited access: contact your Google Cloud representative to access private GA features.

## Signature / Usage

This page has no code of its own. The end user connects through the bidirectional API (`BidiStreamingAnalyzeContent`). The following excerpt is one function from the Python client example on the Agent Assist bidirectional streaming API page; the rest of that example (imports, client and Cloud Storage setup, the `request_iterator` that sends the audio configuration and audio chunks, the response handler and the conversation and participant setup) is left out:

```python
def participant_bidi_streaming_analyze_content(participant, audios):
    """call bidi streaming analyze content API
    """
    bidi_responses = participant_client.bidi_streaming_analyze_content(
        requests=request_iterator(participant, audios)
    )

    for response in bidi_responses:
        bidi_streaming_analyze_content_response_handler(response)
```

## Notes

- Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/sa-overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/bidi-stream-api. In that example `participant_client` is a `dialogflow_v2beta1.ParticipantsClient`, and `request_iterator` and `bidi_streaming_analyze_content_response_handler` are defined in the left-out part.
- Limited access feature ("Contact your Google Cloud representative to access private GA features").
- Benefits listed by the source: enhance customer experience (supervisors have real-time visibility into conversational agents' performance and ongoing conversations and can proactively identify and address issues); improve containment rates (supervisors monitor and intervene, guiding conversations toward a successful resolution); prevent churn (an advanced trigger mechanism automatically flags high-risk conversations so supervisors can intervene before a customer becomes frustrated or a situation escalates); create revenue opportunities (supervisors identify conversations with upsell opportunities and transfer them directly to a sales agent); accelerate AI deployment (launch conversational agent capabilities faster by mitigating risk with human oversight); human-agent collaboration between supervisors and conversational agents.
- AI coach integration: to improve automated conversation monitoring, you can also enable AI coach (https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/ai-coach-overview) for supervisor assist.
- Details: supervisor assist for human agents (https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/sa-human-agent) and for virtual agents (https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/sa-virtual-agent). Bidirectional API: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/bidi-stream-api

## Related

- [pgka.md](./pgka.md)
