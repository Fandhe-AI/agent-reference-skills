---
source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/feedback
---

# Agent Assist feedback

Pre-GA (subject to the "Pre-GA Offerings Terms"). Send feedback to Agent Assist about the quality of a specific suggested answer; the information is used to improve the quality of your suggested answers in the future. Every Agent Assist response has an `Answers` field (for example `faqAnswers`, `articleAnswers`, `smartReplyAnswers`); find the resource name of the answer record (format `projects/project-id/answerRecords/answer-record-id`) and use it to call `UpdateAnswerRecord` to send `AnswerFeedback` about the answer.

## Signature / Usage

### Smart reply: suggestion displayed

Smart reply sends two feedback events: **displayed** (a suggestion, identified by `answer-record-id` returned in the Smart Reply suggestions, was displayed in the agent UI) and **clicked** (the suggestion was clicked by the agent).

Adapted (not in the official docs): added the missing `\` line continuations and removed the blank lines between them (the source command is split across lines with blank lines in between, which the shell runs as separate commands).

```bash
curl -X PATCH \
     -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
     -H "x-goog-user-project: quota-project-id" \
     -H "Content-Type: application/json" -d \
'{
  "name": "projects/project-id/answerRecords/answer-record-id",
  "answerFeedback": {
    "displayed": true
  }
}' https://dialogflow.googleapis.com/v2/projects/project-id/answerRecords/answer-record-id?updateMask=answer_feedback
```

### Article suggestion and FAQ assist: explicit feedback

Direct feedback from an agent in response to the agent being asked about suggestion correctness:

```bash
curl -X PATCH \
     -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
     -H "x-goog-user-project: quota-project-id" \
     -H "Content-Type: application/json" -d \
'{
  "name": "projects/project-id/answerRecords/answer-record-id",
  "answerFeedback": {
    "correctnessLevel": "FULLY_CORRECT",
    "agentAssistantDetailFeedback": {},
    "clicked": true
  }
}' https://dialogflow.googleapis.com/v2/projects/project-id/answerRecords/answer-record-id?updateMask=answer_feedback
```

### Click-only indirect feedback (also the Smart reply "clicked" request)

The source's click-only indirect feedback sample under Article suggestion and FAQ assist; its Smart reply "clicked" sample sends the same request body to the same URL but is written without line continuations.

```bash
curl -X PATCH \
     -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
     -H "x-goog-user-project: quota-project-id" \
     -H "Content-Type: application/json" -d \
'{
  "name": "projects/project-id/answerRecords/answer-record-id",
  "answerFeedback": {
    "clicked": true
  }
}' https://dialogflow.googleapis.com/v2/projects/project-id/answerRecords/answer-record-id?updateMask=answer_feedback
```

### Summarization

Summarization uses feedback to calculate the duration spent on reviewing or editing a summary and edit rate.

```bash
curl -X PATCH \
     -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
     -H "x-goog-user-project: quota-project-id" \
     -H "Content-Type: application/json" -d \
'{
  "name": "projects/project-id/answerRecords/answer-record-id",
  "answerFeedback": {
    "agentAssistantDetailFeedback": {
      "summarizationFeedback": {
        "startTimestamp": "2022-10-15T02:10:11.414Z",
        "submitTimestamp": "2022-10-15T02:12:41.000012345Z",
        "summaryText": "submitted summary"
      }
    }
  }
}' \
https://dialogflow.googleapis.com/v2beta1/projects/project-id/answerRecords/answer-record-id?updateMask=answer_feedback.agent_assistant_detail_feedback.summarization_feedback
```

Summarization feedback also supports updating summaries within each section. Only one field should be updated at a time, either `summarizationFeedback.summaryText` or `summarizationFeedback.textSections`.

```bash
curl -X PATCH \
     -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
     -H "x-goog-user-project: quota-project-id" \
     -H "Content-Type: application/json" -d \
'{
  "name": "projects/project-id/answerRecords/answer-record-id",
  "answerFeedback": {
    "agentAssistantDetailFeedback": {
      "summarizationFeedback": {
        "startTimestamp": "2022-10-15T02:10:11.414Z",
        "submitTimestamp": "2022-10-15T02:12:41.000012345Z",
        "textSections": {
          "section a": "section a summary",
          "section b": "section b summary"
        }
      }
    }
  }
}' \
https://dialogflow.googleapis.com/v2beta1/projects/project-id/answerRecords/answer-record-id?updateMask=answer_feedback.agent_assistant_detail_feedback.summarization_feedback
```

## Notes

- Corrected from the official docs: the Smart reply "displayed" sample is written as separate lines with blank lines between them and no `\` continuations, for example `curl -X PATCH` followed by a blank line and then `-H "Authorization: Bearer $(gcloud auth application-default print-access-token)"`. The Smart reply "clicked" sample has the same layout; it is not repeated here.
- Feedback types: implicit feedback is whether or not an agent clicked on a suggested answer (boolean `clicked`); explicit feedback is the level of correctness of the answer (`correctnessLevel`) or other detailed information provided by the agent, optionally in the `agentAssistDetailFeedback` field as an `AgentAssistantFeedback` object.
- Source inconsistency: the source's prose names the field `agentAssistDetailFeedback`; its examples, and the `AnswerFeedback` schema in the local Dialogflow `v2` / `v2beta1` Discovery documents, use `agentAssistantDetailFeedback`.
- `correctnessLevel` can be one of `FULLY_CORRECT`, `PARTIALLY_CORRECT`, `NOT_CORRECT`, `CORRECTNESS_LEVEL_UNSPECIFIED`.
- Generative knowledge assist can either answer agent questions or proactively suggest question and answer pairs; the two features require different JSON requests for feedback (the source gives no request example). Use `UpdateAnswerRecord` (`v2beta1`) to send `AnswerFeedback` with these feedback events: `displayed` (whether the suggestion is displayed to the human agent), `clicked` (whether the suggestion is clicked by the human agent), `correctness_level` (whether the suggestion is correct or not; a typical use case is thumbs up and thumbs down buttons), `answer_copied` (whether the answer is copied by the human agent), `clicked_uris` (the URIs clicked by the human agent).
- In the local `v2beta1` Discovery document, `answerCopied` and `clickedUris` are fields of `AgentAssistantFeedback.knowledgeAssistFeedback` and `AgentAssistantFeedback.knowledgeSearchFeedback`, not of `AnswerFeedback` itself.
- The `x-goog-user-project` header takes your quota project. Feedback API versions differ: Smart reply, Article suggestion and FAQ assist use `v2`; Summarization uses `v2beta1`.
- Deprecated: "| Feature | No new conversation profiles date | Deprecated date | Shutdown date |", "| Article suggestion | August 21, 2025 | April 1, 2026 | April 1, 2026 |" and "| FAQ assist | August 21, 2025 | April 1, 2026 | April 1, 2026 |" Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/deprecations (retrieved 2026-11-28)
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/feedback (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [pub-sub.md](./pub-sub.md)
- [custom-events.md](./custom-events.md)
