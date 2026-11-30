---
source: https://docs.cloud.google.com/architecture/design-secure-deployment-pipelines-bp
---

# Design secure deployment pipelines: availability, confidentiality and integrity

Practices for keeping the resources a deployment pipeline manages available, confidential and intact: emergency access, input artifact availability, limiting pipeline scope, preventing exfiltration (Bell-LaPadula), and protecting integrity (Biba, signed artifacts, policy as code).

## Signature / Usage

### Maintain resource availability

Using a pipeline to manage resources can impact availability:

- **Causing outages**: a pipeline might push faulty code or configuration, breaking a working system or making data unusable.
- **Prolonging outages**: fixing an outage may require rerunning a pipeline; if it is broken or unavailable, the outage is prolonged.
- A pipeline that can cause or prolong outages poses a denial of service risk: a bad actor might use it to intentionally cause an outage.

#### Create emergency access procedures

- When a pipeline is the only way to deploy or configure an application, pipeline availability can become critical; in extreme cases the pipeline itself may be business-critical. Maintaining high availability of a multi-system pipeline can be difficult or uneconomical.
- Create an alternative access path for when the pipeline isn't operational. A procedure typically requires most of:
  - maintain one or more user accounts with privileged access to relevant Google Cloud resources;
  - store the credentials of emergency-access accounts in a safe location, or use a privileged access management system to broker access;
  - establish a procedure that authorized employees can follow to access the credentials;
  - audit and review the use of emergency-access accounts.

#### Ensure that input artifacts meet your availability demands

- Pipelines download source code from a central repository and often depend on third-party artifacts (libraries from npm, Maven Central, NuGet Gallery; container base images; `.deb` and `.rpm` packages). If a source is unavailable, the run might fail.
- Input artifacts must meet the same or higher availability requirements as the pipeline:
  - limit the number of sources for input artifacts, particularly third-party sources;
  - maintain a cache of input artifacts that pipelines can use if source systems are unavailable.

#### Treat deployment pipelines and their infrastructure like production systems

- Pipelines connect development, staging and production (stages update development, then staging, then production).
- Ensure the pipeline meets the availability demands of each environment. Because production usually has the highest demands, treat the pipeline and its infrastructure like a production system: "apply the same access control, security, and quality standards" as for production systems.

#### Limit the scope of deployment pipelines

- The more resources a pipeline can access, the more damage it can cause if compromised; access to multiple projects or the entire organization could, in the worst case, cause lasting damage to all data and applications on Google Cloud.
- Define each pipeline's scope so it needs access to a relatively small number of resources:
  - instead of granting access at the project level, only grant access to individual resources;
  - avoid granting access to resources across multiple Google Cloud projects;
  - split pipelines into multiple stages if they need access to multiple projects or environments, then secure the stages individually.

### Maintain confidentiality

- The primary confidentiality risk is data exfiltration. Direct: a bad actor modifies the pipeline or its configuration so it extracts data and copies it elsewhere. Indirect: a bad actor uses the pipeline to deploy compromised code that steals data.
- Reduce risk by minimizing access to confidential resources; because removing all access may not be practical, design the pipeline to meet the confidentiality demands of the resources it manages:
  1. Determine the data, applications and resources the pipeline needs to access, and categorize them.
  2. Use the highest confidentiality category as the initial category for the pipeline.
- The initial assessment isn't always appropriate: if a pipeline can create but can't read resources that will eventually hold highly confidential information, a lower confidentiality category might be sufficient.
- Bell-LaPadula model: a pipeline must not consume input artifacts of higher confidentiality, and must not write data to a resource of lower confidentiality.

#### Don't let deployment pipelines read data they don't need

- Over-granting results from incorrect access permissions (for example project-level Cloud Storage access when one bucket suffices) or an overly permissive role (for example full Cloud Storage access when permission to create new buckets would suffice).
- Avoid granting pipelines access to any data they don't need; many pipelines need no data access at all because they only manage configuration or software deployments.

#### Don't let deployment pipelines write to locations they don't need

- The more storage and network locations a pipeline can send data to, the more likely one is used for exfiltration.
- Revoke write access to resources the pipeline doesn't need, even if they hold no confidential data.
- Block internet access, or restrict connections to an allow-listed set of network locations. Restricting outbound access is particularly important for pipelines categorized as moderately or highly confidential because they have access to confidential data or cryptographic key material.

#### Use VPC Service Controls to help prevent compromised deployments from stealing data

- To reduce the risk of compromised code deployed through a pipeline stealing data, use VPC Service Controls, which restrict the set of resources and APIs accessible from within certain Google Cloud projects.

### Maintain integrity

- Protect integrity by preventing unauthorized modification or deletion of data or configuration, preventing untrusted code or configuration from being deployed, and ensuring all changes leave a clear audit trail.
- Pipelines help by enabling approval processes (for example code reviews), enforcing a consistent process for all changes, and running automated tests or quick checks before each deployment. Protect the integrity of the pipeline and its configuration, the underlying infrastructure and all inputs.
- Integrity standards of the pipeline should match or exceed the integrity demands of the resources it manages: categorize what it accesses and use the highest integrity category for the pipeline.
- Biba model: the pipeline must not consume input artifacts of lower integrity, and must not write data to a resource of higher integrity.

#### Verify the authenticity of input artifacts

- Third-party artifacts include Docker base images, `.rpm` or `.deb` packages, Maven, `.npm` or NuGet libraries. A bad actor might compromise the repository, modify the pipeline configuration to use a different source repository, or upload malicious packages with similar names or typos.
- Use code-signing where package managers support it (PGP for RPM and Maven packages; Authenticode for NuGet): require that all third-party artifacts are signed, maintain a curated list of trusted publisher certificates or public keys, and let the pipeline verify signatures against that list.
- Alternatively verify artifact hashes, for artifacts that don't support code-signing and change infrequently.

#### Ensure that underlying infrastructure meets your integrity demands

- Bad actors might compromise the CI/CD software, the tools the pipeline uses (for example Terraform, kubectl, Docker) or the operating system and its components; such breaches can be difficult to detect.
- Reduce the risk by: holding the infrastructure and all components to the same integrity standards as the pipeline and the resources it manages; making sure tools come from a trusted source and verifying their authenticity; regularly rebuilding infrastructure from scratch; running the pipeline on shielded VMs.

#### Apply integrity controls in the pipeline

- Risky changes can also come from developers by accident (unawareness, typos). Configure pipelines to apply additional controls: static analysis of code and configuration; requiring all changes to pass a set of rules (policy as code); limiting the number of changes that can be done at the same time.

## Options / Props

### Bell-LaPadula vs Biba rules for a pipeline

| Objective | Model | Pipeline must not |
|---|---|---|
| Confidentiality | Bell-LaPadula | Consume input artifacts of higher confidentiality; write data to a resource of lower confidentiality |
| Integrity | Biba | Consume input artifacts of lower integrity; write data to a resource of higher integrity |

## Notes

- Source: https://docs.cloud.google.com/architecture/design-secure-deployment-pipelines-bp (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The table in Options / Props summarizes the source's prose; the source has no such table.
- VPC Service Controls product setup belongs to the gcp-security skill; shielded VMs and Compute Engine to gcp-compute (plain-text references only).

## Related

- [design-secure-deployment-pipelines-bp-assessment.md](./design-secure-deployment-pipelines-bp-assessment.md)
