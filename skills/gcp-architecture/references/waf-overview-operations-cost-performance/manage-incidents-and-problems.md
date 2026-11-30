---
source: https://docs.cloud.google.com/architecture/framework/operational-excellence/manage-incidents-and-problems
---

# Manage incidents and problems

This operational excellence principle covers comprehensive monitoring and observability, clear incident response procedures, thorough root cause analysis, and preventive measures. Many of its topics are covered in detail in the Reliability pillar.

## Signature / Usage

### Principle overview

- How you respond to, categorize, and solve incidents of differing severity significantly affects operations; you must also proactively and continuously adjust to optimize reliability and performance.
- Foundational elements: continuous monitoring (identify and resolve issues quickly); automation (streamline tasks, improve efficiency); orchestration (coordinate and manage cloud resources); data-driven insights (optimize operations, make informed decisions).
- These elements are spread across the four focus areas of operational readiness: Workforce, Processes, Tooling, and Governance.
- The Google SRE Book defines many terms and concepts and is recommended as supplemental reading.

### Establish clear incident response procedures

Focus areas: workforce, processes, tooling.

- Clear roles and responsibilities, communication protocols, and escalation paths ensure effective, coordinated response.
- Define roles and expectations of each team member (incident commanders, investigators, communicators, technical experts); identify important contacts, set up communication channels, define the process for escalating to higher management.
- Regular training and preparation equip teams to respond.
- Document procedures in a runbook or playbook. The runbook "must outline the steps to be taken at each stage of the incident response process, including communication, triage, investigation, and resolution", include relevant tools, resources, and contact information, and be reviewed and updated regularly.

### Centralize incident management

Focus areas: processes, tooling. Consider a centralized incident management system for tracking and management across the incident lifecycle.

- Improved visibility: all incident data in one place; stakeholders see status, impact, and progress.
- Better coordination and collaboration: a unified platform for communication and task management across departments and functions.
- Enhanced accountability and ownership: allocate tasks to individuals or teams, with responsibilities defined and tracked.
- The system must offer robust incident tracking, task assignment, and communication management, with customizable workflows, priorities, and integration with other systems such as monitoring tools and ticketing systems.
- Outcome stated: faster resolution times, reduced downtime, improved customer satisfaction, and learning from past incidents.

### Conduct thorough post-incident reviews

Focus areas: processes, governance. After an incident you "must conduct a detailed post-incident review (PIR)", also known as a postmortem, to identify root cause, contributing factors, and lessons learned.

- Involve a multidisciplinary team with expertise in the various aspects of the incident; gather information through interviews, documentation review, and site inspections.
- Create a timeline of events to establish the sequence of actions that led to the incident.
- Conduct a root cause analysis that identifies both the immediate cause and the systemic issues; also identify other contributing factors (human error, equipment failure, organizational factors such as communication breakdowns and lack of training).
- The PIR report documents the timeline, root cause analysis, and recommended actions; share it with all relevant stakeholders and use it to develop safety training and procedures.
- The organization must foster a blameless culture that focuses on learning and improvement rather than assigning blame, so individuals report incidents without fear of retribution.

### Maintain a knowledge base

Focus areas: workforce, processes. A knowledge base of known issues, solutions, and troubleshooting guides is essential for incident management; it reduces escalation and improves efficiency.

- Lets teams learn from past experiences, standardize processes, and keep incident resolution consistent; promotes knowledge sharing and collaboration.
- Use appropriate tools: collaboration platforms like Google Workspace let you create, edit, and share documents collaboratively and support version control and change tracking.
- Make it easily accessible: integrate with existing incident management systems or provide a dedicated portal or intranet site.
- Regularly review and update; monitor incident reports, identify common issues and trends, and add new solutions and troubleshooting guides.

### Automate incident response

Focus areas: processes, tooling. Use products like Cloud Run functions or Cloud Run to automate manual, time-consuming tasks.

- Reduction in incident detection and resolution times: automated tools continuously monitor, detect suspicious or anomalous activity in real time, notify stakeholders or respond without intervention, and can trigger predefined remediation such as isolating affected systems, quarantining malicious files, or rolling back changes to a known good state.
- Reduced burden on security and operations teams: automate routine tasks such as collecting diagnostic information or triggering alerts.
- Enhanced consistency and accuracy of remediation: actions are applied uniformly across affected systems, minimizing human error.

## Options / Props

| Recommendation | Focus areas | Products named |
| --- | --- | --- |
| Establish clear incident response procedures | workforce, processes, tooling | runbook / playbook |
| Centralize incident management | processes, tooling | centralized incident management system |
| Conduct thorough post-incident reviews | processes, governance | PIR / postmortem |
| Maintain a knowledge base | workforce, processes | Google Workspace |
| Automate incident response | processes, tooling | Cloud Run functions, Cloud Run |

## Notes

- Cloud Run / Cloud Run functions setup belongs to the `gcp-run` skill.
- The table in Options / Props summarizes the source's prose; the source has no such table.
- Source: https://docs.cloud.google.com/architecture/framework/operational-excellence/manage-incidents-and-problems (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [operational-excellence.md](./operational-excellence.md)
- [operational-readiness-and-performance-using-cloudops.md](./operational-readiness-and-performance-using-cloudops.md)
