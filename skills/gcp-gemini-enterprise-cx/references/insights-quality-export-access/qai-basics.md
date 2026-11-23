---
source: https://docs.cloud.google.com/gemini-enterprise-cx/insights/qai-basics
---

# Quality AI Basics

The source says Quality AI "uses an AI model to automatically analyze customer service conversations" (chat or voice transcripts between contact center agents and users). Not in the official docs: that analysis is automatic only under the analysis-rule conditions in [qai-best-practices.md](./qai-best-practices.md), which also says what to run after `IngestConversations`. Each contact center has its own scorecards of questions; Quality AI answers each question per conversation and computes conversation scores.

## Signature / Usage

### Conversation details

Conversations carry identifiers and metrics: Agent ID, Agent total score, AHT (Average Handling Time), Average agent score, Average agent quality score, Average conversation score, Average quality score, Channel (`voice` or `chat`), Conversation ID, Conversation total score (sum of question scores in one conversation), CSAT (generally 1-5, from conversation metadata), Duration, Primary topic (shown only if topic modeling was used), Quality score, Question, Sentiment (positive, neutral or negative; shown only if sentiment analysis was used), Silence, Start date, Start time (both based on the agent's region) and Total volume.

### Scorecards

A scorecard can hold multiple questions (the example below has 10). Each question has: an optional tag; instructions for interpreting it and each answer choice; tracing (system events and metadata); an answer type (text, numbers, or yes/no); answer choices; and a score for each answer choice. The maximum score for a single question is the highest score among its answer choices. You can create multiple scorecards in a single Google Cloud project; with different questions you see multiple quality scores for the same conversations.

- Predefined questions: questions and answer choices that you can't edit; CX Insights defines the instructions and choices, and each has an ID indicating its version. They identify agent quality, conversation outcome, customer satisfaction and guardrails.
- Custom tags: each project includes default BUSINESS, COMPLIANCE, and CUSTOMER tags. Custom tags are limited to 10 per Google Cloud project; for more than 10, contact your CX Insights point of contact. Tags are independent of questions and scorecards, can be created from the tag management page or the question creation dialog, and can be added to or removed from existing questions when editing a scorecard.

### Conversation scores

- One scorecard: the conversation score is the total received score divided by the maximum possible score, displayed as a percentage. The maximum possible score is the sum of the maximum scores for each question (not in the official docs: so a question answered 0 points still counts toward it). Questions answered N/A are removed from the calculation.
- Multiple scorecards: a conversation can receive one score per scorecard.
- Manual updates: you can manually update any answer after analysis. The question score and conversation score are adjusted, the console marks the change with an icon, and the manually updated answer is added as an example conversation to improve the AI model.
- Source menu: each page in the Quality AI section has a **Source** menu listing your scorecards; scores shown change with the selected scorecard.

Worked examples from the source: a 10-question yes/no scorecard (Yes = 1, No = 0) with all "Yes" gives 100%; 7 "Yes", 2 "No" and 1 "N/A" removes the N/A question, scores 7 out of 9 and is displayed as 78%.

Example conversation file format used for model calibration (snippet borrowed from the best-practices page):

```text
ConversationId,QaScorecardId,QaQuestionId,QaAnswerValue,QaAnswerScore
convo_id,scorecard_test_id,question_id_q3,"NO",score: 1.0
convo_id,scorecard_test_id,question_id_q6,"YES",score: 1.0
```

## Notes

- The source lists these under "Each scorecard consists of the following information:"; the page applies them per question.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/insights/qai-basics (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-cx/insights/qai-best-practices (the source page has no code).
- Customer Experience Insights was formerly named Contact Center AI Insights; the API stays `contactcenterinsights`.

## Related

- [qai-setup-guide.md](./qai-setup-guide.md)
- [qai-best-practices.md](./qai-best-practices.md)
