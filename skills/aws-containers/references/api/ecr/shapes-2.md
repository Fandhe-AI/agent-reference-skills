---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ecr/service/2015-09-21/ecr-2015-09-21.json
---

# Amazon Elastic Container Registry data types (ecr) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `ecr`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ecr/service/2015-09-21/ecr-2015-09-21.json#L6917-L6954 (shape `ImageScanFindings`, lines 6917-6954 of the model file, verbatim):

```json
    "com.amazonaws.ecr#ImageScanFindings": {
      "type": "structure",
      "members": {
        "imageScanCompletedAt": {
          "target": "com.amazonaws.ecr#ScanTimestamp",
          "traits": {
            "smithy.api#documentation": "<p>The time of the last completed image scan.</p>"
          }
        },
        "vulnerabilitySourceUpdatedAt": {
          "target": "com.amazonaws.ecr#VulnerabilitySourceUpdateTimestamp",
          "traits": {
            "smithy.api#documentation": "<p>The time when the vulnerability data was last scanned.</p>"
          }
        },
        "findingSeverityCounts": {
          "target": "com.amazonaws.ecr#FindingSeverityCounts",
          "traits": {
            "smithy.api#documentation": "<p>The image vulnerability counts, sorted by severity.</p>"
          }
        },
        "findings": {
          "target": "com.amazonaws.ecr#ImageScanFindingList",
          "traits": {
            "smithy.api#documentation": "<p>The findings from the image scan.</p>"
          }
        },
        "enhancedFindings": {
          "target": "com.amazonaws.ecr#EnhancedImageScanFindingList",
          "traits": {
            "smithy.api#documentation": "<p>Details about the enhanced scan findings from Amazon Inspector.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The details of an image scan.</p>"
      }
    },
```

## Options / Props

### EnhancedImageScanFinding

- Kind: structure
- The details of an enhanced image scan. This is returned when enhanced scanning is enabled for your private registry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `awsAccountId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID associated with the image. |
| `description` | string | no |  | The description of the finding. |
| `findingArn` | string | no |  | The Amazon Resource Number (ARN) of the finding. |
| `firstObservedAt` | timestamp | no |  | The date and time that the finding was first observed. |
| `lastObservedAt` | timestamp | no |  | The date and time that the finding was last observed. |
| `packageVulnerabilityDetails` | [PackageVulnerabilityDetails](shapes-2.md#packagevulnerabilitydetails) | no |  | An object that contains the details of a package vulnerability finding. |
| `remediation` | [Remediation](shapes-1.md#remediation) | no |  | An object that contains the details about how to remediate a finding. |
| `resources` | list<[Resource](shapes-1.md#resource)> | no |  | Contains information on the resources involved in a finding. |
| `score` | double | no | model default `0` | The Amazon Inspector score given to the finding. |
| `scoreDetails` | [ScoreDetails](shapes-1.md#scoredetails) | no |  | An object that contains details of the Amazon Inspector score. |
| `severity` | string | no |  | The severity of the finding. |
| `status` | string | no |  | The status of the finding. |
| `title` | string | no |  | The title of the finding. |
| `type` | string | no |  | The type of the finding. |
| `updatedAt` | timestamp | no |  | The date and time the finding was last updated at. |
| `fixAvailable` | string | no |  | Details on whether a fix is available through a version update. This value can be `YES`, `NO`, or `PARTIAL`. A `PARTIAL` fix means that some, but not all, of the packages identified in the finding have fixes available through updated versions. |
| `exploitAvailable` | string | no |  | If a finding discovered in your environment has an exploit available. |

### ImageScanFindings

- Kind: structure
- The details of an image scan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `imageScanCompletedAt` | timestamp | no |  | The time of the last completed image scan. |
| `vulnerabilitySourceUpdatedAt` | timestamp | no |  | The time when the vulnerability data was last scanned. |
| `findingSeverityCounts` | map<[FindingSeverity](shapes-1.md#findingseverity), integer> | no |  | The image vulnerability counts, sorted by severity. |
| `findings` | list<[ImageScanFinding](shapes-1.md#imagescanfinding)> | no |  | The findings from the image scan. |
| `enhancedFindings` | list<[EnhancedImageScanFinding](shapes-2.md#enhancedimagescanfinding)> | no |  | Details about the enhanced scan findings from Amazon Inspector. |

### PackageVulnerabilityDetails

- Kind: structure
- Information about a package vulnerability finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cvss` | list<[CvssScore](shapes-1.md#cvssscore)> | no |  | An object that contains details about the CVSS score of a finding. |
| `referenceUrls` | list<string> | no |  | One or more URLs that contain details about this vulnerability type. |
| `relatedVulnerabilities` | list<string> | no |  | One or more vulnerabilities related to the one identified in this finding. |
| `source` | string | no |  | The source of the vulnerability information. |
| `sourceUrl` | string | no |  | A URL to the source of the vulnerability information. |
| `vendorCreatedAt` | timestamp | no |  | The date and time that this vulnerability was first added to the vendor's database. |
| `vendorSeverity` | string | no |  | The severity the vendor has given to this vulnerability type. |
| `vendorUpdatedAt` | timestamp | no |  | The date and time the vendor last updated this vulnerability in their database. |
| `vulnerabilityId` | string | no |  | The ID given to this vulnerability. |
| `vulnerablePackages` | list<[VulnerablePackage](shapes-1.md#vulnerablepackage)> | no |  | The packages impacted by this vulnerability. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ecr/service/2015-09-21/ecr-2015-09-21.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
