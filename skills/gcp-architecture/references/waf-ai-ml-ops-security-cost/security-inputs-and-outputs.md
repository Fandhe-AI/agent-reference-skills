---
source: https://docs.cloud.google.com/architecture/framework/perspectives/ai-ml/security
---

# AI and ML perspective: Security (inputs and outputs)

Third part of the AI and ML perspective security page: verify and protect inputs, and monitor, evaluate, and prepare to respond to outputs, including an AI-aware incident response plan. "Treat all of the inputs to your AI systems as untrusted, regardless of whether the inputs are from end users or other automated systems." You must detect and sanitize potential attack vectors early.

## Signature / Usage

### Verify and protect inputs

#### Implement practices that help secure generative AI systems

"Treat prompts as a critical application component that has the same importance to security as code does." Implement a defense-in-depth strategy that combines proactive design, automated screening, and disciplined lifecycle management: you must design prompts for security, screen them before use, and manage them throughout their lifecycle.

Secure prompt design and engineering:

- **Structure prompts for clarity**: design and test all prompts with Agent Studio on Gemini Enterprise Agent Platform prompt management capabilities. Prompts need a clear, unambiguous structure: define a role, include few-shot examples, and give specific, bounded instructions. This reduces the risk of the model misinterpreting user input in a way that creates a security loophole.
- **Test the inputs for robustness and grounding**: proactively test against unexpected, malformed, and malicious inputs to prevent crashes or insecure outputs; use red team testing to simulate real-world attacks; automate robustness tests as a standard step in Agent Platform Pipelines. Techniques: fuzz testing; testing directly against PII, sensitive inputs, and SQL injections; scanning multimodal inputs that can contain malware or violate prompt policies.
- **Implement a layered defense**: use multiple defenses, "never rely on a single defensive measure". Example: for a retrieval-augmented generation (RAG) application, use a separate LLM to classify incoming user intent and check for malicious patterns, then pass the request to the more powerful primary LLM that generates the final response.
- **Sanitize and validate inputs**: before incorporating external or user-provided input into a prompt, filter and validate all input in application code; important to help prevent indirect prompt injection.

Automated prompt and response screening:

- **Use comprehensive security services**: implement a dedicated, model-agnostic security service like Model Armor as a mandatory protection layer for your LLMs. Model Armor inspects prompts and responses for prompt injection, jailbreak attempts, and harmful content. Use the Sensitive Data Protection integration with Model Armor so models don't leak sensitive training data or intellectual property in responses.
- **Monitor and log interactions**: keep detailed logs of all prompts and responses for model endpoints; use Logging to audit interactions, identify patterns of misuse, and detect emerging attack vectors.

Prompt lifecycle management:

- **Implement versioning for prompts**: treat production prompts like application code; use a version control system like Git for a complete history, collaboration standards, and rollback to previous versions.
- **Centralize prompt management**: a central repository to store, manage, and deploy all versioned prompts; enforces consistency across environments and enables runtime updates without a full application redeployment.
- **Conduct regular audits and red team testing**: test defenses continuously against known vulnerabilities such as the OWASP Top 10 for LLM Applications; "As an AI engineer, you must be proactive and red-team test your own application to discover and remediate weaknesses before an attacker can exploit them".

#### Prevent malicious queries to your AI systems

Prepare for *post-authentication* scenarios in which attackers bypass authentication and authorization and then attack the system internally.

- **Secure network and application layers** (multi-layered defense for all AI assets):
  - VPC Service Controls: security perimeter that prevents exfiltration of models from Model Registry or sensitive data from BigQuery. "Always use dry run mode to validate the impact of a perimeter before you enforce it."
  - IAP to help protect web-based tools such as notebooks.
  - Apigee for enterprise-grade security and governance of inference endpoints; API Gateway for straightforward authentication.
- **Watch for query pattern anomalies**: an attacker probing for vulnerabilities might send thousands of slightly different, sequential queries; flag abnormal patterns that don't reflect normal user behavior.
- **Monitor the volume of requests**: a sudden spike strongly indicates a denial-of-service (DoS) attack or a model theft attack (an attempt to reverse-engineer the model). Use rate limiting and throttling to control request volume from a single IP address or user.
- **Monitor and set alerts for geographic and temporal anomalies**: establish a baseline of normal access patterns; alert on sudden activity from unusual geographic locations or at odd hours (for example a massive spike in logins from a new country at 3 AM).

### Monitor, evaluate, and prepare to respond to outputs

Ensure outputs are secure and within expected parameters, and have a plan to respond to incidents.

#### Evaluate model performance with metrics and security measures

Evaluate before deployment and then regularly in production, combining performance metrics with AI security assessments.

