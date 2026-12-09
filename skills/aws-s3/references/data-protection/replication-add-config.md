---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-add-config.html
---

# Replication configuration file elements

## Signature / Usage

Amazon S3 stores a replication configuration as XML. If you're configuring replication programmatically through the Amazon S3 REST API, you specify the various elements of your replication configuration in this XML file. If you're configuring replication through the AWS Command Line Interface (AWS CLI), you specify your replication configuration using JSON format. For JSON examples, see the walkthroughs in [Examples for configuring live replication](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-example-walkthroughs.html).

> [!NOTE]
> The latest version of the replication configuration XML format is V2. XML V2 replication configurations are those that contain the `<Filter>` element for rules, and rules that specify S3 Replication Time Control (S3 RTC).
> To see your replication configuration version, you can use the `GetBucketReplication` API operation. For more information, see [GetBucketReplication](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketReplication.html) in the *Amazon Simple Storage Service API Reference*.
> For backward compatibility, Amazon S3 continues to support the XML V1 replication configuration format. If you've used the XML V1 replication configuration format, see [Backward compatibility considerations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-add-config.html#replication-backward-compat-considerations) for backward compatibility considerations.

In the replication configuration XML file, you must specify an AWS Identity and Access Management (IAM) role and one or more rules, as shown in the following example:

```xml
<ReplicationConfiguration>
    <Role>{{IAM-role-ARN}}</Role>
    <Rule>
        ...
    </Rule>
    <Rule>
         ... 
    </Rule>
     ...
</ReplicationConfiguration>
```

Amazon S3 can't replicate objects without your permission. You grant permissions to Amazon S3 with the IAM role that you specify in the replication configuration. Amazon S3 assumes this IAM role to replicate objects on your behalf. You must grant the required permissions to the IAM role first. For more information about managing permissions, see [Setting up permissions for live replication](https://docs.aws.amazon.com/AmazonS3/latest/userguide/setting-repl-config-perm-overview.html).

An Amazon S3 replication configuration can have up to 1,000 rules per source bucket. This limit is not adjustable.

You add only one rule in a replication configuration in the following scenarios:

- You want to replicate all objects.
- You want to replicate only one subset of objects. You identify the object subset by adding a filter in the rule. In the filter, you specify an object key prefix, tags, or a combination of both to identify the subset of objects that the rule applies to. The filters target objects that match the exact values that you specify.

If you want to replicate different subsets of objects, you add multiple rules in a replication configuration. In each rule, you specify a filter that selects a different subset. For example, you might choose to replicate objects that have either `tax/` or `document/` key prefixes. To do this, you add 2 rules, one that specifies the `tax/` key prefix filter and another that specifies the `document/` key prefix. For more information about object key prefixes, see [Organizing objects using prefixes](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-prefixes.html).

The following sections provide additional information.

### Basic rule configuration

Each rule must include the rule's status and priority. The rule must also indicate whether to replicate delete markers.

- The `<Status>` element indicates whether the rule is enabled or disabled by using the values `Enabled` or `Disabled`. If a rule is disabled, Amazon S3 doesn't perform the actions specified in the rule.
- The `<Priority>` element indicates which rule has precedence whenever 2 or more replication rules conflict. Amazon S3 attempts to replicate objects according to all replication rules. However, if there are 2 or more rules with the same destination bucket, then objects are replicated according to the rule with the highest priority. The higher the number, the higher the priority.
- The `<DeleteMarkerReplication>` element indicates whether to replicate delete markers by using the values `Enabled` or `Disabled`.

In the `<Destination>` element configuration, you must provide the name of the destination bucket or buckets where you want Amazon S3 to replicate objects.

