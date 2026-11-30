---
source: https://docs.cloud.google.com/apigee/docs/hybrid/supported-platforms
---

# Apigee hybrid supported platforms and versions

Platform, tool and version compatibility for Apigee hybrid 1.14 to 1.17 (v1.17 is the latest version in this skill), plus the Kubernetes version support policy, supported and unsupported hybrid versions with EOL dates, and the release numbering scheme. This page is not versioned in its URL; the table columns are the hybrid minor versions.

## Signature / Usage

The source page has no code. The snippet below is borrowed from the cert-manager step, because the cert-manager version row of the table decides which release you install.

```bash
kubectl apply -f https://github.com/cert-manager/cert-manager/releases/download/v1.19.2/cert-manager.yaml
```

## Options / Props

### Kubernetes version support policy

For each hybrid minor release:

- At least one version of the Kubernetes platform overlaps with the previous minor release of Apigee hybrid.
- Platform versions are supported for at most three hybrid minor releases (for example, v1.9, v1.10, and v1.11) or until that version is no longer supported (EOL) by the vendor, whichever comes first.
- New platform versions are typically added in hybrid minor releases (x.y). When new platform versions are added in a minor release, they may also be added to the previous minor versions of Apigee hybrid in a patch release.
- When support for a new Kubernetes version is added, the lowest version supported in the previous minor release of Apigee hybrid may be dropped in the new patches.

### Supported versions (compatibility matrix)

Footnote numbers in parentheses are listed in the next table.

| Platform / tool | 1.14 | 1.15 | 1.16 | 1.17 |
|---|---|---|---|---|
| GKE on Google Cloud | 1.28.x 1.29.x 1.30.x 1.31.x 1.32.x 1.33.x 1.34.x 1.35.x 1.36.x | 1.29.x 1.30.x 1.31.x 1.32.x 1.33.x 1.34.x 1.35.x 1.36.x | 1.31.x 1.32.x 1.33.x 1.34.x 1.35.x 1.36.x | 1.33.x 1.34.x 1.35.x 1.36.x |
| Google Distributed Cloud (software only) on VMware (3) | 1.28.x 1.29.x 1.30.x 1.31.x 1.32.x 1.33.x 1.34.x 1.35.x 1.36.x | 1.29.x 1.30.x 1.31.x 1.32.x 1.33.x 1.34.x 1.35.x 1.36.x | 1.31.x 1.32.x 1.33.x 1.34.x 1.35.x 1.36.x | 1.33.x 1.34.x 1.35.x 1.36.x |
| Google Distributed Cloud (software only) on bare metal | 1.28.x 1.29.x 1.30.x 1.31.x 1.32.x 1.33.x 1.34.x 1.35.x 1.36.x | 1.29.x 1.30.x 1.31.x 1.32.x 1.33.x 1.34.x 1.35.x 1.36.x | 1.31.x 1.32.x 1.33.x 1.34.x 1.35.x 1.36.x | 1.33.x 1.34.x 1.35.x 1.36.x |
| EKS | 1.28.x 1.29.x 1.30.x 1.31.x 1.32.x 1.33.x 1.34.x 1.35.x 1.36.x | 1.29.x 1.30.x 1.31.x 1.32.x 1.33.x 1.34.x 1.35.x 1.36.x | 1.31.x 1.32.x 1.33.x 1.34.x 1.35.x 1.36.x | 1.33.x 1.34.x 1.35.x 1.36.x |
| AKS | 1.28.x 1.29.x 1.30.x 1.31.x 1.32.x 1.33.x 1.34.x 1.35.x 1.36.x | 1.29.x 1.30.x 1.31.x 1.32.x 1.33.x 1.34.x 1.35.x 1.36.x | 1.31.x 1.32.x 1.33.x 1.34.x 1.35.x 1.36.x | 1.34.x 1.35.x 1.36.x |
| OpenShift (7) | 4.13 4.14 4.15 4.16 4.17 4.18 4.19 (11) 4.20 (11) 4.21 (11) 4.22 (11) | 4.16 4.17 4.18 4.19 (10) 4.20 (10) 4.21 (10) 4.22 (10) | 4.16 4.18 4.19 4.20 4.21 4.22 | 4.20 4.21 4.22 |
| Rancher Kubernetes Engine (RKE) | v1.27.x 1.28.x 1.29.x 1.30.x 1.31.x 1.32.x 1.33.x 1.34.x 1.35.x 1.36.x | v1.28.x 1.29.x 1.30.x 1.31.x 1.32.x 1.33.x 1.34.x 1.35.x 1.36.x | 1.31.x 1.32.x 1.33.x 1.34.x 1.35.x 1.36.x | 1.33.x 1.34.x 1.35.x 1.36.x |
| Cloud Service Mesh | 1.22.x (2) | 1.22.x (2) | 1.22.x (2) | 1.22.x (2) |
| JDK | JDK 11 | JDK 11 | JDK 11 | JDK 17 |
| cert-manager | 1.15.x (8) 1.16.x (8) 1.17.x (8) 1.20.x (9) 1.21.x (9) | 1.16.x (8) 1.17.x (8) 1.20.x (9) 1.21.x (9) | 1.16.x (8) 1.17.x (8) 1.18.x (9) 1.19.x (9) 1.20.x (9) 1.21.x (9) | 1.17.x (8) 1.18.x (9) 1.19.x (9) 1.20.x (9) 1.21.x (9) |
| Cassandra | 4.0 | 4.0 | 4.0 | 4.0 |
| Kubernetes | 1.28.x 1.29.x 1.30.x 1.31.x 1.32.x 1.33.x 1.34.x 1.35.x 1.36.x | 1.29.x 1.30.x 1.31.x 1.32.x 1.33.x 1.34.x 1.35.x 1.36.x | 1.30.x 1.31.x 1.32.x 1.33.x 1.34.x 1.35.x 1.36.x | 1.33.x 1.34.x 1.35.x 1.36.x |
| kubectl | 1.28.x 1.29.x 1.30.x 1.31.x 1.32.x 1.33.x 1.34.x 1.35.x 1.36.x | 1.29.x 1.30.x 1.31.x 1.32.x 1.33.x 1.34.x 1.35.x 1.36.x | 1.30.x 1.31.x 1.32.x 1.33.x 1.34.x 1.35.x 1.36.x | 1.33.x 1.34.x 1.35.x 1.36.x |
| Helm | 3.14.2 through 3.x.x | 3.14.2 through 3.x.x | 3.17.0 through 3.x.x | 3.17.0 through 3.x.x |
| Secret Store CSI driver | 1.4.6+ | 1.4.6+ | 1.4.6+ | 1.4.6+ |
| Vault | 1.17.2 | 1.17.2 | 1.17.2 | 1.19.0+ |