- Model robustness and security posture:
  - Implement model signing and verification in the MLOps pipeline: for containerized models use Binary Authorization to verify signatures; for models deployed directly to Agent Platform endpoints use custom checks in deployment scripts; for any model use Cloud Build for model signing.
  - Assess resilience to unexpected or adversarial inputs: for all models test common data corruptions and potentially malicious data modifications (orchestrate with Agent Platform Managed Training or Agent Platform Pipelines); for security-critical models conduct adversarial attack simulations; for containerized models use Artifact Analysis in Artifact Registry to scan base images.
  - Use Model Monitoring on Gemini Enterprise Agent Platform to detect drift and skew for deployed models and feed insights back into re-evaluation or retraining.
  - Use Agent Platform model evaluations as a pipeline component (alone or with others); compare model versions against defined metrics and datasets; log results to Agent Platform ML Metadata for lineage and tracking.
  - Use or build on the Gen AI evaluation service to evaluate chosen models or implement custom human-evaluation workflows.
- Fairness, bias, explainability, and factuality:
  - Define fairness measures that match your use cases and evaluate for biases across data slices.
  - Understand which features drive predictions so features and predictions align with domain knowledge and ethical guidelines; use explainability techniques for feature attributions.
  - Use the Gen AI evaluation service to compute metrics; in the source verification phase, its grounding metric checks factuality against the provided source text.
  - Enable grounding for model output for a second layer of source verification at the user level.
  - Review Google's AI principles and adapt them for your AI applications.

#### Monitor AI and ML model outputs in production

Promptly identify degradations in output quality or performance, emerging security vulnerabilities, and deviations from compliance mandates.

- Model Monitoring on Agent Platform: track unexpected shifts in prediction distributions or spikes in low-confidence predictions; for generative AI, watch for unsafe, biased, off-topic, or malicious content; You can also use Model Armor to screen all of your model outputs. Use custom monitoring in Monitoring dashboards and log-based metrics from Logging to find application-level error patterns, quality indicators, and harmful or non-compliant outputs.
- Security-specific signals: use Admin Activity and Data Access audit logs in Cloud Audit Logs to find unauthorized access attempts to models, datasets in Cloud Storage or BigQuery, or MLOps pipeline components, especially unexpected IAM permission changes for AI resources; integrate Security Command Center findings. Monitor for high request volumes or suspicious sources (model reverse engineering or exfiltration); Sensitive Data Protection can monitor for exfiltration of sensitive data; integrate logs into security operations with Google Security Operations.
- Operational health: identify operational issues that can affect service delivery; monitor Agent Platform endpoints for latency, error rates, and traffic patterns; monitor MLOps pipelines for execution status and errors; use Monitoring ready-made metrics and custom dashboards for issues like endpoint outages or pipeline failures.

#### Implement alerting and incident response procedures

Alerting:

- Configure actionable alerts to the relevant teams, for example when Model Monitoring detects significant drift, skew, or prediction anomalies, or when Model Armor or custom Monitoring rules flag malicious inputs or unsafe outputs.
- Define clear notification channels (Slack, email, or SMS through Pub/Sub integrations), customized to alert severity and responsible team.

AI-aware incident response plan, tailored to risks such as model tampering, incorrect predictions due to drift, prompt injection, or unsafe outputs from generative models. Key phases:

1. **Preparation**: identify critical AI assets (models, datasets, Agent Platform resources like endpoints or Feature Store instances) and their failure modes or attack vectors; develop AI-specific playbooks (model rollback using Model Registry versioning; emergency retraining pipeline on Agent Platform Managed Training; isolation of a compromised data source in BigQuery or Cloud Storage); use IAM so response teams have least-privilege access to required tools.
2. **Identification and triage**: use configured alerts to detect and validate incidents; set clear criteria and thresholds to investigate or declare an AI-related incident; use Logging (application and service logs) and Cloud Audit Logs (administrative activities and data access patterns); security teams can use Google SecOps for deeper analysis.
3. **Containment**: isolate affected AI systems; for example disable a problematic Agent Platform endpoint, revoke specific IAM permissions, update firewall rules or Google Cloud Armor policies, pause a misbehaving Agent Platform pipeline.
4. **Eradication**: remove the root cause; for example patch vulnerable code in a custom model container, remove identified malicious backdoors from a model, sanitize poisoned data before a secure retraining job on Agent Platform Managed Training, update insecure configurations, refine input validation logic to block specific prompt-injection techniques.
5. **Recovery and secure redeployment**: restore to a known good and secure state; for example deploy a previously validated and trusted model version from Model Registry, find and apply all security patches, reset IAM permissions to least privilege.
6. **Post-incident activity and lessons learned**: after significant incidents, conduct a thorough review with all relevant teams (AI and ML, MLOps, security, data science); use insights to refine system design, update security controls, improve Monitoring configurations, and enhance the incident response plan and playbooks.

