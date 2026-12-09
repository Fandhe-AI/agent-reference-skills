---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3LensHelperFilesCLI.html
---

# Helper files for using Amazon S3 Storage Lens

## Signature / Usage

Use the following JSON files and its key inputs for your examples.

### S3 Storage Lens example configuration in JSON

**Example `config.json`**
The `config.json` file contains the details of a S3 Storage Lens Organizations-level *advanced metrics and recommendations* configuration. To use the following example, replace the `{{user input placeholders}}` with your own information.
Additional charges apply for advanced metrics and recommendations. For more information, see [advanced metrics and recommendations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_basics_metrics_recommendations.html#storage_lens_basics_metrics_selection).

Adapted (not in the official docs): the `Exclude.Buckets` attribute was removed from this Organizations-level example because it is not supported for AWS Organizations-level configurations; the `S3BucketDestination.Arn` value is a single-line ARN.

```json
{
  "Id": "{{SampleS3StorageLensConfiguration}}", //Use this property to identify your S3 Storage Lens configuration.
  "AwsOrg": { //Use this property when enabling S3 Storage Lens for AWS Organizations.
    "Arn": "arn:aws:organizations::{{123456789012}}:organization/{{o-abcdefgh}}"
  },
  "AccountLevel": {
    "ActivityMetrics": {
      "IsEnabled":{{true}}
    },
    "AdvancedCostOptimizationMetrics": {
      "IsEnabled":{{true}}
    },
    "AdvancedDataProtectionMetrics": {
      "IsEnabled":{{true}}
    },
    "DetailedStatusCodesMetrics": {
      "IsEnabled":{{true}}
    },
    "BucketLevel": {
      "ActivityMetrics": {
        "IsEnabled":{{true}}
      },
      "AdvancedDataProtectionMetrics": {
      "IsEnabled":{{true}}
      },
      "AdvancedCostOptimizationMetrics": {
        "IsEnabled":{{true}}
      },
      "DetailedStatusCodesMetrics": {
        "IsEnabled":{{true}}
      },
      "PrefixLevel":{
        "StorageMetrics":{
          "IsEnabled":{{true}},
          "SelectionCriteria":{
            "MaxDepth":{{5}},
            "MinStorageBytesPercentage":{{1.25}},
            "Delimiter":"{{/}}"
          }
        }
      }
    }
  },
  "IntAccessTiers": {
    "IsEnabled": {{true}}
  },
  "PrefixDelimiter": "/", //Required for AWS Billing and Cost Management publishing; the delimiter must be "/".
  "CostAndUsageReportsPublish": { //Enables AWS Billing and Cost Management publishing of prefix-level metrics for split cost allocation data.
    "PrefixLevel": {
      "IsEnabled":{{true}},
      "SelectionCriteria": { //Omit SelectionCriteria to use the default range (MinDepth 1, MaxDepth 3).
        "MinDepth":{{1}},
        "MaxDepth":{{3}}
      }
    }
  },
  "Exclude": { //Replace with "Include" if you prefer to include Regions.
    "Regions": [
      "{{eu-west-1}}"
    ]
  },
  "IsEnabled": true, //Whether the configuration is enabled
  "DataExport": { //Details about the metrics export
    "S3BucketDestination": {
      "OutputSchemaVersion": "{{V_1}}",
      "Format": "{{CSV}}", //You can add "Parquet" if you prefer.
      "AccountId": "{{111122223333}}",
      "Arn": "arn:aws:s3:::{{amzn-s3-demo-destination-bucket}}", // The destination bucket for your metrics export must be in the same Region as your S3 Storage Lens configuration. 
      "Prefix": "{{prefix-for-your-export-destination}}",
      "Encryption": {
        "SSES3": {}
      }
    },
    "CloudWatchMetrics": {
      "IsEnabled": {{true}}
    }
  }
}
```

### S3 Storage Lens example configuration with Storage Lens groups in JSON

**Example `config.json`**

The `config.json` file contains the details that you want to apply to your Storage Lens configuration when using Storage Lens groups. To use the example, replace the `{{user input placeholders}}` with your own information.

To attach all Storage Lens groups to your dashboard, update your Storage Lens configuration with the following syntax:

```json
{
  "Id": "ExampleS3StorageLensConfiguration",
  "AccountLevel": {
    "ActivityMetrics": {
      "IsEnabled":{{true}}
    },
    "AdvancedCostOptimizationMetrics": {
      "IsEnabled":{{true}}
    },
    "AdvancedDataProtectionMetrics": {
      "IsEnabled":{{true}}
    },
    "BucketLevel": {
      "ActivityMetrics": {
        "IsEnabled":{{true}}
      }
    },
    "StorageLensGroupLevel": {}
  },
  "IntAccessTiers": {
    "IsEnabled": {{true}}
  },
  "IsEnabled": {{true}}
}
```

To include only two Storage Lens groups in your Storage Lens dashboard configuration ({{slg-1}} and {{slg-2}}), use the following syntax:

Adapted (not in the official docs): both Storage Lens group ARNs use the dashboard-owning account ID, because Storage Lens groups must be in the same account and home Region as the dashboard.

```json
{
  "Id": "{{ExampleS3StorageLensConfiguration}}",
  "AccountLevel": {
    "ActivityMetrics": {
      "IsEnabled":{{true}}
    },
    "AdvancedCostOptimizationMetrics": {
      "IsEnabled":{{true}}
    },
    "AdvancedDataProtectionMetrics": {
      "IsEnabled":{{true}}
    },
    "BucketLevel": {
      "ActivityMetrics": {
        "IsEnabled":{{true}}
      }
    },
    "StorageLensGroupLevel": {
      "SelectionCriteria": {
        "Include": [
          "arn:aws:s3:{{us-east-1}}:{{111122223333}}:storage-lens-group/{{slg-1}}",
          "arn:aws:s3:{{us-east-1}}:{{111122223333}}:storage-lens-group/{{slg-2}}"
        ]
      }
    }
  },
  "IntAccessTiers": {
    "IsEnabled": {{true}}
  },
  "IsEnabled": {{true}}
}
```

To exclude only certain Storage Lens groups from being attached to your dashboard configuration, use the following syntax:

Adapted (not in the official docs): both Storage Lens group ARNs use the dashboard-owning account ID, because Storage Lens groups must be in the same account and home Region as the dashboard.

```json
{
  "Id": "{{ExampleS3StorageLensConfiguration}}",
  "AccountLevel": {
    "ActivityMetrics": {
      "IsEnabled":{{true}}
    },
    "AdvancedCostOptimizationMetrics": {
      "IsEnabled":{{true}}
    },
    "AdvancedDataProtectionMetrics": {
      "IsEnabled":{{true}}
    },
    "BucketLevel": {
      "ActivityMetrics": {
        "IsEnabled":{{true}}
      }
    },
    "StorageLensGroupLevel": {
      "SelectionCriteria": {
        "Exclude": [
          "arn:aws:s3:{{us-east-1}}:{{111122223333}}:storage-lens-group/{{slg-1}}",
          "arn:aws:s3:{{us-east-1}}:{{111122223333}}:storage-lens-group/{{slg-2}}"
        ]
      }
    }
  },
  "IntAccessTiers": {
    "IsEnabled": {{true}}
  },
  "IsEnabled": {{true}}
}
```

### S3 Storage Lens example tags configuration in JSON

**Example `tags.json`**
The `tags.json` file contains the tags that you want to apply to your S3 Storage Lens configuration. To use this example, replace the `{{user input placeholders}}` with your own information.

```json
[
    {
        "Key": "{{key1}}",
        "Value": "{{value1}}"
    },
    {
        "Key": "{{key2}}",
        "Value": "{{value2}}"
    }
]
```

### S3 Storage Lens example configuration IAM permissions

**Example `permissions.json` – Specific dashboard name**
This example policy shows an S3 Storage Lens IAM `permissions.json` file with a specific dashboard name specified. Replace {{`value1`}}, `{{us-east-1}}`, `{{your-dashboard-name}}`, and `{{example-account-id}}` with your own values.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "s3:GetStorageLensConfiguration",
                "s3:DeleteStorageLensConfiguration",
                "s3:PutStorageLensConfiguration"
            ],
            "Condition": {
                "StringEquals": {
                    "aws:ResourceTag/key1": "{{value1}}"
                }
            },
            "Resource": "arn:aws:s3:{{us-east-1}}:{{111122223333}}:storage-lens/{{your-dashboard-name}}"
        }
    ]
}
```

**Example `permissions.json` – No specific dashboard name**
This example policy shows an S3 Storage Lens IAM `permissions.json` file without a specific dashboard name specified. Replace {{`value1`}}, `{{us-east-1}}`, and `{{example-account-id}}` with your own values.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "s3:GetStorageLensConfiguration",
                "s3:DeleteStorageLensConfiguration",
                "s3:PutStorageLensConfiguration"
            ],
            "Condition": {
                "StringEquals": {
                    "aws:ResourceTag/key1": "{{value1}}"
                }
            },
            "Resource": "arn:aws:s3:{{us-east-1}}:{{111122223333}}:storage-lens/*"
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3LensHelperFilesCLI.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3LensHelperFilesCLI.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Corrected from the official docs: the `S3BucketDestination.Arn` value was split across lines with a doubled placeholder; it is a single-line ARN `arn:aws:s3:::{{amzn-s3-demo-destination-bucket}}` (S3 bucket ARN format).
- Corrected from the official docs: the Organizations-level example `config.json` contained `Exclude.Buckets`, which the official comment itself says is not supported for AWS Organizations-level configurations; it was removed. `Buckets` can only be used in account-level configurations.
- Corrected from the official docs: the Include and Exclude examples listed Storage Lens group ARNs from two different accounts (`111122223333` and `444455556666`); both ARNs now use the dashboard-owning account `{{111122223333}}`, since a Storage Lens group must be in the same account and home Region as the dashboard.
- Caution: the example `config.json` files contain `//` comments and `{{...}}` placeholders and are not valid JSON as written; remove the comments and replace the placeholders with your own values before use.

## Related

- [README](./README.md)
- [Create an Amazon S3 Storage Lens dashboard](./storage-lens-creating-dashboard.md)
- [Update an Amazon S3 Storage Lens dashboard](./storage-lens-editing.md)
- [List Amazon S3 Storage Lens dashboards](./storage-lens-list-dashboard.md)
