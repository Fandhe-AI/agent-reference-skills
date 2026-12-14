---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route-53/service/2013-04-01/route-53-2013-04-01.json
---

# Amazon Route 53 operations (route-53) (part 1/2)

## Signature / Usage

Operations of `route-53` (sdkId `Route 53`, protocol `restXml`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `ActivateKeySigningKey`

- Activates a key-signing key (KSK) so that it can be used for signing by DNSSEC. This operation changes the KSK status to `ACTIVE`.
- HTTP: `POST /2013-04-01/keysigningkey/{HostedZoneId}/{Name}/activate` (success 200)
- CLI: `aws route53 activate-key-signing-key`
- boto3: `activate_key_signing_key` (client `route53`)
- IAM actions: `route53:ActivateKeySigningKey`

Request (`ActivateKeySigningKeyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `HostedZoneId` | string | uri | yes | length 0..32 | A unique string used to identify a hosted zone. |
| `Name` | string | uri | yes | length 3..128 | A string used to identify a key-signing key (KSK). `Name` can include numbers, letters, and underscores (\_). `Name` must be unique for each key-signing key in the same hosted zone. |

Response (`ActivateKeySigningKeyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ChangeInfo` | [ChangeInfo](shapes-1.md#changeinfo) | body |  |  |

Errors: [`ConcurrentModification`](shapes-1.md#concurrentmodification), [`InvalidInput`](shapes-1.md#invalidinput), [`InvalidKeySigningKeyStatus`](shapes-1.md#invalidkeysigningkeystatus), [`InvalidKMSArn`](shapes-1.md#invalidkmsarn), [`InvalidSigningStatus`](shapes-1.md#invalidsigningstatus), [`NoSuchKeySigningKey`](shapes-1.md#nosuchkeysigningkey)

### `AssociateVPCWithHostedZone`

- Associates an Amazon VPC with a private hosted zone.<br>Important:<br>To perform the association, the VPC and the private hosted zone must already exist. You can't convert a public hosted zone into a private hosted zone.<br>Note:<br>If you want to associate a VPC that was created by using one Amazon Web Services account with a private hosted zone that was created by using a different account, the Amazon Web Services account that created the private hosted zone must first submit a `CreateVPCAssociationAuthorization` request. Then the account that created the VPC must submit an `AssociateVPCWithHostedZone` request.<br>Note:<br>When granting access, the hosted zone and the Amazon VPC must belong to the same partition. A partition is a group of Amazon Web Services Regions. Each Amazon Web Services account is scoped to one partition.<br>The following are the supported partitions:<br>- `aws` - Amazon Web Services Regions<br>- `aws-cn` - China Regions<br>- `aws-us-gov` - Amazon Web Services GovCloud (US) Region<br>For more information, see [Access Management](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference.
- HTTP: `POST /2013-04-01/hostedzone/{HostedZoneId}/associatevpc` (success 200)
- CLI: `aws route53 associate-vpc-with-hosted-zone`
- boto3: `associate_vpc_with_hosted_zone` (client `route53`)
- IAM actions: `route53:AssociateVPCWithHostedZone`

Request (`AssociateVPCWithHostedZoneRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `HostedZoneId` | string | uri | yes | length 0..32 | The ID of the private hosted zone that you want to associate an Amazon VPC with.<br>Note that you can't associate a VPC with a hosted zone that doesn't have an existing VPC association. |
| `VPC` | [VPC](shapes-2.md#vpc) | body | yes |  | A complex type that contains information about the VPC that you want to associate with a private hosted zone. |
| `Comment` | string | body | no |  | Optional: A comment about the association request. |

Response (`AssociateVPCWithHostedZoneResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ChangeInfo` | [ChangeInfo](shapes-1.md#changeinfo) | body |  | A complex type that describes the changes made to your hosted zone. |

Errors: [`ConflictingDomainExists`](shapes-1.md#conflictingdomainexists), [`InvalidInput`](shapes-1.md#invalidinput), [`InvalidVPCId`](shapes-1.md#invalidvpcid), [`LimitsExceeded`](shapes-1.md#limitsexceeded), [`NoSuchHostedZone`](shapes-1.md#nosuchhostedzone), [`NotAuthorizedException`](shapes-1.md#notauthorizedexception), [`PriorRequestNotComplete`](shapes-1.md#priorrequestnotcomplete), [`PublicZoneVPCAssociation`](shapes-1.md#publiczonevpcassociation)

Example from the model (`smithy.api#examples` of `AssociateVPCWithHostedZone`, lines 2931-2950 of the model file, verbatim): To associate a VPC with a hosted zone

```json
          {
            "title": "To associate a VPC with a hosted zone",
            "documentation": "The following example associates the VPC with ID vpc-1a2b3c4d with the hosted zone with ID Z3M3LMPEXAMPLE.",
            "input": {
              "HostedZoneId": "Z3M3LMPEXAMPLE",
              "VPC": {
                "VPCId": "vpc-1a2b3c4d",
                "VPCRegion": "us-east-2"
              },
              "Comment": ""
            },
            "output": {
              "ChangeInfo": {
                "Status": "INSYNC",
                "Comment": "",
                "SubmittedAt": "2017-01-31T01:36:41.958Z",
                "Id": "/change/C3HC6WDB2UANE2"
              }
            }
          }
```

### `ChangeCidrCollection`

- Creates, changes, or deletes CIDR blocks within a collection. Contains authoritative IP information mapping blocks to one or multiple locations.<br>A change request can update multiple locations in a collection at a time, which is helpful if you want to move one or more CIDR blocks from one location to another in one transaction, without downtime.<br>Limits<br>The max number of CIDR blocks included in the request is 1000. As a result, big updates require multiple API calls.<br>PUT and DELETE_IF_EXISTS<br>Use `ChangeCidrCollection` to perform the following actions:<br>- `PUT`: Create a CIDR block within the specified collection.<br>- `DELETE_IF_EXISTS`: Delete an existing CIDR block from the collection.
- HTTP: `POST /2013-04-01/cidrcollection/{Id}` (success 200)
- CLI: `aws route53 change-cidr-collection`
- boto3: `change_cidr_collection` (client `route53`)
- IAM actions: `route53:ChangeCidrCollection`

Request (`ChangeCidrCollectionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes | pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | The UUID of the CIDR collection to update. |
| `CollectionVersion` | long | body | no | range 1.. | A sequential counter that Amazon Route 53 sets to 1 when you create a collection and increments it by 1 each time you update the collection.<br>We recommend that you use `ListCidrCollection` to get the current value of `CollectionVersion` for the collection that you want to update, and then include that value with the change request. This prevents Route 53 from overwriting an intervening update:<br>- If the value in the request matches the value of `CollectionVersion` in the collection, Route 53 updates the collection.<br>- If the value of `CollectionVersion` in the collection is greater than the value in the request, the collection was changed after you got the version number. Route 53 does not update the collection, and it returns a `CidrCollectionVersionMismatch` error. |
| `Changes` | list<[CidrCollectionChange](shapes-1.md#cidrcollectionchange)> | body | yes | length 1..1000 | Information about changes to a CIDR collection. |

Response (`ChangeCidrCollectionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | body | length 1..6500 | The ID that is returned by `ChangeCidrCollection`. You can use it as input to `GetChange` to see if a CIDR collection change has propagated or not. |

Errors: [`CidrBlockInUseException`](shapes-1.md#cidrblockinuseexception), [`CidrCollectionVersionMismatchException`](shapes-1.md#cidrcollectionversionmismatchexception), [`ConcurrentModification`](shapes-1.md#concurrentmodification), [`InvalidInput`](shapes-1.md#invalidinput), [`LimitsExceeded`](shapes-1.md#limitsexceeded), [`NoSuchCidrCollectionException`](shapes-1.md#nosuchcidrcollectionexception)

### `ChangeResourceRecordSets`

- Creates, changes, or deletes a resource record set, which contains authoritative DNS information for a specified domain name or subdomain name. For example, you can use `ChangeResourceRecordSets` to create a resource record set that routes traffic for test.example.com to a web server that has an IP address of 192.0.2.44.<br>Deleting Resource Record Sets<br>To delete a resource record set, you must specify all the same values that you specified when you created it.<br>Change Batches and Transactional Changes<br>The request body must include a document with a `ChangeResourceRecordSetsRequest` element. The request body contains a list of change items, known as a change batch. Change batches are considered transactional changes. Route 53 validates the changes in the request and then either makes all or none of the changes in the change batch request. This ensures that DNS routing isn't adversely affected by partial changes to the resource record sets in a hosted zone.<br>For example, suppose a change batch request contains two changes: it deletes the `CNAME` resource record set for www.example.com and creates an alias resource record set for www.example.com. If validation for both records succeeds, Route 53 deletes the first resource record set and creates the second resource record set in a single operation. If validation for either the `DELETE` or the `CREATE` action fails, then the request is canceled, and the original `CNAME` record continues to exist.<br>Note:<br>If you try to delete the same resource record set more than once in a single change batch, Route 53 returns an `InvalidChangeBatch` error.<br>Protected Resource Record Sets<br>If a resource record set protection exists for a name and type, Route 53 rejects any change in the change batch that creates, updates, or deletes a resource record set with that name and type. Because change batches are transactional, Route 53 rejects the entire request and returns an `InvalidChangeBatch` error. Route 53 identifies each protected resource record set in the error message and includes the protection's comment, if any. To make the change, first delete the protection by using `DeleteResourceRecordSetProtections`. To see which resource record sets are protected, use `ListResourceRecordSetProtections`.<br>Traffic Flow<br>To create resource record sets for complex routing configurations, use either the traffic flow visual editor in the Route 53 console or the API actions for traffic policies and traffic policy instances. Save the configuration as a traffic policy, then associate the traffic policy with one or more domain names (such as example.com) or subdomain names (such as www.example.com), in the same hosted zone or in multiple hosted zones. You can roll back the updates if the new configuration isn't performing as expected. For more information, see [Using Traffic Flow to Route DNS Traffic](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/traffic-flow.html) in the Amazon Route 53 Developer Guide.<br>Create, Delete, and Upsert<br>Use `ChangeResourceRecordsSetsRequest` to perform the following actions:<br>- `CREATE`: Creates a resource record set that has the specified values.<br>- `DELETE`: Deletes an existing resource record set that has the specified values.<br>- `UPSERT`: If a resource set doesn't exist, Route 53 creates it. If a resource set exists Route 53 updates it with the values in the request.<br>Syntaxes for Creating, Updating, and Deleting Resource Record Sets<br>The syntax for a request depends on the type of resource record set that you want to create, delete, or update, such as weighted, alias, or failover. The XML elements in your request must appear in the order listed in the syntax.<br>For an example for each type of resource record set, see "Examples."<br>Don't refer to the syntax in the "Parameter Syntax" section, which includes all of the elements for every kind of resource record set that you can create, delete, or update by using `ChangeResourceRecordSets`.<br>Change Propagation to Route 53 DNS Servers<br>When you submit a `ChangeResourceRecordSets` request, Route 53 propagates your changes to all of the Route 53 authoritative DNS servers managing the hosted zone. While your changes are propagating, `GetChange` returns a status of `PENDING`. When propagation is complete, `GetChange` returns a status of `INSYNC`. Changes generally propagate to all Route 53 name servers managing the hosted zone within 60 seconds. For more information, see [GetChange](https://docs.aws.amazon.com/Route53/latest/APIReference/API_GetChange.html).<br>Limits on ChangeResourceRecordSets Requests<br>For information about the limits on a `ChangeResourceRecordSets` request, see [Limits](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/DNSLimitations.html) in the Amazon Route 53 Developer Guide.
- HTTP: `POST /2013-04-01/hostedzone/{HostedZoneId}/rrset` (success 200)
- CLI: `aws route53 change-resource-record-sets`
- boto3: `change_resource_record_sets` (client `route53`)
- IAM actions: `route53:ChangeResourceRecordSets`

Request (`ChangeResourceRecordSetsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `HostedZoneId` | string | uri | yes | length 0..32 | The ID of the hosted zone that contains the resource record sets that you want to change. |
| `ChangeBatch` | [ChangeBatch](shapes-1.md#changebatch) | body | yes |  | A complex type that contains an optional comment and the `Changes` element. |

Response (`ChangeResourceRecordSetsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ChangeInfo` | [ChangeInfo](shapes-1.md#changeinfo) | body |  | A complex type that contains information about changes made to your hosted zone.<br>This element contains an ID that you use when performing a [GetChange](https://docs.aws.amazon.com/Route53/latest/APIReference/API_GetChange.html) action to get detailed information about the change. |

Errors: [`InvalidChangeBatch`](shapes-1.md#invalidchangebatch), [`InvalidInput`](shapes-1.md#invalidinput), [`NoSuchHealthCheck`](shapes-1.md#nosuchhealthcheck), [`NoSuchHostedZone`](shapes-1.md#nosuchhostedzone), [`PriorRequestNotComplete`](shapes-1.md#priorrequestnotcomplete)

Example from the model (`smithy.api#examples` of `ChangeResourceRecordSets`, lines 3486-3517 of the model file, verbatim): To create an alias resource record set

```json
          {
            "title": "To create an alias resource record set",
            "documentation": "The following example creates an alias resource record set that routes traffic to a CloudFront distribution.",
            "input": {
              "HostedZoneId": "Z3M3LMPEXAMPLE",
              "ChangeBatch": {
                "Comment": "CloudFront distribution for example.com",
                "Changes": [
                  {
                    "Action": "CREATE",
                    "ResourceRecordSet": {
                      "Name": "example.com",
                      "Type": "A",
                      "AliasTarget": {
                        "HostedZoneId": "Z2FDTNDATAQYW2",
                        "DNSName": "d123rk29d0stfj.cloudfront.net",
                        "EvaluateTargetHealth": false
                      }
                    }
                  }
                ]
              }
            },
            "output": {
              "ChangeInfo": {
                "Comment": "CloudFront distribution for example.com",
                "Id": "/change/C2682N5HXP0BZ4",
                "Status": "PENDING",
                "SubmittedAt": "2017-02-10T01:36:41.958Z"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `ChangeResourceRecordSets`, lines 3518-3565 of the model file, verbatim): To create failover alias resource record sets

```json
          {
            "title": "To create failover alias resource record sets",
            "documentation": "The following example creates primary and secondary failover alias resource record sets that route traffic to ELB load balancers. Traffic is generally routed to the primary resource, in the Ohio region. If that resource is unavailable, traffic is routed to the secondary resource, in the Oregon region.",
            "input": {
              "HostedZoneId": "Z3M3LMPEXAMPLE",
              "ChangeBatch": {
                "Comment": "Failover alias configuration for example.com",
                "Changes": [
                  {
                    "Action": "CREATE",
                    "ResourceRecordSet": {
                      "Name": "example.com",
                      "Type": "A",
                      "SetIdentifier": "Ohio region",
                      "Failover": "PRIMARY",
                      "AliasTarget": {
                        "HostedZoneId": "Z3AADJGX6KTTL2",
                        "DNSName": "example-com-123456789.us-east-2.elb.amazonaws.com ",
                        "EvaluateTargetHealth": true
                      }
                    }
                  },
                  {
                    "Action": "CREATE",
                    "ResourceRecordSet": {
                      "Name": "example.com",
                      "Type": "A",
                      "SetIdentifier": "Oregon region",
                      "Failover": "SECONDARY",
                      "AliasTarget": {
                        "HostedZoneId": "Z1H1FL5HABSF5",
                        "DNSName": "example-com-987654321.us-west-2.elb.amazonaws.com ",
                        "EvaluateTargetHealth": true
                      }
                    }
                  }
                ]
              }
            },
            "output": {
              "ChangeInfo": {
                "Comment": "Failover alias configuration for example.com",
                "Id": "/change/C2682N5HXP0BZ4",
                "Status": "PENDING",
                "SubmittedAt": "2017-02-10T01:36:41.958Z"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `ChangeResourceRecordSets`, lines 3566-3617 of the model file, verbatim): To create failover resource record sets

```json
          {
            "title": "To create failover resource record sets",
            "documentation": "The following example creates primary and secondary failover resource record sets that route traffic to EC2 instances. Traffic is generally routed to the primary resource, in the Ohio region. If that resource is unavailable, traffic is routed to the secondary resource, in the Oregon region.",
            "input": {
              "HostedZoneId": "Z3M3LMPEXAMPLE",
              "ChangeBatch": {
                "Comment": "Failover configuration for example.com",
                "Changes": [
                  {
                    "Action": "CREATE",
                    "ResourceRecordSet": {
                      "Name": "example.com",
                      "Type": "A",
                      "SetIdentifier": "Ohio region",
                      "Failover": "PRIMARY",
                      "TTL": 60,
                      "ResourceRecords": [
                        {
                          "Value": "192.0.2.44"
                        }
                      ],
                      "HealthCheckId": "abcdef11-2222-3333-4444-555555fedcba"
                    }
                  },
                  {
                    "Action": "CREATE",
                    "ResourceRecordSet": {
                      "Name": "example.com",
                      "Type": "A",
                      "SetIdentifier": "Oregon region",
                      "Failover": "SECONDARY",
                      "TTL": 60,
                      "ResourceRecords": [
                        {
                          "Value": "192.0.2.45"
                        }
                      ],
                      "HealthCheckId": "abcdef66-7777-8888-9999-000000fedcba"
                    }
                  }
                ]
              }
            },
            "output": {
              "ChangeInfo": {
                "Comment": "Failover configuration for example.com",
                "Id": "/change/C2682N5HXP0BZ4",
                "Status": "PENDING",
                "SubmittedAt": "2017-02-10T01:36:41.958Z"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `ChangeResourceRecordSets`, lines 3618-3701 of the model file, verbatim): To create geolocation alias resource record sets

```json
          {
            "title": "To create geolocation alias resource record sets",
            "documentation": "The following example creates four geolocation alias resource record sets that route traffic to ELB load balancers. Traffic is routed to one of four IP addresses, for North America (NA), for South America (SA), for Europe (EU), and for all other locations (*).",
            "input": {
              "HostedZoneId": "Z3M3LMPEXAMPLE",
              "ChangeBatch": {
                "Comment": "Geolocation alias configuration for example.com",
                "Changes": [
                  {
                    "Action": "CREATE",
                    "ResourceRecordSet": {
                      "Name": "example.com",
                      "Type": "A",
                      "SetIdentifier": "North America",
                      "GeoLocation": {
                        "ContinentCode": "NA"
                      },
                      "AliasTarget": {
                        "HostedZoneId": "Z3AADJGX6KTTL2",
                        "DNSName": "example-com-123456789.us-east-2.elb.amazonaws.com ",
                        "EvaluateTargetHealth": true
                      }
                    }
                  },
                  {
                    "Action": "CREATE",
                    "ResourceRecordSet": {
                      "Name": "example.com",
                      "Type": "A",
                      "SetIdentifier": "South America",
                      "GeoLocation": {
                        "ContinentCode": "SA"
                      },
                      "AliasTarget": {
                        "HostedZoneId": "Z2P70J7HTTTPLU",
                        "DNSName": "example-com-234567890.sa-east-1.elb.amazonaws.com ",
                        "EvaluateTargetHealth": true
                      }
                    }
                  },
                  {
                    "Action": "CREATE",
                    "ResourceRecordSet": {
                      "Name": "example.com",
                      "Type": "A",
                      "SetIdentifier": "Europe",
                      "GeoLocation": {
                        "ContinentCode": "EU"
                      },
                      "AliasTarget": {
                        "HostedZoneId": "Z215JYRZR1TBD5",
                        "DNSName": "example-com-234567890.eu-central-1.elb.amazonaws.com ",
                        "EvaluateTargetHealth": true
                      }
                    }
                  },
                  {
                    "Action": "CREATE",
                    "ResourceRecordSet": {
                      "Name": "example.com",
                      "Type": "A",
                      "SetIdentifier": "Other locations",
                      "GeoLocation": {
                        "CountryCode": "*"
                      },
                      "AliasTarget": {
                        "HostedZoneId": "Z1LMS91P8CMLE5",
                        "DNSName": "example-com-234567890.ap-southeast-1.elb.amazonaws.com ",
                        "EvaluateTargetHealth": true
                      }
                    }
                  }
                ]
              }
            },
            "output": {
              "ChangeInfo": {
                "Comment": "Geolocation alias configuration for example.com",
                "Id": "/change/C2682N5HXP0BZ4",
                "Status": "PENDING",
                "SubmittedAt": "2017-02-10T01:36:41.958Z"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `ChangeResourceRecordSets`, lines 3702-3789 of the model file, verbatim): To create geolocation resource record sets

```json
          {
            "title": "To create geolocation resource record sets",
            "documentation": "The following example creates four geolocation resource record sets that use IPv4 addresses to route traffic to resources such as web servers running on EC2 instances. Traffic is routed to one of four IP addresses, for North America (NA), for South America (SA), for Europe (EU), and for all other locations (*).",
            "input": {
              "HostedZoneId": "Z3M3LMPEXAMPLE",
              "ChangeBatch": {
                "Comment": "Geolocation configuration for example.com",
                "Changes": [
                  {
                    "Action": "CREATE",
                    "ResourceRecordSet": {
                      "Name": "example.com",
                      "Type": "A",
                      "SetIdentifier": "North America",
                      "GeoLocation": {
                        "ContinentCode": "NA"
                      },
                      "TTL": 60,
                      "ResourceRecords": [
                        {
                          "Value": "192.0.2.44"
                        }
                      ]
                    }
                  },
                  {
                    "Action": "CREATE",
                    "ResourceRecordSet": {
                      "Name": "example.com",
                      "Type": "A",
                      "SetIdentifier": "South America",
                      "GeoLocation": {
                        "ContinentCode": "SA"
                      },
                      "TTL": 60,
                      "ResourceRecords": [
                        {
                          "Value": "192.0.2.45"
                        }
                      ]
                    }
                  },
                  {
                    "Action": "CREATE",
                    "ResourceRecordSet": {
                      "Name": "example.com",
                      "Type": "A",
                      "SetIdentifier": "Europe",
                      "GeoLocation": {
                        "ContinentCode": "EU"
                      },
                      "TTL": 60,
                      "ResourceRecords": [
                        {
                          "Value": "192.0.2.46"
                        }
                      ]
                    }
                  },
                  {
                    "Action": "CREATE",
                    "ResourceRecordSet": {
                      "Name": "example.com",
                      "Type": "A",
                      "SetIdentifier": "Other locations",
                      "GeoLocation": {
                        "CountryCode": "*"
                      },
                      "TTL": 60,
                      "ResourceRecords": [
                        {
                          "Value": "192.0.2.47"
                        }
                      ]
                    }
                  }
                ]
              }
            },
            "output": {
              "ChangeInfo": {
                "Comment": "Geolocation configuration for example.com",
                "Id": "/change/C2682N5HXP0BZ4",
                "Status": "PENDING",
                "SubmittedAt": "2017-02-10T01:36:41.958Z"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `ChangeResourceRecordSets`, lines 3790-3837 of the model file, verbatim): To create latency alias resource record sets

```json
          {
            "title": "To create latency alias resource record sets",
            "documentation": "The following example creates two latency alias resource record sets that route traffic for example.com to ELB load balancers. Requests are routed either to the Ohio region or the Oregon region, depending on the latency between the user and those regions.",
            "input": {
              "HostedZoneId": "Z3M3LMPEXAMPLE",
              "ChangeBatch": {
                "Comment": "ELB load balancers for example.com",
                "Changes": [
                  {
                    "Action": "CREATE",
                    "ResourceRecordSet": {
                      "Name": "example.com",
                      "Type": "A",
                      "SetIdentifier": "Ohio region",
                      "Region": "us-east-2",
                      "AliasTarget": {
                        "HostedZoneId": "Z3AADJGX6KTTL2",
                        "DNSName": "example-com-123456789.us-east-2.elb.amazonaws.com ",
                        "EvaluateTargetHealth": true
                      }
                    }
                  },
                  {
                    "Action": "CREATE",
                    "ResourceRecordSet": {
                      "Name": "example.com",
                      "Type": "A",
                      "SetIdentifier": "Oregon region",
                      "Region": "us-west-2",
                      "AliasTarget": {
                        "HostedZoneId": "Z1H1FL5HABSF5",
                        "DNSName": "example-com-987654321.us-west-2.elb.amazonaws.com ",
                        "EvaluateTargetHealth": true
                      }
                    }
                  }
                ]
              }
            },
            "output": {
              "ChangeInfo": {
                "Comment": "ELB load balancers for example.com",
                "Id": "/change/C2682N5HXP0BZ4",
                "Status": "PENDING",
                "SubmittedAt": "2017-02-10T01:36:41.958Z"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `ChangeResourceRecordSets`, lines 3838-3889 of the model file, verbatim): To create latency resource record sets

```json
          {
            "title": "To create latency resource record sets",
            "documentation": "The following example creates two latency resource record sets that route traffic to EC2 instances. Traffic for example.com is routed either to the Ohio region or the Oregon region, depending on the latency between the user and those regions.",
            "input": {
              "HostedZoneId": "Z3M3LMPEXAMPLE",
              "ChangeBatch": {
                "Comment": "EC2 instances for example.com",
                "Changes": [
                  {
                    "Action": "CREATE",
                    "ResourceRecordSet": {
                      "Name": "example.com",
                      "Type": "A",
                      "SetIdentifier": "Ohio region",
                      "Region": "us-east-2",
                      "TTL": 60,
                      "ResourceRecords": [
                        {
                          "Value": "192.0.2.44"
                        }
                      ],
                      "HealthCheckId": "abcdef11-2222-3333-4444-555555fedcba"
                    }
                  },
                  {
                    "Action": "CREATE",
                    "ResourceRecordSet": {
                      "Name": "example.com",
                      "Type": "A",
                      "SetIdentifier": "Oregon region",
                      "Region": "us-west-2",
                      "TTL": 60,
                      "ResourceRecords": [
                        {
                          "Value": "192.0.2.45"
                        }
                      ],
                      "HealthCheckId": "abcdef66-7777-8888-9999-000000fedcba"
                    }
                  }
                ]
              }
            },
            "output": {
              "ChangeInfo": {
                "Comment": "EC2 instances for example.com",
                "Id": "/change/C2682N5HXP0BZ4",
                "Status": "PENDING",
                "SubmittedAt": "2017-02-10T01:36:41.958Z"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `ChangeResourceRecordSets`, lines 3890-3922 of the model file, verbatim): To create a basic resource record set

```json
          {
            "title": "To create a basic resource record set",
            "documentation": "The following example creates a resource record set that routes Internet traffic to a resource with an IP address of 192.0.2.44.",
            "input": {
              "HostedZoneId": "Z3M3LMPEXAMPLE",
              "ChangeBatch": {
                "Comment": "Web server for example.com",
                "Changes": [
                  {
                    "Action": "CREATE",
                    "ResourceRecordSet": {
                      "Name": "example.com",
                      "Type": "A",
                      "TTL": 60,
                      "ResourceRecords": [
                        {
                          "Value": "192.0.2.44"
                        }
                      ]
                    }
                  }
                ]
              }
            },
            "output": {
              "ChangeInfo": {
                "Comment": "Web server for example.com",
                "Id": "/change/C2682N5HXP0BZ4",
                "Status": "PENDING",
                "SubmittedAt": "2017-02-10T01:36:41.958Z"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `ChangeResourceRecordSets`, lines 3923-3970 of the model file, verbatim): To create weighted alias resource record sets

```json
          {
            "title": "To create weighted alias resource record sets",
            "documentation": "The following example creates two weighted alias resource record sets that route traffic to ELB load balancers. The resource with a Weight of 100 will get 1/3rd of traffic (100/100+200), and the other resource will get the rest of the traffic for example.com.",
            "input": {
              "HostedZoneId": "Z3M3LMPEXAMPLE",
              "ChangeBatch": {
                "Comment": "ELB load balancers for example.com",
                "Changes": [
                  {
                    "Action": "CREATE",
                    "ResourceRecordSet": {
                      "Name": "example.com",
                      "Type": "A",
                      "SetIdentifier": "Ohio region",
                      "Weight": 100,
                      "AliasTarget": {
                        "HostedZoneId": "Z3AADJGX6KTTL2",
                        "DNSName": "example-com-123456789.us-east-2.elb.amazonaws.com ",
                        "EvaluateTargetHealth": true
                      }
                    }
                  },
                  {
                    "Action": "CREATE",
                    "ResourceRecordSet": {
                      "Name": "example.com",
                      "Type": "A",
                      "SetIdentifier": "Oregon region",
                      "Weight": 200,
                      "AliasTarget": {
                        "HostedZoneId": "Z1H1FL5HABSF5",
                        "DNSName": "example-com-987654321.us-west-2.elb.amazonaws.com ",
                        "EvaluateTargetHealth": true
                      }
                    }
                  }
                ]
              }
            },
            "output": {
              "ChangeInfo": {
                "Comment": "ELB load balancers for example.com",
                "Id": "/change/C2682N5HXP0BZ4",
                "Status": "PENDING",
                "SubmittedAt": "2017-02-10T01:36:41.958Z"
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `ChangeResourceRecordSets`, lines 3971-4022 of the model file, verbatim): To create weighted resource record sets

```json
          {
            "title": "To create weighted resource record sets",
            "documentation": "The following example creates two weighted resource record sets. The resource with a Weight of 100 will get 1/3rd of traffic (100/100+200), and the other resource will get the rest of the traffic for example.com.",
            "input": {
              "HostedZoneId": "Z3M3LMPEXAMPLE",
              "ChangeBatch": {
                "Comment": "Web servers for example.com",
                "Changes": [
                  {
                    "Action": "CREATE",
                    "ResourceRecordSet": {
                      "Name": "example.com",
                      "Type": "A",
                      "SetIdentifier": "Seattle data center",
                      "Weight": 100,
                      "TTL": 60,
                      "ResourceRecords": [
                        {
                          "Value": "192.0.2.44"
                        }
                      ],
                      "HealthCheckId": "abcdef11-2222-3333-4444-555555fedcba"
                    }
                  },
                  {
                    "Action": "CREATE",
                    "ResourceRecordSet": {
                      "Name": "example.com",
                      "Type": "A",
                      "SetIdentifier": "Portland data center",
                      "Weight": 200,
                      "TTL": 60,
                      "ResourceRecords": [
                        {
                          "Value": "192.0.2.45"
                        }
                      ],
                      "HealthCheckId": "abcdef66-7777-8888-9999-000000fedcba"
                    }
                  }
                ]
              }
            },
            "output": {
              "ChangeInfo": {
                "Comment": "Web servers for example.com",
                "Id": "/change/C2682N5HXP0BZ4",
                "Status": "PENDING",
                "SubmittedAt": "2017-02-10T01:36:41.958Z"
              }
            }
          }
```

### `ChangeTagsForResource`

- Adds, edits, or deletes tags for a health check, a health check source, or a hosted zone.<br>For information about using tags for cost allocation, see [Using Cost Allocation Tags](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/cost-alloc-tags.html) in the Billing and Cost Management User Guide.
- HTTP: `POST /2013-04-01/tags/{ResourceType}/{ResourceId}` (success 200)
- CLI: `aws route53 change-tags-for-resource`
- boto3: `change_tags_for_resource` (client `route53`)
- IAM actions: `route53:ChangeTagsForResource`

Request (`ChangeTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceType` | [TagResourceType](shapes-2.md#tagresourcetype) | uri | yes |  | The type of the resource.<br>- The resource type for health checks is `healthcheck`.<br>- The resource type for health check sources is `healthchecksource`.<br>- The resource type for hosted zones is `hostedzone`. |
| `ResourceId` | string | uri | yes | length 0..64 | The ID of the resource for which you want to add, change, or delete tags. |
| `AddTags` | list<[Tag](shapes-2.md#tag)> | body | no | length 1..10 | A complex type that contains a list of the tags that you want to add to the specified health check, health check source, or hosted zone and/or the tags that you want to edit `Value` for.<br>You can add a maximum of 10 tags to a health check, a health check source, or a hosted zone. |
| `RemoveTagKeys` | list<string> | body | no | length 1..10 | A complex type that contains a list of the tags that you want to delete from the specified health check or hosted zone. You can specify up to 10 keys. |

Response (`ChangeTagsForResourceResponse`):

(no members)

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`NoSuchHealthCheck`](shapes-1.md#nosuchhealthcheck), [`NoSuchHealthCheckSource`](shapes-1.md#nosuchhealthchecksource), [`NoSuchHostedZone`](shapes-1.md#nosuchhostedzone), [`PriorRequestNotComplete`](shapes-1.md#priorrequestnotcomplete), [`ThrottlingException`](shapes-2.md#throttlingexception)

Example from the model (`smithy.api#examples` of `ChangeTagsForResource`, lines 4128-4149 of the model file, verbatim): To add or remove tags from a hosted zone or health check

```json
          {
            "title": "To add or remove tags from a hosted zone or health check",
            "documentation": "The following example adds two tags and removes one tag from the hosted zone with ID Z3M3LMPEXAMPLE.",
            "input": {
              "ResourceType": "hostedzone",
              "ResourceId": "Z3M3LMPEXAMPLE",
              "AddTags": [
                {
                  "Key": "apex",
                  "Value": "3874"
                },
                {
                  "Key": "acme",
                  "Value": "4938"
                }
              ],
              "RemoveTagKeys": [
                "Nadir"
              ]
            },
            "output": {}
          }
```

### `CreateCidrCollection`

- Creates a CIDR collection in the current Amazon Web Services account.
- HTTP: `POST /2013-04-01/cidrcollection` (success 201)
- CLI: `aws route53 create-cidr-collection`
- boto3: `create_cidr_collection` (client `route53`)
- IAM actions: `route53:CreateCidrCollection`

Request (`CreateCidrCollectionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | length 1..64; pattern `^[0-9A-Za-z_\-]+$` | A unique identifier for the account that can be used to reference the collection from other API calls. |
| `CallerReference` | string | body | yes | length 1..64; pattern `^\p{ASCII}+$` | A client-specific token that allows requests to be securely retried so that the intended outcome will only occur once, retries receive a similar response, and there are no additional edge cases to handle. |

Response (`CreateCidrCollectionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Collection` | [CidrCollection](shapes-1.md#cidrcollection) | body |  | A complex type that contains information about the CIDR collection. |
| `Location` | string | header `Location` | length 0..1024 | A unique URL that represents the location for the CIDR collection. |

Errors: [`CidrCollectionAlreadyExistsException`](shapes-1.md#cidrcollectionalreadyexistsexception), [`ConcurrentModification`](shapes-1.md#concurrentmodification), [`InvalidInput`](shapes-1.md#invalidinput), [`LimitsExceeded`](shapes-1.md#limitsexceeded)

### `CreateHealthCheck`

- Creates a new health check.<br>For information about adding health checks to resource record sets, see [HealthCheckId](https://docs.aws.amazon.com/Route53/latest/APIReference/API_ResourceRecordSet.html#Route53-Type-ResourceRecordSet-HealthCheckId) in [ChangeResourceRecordSets](https://docs.aws.amazon.com/Route53/latest/APIReference/API_ChangeResourceRecordSets.html).<br>ELB Load Balancers<br>If you're registering EC2 instances with an Elastic Load Balancing (ELB) load balancer, do not create Amazon Route 53 health checks for the EC2 instances. When you register an EC2 instance with a load balancer, you configure settings for an ELB health check, which performs a similar function to a Route 53 health check.<br>Private Hosted Zones<br>You can associate health checks with failover resource record sets in a private hosted zone. Note the following:<br>- For a public health check, Route 53 health checkers are outside the VPC. To check the health of an endpoint within a VPC by IP address, you must assign a public IP address to the instance in the VPC.<br>- To check the health of an endpoint within a VPC by using a private IP address, use a private endpoint health check (`EndpointType` of `PRIVATE`). For more information, see `CreateHealthCheckSource`.<br>- You can configure a health checker to check the health of an external resource that the instance relies on, such as a database server.<br>- You can create a CloudWatch metric, associate an alarm with the metric, and then create a health check that is based on the state of the alarm. For example, you might create a CloudWatch metric that checks the status of the Amazon EC2 `StatusCheckFailed` metric, add an alarm to the metric, and then create a health check that is based on the state of the alarm. For information about creating CloudWatch metrics and alarms by using the CloudWatch console, see the [Amazon CloudWatch User Guide](https://docs.aws.amazon.com/AmazonCloudWatch/latest/DeveloperGuide/WhatIsCloudWatch.html).
- HTTP: `POST /2013-04-01/healthcheck` (success 201)
- CLI: `aws route53 create-health-check`
- boto3: `create_health_check` (client `route53`)
- IAM actions: `route53:CreateHealthCheck`

Request (`CreateHealthCheckRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CallerReference` | string | body | yes | length 1..64 | A unique string that identifies the request and that allows you to retry a failed `CreateHealthCheck` request without the risk of creating two identical health checks:<br>- If you send a `CreateHealthCheck` request with the same `CallerReference` and settings as a previous request, and if the health check doesn't exist, Amazon Route 53 creates the health check. If the health check does exist, Route 53 returns the health check configuration in the response.<br>- If you send a `CreateHealthCheck` request with the same `CallerReference` as a deleted health check, regardless of the settings, Route 53 returns a `HealthCheckAlreadyExists` error.<br>- If you send a `CreateHealthCheck` request with the same `CallerReference` as an existing health check but with different settings, Route 53 returns a `HealthCheckAlreadyExists` error.<br>- If you send a `CreateHealthCheck` request with a unique `CallerReference` but settings identical to an existing health check, Route 53 creates the health check.<br>Route 53 does not store the `CallerReference` for a deleted health check indefinitely. The `CallerReference` for a deleted health check will be deleted after a number of days. |
| `HealthCheckConfig` | [HealthCheckConfig](shapes-1.md#healthcheckconfig) | body | yes |  | A complex type that contains settings for a new health check. |

Response (`CreateHealthCheckResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `HealthCheck` | [HealthCheck](shapes-2.md#healthcheck) | body |  | A complex type that contains identifying information about the health check. |
| `Location` | string | header `Location` | length 0..1024 | The unique URL representing the new health check. |

Errors: [`HealthCheckAlreadyExists`](shapes-1.md#healthcheckalreadyexists), [`InvalidInput`](shapes-1.md#invalidinput), [`TooManyHealthChecks`](shapes-2.md#toomanyhealthchecks)

### `CreateHealthCheckSource`

- Creates a health check source, which defines the virtual private cloud (VPC), subnets, and security groups from which Route 53 sends private endpoint health check requests. To use this operation, you must have the `route53:CreateHealthCheckSource` permission. You must also have permission to create a service-linked role.<br>Specify a VPC, one subnet in each Availability Zone that Route 53 uses for private endpoint health checks in the Amazon Web Services Region, and one or more security groups for each subnet. The security groups must allow outbound traffic to the endpoints that you want to check.<br>Route 53 creates a health check source asynchronously, and the initial `HealthCheckSourceStatus` is `CREATE_PENDING`. Call `GetHealthCheckSource` until the status is `CREATE_COMPLETED` before you create health checks that use the source. You can't change the configuration of a health check source after you create it.<br>If AWS Identity and Access Management (IAM) is still deleting the Route 53 service-linked role for your account, the request fails with `InvalidInput`. Retry after the deletion completes.
- HTTP: `POST /2013-04-01/healthchecksource` (success 201)
- CLI: `aws route53 create-health-check-source`
- boto3: `create_health_check_source` (client `route53`)
- IAM actions: `route53:ChangeTagsForResource`, `route53:CreateHealthCheckSource`

Request (`CreateHealthCheckSourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CallerReference` | string | body | no | length 1..64 | A unique, case-sensitive identifier that ensures that the operation completes no more than one time. If you retry a `CreateHealthCheckSource` request with the same `CallerReference` and the same settings as a previous request, Route 53 returns the existing health check source without creating a duplicate. If that health check source has a status of `CREATE_FAILED`, Route 53 tries to create it again. To create a new health check source after a failure, specify a new value for `CallerReference`. If a health check source with the same `CallerReference` already exists and the settings differ, Route 53 returns a `HealthCheckSourceAlreadyExists` error. |
| `HealthCheckSourceConfig` | [HealthCheckSourceConfig](shapes-2.md#healthchecksourceconfig) | body | yes |  | A complex type that contains the virtual private cloud (VPC), subnets, and security groups for the health check source. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | body | no | length 1..10 | A complex type that contains a list of the tags that you want to apply to the health check source when you create it. |

Response (`CreateHealthCheckSourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `HealthCheckSourceId` | string | body | length 1..64 | The ID of the new health check source. Route 53 assigns this ID when it creates the source. |
| `HealthCheckSourceStatus` | [HealthCheckSourceStatus](shapes-1.md#healthchecksourcestatus) | body |  | The current status of the health check source. Immediately after you create a health check source, the status is `CREATE_PENDING`. If the request is a retry with the same `CallerReference`, the status is the current status of the existing health check source. |
| `Location` | string | header `Location` | length 0..1024 | The unique URL representing the new health check source. |

Errors: [`HealthCheckSourceAlreadyExists`](shapes-1.md#healthchecksourcealreadyexists), [`InvalidInput`](shapes-1.md#invalidinput), [`InvalidVPCId`](shapes-1.md#invalidvpcid), [`TooManyHealthCheckSources`](shapes-2.md#toomanyhealthchecksources)

### `CreateHostedZone`

- Creates a new public or private hosted zone. You create records in a public hosted zone to define how you want to route traffic on the internet for a domain, such as example.com, and its subdomains (apex.example.com, acme.example.com). You create records in a private hosted zone to define how you want to route traffic for a domain and its subdomains within one or more Amazon Virtual Private Clouds (Amazon VPCs).<br>Important:<br>You can't convert a public hosted zone to a private hosted zone or vice versa. Instead, you must create a new hosted zone with the same name and create new resource record sets.<br>For more information about charges for hosted zones, see [Amazon Route 53 Pricing](http://aws.amazon.com/route53/pricing/).<br>Note the following:<br>- You can't create a hosted zone for a top-level domain (TLD) such as .com.<br>- For public hosted zones, Route 53 automatically creates a default SOA record and four NS records for the zone. For more information about SOA and NS records, see [NS and SOA Records that Route 53 Creates for a Hosted Zone](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/SOA-NSrecords.html) in the Amazon Route 53 Developer Guide.<br>If you want to use the same name servers for multiple public hosted zones, you can optionally associate a reusable delegation set with the hosted zone. See the `DelegationSetId` element.<br>- If your domain is registered with a registrar other than Route 53, you must update the name servers with your registrar to make Route 53 the DNS service for the domain. For more information, see [Migrating DNS Service for an Existing Domain to Amazon Route 53](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/MigratingDNS.html) in the Amazon Route 53 Developer Guide.<br>When you submit a `CreateHostedZone` request, the initial status of the hosted zone is `PENDING`. For public hosted zones, this means that the NS and SOA records are not yet available on all Route 53 DNS servers. When the NS and SOA records are available, the status of the zone changes to `INSYNC`.<br>The `CreateHostedZone` request requires the caller to have an `ec2:DescribeVpcs` permission.<br>Note:<br>When creating private hosted zones, the Amazon VPC must belong to the same partition where the hosted zone is created. A partition is a group of Amazon Web Services Regions. Each Amazon Web Services account is scoped to one partition.<br>The following are the supported partitions:<br>- `aws` - Amazon Web Services Regions<br>- `aws-cn` - China Regions<br>- `aws-us-gov` - Amazon Web Services GovCloud (US) Region<br>For more information, see [Access Management](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference.
- HTTP: `POST /2013-04-01/hostedzone` (success 201)
- CLI: `aws route53 create-hosted-zone`
- boto3: `create_hosted_zone` (client `route53`)
- IAM actions: `route53:CreateHostedZone`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `ec2:DescribeVpcs`

Request (`CreateHostedZoneRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | length 0..1024 | The name of the domain. Specify a fully qualified domain name, for example, www.example.com. The trailing dot is optional; Amazon Route 53 assumes that the domain name is fully qualified. This means that Route 53 treats www.example.com (without a trailing dot) and www.example.com. (with a trailing dot) as identical.<br>If you're creating a public hosted zone, this is the name you have registered with your DNS registrar. If your domain name is registered with a registrar other than Route 53, change the name servers for your domain to the set of `NameServers` that `CreateHostedZone` returns in `DelegationSet`. |
| `VPC` | [VPC](shapes-2.md#vpc) | body | no |  | (Private hosted zones only) A complex type that contains information about the Amazon VPC that you're associating with this hosted zone.<br>You can specify only one Amazon VPC when you create a private hosted zone. If you are associating a VPC with a hosted zone with this request, the paramaters `VPCId` and `VPCRegion` are also required.<br>To associate additional Amazon VPCs with the hosted zone, use [AssociateVPCWithHostedZone](https://docs.aws.amazon.com/Route53/latest/APIReference/API_AssociateVPCWithHostedZone.html) after you create a hosted zone. |
| `CallerReference` | string | body | yes | length 1..128 | A unique string that identifies the request and that allows failed `CreateHostedZone` requests to be retried without the risk of executing the operation twice. You must use a unique `CallerReference` string every time you submit a `CreateHostedZone` request. `CallerReference` can be any unique string, for example, a date/time stamp. |
| `HostedZoneConfig` | [HostedZoneConfig](shapes-1.md#hostedzoneconfig) | body | no |  | (Optional) A complex type that contains the following optional values:<br>- For public and private hosted zones, an optional comment<br>- For private hosted zones, an optional `PrivateZone` element<br>If you don't specify a comment or the `PrivateZone` element, omit `HostedZoneConfig` and the other elements. |
| `DelegationSetId` | string | body | no | length 0..32 | If you want to associate a reusable delegation set with this hosted zone, the ID that Amazon Route 53 assigned to the reusable delegation set when you created it. For more information about reusable delegation sets, see [CreateReusableDelegationSet](https://docs.aws.amazon.com/Route53/latest/APIReference/API_CreateReusableDelegationSet.html).<br>If you are using a reusable delegation set to create a public hosted zone for a subdomain, make sure that the parent hosted zone doesn't use one or more of the same name servers. If you have overlapping nameservers, the operation will cause a `ConflictingDomainsExist` error. |
| `EnablePublicDNSFallback` | boolean | body | no |  | Specifies whether to enable public DNS fallback for the hosted zone. When public DNS fallback is enabled and a query for a domain name in the private hosted zone matches no existing name (`NXDOMAIN`), Route 53 retries the query against public DNS instead of returning a negative response. Fallback does not occur when the name exists but has no record of the requested type.<br>Set to `true` to enable public DNS fallback, or `false` to disable it. The default is `false`.<br>Public DNS fallback is supported only for private hosted zones. If you specify `true` for a public hosted zone, the request fails with an `InvalidInput` error. |
| `ChangeGuardrails` | list<[ChangeGuardrail](shapes-1.md#changeguardrail)> | body | no | length 1.. | Specify the optional Change Guardrails to turn on for the hosted zone. Each entry specifies the name and status of a guardrail. For the guardrail names and statuses, see `ChangeGuardrail`.<br>Route 53 turns on the guardrails that the tier of the hosted zone includes, so you don't need to specify them. If you turn on a guardrail that the tier doesn't offer, Route 53 returns an `InvalidInput` error. |

Response (`CreateHostedZoneResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `HostedZone` | [HostedZone](shapes-1.md#hostedzone) | body |  | A complex type that contains general information about the hosted zone. |
| `ChangeInfo` | [ChangeInfo](shapes-1.md#changeinfo) | body |  | A complex type that contains information about the `CreateHostedZone` request. |
| `DelegationSet` | [DelegationSet](shapes-1.md#delegationset) | body |  | A complex type that describes the name servers for this hosted zone. |
| `VPC` | [VPC](shapes-2.md#vpc) | body |  | A complex type that contains information about an Amazon VPC that you associated with this hosted zone. |
| `Location` | string | header `Location` | length 0..1024 | The unique URL representing the new hosted zone. |

Errors: [`ConflictingDomainExists`](shapes-1.md#conflictingdomainexists), [`DelegationSetNotAvailable`](shapes-1.md#delegationsetnotavailable), [`DelegationSetNotReusable`](shapes-1.md#delegationsetnotreusable), [`HostedZoneAlreadyExists`](shapes-1.md#hostedzonealreadyexists), [`InvalidDomainName`](shapes-1.md#invaliddomainname), [`InvalidInput`](shapes-1.md#invalidinput), [`InvalidVPCId`](shapes-1.md#invalidvpcid), [`NoSuchDelegationSet`](shapes-1.md#nosuchdelegationset), [`TooManyHostedZones`](shapes-2.md#toomanyhostedzones)

### `CreateKeySigningKey`

- Creates a new key-signing key (KSK) associated with a hosted zone. You can only have two KSKs per hosted zone.
- HTTP: `POST /2013-04-01/keysigningkey` (success 201)
- CLI: `aws route53 create-key-signing-key`
- boto3: `create_key_signing_key` (client `route53`)
- IAM actions: `route53:CreateKeySigningKey`

Request (`CreateKeySigningKeyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CallerReference` | string | body | yes | length 1..128 | A unique string that identifies the request. |
| `HostedZoneId` | string | body | yes | length 0..32 | The unique string (ID) used to identify a hosted zone. |
| `KeyManagementServiceArn` | string | body | yes |  | The Amazon resource name (ARN) for a customer managed key in Key Management Service (KMS). The `KeyManagementServiceArn` must be unique for each key-signing key (KSK) in a single hosted zone. To see an example of `KeyManagementServiceArn` that grants the correct permissions for DNSSEC, scroll down to Example.<br>You must configure the customer managed customer managed key as follows:<br>Status<br>Enabled<br>Key spec<br>ECC_NIST_P256<br>Key usage<br>Sign and verify<br>Key policy<br>The key policy must give permission for the following actions:<br>- DescribeKey<br>- GetPublicKey<br>- Sign<br>The key policy must also include the Amazon Route 53 service in the principal for your account. Specify the following:<br>- `"Service": "dnssec-route53.amazonaws.com"`<br>For more information about working with a customer managed key in KMS, see [Key Management Service concepts](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html). |
| `Name` | string | body | yes | length 3..128 | A string used to identify a key-signing key (KSK). `Name` can include numbers, letters, and underscores (\_). `Name` must be unique for each key-signing key in the same hosted zone. |
| `Status` | string | body | yes | length 5..150 | A string specifying the initial status of the key-signing key (KSK). You can set the value to `ACTIVE` or `INACTIVE`. |

Response (`CreateKeySigningKeyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ChangeInfo` | [ChangeInfo](shapes-1.md#changeinfo) | body |  |  |
| `KeySigningKey` | [KeySigningKey](shapes-1.md#keysigningkey) | body |  | The key-signing key (KSK) that the request creates. |
| `Location` | string | header `Location` | length 0..1024 | The unique URL representing the new key-signing key (KSK). |

Errors: [`ConcurrentModification`](shapes-1.md#concurrentmodification), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidInput`](shapes-1.md#invalidinput), [`InvalidKeySigningKeyName`](shapes-1.md#invalidkeysigningkeyname), [`InvalidKeySigningKeyStatus`](shapes-1.md#invalidkeysigningkeystatus), [`InvalidKMSArn`](shapes-1.md#invalidkmsarn), [`InvalidSigningStatus`](shapes-1.md#invalidsigningstatus), [`KeySigningKeyAlreadyExists`](shapes-1.md#keysigningkeyalreadyexists), [`NoSuchHostedZone`](shapes-1.md#nosuchhostedzone), [`TooManyKeySigningKeys`](shapes-2.md#toomanykeysigningkeys)

### `CreateQueryLoggingConfig`

- Creates a configuration for DNS query logging. After you create a query logging configuration, Amazon Route 53 begins to publish log data to an Amazon CloudWatch Logs log group.<br>DNS query logs contain information about the queries that Route 53 receives for a specified public hosted zone, such as the following:<br>- Route 53 edge location that responded to the DNS query<br>- Domain or subdomain that was requested<br>- DNS record type, such as A or AAAA<br>- DNS response code, such as `NoError` or `ServFail`<br>Log Group and Resource Policy<br>Before you create a query logging configuration, perform the following operations.<br>Note:<br>If you create a query logging configuration using the Route 53 console, Route 53 performs these operations automatically.<br>- Create a CloudWatch Logs log group, and make note of the ARN, which you specify when you create a query logging configuration. Note the following:<br>- You must create the log group in the us-east-1 region.<br>- You must use the same Amazon Web Services account to create the log group and the hosted zone that you want to configure query logging for.<br>- When you create log groups for query logging, we recommend that you use a consistent prefix, for example:<br>`/aws/route53/hosted zone name`<br>In the next step, you'll create a resource policy, which controls access to one or more log groups and the associated Amazon Web Services resources, such as Route 53 hosted zones. There's a limit on the number of resource policies that you can create, so we recommend that you use a consistent prefix so you can use the same resource policy for all the log groups that you create for query logging.<br>- Create a CloudWatch Logs resource policy, and give it the permissions that Route 53 needs to create log streams and to send query logs to log streams. You must create the CloudWatch Logs resource policy in the us-east-1 region. For the value of `Resource`, specify the ARN for the log group that you created in the previous step. To use the same resource policy for all the CloudWatch Logs log groups that you created for query logging configurations, replace the hosted zone name with `*`, for example:<br>`arn:aws:logs:us-east-1:123412341234:log-group:/aws/route53/*`<br>To avoid the confused deputy problem, a security issue where an entity without a permission for an action can coerce a more-privileged entity to perform it, you can optionally limit the permissions that a service has to a resource in a resource-based policy by supplying the following values:<br>- For `aws:SourceArn`, supply the hosted zone ARN used in creating the query logging configuration. For example, `aws:SourceArn: arn:aws:route53:::hostedzone/hosted zone ID`.<br>- For `aws:SourceAccount`, supply the account ID for the account that creates the query logging configuration. For example, `aws:SourceAccount:111111111111`.<br>For more information, see [The confused deputy problem](https://docs.aws.amazon.com/IAM/latest/UserGuide/confused-deputy.html) in the Amazon Web Services IAM User Guide.<br>Note:<br>You can't use the CloudWatch console to create or edit a resource policy. You must use the CloudWatch API, one of the Amazon Web Services SDKs, or the CLI.<br>Log Streams and Edge Locations<br>When Route 53 finishes creating the configuration for DNS query logging, it does the following:<br>- Creates a log stream for an edge location the first time that the edge location responds to DNS queries for the specified hosted zone. That log stream is used to log all queries that Route 53 responds to for that edge location.<br>- Begins to send query logs to the applicable log stream.<br>The name of each log stream is in the following format:<br>`hosted zone ID/edge location code`<br>The edge location code is a three-letter code and an arbitrarily assigned number, for example, DFW3. The three-letter code typically corresponds with the International Air Transport Association airport code for an airport near the edge location. (These abbreviations might change in the future.) For a list of edge locations, see "The Route 53 Global Network" on the [Route 53 Product Details](http://aws.amazon.com/route53/details/) page.<br>Queries That Are Logged<br>Query logs contain only the queries that DNS resolvers forward to Route 53. If a DNS resolver has already cached the response to a query (such as the IP address for a load balancer for example.com), the resolver will continue to return the cached response. It doesn't forward another query to Route 53 until the TTL for the corresponding resource record set expires. Depending on how many DNS queries are submitted for a resource record set, and depending on the TTL for that resource record set, query logs might contain information about only one query out of every several thousand queries that are submitted to DNS. For more information about how DNS works, see [Routing Internet Traffic to Your Website or Web Application](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/welcome-dns-service.html) in the Amazon Route 53 Developer Guide.<br>Log File Format<br>For a list of the values in each query log and the format of each value, see [Logging DNS Queries](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/query-logs.html) in the Amazon Route 53 Developer Guide.<br>Pricing<br>For information about charges for query logs, see [Amazon CloudWatch Pricing](http://aws.amazon.com/cloudwatch/pricing/).<br>How to Stop Logging<br>If you want Route 53 to stop sending query logs to CloudWatch Logs, delete the query logging configuration. For more information, see [DeleteQueryLoggingConfig](https://docs.aws.amazon.com/Route53/latest/APIReference/API_DeleteQueryLoggingConfig.html).
- HTTP: `POST /2013-04-01/queryloggingconfig` (success 201)
- CLI: `aws route53 create-query-logging-config`
- boto3: `create_query_logging_config` (client `route53`)
- IAM actions: `route53:CreateQueryLoggingConfig`

Request (`CreateQueryLoggingConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `HostedZoneId` | string | body | yes | length 0..32 | The ID of the hosted zone that you want to log queries for. You can log queries only for public hosted zones. |
| `CloudWatchLogsLogGroupArn` | string | body | yes |  | The Amazon Resource Name (ARN) for the log group that you want to Amazon Route 53 to send query logs to. This is the format of the ARN:<br>arn:aws:logs:region:account-id:log-group:log_group_name<br>To get the ARN for a log group, you can use the CloudWatch console, the [DescribeLogGroups](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_DescribeLogGroups.html) API action, the [describe-log-groups](https://docs.aws.amazon.com/cli/latest/reference/logs/describe-log-groups.html) command, or the applicable command in one of the Amazon Web Services SDKs. |

Response (`CreateQueryLoggingConfigResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `QueryLoggingConfig` | [QueryLoggingConfig](shapes-1.md#queryloggingconfig) | body |  | A complex type that contains the ID for a query logging configuration, the ID of the hosted zone that you want to log queries for, and the ARN for the log group that you want Amazon Route 53 to send query logs to. |
| `Location` | string | header `Location` | length 0..1024 | The unique URL representing the new query logging configuration. |

Errors: [`ConcurrentModification`](shapes-1.md#concurrentmodification), [`InsufficientCloudWatchLogsResourcePolicy`](shapes-1.md#insufficientcloudwatchlogsresourcepolicy), [`InvalidInput`](shapes-1.md#invalidinput), [`NoSuchCloudWatchLogsLogGroup`](shapes-1.md#nosuchcloudwatchlogsloggroup), [`NoSuchHostedZone`](shapes-1.md#nosuchhostedzone), [`QueryLoggingConfigAlreadyExists`](shapes-1.md#queryloggingconfigalreadyexists)

### `CreateResourceRecordSetProtections`

- Creates one or more resource record set protections in a hosted zone. A protection applies to every resource record set in the hosted zone that has the specified name and type. While a protection exists, Route 53 rejects any `ChangeResourceRecordSets` request that creates, updates, or deletes a resource record set with that name and type, and returns an `InvalidChangeBatch` error. To change a protected resource record set, first delete its protection by using `DeleteResourceRecordSetProtections`.<br>You can create a protection for a name and type that doesn't have a resource record set yet. In that case, Route 53 also rejects requests to create that resource record set.<br>You can't delete a hosted zone that has protections. To delete the hosted zone, first delete all of its protections by using `DeleteResourceRecordSetProtections`.<br>The request is atomic. Route 53 either creates all of the protections in the request or none of them. If one or more entries fail, the response is an error that lists the failing entries and the reason that each one failed. Route 53 checks for invalid entries before it checks for existing protections, so if any entry is invalid, the error lists only the invalid entries.<br>The error that Route 53 returns depends on the failures:<br>- If every entry already has a protection, Route 53 returns a `ProtectionAlreadyExists` error.<br>- For any other combination of failures, Route 53 returns an `InvalidResourceRecordSetProtectionBatch` error.<br>You can specify up to 100 protections in one request. The number of protections that you can have in a hosted zone is limited by a quota. If the request would exceed that quota, Route 53 returns a `LimitsExceeded` error.
- HTTP: `POST /2013-04-01/hostedzone/{HostedZoneId}/rrsetprotection` (success 200)
- CLI: `aws route53 create-resource-record-set-protections`
- boto3: `create_resource_record_set_protections` (client `route53`)
- IAM actions: `route53:CreateResourceRecordSetProtections`

Request (`CreateResourceRecordSetProtectionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `HostedZoneId` | string | uri | yes | length 0..32 | The ID of the hosted zone that contains the resource record sets that you want to protect. |
| `Protections` | list<[ResourceRecordSetProtectionConfig](shapes-1.md#resourcerecordsetprotectionconfig)> | body | yes | length 1.. | The protections to create. Each entry specifies a resource record set name and type, and an optional comment. The list must contain at least one entry and can contain up to 100 entries. Each name and type can appear only once in the list. |

Response (`CreateResourceRecordSetProtectionsResponse`):

(no members)

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`InvalidResourceRecordSetProtectionBatch`](shapes-1.md#invalidresourcerecordsetprotectionbatch), [`LimitsExceeded`](shapes-1.md#limitsexceeded), [`NoSuchHostedZone`](shapes-1.md#nosuchhostedzone), [`PriorRequestNotComplete`](shapes-1.md#priorrequestnotcomplete), [`ProtectionAlreadyExists`](shapes-1.md#protectionalreadyexists)

### `CreateReusableDelegationSet`

- Creates a delegation set (a group of four name servers) that can be reused by multiple hosted zones that were created by the same Amazon Web Services account.<br>You can also create a reusable delegation set that uses the four name servers that are associated with an existing hosted zone. Specify the hosted zone ID in the `CreateReusableDelegationSet` request.<br>Note:<br>You can't associate a reusable delegation set with a private hosted zone.<br>For information about using a reusable delegation set to configure white label name servers, see [Configuring White Label Name Servers](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/white-label-name-servers.html).<br>The process for migrating existing hosted zones to use a reusable delegation set is comparable to the process for configuring white label name servers. You need to perform the following steps:<br>- Create a reusable delegation set.<br>- Recreate hosted zones, and reduce the TTL to 60 seconds or less.<br>- Recreate resource record sets in the new hosted zones.<br>- Change the registrar's name servers to use the name servers for the new hosted zones.<br>- Monitor traffic for the website or application.<br>- Change TTLs back to their original values.<br>If you want to migrate existing hosted zones to use a reusable delegation set, the existing hosted zones can't use any of the name servers that are assigned to the reusable delegation set. If one or more hosted zones do use one or more name servers that are assigned to the reusable delegation set, you can do one of the following:<br>- For small numbers of hosted zones—up to a few hundred—it's relatively easy to create reusable delegation sets until you get one that has four name servers that don't overlap with any of the name servers in your hosted zones.<br>- For larger numbers of hosted zones, the easiest solution is to use more than one reusable delegation set.<br>- For larger numbers of hosted zones, you can also migrate hosted zones that have overlapping name servers to hosted zones that don't have overlapping name servers, then migrate the hosted zones again to use the reusable delegation set.
- HTTP: `POST /2013-04-01/delegationset` (success 201)
- CLI: `aws route53 create-reusable-delegation-set`
- boto3: `create_reusable_delegation_set` (client `route53`)
- IAM actions: `route53:CreateReusableDelegationSet`

Request (`CreateReusableDelegationSetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CallerReference` | string | body | yes | length 1..128 | A unique string that identifies the request, and that allows you to retry failed `CreateReusableDelegationSet` requests without the risk of executing the operation twice. You must use a unique `CallerReference` string every time you submit a `CreateReusableDelegationSet` request. `CallerReference` can be any unique string, for example a date/time stamp. |
| `HostedZoneId` | string | body | no | length 0..32 | If you want to mark the delegation set for an existing hosted zone as reusable, the ID for that hosted zone. |

Response (`CreateReusableDelegationSetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DelegationSet` | [DelegationSet](shapes-1.md#delegationset) | body |  | A complex type that contains name server information. |
| `Location` | string | header `Location` | length 0..1024 | The unique URL representing the new reusable delegation set. |

Errors: [`DelegationSetAlreadyCreated`](shapes-1.md#delegationsetalreadycreated), [`DelegationSetAlreadyReusable`](shapes-1.md#delegationsetalreadyreusable), [`DelegationSetNotAvailable`](shapes-1.md#delegationsetnotavailable), [`HostedZoneNotFound`](shapes-1.md#hostedzonenotfound), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidInput`](shapes-1.md#invalidinput), [`LimitsExceeded`](shapes-1.md#limitsexceeded)

### `CreateTrafficPolicy`

- Creates a traffic policy, which you use to create multiple DNS resource record sets for one domain name (such as example.com) or one subdomain name (such as www.example.com).
- HTTP: `POST /2013-04-01/trafficpolicy` (success 201)
- CLI: `aws route53 create-traffic-policy`
- boto3: `create_traffic_policy` (client `route53`)
- IAM actions: `route53:CreateTrafficPolicy`

Request (`CreateTrafficPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | length 0..512 | The name of the traffic policy. |
| `Document` | string | body | yes | length 0..102400 | The definition of this traffic policy in JSON format. For more information, see [Traffic Policy Document Format](https://docs.aws.amazon.com/Route53/latest/APIReference/api-policies-traffic-policy-document-format.html). |
| `Comment` | string | body | no | length 0..1024 | (Optional) Any comments that you want to include about the traffic policy. |

Response (`CreateTrafficPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TrafficPolicy` | [TrafficPolicy](shapes-2.md#trafficpolicy) | body |  | A complex type that contains settings for the new traffic policy. |
| `Location` | string | header `Location` | length 0..1024 | A unique URL that represents a new traffic policy. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`InvalidTrafficPolicyDocument`](shapes-1.md#invalidtrafficpolicydocument), [`TooManyTrafficPolicies`](shapes-2.md#toomanytrafficpolicies), [`TrafficPolicyAlreadyExists`](shapes-2.md#trafficpolicyalreadyexists)

### `CreateTrafficPolicyInstance`

- Creates resource record sets in a specified hosted zone based on the settings in a specified traffic policy version. In addition, `CreateTrafficPolicyInstance` associates the resource record sets with a specified domain name (such as example.com) or subdomain name (such as www.example.com). Amazon Route 53 responds to DNS queries for the domain or subdomain name by using the resource record sets that `CreateTrafficPolicyInstance` created.<br>Note:<br>After you submit an `CreateTrafficPolicyInstance` request, there's a brief delay while Amazon Route 53 creates the resource record sets that are specified in the traffic policy definition. Use `GetTrafficPolicyInstance` with the `id` of new traffic policy instance to confirm that the `CreateTrafficPolicyInstance` request completed successfully. For more information, see the `State` response element.
- HTTP: `POST /2013-04-01/trafficpolicyinstance` (success 201)
- CLI: `aws route53 create-traffic-policy-instance`
- boto3: `create_traffic_policy_instance` (client `route53`)
- IAM actions: `route53:CreateTrafficPolicyInstance`

Request (`CreateTrafficPolicyInstanceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `HostedZoneId` | string | body | yes | length 0..32 | The ID of the hosted zone that you want Amazon Route 53 to create resource record sets in by using the configuration in a traffic policy. |
| `Name` | string | body | yes | length 0..1024 | The domain name (such as example.com) or subdomain name (such as www.example.com) for which Amazon Route 53 responds to DNS queries by using the resource record sets that Route 53 creates for this traffic policy instance. |
| `TTL` | long | body | yes | range 0..2147483647 | (Optional) The TTL that you want Amazon Route 53 to assign to all of the resource record sets that it creates in the specified hosted zone. |
| `TrafficPolicyId` | string | body | yes | length 1..36 | The ID of the traffic policy that you want to use to create resource record sets in the specified hosted zone. |
| `TrafficPolicyVersion` | integer | body | yes | range 1..1000 | The version of the traffic policy that you want to use to create resource record sets in the specified hosted zone. |

Response (`CreateTrafficPolicyInstanceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TrafficPolicyInstance` | [TrafficPolicyInstance](shapes-2.md#trafficpolicyinstance) | body |  | A complex type that contains settings for the new traffic policy instance. |
| `Location` | string | header `Location` | length 0..1024 | A unique URL that represents a new traffic policy instance. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`NoSuchHostedZone`](shapes-1.md#nosuchhostedzone), [`NoSuchTrafficPolicy`](shapes-1.md#nosuchtrafficpolicy), [`TooManyTrafficPolicyInstances`](shapes-2.md#toomanytrafficpolicyinstances), [`TrafficPolicyInstanceAlreadyExists`](shapes-2.md#trafficpolicyinstancealreadyexists)

### `CreateTrafficPolicyVersion`

- Creates a new version of an existing traffic policy. When you create a new version of a traffic policy, you specify the ID of the traffic policy that you want to update and a JSON-formatted document that describes the new version. You use traffic policies to create multiple DNS resource record sets for one domain name (such as example.com) or one subdomain name (such as www.example.com). You can create a maximum of 1000 versions of a traffic policy. If you reach the limit and need to create another version, you'll need to start a new traffic policy.
- HTTP: `POST /2013-04-01/trafficpolicy/{Id}` (success 201)
- CLI: `aws route53 create-traffic-policy-version`
- boto3: `create_traffic_policy_version` (client `route53`)
- IAM actions: `route53:CreateTrafficPolicyVersion`

Request (`CreateTrafficPolicyVersionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes | length 1..36 | The ID of the traffic policy for which you want to create a new version. |
| `Document` | string | body | yes | length 0..102400 | The definition of this version of the traffic policy, in JSON format. You specified the JSON in the `CreateTrafficPolicyVersion` request. For more information about the JSON format, see [CreateTrafficPolicy](https://docs.aws.amazon.com/Route53/latest/APIReference/API_CreateTrafficPolicy.html). |
| `Comment` | string | body | no | length 0..1024 | The comment that you specified in the `CreateTrafficPolicyVersion` request, if any. |

Response (`CreateTrafficPolicyVersionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TrafficPolicy` | [TrafficPolicy](shapes-2.md#trafficpolicy) | body |  | A complex type that contains settings for the new version of the traffic policy. |
| `Location` | string | header `Location` | length 0..1024 | A unique URL that represents a new traffic policy version. |

Errors: [`ConcurrentModification`](shapes-1.md#concurrentmodification), [`InvalidInput`](shapes-1.md#invalidinput), [`InvalidTrafficPolicyDocument`](shapes-1.md#invalidtrafficpolicydocument), [`NoSuchTrafficPolicy`](shapes-1.md#nosuchtrafficpolicy), [`TooManyTrafficPolicyVersionsForCurrentPolicy`](shapes-2.md#toomanytrafficpolicyversionsforcurrentpolicy)

### `CreateVPCAssociationAuthorization`

- Authorizes the Amazon Web Services account that created a specified VPC to submit an `AssociateVPCWithHostedZone` request to associate the VPC with a specified hosted zone that was created by a different account. To submit a `CreateVPCAssociationAuthorization` request, you must use the account that created the hosted zone. After you authorize the association, use the account that created the VPC to submit an `AssociateVPCWithHostedZone` request.<br>Note:<br>If you want to associate multiple VPCs that you created by using one account with a hosted zone that you created by using a different account, you must submit one authorization request for each VPC.
- HTTP: `POST /2013-04-01/hostedzone/{HostedZoneId}/authorizevpcassociation` (success 200)
- CLI: `aws route53 create-vpc-association-authorization`
- boto3: `create_vpc_association_authorization` (client `route53`)
- IAM actions: `route53:CreateVPCAssociationAuthorization`

Request (`CreateVPCAssociationAuthorizationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `HostedZoneId` | string | uri | yes | length 0..32 | The ID of the private hosted zone that you want to authorize associating a VPC with. |
| `VPC` | [VPC](shapes-2.md#vpc) | body | yes |  | A complex type that contains the VPC ID and region for the VPC that you want to authorize associating with your hosted zone. |

Response (`CreateVPCAssociationAuthorizationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `HostedZoneId` | string | body | length 0..32 | The ID of the hosted zone that you authorized associating a VPC with. |
| `VPC` | [VPC](shapes-2.md#vpc) | body |  | The VPC that you authorized associating with a hosted zone. |

Errors: [`ConcurrentModification`](shapes-1.md#concurrentmodification), [`InvalidInput`](shapes-1.md#invalidinput), [`InvalidVPCId`](shapes-1.md#invalidvpcid), [`NoSuchHostedZone`](shapes-1.md#nosuchhostedzone), [`TooManyVPCAssociationAuthorizations`](shapes-2.md#toomanyvpcassociationauthorizations)

### `DeactivateKeySigningKey`

- Deactivates a key-signing key (KSK) so that it will not be used for signing by DNSSEC. This operation changes the KSK status to `INACTIVE`.
- HTTP: `POST /2013-04-01/keysigningkey/{HostedZoneId}/{Name}/deactivate` (success 200)
- CLI: `aws route53 deactivate-key-signing-key`
- boto3: `deactivate_key_signing_key` (client `route53`)
- IAM actions: `route53:DeactivateKeySigningKey`

Request (`DeactivateKeySigningKeyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `HostedZoneId` | string | uri | yes | length 0..32 | A unique string used to identify a hosted zone. |
| `Name` | string | uri | yes | length 3..128 | A string used to identify a key-signing key (KSK). |

Response (`DeactivateKeySigningKeyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ChangeInfo` | [ChangeInfo](shapes-1.md#changeinfo) | body |  |  |

Errors: [`ConcurrentModification`](shapes-1.md#concurrentmodification), [`InvalidInput`](shapes-1.md#invalidinput), [`InvalidKeySigningKeyStatus`](shapes-1.md#invalidkeysigningkeystatus), [`InvalidSigningStatus`](shapes-1.md#invalidsigningstatus), [`KeySigningKeyInParentDSRecord`](shapes-1.md#keysigningkeyinparentdsrecord), [`KeySigningKeyInUse`](shapes-1.md#keysigningkeyinuse), [`NoSuchKeySigningKey`](shapes-1.md#nosuchkeysigningkey)

### `DeleteCidrCollection`

- Deletes a CIDR collection in the current Amazon Web Services account. The collection must be empty before it can be deleted.
- HTTP: `DELETE /2013-04-01/cidrcollection/{Id}` (success 200)
- CLI: `aws route53 delete-cidr-collection`
- boto3: `delete_cidr_collection` (client `route53`)
- IAM actions: `route53:DeleteCidrCollection`

Request (`DeleteCidrCollectionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes | pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | The UUID of the collection to delete. |

Response (`DeleteCidrCollectionResponse`):

(no members)

Errors: [`CidrCollectionInUseException`](shapes-1.md#cidrcollectioninuseexception), [`ConcurrentModification`](shapes-1.md#concurrentmodification), [`InvalidInput`](shapes-1.md#invalidinput), [`NoSuchCidrCollectionException`](shapes-1.md#nosuchcidrcollectionexception)

### `DeleteHealthCheck`

- Deletes a health check.<br>Important:<br>Amazon Route 53 does not prevent you from deleting a health check even if the health check is associated with one or more resource record sets. If you delete a health check and you don't update the associated resource record sets, the future status of the health check can't be predicted and may change. This will affect the routing of DNS queries for your DNS failover configuration. For more information, see [Replacing and Deleting Health Checks](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/health-checks-creating-deleting.html#health-checks-deleting.html) in the Amazon Route 53 Developer Guide.<br>If you're using Cloud Map and you configured Cloud Map to create a Route 53 health check when you register an instance, you can't use the Route 53 `DeleteHealthCheck` command to delete the health check. The health check is deleted automatically when you deregister the instance; there can be a delay of several hours before the health check is deleted from Route 53.
- HTTP: `DELETE /2013-04-01/healthcheck/{HealthCheckId}` (success 200)
- CLI: `aws route53 delete-health-check`
- boto3: `delete_health_check` (client `route53`)
- IAM actions: `route53:DeleteHealthCheck`

Request (`DeleteHealthCheckRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `HealthCheckId` | string | uri | yes | length 0..64 | The ID of the health check that you want to delete. |

Response (`DeleteHealthCheckResponse`):

(no members)

Errors: [`HealthCheckInUse`](shapes-1.md#healthcheckinuse), [`InvalidInput`](shapes-1.md#invalidinput), [`NoSuchHealthCheck`](shapes-1.md#nosuchhealthcheck)

### `DeleteHealthCheckSource`

- Deletes a health check source. Before you delete a health check source, delete or update any health checks that reference it. Otherwise, the request fails with `InvalidInput`. The request also fails with `InvalidInput` if the status of the health check source is `CREATE_PENDING` or `CREATE_IN_PROGRESS`. Wait until the status is `CREATE_COMPLETED` or `CREATE_FAILED`, and then try again.<br>Route 53 deletes a health check source asynchronously, and the initial `HealthCheckSourceStatus` is `DELETE_PENDING`. Call `GetHealthCheckSource` to track progress. After the deletion completes, `GetHealthCheckSource` returns `NoSuchHealthCheckSource` and the health check source no longer appears in the results of `ListHealthCheckSources`. If you delete a health check source that is already deleted, the request fails with `NoSuchHealthCheckSource`.<br>To use this operation, you must have the `route53:DeleteHealthCheckSource` permission. You must also have permission to create a service-linked role.
- HTTP: `DELETE /2013-04-01/healthchecksource/{HealthCheckSourceId}` (success 200)
- CLI: `aws route53 delete-health-check-source`
- boto3: `delete_health_check_source` (client `route53`)
- IAM actions: `route53:DeleteHealthCheckSource`

Request (`DeleteHealthCheckSourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `HealthCheckSourceId` | string | uri | yes | length 1..64 | The ID of the health check source that you want to delete. |

Response (`DeleteHealthCheckSourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `HealthCheckSourceId` | string | body | length 1..64 | The ID of the health check source that is being deleted. |
| `HealthCheckSourceStatus` | [HealthCheckSourceStatus](shapes-1.md#healthchecksourcestatus) | body |  | The status of the health check source after Route 53 accepts the delete request. The value is `DELETE_PENDING`, or the current status if deletion of the health check source was already in progress. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`NoSuchHealthCheckSource`](shapes-1.md#nosuchhealthchecksource), [`PriorRequestNotComplete`](shapes-1.md#priorrequestnotcomplete)

### `DeleteHostedZone`

- Deletes a hosted zone.<br>If the hosted zone was created by another service, such as Cloud Map, see [Deleting Public Hosted Zones That Were Created by Another Service](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/DeleteHostedZone.html#delete-public-hosted-zone-created-by-another-service) in the Amazon Route 53 Developer Guide for information about how to delete it. (The process is the same for public and private hosted zones that were created by another service.)<br>If you want to keep your domain registration but you want to stop routing internet traffic to your website or web application, we recommend that you delete resource record sets in the hosted zone instead of deleting the hosted zone.<br>Important:<br>If you delete a hosted zone, you can't undelete it. You must create a new hosted zone and update the name servers for your domain registration, which can require up to 48 hours to take effect. (If you delegated responsibility for a subdomain to a hosted zone and you delete the child hosted zone, you must update the name servers in the parent hosted zone.) In addition, if you delete a hosted zone, someone could hijack the domain and route traffic to their own resources using your domain name.<br>If you want to avoid the monthly charge for the hosted zone, you can transfer DNS service for the domain to a free DNS service. When you transfer DNS service, you have to update the name servers for the domain registration. If the domain is registered with Route 53, see [UpdateDomainNameservers](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_UpdateDomainNameservers.html) for information about how to replace Route 53 name servers with name servers for the new DNS service. If the domain is registered with another registrar, use the method provided by the registrar to update name servers for the domain registration. For more information, perform an internet search on "free DNS service."<br>You can delete a hosted zone only if it contains only the default SOA and NS records and has DNSSEC signing disabled. If the hosted zone contains other records or has DNSSEC enabled, you must delete the records and disable DNSSEC before deletion. Attempting to delete a hosted zone with additional records or DNSSEC enabled returns a `HostedZoneNotEmpty` error. For information about deleting records, see [ChangeResourceRecordSets](https://docs.aws.amazon.com/Route53/latest/APIReference/API_ChangeResourceRecordSets.html).<br>You also can't delete a hosted zone that has resource record set protections. To see the protections in a hosted zone, use `ListResourceRecordSetProtections`. To delete them, use `DeleteResourceRecordSetProtections`.<br>To verify that the hosted zone has been deleted, do one of the following:<br>- Use the `GetHostedZone` action to request information about the hosted zone.<br>- Use the `ListHostedZones` action to get a list of the hosted zones associated with the current Amazon Web Services account.
- HTTP: `DELETE /2013-04-01/hostedzone/{Id}` (success 200)
- CLI: `aws route53 delete-hosted-zone`
- boto3: `delete_hosted_zone` (client `route53`)
- IAM actions: `route53:DeleteHostedZone`

Request (`DeleteHostedZoneRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes | length 0..32 | The ID of the hosted zone you want to delete. |

Response (`DeleteHostedZoneResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ChangeInfo` | [ChangeInfo](shapes-1.md#changeinfo) | body |  | A complex type that contains the ID, the status, and the date and time of a request to delete a hosted zone. |

Errors: [`HostedZoneNotEmpty`](shapes-1.md#hostedzonenotempty), [`InvalidDomainName`](shapes-1.md#invaliddomainname), [`InvalidInput`](shapes-1.md#invalidinput), [`NoSuchHostedZone`](shapes-1.md#nosuchhostedzone), [`PriorRequestNotComplete`](shapes-1.md#priorrequestnotcomplete)

### `DeleteKeySigningKey`

- Deletes a key-signing key (KSK). Before you can delete a KSK, you must deactivate it. The KSK must be deactivated before you can delete it regardless of whether the hosted zone is enabled for DNSSEC signing.<br>You can use [DeactivateKeySigningKey](https://docs.aws.amazon.com/Route53/latest/APIReference/API_DeactivateKeySigningKey.html) to deactivate the key before you delete it.<br>Use [GetDNSSEC](https://docs.aws.amazon.com/Route53/latest/APIReference/API_GetDNSSEC.html) to verify that the KSK is in an `INACTIVE` status.
- HTTP: `DELETE /2013-04-01/keysigningkey/{HostedZoneId}/{Name}` (success 200)
- CLI: `aws route53 delete-key-signing-key`
- boto3: `delete_key_signing_key` (client `route53`)
- IAM actions: `route53:DeleteKeySigningKey`

Request (`DeleteKeySigningKeyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `HostedZoneId` | string | uri | yes | length 0..32 | A unique string used to identify a hosted zone. |
| `Name` | string | uri | yes | length 3..128 | A string used to identify a key-signing key (KSK). |

Response (`DeleteKeySigningKeyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ChangeInfo` | [ChangeInfo](shapes-1.md#changeinfo) | body |  |  |

Errors: [`ConcurrentModification`](shapes-1.md#concurrentmodification), [`InvalidInput`](shapes-1.md#invalidinput), [`InvalidKeySigningKeyStatus`](shapes-1.md#invalidkeysigningkeystatus), [`InvalidKMSArn`](shapes-1.md#invalidkmsarn), [`InvalidSigningStatus`](shapes-1.md#invalidsigningstatus), [`NoSuchKeySigningKey`](shapes-1.md#nosuchkeysigningkey)

### `DeleteQueryLoggingConfig`

- Deletes a configuration for DNS query logging. If you delete a configuration, Amazon Route 53 stops sending query logs to CloudWatch Logs. Route 53 doesn't delete any logs that are already in CloudWatch Logs.<br>For more information about DNS query logs, see [CreateQueryLoggingConfig](https://docs.aws.amazon.com/Route53/latest/APIReference/API_CreateQueryLoggingConfig.html).
- HTTP: `DELETE /2013-04-01/queryloggingconfig/{Id}` (success 200)
- CLI: `aws route53 delete-query-logging-config`
- boto3: `delete_query_logging_config` (client `route53`)
- IAM actions: `route53:DeleteQueryLoggingConfig`

Request (`DeleteQueryLoggingConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes | length 1..36 | The ID of the configuration that you want to delete. |

Response (`DeleteQueryLoggingConfigResponse`):

(no members)

Errors: [`ConcurrentModification`](shapes-1.md#concurrentmodification), [`InvalidInput`](shapes-1.md#invalidinput), [`NoSuchQueryLoggingConfig`](shapes-1.md#nosuchqueryloggingconfig)

### `DeleteResourceRecordSetProtections`

- Deletes one or more resource record set protections from a hosted zone. After a protection is deleted, you can change the resource record sets that have that name and type by using `ChangeResourceRecordSets`.<br>The request is atomic. Route 53 either deletes all of the protections in the request or none of them. If one or more entries fail, for example because no protection exists for the specified name and type, Route 53 returns an `InvalidResourceRecordSetProtectionBatch` error that lists the failing entries and the reason that each one failed.<br>You can specify up to 100 protections in one request.
- HTTP: `POST /2013-04-01/hostedzone/{HostedZoneId}/rrsetprotection/delete` (success 200)
- CLI: `aws route53 delete-resource-record-set-protections`
- boto3: `delete_resource_record_set_protections` (client `route53`)
- IAM actions: `route53:DeleteResourceRecordSetProtections`

Request (`DeleteResourceRecordSetProtectionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `HostedZoneId` | string | uri | yes | length 0..32 | The ID of the hosted zone that contains the protections that you want to delete. |
| `Protections` | list<[ResourceRecordSetProtectionKey](shapes-1.md#resourcerecordsetprotectionkey)> | body | yes | length 1.. | The name and type of each protection to delete. The list must contain at least one entry and can contain up to 100 entries. Each name and type can appear only once in the list. |

Response (`DeleteResourceRecordSetProtectionsResponse`):

(no members)

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`InvalidResourceRecordSetProtectionBatch`](shapes-1.md#invalidresourcerecordsetprotectionbatch), [`NoSuchHostedZone`](shapes-1.md#nosuchhostedzone), [`PriorRequestNotComplete`](shapes-1.md#priorrequestnotcomplete)

### `DeleteReusableDelegationSet`

- Deletes a reusable delegation set.<br>Important:<br>You can delete a reusable delegation set only if it isn't associated with any hosted zones.<br>To verify that the reusable delegation set is not associated with any hosted zones, submit a [GetReusableDelegationSet](https://docs.aws.amazon.com/Route53/latest/APIReference/API_GetReusableDelegationSet.html) request and specify the ID of the reusable delegation set that you want to delete.
- HTTP: `DELETE /2013-04-01/delegationset/{Id}` (success 200)
- CLI: `aws route53 delete-reusable-delegation-set`
- boto3: `delete_reusable_delegation_set` (client `route53`)
- IAM actions: `route53:DeleteReusableDelegationSet`

Request (`DeleteReusableDelegationSetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes | length 0..32 | The ID of the reusable delegation set that you want to delete. |

Response (`DeleteReusableDelegationSetResponse`):

(no members)

Errors: [`DelegationSetInUse`](shapes-1.md#delegationsetinuse), [`DelegationSetNotReusable`](shapes-1.md#delegationsetnotreusable), [`InvalidInput`](shapes-1.md#invalidinput), [`NoSuchDelegationSet`](shapes-1.md#nosuchdelegationset)

### `DeleteTrafficPolicy`

- Deletes a traffic policy.<br>When you delete a traffic policy, Route 53 sets a flag on the policy to indicate that it has been deleted. However, Route 53 never fully deletes the traffic policy. Note the following:<br>- Deleted traffic policies aren't listed if you run [ListTrafficPolicies](https://docs.aws.amazon.com/Route53/latest/APIReference/API_ListTrafficPolicies.html).<br>- There's no way to get a list of deleted policies.<br>- If you retain the ID of the policy, you can get information about the policy, including the traffic policy document, by running [GetTrafficPolicy](https://docs.aws.amazon.com/Route53/latest/APIReference/API_GetTrafficPolicy.html).
- HTTP: `DELETE /2013-04-01/trafficpolicy/{Id}/{Version}` (success 200)
- CLI: `aws route53 delete-traffic-policy`
- boto3: `delete_traffic_policy` (client `route53`)
- IAM actions: `route53:DeleteTrafficPolicy`

Request (`DeleteTrafficPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes | length 1..36 | The ID of the traffic policy that you want to delete. |
| `Version` | integer | uri | yes | range 1..1000 | The version number of the traffic policy that you want to delete. |

Response (`DeleteTrafficPolicyResponse`):

(no members)

Errors: [`ConcurrentModification`](shapes-1.md#concurrentmodification), [`InvalidInput`](shapes-1.md#invalidinput), [`NoSuchTrafficPolicy`](shapes-1.md#nosuchtrafficpolicy), [`TrafficPolicyInUse`](shapes-2.md#trafficpolicyinuse)

### `DeleteTrafficPolicyInstance`

- Deletes a traffic policy instance and all of the resource record sets that Amazon Route 53 created when you created the instance.<br>Note:<br>In the Route 53 console, traffic policy instances are known as policy records.
- HTTP: `DELETE /2013-04-01/trafficpolicyinstance/{Id}` (success 200)
- CLI: `aws route53 delete-traffic-policy-instance`
- boto3: `delete_traffic_policy_instance` (client `route53`)
- IAM actions: `route53:DeleteTrafficPolicyInstance`

Request (`DeleteTrafficPolicyInstanceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes | length 1..36 | The ID of the traffic policy instance that you want to delete.<br>Important:<br>When you delete a traffic policy instance, Amazon Route 53 also deletes all of the resource record sets that were created when you created the traffic policy instance. |

Response (`DeleteTrafficPolicyInstanceResponse`):

(no members)

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`NoSuchTrafficPolicyInstance`](shapes-1.md#nosuchtrafficpolicyinstance), [`PriorRequestNotComplete`](shapes-1.md#priorrequestnotcomplete)

### `DeleteVPCAssociationAuthorization`

- Removes authorization to submit an `AssociateVPCWithHostedZone` request to associate a specified VPC with a hosted zone that was created by a different account. You must use the account that created the hosted zone to submit a `DeleteVPCAssociationAuthorization` request.<br>Important:<br>Sending this request only prevents the Amazon Web Services account that created the VPC from associating the VPC with the Amazon Route 53 hosted zone in the future. If the VPC is already associated with the hosted zone, `DeleteVPCAssociationAuthorization` won't disassociate the VPC from the hosted zone. If you want to delete an existing association, use `DisassociateVPCFromHostedZone`.
- HTTP: `POST /2013-04-01/hostedzone/{HostedZoneId}/deauthorizevpcassociation` (success 200)
- CLI: `aws route53 delete-vpc-association-authorization`
- boto3: `delete_vpc_association_authorization` (client `route53`)
- IAM actions: `route53:DeleteVPCAssociationAuthorization`

Request (`DeleteVPCAssociationAuthorizationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `HostedZoneId` | string | uri | yes | length 0..32 | When removing authorization to associate a VPC that was created by one Amazon Web Services account with a hosted zone that was created with a different Amazon Web Services account, the ID of the hosted zone. |
| `VPC` | [VPC](shapes-2.md#vpc) | body | yes |  | When removing authorization to associate a VPC that was created by one Amazon Web Services account with a hosted zone that was created with a different Amazon Web Services account, a complex type that includes the ID and region of the VPC. |

Response (`DeleteVPCAssociationAuthorizationResponse`):

(no members)

Errors: [`ConcurrentModification`](shapes-1.md#concurrentmodification), [`InvalidInput`](shapes-1.md#invalidinput), [`InvalidVPCId`](shapes-1.md#invalidvpcid), [`NoSuchHostedZone`](shapes-1.md#nosuchhostedzone), [`VPCAssociationAuthorizationNotFound`](shapes-2.md#vpcassociationauthorizationnotfound)

### `DisableHostedZoneDNSSEC`

- Disables DNSSEC signing in a specific hosted zone. This action does not deactivate any key-signing keys (KSKs) that are active in the hosted zone.
- HTTP: `POST /2013-04-01/hostedzone/{HostedZoneId}/disable-dnssec` (success 200)
- CLI: `aws route53 disable-hosted-zone-dnssec`
- boto3: `disable_hosted_zone_dnssec` (client `route53`)
- IAM actions: `route53:DisableHostedZoneDNSSEC`

Request (`DisableHostedZoneDNSSECRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `HostedZoneId` | string | uri | yes | length 0..32 | A unique string used to identify a hosted zone. |

Response (`DisableHostedZoneDNSSECResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ChangeInfo` | [ChangeInfo](shapes-1.md#changeinfo) | body |  |  |

Errors: [`ConcurrentModification`](shapes-1.md#concurrentmodification), [`DNSSECNotFound`](shapes-1.md#dnssecnotfound), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidInput`](shapes-1.md#invalidinput), [`InvalidKeySigningKeyStatus`](shapes-1.md#invalidkeysigningkeystatus), [`InvalidKMSArn`](shapes-1.md#invalidkmsarn), [`KeySigningKeyInParentDSRecord`](shapes-1.md#keysigningkeyinparentdsrecord), [`NoSuchHostedZone`](shapes-1.md#nosuchhostedzone)

### `DisassociateVPCFromHostedZone`

- Disassociates an Amazon Virtual Private Cloud (Amazon VPC) from an Amazon Route 53 private hosted zone. Note the following:<br>- You can't disassociate the last Amazon VPC from a private hosted zone.<br>- You can't convert a private hosted zone into a public hosted zone.<br>- You can submit a `DisassociateVPCFromHostedZone` request using either the account that created the hosted zone or the account that created the Amazon VPC.<br>- Some services, such as Cloud Map and Amazon Elastic File System (Amazon EFS) automatically create hosted zones and associate VPCs with the hosted zones. A service can create a hosted zone using your account or using its own account. You can disassociate a VPC from a hosted zone only if the service created the hosted zone using your account.<br>When you run [DisassociateVPCFromHostedZone](https://docs.aws.amazon.com/Route53/latest/APIReference/API_ListHostedZonesByVPC.html), if the hosted zone has a value for `OwningAccount`, you can use `DisassociateVPCFromHostedZone`. If the hosted zone has a value for `OwningService`, you can't use `DisassociateVPCFromHostedZone`.<br>Note:<br>When revoking access, the hosted zone and the Amazon VPC must belong to the same partition. A partition is a group of Amazon Web Services Regions. Each Amazon Web Services account is scoped to one partition.<br>The following are the supported partitions:<br>- `aws` - Amazon Web Services Regions<br>- `aws-cn` - China Regions<br>- `aws-us-gov` - Amazon Web Services GovCloud (US) Region<br>For more information, see [Access Management](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference.
- HTTP: `POST /2013-04-01/hostedzone/{HostedZoneId}/disassociatevpc` (success 200)
- CLI: `aws route53 disassociate-vpc-from-hosted-zone`
- boto3: `disassociate_vpc_from_hosted_zone` (client `route53`)
- IAM actions: `route53:DisassociateVPCFromHostedZone`

Request (`DisassociateVPCFromHostedZoneRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `HostedZoneId` | string | uri | yes | length 0..32 | The ID of the private hosted zone that you want to disassociate a VPC from. |
| `VPC` | [VPC](shapes-2.md#vpc) | body | yes |  | A complex type that contains information about the VPC that you're disassociating from the specified hosted zone. |
| `Comment` | string | body | no |  | Optional: A comment about the disassociation request. |

Response (`DisassociateVPCFromHostedZoneResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ChangeInfo` | [ChangeInfo](shapes-1.md#changeinfo) | body |  | A complex type that describes the changes made to the specified private hosted zone. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`InvalidVPCId`](shapes-1.md#invalidvpcid), [`LastVPCAssociation`](shapes-1.md#lastvpcassociation), [`NoSuchHostedZone`](shapes-1.md#nosuchhostedzone), [`VPCAssociationNotFound`](shapes-2.md#vpcassociationnotfound)

### `EnableHostedZoneDNSSEC`

- Enables DNSSEC signing in a specific hosted zone.
- HTTP: `POST /2013-04-01/hostedzone/{HostedZoneId}/enable-dnssec` (success 200)
- CLI: `aws route53 enable-hosted-zone-dnssec`
- boto3: `enable_hosted_zone_dnssec` (client `route53`)
- IAM actions: `route53:EnableHostedZoneDNSSEC`

Request (`EnableHostedZoneDNSSECRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `HostedZoneId` | string | uri | yes | length 0..32 | A unique string used to identify a hosted zone. |

Response (`EnableHostedZoneDNSSECResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ChangeInfo` | [ChangeInfo](shapes-1.md#changeinfo) | body |  |  |

Errors: [`ConcurrentModification`](shapes-1.md#concurrentmodification), [`DNSSECNotFound`](shapes-1.md#dnssecnotfound), [`HostedZonePartiallyDelegated`](shapes-1.md#hostedzonepartiallydelegated), [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidInput`](shapes-1.md#invalidinput), [`InvalidKeySigningKeyStatus`](shapes-1.md#invalidkeysigningkeystatus), [`InvalidKMSArn`](shapes-1.md#invalidkmsarn), [`KeySigningKeyWithActiveStatusNotFound`](shapes-1.md#keysigningkeywithactivestatusnotfound), [`NoSuchHostedZone`](shapes-1.md#nosuchhostedzone)

### `GetAccountLimit`

- Gets the specified limit for the current account, for example, the maximum number of health checks that you can create using the account.<br>For the default limit, see [Limits](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/DNSLimitations.html) in the Amazon Route 53 Developer Guide. To request a higher limit, [open a case](https://console.aws.amazon.com/support/home#/case/create?issueType=service-limit-increase&limitType=service-code-route53).<br>Note:<br>You can also view account limits in Amazon Web Services Trusted Advisor. Sign in to the Amazon Web Services Management Console and open the Trusted Advisor console at [https://console.aws.amazon.com/trustedadvisor/](https://console.aws.amazon.com/trustedadvisor). Then choose Service limits in the navigation pane.
- HTTP: `GET /2013-04-01/accountlimit/{Type}` (success 200)
- CLI: `aws route53 get-account-limit`
- boto3: `get_account_limit` (client `route53`)
- IAM actions: `route53:GetAccountLimit`

Request (`GetAccountLimitRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Type` | [AccountLimitType](shapes-1.md#accountlimittype) | uri | yes |  | The limit that you want to get. Valid values include the following:<br>- MAX_HEALTH_CHECKS_BY_OWNER: The maximum number of health checks that you can create using the current account.<br>- MAX_HEALTH_CHECK_SOURCES_BY_OWNER: The maximum number of health check sources that you can create using the current account.<br>- MAX_HOSTED_ZONES_BY_OWNER: The maximum number of hosted zones that you can create using the current account.<br>- MAX_REUSABLE_DELEGATION_SETS_BY_OWNER: The maximum number of reusable delegation sets that you can create using the current account.<br>- MAX_TRAFFIC_POLICIES_BY_OWNER: The maximum number of traffic policies that you can create using the current account.<br>- MAX_TRAFFIC_POLICY_INSTANCES_BY_OWNER: The maximum number of traffic policy instances that you can create using the current account. (Traffic policy instances are referred to as traffic flow policy records in the Amazon Route 53 console.) |

Response (`GetAccountLimitResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Limit` | [AccountLimit](shapes-1.md#accountlimit) | body |  | The current setting for the specified limit. For example, if you specified `MAX_HEALTH_CHECKS_BY_OWNER` for the value of `Type` in the request, the value of `Limit` is the maximum number of health checks that you can create using the current account. |
| `Count` | long | body | range 0..; model default `0` | The current number of entities that you have created of the specified type. For example, if you specified `MAX_HEALTH_CHECKS_BY_OWNER` for the value of `Type` in the request, the value of `Count` is the current number of health checks that you have created using the current account. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput)

### `GetChange`

- Returns the current status of a change batch request. The status is one of the following values:<br>- `PENDING` indicates that the changes in this request have not propagated to all Amazon Route 53 DNS servers managing the hosted zone. This is the initial status of all change batch requests.<br>- `INSYNC` indicates that the changes have propagated to all Route 53 DNS servers managing the hosted zone.
- HTTP: `GET /2013-04-01/change/{Id}` (success 200)
- CLI: `aws route53 get-change`
- boto3: `get_change` (client `route53`)
- IAM actions: `route53:GetChange`

Request (`GetChangeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes | length 1..6500 | The ID of the change batch request. The value that you specify here is the value that `ChangeResourceRecordSets` returned in the `Id` element when you submitted the request. |

Response (`GetChangeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ChangeInfo` | [ChangeInfo](shapes-1.md#changeinfo) | body |  | A complex type that contains information about the specified change batch. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`NoSuchChange`](shapes-1.md#nosuchchange)

### `GetCheckerIpRanges`

- Route 53 does not perform authorization for this API because it retrieves information that is already available to the public.<br>Important:<br>`GetCheckerIpRanges` still works, but we recommend that you download ip-ranges.json, which includes IP address ranges for all Amazon Web Services services. For more information, see [IP Address Ranges of Amazon Route 53 Servers](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/route-53-ip-addresses.html) in the Amazon Route 53 Developer Guide.
- HTTP: `GET /2013-04-01/checkeripranges` (success 200)
- CLI: `aws route53 get-checker-ip-ranges`
- boto3: `get_checker_ip_ranges` (client `route53`)
- IAM actions: `route53:GetCheckerIpRanges`

Request (`GetCheckerIpRangesRequest`):

(no members)

Response (`GetCheckerIpRangesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CheckerIpRanges` | list<string> | body |  | A complex type that contains sorted list of IP ranges in CIDR format for Amazon Route 53 health checkers. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route-53/service/2013-04-01/route-53-2013-04-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_route53.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/route53/2013-04-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/route53/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