Integrate AI incident response with broader organizational frameworks:

- **Escalation**: clear paths to central SOC, IT, legal, or relevant business units.
- **Communication**: established organizational channels for internal and external reports and updates.
- **Tooling and processes**: existing enterprise incident management and ticketing systems for consistent tracking and visibility.
- **Collaboration**: pre-defined protocols between AI and ML, MLOps, data science, security, legal, and compliance teams.

## Options / Props

| Incident response phase | Example actions named in the source |
|-------------------------|-------------------------------------|
| Preparation | Model Registry rollback playbook, emergency retraining pipeline, isolate compromised data source, least-privilege IAM for responders |
| Identification and triage | Alerts, Logging, Cloud Audit Logs, Google SecOps |
| Containment | Disable endpoint, revoke IAM permissions, update firewall rules or Google Cloud Armor policies, pause pipeline |
| Eradication | Patch container code, remove model backdoors, sanitize poisoned data, fix configurations, refine input validation |
| Recovery and secure redeployment | Redeploy validated model from Model Registry, apply patches, reset IAM to least privilege |
| Post-incident | Cross-team review; update design, controls, Monitoring, playbooks |

| Anomaly to watch | Indication in the source |
|------------------|--------------------------|
| Thousands of slightly different, sequential queries | Probing for vulnerabilities |
| Sudden spike in query volume | DoS attack or model theft attack (reverse-engineering) |
| Activity from unusual geographic locations or at odd hours | Deviation from baseline access patterns |

## Notes

- Source inconsistency: the source says "Maintain detailed logs for all of the prompts and responses for your model endpoints"; the same document also says "Don't log PII or confidential data in experiments or in different log servers." Prompts and responses can contain credentials, PII, and other confidential data entered by users. Before you write prompts and responses to Logging, remove or mask sensitive values and keep only the content and metadata that audit and misuse detection need. The Sensitive Data Protection documentation (https://docs.cloud.google.com/sensitive-data-protection/docs/deidentify-sensitive-data, retrieved 2026-11-30) states that "The API detects sensitive data such as personally identifiable information (PII), and then uses a de-identification transformation to mask, delete, or otherwise obscure the data." Sensitive Data Protection is covered by gcp-sdp-fraud-defense; Cloud Logging by gcp-observability.
- The tables in Options / Props summarize the source's prose; the source has no such tables.
- Source: https://docs.cloud.google.com/architecture/framework/perspectives/ai-ml/security (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Split from the same source page as [security-goals-and-data.md](./security-goals-and-data.md); this page covers "Verify and protect inputs" and "Monitor, evaluate, and prepare to respond to outputs".
- Source inconsistency: the source says "as a mandatory protection layer for your LLMs" and "screen all of your model outputs"; the Model Armor and Agent Platform integration documentation (https://docs.cloud.google.com/model-armor/model-armor-vertex-integration, retrieved 2026-11-30) states that the integration supports only certain locations, does not support documents and file uploads such as PDFs (the Model Armor REST API must be called directly), and fails open: Agent Platform skips Model Armor sanitization and continues when Model Armor is unavailable in the region, temporarily unreachable, or returns an error. An implementer must not assume every prompt and response is screened and must add monitoring or a fail-closed check where screening is mandatory. Model Armor is covered by gcp-security-compliance.
- Source inconsistency: the source says "Use Model Monitoring on Gemini Enterprise Agent Platform to detect drift and skew for deployed models"; the Model Monitoring v2 documentation (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-monitoring/set-up-model-monitoring, retrieved 2026-11-30) states that Model Monitoring v2 is in Preview under the Pre-GA Offerings Terms and supports tabular models only. An implementer must not assume Model Monitoring v2 covers generative or other non-tabular models. Model Monitoring is covered by gcp-agent-platform-ml.
- Explainable AI: Vertex Explainable AI is deprecated as of March 16, 2026, and access to it will no longer be available on or after March 16, 2027 (https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/overview, retrieved 2026-11-30).
- Model Armor, Security Command Center, VPC Service Controls, and IAP setup belong to `gcp-security-compliance` and `gcp-security`.
- Apigee is covered by `gcp-apigee` (planned) and API Gateway by `gcp-api-management` (planned).

## Related

- [security-goals-and-data.md](./security-goals-and-data.md)
- [security-pipelines-and-deployment.md](./security-pipelines-and-deployment.md)
- [ai-ml.md](./ai-ml.md)
