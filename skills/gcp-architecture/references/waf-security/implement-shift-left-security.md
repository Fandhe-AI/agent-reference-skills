---
source: https://docs.cloud.google.com/architecture/framework/security/implement-shift-left-security
---

# Implement shift-left security

This security principle identifies practical controls to implement early in the software development lifecycle: preventive security guardrails and post-deployment security controls.

## Signature / Usage

### Principle overview

Shift-left security means adopting security practices early in the software development lifecycle. Goals:

- Avoid security defects before system changes are made: implement preventive guardrails and practices such as infrastructure as code (IaC), policy as code, and security checks in the CI/CD pipeline; also platform capabilities like Organization Policy Service and hardened GKE clusters.
- Detect and fix security bugs early, fast, and reliably after changes are committed: code reviews, post-deployment vulnerability scanning, and security testing.

Relation to security by design: security by design avoids fundamental design flaws that would require re-architecting the system (example: a threat-modeling exercise reveals the design has no authorization policy, so all users would have the same access). Shift-left security avoids implementation defects (bugs and misconfigurations) before changes are applied and enables fast, reliable fixes after deployment.

### Adopt preventive security controls

Focus areas: identity and access management; cloud governance, risk, and compliance. Preventive controls proactively mitigate risks, prevent misconfigurations and unauthorized access, and help ensure compliance. They are more effective with IaC (customized checks on infrastructure code before deployment, run as automatic checks in CI/CD).

- Organization Policy constraints: predefined and custom constraints with centralized control. Examples: limit resource sharing based on domain; limit the use of service accounts; restrict the physical location of newly created resources.
- VPC Service Controls: create perimeters around Google Cloud services (defense in depth to further restrict access).
- IAM, Privileged Access Manager, and principal access boundary policies: restrict access to resources. IAM authorizes who can act on specific resources.
- Policy Controller and Open Policy Agent (OPA): enforce IaC constraints in the CI/CD pipeline and avoid cloud misconfigurations.
- Tags with IAM: assign a tag to a set of resources and define access on the tag instead of each resource.
- IAM Conditions: conditional, attribute-based access control.

### Automate provisioning and management of cloud resources

Focus areas: application security; cloud governance, risk, and compliance.

- Prefer declarative IaC over imperative scripting. IaC isn't a security tool on its own but improves platform security: repeatable infrastructure, a known good state, more efficient rollbacks, auditing of changes, and troubleshooting.
- Combined with CI/CD and automation, IaC enables policy as code with tools like OPA; audit infrastructure changes over time and run automatic checks before deployment.
- Tools: Config Controller, Terraform, Jenkins, Cloud Build.
- The enterprise foundations blueprint is "Google's opinionated design that follows all of our recommended practices and configurations", with step-by-step instructions to configure and deploy the topology with Terraform and Cloud Build. You can modify its scripts to meet your own security requirements and build on it with other blueprints.
- Other blueprints implementable on top of it: Deploy an enterprise developer platform on Google Cloud; Deploy a secured serverless architecture using Cloud Run; Build and deploy generative AI and machine learning models in an enterprise; Import data from Google Cloud into a secured BigQuery data warehouse.

### Automate secure application releases

Focus area: application security. Without automated tools it is difficult to deploy, update, and patch complex environments to consistent security requirements; "we recommend that you build automated CI/CD pipelines" for the SDLC. Continuous delivery is one of the DORA framework's recommended practices.

- Benefits: remove manual errors, standardized feedback loops, efficient iterations; scan for vulnerabilities automatically when artifacts are created, narrow the scope of security reviews, roll back to a known safe version; define policies per environment (development, test, production) so only verified artifacts are deployed.
- Tools: Cloud Build, Cloud Deploy, Web Security Scanner, Binary Authorization.
- Use the Supply-chain Levels for Software Artifacts (SLSA) framework, defined by Google: it requires security checks for source code, build process, and code provenance, many of which can be automated in CI/CD.

### Ensure that application deployments follow approved processes

