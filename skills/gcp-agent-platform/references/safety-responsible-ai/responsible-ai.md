---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai
---

# Responsible AI for Generative AI on Agent Platform

Limitations of generative AI models, recommended practices and mitigations for rendered model output (Markdown / HTML) when using the Gemini Enterprise Agent Platform (formerly Vertex AI) generative AI APIs. Customers remain responsible for adherence to the Acceptable Use Policy (AUP), the Generative AI Prohibited Use Policy and Service Specific Terms.

## Signature / Usage

The page has no code. When a safety filter blocks a prompt (see "Configure safety filters if required" below), the response carries `promptFeedback.blockReason`:

Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/configure-safety-filters

```json
{
  "promptFeedback": {
    "blockReason": "PROHIBITED_CONTENT"
  },
  "usageMetadata": {
    "promptTokenCount": 7,
    "totalTokenCount": 7
  }
}
```

## Options / Props

### Model limitations

| Limitation | Description |
|---|---|
| Edge cases | Unusual, rare, or exceptional situations not well represented in the training data; can cause overconfidence, misinterpretation of context, or inappropriate outputs. |
| Model hallucinations, grounding, and factuality | Models need context grounded in real-world information; see the Grounding overview. |
| Data quality and tuning | Quality, accuracy and bias of the prompt or input data significantly affect responses. |
| Bias amplification | Models can amplify existing biases in training data. |
| Language quality | Most benchmarks (including all fairness evaluations) are in English; quality can be worse for non-English languages or less represented English varieties. |
| Fairness benchmarks and subgroups | Fairness analyses focus on gender, race, ethnicity and religion axes, on English data and outputs only; not an exhaustive account of risks. |
| Limited domain expertise | Superficial or incorrect information on highly specialized topics; tune on domain-specific data and keep meaningful human supervision where individual rights may be materially impacted. |
| Length and structure of inputs and outputs | Models have a maximum input and output token limit; if exceeded, the safety classifiers are not applied, which could lead to poor model performance. |

### Recommended steps

| Step | Action |
|---|---|
| 1 | Assess your application's security risks. |
| 2 | Perform safety testing appropriate to your use case. |
| 3 | Configure safety filters if required. |
| 4 | Solicit user feedback and monitor content. |

### Mitigate risks from rendered model output (Markdown and HTML)

| Measure | Description |
|---|---|
| Sanitize output | Use a strict HTML sanitizer (such as DOMPurify) to strip malicious artifacts before rendering. |
| Enforce CSP | Use Content Security Policy headers to block external image loading (`img-src`) and untrusted script execution (`script-src`). |
| Control image loading | Disable automatic rendering of external images or require user consent. |
| Harden links | Automatically append `rel="noopener noreferrer"` to generated links. |

## Notes

- Automatically rendering model output in a browser or UI can expose you to indirect prompt injection and data exfiltration.
- Report suspected abuse or inappropriate / inaccurate generated output through the "Report suspected abuse on Google Cloud" form: https://support.google.com/code/contact/cloud_platform_report
- Abuse monitoring processes are described in the abuse monitoring page; models or features designated "Advanced AI" have more rigorous requirements.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [configure-safety-filters.md](./configure-safety-filters.md)
- [abuse-monitoring.md](./abuse-monitoring.md)
- [safety-overview.md](./safety-overview.md)