The following example shows the minimum requirements for a V2 rule. For backward compatibility, Amazon S3 continues to support the XML V1 format. For more information, see [Backward compatibility considerations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-add-config.html#replication-backward-compat-considerations).

```
...
    <Rule>
        <ID>Rule-1</ID>
        <Status>{{Enabled-or-Disabled}}</Status>
        <Filter>
            <Prefix></Prefix>   
        </Filter>
        <Priority>{{integer}}</Priority>
        <DeleteMarkerReplication>
           <Status>{{Enabled-or-Disabled}}</Status>
        </DeleteMarkerReplication>
        <Destination>        
           <Bucket>arn:aws:s3:::{{amzn-s3-demo-destination-bucket}}</Bucket> 
        </Destination>    
    </Rule>
    <Rule>
         ...
    </Rule>
     ...
...
```

You can also specify other configuration options. For example, you might choose to use a storage class for object replicas that differs from the class for the source object.

### Optional: Specifying a filter

To choose a subset of objects that the rule applies to, add an optional filter. You can filter by object key prefix, object tags, or a combination of both. If you filter on both a key prefix and object tags, Amazon S3 combines the filters by using a logical `AND` operator. In other words, the rule applies to a subset of objects with both a specific key prefix and specific tags. You can also exclude objects from a rule by prefix or tag. For more information, see [Excluding objects from a rule](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-add-config.html#replication-config-exclude).

**Filter based on object key prefix**
To specify a rule with a filter based on an object key prefix, use the following XML. You can specify only one prefix per rule.

```xml
<Rule>
    ...
    <Filter>
        <Prefix>{{key-prefix}}</Prefix>   
    </Filter>
    ...
</Rule>
...
```

**Filter based on object tags**
To specify a rule with a filter based on object tags, use the following XML. You can specify one or more object tags.

```xml
<Rule>
    ...
    <Filter>
        <And>
            <Tag>
                <Key>{{key1}}</Key>
                <Value>{{value1}}</Value>
            </Tag>
            <Tag>
                <Key>{{key2}}</Key>
                <Value>{{value2}}</Value>
            </Tag>
             ...
        </And>
    </Filter>
    ...
</Rule>
...
```

**Filter with a key prefix and object tags**
To specify a rule filter with a combination of a key prefix and object tags, use the following XML. You wrap these filters in an `<And>` parent element. Amazon S3 performs a logical `AND` operation to combine these filters. In other words, the rule applies to a subset of objects with both a specific key prefix and specific tags.

Adapted (not in the official docs): added the missing closing `</And>` tag.

```xml
<Rule>
    ...
    <Filter>
        <And>
            <Prefix>{{key-prefix}}</Prefix>
            <Tag>
                <Key>{{key1}}</Key>
                <Value>{{value1}}</Value>
            </Tag>
            <Tag>
                <Key>{{key2}}</Key>
                <Value>{{value2}}</Value>
            </Tag>
             ...
        </And>
    </Filter>
    ...
</Rule>
...
```

> [!NOTE]
> If you specify a rule with an empty `<Filter>` element, your rule applies to all objects in your bucket.
> When you're using tag-based replication rules with live replication, new objects must be tagged with the matching replication rule tag in the `PutObject` operation. Otherwise, the objects won't be replicated. If objects are tagged after the `PutObject` operation, those objects also won't be replicated.
> To replicate objects that have been tagged after the `PutObject` operation, you must use S3 Batch Replication. For more information about Batch Replication, see [Replicating existing objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-batch-replication-batch.html).

#### Excluding objects from a rule

With exclusions, a rule can replicate a bucket or prefix except the prefixes or tagged objects that you name, such as `logs/` or objects tagged `environment=test`. To exclude objects, add a `<Not>` element to the rule filter. The rule doesn't replicate an object whose key starts with a prefix in `<Not>`, or that has a tag in `<Not>`.

To exclude one prefix or tag, place it directly inside `<Not>`. To exclude more than one, wrap them in an `<Or>` element. Amazon S3 excludes an object that matches any entry.

The following filter replicates objects under `data/`, except objects under `data/logs/` or `data/tmp/` and objects with the tag `environment=test`.

```xml
<Filter>
    <And>
        <Prefix>{{data/}}</Prefix>
        <Not>
            <Or>
                <Prefix>{{data/logs/}}</Prefix>
                <Prefix>{{data/tmp/}}</Prefix>
                <Tag>
                    <Key>{{environment}}</Key>
                    <Value>{{test}}</Value>
                </Tag>
            </Or>
        </Not>
    </And>
</Filter>
```

Exclusions follow these rules:

- To combine exclusions with an include prefix or tags, `<Not>` goes inside `<And>` with them, as in the previous example.
- `<Not>` contains exactly one `<Prefix>`, `<Tag>`, or `<Or>` element.
- `<Or>` is allowed only inside `<Not>`.
- For a rule with only exclusions, `<Not>` goes directly inside `<Filter>`. The rule applies to all objects in the bucket except the excluded ones.

The following filter replicates all objects in the bucket except objects under `logs/`.

```xml
<Filter>
    <Not>
        <Prefix>{{logs/}}</Prefix>
    </Not>
</Filter>
```

Prefix exclusions match the start of the object key, the same as the include prefix. For example, `data/log` excludes both `data/logs/` and `data/login/`. To exclude a folder, end the prefix with a slash. Tag exclusions match the exact tag key and value when the object is written.

**Exclusions and rule priority**
An excluded object doesn't match the rule that excludes it. Another rule for the same destination that matches the object still replicates it, even if that rule has a lower priority. To keep a prefix or tag out of a destination, add the exclusion to every rule for that destination.

**Other behavior**
Exclusions also affect replication in the following ways:

- An object that no rule replicates has the replication status `NONE` and doesn't generate replication events. For more information, see [Getting replication status information](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-status.html).
- Amazon S3 doesn't replicate delete markers under an excluded prefix. A rule that excludes by tag is a tag-based rule, so it doesn't support delete marker replication. For more information, see [Replicating delete markers between buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/delete-marker-replication.html).
- An exclusion applies to objects that you write after you update the rule. Adding an exclusion doesn't remove replicas that are already in the destination.

### Additional destination configurations

In the destination configuration, you specify the bucket or buckets where you want Amazon S3 to replicate objects. You can set configurations to replicate objects from one source bucket to one or more destination buckets.

```
...
<Destination>        
    <Bucket>arn:aws:s3:::{{amzn-s3-demo-destination-bucket}}</Bucket>
</Destination>
...
```

You can add the following options in the `<Destination>` element.

#### Specify storage class

You can specify the storage class for the object replicas. By default, Amazon S3 uses the storage class of the source object to create object replicas, as in the following example.

```
...
<Destination>
       <Bucket>arn:aws:s3:::{{amzn-s3-demo-destination-bucket}}</Bucket>
       <StorageClass>{{storage-class}}</StorageClass>
</Destination>
...
```

Amazon S3 uses the storage class that you specify in the `StorageClass` element of the destination. If you don't specify one, replicas use the storage class of the source object. Replicas don't use the default storage class of the destination bucket. For more information, see [Setting the default storage class for a bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-default-storage-class.html).

#### Add multiple destination buckets

You can add multiple destination buckets in a single replication configuration, as follows.

Adapted (not in the official docs): added an empty `<Filter></Filter>` to each rule, because a V2 configuration (with `Priority`) requires a `Filter`.

```
...
<Rule>
    <ID>Rule-1</ID>
    <Status>{{Enabled-or-Disabled}}</Status>
    <Priority>{{integer}}</Priority>
    <Filter></Filter>
    <DeleteMarkerReplication>
       <Status>{{Enabled-or-Disabled}}</Status>
    </DeleteMarkerReplication>
    <Destination>        
       <Bucket>arn:aws:s3:::{{amzn-s3-demo-destination-bucket1}}</Bucket> 
    </Destination>    
</Rule>
<Rule>
    <ID>Rule-2</ID>
    <Status>{{Enabled-or-Disabled}}</Status>
    <Priority>{{integer}}</Priority>
    <Filter></Filter>
    <DeleteMarkerReplication>
       <Status>{{Enabled-or-Disabled}}</Status>
    </DeleteMarkerReplication>
    <Destination>        
       <Bucket>arn:aws:s3:::{{amzn-s3-demo-destination-bucket2}}</Bucket> 
    </Destination>    
</Rule>
...
```

#### Specify different parameters for each replication rule with multiple destination buckets

When adding multiple destination buckets in a single replication configuration, you can specify different parameters for each replication rule, as follows.

Adapted (not in the official docs): moved `<Metrics>` and `<ReplicationTime>` inside `<Destination>`, where the replication configuration schema places them; added an empty `<Filter></Filter>` to each rule, because a V2 configuration (with `Priority`) requires a `Filter`.

```
...
<Rule>
    <ID>Rule-1</ID>
    <Status>{{Enabled-or-Disabled}}</Status>
    <Priority>{{integer}}</Priority>
    <Filter></Filter>
    <DeleteMarkerReplication>
       <Status>{{Disabled}}</Status>
    </DeleteMarkerReplication>
    <Destination>        
       <Bucket>arn:aws:s3:::{{amzn-s3-demo-destination-bucket1}}</Bucket> 
       <Metrics>
          <Status>Enabled</Status>
          <EventThreshold>
             <Minutes>15</Minutes> 
          </EventThreshold>
       </Metrics>
    </Destination>    
</Rule>
<Rule>
    <ID>Rule-2</ID>
    <Status>{{Enabled-or-Disabled}}</Status>
    <Priority>{{integer}}</Priority>
    <Filter></Filter>
    <DeleteMarkerReplication>
       <Status>{{Enabled}}</Status>
    </DeleteMarkerReplication>
    <Destination>        
       <Bucket>arn:aws:s3:::{{amzn-s3-demo-destination-bucket2}}</Bucket> 
       <Metrics>
          <Status>Enabled</Status>
          <EventThreshold>
             <Minutes>15</Minutes> 
          </EventThreshold>
       </Metrics>
       <ReplicationTime>
          <Status>Enabled</Status>
          <Time>
             <Minutes>15</Minutes>
          </Time>
       </ReplicationTime>
    </Destination>    
</Rule>
...
```

#### Change replica ownership

When the source and destination buckets aren't owned by the same accounts, you can change the ownership of the replica to the AWS account that owns the destination bucket. To do so, add the `<AccessControlTranslation>` element. This element takes the value `Destination`.

```
...
<Destination>
   <Bucket>arn:aws:s3:::{{amzn-s3-demo-destination-bucket}}</Bucket>
   <Account>{{destination-bucket-owner-account-id}}</Account>
   <AccessControlTranslation>
       <Owner>Destination</Owner>
   </AccessControlTranslation>
</Destination>
...
```

If you don't add the `<AccessControlTranslation>` element to the replication configuration, the replicas are owned by the same AWS account that owns the source object. For more information, see [Changing the replica owner](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-change-owner.html).

#### Enable S3 Replication Time Control

You can enable S3 Replication Time Control (S3 RTC) in your replication configuration. S3 RTC replicates most objects in seconds and 99.99 percent of objects within 15 minutes; the service-level agreement (SLA) commits to 99.9 percent.

Adapted (not in the official docs): the performance figure (99.99 percent) and the SLA commitment (99.9 percent, as stated on the Replication Time Control page) are stated separately.

> [!NOTE]
> Only a value of `<Minutes>15</Minutes>` is accepted for the `<EventThreshold>` and `<Time>` elements.

```
...
<Destination>
  <Bucket>arn:aws:s3:::{{amzn-s3-demo-destination-bucket}}</Bucket>
  <Metrics>
    <Status>Enabled</Status>
    <EventThreshold>
      <Minutes>15</Minutes> 
    </EventThreshold>
  </Metrics>
  <ReplicationTime>
    <Status>Enabled</Status>
    <Time>
      <Minutes>15</Minutes>
    </Time>
  </ReplicationTime>
</Destination>
...
```

For more information, see [Meeting compliance requirements with S3 Replication Time Control](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-time-control.html). For API examples, see [PutBucketReplication](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketReplication.html) in the *Amazon Simple Storage Service API Reference*.

#### Replicate objects created with server-side encryption by using AWS KMS

Your source bucket might contain objects that were created with server-side encryption by using AWS Key Management Service (AWS KMS) keys (SSE-KMS). By default, Amazon S3 doesn't replicate these objects. You can optionally direct Amazon S3 to replicate these objects. To do so, first explicitly opt into this feature by adding the `<SourceSelectionCriteria>` element. Then provide the AWS KMS key (for the AWS Region of the destination bucket) to use for encrypting object replicas. The following example shows how to specify these elements.

```
...
<SourceSelectionCriteria>
  <SseKmsEncryptedObjects>
    <Status>Enabled</Status>
  </SseKmsEncryptedObjects>
</SourceSelectionCriteria>
<Destination>
  <Bucket>arn:aws:s3:::{{amzn-s3-demo-destination-bucket}}</Bucket>
  <EncryptionConfiguration>
    <ReplicaKmsKeyID>{{AWS KMS key ID to use for encrypting object replicas}}</ReplicaKmsKeyID>
  </EncryptionConfiguration>
</Destination>
...
```

For objects encrypted with AWS KMS multi-Region keys, you can add the `<UseSourceMultiRegionKey>` element. Amazon S3 encrypts each replica with the related multi-Region key in the destination Region. With this element, `<ReplicaKmsKeyID>` is optional and applies to objects encrypted with single-Region keys. The rule still requires the `<SourceSelectionCriteria>` element shown in the previous example.

```
<Destination>
  <Bucket>arn:aws:s3:::{{amzn-s3-demo-destination-bucket}}</Bucket>
  <EncryptionConfiguration>
    <UseSourceMultiRegionKey>
      <Status>Enabled</Status>
    </UseSourceMultiRegionKey>
    <ReplicaKmsKeyID>{{Optional: AWS KMS key ID for objects encrypted with single-Region keys}}</ReplicaKmsKeyID>
  </EncryptionConfiguration>
</Destination>
```

For more information, see [Replicating encrypted objects (SSE-S3, SSE-KMS, DSSE-KMS, SSE-C)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-config-for-kms-objects.html).

### Example replication configurations

To get started, you can add the following example replication configurations to your bucket, as appropriate.

> [!IMPORTANT]
> To add a replication configuration to a bucket, you must have the `iam:PassRole` permission. This permission allows you to pass the IAM role that grants Amazon S3 replication permissions. You specify the IAM role by providing the Amazon Resource Name (ARN) that is used in the `<Role>` element in the replication configuration XML. For more information, see [Granting a User Permissions to Pass a Role to an AWS service](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_passrole.html) in the *IAM User Guide*.

**Example 1: Replication configuration with one rule**
The following basic replication configuration specifies one rule. The rule specifies an IAM role that Amazon S3 can assume and a single destination bucket for object replicas. The `<Status>` element value of `Enabled` indicates that the rule is in effect.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<ReplicationConfiguration xmlns="http://s3.amazonaws.com/doc/2006-03-01/">
  <Role>arn:aws:iam::{{account-id}}:role/{{role-name}}</Role>
  <Rule>
    <Status>Enabled</Status>

    <Destination>
      <Bucket>arn:aws:s3:::{{amzn-s3-demo-destination-bucket}}</Bucket>
    </Destination>
  </Rule>
</ReplicationConfiguration>
```
To choose a subset of objects to replicate, you can add a filter. In the following configuration, the filter specifies an object key prefix. This rule applies to objects that have the prefix `{{Tax/}}` in their key names.

Adapted (not in the official docs): replaced the placeholder `string` in `<DeleteMarkerReplication><Status>` with `Enabled` (valid values are `Enabled` and `Disabled`).

```xml
<?xml version="1.0" encoding="UTF-8"?>
<ReplicationConfiguration xmlns="http://s3.amazonaws.com/doc/2006-03-01/">
  <Role>arn:aws:iam::{{account-id}}:role/{{role-name}}</Role>
  <Rule>
    <Status>Enabled</Status>
    <Priority>1</Priority>
    <DeleteMarkerReplication>
       <Status>Enabled</Status>
    </DeleteMarkerReplication>

    <Filter>
       <Prefix>{{Tax/}}</Prefix>
    </Filter>

    <Destination>
       <Bucket>arn:aws:s3:::{{amzn-s3-demo-destination-bucket}}</Bucket>
    </Destination>

  </Rule>
</ReplicationConfiguration>
```
If you specify the `<Filter>` element, you must also include the `<Priority>` and `<DeleteMarkerReplication>` elements. In this example, the value that you set for the `<Priority>` element is irrelevant because there is only one rule.
In the following configuration, the filter specifies 1 prefix and 2 tags. The rule applies to the subset of objects that have the specified key prefix and tags. Specifically, it applies to objects that have the `{{Tax/}}` prefix in their key names and the 2 specified object tags. In this example, the value that you set for the `<Priority>` element is irrelevant because there is only one rule.

Adapted (not in the official docs): replaced the `string` placeholder in `<DeleteMarkerReplication><Status>` with `Disabled` (the tag-filtered rule replicates no delete markers; use `Enabled` or `Disabled`), and removed the extra `<Tag>` nesting so each `<Tag>` holds `<Key>` and `<Value>` directly.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<ReplicationConfiguration xmlns="http://s3.amazonaws.com/doc/2006-03-01/">
  <Role>arn:aws:iam::{{account-id}}:role/{{role-name}}</Role>
  <Rule>
    <Status>Enabled</Status>
    <Priority>1</Priority>
    <DeleteMarkerReplication>
       <Status>Disabled</Status>
    </DeleteMarkerReplication>

    <Filter>
        <And>
          <Prefix>{{Tax/}}</Prefix>
          <Tag>
             <Key>{{tagA}}</Key>
             <Value>{{valueA}}</Value>
          </Tag>
          <Tag>
             <Key>{{tagB}}</Key>
             <Value>{{valueB}}</Value>
          </Tag>
       </And>

    </Filter>

    <Destination>
        <Bucket>arn:aws:s3:::{{amzn-s3-demo-destination-bucket}}</Bucket>
    </Destination>

  </Rule>
</ReplicationConfiguration>
```
You can specify a storage class for the object replicas as follows:

```xml
<?xml version="1.0" encoding="UTF-8"?>

<ReplicationConfiguration xmlns="http://s3.amazonaws.com/doc/2006-03-01/">
  <Role>arn:aws:iam::{{account-id}}:role/{{role-name}}</Role>
  <Rule>
    <Status>Enabled</Status>
    <Destination>
       <Bucket>arn:aws:s3:::{{amzn-s3-demo-destination-bucket}}</Bucket>
       <StorageClass>{{storage-class}}</StorageClass>
    </Destination>
  </Rule>
</ReplicationConfiguration>
```
You can specify any storage class that Amazon S3 supports, except `FSX_OPENZFS`.

**Example 2: Replication configuration with 2 rules**

**Example**
In the following replication configuration, the rules specify the following:

- Each rule filters on a different key prefix so that each rule applies to a distinct subset of objects. In this example, Amazon S3 replicates objects with the key names {{`Tax/doc1.pdf`}} and {{`Project/project1.txt`}}, but it doesn't replicate objects with the key name {{`PersonalDoc/documentA`}}.
- Although both rules specify a value for the `<Priority>` element, the rule priority is irrelevant because the rules apply to 2 distinct sets of objects. The next example shows what happens when rule priority is applied.
- The second rule specifies the S3 Standard-IA storage class for object replicas. Amazon S3 uses the specified storage class for those object replicas.

Adapted (not in the official docs): replaced the `string` placeholder in `<DeleteMarkerReplication><Status>` with `Enabled` and removed the duplicate `<Status>` element in each rule.

```xml
<?xml version="1.0" encoding="UTF-8"?>

<ReplicationConfiguration xmlns="http://s3.amazonaws.com/doc/2006-03-01/">
  <Role>arn:aws:iam::{{account-id}}:role/{{role-name}}</Role>
  <Rule>
    <Status>Enabled</Status>
    <Priority>1</Priority>
    <DeleteMarkerReplication>
       <Status>Enabled</Status>
    </DeleteMarkerReplication>
    <Filter>
        <Prefix>{{Tax}}</Prefix>
    </Filter>
    <Destination>
      <Bucket>arn:aws:s3:::{{amzn-s3-demo-destination-bucket}}</Bucket>
    </Destination>
     ...
  </Rule>
 <Rule>
    <Status>Enabled</Status>
    <Priority>2</Priority>
    <DeleteMarkerReplication>
       <Status>Enabled</Status>
    </DeleteMarkerReplication>
    <Filter>
        <Prefix>{{Project}}</Prefix>
    </Filter>
    <Destination>
      <Bucket>arn:aws:s3:::{{amzn-s3-demo-destination-bucket}}</Bucket>
     <StorageClass>{{STANDARD_IA}}</StorageClass>
    </Destination>
     ...
  </Rule>


</ReplicationConfiguration>
```

**Example 3: Replication configuration with 2 rules with overlapping prefixes**
In this configuration, the 2 rules specify filters with overlapping key prefixes, {{`star`}} and {{`starship`}}. Both rules apply to objects with the key name {{`starship-x`}}. In this case, Amazon S3 uses the rule priority to determine which rule to apply. The higher the number, the higher the priority.

Adapted (not in the official docs): replaced the `string` placeholder in `<DeleteMarkerReplication><Status>` with `Enabled`.

```xml
<ReplicationConfiguration>

  <Role>arn:aws:iam::{{account-id}}:role/{{role-name}}</Role>

  <Rule>
    <Status>Enabled</Status>
    <Priority>1</Priority>
    <DeleteMarkerReplication>
       <Status>Enabled</Status>
    </DeleteMarkerReplication>
    <Filter>
        <Prefix>{{star}}</Prefix>
    </Filter>
    <Destination>
      <Bucket>arn:aws:s3:::{{amzn-s3-demo-destination-bucket}}</Bucket>
    </Destination>
  </Rule>
  <Rule>
    <Status>Enabled</Status>
    <Priority>2</Priority>
    <DeleteMarkerReplication>
       <Status>Enabled</Status>
    </DeleteMarkerReplication>
    <Filter>
        <Prefix>{{starship}}</Prefix>
    </Filter>    
    <Destination>
      <Bucket>arn:aws:s3:::{{amzn-s3-demo-destination-bucket}}</Bucket>
    </Destination>
  </Rule>
</ReplicationConfiguration>
```

**Example 4: Example walkthroughs**
For example walkthroughs, see [Examples for configuring live replication](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-example-walkthroughs.html).

For more information about the XML structure of replication configuration, see [PutBucketReplication](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTBucketPUTreplication.html) in the *Amazon Simple Storage Service API Reference*.

### Backward compatibility considerations

The latest version of the replication configuration XML format is V2. XML V2 replication configurations are those that contain the `<Filter>` element for rules, and rules that specify S3 Replication Time Control (S3 RTC).

To see your replication configuration version, you can use the `GetBucketReplication` API operation. For more information, see [GetBucketReplication](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketReplication.html) in the *Amazon Simple Storage Service API Reference*.

For backward compatibility, Amazon S3 continues to support the XML V1 replication configuration format. If you've used the XML V1 replication configuration format, consider the following issues that affect backward compatibility:

- The replication configuration XML V2 format includes the `<Filter>` element for rules. With the `<Filter>` element, you can specify object filters based on the object key prefix, tags, or both to scope the objects that the rule applies to. The replication configuration XML V1 format supports filtering based only on the key prefix. In that case, you add the `<Prefix>` element directly as a child element of the `<Rule>` element, as in the following example:

  ```xml
  <?xml version="1.0" encoding="UTF-8"?>
  <ReplicationConfiguration xmlns="http://s3.amazonaws.com/doc/2006-03-01/">
    <Role>arn:aws:iam::{{account-id}}:role/{{role-name}}</Role>
    <Rule>
      <Status>Enabled</Status>
      <Prefix>{{key-prefix}}</Prefix>
      <Destination>
         <Bucket>arn:aws:s3:::{{amzn-s3-demo-destination-bucket}}</Bucket>
      </Destination>
  
    </Rule>
  </ReplicationConfiguration>
  ```
- When you delete an object from your source bucket without specifying an object version ID, Amazon S3 adds a delete marker. If you use the replication configuration XML V1 format, Amazon S3 replicates only delete markers that result from user actions. In other words, Amazon S3 replicates the delete marker only if a user deletes an object. If an expired object is removed by Amazon S3 (as part of a lifecycle action), Amazon S3 doesn't replicate the delete marker.

  In the replication configuration XML V2 format, you can enable delete marker replication for non-tag-based rules. For more information, see [Replicating delete markers between buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/delete-marker-replication.html).

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-add-config.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-add-config.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Adapted from the official docs: the XML examples fix the missing `</And>`, the `Metrics` / `ReplicationTime` placement (inside `Destination`), the doubled `Tag` nesting, the duplicate `Status` elements and the `string` placeholder for `DeleteMarkerReplication` `Status`.
- Corrected from the official docs: the source says "any storage class that Amazon S3 supports"; the S3 API model (`Destination.StorageClass`, https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3/service/2006-03-01/s3-2006-03-01.json, api-models-aws commit `5f67801`, 2026-11-30) states "`FSX_OPENZFS` is not an accepted value when replicating objects", so the sentence reads "any storage class that Amazon S3 supports, except `FSX_OPENZFS`".
- Corrected from the official docs: the source says "minutes (backed by a service-level agreement)."; the comparison table of https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication.html (retrieved 2026-12-02) states "Backed by SLA to replicate 99.9 percent of objects within 15 minutes", so the sentence reads "minutes; the service-level agreement (SLA) commits to 99.9 percent."
- Omitted: the source's **Topics** list, which links to the headings of this page by in-page anchors; the headings are kept as they are.

## Related

- [data-protection](./README.md)
- [Examples for configuring live replication](./replication-example-walkthroughs.md)
- [Setting up permissions for live replication](./setting-repl-config-perm-overview.md)
- [Replicating existing objects with Batch Replication](./s3-batch-replication-batch.md)
- [Replicating delete markers between buckets](./delete-marker-replication.md)
