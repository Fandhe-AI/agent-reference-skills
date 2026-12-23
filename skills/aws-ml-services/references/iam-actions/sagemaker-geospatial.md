---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sagemaker-geospatial.html
---

# Amazon SageMaker geospatial capabilities IAM actions, resources and condition keys (`sagemaker-geospatial`)

## Signature / Usage

Use `sagemaker-geospatial:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `sagemaker-geospatial` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/sagemaker/latest/dg/sagemaker-roles-start-vej-perms.html (lines 13-36 of its Markdown twin https://docs.aws.amazon.com/sagemaker/latest/dg/sagemaker-roles-start-vej-perms.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "s3:AbortMultipartUpload",
                "s3:PutObject",
                "s3:GetObject",
                "s3:ListBucketMultipartUploads"
            ],
            "Resource": [
                "arn:aws:s3:::*SageMaker*",
                "arn:aws:s3:::*Sagemaker*",
                "arn:aws:s3:::*sagemaker*"
            ]
        },
        {
        "Effect": "Allow",
        "Action": "sagemaker-geospatial:GetVectorEnrichmentJob",
        "Resource":  "arn:aws:sagemaker-geospatial:*:*:vector-enrichment-job/*"
        }
    ]
    }
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `sagemaker-geospatial:DeleteEarthObservationJob` | Grants permission to the DeleteEarthObservationJob operation which deletes an existing earth observation job | Write | EarthObservationJob\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-geospatial:DeleteVectorEnrichmentJob` | Grants permission to the DeleteVectorEnrichmentJob operation which deletes an existing vector enrichment job | Write | VectorEnrichmentJob\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-geospatial:ExportEarthObservationJob` | Grants permission to copy results of an earth observation job to an S3 location | Write | EarthObservationJob\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-geospatial:ExportVectorEnrichmentJob` | Grants permission to copy results of an VectorEnrichmentJob to an S3 location | Write | VectorEnrichmentJob\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-geospatial:GetEarthObservationJob` | Grants permission to return details about the earth observation job | Read | EarthObservationJob\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-geospatial:GetRasterDataCollection` | Grants permission to return details about the raster data collection | Read | RasterDataCollection\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-geospatial:GetTile` | Grants permission to get the tile of an earth observation job | Read | EarthObservationJob\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-geospatial:GetVectorEnrichmentJob` | Grants permission to return details about the vector enrichment job | Read | VectorEnrichmentJob\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-geospatial:ListEarthObservationJobs` | Grants permission to return an array of earth observation jobs associated with the current account | List | not listed | not listed |
| `sagemaker-geospatial:ListRasterDataCollections` | Grants permission to return an array of aster data collections associated with the given model name | List | not listed | not listed |
| `sagemaker-geospatial:ListTagsForResource` | Grants permission to lists tag for an SageMaker Geospatial resource | List | EarthObservationJob, RasterDataCollection, VectorEnrichmentJob | `aws:ResourceTag/${TagKey}` |
| `sagemaker-geospatial:ListVectorEnrichmentJobs` | Grants permission to return an array of vector enrichment jobs associated with the current account | List | not listed | not listed |
| `sagemaker-geospatial:SearchRasterDataCollection` | Grants permission to query raster data collections | Read | not listed | not listed |
| `sagemaker-geospatial:StartEarthObservationJob` | Grants permission to the StartEarthObservationJob operation which starts a new earth observation job to your account | Write | EarthObservationJob\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `sagemaker-geospatial:StartVectorEnrichmentJob` | Grants permission to the StartVectorEnrichmentJob operation which starts a new vector enrichment job to your account | Write | VectorEnrichmentJob\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `sagemaker-geospatial:StopEarthObservationJob` | Grants permission to the StopEarthObservationJob operation which stops an existing earth observation job | Write | EarthObservationJob\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-geospatial:StopVectorEnrichmentJob` | Grants permission to the StopVectorEnrichmentJob operation which stops an existing vector enrichment job | Write | VectorEnrichmentJob\* | `aws:ResourceTag/${TagKey}` |
| `sagemaker-geospatial:TagResource` | Grants permission to tag an SageMaker Geospatial resource | Tagging, Write | EarthObservationJob, RasterDataCollection, VectorEnrichmentJob | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `sagemaker-geospatial:UntagResource` | Grants permission to untag an SageMaker Geospatial resource | Tagging, Write | EarthObservationJob, RasterDataCollection, VectorEnrichmentJob | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `EarthObservationJob` | `arn:${Partition}:sagemaker-geospatial:${Region}:${Account}:earth-observation-job/${JobID}` | `aws:ResourceTag/${TagKey}` |
| `RasterDataCollection` | `arn:${Partition}:sagemaker-geospatial:${Region}:${Account}:raster-data-collection/${CollectionID}` | `aws:ResourceTag/${TagKey}` |
| `VectorEnrichmentJob` | `arn:${Partition}:sagemaker-geospatial:${Region}:${Account}:vector-enrichment-job/${JobID}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the presence of tag keys in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `DeleteEarthObservationJob` | not listed | `sagemaker-geospatial:DeleteEarthObservationJob` |
| `DeleteVectorEnrichmentJob` | not listed | `sagemaker-geospatial:DeleteVectorEnrichmentJob` |
| `ExportEarthObservationJob` | not listed | `sagemaker-geospatial:ExportEarthObservationJob`, `iam:PassRole` |
| `ExportVectorEnrichmentJob` | not listed | `sagemaker-geospatial:ExportVectorEnrichmentJob`, `iam:PassRole` |
| `GetEarthObservationJob` | not listed | `sagemaker-geospatial:GetEarthObservationJob` |
| `GetRasterDataCollection` | not listed | `sagemaker-geospatial:GetRasterDataCollection` |
| `GetTile` | not listed | `sagemaker-geospatial:GetTile`, `iam:PassRole` |
| `GetVectorEnrichmentJob` | not listed | `sagemaker-geospatial:GetVectorEnrichmentJob` |
| `ListEarthObservationJobs` | not listed | `sagemaker-geospatial:ListEarthObservationJobs` |
| `ListRasterDataCollections` | not listed | `sagemaker-geospatial:ListRasterDataCollections` |
| `ListTagsForResource` | not listed | `sagemaker-geospatial:ListTagsForResource` |
| `ListVectorEnrichmentJobs` | not listed | `sagemaker-geospatial:ListVectorEnrichmentJobs` |
| `SearchRasterDataCollection` | not listed | `sagemaker-geospatial:SearchRasterDataCollection` |
| `StartEarthObservationJob` | not listed | `sagemaker-geospatial:StartEarthObservationJob`, `sagemaker-geospatial:TagResource`, `iam:PassRole` |
| `StartVectorEnrichmentJob` | not listed | `sagemaker-geospatial:StartVectorEnrichmentJob`, `sagemaker-geospatial:TagResource`, `iam:PassRole` |
| `StopEarthObservationJob` | not listed | `sagemaker-geospatial:StopEarthObservationJob` |
| `StopVectorEnrichmentJob` | not listed | `sagemaker-geospatial:StopVectorEnrichmentJob` |
| `TagResource` | not listed | `sagemaker-geospatial:TagResource` |
| `UntagResource` | not listed | `sagemaker-geospatial:UntagResource` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sagemaker-geospatial.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/sagemaker/latest/dg/sagemaker-roles-start-vej-perms.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/sagemaker/latest/dg/sagemaker-roles-start-vej-perms.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
