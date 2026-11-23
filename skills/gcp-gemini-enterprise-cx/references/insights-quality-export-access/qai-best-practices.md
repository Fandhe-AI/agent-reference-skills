---
source: https://docs.cloud.google.com/gemini-enterprise-cx/insights/qai-best-practices
---

# Quality AI Best Practices

Google's recommendations for scorecards, questions, instructions, answer types, trace data and example conversations so that Quality AI gives accurate evaluations.

## Signature / Usage

### Conversation data

- Conversation data are transcripts of voice or chat conversations with personally identifiable information redacted. Upload at least 2,000 conversations for each business unit or call center.
- Audio recordings of voice conversations: two channels; 16,000 Hz sampling rate (or 8,000-48,000 Hz); lossless encoding FLAC or LINEAR16; for WAV files lossless encoding LINEAR16 or MULAW.
- Audio metadata should include channel labels (agent and customer), Agent ID, name, location, team and CSAT, and the audio language as a BCP-47 language tag such as en-US.
- The source says "Each conversation is automatically evaluated against a scorecard." Not in the official docs: the analysis rules page limits that to a conversation that was uploaded with the console, `UploadConversation` or the Dialogflow runtime `AnalyzeContent` API, matches an active analysis rule that applies Quality AI (one of the rule's analysis types), and is selected by that rule's percentage. It excludes `IngestConversations` (bulk upload) and `DetectIntent`, but the ingest page says "With analysis rules only" for `IngestConversations`, so check for an analysis first and run `BulkAnalyzeConversations` or `CreateAnalysis` only on conversations without one (ingest-conversations-api.md, bulk-analyze-api.md and create-analyze-conversation-api.md in insights-ingest-analysis).

### Questions, instructions, tags, tracing

- Write questions with clarity, specificity, details and examples. Useful templates: "Did the agent...?", "Did the customer...?", or question words such as *what* / *why* (evaluate the whole conversation).
- Use multiple answers where a question might not apply (N/A) or could be read as yes or no in different circumstances.
- Quality AI evaluates transcripts and cannot perform acoustic analysis; exclude questions that require it (for example tone of voice).
- Tags (business, customer, or compliance) group questions; Quality AI also calculates a score per tag.
- Instructions: a brief description of the question's purpose followed by the precise criteria for each answer choice.
- Enable tracing to capture system events and metadata (tool calls and Dialogflow intents); it improves accuracy for tool-dependent questions.

### Answer types

- Yes/No: recorded in example conversations as `true` / `false`.
- Numbers: recorded as the number, for example `40.5`.
- Text: recorded in quotation marks, for example `"CONCLUDED"`.
- Scores: a useful range is 0-10; the source says "An answer choice with a score of 0 has no effect on the conversation score calculation." Not in the official docs: by the scoring rule on qai-basics.md ("The maximum possible score is the sum of the maximum scores for each question."), a 0-point answer adds 0 to the received score but its question still counts toward the maximum (two 10-point questions answered 10 and 0 give 50%); only an N/A answer removes the question from the calculation (see Notes). 10 has the most impact, 5 raises the conversation score half as much as 10. Enable **N/A** when a question doesn't apply; the question is then removed from the score calculation (not in the official docs: for a conversation whose answer is N/A, not because the option is enabled; see [qai-basics.md](./qai-basics.md): "Questions answered N/A are removed from the calculation.").

### Example conversations

Calibrating requires example conversations with answers for each question. Without them Quality AI uses a foundational model that doesn't know the expected answers. The source recommends at least 100 example conversations per question and 40 example conversations per answer choice; with fewer than 100 for a single question, the model won't learn to score that question accurately (examples are stored until enough exist).

CSV format: the first line must be the header and the file must contain `ConversationId`, `QaScorecardId`, `QaQuestionId`, and `QaAnswerLabel` or individual fields such as `QaAnswerScore` and `QaAnswerValue`. `true` is displayed as a Yes/No answer type; `"Yes"` is displayed as a text answer type.

The individual header `QaAnswerValue` does not assign a score:

Adapted (not in the official docs): distinct question IDs, so no row overwrites another; each ID must be a question of the matching answer type.

```text
ConversationId,QaScorecardId,QaQuestionId,QaAnswerValue
convo_id,scorecard_test_id,question_id_q3,"NO"
convo_id,scorecard_test_id,question_id_q6,"YES"
convo_id,scorecard_test_id,question_id_q7,true
convo_id,scorecard_test_id,question_id_q8,false
convo_id,scorecard_test_id,question_id_q9,40.5
```

Includes both `QaAnswerValue` and `QaAnswerScore` headers:

```text
ConversationId,QaScorecardId,QaQuestionId,QaAnswerValue,QaAnswerScore
convo_id,scorecard_test_id,question_id_q3,"NO",score: 1.0
convo_id,scorecard_test_id,question_id_q6,"YES",score: 1.0
```

The `QaAnswerLabel` header encompasses both a score and an answer but does not separate them with a comma:

Adapted (not in the official docs): distinct question IDs, so no row overwrites another, and the numeric answer uses `question_id_q9`, the numeric question of the first example; each ID must be a question of the matching answer type. The field with inner quotes is written as `"score: 1.0 ""NO"""` (RFC 4180, see Notes).

```text
ConversationId,QaScorecardId,QaQuestionId,QaAnswerLabel
convo_id,scorecard_test_id,question_id_q3,"score: 1.0 ""NO"""
convo_id,scorecard_test_id,question_id_q9,score: 0.5 40.5
convo_id,scorecard_test_id,question_id_q7,na_value:true
convo_id,scorecard_test_id,question_id_q8,true
```

### Consistency of annotations

Ask multiple annotators to evaluate the same conversation independently and compute agreement with Cohen's kappa coefficient (two annotators; see Notes); you want a coefficient of no less than 0.2. If consistency is low: refine the question and instructions, let annotators resolve discrepancies, monitor consistency continuously, or train annotators who frequently differ.

## Options / Props

### Example 1 answer choices (text answer type)

| Answer choice | Score |
|---|---|
| Concluded | 1 |
| Transferred | 1 |
| Redirected | 1 |
| Escalated | 0 |

### Example 3 answer choices (yes/no answer type)

| Answer choice | Score |
|---|---|
| "Yes" | 1 |
| "No" | 0 |

### Share of example conversations per answer choice

| Question | Possible answers | Share of conversations |
|---|---|---|
| Did the agent exhibit empathy towards the customer? | "Yes" | 75% |
|   | "No" | 25% |

### Example conversations as a table

| Conversation ID | Scorecard ID | Question ID | Answer |
|---|---|---|---|
| 44748735396 | 5727080762913918243 | 4097398336657302301 | `"YES"` |
| 44748735396 | 5727080762913918243 | 3576133206121890384 | `"NO"` |
| 3495523396 | 5727080762913918243 | 4097398336657302301 | `"YES"` |
| 3495523396 | 5727080762913918243 | 3576133206121890384 | `"NO"` |

## Notes

- Not in the official docs: Cohen's kappa measures agreement between two raters; with three or more annotators, compute it for each pair of annotators, or use a multi-rater measure such as Fleiss' kappa. The source applies Cohen's kappa to "multiple annotators" and gives the threshold ("no less than 0.2") for Cohen's kappa only.
- Adapted from the official docs: the source's `QaAnswerLabel` row `score: 1.0 "NO"` has double quotes in an unquoted field; RFC 4180 section 2 (https://www.rfc-editor.org/rfc/rfc4180#section-2) says in item 6 "Fields containing line breaks (CRLF), double quotes, and commas should be enclosed in double-quotes." and in item 7 "If double-quotes are used to enclose fields, then a double-quote appearing inside a field must be escaped by preceding it with another double quote.", so the page writes `"score: 1.0 ""NO"""`, which a CSV reader decodes as `score: 1.0 "NO"`.
- Adapted from the official docs: the CSV examples use one question ID per row; the source reuses `question_id_q6` (and, in the `QaAnswerLabel` example, `question_id_q3`) for several rows, which would update the same label. The source's `QaAnswerLabel` example also gives `question_id_q6` the numeric answer `score: 0.5 40.5` while the other examples give it the text answer `"YES"`; the page uses `question_id_q9` for that row.
- Source inconsistency: the best-practices page says that a score of 0 "has no effect on the conversation score calculation", but the scoring rule on [qai-basics.md](./qai-basics.md) (https://docs.cloud.google.com/gemini-enterprise-cx/insights/qai-basics) divides the total received score by the maximum possible score, so a 0-point answer adds no points while its question still counts toward the maximum (two 10-point questions answered 10 and 0 give 50%; the source's own example scores 7 "Yes" and 2 "No" as 7 out of 9). Only an N/A answer removes the question from the calculation.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/insights/qai-best-practices (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- The 40.5 answer in the first CSV and the 75% / 25% split are examples; the source says this specific split isn't required.
- Example conversations are uploaded as the `FeedbackLabel` resource: https://docs.cloud.google.com/gemini-enterprise-cx/insights/reference/rest/v1/projects.locations.conversations.feedbackLabels
- The source also gives Example 2 (a 0-5 numeric communication-effectiveness question, answer choices 0-5 scored 0-5) and long instruction texts, not reproduced here.

## Related

- [qai-basics.md](./qai-basics.md)
- [qai-setup-guide.md](./qai-setup-guide.md)
