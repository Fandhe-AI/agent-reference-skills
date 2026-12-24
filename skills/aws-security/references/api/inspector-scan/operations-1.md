---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/inspector-scan/service/2023-08-08/inspector-scan-2023-08-08.json
---

# Inspector Scan operations (inspector-scan)

## Signature / Usage

Operations of `inspector-scan` (sdkId `Inspector Scan`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `ScanSbom`

- Scans a provided CycloneDX 1.5 SBOM and reports on any discovered vulnerabilities. You can generate compatible SBOMs for resources using the [Amazon Inspector SBOM generator](https://docs.aws.amazon.com/inspector/latest/user/sbom-generator.html).<br>The output of this action reports NVD and CVSS scores when NVD and CVSS scores are available. Because the output reports both scores, you might notice a discrepency between them. However, you can triage the severity of either score depending on your chosen vendor.<br>Note:<br>This action supports a maximum of 5,000 components per request and supports a maximum response size of 10MB (compressed or uncompressed).<br>For information about the operating systems this API supports, see [Supported operating systems: Amazon Inspector Scans](https://docs.aws.amazon.com/inspector/latest/user/supported.html#supported-os) in the Amazon Inspector User Guide.
- HTTP: `POST /scan/sbom` (success 200)
- CLI: `aws inspector-scan scan-sbom`
- boto3: `scan_sbom` (client `inspector-scan`)
- IAM actions: `inspector-scan:ScanSbom`
- Idempotent

Request (`ScanSbomRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `sbom` | document | body | yes |  | The JSON file for the SBOM you want to scan. The SBOM must be in CycloneDX 1.5 format. This format limits you to passing 5000 components before throwing a `ValidException` error. |
| `outputFormat` | [OutputFormat](shapes-1.md#outputformat) | body | no |  | The output format for the vulnerability report. |
| `truncated` | boolean | body | no |  | Specifies whether to return only the ID and affected components for each vulnerability. The default is `false`. |
| `scanDuplicates` | boolean | body | no |  | Specifies whether to scan components that the SBOM identifies as duplicates. If `true`, the scan includes them. If `false` or not set, the scan skips them. |
| `useVendorAdvisories` | boolean | body | no |  | Specifies whether to return vendor advisory IDs as vulnerabilities when available. Currently supported for Amazon Linux 2023 only. The default is `false`. |

Response (`ScanSbomResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `sbom` | document | body |  | The vulnerability report for the scanned SBOM. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ScanSbom`, lines 953-1118 of the model file, verbatim): Sample ScanSbom Call

```json
          {
            "title": "Sample ScanSbom Call",
            "input": {
              "outputFormat": "CYCLONE_DX_1_5",
              "sbom": {
                "bomFormat": "CycloneDX",
                "specVersion": "1.5",
                "components": [
                  {
                    "type": "library",
                    "name": "log4j-core",
                    "purl": "pkg:maven/org.apache.logging.log4j/log4j-core@2.17.0"
                  }
                ]
              }
            },
            "output": {
              "sbom": {
                "specVersion": "1.5",
                "metadata": {
                  "tools": [
                    {
                      "vendor": "Amazon Inspector",
                      "name": "CycloneDX SBOM API",
                      "version": "9f8c30ff+20b2305b"
                    }
                  ],
                  "properties": [
                    {
                      "name": "amazon:inspector:sbom_scanner:critical_vulnerabilities",
                      "value": "0"
                    },
                    {
                      "name": "amazon:inspector:sbom_scanner:high_vulnerabilities",
                      "value": "0"
                    },
                    {
                      "name": "amazon:inspector:sbom_scanner:medium_vulnerabilities",
                      "value": "1"
                    },
                    {
                      "name": "amazon:inspector:sbom_scanner:low_vulnerabilities",
                      "value": "0"
                    }
                  ],
                  "timestamp": "2023-11-16T02:55:34.355Z"
                },
                "components": [
                  {
                    "bom-ref": "comp-1",
                    "name": "log4j-core",
                    "purl": "pkg:maven/org.apache.logging.log4j/log4j-core@2.17.0",
                    "type": "library"
                  }
                ],
                "serialNumber": "urn:uuid:26de5e0a-deb4-4b38-a208-7d19c1832e8c",
                "bomFormat": "CycloneDX",
                "vulnerabilities": [
                  {
                    "advisories": [
                      {
                        "url": "https://www.oracle.com/security-alerts/cpujan2022.html"
                      },
                      {
                        "url": "https://lists.debian.org/debian-lts-announce/2021/12/msg00036.html"
                      },
                      {
                        "url": "https://cert-portal.siemens.com/productcert/pdf/ssa-784507.pdf"
                      },
                      {
                        "url": "https://lists.apache.org/thread/s1o5vlo78ypqxnzn6p8zf6t9shtq5143"
                      },
                      {
                        "url": "https://lists.fedoraproject.org/archives/list/package-announce@lists.fedoraproject.org/message/EVV25FXL4FU5X6X5BSL7RLQ7T6F65MRA/"
                      },
                      {
                        "url": "https://www.oracle.com/security-alerts/cpuapr2022.html"
                      },
                      {
                        "url": "https://www.oracle.com/security-alerts/cpujul2022.html"
                      },
                      {
                        "url": "https://tools.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-apache-log4j-qRuKNEbd"
                      },
                      {
                        "url": "https://lists.fedoraproject.org/archives/list/package-announce@lists.fedoraproject.org/message/T57MPJUW3MA6QGWZRTMCHHMMPQNVKGFC/"
                      },
                      {
                        "url": "https://issues.apache.org/jira/browse/LOG4J2-3293"
                      }
                    ],
                    "bom-ref": "vuln-1",
                    "references": [
                      {
                        "id": "GHSA-8489-44mv-ggj8",
                        "source": {
                          "name": "GITHUB_SEC",
                          "url": "https://github.com/advisories"
                        }
                      },
                      {
                        "id": "SNYK-JAVA-ORGAPACHELOGGINGLOG4J-2327339",
                        "source": {
                          "name": "SNYK",
                          "url": "https://security.snyk.io/vuln"
                        }
                      }
                    ],
                    "ratings": [
                      {
                        "severity": "medium",
                        "score": 6.5,
                        "method": "CVSSv31",
                        "vector": "CVSS:3.1/AV:N/AC:H/PR:H/UI:N/S:U/C:H/I:H/A:H",
                        "source": {
                          "name": "NVD",
                          "url": "https://nvd.nist.gov/vuln/detail/CVE-2021-44832"
                        }
                      },
                      {
                        "severity": "none",
                        "score": 0.02686,
                        "method": "other",
                        "vector": "model:v2023.03.01,date:2023-11-15T00:00:00+0000",
                        "source": {
                          "name": "EPSS",
                          "url": "https://www.first.org/epss/"
                        }
                      }
                    ],
                    "created": "2021-12-28T20:15:08Z",
                    "description": "Apache Log4j2 versions 2.0-beta7 through 2.17.0 (excluding security fix releases 2.3.2 and 2.12.4) are vulnerable to a remote code execution (RCE) attack when a configuration uses a JDBC Appender with a JNDI LDAP data source URI when an attacker has control of the target LDAP server. This issue is fixed by limiting JNDI data source names to the java protocol in Log4j2 versions 2.17.1, 2.12.4, and 2.3.2.",
                    "affects": [
                      {
                        "ref": "comp-1"
                      }
                    ],
                    "id": "CVE-2021-44832",
                    "source": {
                      "name": "NVD",
                      "url": "https://nvd.nist.gov/vuln/detail/CVE-2021-44832"
                    },
                    "cwes": [
                      20,
                      74
                    ],
                    "updated": "2023-11-07T03:39:43Z",
                    "properties": [
                      {
                        "name": "amazon:inspector:sbom_scanner:exploit_available",
                        "value": "true"
                      },
                      {
                        "name": "amazon:inspector:sbom_scanner:exploit_last_seen_in_public",
                        "value": "2023-01-02T00:00:00Z"
                      },
                      {
                        "name": "amazon:inspector:sbom_scanner:fixed_version:comp-1",
                        "value": "2.17.1"
                      }
                    ]
                  }
                ]
              }
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/inspector-scan/service/2023-08-08/inspector-scan-2023-08-08.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_inspector-scan.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/inspector-scan/2023-08-08/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/inspector-scan/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