### Footnotes

| # | Text |
|---|---|
| (1) | The official EOL dates for Apigee hybrid versions 1.13 and older have been reached. Regular monthly patches are no longer available. These releases are no longer officially supported except for customers with explicit and official exceptions for continued support. Other customers must upgrade. |
| (2) | Cloud Service Mesh is automatically installed with Apigee hybrid 1.9 and newer. |
| (3) | Vault is not certified on Google Distributed Cloud for VMware. |
| (4) | Support available with Apigee hybrid version 1.10.5 and newer. |
| (5) | Support available with Apigee hybrid version 1.11.2 and newer. |
| (6) | Support available with Apigee hybrid version 1.12.1 and newer. |
| (7) | Apigee hybrid is tested and certified on OpenShift using the Kubernetes version bundled with each specific OCP version. |
| (8) | Some versions of cert-manager have an issue where the webhook TLS server may fail to automatically renew its CA certificate. To avoid this, use the versions in the next table. |
| (9) | cert-manager release 1.18 introduces a change to the default private key rotation policy that may cause traffic interruptions. See Known Issue 465834046 for a workaround. |
| (10) | Support for OpenShift 4.19, 4.20, 4.21, & 4.22 available with Apigee hybrid version 1.15.2 and newer. |
| (11) | Support for OpenShift 4.19, 4.20, 4.21, & 4.22 available with Apigee hybrid version 1.14.4 and newer. |

### cert-manager versions recommended by footnote (8)

| Hybrid version | Use cert-manager versions |
|---|---|
| v1.13 (EOL, not supported) | 1.15.3+ |
| v1.14 | 1.15.3+, 1.16.0+, 1.17.2+, 1.20.4+, or 1.21.3+. See Known Issue 465834046 for cert-manager releases 1.18 and later. |
| v1.15 | 1.16.0+, 1.17.2+, 1.20.4+, or 1.21.3+. See Known Issue 465834046 for cert-manager releases 1.18 and later. |
| v1.16 | 1.16.0+, 1.17.2+, 1.18.0+, 1.19.0+, 1.20.4+, or 1.21.3+. See Known Issue 465834046 for cert-manager releases 1.18 and later. |
| v1.17 | 1.17.2+, 1.18.0+, 1.19.0+, 1.20.4+, or 1.21.3+. See Known Issue 465834046 for cert-manager releases 1.18 and later. |

