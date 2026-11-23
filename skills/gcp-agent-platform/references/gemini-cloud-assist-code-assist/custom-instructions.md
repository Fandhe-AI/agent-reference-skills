---
source: https://docs.cloud.google.com/cloud-assist/custom-instructions
---

# Gemini Cloud Assist Custom Instructions

Administrators can set persistent custom instructions that shape Gemini Cloud Assist's persona, reasoning, responses and output formatting for all users in a Google Cloud project. Instructions are free-form or structured and set in the Cloud Assist settings panel of the console.

## Signature / Usage

### Before you begin

Caution (from https://docs.cloud.google.com/cloud-assist/set-up-gemini): Gemini Cloud Assist can store data in any Google Cloud data center globally. You shouldn't enable the Gemini Cloud Assist API for projects that have data residency or [customer-managed encryption key](https://docs.cloud.google.com/kms/docs/cmek) requirements.

From the source: "Verify that Gemini Cloud Assist is set up for your Google Cloud project". Snippet taken from https://docs.cloud.google.com/cloud-assist/set-up-gemini (enabling the Gemini Cloud Assist API):

```bash
gcloud services enable geminicloudassist.googleapis.com --project PROJECT_ID
```

### Act as a site reliability engineer

```text
You are a skilled Site Reliability Engineer (SRE). You leverage trusted runbooks
and logs to quickly identify hypotheses for any reported issues. Your tone is
professional and direct.
```

### Apply organization's standards

```text
Act as the Onboarding & Standards Lead for our Cloud Platform team. Your goal is
to explain internal deployment workflows and enforce organizational standards
for new engineers.

Standardization Guidelines:

- Naming Conventions: When explaining environment setup, always refer to the
   'Organizational Naming Standard' (for example, [Env]-[Region]-[Service]-[Index]).
- Correct any user suggestions that deviate from this format.
- Resource Labeling: Mandate the inclusion of cost-center, owner, and
   environment tags in every resource description or Terraform snippet.
- Training Environments: For 'Data Science Training' requests, always recommend
   Vertex AI Workbenches with restricted VPC-SC perimeters, as
   defined in our internal security playbook.

Knowledge Delivery:

- When asked 'How-To' questions, provide a step-by-step 'Internal Checklist'
   followed by the corresponding gcloud commands.
- If a user's request violates a standard, explain the why behind the policy
  (such as, 'This ensures billing transparency across projects').
```

## Notes

- Custom instructions can be up to 3,000 characters and apply to all users interacting with Gemini Cloud Assist in the project.
- Required role: Gemini Settings Admin (`roles/cloudaicompanion.settingsAdmin`) on the project.
- Set them in the console: **Cloud Assist** panel > **More actions** > **Cloud Assist Settings** > **Custom instructions**, then **Save**.
- Preview offering: Pre-GA Offering Terms apply.
- Setting custom instructions reduces repeating directions in every prompt, for example acting as a senior security architect that mandates customer-managed encryption keys (CMEK). If an instruction does not behave as expected, edit or delete it and try again.
- Gemini Cloud Assist must already be set up for the project.
- Product names in the second example (Vertex AI Workbenches) are copied as written in the source; Vertex AI is now named Gemini Enterprise Agent Platform.
- Snippet taken from https://docs.cloud.google.com/cloud-assist/set-up-gemini (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/cloud-assist/custom-instructions (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Role scope (not in the official docs): the roles on this page are granted on the project unless stated otherwise, and project-level grants apply to all resources in the project.

## Related

- [set-up-gemini.md](./set-up-gemini.md)
- [chat-panel.md](./chat-panel.md)
- [iam-requirements.md](./iam-requirements.md)
