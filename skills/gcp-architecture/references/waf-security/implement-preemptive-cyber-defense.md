---
source: https://docs.cloud.google.com/architecture/framework/security/implement-preemptive-cyber-defense
---

# Implement preemptive cyber defense

This security principle builds robust cyber-defense programs within the overall security strategy. It emphasizes using threat intelligence to proactively guide efforts across the core cyber-defense functions defined in "The Defender's Advantage: A guide to activating cyber defense".

## Signature / Usage

### Principle overview

Defenders have a significant, underutilized advantage: they should know more about their business, systems, topology, and infrastructure than any attacker does (the source quotes the founder of Mandiant). The recommendations map proactive and strategic cyber-defense practices to the Defender's Advantage framework. All recommendations are relevant to all focus areas of cloud security.

### Integrate the functions of cyber defense

The framework identifies six critical functions: Intelligence, Detect, Respond, Validate, Hunt, and Mission Control. They must be well coordinated and work together. For a phased adoption, the source suggests this order (depending on maturity, topology, and threat landscape you might prioritize certain functions):

1. Intelligence: guides all other functions. Understand the threat landscape (likely attackers, their tactics, techniques, and procedures (TTPs), potential impact). Responsible for stakeholder identification, intelligence requirements, data collection, analysis and dissemination, automation, and the cyber threat profile.
2. Detect and Respond: the core of active defense (identifying and addressing malicious activity). Detect needs a methodical approach that aligns detections to attacker TTPs and ensures robust logging. Respond focuses on initial triage, data collection, and incident remediation.
3. Validate: continuous process assuring the control ecosystem is up to date and operating as designed; ensures the organization understands the attack surface, knows where vulnerabilities exist, and measures control effectiveness; important to the detection engineering lifecycle (find detection gaps, create new detections).
4. Hunt: proactively searching for active threats; "must be implemented when your organization has a baseline level of maturity in the Detect and Respond functions"; must be based on specific threats; benefits from robust intelligence, detection, and response.
5. Mission Control: the central hub connecting all other functions (strategy, communication, decisive action), aligned with business goals; establish a clear understanding of its purpose before using it to connect the other functions.

### Use the Intelligence function in all aspects of cyber defense

Threat intelligence is knowledge about threat actors, their TTPs, and indicators of compromise (IOCs); it informs and prioritizes actions across all functions and helps align defenses and allocate resources.

- Google Security Operations (Google SecOps): store and analyze security data centrally; map logs into a common model, enrich logs, link logs to timelines; create detection rules, set up IoC matching, perform threat hunting; curated detections (predefined, managed rules); integrates with Mandiant frontline intelligence and combines industry-leading AI with threat intelligence from Mandiant and Google VirusTotal, which is critical for threat evaluation and understanding who is targeting your organization and the potential impact.
- Security Command Center (powered by Google AI): assess, investigate, and respond to security issues across multiple cloud environments; enriches security data, assesses risk, prioritizes vulnerabilities; useful to SOC analysts, vulnerability and posture analysts, and compliance managers.
- Chrome Enterprise Premium: threat and data protection against exfiltration risks and malware on enterprise-managed devices; visibility into unsafe or potentially unsafe browser activity.
- Network monitoring (for example Network Intelligence Center): visibility into network performance; detect unusual traffic patterns or data transfer amounts that might indicate an attack or data exfiltration.

### Understand and capitalize on your defender's advantage

Use data about your environments during cyber-defense planning.

- Chrome Enterprise Premium: protects users from exfiltration risks, extends Sensitive Data Protection services into the browser, protects against malware and phishing, and controls installation of extensions.
- Security Command Center: a continuous risk engine for ongoing risk analysis; enriches data, assesses risk, prioritizes vulnerabilities to proactively identify weaknesses and implement mitigations.
- Google SecOps: centralizes security data and provides enriched logs with timelines to identify active compromises and adapt defenses to attacker behavior.
- Network monitoring: identifies irregular network activity and gives early indicators; continuously monitor for data exfiltration.

### Validate and improve your defenses continuously

Targeted testing and continuous validation of controls reveal strengths and weaknesses across the attack surface, including controls, operations, and staff:

- Penetration tests.
- Red-blue team and purple team exercises.
- Tabletop exercises.
- Actively search for threats and use results to improve detection and visibility.

Tools:

- Security Command Center: continuous risk engine; prioritizing issues helps use resources effectively.
- Google SecOps: threat hunting and curated detections to proactively identify weaknesses in controls.
- Chrome Enterprise Premium: threat and data protection to address new and evolving threats.
- Cloud Next Generation Firewall (Cloud NGFW): network monitoring and data-exfiltration monitoring validate the current security posture; integrating Cloud NGFW threat findings with Security Command Center and Google SecOps optimizes network-based threat detection and response and automates playbooks.

### Manage and coordinate cyber-defense efforts

The Mission Control function interconnects the other functions, enables coordination and unified management, helps coordinate with teams that don't work on cybersecurity, promotes empowerment and accountability, facilitates agility and expertise, and drives responsibility and transparency.

- Security Command Center: central hub bringing tools, teams, and data together with built-in Google SecOps response capabilities; visibility into security state and misconfigurations.
- Google SecOps: platform to respond to threats by mapping logs, creating timelines, defining detection rules, and searching for threats.
- Google Workspace and Chrome Enterprise Premium: manage and control end-user access to sensitive resources with granular access controls based on identity and request context.
- Network monitoring: import insights into Security Command Center and Google SecOps for centralized monitoring and correlation against other timeline-based data.
- Data-exfiltration monitoring: identify possible data loss incidents, mobilize an incident response team, assess damages, limit further exfiltration, and improve policies and controls.

## Options / Props

### Product summary (recommendations each product applies to)

| Google Cloud product | Applicable recommendations |
| --- | --- |
| Google SecOps | Use the Intelligence function in all aspects of cyber defense : Enables threat hunting and IoC matching, and integrates with Mandiant for comprehensive threat evaluation. Understand and capitalize on your defender's advantage: Provides curated detections and centralizes security data for proactive compromise identification. Validate and improve your defenses continuously : Enables continuous testing and improvement of threat detection capabilities. Manage and coordinate cyber-defense efforts through Mission Control: Provides a platform for threat response, log analysis, and timeline creation. |
| Security Command Center | Use the Intelligence function in all aspects of cyber defense : Uses AI to assess risk, prioritize vulnerabilities, and provide actionable insights for remediation. Understand and capitalize on your defender's advantage: Offers comprehensive risk analysis, vulnerability prioritization, and proactive identification of weaknesses. Validate and improve your defenses continuously : Provides ongoing security posture evaluation and resource prioritization. Manage and coordinate cyber-defense efforts through Mission Control: Acts as a central hub for managing and coordinating cyber-defense operations. |
| Chrome Enterprise Premium | Use the Intelligence function in all aspects of cyber defense : Protects users from exfiltration risks, prevents malware, and provides visibility into unsafe browser activity. Understand and capitalize on your defender's advantage: Enhances security for enterprise devices through data protection, malware prevention, and control over extensions. Validate and improve your defenses continuously : Addresses new and evolving threats through continuous updates to defenses against exfiltration risks and malware. Manage and coordinate cyber-defense efforts through Mission Control: Manage and control end-user access to sensitive resources, including granular access controls. |
| Google Workspace | Manage and coordinate cyber-defense efforts through Mission Control: Manage and control end-user access to sensitive resources, including granular access controls. |
| Network Intelligence Center | Use the Intelligence function in all aspects of cyber defense: Provides visibility into network performance and detects unusual traffic patterns or data transfers. |
| Cloud NGFW | Validate and improve your defenses continuously: Optimizes network-based threat detection and response through integration with Security Command Center and Google SecOps. |

## Notes

- Security Command Center, Chrome Enterprise Premium, and Sensitive Data Protection setup belong to `gcp-security-compliance` and `gcp-security`; Cloud NGFW and Network Intelligence Center to `gcp-networking`. Google SecOps is not covered by a skill in this repository.
- Source: https://docs.cloud.google.com/architecture/framework/security/implement-preemptive-cyber-defense (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [security.md](./security.md)
- [implement-zero-trust.md](./implement-zero-trust.md)
- [use-ai-for-security.md](./use-ai-for-security.md)