Focus area: application security. If an attacker compromises your CI/CD pipeline, the entire application stack can be affected; enforce an established approval process before deploying to production.

- For GKE or Cloud Run, use Binary Authorization: it attaches configurable signatures (attestations) to container images and uses them at deployment time to determine whether a process was completed. Examples: verify that a specific build system or CI pipeline created the image; validate compliance with a vulnerability signing policy; verify that the image passes criteria for promotion to the next environment (for example development to QA).
- It enforces that only trusted code runs on target platforms.

### Scan for known vulnerabilities before application deployment

Focus area: application security. "We recommend that you use automated tools that can continuously perform vulnerability scans on application artifacts before they're deployed to production."

- For containerized applications use Artifact Analysis: it scans new images uploaded to Artifact Registry, extracting information about system packages, then continuously monitors the metadata of scanned images for new vulnerabilities. On new or updated vulnerability information it updates metadata, creates new vulnerability occurrences for new notes, and deletes vulnerability occurrences that are no longer valid.

### Monitor your application code for known vulnerabilities

Focus area: application security. Use automated tools to constantly monitor application code for known vulnerabilities such as the OWASP Top 10 (see "Mitigate OWASP Top 10:2025 on Google Cloud": https://docs.cloud.google.com/docs/security/owasp-top-ten-mitigation).

- Web Security Scanner identifies vulnerabilities in App Engine, Compute Engine, and GKE web applications: it crawls the application, follows links within the scope of starting URLs, and exercises as many user inputs and event handlers as possible; detects common vulnerabilities including cross-site scripting, code injection, mixed content, and outdated or insecure libraries, without distracting you with false positives.
- If you use GKE to manage fleets of clusters, the security posture dashboard shows opinionated, actionable recommendations to improve fleet security posture.

## Options / Props

| Recommendation | Focus areas | Products named |
| --- | --- | --- |
| Adopt preventive security controls | IAM; cloud governance, risk, and compliance | Organization Policy, VPC Service Controls, IAM, Privileged Access Manager, principal access boundary policies, Policy Controller, OPA, IAM Conditions, tags |
| Automate provisioning and management of cloud resources | application security; cloud governance, risk, and compliance | Config Controller, Terraform, Jenkins, Cloud Build, enterprise foundations blueprint |
| Automate secure application releases | application security | Cloud Build, Cloud Deploy, Web Security Scanner, Binary Authorization, SLSA |
| Ensure that application deployments follow approved processes | application security | Binary Authorization (GKE, Cloud Run) |
| Scan for known vulnerabilities before application deployment | application security | Artifact Analysis, Artifact Registry |
| Monitor your application code for known vulnerabilities | application security | Web Security Scanner, GKE security posture dashboard |

## Notes

- Binary Authorization, Artifact Analysis, and VPC Service Controls setup belongs to `gcp-security`; Security Command Center and Web Security Scanner to `gcp-security-compliance`; Cloud Build, Cloud Deploy, and Artifact Registry to `gcp-devops`; Terraform to `gcp-iac`; organization policies and IAM to `gcp-foundation`.
- The Enterprise foundations blueprint (formerly the security foundations blueprint) is covered in the `enterprise-foundations-blueprint` category of this skill; the URL path still uses `security-foundations` (quote at https://docs.cloud.google.com/architecture/blueprints/security-foundations: "The *enterprise foundations blueprint* (formerly known as the *security foundations blueprint*)").
- Policy Controller: "Policy Controller is deprecated as of November 12, 2026, and reaches end of support on December 31, 2027." (https://docs.cloud.google.com/kubernetes-engine/docs/deprecations/policy-controller, retrieved 2026-11-30)
- The table in Options / Props summarizes the source's prose; the source has no such table.
- Source: https://docs.cloud.google.com/architecture/framework/security/implement-shift-left-security (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [security.md](./security.md)
- [implement-security-by-design.md](./implement-security-by-design.md)
- [implement-zero-trust.md](./implement-zero-trust.md)