### Supported Apigee hybrid versions

Support follows the Runtime plane version support policy: Apigee hybrid minor versions are supported for at most 12 months from their original release.

| Version | Release date | Scheduled EOL date |
|---|---|---|
| 1.17 | 2026-09-14 | - |
| 1.16 | 2025-12-19 | - |
| 1.15 | 2025-06-04 | 2027-09-14 |
| 1.14 | 2024-12-16 | 2026-12-19 |

The scheduled EOL dates in this table (1.15: about 27 months, 1.14: about 24 months after release), and the EOL date of 1.13 below (about 16 months after release), are later than the 12 months of the policy text above; see Notes.

### Unsupported versions (EOL)

If you are on an unsupported version of Apigee hybrid, then you must upgrade to a supported version (see "Upgrading Apigee hybrid").

| Version | Release date | EOL date |
|---|---|---|
| 1.13 | 2024-08-23 | 2025-12-19 |
| 1.12 | 2024-04-17 | 2025-05-01 |
| 1.11 | 2023-11-17 | 2025-04-16 |
| 1.10 | 2023-06-30 | 2024-06-30 |
| 1.9 | 2023-02-01 | 2024-02-01 |
| 1.8 | 2022-08-17 | 2023-08-17 |
| 1.7 | 2022-04-18 | 2023-04-18 |
| 1.6 | 2021-09-13 | 2022-09-13 |
| 1.5 | 2021-06-18 | 2022-06-18 |
| 1.4 | 2020-12-17 | 2021-09-17 |
| 1.3 | 2020-07-30 | 2021-04-30 |
| 1.2 | 2020-04-30 | 2021-01-30 |
| 1.1 | 2020-01-27 | 2020-10-27 |

## Notes

- Hybrid installations are not currently supported on Autopilot clusters.
- At the time of release, Apigee hybrid was compatible with the platform versions in the table. Over time these versions reach an EOL date and are no longer supported; it is your responsibility to ensure that you are using a supported version.
- For versions 1.13 to 1.8 the source states: "Apigee hybrid v1.13 is EOL and no longer supported except for customers with explicit and official exceptions for continued support. Other customers must upgrade. Regular monthly patches for 1.13.x are no longer released." (the same sentence, with the version number changed, appears for 1.12, 1.11, 1.10, 1.9 and 1.8).
- Release numbers are `major.minor.patch` (for example Apigee hybrid v`1.15.11`). A major release may contain new features, cumulative bug fixes, security vulnerability mitigation, configuration changes, and infrastructure/architecture changes; a minor release may contain existing feature enhancements, cumulative bug fixes, and security vulnerability mitigation; a patch release may contain bug fixes and targeted minor security vulnerability mitigation. Releases that have reached the EOL dates are no longer supported.
- Omitted for size: the source's "Unsupported versions" platform matrix (hybrid 1.6 to 1.13 columns) and the per-patch release history table (patch numbers, dates and release-notes links for 1.17 down to 1.0). They are on the official page.
- Source inconsistency: this table lists cert-manager 1.17.x as the lowest version for hybrid 1.17, while the cert-manager install step for v1.17 says "Apigee recommends using cert-manager versions 1.16.3+ or 1.17.2+" (see [install-cert-manager.md](./install-cert-manager.md)). The table's footnote (8) list for v1.17 starts at 1.17.2+.
- Distance line: Google Distributed Cloud (software only) and GKE cluster creation are in `gcp-gke`; this page only gives the Apigee compatibility matrix.
- Source inconsistency: the page says "Apigee hybrid minor versions are supported for at most 12 months from their original release", while its tables give 1.15 (released 2025-06-04) a scheduled EOL date of 2027-09-14, 1.14 (2024-12-16) 2026-12-19, and 1.13 (2024-08-23) an EOL date of 2025-12-19. The source does not explain the difference; both are kept as written.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/supported-platforms (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-cert-manager (retrieved 2026-11-30)

## Related

- [what-is-hybrid.md](./what-is-hybrid.md)
- [prerequisites.md](./prerequisites.md)
- [install-cert-manager.md](./install-cert-manager.md)
- Upgrading Apigee hybrid (official): https://docs.cloud.google.com/apigee/docs/hybrid/latest/upgrade
