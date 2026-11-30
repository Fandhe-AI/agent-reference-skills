---
source: https://docs.cloud.google.com/architecture/framework/security/use-ai-for-security
---

# Use AI for security

This security principle uses AI to improve the security of cloud workloads. AI can help reduce the number of threats, reduce manual effort for security professionals, and help compensate for the scarcity of cyber-security experts.

## Signature / Usage

### Principle overview

Use AI capabilities to improve existing security systems and processes, through Gemini in Security and the intrinsic AI capabilities built into Google Cloud services. AI can assist at every stage of the security lifecycle, for example:

- Analyze and explain potentially malicious code without reverse engineering.
- Reduce repetitive work for cyber-security practitioners.
- Use natural language to generate queries and interact with security event data.
- Surface contextual information.
- Offer recommendations for quick responses.
- Aid in the remediation of events.
- Summarize high-priority alerts for misconfigurations and vulnerabilities, highlight potential impacts, and recommend mitigations.

### Levels of security autonomy

Google defines four levels of autonomy when using AI for security (see the table below). Recommendations in this principle indicate how they align with Google's Secure AI Framework (SAIF) and which levels they are relevant to.

### Enhance threat detection and response with AI

Focus areas: security operations (SecOps); logging, auditing, and monitoring. AI can analyze large volumes of security data, offer insights into threat actor behavior, and automate analysis of potentially malicious code.

- SAIF elements: extend detection and response to bring AI into your organization's threat universe; automate defenses to keep pace with existing and new threats.
- Levels: assisted (AI helps with threat analysis and detection); semi-autonomous (AI takes on more responsibility).
- Google Threat Intelligence uses AI to analyze threat actor behavior and malicious code.

### Simplify security for experts and non-experts

Focus areas: SecOps; cloud governance, risk, and compliance. AI-powered tools can summarize alerts and recommend mitigations, making security more accessible.

- SAIF elements: automate defenses; harmonize platform-level controls to ensure consistent security across the organization.
- Levels: assisted (improve accessibility of security information); semi-autonomous (make security practices more effective for all users).
- Gemini in Security Command Center can summarize alerts for misconfigurations and vulnerabilities.

### Automate time-consuming security tasks with AI

Focus areas: infrastructure security; SecOps; application security. AI can automate tasks such as analyzing malware, generating security rules, and identifying misconfigurations, reducing workload and accelerating response.

- SAIF element: automate defenses to keep pace with existing and new threats.
- Levels: assisted (AI helps automate tasks); semi-autonomous (AI takes primary responsibility and requests human assistance only when needed).
- Gemini in Google Security Operations can help automate high-toil tasks by assisting analysts, retrieving relevant context, and making recommendations for next steps.

### Incorporate AI into risk management and governance processes

Focus area: cloud governance, risk, and compliance. Use AI to build a model inventory and risk profiles, and to implement policies for data privacy, cyber risk, and third-party risk.

- SAIF element: contextualize AI system risks in surrounding business processes.
- Level: semi-autonomous, where AI can orchestrate security agents that run processes to achieve custom security goals.

### Implement secure development practices for AI systems

Focus areas: application security; AI and ML security. Use AI for secure coding, cleaning training data, and validating tools and artifacts.

- SAIF element: expand strong security foundations to the AI ecosystem.
- Relevant to all levels of autonomy, because a secure AI system must be in place before AI can be used effectively for security; most relevant to the assisted level.
- To implement: follow SLSA guidelines for AI artifacts and use validated container images.

## Options / Props

### Levels of security autonomy

| Level | Description |
| --- | --- |
| Manual | Humans run all of the security tasks (prevent, detect, prioritize, and respond) across the entire security lifecycle. |
| Assisted | AI tools, like Gemini, boost human productivity by summarizing information, generating insights, and making recommendations. |
| Semi-autonomous | AI takes primary responsibility for many security tasks and delegates to humans only when required. |
| Autonomous | AI acts as a trusted assistant that drives the security lifecycle based on your organization's goals and preferences, with minimal human intervention. |

### Recommendations

| Recommendation | Focus areas | Levels of autonomy | Products named |
| --- | --- | --- | --- |
| Enhance threat detection and response with AI | SecOps; logging, auditing, and monitoring | assisted; semi-autonomous | Google Threat Intelligence |
| Simplify security for experts and non-experts | SecOps; cloud governance, risk, and compliance | assisted; semi-autonomous | Gemini in Security Command Center |
| Automate time-consuming security tasks with AI | infrastructure security; SecOps; application security | assisted; semi-autonomous | Gemini in Google Security Operations |
| Incorporate AI into risk management and governance processes | cloud governance, risk, and compliance | semi-autonomous | AI-orchestrated security agents |
| Implement secure development practices for AI systems | application security; AI and ML security | all (most relevant: assisted) | SLSA, validated container images |

## Notes

- The source links a whitepaper, Google Cloud's Product Vision for AI-Powered Security (https://services.google.com/fh/files/misc/google-cloud-product-vision-ai-powered-security.pdf), for the overall vision for using Gemini across products.
- Security Command Center setup belongs to `gcp-security-compliance`.
- The tables in Options / Props summarize the source's lists and prose; the source has no such tables.
- Source: https://docs.cloud.google.com/architecture/framework/security/use-ai-for-security (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [security.md](./security.md)
- [use-ai-securely-and-responsibly.md](./use-ai-securely-and-responsibly.md)
- [implement-preemptive-cyber-defense.md](./implement-preemptive-cyber-defense.md)
