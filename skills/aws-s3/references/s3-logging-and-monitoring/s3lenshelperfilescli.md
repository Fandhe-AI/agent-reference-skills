---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3LensHelperFilesCLI.html
---

# Helper files for using Amazon S3 Storage Lens

## Signature / Usage

Use the following JSON files and its key inputs for your examples.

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
- Corrected from the official docs: the Include and Exclude examples listed Storage Lens group ARNs from two different accounts (`111122223333` and `444455556666`); both ARNs now use the dashboard-owning account `{{111122223333}}`, since a Storage Lens group must be in the same account and home Region as the dashboard.
- Omitted: the "S3 Storage Lens example configuration in JSON" section (the Organizations-level advanced metrics and recommendations `config.json` example and its introductory text), because the example contains `//` comments, so it is not valid JSON as written.
- The `permissions.json` examples grant `s3:PutStorageLensConfiguration` on a `storage-lens` ARN with an `aws:ResourceTag` condition, as in the official docs. The Service Authorization Reference (https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3.html, retrieved 2026-12-23) lists no resource type and no `aws:ResourceTag` condition key for this action, so these statements may not allow it; the examples are not changed.

## Related

- [README](./README.md)
- [Create an Amazon S3 Storage Lens dashboard](./storage-lens-creating-dashboard.md)
- [Update an Amazon S3 Storage Lens dashboard](./storage-lens-editing.md)
- [List Amazon S3 Storage Lens dashboards](./storage-lens-list-dashboard.md)
