---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/acm/service/2015-12-08/acm-2015-12-08.json
---

# AWS Certificate Manager operations (acm) (part 2/2)

## Signature / Usage

Operations of `acm` (sdkId `ACM`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `ListInventoryUsages`

- Lists the places where one certificate was observed in use, such as load balancers and Amazon CloudFront distributions. Returns one page of usages and the total number of usages. Usages are sorted by target, in ascending order. To read the next page, repeat the request with the NextToken from the previous response and the same CertificateIdentifier. A NextToken from a request for a different certificate returns ValidationException. The caller must be the organization's management account or its delegated administrator. If the caller's account is not in an organization, or the caller is neither of these accounts, the operation returns AccessDeniedException. The message names the unmet condition. The operation returns ResourceNotFoundException before the first PutInventoryConfiguration call. Until then, only the management account can call it; a delegated administrator receives AccessDeniedException. It also returns ResourceNotFoundException when the inventory has no certificate with the identifier.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.ListInventoryUsages`
- CLI: `aws acm list-inventory-usages`
- boto3: `list_inventory_usages` (client `acm`)
- IAM actions: `acm:ListInventoryUsages`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Usages`
- Read-only

Request (`ListInventoryUsagesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateIdentifier` | string | yes | length 1..64; pattern `^[a-z0-9]{1,64}$` | The identifier of the certificate whose usages to list, as SearchInventory returns it. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of usages to return, 1 to 100. Defaults to 25. |
| `NextToken` | string | no | length 1..2048 | The NextToken from the previous response, to read the next page. |

Response (`ListInventoryUsagesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Usages` | list<[InventoryUsage](shapes-2.md#inventoryusage)> | length ..100 | The usages on this page, sorted by target in ascending order. |
| `NextToken` | string |  | Pass this value as NextToken to read the next page. Absent on the last page. |
| `TotalCount` | long |  | How many usages the certificate has in total, not only on this page. Counted when each page is read, so it can change between pages if the inventory changes. |
| `TotalCountRelation` | [TotalCountRelation](shapes-2.md#totalcountrelation) |  | Whether TotalCount is exact or a lower bound. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `ListInventoryUsages`, lines 10694-10724 of the model file, verbatim): List where a certificate is used

```json
          {
            "title": "List where a certificate is used",
            "documentation": "The certificate is attached to an Application Load Balancer and an Amazon CloudFront distribution.",
            "input": {
              "CertificateIdentifier": "3f8a2c1d9b7e6f504a3c2b1d0e9f8a7b6c5d4e3f2a1b0c9d8e7f6a5b4c3d2e91",
              "MaxResults": 25
            },
            "output": {
              "Usages": [
                {
                  "CertificateIdentifier": "3f8a2c1d9b7e6f504a3c2b1d0e9f8a7b6c5d4e3f2a1b0c9d8e7f6a5b4c3d2e91",
                  "Target": {
                    "Arn": "arn:aws:cloudfront::111122223333:distribution/E2QWRUHAPOMQZL"
                  },
                  "LastObservedAt": 1793628000,
                  "AccountId": "111122223333"
                },
                {
                  "CertificateIdentifier": "3f8a2c1d9b7e6f504a3c2b1d0e9f8a7b6c5d4e3f2a1b0c9d8e7f6a5b4c3d2e91",
                  "Target": {
                    "Arn": "arn:aws:elasticloadbalancing:us-west-2:111122223333:loadbalancer/app/web-frontend/50dc6c495c0c9188"
                  },
                  "LastObservedAt": 1793628300,
                  "AccountId": "111122223333",
                  "Region": "us-west-2"
                }
              ],
              "TotalCount": 2,
              "TotalCountRelation": "EXACT"
            }
          },
```

Example from the model (`smithy.api#examples` of `ListInventoryUsages`, lines 10725-10737 of the model file, verbatim): List the usages of a certificate the inventory has not observed

```json
          {
            "title": "List the usages of a certificate the inventory has not observed",
            "documentation": "No certificate in the organization's inventory has this identifier.",
            "input": {
              "CertificateIdentifier": "9c1e4b7a2d5f8036e9b2c5f8a1d4e7b0c3f6a9d2e5b8c1f4a7d0e3b6c9f2a5d8"
            },
            "error": {
              "shapeId": "com.amazonaws.acm#ResourceNotFoundException",
              "content": {
                "message": "No certificate matches the identifier"
              }
            }
          }
```

### `ListTagsForCertificate`

- Lists the tags that have been applied to the ACM certificate. Use the certificate's Amazon Resource Name (ARN) to specify the certificate. To add a tag to an ACM certificate, use the AddTagsToCertificate action. To delete a tag, use the RemoveTagsFromCertificate action.<br>Note:<br>This action applies only to the `certificate` resource type. For all other ACM resource types, use ListTagsForResource instead.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.ListTagsForCertificate`
- CLI: `aws acm list-tags-for-certificate`
- boto3: `list_tags_for_certificate` (client `acm`)
- IAM actions: `acm:ListTagsForCertificate`

Request (`ListTagsForCertificateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateArn` | string | yes | length 20..2048; pattern `^arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | String that contains the ARN of the ACM certificate for which you want to list the tags. This must have the following form:<br>`arn:aws:acm:region:123456789012:certificate/12345678-1234-1234-1234-123456789012`<br>For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html). |

Response (`ListTagsForCertificateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-2.md#tag)> | length 1..50 | The key-value pairs that define the applied tags. |

Errors: [`InvalidArnException`](shapes-1.md#invalidarnexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListTagsForResource`

- Lists the tags associated with an ACM resource.<br>Note:<br>Use this action for all ACM resource types except the `certificate` resource type. For certificate resources, use ListTagsForCertificate instead.<br>To add one or more tags, use the TagResource action. To remove one or more tags, use the UntagResource action.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.ListTagsForResource`
- CLI: `aws acm list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `acm`)
- IAM actions: `acm:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 20..2048; pattern `^arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The ARN of the ACM resource for which to list tags. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-2.md#tag)> | length 1..50 | The tags associated with the resource. |

Errors: [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `PutAccountConfiguration`

- Adds or modifies account-level configurations in ACM.<br>The supported configuration option is `DaysBeforeExpiry`. This option specifies the number of days prior to certificate expiration when ACM starts generating `EventBridge` events. ACM sends one event per day per certificate until the certificate expires. By default, accounts receive events starting 45 days before certificate expiration.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.PutAccountConfiguration`
- CLI: `aws acm put-account-configuration`
- boto3: `put_account_configuration` (client `acm`)
- IAM actions: `acm:PutAccountConfiguration`

Request (`PutAccountConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExpiryEvents` | [ExpiryEventsConfiguration](shapes-1.md#expiryeventsconfiguration) | no |  | Specifies expiration events associated with an account. |
| `IdempotencyToken` | string | yes | length 1..32; pattern `^\w+$` | Customer-chosen string used to distinguish between calls to `PutAccountConfiguration`. Idempotency tokens time out after one hour. If you call `PutAccountConfiguration` multiple times with the same unexpired idempotency token, ACM treats it as the same request and returns the original result. If you change the idempotency token for each call, ACM treats each call as a new request. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `PutInventoryConfiguration`

- Sets the organization's configuration for Certificate inventory for organizations, and returns it. The certificate inventory is the set of certificates observed in the organization's accounts. The first call with Status ENABLED creates the configuration. The Region of that call becomes the home Region, and later calls must be made there. Setup in the organization's accounts continues after the call returns. To follow it, read ProvisioningStatus with GetInventoryConfiguration. The caller must be the organization's management account or its delegated administrator in AWS Organizations. Otherwise, the operation returns AccessDeniedException. The first call starts the organization's AWS Certificate Manager (ACM) plan (Essentials or Pro), so only the management account can make it. A delegated administrator can make later calls as soon as it is registered. The call does not require that AWS Organizations trusted access is on, that all features are enabled in the organization, or that a delegated administrator is registered. Setup requires them. If a requirement is not met, GetInventoryConfiguration shows ProvisioningStatus FAILED, with a reason code and a message. The operation returns ConflictException for these calls: - A first call with Status DISABLED. - A call from a Region other than the home Region. - A call while a previous change is still being set up, unless it repeats the stored configuration. DataRetentionDays is not kept when you omit it. A call without it sets retention to 90 days, even if a different value is stored. LifecycleManagement turns Certificate actions for organizations on or off. Certificate actions are the operations that act on certificates and certificate authorities in the organization's member accounts. Omit LifecycleManagement to keep the stored value. The first call can turn certificate actions on, and no registered delegated administrator is needed. Status DISABLED also turns certificate actions off. Turning them on while Status is DISABLED returns ValidationException. To follow setup in the member accounts, read LifecycleManagement.ProvisioningStatus with GetInventoryConfiguration. ExpiryNotification sets certificate expiry notifications. Omit it to keep the stored setting, or set Enabled to false to turn notifications off. With Enabled true, Channel and TopicArn are required. The topic must be a standard (non-FIFO) Amazon SNS topic in the management account and the home Region. It must also be in the partition of the endpoint you call. Otherwise, the operation returns ValidationException. Each save with Enabled true verifies the topic again after the call returns. To follow it, read LastDeliveryStatus with GetInventoryConfiguration. A call that repeats the stored configuration returns it, even while a previous change is still being set up. To retry a failed setup, repeat the call with Status ENABLED after ProvisioningStatus is FAILED. With ExpiryNotification Enabled true, a repeated call also verifies the topic again. InventoryTier names the organization's ACM plan: Essentials or Pro. It is optional. Omit it to keep the current plan. While the organization has no plan, such as on the first call, a call with Status ENABLED must name one. Otherwise, it returns ValidationException. With Status ENABLED, the named plan is the plan to subscribe to. The first plan and a higher plan take effect immediately. A lower plan takes effect at the end of the billing period. With Status DISABLED, InventoryTier is ignored. Certificate actions turn off immediately. The plan ends at the end of the billing period, and collection stays on until then. Repeating the DISABLED call before then does not change the plan again. If the organization has no plan, a DISABLED call turns collection off immediately. Until the plan ends, a Status ENABLED call that omits InventoryTier leaves the end in place. To read the scheduled end, use InventoryTierConfiguration.ScheduledChange in GetInventoryConfiguration. A call that names the ending plan returns ConflictException. A call that names the other plan replaces the scheduled end with that plan. A scheduled downgrade cannot be taken back either. While one is scheduled, a call that names the plan in effect returns ConflictException. Only the management account can start, change, or end the plan. A delegated administrator call that would do so returns AccessDeniedException. A delegated administrator call succeeds when it omits InventoryTier or names the plan last requested. While the plan is scheduled to end, there is no requested plan, so a delegated administrator call that names any plan returns AccessDeniedException. The response does not include the plan. Read InventoryTierConfiguration with GetInventoryConfiguration, which can take a few seconds to show a change.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.PutInventoryConfiguration`
- CLI: `aws acm put-inventory-configuration`
- boto3: `put_inventory_configuration` (client `acm`)
- IAM actions: `acm:PutInventoryConfiguration`

Request (`PutInventoryConfigurationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegionalScope` | [RegionalScope](shapes-2.md#regionalscope) | yes |  | The Regions to collect from. |
| `AccountScope` | [AccountScope](shapes-1.md#accountscope) | yes |  | The accounts to collect from. |
| `DataRetentionDays` | integer | no | range 90..365 | How many days inventory data is kept, 90 to 365. When omitted, retention is set to 90 days, even if a different value is stored. |
| `Status` | [InventoryStatus](shapes-1.md#inventorystatus) | yes |  | ENABLED turns collection on. DISABLED turns collection off and keeps an existing configuration. If the organization has an ACM plan, DISABLED instead ends the plan at the end of the billing period. Collection stays on until then, and the configuration's Status stays ENABLED. To see when the plan ends, read InventoryTierConfiguration.ScheduledChange with GetInventoryConfiguration. Certificate actions for organizations still turn off immediately. Without a plan, DISABLED turns collection off immediately. DISABLED cannot create the organization's first configuration. |
| `LifecycleManagement` | [LifecycleManagement](shapes-1.md#lifecyclemanagement) | no |  | Turns Certificate actions for organizations on or off. Certificate actions are the operations that act on certificates and certificate authorities in the organization's member accounts, such as RenewMemberCertificate. Omit it to keep the stored value. |
| `ExpiryNotification` | [InventoryExpiryNotification](shapes-1.md#inventoryexpirynotification) | no |  | Certificate expiry notifications. Omit it to keep the stored setting. Set Enabled to false to turn notifications off. Members you leave out of ExpiryNotification take their defaults. |
| `InventoryTier` | [InventoryTier](shapes-1.md#inventorytier) | no |  | The organization's ACM plan: Essentials or Pro. This API calls the ACM plan the inventory tier. Omit it to keep the current plan. With Status ENABLED, this is the plan to subscribe to. While the organization has no plan, such as on the first call, a call with Status ENABLED must name one. Otherwise, it returns ValidationException. With Status DISABLED, it is ignored, and the plan ends at the end of the billing period. Only the organization's management account can start, change, or end the plan. A delegated administrator call that would do so returns AccessDeniedException, even when its IAM policy allows the action. PutInventoryConfiguration never returns the plan. A template or script that always sends the same plan undoes a plan set another way. For example, it changes an upgrade made in the console back to the plan it sends. To leave the plan as it is, omit InventoryTier. |

Response (`PutInventoryConfigurationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Configuration` | [InventoryConfiguration](shapes-2.md#inventoryconfiguration) |  | The configuration as stored. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `PutInventoryConfiguration`, lines 11891-11935 of the model file, verbatim): Collect from two Regions and every account

```json
          {
            "title": "Collect from two Regions and every account",
            "documentation": "DataRetentionDays is omitted, so data is kept for 90 days. Setup is still running when the call returns.",
            "input": {
              "RegionalScope": {
                "Mode": "INCLUDE",
                "Regions": [
                  "us-east-1",
                  "eu-west-1"
                ]
              },
              "AccountScope": {
                "Mode": "ALL_ACCOUNTS"
              },
              "Status": "ENABLED",
              "InventoryTier": "ESSENTIALS"
            },
            "output": {
              "Configuration": {
                "RegionalScope": {
                  "Mode": "INCLUDE",
                  "Regions": [
                    "us-east-1",
                    "eu-west-1"
                  ]
                },
                "AccountScope": {
                  "Mode": "ALL_ACCOUNTS"
                },
                "DataRetentionDays": 90,
                "Status": "ENABLED",
                "ProvisioningStatus": "ENABLING",
                "HomeRegion": "us-east-1",
                "LifecycleManagement": {
                  "Status": "DISABLED",
                  "ProvisioningStatus": "DISABLED"
                },
                "ExpiryNotification": {
                  "Enabled": false,
                  "LeadTimeDays": 7,
                  "Frequency": "ONCE"
                }
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `PutInventoryConfiguration`, lines 11936-11975 of the model file, verbatim): Turn on collection and certificate actions

```json
          {
            "title": "Turn on collection and certificate actions",
            "documentation": "The organization's first call. Setup in the member accounts is still running when the call returns.",
            "input": {
              "RegionalScope": {
                "Mode": "ALL_REGIONS"
              },
              "AccountScope": {
                "Mode": "ALL_ACCOUNTS"
              },
              "Status": "ENABLED",
              "InventoryTier": "PRO",
              "LifecycleManagement": {
                "Status": "ENABLED"
              }
            },
            "output": {
              "Configuration": {
                "RegionalScope": {
                  "Mode": "ALL_REGIONS"
                },
                "AccountScope": {
                  "Mode": "ALL_ACCOUNTS"
                },
                "DataRetentionDays": 90,
                "Status": "ENABLED",
                "ProvisioningStatus": "ENABLING",
                "HomeRegion": "us-east-1",
                "LifecycleManagement": {
                  "Status": "ENABLED",
                  "ProvisioningStatus": "ENABLING"
                },
                "ExpiryNotification": {
                  "Enabled": false,
                  "LeadTimeDays": 7,
                  "Frequency": "ONCE"
                }
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `PutInventoryConfiguration`, lines 11976-12024 of the model file, verbatim): Turn on expiry notifications

```json
          {
            "title": "Turn on expiry notifications",
            "documentation": "Notifications go daily to an Amazon SNS topic in the management account and home Region. They start 30 days before a certificate expires. The topic is verified after the call returns.",
            "input": {
              "RegionalScope": {
                "Mode": "ALL_REGIONS"
              },
              "AccountScope": {
                "Mode": "ALL_ACCOUNTS"
              },
              "Status": "ENABLED",
              "InventoryTier": "ESSENTIALS",
              "ExpiryNotification": {
                "Enabled": true,
                "Channel": "SNS",
                "TopicArn": "arn:aws:sns:us-east-1:111122223333:cert-expiry",
                "LeadTimeDays": 30,
                "Frequency": "DAILY"
              }
            },
            "output": {
              "Configuration": {
                "RegionalScope": {
                  "Mode": "ALL_REGIONS"
                },
                "AccountScope": {
                  "Mode": "ALL_ACCOUNTS"
                },
                "DataRetentionDays": 90,
                "Status": "ENABLED",
                "ProvisioningStatus": "ENABLING",
                "HomeRegion": "us-east-1",
                "LifecycleManagement": {
                  "Status": "DISABLED",
                  "ProvisioningStatus": "DISABLED"
                },
                "ExpiryNotification": {
                  "Enabled": true,
                  "Channel": "SNS",
                  "TopicArn": "arn:aws:sns:us-east-1:111122223333:cert-expiry",
                  "LeadTimeDays": 30,
                  "Frequency": "DAILY"
                },
                "LastDeliveryStatus": {
                  "Status": "PENDING_VERIFICATION"
                }
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `PutInventoryConfiguration`, lines 12025-12043 of the model file, verbatim): Put the configuration from another Region

```json
          {
            "title": "Put the configuration from another Region",
            "documentation": "The configuration's home Region is us-east-1, and this call was made in eu-west-1.",
            "input": {
              "RegionalScope": {
                "Mode": "ALL_REGIONS"
              },
              "AccountScope": {
                "Mode": "ALL_ACCOUNTS"
              },
              "Status": "ENABLED"
            },
            "error": {
              "shapeId": "com.amazonaws.acm#ConflictException",
              "content": {
                "message": "The inventory configuration is managed in us-east-1. Call PutInventoryConfiguration in us-east-1."
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `PutInventoryConfiguration`, lines 12044-12079 of the model file, verbatim): Turn off collection and end the ACM plan

```json
          {
            "title": "Turn off collection and end the ACM plan",
            "documentation": "The organization is on the Pro plan. The plan ends at the end of the billing period, and collection stays on until then. GetInventoryConfiguration reports the scheduled end.",
            "input": {
              "RegionalScope": {
                "Mode": "ALL_REGIONS"
              },
              "AccountScope": {
                "Mode": "ALL_ACCOUNTS"
              },
              "Status": "DISABLED"
            },
            "output": {
              "Configuration": {
                "RegionalScope": {
                  "Mode": "ALL_REGIONS"
                },
                "AccountScope": {
                  "Mode": "ALL_ACCOUNTS"
                },
                "DataRetentionDays": 90,
                "Status": "ENABLED",
                "ProvisioningStatus": "ENABLED",
                "HomeRegion": "us-east-1",
                "LifecycleManagement": {
                  "Status": "DISABLED",
                  "ProvisioningStatus": "DISABLED"
                },
                "ExpiryNotification": {
                  "Enabled": false,
                  "LeadTimeDays": 7,
                  "Frequency": "ONCE"
                }
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `PutInventoryConfiguration`, lines 12080-12123 of the model file, verbatim): Change the Regions from the delegated administrator

```json
          {
            "title": "Change the Regions from the delegated administrator",
            "documentation": "The delegated administrator narrows collection to two Regions. InventoryTier is omitted, so the organization's ACM plan is unchanged.",
            "input": {
              "RegionalScope": {
                "Mode": "INCLUDE",
                "Regions": [
                  "us-east-1",
                  "eu-west-1"
                ]
              },
              "AccountScope": {
                "Mode": "ALL_ACCOUNTS"
              },
              "Status": "ENABLED"
            },
            "output": {
              "Configuration": {
                "RegionalScope": {
                  "Mode": "INCLUDE",
                  "Regions": [
                    "us-east-1",
                    "eu-west-1"
                  ]
                },
                "AccountScope": {
                  "Mode": "ALL_ACCOUNTS"
                },
                "DataRetentionDays": 90,
                "Status": "ENABLED",
                "ProvisioningStatus": "ENABLING",
                "HomeRegion": "us-east-1",
                "LifecycleManagement": {
                  "Status": "DISABLED",
                  "ProvisioningStatus": "DISABLED"
                },
                "ExpiryNotification": {
                  "Enabled": false,
                  "LeadTimeDays": 7,
                  "Frequency": "ONCE"
                }
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `PutInventoryConfiguration`, lines 12124-12142 of the model file, verbatim): Turn on collection without an ACM plan

```json
          {
            "title": "Turn on collection without an ACM plan",
            "documentation": "The organization's first call omits InventoryTier. The message calls the ACM plan a tier.",
            "input": {
              "RegionalScope": {
                "Mode": "ALL_REGIONS"
              },
              "AccountScope": {
                "Mode": "ALL_ACCOUNTS"
              },
              "Status": "ENABLED"
            },
            "error": {
              "shapeId": "com.amazonaws.acm#ValidationException",
              "content": {
                "message": "/InventoryTier: Must be set while the organization has no inventory tier"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `PutInventoryConfiguration`, lines 12143-12162 of the model file, verbatim): Change the ACM plan from the delegated administrator

```json
          {
            "title": "Change the ACM plan from the delegated administrator",
            "documentation": "The organization is on the Essentials plan, and the delegated administrator asks for Pro. Only the management account can change the plan. The message calls the ACM plan a tier.",
            "input": {
              "RegionalScope": {
                "Mode": "ALL_REGIONS"
              },
              "AccountScope": {
                "Mode": "ALL_ACCOUNTS"
              },
              "Status": "ENABLED",
              "InventoryTier": "PRO"
            },
            "error": {
              "shapeId": "com.amazonaws.acm#AccessDeniedException",
              "content": {
                "Message": "Only the organization's management account can make the first request or start, change or end the inventory tier."
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `PutInventoryConfiguration`, lines 12163-12182 of the model file, verbatim): Turn collection back on before the ACM plan ends

```json
          {
            "title": "Turn collection back on before the ACM plan ends",
            "documentation": "The Pro plan is scheduled to end on December 1, 2026, and the call asks for Pro again before then. The message calls the ACM plan a tier.",
            "input": {
              "RegionalScope": {
                "Mode": "ALL_REGIONS"
              },
              "AccountScope": {
                "Mode": "ALL_ACCOUNTS"
              },
              "Status": "ENABLED",
              "InventoryTier": "PRO"
            },
            "error": {
              "shapeId": "com.amazonaws.acm#ConflictException",
              "content": {
                "message": "The PRO tier ends on 2026-12-01. Call PutInventoryConfiguration again after then, or choose ESSENTIALS."
              }
            }
          }
```

### `RemoveTagsFromCertificate`

- Remove one or more tags from an ACM certificate. A tag consists of a key-value pair. If you do not specify the value portion of the tag when calling this function, the tag will be removed regardless of value. If you specify a value, the tag is removed only if it is associated with the specified value.<br>Note:<br>This action applies only to the `certificate` resource type. For all other ACM resource types, use UntagResource instead.<br>To add tags to a certificate, use the AddTagsToCertificate action. To view all of the tags that have been applied to a specific ACM certificate, use the ListTagsForCertificate action.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.RemoveTagsFromCertificate`
- CLI: `aws acm remove-tags-from-certificate`
- boto3: `remove_tags_from_certificate` (client `acm`)
- IAM actions: `acm:RemoveTagsFromCertificate`

Request (`RemoveTagsFromCertificateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateArn` | string | yes | length 20..2048; pattern `^arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | String that contains the ARN of the ACM Certificate with one or more tags that you want to remove. This must be of the form:<br>`arn:aws:acm:region:123456789012:certificate/12345678-1234-1234-1234-123456789012`<br>For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html). |
| `Tags` | list<[Tag](shapes-2.md#tag)> | yes | length 1..50 | The key-value pair that defines the tag to remove. |

Response: none

Errors: [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidTagException`](shapes-1.md#invalidtagexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`TagPolicyException`](shapes-2.md#tagpolicyexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `RenewCertificate`

- Renews an [eligible ACM certificate](https://docs.aws.amazon.com/acm/latest/userguide/managed-renewal.html). In order to renew your Amazon Web Services Private CA certificates with ACM, you must first [grant the ACM service principal permission to do so](https://docs.aws.amazon.com/privateca/latest/userguide/assign-permissions.html#PcaPermissions). For more information, see [Testing Managed Renewal](https://docs.aws.amazon.com/acm/latest/userguide/managed-renewal.html) in the ACM User Guide.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.RenewCertificate`
- CLI: `aws acm renew-certificate`
- boto3: `renew_certificate` (client `acm`)
- IAM actions: `acm:RenewCertificate`

Request (`RenewCertificateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateArn` | string | yes | length 20..2048; pattern `^arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | String that contains the ARN of the ACM certificate to be renewed. This must be of the form:<br>`arn:aws:acm:region:123456789012:certificate/12345678-1234-1234-1234-123456789012`<br>For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html). |

Response: none

Errors: [`InvalidArnException`](shapes-1.md#invalidarnexception), [`RequestInProgressException`](shapes-2.md#requestinprogressexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `RenewMemberCertificate`

- Renews an AWS Certificate Manager (ACM) certificate in a member account of the caller's organization. ACM applies the rules of its RenewCertificate operation, including which certificates it can renew. For details, see RenewCertificate in the AWS Certificate Manager API Reference. The caller must be the organization's management account or its delegated administrator. The operation acts in the member account and Region that the certificate ARN names. It returns AccessDeniedException in these cases, and, except where noted, the message names the unmet condition: - The caller's account is not in an organization, or the organization is not active in AWS Certificate Manager. - The caller is neither the management account nor the delegated administrator. - The certificate is in the caller's own account. Call the ACM operation in that account instead. - The organization has no certificate inventory configuration. - Certificate actions for organizations are turned off. Certificate actions are the operations that act on certificates and certificate authorities in member accounts. Turn them on with LifecycleManagement in PutInventoryConfiguration. - The certificate's Region is outside the RegionalScope of the configuration. - The certificate's account is not an active member of the organization, or is outside the AccountScope of the configuration. - The Regions enabled for the certificate's account are not recorded yet. - AWS Certificate Manager is not authorized to act in the certificate's account, because the account is not in the organization or access setup there has not finished. If member operations are not available in the Region you call, the operation returns AccessDeniedException with the message Unauthorized, before any of the checks above. An ARN that is malformed, does not name an ACM certificate, is in another partition, or names an unknown Region also returns AccessDeniedException with the message Unauthorized. A call outside the organization's home Region returns ResourceNotFoundException, and the message names the home Region. A certificate ARN whose Region is not enabled for its account, or where ACM is not available, returns ValidationException. A certificate ARN that is too long for the operation to act on, even within the length limit of CertificateArn, also returns ValidationException. Errors that ACM returns in the member account are returned as these errors: - ResourceNotFoundException: ACM did not find the certificate. - ConflictException: ACM reports a conflict, such as a certificate state that does not allow the change. - ValidationException: ACM rejects the request, or reports that a quota is reached. - ThrottlingException: ACM throttles the call. Any other error returns InternalServerException.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.RenewMemberCertificate`
- CLI: `aws acm renew-member-certificate`
- boto3: `renew_member_certificate` (client `acm`)
- IAM actions: `acm:RenewMemberCertificate`

Request (`RenewMemberCertificateInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateArn` | string | yes | length 20..2048; pattern `^arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The ARN of the certificate to renew. |

Response (`RenewMemberCertificateOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `RenewMemberCertificate`, lines 12517-12524 of the model file, verbatim): Renew a certificate in a member account

```json
          {
            "title": "Renew a certificate in a member account",
            "documentation": "The delegated administrator renews a certificate that account 444455556666 holds in us-west-2.",
            "input": {
              "CertificateArn": "arn:aws:acm:us-west-2:444455556666:certificate/1a2b3c4d-5678-90ab-cdef-EXAMPLE22222"
            },
            "output": {}
          },
```

Example from the model (`smithy.api#examples` of `RenewMemberCertificate`, lines 12525-12537 of the model file, verbatim): Renew a certificate that does not exist

```json
          {
            "title": "Renew a certificate that does not exist",
            "documentation": "ACM in the member account has no certificate with this ARN.",
            "input": {
              "CertificateArn": "arn:aws:acm:us-west-2:444455556666:certificate/1a2b3c4d-5678-90ab-cdef-EXAMPLE22222"
            },
            "error": {
              "shapeId": "com.amazonaws.acm#ResourceNotFoundException",
              "content": {
                "message": "Could not find certificate arn:aws:acm:us-west-2:444455556666:certificate/1a2b3c4d-5678-90ab-cdef-EXAMPLE22222."
              }
            }
          }
```

### `RequestCertificate`

- Requests an ACM certificate for use with other Amazon Web Services services. To request an ACM certificate, you must specify a fully qualified domain name (FQDN) in the `DomainName` parameter. You can also specify additional FQDNs in the `SubjectAlternativeNames` parameter.<br>If you are requesting a private certificate, domain validation is not required. If you are requesting a public certificate, each domain name that you specify must be validated to verify that you own or control the domain. You can use [DNS validation](https://docs.aws.amazon.com/acm/latest/userguide/gs-acm-validate-dns.html) or [email validation](https://docs.aws.amazon.com/acm/latest/userguide/gs-acm-validate-email.html). We recommend that you use DNS validation.<br>Note:<br>ACM behavior differs from the [RFC 6125](https://datatracker.ietf.org/doc/html/rfc6125#appendix-B.2) specification of the certificate validation process. ACM first checks for a Subject Alternative Name, and, if it finds one, ignores the common name (CN).<br>After successful completion of the `RequestCertificate` action, there is a delay of several seconds before you can retrieve information about the new certificate.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.RequestCertificate`
- CLI: `aws acm request-certificate`
- boto3: `request_certificate` (client `acm`)
- IAM actions: `acm:AddTagsToCertificate`, `acm:RequestCertificate`

Request (`RequestCertificateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 1..253; pattern `^(\*\.)?(((?!-)[A-Za-z0-9-]{0,62}[A-Za-z0-9])\.)+((?!-)[A-Za-z0-9-]{1,62}[A-Za-z0-9])$` | Fully qualified domain name (FQDN), such as www.example.com, that you want to secure with an ACM certificate. Use an asterisk (\*) to create a wildcard certificate that protects several sites in the same domain. For example, \*.example.com protects www.example.com, site.example.com, and images.example.com.<br>In compliance with [RFC 5280](https://datatracker.ietf.org/doc/html/rfc5280), the length of the domain name (technically, the Common Name) that you provide cannot exceed 64 octets (characters), including periods. To add a longer domain name, specify it in the Subject Alternative Name field, which supports names up to 253 octets in length. |
| `ValidationMethod` | [ValidationMethod](shapes-2.md#validationmethod) | no |  | The method you want to use if you are requesting a public certificate to validate that you own or control domain. You can [validate with DNS](https://docs.aws.amazon.com/acm/latest/userguide/gs-acm-validate-dns.html) or [validate with email](https://docs.aws.amazon.com/acm/latest/userguide/gs-acm-validate-email.html). We recommend that you use DNS validation. |
| `SubjectAlternativeNames` | list<string> | no | length 1..100 | Additional FQDNs to be included in the Subject Alternative Name extension of the ACM certificate. For example, add the name www.example.net to a certificate for which the `DomainName` field is www.example.com if users can reach your site by using either name. The maximum number of domain names that you can add to an ACM certificate is 100. However, the initial quota is 10 domain names. If you need more than 10 names, you must request a quota increase. For more information, see [Quotas](https://docs.aws.amazon.com/acm/latest/userguide/acm-limits.html).<br>The maximum length of a SAN DNS name is 253 octets. The name is made up of multiple labels separated by periods. No label can be longer than 63 octets. Consider the following examples:<br>- `(63 octets).(63 octets).(63 octets).(61 octets)` is legal because the total length is 253 octets (63+1+63+1+63+1+61) and no label exceeds 63 octets.<br>- `(64 octets).(63 octets).(63 octets).(61 octets)` is not legal because the total length exceeds 253 octets (64+1+63+1+63+1+61) and the first label exceeds 63 octets.<br>- `(63 octets).(63 octets).(63 octets).(62 octets)` is not legal because the total length of the DNS name (63+1+63+1+63+1+62) exceeds 253 octets. |
| `IdempotencyToken` | string | no | length 1..32; pattern `^\w+$` | Customer chosen string that can be used to distinguish between calls to `RequestCertificate`. Idempotency tokens time out after one hour. Therefore, if you call `RequestCertificate` multiple times with the same idempotency token within one hour, ACM recognizes that you are requesting only one certificate and will issue only one. If you change the idempotency token for each call, ACM recognizes that you are requesting multiple certificates. |
| `DomainValidationOptions` | list<[DomainValidationOption](shapes-1.md#domainvalidationoption)> | no | length 1..100 | The domain name that you want ACM to use to send you emails so that you can validate domain ownership. |
| `Options` | [CertificateOptions](shapes-2.md#certificateoptions) | no |  | You can use this parameter to specify whether to export your certificate.<br>Certificate transparency logging opt-out is no longer available. ACM records all public certificates other than Amazon N2 certificates in a certificate transparency log. For more information, see [Certificate Transparency Logging](https://docs.aws.amazon.com/acm/latest/userguide/acm-concepts.html#concept-transparency).<br>You can export public ACM certificates to use with Amazon Web Services services as well as outside the Amazon Web Services Cloud. For more information, see [Certificate Manager exportable public certificate](https://docs.aws.amazon.com/acm/latest/userguide/acm-exportable-certificates.html). |
| `CertificateAuthorityArn` | string | no | length 20..2048; pattern `^arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The Amazon Resource Name (ARN) of the private certificate authority (CA) that will be used to issue the certificate. If you do not provide an ARN and you are trying to request a private certificate, ACM will attempt to issue a public certificate. For more information about private CAs, see the [Amazon Web Services Private Certificate Authority](https://docs.aws.amazon.com/privateca/latest/userguide/PcaWelcome.html) user guide. The ARN must have the following form:<br>`arn:aws:acm-pca:region:account:certificate-authority/12345678-1234-1234-1234-123456789012` |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 1..50 | One or more resource tags to associate with the certificate. |
| `KeyAlgorithm` | [KeyAlgorithm](shapes-1.md#keyalgorithm) | no |  | Specifies the algorithm of the public and private key pair that your certificate uses to encrypt data. RSA is the default key algorithm for ACM certificates. Elliptic Curve Digital Signature Algorithm (ECDSA) keys are smaller, offering security comparable to RSA keys but with greater computing efficiency. However, ECDSA is not supported by all network clients. Some Amazon Web Services services may require RSA keys, or only support ECDSA keys of a particular size, while others allow the use of either RSA and ECDSA keys to ensure that compatibility is not broken. Check the requirements for the Amazon Web Services service where you plan to deploy your certificate. For more information about selecting an algorithm, see [Key algorithms](https://docs.aws.amazon.com/acm/latest/userguide/acm-certificate-characteristics.html#algorithms-term).<br>Note:<br>Algorithms supported for an ACM certificate request include:<br>- `RSA_2048`<br>- `EC_prime256v1`<br>- `EC_secp384r1`<br>Other listed algorithms are for imported certificates only.<br>Note:<br>When you request a private PKI certificate signed by a CA from Amazon Web Services Private CA, the specified signing algorithm family (RSA or ECDSA) must match the algorithm family of the CA's secret key.<br>Default: RSA_2048 |
| `ManagedBy` | [CertificateManagedBy](shapes-1.md#certificatemanagedby) | no |  | Identifies the Amazon Web Services service that manages the certificate issued by ACM. |
| `CertificateUsage` | [CertificateUsage](shapes-1.md#certificateusage) | no |  | The Extended Key Usage profile of the certificate. You can specify this parameter only when `RootHierarchyType` is `N2_AMAZON_MANAGED` or `N2_SFG2_AMAZON_MANAGED`. If you specify `CertificateUsage` with any other root hierarchy type, or without `RootHierarchyType`, the request fails with a `ValidationException`.<br>- `CLIENT_AND_SERVER_AUTH` authenticates both the client and the server. Valid for both N2 root hierarchy types.<br>- `CLIENT_AUTH_ONLY` authenticates only the client. Valid only for `N2_AMAZON_MANAGED`.<br>Default: CLIENT_AND_SERVER_AUTH |
| `RootHierarchyType` | [RootHierarchyType](shapes-2.md#roothierarchytype) | no |  | The root hierarchy from which ACM issues the certificate. Specify one of the following values to request an Amazon N2 certificate:<br>- `N2_AMAZON_MANAGED` – An Amazon N2 certificate that chains to an Amazon N2 root. The maximum validity period, which is also the default, is 395 days.<br>- `N2_SFG2_AMAZON_MANAGED` – An Amazon N2 certificate that chains to an Amazon N2 root cross-signed by Starfield G2. The maximum validity period, which is also the default, is 98 days.<br>You cannot specify `RootHierarchyType` together with `CertificateAuthorityArn`.<br>If you omit this parameter, ACM issues a standard public certificate. A request that specifies any value other than `N2_AMAZON_MANAGED` or `N2_SFG2_AMAZON_MANAGED` fails with a `ValidationException`.<br>An Amazon N2 certificate request must specify a `ValidationMethod` of `DNS`. Amazon N2 certificates are not recorded in a certificate transparency log.<br>A request for a validity period longer than the maximum fails with a `ValidationException`.<br>Note:<br>Algorithms supported for an N2 certificate request include:<br>- `RSA_2048`<br>- `EC_prime256v1`<br>- `EC_secp384r1` |

Response (`RequestCertificateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CertificateArn` | string | length 20..2048; pattern `^arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | String that contains the ARN of the issued certificate. This must be of the form:<br>`arn:aws:acm:us-east-1:123456789012:certificate/12345678-1234-1234-1234-123456789012` |

Errors: [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidDomainValidationOptionsException`](shapes-1.md#invaliddomainvalidationoptionsexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidTagException`](shapes-1.md#invalidtagexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`TagPolicyException`](shapes-2.md#tagpolicyexception), [`TooManyTagsException`](shapes-2.md#toomanytagsexception)

### `ResendValidationEmail`

- Resends the email that requests domain ownership validation. The domain owner or an authorized representative must approve the ACM certificate before it can be issued. The certificate can be approved by clicking a link in the mail to navigate to the Amazon certificate approval website and then clicking I Approve. However, the validation email can be blocked by spam filters. Therefore, if you do not receive the original mail, you can request that the mail be resent within 72 hours of requesting the ACM certificate. If more than 72 hours have elapsed since your original request or since your last attempt to resend validation mail, you must request a new certificate. For more information about setting up your contact email addresses, see [Configure Email for your Domain](https://docs.aws.amazon.com/acm/latest/userguide/setup-email.html).
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.ResendValidationEmail`
- CLI: `aws acm resend-validation-email`
- boto3: `resend_validation_email` (client `acm`)
- IAM actions: `acm:ResendValidationEmail`

Request (`ResendValidationEmailRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateArn` | string | yes | length 20..2048; pattern `^arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | String that contains the ARN of the requested certificate. The certificate ARN is generated and returned by the RequestCertificate action as soon as the request is made. By default, using this parameter causes email to be sent to all top-level domains you specified in the certificate request. The ARN must be of the form:<br>`arn:aws:acm:us-east-1:123456789012:certificate/12345678-1234-1234-1234-123456789012` |
| `Domain` | string | yes | length 1..253; pattern `^(\*\.)?(((?!-)[A-Za-z0-9-]{0,62}[A-Za-z0-9])\.)+((?!-)[A-Za-z0-9-]{1,62}[A-Za-z0-9])$` | The fully qualified domain name (FQDN) of the certificate that needs to be validated. |
| `ValidationDomain` | string | yes | length 1..253; pattern `^(\*\.)?(((?!-)[A-Za-z0-9-]{0,62}[A-Za-z0-9])\.)+((?!-)[A-Za-z0-9-]{1,62}[A-Za-z0-9])$` | The base validation domain that will act as the suffix of the email addresses that are used to send the emails. This must be the same as the `Domain` value or a superdomain of the `Domain` value. For example, if you requested a certificate for `site.subdomain.example.com` and specify a ValidationDomain of `subdomain.example.com`, ACM sends email to the the following five addresses:<br>- admin@subdomain.example.com<br>- administrator@subdomain.example.com<br>- hostmaster@subdomain.example.com<br>- postmaster@subdomain.example.com<br>- webmaster@subdomain.example.com |

Response: none

Errors: [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidDomainValidationOptionsException`](shapes-1.md#invaliddomainvalidationoptionsexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `RestoreMemberCertificateAuthority`

- Restores a deleted private certificate authority (CA) in a member account of the caller's organization. AWS Private Certificate Authority (AWS Private CA) applies the rules of its RestoreCertificateAuthority operation, including which CAs can be restored and until when. For details, see RestoreCertificateAuthority in the AWS Private CA API Reference. The caller must be the organization's management account or its delegated administrator, Certificate actions for organizations must be on, and the call must be made in the organization's home Region. For every check and error, see UpdateMemberCertificateAuthority.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.RestoreMemberCertificateAuthority`
- CLI: `aws acm restore-member-certificate-authority`
- boto3: `restore_member_certificate_authority` (client `acm`)
- IAM actions: `acm:RestoreMemberCertificateAuthority`

Request (`RestoreMemberCertificateAuthorityInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateAuthorityArn` | string | yes | length 5..200; pattern `^arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The ARN of the certificate authority to restore. |

Response (`RestoreMemberCertificateAuthorityOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `RestoreMemberCertificateAuthority`, lines 12976-12983 of the model file, verbatim): Restore a deleted certificate authority in a member account

```json
          {
            "title": "Restore a deleted certificate authority in a member account",
            "documentation": "The certificate authority in account 444455556666 was deleted and is still in its permanent deletion period.",
            "input": {
              "CertificateAuthorityArn": "arn:aws:acm-pca:us-west-2:444455556666:certificate-authority/12345678-1234-1234-1234-123456789012"
            },
            "output": {}
          },
```

Example from the model (`smithy.api#examples` of `RestoreMemberCertificateAuthority`, lines 12984-12996 of the model file, verbatim): Restore a certificate authority that is not deleted

```json
          {
            "title": "Restore a certificate authority that is not deleted",
            "documentation": "AWS Private CA rejects the request because the certificate authority is not deleted.",
            "input": {
              "CertificateAuthorityArn": "arn:aws:acm-pca:us-west-2:444455556666:certificate-authority/12345678-1234-1234-1234-123456789012"
            },
            "error": {
              "shapeId": "com.amazonaws.acm#ConflictException",
              "content": {
                "message": "The certificate authority is in the DISABLED state and cannot be restored."
              }
            }
          }
```

### `RevokeAcmeAccount`

- Revokes an ACME account, preventing it from requesting or revoking certificates. This operation is irreversible.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.RevokeAcmeAccount`
- CLI: `aws acm revoke-acme-account`
- boto3: `revoke_acme_account` (client `acm`)
- IAM actions: `acm:RevokeAcmeAccount`
- Idempotent

Request (`RevokeAcmeAccountRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcmeEndpointArn` | string | yes | length 1..200; pattern `^arn:aws[a-z-]*:acm:[a-z0-9-]+:[0-9]{12}:acme-endpoint/[a-zA-Z0-9-]+$` | The Amazon Resource Name (ARN) of the ACME endpoint. |
| `AccountUrl` | string | yes |  | The URL of the ACME account to revoke. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `RevokeAcmeExternalAccountBinding`

- Revokes an external account binding, preventing new ACME accounts from being registered using this binding. Existing ACME accounts that were previously registered using the binding are not affected and must be revoked separately.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.RevokeAcmeExternalAccountBinding`
- CLI: `aws acm revoke-acme-external-account-binding`
- boto3: `revoke_acme_external_account_binding` (client `acm`)
- IAM actions: `acm:RevokeAcmeExternalAccountBinding`
- Idempotent

Request (`RevokeAcmeExternalAccountBindingRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcmeExternalAccountBindingArn` | string | yes | length 1..200; pattern `^arn:aws[a-z-]*:acm:[a-z0-9-]+:[0-9]{12}:acme-endpoint/[a-zA-Z0-9-]+/acme-external-account-binding/[a-zA-Z0-9-]+$` | The Amazon Resource Name (ARN) of the ACME external account binding to revoke. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `RevokeCertificate`

- Revokes a public ACM certificate. You can only revoke certificates that have been previously exported.<br>Important:<br>Once a certificate is revoked, you cannot reuse the certificate. Revoking a certificate is permanent.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.RevokeCertificate`
- CLI: `aws acm revoke-certificate`
- boto3: `revoke_certificate` (client `acm`)
- IAM actions: `acm:RevokeCertificate`

Request (`RevokeCertificateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateArn` | string | yes | length 20..2048; pattern `^arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The Amazon Resource Name (ARN) of the public or private certificate that will be revoked. The ARN must have the following form:<br>`arn:aws:acm:region:account:certificate/12345678-1234-1234-1234-123456789012` |
| `RevocationReason` | [RevocationReason](shapes-2.md#revocationreason) | yes |  | Specifies why you revoked the certificate. |

Response (`RevokeCertificateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CertificateArn` | string | length 20..2048; pattern `^arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The Amazon Resource Name (ARN) of the public or private certificate that was revoked. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`ResourceInUseException`](shapes-2.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `RevokeMemberCertificate`

- Revokes an AWS Certificate Manager (ACM) certificate in a member account of the caller's organization, and returns the ARN of the revoked certificate. ACM applies the rules of its RevokeCertificate operation, including which certificates it can revoke. For details, see RevokeCertificate in the AWS Certificate Manager API Reference. The caller must be the organization's management account or its delegated administrator, Certificate actions for organizations must be on, and the call must be made in the organization's home Region. For every check and error, see RenewMemberCertificate.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.RevokeMemberCertificate`
- CLI: `aws acm revoke-member-certificate`
- boto3: `revoke_member_certificate` (client `acm`)
- IAM actions: `acm:RevokeMemberCertificate`

Request (`RevokeMemberCertificateInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateArn` | string | yes | length 20..2048; pattern `^arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The ARN of the certificate to revoke. |
| `RevocationReason` | [AcmRevocationReason](shapes-1.md#acmrevocationreason) | yes |  | Why the certificate is revoked. |

Response (`RevokeMemberCertificateOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CertificateArn` | string | length 20..2048; pattern `^arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The ARN of the revoked certificate, as ACM returns it. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `RevokeMemberCertificate`, lines 13319-13329 of the model file, verbatim): Revoke a certificate in a member account

```json
          {
            "title": "Revoke a certificate in a member account",
            "documentation": "The certificate's private key was exposed.",
            "input": {
              "CertificateArn": "arn:aws:acm:us-west-2:444455556666:certificate/1a2b3c4d-5678-90ab-cdef-EXAMPLE22222",
              "RevocationReason": "KEY_COMPROMISE"
            },
            "output": {
              "CertificateArn": "arn:aws:acm:us-west-2:444455556666:certificate/1a2b3c4d-5678-90ab-cdef-EXAMPLE22222"
            }
          },
```

Example from the model (`smithy.api#examples` of `RevokeMemberCertificate`, lines 13330-13343 of the model file, verbatim): Revoke a certificate that is already revoked

```json
          {
            "title": "Revoke a certificate that is already revoked",
            "documentation": "ACM in the member account has already revoked the certificate.",
            "input": {
              "CertificateArn": "arn:aws:acm:us-west-2:444455556666:certificate/1a2b3c4d-5678-90ab-cdef-EXAMPLE22222",
              "RevocationReason": "SUPERSEDED"
            },
            "error": {
              "shapeId": "com.amazonaws.acm#ConflictException",
              "content": {
                "message": "The certificate has already been revoked."
              }
            }
          }
```

### `RevokeMemberIssuedCertificate`

- Revokes a certificate that a private certificate authority (CA) in a member account of the caller's organization issued. AWS Private Certificate Authority (AWS Private CA) applies the rules of its RevokeCertificate operation, including which certificates it can revoke. For details, see RevokeCertificate in the AWS Private CA API Reference. The caller must be the organization's management account or its delegated administrator, Certificate actions for organizations must be on, and the call must be made in the organization's home Region. For every check and error, see UpdateMemberCertificateAuthority.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.RevokeMemberIssuedCertificate`
- CLI: `aws acm revoke-member-issued-certificate`
- boto3: `revoke_member_issued_certificate` (client `acm`)
- IAM actions: `acm:RevokeMemberIssuedCertificate`

Request (`RevokeMemberIssuedCertificateInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateAuthorityArn` | string | yes | length 5..200; pattern `^arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The ARN of the certificate authority that issued the certificate. |
| `CertificateSerial` | string | yes | length 0..128 | The serial number of the certificate to revoke. |
| `RevocationReason` | [PrivateCaRevocationReason](shapes-2.md#privatecarevocationreason) | yes |  | Why the certificate is revoked. |

Response (`RevokeMemberIssuedCertificateOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `RevokeMemberIssuedCertificate`, lines 13419-13428 of the model file, verbatim): Revoke a certificate a member account's certificate authority issued

```json
          {
            "title": "Revoke a certificate a member account's certificate authority issued",
            "documentation": "The certificate authority in account 444455556666 issued a certificate whose private key was exposed.",
            "input": {
              "CertificateAuthorityArn": "arn:aws:acm-pca:us-west-2:444455556666:certificate-authority/12345678-1234-1234-1234-123456789012",
              "CertificateSerial": "79:3f:0d:5b:6a:04:12:5e:2c:9c:fb:52:37:35:98:fe",
              "RevocationReason": "KEY_COMPROMISE"
            },
            "output": {}
          },
```

Example from the model (`smithy.api#examples` of `RevokeMemberIssuedCertificate`, lines 13429-13443 of the model file, verbatim): Revoke a certificate that is already revoked

```json
          {
            "title": "Revoke a certificate that is already revoked",
            "documentation": "AWS Private CA in the member account has already revoked the certificate.",
            "input": {
              "CertificateAuthorityArn": "arn:aws:acm-pca:us-west-2:444455556666:certificate-authority/12345678-1234-1234-1234-123456789012",
              "CertificateSerial": "79:3f:0d:5b:6a:04:12:5e:2c:9c:fb:52:37:35:98:fe",
              "RevocationReason": "SUPERSEDED"
            },
            "error": {
              "shapeId": "com.amazonaws.acm#ConflictException",
              "content": {
                "message": "The certificate with serial 79:3f:0d:5b:6a:04:12:5e:2c:9c:fb:52:37:35:98:fe has already been revoked."
              }
            }
          }
```

### `SearchCertificates`

- Retrieves a list of certificates matching search criteria. You can filter certificates by X.509 attributes and ACM specific properties like certificate status, type and renewal eligibility. This operation provides more flexible filtering than ListCertificates by supporting complex filter statements.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.SearchCertificates`
- CLI: `aws acm search-certificates`
- boto3: `search_certificates` (client `acm`)
- IAM actions: `acm:SearchCertificates`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Results`, pageSize `MaxResults`

Request (`SearchCertificatesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterStatement` | [CertificateFilterStatement](shapes-2.md#certificatefilterstatement) | no |  | A filter statement that defines the search criteria. You can combine multiple filters using AND, OR, and NOT logical operators to create complex queries. |
| `MaxResults` | integer | no | range 1..500; model default `100` | The maximum number of results to return in the response. Default is 100. |
| `NextToken` | string | no | length 1..10000; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]*$` | Use this parameter only when paginating results and only in a subsequent request after you receive a response with truncated results. Set it to the value of `NextToken` from the response you just received. |
| `SortBy` | [SearchCertificatesSortBy](shapes-2.md#searchcertificatessortby) | no | model default `"CREATED_AT"` | Specifies the field to sort results by. Valid values are CREATED_AT, NOT_AFTER, STATUS, RENEWAL_STATUS, EXPORTED, IN_USE, NOT_BEFORE, KEY_ALGORITHM, TYPE, CERTIFICATE_ARN, COMMON_NAME, REVOKED_AT, RENEWAL_ELIGIBILITY, ISSUED_AT, MANAGED_BY, EXPORT_OPTION, VALIDATION_METHOD, and IMPORTED_AT. |
| `SortOrder` | [SearchCertificatesSortOrder](shapes-2.md#searchcertificatessortorder) | no | model default `"ASCENDING"` | Specifies the order of sorted results. Valid values are ASCENDING or DESCENDING. |

Response (`SearchCertificatesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Results` | list<[CertificateSearchResult](shapes-2.md#certificatesearchresult)> |  | A list of certificate search results containing certificate ARNs, X.509 attributes, and ACM metadata. |
| `NextToken` | string | length 1..10000; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]*$` | When the list is truncated, this value is present and contains the value to use for the `NextToken` parameter in a subsequent pagination request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `SearchInventory`

- Searches Certificate inventory for organizations and returns one page of certificates, with the number that match. The certificate inventory is the set of certificates observed in the organization's accounts. Filter combines typed predicates with And, Or, and Not. Omit it to search every certificate. These limits apply: - An And or Or list holds 1 to 15 statements. - Statements nest at most 3 levels deep. Filter itself is level 1, and each statement inside an And, Or, or Not is one level deeper. For example, an And of Not statements that each hold a predicate is 3 levels deep. - A filter holds at most 20 predicates in total. Results are sorted by NotAfter, latest first, unless SortBy and SortOrder say otherwise. To read the next page, repeat the request with the NextToken from the previous response. Keep the same Filter, SortBy, and SortOrder. A NextToken from a search with a different Filter, SortBy, or SortOrder returns ValidationException. The caller must be the organization's management account or its delegated administrator. If the caller's account is not in an organization, or the caller is neither of these accounts, the operation returns AccessDeniedException. The message names the unmet condition. Before the first PutInventoryConfiguration call, the operation returns ResourceNotFoundException. Until then, only the management account can call it; a delegated administrator receives AccessDeniedException.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.SearchInventory`
- CLI: `aws acm search-inventory`
- boto3: `search_inventory` (client `acm`)
- IAM actions: `acm:SearchInventory`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Certificates`
- Read-only

Request (`SearchInventoryInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filter` | [InventoryFilterStatement](shapes-2.md#inventoryfilterstatement) | no |  | Which certificates to return. Omit it to return every certificate. |
| `SortBy` | [SortField](shapes-2.md#sortfield) | no |  | The field to sort by. Defaults to NOT_AFTER. |
| `SortOrder` | [InventorySortOrder](shapes-1.md#inventorysortorder) | no |  | The sort direction. Defaults to DESCENDING. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of certificates to return, 1 to 100. Defaults to 25. |
| `NextToken` | string | no | length 1..2048 | The NextToken from the previous response, to read the next page. |

Response (`SearchInventoryOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Certificates` | list<[InventoryCertificate](shapes-2.md#inventorycertificate)> | length ..100 | The certificates on this page, in the requested order. |
| `NextToken` | string |  | Pass this value as NextToken to read the next page. Absent on the last page. |
| `TotalCount` | long |  | How many certificates match the filter in total, not only on this page. Counted when each page is read, so it can change between pages if the inventory changes. |
| `TotalCountRelation` | [TotalCountRelation](shapes-2.md#totalcountrelation) |  | Whether TotalCount is exact or a lower bound. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `SearchInventory`, lines 13821-13895 of the model file, verbatim): Find certificates for a domain that expire soon

```json
          {
            "title": "Find certificates for a domain that expire soon",
            "documentation": "Certificates for example.com and its subdomains that expire before December 1, 2026. Results are soonest first, one per page.",
            "input": {
              "Filter": {
                "And": [
                  {
                    "Filter": {
                      "Domain": {
                        "Value": "example.com",
                        "Match": "IN_DOMAIN"
                      }
                    }
                  },
                  {
                    "Filter": {
                      "NotAfter": {
                        "Before": 1796083200
                      }
                    }
                  }
                ]
              },
              "SortBy": "NOT_AFTER",
              "SortOrder": "ASCENDING",
              "MaxResults": 1
            },
            "output": {
              "Certificates": [
                {
                  "Identifier": "3f8a2c1d9b7e6f504a3c2b1d0e9f8a7b6c5d4e3f2a1b0c9d8e7f6a5b4c3d2e91",
                  "MaterialType": "X509_CERTIFICATE",
                  "Validity": {
                    "NotBefore": 1763596800,
                    "NotAfter": 1795132799
                  },
                  "Identity": {
                    "Subject": "CN=www.example.com",
                    "Identifiers": [
                      "www.example.com",
                      "example.com"
                    ],
                    "HasAdditionalIdentifiers": false
                  },
                  "UsageCount": 2,
                  "FindingCounts": {
                    "Critical": 0,
                    "High": 1,
                    "Medium": 0,
                    "Low": 0,
                    "Informational": 0
                  },
                  "HighestFindingSeverity": "HIGH",
                  "RelatedResourceCount": 1,
                  "X509Details": {
                    "Issuer": "CN=Amazon RSA 2048 M03,O=Amazon,C=US",
                    "SerialNumber": "0a1b2c3d4e5f60718293a4b5c6d7e8f9",
                    "NotBefore": 1763596800,
                    "NotAfter": 1795132799,
                    "SubjectAlternativeNames": [
                      "www.example.com",
                      "example.com"
                    ],
                    "KeyAlgorithm": "RSA_2048",
                    "IssuanceType": "AMAZON_ISSUED",
                    "SignatureAlgorithm": "SHA256WITHRSA",
                    "KeySizeBits": 2048
                  }
                }
              ],
              "NextToken": "AAEXAMPLENextTokenSearch111111",
              "TotalCount": 14,
              "TotalCountRelation": "EXACT"
            }
          },
```

Example from the model (`smithy.api#examples` of `SearchInventory`, lines 13896-13906 of the model file, verbatim): Search before inventory is set up

```json
          {
            "title": "Search before inventory is set up",
            "documentation": "The organization has never called PutInventoryConfiguration.",
            "input": {},
            "error": {
              "shapeId": "com.amazonaws.acm#ResourceNotFoundException",
              "content": {
                "message": "Inventory is not set up for this organization. Call PutInventoryConfiguration to turn it on."
              }
            }
          }
```

### `TagResource`

- Adds one or more tags to an ACM resource. Tags are labels that you can use to identify and organize your Amazon Web Services resources. Each tag consists of a `key` and an optional `value`.<br>Note:<br>Use this action for all ACM resource types except the `certificate` resource type. For certificate resources, use AddTagsToCertificate instead.<br>To remove one or more tags, use the UntagResource action. To view all of the tags that have been applied to a resource, use the ListTagsForResource action.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.TagResource`
- CLI: `aws acm tag-resource`
- boto3: `tag_resource` (client `acm`)
- IAM actions: `acm:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 20..2048; pattern `^arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The ARN of the ACM resource to which the tag is to be applied. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | yes | length 1..50 | The key-value pair that defines the tag to apply. |

Response: none

Errors: [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ValidationException`](shapes-2.md#validationexception)

### `UntagResource`

- Removes one or more tags from an ACM resource.<br>Note:<br>Use this action for all ACM resource types except the `certificate` resource type. For certificate resources, use RemoveTagsFromCertificate instead.<br>To add one or more tags, use the TagResource action. To view all of the tags that have been applied to a resource, use the ListTagsForResource action.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.UntagResource`
- CLI: `aws acm untag-resource`
- boto3: `untag_resource` (client `acm`)
- IAM actions: `acm:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 20..2048; pattern `^arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The ARN of the ACM resource from which the tag is to be removed. |
| `TagKeys` | list<string> | yes | length 1..50 | The key of each tag to remove. |

Response: none

Errors: [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateAcmeDomainValidation`

- Updates the prevalidation configuration of an existing domain validation.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.UpdateAcmeDomainValidation`
- CLI: `aws acm update-acme-domain-validation`
- boto3: `update_acme_domain_validation` (client `acm`)
- IAM actions: `acm:UpdateAcmeDomainValidation`
- Idempotent

Request (`UpdateAcmeDomainValidationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcmeDomainValidationArn` | string | yes | length 1..200; pattern `^arn:aws[a-z-]*:acm:[a-z0-9-]+:[0-9]{12}:acme-endpoint/[a-zA-Z0-9-]+/acme-domain-validation/[a-zA-Z0-9-]+$` | The Amazon Resource Name (ARN) of the ACME domain validation to update. |
| `PrevalidationOptions` | [PrevalidationOptions](shapes-1.md#prevalidationoptions) | no |  | The updated prevalidation options. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateAcmeEndpoint`

- Updates the configuration of an existing ACME endpoint. You can change the authorization behavior, contact requirement, or certificate authority settings.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.UpdateAcmeEndpoint`
- CLI: `aws acm update-acme-endpoint`
- boto3: `update_acme_endpoint` (client `acm`)
- IAM actions: `acm:UpdateAcmeEndpoint`
- Idempotent

Request (`UpdateAcmeEndpointRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcmeEndpointArn` | string | yes | length 1..200; pattern `^arn:aws[a-z-]*:acm:[a-z0-9-]+:[0-9]{12}:acme-endpoint/[a-zA-Z0-9-]+$` | The Amazon Resource Name (ARN) of the ACME endpoint to update. |
| `AuthorizationBehavior` | [AcmeAuthorizationBehavior](shapes-1.md#acmeauthorizationbehavior) | no |  | The updated authorization behavior. |
| `Contact` | [AcmeContact](shapes-1.md#acmecontact) | no |  | The updated contact requirement. |
| `CertificateAuthority` | [CertificateAuthority](shapes-2.md#certificateauthority) | no |  | The updated certificate authority configuration. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateCertificateOptions`

- Updates certificate options. You can use this operation to change the domain validation method or specify whether to export your certificate. For more information, see [Migrate from email to DNS validation](https://docs.aws.amazon.com/acm/latest/userguide/email-to-dns-migration.html) and [Certificate Manager Exportable Managed Certificates](https://docs.aws.amazon.com/acm/latest/userguide/acm-exportable-certificates.html).
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.UpdateCertificateOptions`
- CLI: `aws acm update-certificate-options`
- boto3: `update_certificate_options` (client `acm`)
- IAM actions: `acm:UpdateCertificateOptions`

Request (`UpdateCertificateOptionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateArn` | string | yes | length 20..2048; pattern `^arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | ARN of the requested certificate to update. This must be of the form:<br>`arn:aws:acm:us-east-1:account:certificate/12345678-1234-1234-1234-123456789012` |
| `Options` | [CertificateOptions](shapes-2.md#certificateoptions) | yes |  | Use to update the options for your certificate. Currently, you can change the domain validation method or specify whether to export your certificate. For more information about migrating from email to DNS validation, see [Migrate from email to DNS validation](https://docs.aws.amazon.com/acm/latest/userguide/email-to-dns-migration.html). |

Response: none

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidStateException`](shapes-1.md#invalidstateexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateMemberCertificateAuthority`

- Updates the status or the revocation configuration of a private certificate authority (CA) in a member account of the caller's organization. AWS Private Certificate Authority (AWS Private CA) applies the rules of its UpdateCertificateAuthority operation, including which status changes and revocation settings it accepts. For details, see UpdateCertificateAuthority in the AWS Private CA API Reference. A parameter you omit is not sent to AWS Private CA, so that setting is unchanged. AWS Private CA writes CRLs to the Amazon S3 bucket named by S3BucketName in its own CrlConfiguration, which you set with AWS Private CA in the member account. The caller must be the organization's management account or its delegated administrator. The operation acts in the member account and Region that the certificate authority ARN names. It returns AccessDeniedException in these cases, and, except where noted, the message names the unmet condition: - The caller's account is not in an organization, or the organization is not active in AWS Certificate Manager. - The caller is neither the management account nor the delegated administrator. - The certificate authority is in the caller's own account. Call the AWS Private CA operation in that account instead. - The organization has no certificate inventory configuration. - Certificate actions for organizations are turned off. Certificate actions are the operations that act on certificates and certificate authorities in member accounts. Turn them on with LifecycleManagement in PutInventoryConfiguration. - The certificate authority's Region is outside the RegionalScope of the configuration. - The certificate authority's account is not an active member of the organization, or is outside the AccountScope of the configuration. - The Regions enabled for the certificate authority's account are not recorded yet. - AWS Certificate Manager is not authorized to act in the certificate authority's account, because the account is not in the organization or access setup there has not finished. If member operations are not available in the Region you call, the operation returns AccessDeniedException with the message Unauthorized, before any of the checks above. An ARN that is malformed, does not name an AWS Private CA certificate authority, is in another partition, or names an unknown Region also returns AccessDeniedException with the message Unauthorized. A call outside the organization's home Region returns ResourceNotFoundException, and the message names the home Region. A certificate authority ARN whose Region is not enabled for its account, or where AWS Private CA is not available, returns ValidationException. A certificate authority ARN that is too long for the operation to act on, even within the length limit of CertificateAuthorityArn, also returns ValidationException. Errors that AWS Private CA returns in the member account are returned as these errors: - ResourceNotFoundException: AWS Private CA did not find the certificate authority. - ConflictException: AWS Private CA reports a conflict, such as a certificate authority state that does not allow the change. - ValidationException: AWS Private CA rejects the request, or reports that a quota is reached. - ThrottlingException: AWS Private CA throttles the call. Any other error returns InternalServerException.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.UpdateMemberCertificateAuthority`
- CLI: `aws acm update-member-certificate-authority`
- boto3: `update_member_certificate_authority` (client `acm`)
- IAM actions: `acm:UpdateMemberCertificateAuthority`

Request (`UpdateMemberCertificateAuthorityInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateAuthorityArn` | string | yes | length 5..200; pattern `^arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The ARN of the certificate authority to update. |
| `Status` | [PrivateCaCertificateAuthorityStatus](shapes-1.md#privatecacertificateauthoritystatus) | no |  | The status to set. If you omit it, the status is unchanged. AWS Private Certificate Authority (AWS Private CA) decides which values it accepts; see UpdateCertificateAuthority in the AWS Private CA API Reference. |
| `RevocationConfiguration` | [PrivateCaRevocationConfiguration](shapes-2.md#privatecarevocationconfiguration) | no |  | The revocation configuration to set. If you omit it, the configuration is unchanged. |

Response (`UpdateMemberCertificateAuthorityOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateMemberCertificateAuthority`, lines 14710-14718 of the model file, verbatim): Disable a certificate authority in a member account

```json
          {
            "title": "Disable a certificate authority in a member account",
            "documentation": "The delegated administrator stops the certificate authority in account 444455556666 from issuing certificates.",
            "input": {
              "CertificateAuthorityArn": "arn:aws:acm-pca:us-west-2:444455556666:certificate-authority/12345678-1234-1234-1234-123456789012",
              "Status": "DISABLED"
            },
            "output": {}
          },
```

Example from the model (`smithy.api#examples` of `UpdateMemberCertificateAuthority`, lines 14719-14736 of the model file, verbatim): Update a certificate authority that does not exist

```json
          {
            "title": "Update a certificate authority that does not exist",
            "documentation": "AWS Private CA in the member account has no certificate authority with this ARN.",
            "input": {
              "CertificateAuthorityArn": "arn:aws:acm-pca:us-west-2:444455556666:certificate-authority/12345678-1234-1234-1234-123456789012",
              "RevocationConfiguration": {
                "OcspConfiguration": {
                  "Enabled": true
                }
              }
            },
            "error": {
              "shapeId": "com.amazonaws.acm#ResourceNotFoundException",
              "content": {
                "message": "Could not find certificate authority arn:aws:acm-pca:us-west-2:444455556666:certificate-authority/12345678-1234-1234-1234-123456789012."
              }
            }
          }
```

### `UpdateMemberCertificateOptions`

- Updates the options of an AWS Certificate Manager (ACM) certificate in a member account of the caller's organization. ACM applies the rules of its UpdateCertificateOptions operation, including which options can change after a certificate is created. For details, see UpdateCertificateOptions in the AWS Certificate Manager API Reference. An option you omit is not sent to ACM, so it is unchanged. A request that sets neither Export nor ValidationMethod returns ValidationException. The caller must be the organization's management account or its delegated administrator, Certificate actions for organizations must be on, and the call must be made in the organization's home Region. For every check and error, see RenewMemberCertificate.
- HTTP: `POST /` with `X-Amz-Target: CertificateManager.UpdateMemberCertificateOptions`
- CLI: `aws acm update-member-certificate-options`
- boto3: `update_member_certificate_options` (client `acm`)
- IAM actions: `acm:UpdateMemberCertificateOptions`

Request (`UpdateMemberCertificateOptionsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateArn` | string | yes | length 20..2048; pattern `^arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*$` | The ARN of the certificate to update. |
| `Options` | [AcmCertificateOptions](shapes-1.md#acmcertificateoptions) | yes |  | The options to set. Set at least one. An option you omit is not sent to ACM, so it is unchanged. |

Response (`UpdateMemberCertificateOptionsOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateMemberCertificateOptions`, lines 14810-14820 of the model file, verbatim): Move a certificate in a member account to DNS validation

```json
          {
            "title": "Move a certificate in a member account to DNS validation",
            "documentation": "The certificate in account 444455556666 uses email validation, and the delegated administrator moves it to DNS validation.",
            "input": {
              "CertificateArn": "arn:aws:acm:us-west-2:444455556666:certificate/1a2b3c4d-5678-90ab-cdef-EXAMPLE22222",
              "Options": {
                "ValidationMethod": "DNS"
              }
            },
            "output": {}
          },
```

Example from the model (`smithy.api#examples` of `UpdateMemberCertificateOptions`, lines 14821-14836 of the model file, verbatim): Update the options of a certificate that does not exist

```json
          {
            "title": "Update the options of a certificate that does not exist",
            "documentation": "ACM in the member account has no certificate with this ARN.",
            "input": {
              "CertificateArn": "arn:aws:acm:us-west-2:444455556666:certificate/1a2b3c4d-5678-90ab-cdef-EXAMPLE22222",
              "Options": {
                "ValidationMethod": "DNS"
              }
            },
            "error": {
              "shapeId": "com.amazonaws.acm#ResourceNotFoundException",
              "content": {
                "message": "Could not find certificate arn:aws:acm:us-west-2:444455556666:certificate/1a2b3c4d-5678-90ab-cdef-EXAMPLE22222."
              }
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/acm/service/2015-12-08/acm-2015-12-08.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_acm.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `ListInventoryUsages`: `acm:ListInventoryUsages` (linked to https://docs.aws.amazon.com/acm/latest/APIReference/API_ListInventoryUsages.html) | `PutInventoryConfiguration`: `acm:PutInventoryConfiguration` (linked to https://docs.aws.amazon.com/acm/latest/APIReference/API_PutInventoryConfiguration.html) | `RenewMemberCertificate`: `acm:RenewMemberCertificate` (linked to https://docs.aws.amazon.com/acm/latest/APIReference/API_RenewMemberCertificate.html) | `RestoreMemberCertificateAuthority`: `acm:RestoreMemberCertificateAuthority` (linked to https://docs.aws.amazon.com/acm/latest/APIReference/API_RestoreMemberCertificateAuthority.html) | `RevokeAcmeAccount`: `acm:RevokeAcmeAccount` (linked to https://docs.aws.amazon.com/acm/latest/APIReference/API_RevokeAcmeAccount.html) | `RevokeAcmeExternalAccountBinding`: `acm:RevokeAcmeExternalAccountBinding` (linked to https://docs.aws.amazon.com/acm/latest/APIReference/API_RevokeAcmeExternalAccountBinding.html) | `RevokeMemberCertificate`: `acm:RevokeMemberCertificate` (linked to https://docs.aws.amazon.com/acm/latest/APIReference/API_RevokeMemberCertificate.html) | `RevokeMemberIssuedCertificate`: `acm:RevokeMemberIssuedCertificate` (linked to https://docs.aws.amazon.com/acm/latest/APIReference/API_RevokeMemberIssuedCertificate.html) | `SearchInventory`: `acm:SearchInventory` (linked to https://docs.aws.amazon.com/acm/latest/APIReference/API_SearchInventory.html) | `UpdateAcmeDomainValidation`: `acm:UpdateAcmeDomainValidation` (linked to https://docs.aws.amazon.com/acm/latest/APIReference/API_UpdateAcmeDomainValidation.html) | `UpdateAcmeEndpoint`: `acm:UpdateAcmeEndpoint` (linked to https://docs.aws.amazon.com/acm/latest/APIReference/API_UpdateAcmeEndpoint.html) | `UpdateMemberCertificateAuthority`: `acm:UpdateMemberCertificateAuthority` (linked to https://docs.aws.amazon.com/acm/latest/APIReference/API_UpdateMemberCertificateAuthority.html) | `UpdateMemberCertificateOptions`: `acm:UpdateMemberCertificateOptions` (linked to https://docs.aws.amazon.com/acm/latest/APIReference/API_UpdateMemberCertificateOptions.html).
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/acm/2015-12-08/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/acm/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
