---
source: https://docs.cloud.google.com/apigee/docs/hybrid/security-patching
---

# Security patching for Apigee hybrid

This page describes how Google manages security vulnerabilities and patches for Apigee hybrid. Except where otherwise noted, Apigee includes both the management plane and the data plane. Patching is a shared responsibility: the data plane of Apigee hybrid is entirely managed by the customer, so customers roll out patch releases to their own clusters. The page is not versioned (it covers Apigee X and Apigee hybrid).

## Signature / Usage

### Apply a patch release

Patching a vulnerability involves upgrading to a new Apigee hybrid version (a minor or a patch version upgrade, depending on the vulnerability). The patch upgrade uses the same procedure as the version upgrade; the chart pull step for the 1.17.9 patch release looks like this. Pull into a new, empty directory (`NEW_CHARTS_DIR`, a path outside the directory with your current charts), not into the directory with your current charts, and carry over your overrides, TLS and service account files as described in upgrade.md:

Adapted (not in the official docs): the pulls run in a new, empty directory (`mkdir` and `cd`, as in the rollback step of the upgrade page) instead of the directory with the current charts. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
mkdir NEW_CHARTS_DIR
cd NEW_CHARTS_DIR
export CHART_REPO=oci://us-docker.pkg.dev/apigee-release/apigee-hybrid-helm-charts
export CHART_VERSION=1.17.9
helm pull "${CHART_REPO}/apigee-operator" --version "${CHART_VERSION}" --untar
helm pull "${CHART_REPO}/apigee-datastore" --version "${CHART_VERSION}" --untar
helm pull "${CHART_REPO}/apigee-env" --version "${CHART_VERSION}" --untar
helm pull "${CHART_REPO}/apigee-ingress-manager" --version "${CHART_VERSION}" --untar
helm pull "${CHART_REPO}/apigee-org" --version "${CHART_VERSION}" --untar
helm pull "${CHART_REPO}/apigee-redis" --version "${CHART_VERSION}" --untar
helm pull "${CHART_REPO}/apigee-valkey" --version "${CHART_VERSION}" --untar
helm pull "${CHART_REPO}/apigee-telemetry" --version "${CHART_VERSION}" --untar
helm pull "${CHART_REPO}/apigee-virtualhost" --version "${CHART_VERSION}" --untar
```

## Options / Props

### Vulnerability severity categories

| Severity | Description |
|----------|-------------|
| Critical | A vulnerability easily exploitable in all clusters by an unauthenticated remote attacker that leads to full system compromise. |
| High | A vulnerability easily exploitable for many clusters that leads to loss of confidentiality, integrity, or availability. |
| Medium | A vulnerability exploitable for some clusters where loss of confidentiality, integrity, or availability is limited by common configurations, difficulty of the exploit itself, required access, or user interaction. |
| Low | All other vulnerabilities. Exploitation is unlikely or consequences of exploitation are limited. |

### How customers report vulnerabilities

| Case | Channel |
|------|---------|
| Exploitable vulnerability with a proof of concept (POC) | Google Vulnerabilities Reward Program (https://goo.gle/vulnz); the customer may be eligible for a reward. |
| Possible vulnerability found by static scanning or another tool, without a POC | Google Cloud support portal (https://cloud.google.com/support); the customer gets a ticket number to track updates. |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/security-patching (retrieved 2026-12-26; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/upgrade (the page has no code of its own; the block is the chart pull step of the Apigee hybrid 1.17.9 upgrade).
- Adapted from the official docs: the upgrade page's pull step does not say where to run the pulls; the directory with the current charts already holds chart directories with the names that `helm pull --untar` unpacks into, so the snippet pulls into a new, empty directory, as the upgrade page's rollback step does ("In a new directory, pull the version 1.17.3 charts"). See upgrade.md for the files to carry over.
- For Apigee hybrid, patch releases are made available on a regular basis for vulnerabilities in the container images (mostly monthly patch releases; Apigee X receives them in the regular software updates to the managed fleet). Security patches are communicated through release notes for both Apigee X and Apigee hybrid. Google recommends applying the latest patch release for any given minor version of Apigee hybrid.
- Some vulnerabilities need only a control plane upgrade, performed automatically by Google; others need new binaries rolled out to the data plane. Customers running Apigee hybrid must apply the patch release to their clusters to roll out the updated binaries. Google patches all clusters for Apigee X before the public release of a vulnerability when possible.
- Apigee scans first party containers (Google proprietary applications) and third party containers (open source components distributed by Google) with Container Registry Container Analysis, when new images are published and on demand before a release. The Google Cloud vulnerability rewards program covers all Apigee software dependencies.
- Shut down: the source's link to "Container Registry Container Analysis" points to Container Registry, which is shut down: "Container Registry is deprecated. Effective March 18, 2025, Container Registry is shut down and writing images to Container Registry is unavailable." (https://docs.cloud.google.com/artifact-registry/docs/transition/transition-from-gcr). Its successor is Artifact Registry (`gcp-devops`). The sentence is kept as the source writes it.
- Apigee is included within Google Cloud's FedRAMP provisional ATO, which requires remediation within specific timeframes by severity. The provisional ATO does not include Apigee hybrid data plane components (customer-managed), but Google aims for the same remediation timeframes on those products.
- Customer-reported items should include the CVE identifier, library or package name and container image name; without a CVE, Google may be unable to respond to the specific item. For critical or high items reported to support, customers get a response through the support ticketing system.
- If you operate Apigee hybrid on Anthos, see Security Patching for Anthos and the shared responsibilities of the corresponding Anthos platform; Google recommends upgrading Anthos components at least monthly.
- Before you choose a patch release, read the upgrade notes in [upgrade.md](./upgrade.md): 1.17.7 has a `JavaCallout` known issue that 1.17.8 fixes, 1.17.6 changes JWKS certificate verification, and 1.17.9 changes target health checks and outbound TLS defaults.
- Distance: the Apigee hybrid shared responsibility model is a separate page (https://docs.cloud.google.com/apigee/docs/hybrid/shared-responsibility-model); `gcp-security` covers Google Cloud security services in general.

## Related

- [upgrade.md](./upgrade.md)
- [upgrade-install-runtime.md](./upgrade-install-runtime.md)
