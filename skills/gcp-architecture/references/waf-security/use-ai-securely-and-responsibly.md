---
source: https://docs.cloud.google.com/architecture/framework/security/use-ai-securely-and-responsibly
---

# Use AI securely and responsibly

This security principle helps secure AI systems, with recommendations aligned with Google's Secure AI Framework (SAIF), a conceptual framework that aims to provide industry-wide standards for building and deploying AI responsibly.

## Signature / Usage

### Principle overview

- To ensure AI systems meet security, privacy, and compliance requirements, adopt a holistic strategy that starts with initial design and extends to deployment and operations.
- Google uses AI to enhance security (identifying threats, automating security tasks, improving detection) while keeping humans in the loop for critical decisions, and takes a collaborative approach (customers, industries, governments) to advance SAIF guidelines.
- Using AI securely needs both foundational security controls and AI-specific controls. AI/ML-specific architectural guidance is in the AI and ML perspective.

### Recommendations to use AI securely

#### Define clear goals and requirements for AI usage

Focus areas: cloud governance, risk, and compliance; AI and ML security. Aligns with the SAIF element about contextualizing AI system risks in the surrounding business processes. Understand specific business goals, risks, and compliance requirements when you design and evolve AI systems.

#### Keep data secure and prevent loss or mishandling

Focus areas: infrastructure security; IAM; data security; application security; AI and ML security. SAIF elements: expand strong security foundations to the AI ecosystem (data collection, storage, access control, protection against data poisoning); contextualize AI system risks (emphasize data security to support business objectives and compliance).

#### Keep AI pipelines secure and robust against tampering

Same five focus areas. SAIF elements: expand strong security foundations to the AI ecosystem ("secure your code and model artifacts"); adapt controls for faster feedback loops ("track your assets and pipeline runs", important for mitigation and incident response).

#### Deploy apps on secure systems using secure tools and artifacts

Same five focus areas. Aligns with expanding strong security foundations to the AI ecosystem and supply chain. Steps:

- Implement a secure environment for ML training and deployment.
- Use validated container images.
- Apply Supply-chain Levels for Software Artifacts (SLSA) guidelines.

#### Protect and monitor inputs

Focus areas: logging, auditing, and monitoring; security operations; AI and ML security. Aligns with extending detection and response to bring AI into an organization's threat universe. "To prevent issues, it's critical to manage prompts for generative AI systems, monitor inputs, and control user access."

### Recommendations for AI governance

All are relevant to the cloud governance, risk, and compliance focus area. Google's AI governance approach is guided by fairness, transparency, accountability, privacy, and security.

- Use fairness indicators: Gemini Enterprise Agent Platform can detect bias during data collection or post-training evaluation and provides model evaluation metrics such as data bias and model bias. These metrics relate to fairness across categories like race, gender, and class; "interpreting statistical deviations isn't a straightforward exercise, because differences across categories might not be a result of bias or a signal of harm."
- Use explainable AI: use explainability techniques such as feature attributions to understand how models make decisions and identify potential hidden biases. Examples: feature-based explanations in BigQuery ML and tabular explanations in Agent Platform.
- Track data lineage: track the origin and transformation of data used in AI systems to identify potential sources of bias or error. Data lineage is a Knowledge Catalog feature that tracks where data comes from, where it's passed to, and what transformations are applied.
- Establish accountability: establish clear responsibility for development, deployment, and outcomes. Use Cloud Logging to log key events and decisions (an audit trail) and Error Reporting to systematically analyze errors made by AI systems, which can reveal patterns pointing to biases or areas needing refinement.
- Implement differential privacy: during model training, add noise to the data to make it difficult to identify individual data points while still enabling effective learning. With SQL in BigQuery, you can transform query results with differentially private aggregations.

## Options / Props

| Recommendation | Focus areas | Products / mechanisms named |
| --- | --- | --- |
| Define clear goals and requirements for AI usage | cloud governance, risk, and compliance; AI and ML security | SAIF |
| Keep data secure and prevent loss or mishandling | infrastructure security; IAM; data security; application security; AI and ML security | SAIF |
| Keep AI pipelines secure and robust against tampering | same as above | SAIF |
| Deploy apps on secure systems using secure tools and artifacts | same as above | validated container images, SLSA |
| Protect and monitor inputs | logging, auditing, and monitoring; security operations; AI and ML security | prompt management, input monitoring |
| Use fairness indicators | cloud governance, risk, and compliance | Agent Platform (data bias, model bias metrics) |
| Use explainable AI | cloud governance, risk, and compliance | BigQuery ML, Agent Platform tabular explanations |
| Track data lineage | cloud governance, risk, and compliance | Knowledge Catalog data lineage |
| Establish accountability | cloud governance, risk, and compliance | Cloud Logging, Error Reporting |
| Implement differential privacy | cloud governance, risk, and compliance | BigQuery differentially private aggregations |

## Notes

- Agent Platform setup belongs to `gcp-agent-platform`; data lineage to `gcp-knowledge-catalog`; BigQuery ML and differential privacy to `gcp-bigquery`; Model Armor to `gcp-security-compliance`.
- The table in Options / Props summarizes the source's prose; the source has no such table.
- Source: https://docs.cloud.google.com/architecture/framework/security/use-ai-securely-and-responsibly (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [security.md](./security.md)
- [use-ai-for-security.md](./use-ai-for-security.md)
- [meet-regulatory-compliance-and-privacy-needs.md](./meet-regulatory-compliance-and-privacy-needs.md)
