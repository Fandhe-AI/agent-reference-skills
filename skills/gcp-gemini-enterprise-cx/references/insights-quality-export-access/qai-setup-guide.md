---
source: https://docs.cloud.google.com/gemini-enterprise-cx/insights/qai-setup-guide
---

# Get Started with Quality AI

Steps to set up Quality AI: confirm prerequisites, make a scorecard, set a default scorecard, and calibrate the AI model with example conversations uploaded as a CSV file from Cloud Storage.

## Signature / Usage

### Prerequisites

1. Enable Customer Experience Insights for your project and verify that you have access to the Customer Experience Insights API.
2. Enable Dialogflow runtime integration.

Open Google Cloud CCAI (`https://ccai.cloud.google.com/projects`), select the project where Customer Experience Insights is enabled, then click **Insights** > **Quality AI**.

### Make a scorecard

You can create different scorecards for different business units. In **Scorecards** > **+ Add scorecard**, name and describe the scorecard, then for each question (**+ Add question**):

- Enter the question and an optional tag (business, customer, or compliance).
- Add instructions that define the interpretation of each answer choice (for example Yes / No / NA).
- Enable **Tracing**.
- Select an answer type, enter answer choices and their scores, and optionally check the box to include `N/A` (if selected, the question is not included in the total score calculation; not in the official docs: that is, for a conversation whose answer to the question is N/A, not merely because the N/A option is enabled, as the scoring rule in [qai-basics.md](./qai-basics.md) says: "Questions answered N/A are removed from the calculation."). Use **+ Add answer choice** for more choices.
- Click **Save**, repeat for each question, then click **Next**.

### Default scorecard

By default, Quality AI displays the scorecard you most recently made or accessed. As an administrator you can set a default scorecard for new users via **Scorecards** > **Change**, or via settings > **Scorecards**: select a **Default scorecard** and click **Save**.

### Calibrate the AI model

Calibrate with example conversations (conversations, associated questions and expected answers), uploaded as a CSV file.

1. Prepare: in **Conversations**, add filters, click **Create example conversations template**, choose the **Scorecard**, and enter a **Cloud Storage Destination** file location. The template fills in the conversation, scorecard and question IDs; you add the answers.
2. Upload the CSV to your Cloud Storage bucket, then in **Scorecards** > your scorecard > **Next** click **+ Add example conversations**, enter the bucket path, and click **Add**.
3. Click **Begin calibration**; it can take from four to eight hours (longer for scorecards with more questions or example conversations).
4. After calibration, click **Launch new version**.

Example CSV rows (snippet borrowed from the best-practices page). Not in the official docs: the rows only illustrate the value formats of each answer type; in a real file each `ConversationId` / `QaScorecardId` / `QaQuestionId` combination appears once, with the answer type that question uses, because uploading the same IDs again updates the existing label (see Edit example conversations and recalibrate below).

```text
ConversationId,QaScorecardId,QaQuestionId,QaAnswerValue
convo_id,scorecard_test_id,question_id_q3,"NO"
convo_id,scorecard_test_id,question_id_q6,"YES"
convo_id,scorecard_test_id,question_id_q6,true
convo_id,scorecard_test_id,question_id_q6,false
convo_id,scorecard_test_id,question_id_q6,40.5
```

### Edit example conversations and recalibrate

- Edit example conversations with the `FeedbackLabel` resource (create, update, delete); bulk upload with the `bulkUploadFeedbackLabels` method. Uploading a CSV with the same IDs and an updated answer label also updates them.
- Editing an existing scorecard (add or change a question) requires recalibration: **Save** > **Next** > **Begin calibration**, wait at least four to eight hours, then **Launch new version**.

## Notes

- Not in the official docs: the source's example CSV rows put answers of several types on the same conversation, scorecard and question combination (`convo_id`, `scorecard_test_id`, `question_id_q6`), so they cannot be used as a calibration file as is; use a separate question ID for each answer type, and put different answers to the same question under different conversation IDs.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/insights/qai-setup-guide (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-cx/insights/qai-best-practices (the source page has no code).
- The source describes Console steps only; REST references: https://docs.cloud.google.com/gemini-enterprise-cx/insights/reference/rest/v1/projects.locations.conversations.feedbackLabels and https://docs.cloud.google.com/gemini-enterprise-cx/insights/reference/rest/v1/projects.locations/bulkUploadFeedbackLabels

## Related

- [qai-basics.md](./qai-basics.md)
- [qai-best-practices.md](./qai-best-practices.md)
