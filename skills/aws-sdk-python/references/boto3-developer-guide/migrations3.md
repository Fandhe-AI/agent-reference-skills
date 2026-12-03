---
source: https://docs.aws.amazon.com/boto3/latest/guide/migrations3.html
---

# Amazon S3

## Signature / Usage

Boto 2.x contains a number of customizations to make working with Amazon S3 buckets and keys easy. Boto3 exposes these same objects through its resources interface in a unified and consistent way.

### Creating the connection
Boto3 has both low-level clients and higher-level resources. For Amazon S3, the higher-level resources are the most similar to Boto 2.x's ``s3`` module:

```
# Boto 2.x
import boto
s3_connection = boto.connect_s3()

# Boto3
import boto3
s3 = boto3.resource('s3')
```

### Creating a bucket
Creating a bucket in Boto 2 and Boto3 is very similar, except that in Boto3 all action parameters must be passed via keyword arguments and a bucket configuration must be specified manually:

```
# Boto 2.x
s3_connection.create_bucket('amzn-s3-demo-bucket')
s3_connection.create_bucket('amzn-s3-demo-bucket', location=Location.USWest)

# Boto3
s3.create_bucket(Bucket='amzn-s3-demo-bucket')
s3.create_bucket(Bucket='amzn-s3-demo-bucket', CreateBucketConfiguration={
    'LocationConstraint': 'us-west-1'})
```

### Storing data
Storing data from a file, stream, or string is easy:

Adapted (not in the official docs): the Boto 2 example uses `Key(bucket, name)` and `set_contents_from_filename` for a path string.

```
# Boto 2.x
from boto.s3.key import Key
key = Key(bucket, 'hello.txt')
key.set_contents_from_filename('/tmp/hello.txt')

# Boto3
s3.Object('amzn-s3-demo-bucket', 'hello.txt').put(Body=open('/tmp/hello.txt', 'rb'))
```

### Accessing a bucket
Getting a bucket is easy with Boto3's resources, however these do not automatically validate whether a bucket exists:

Adapted (not in the official docs): errors other than `404` are re-raised instead of being treated as "bucket exists".

```
# Boto 2.x
bucket = s3_connection.get_bucket('amzn-s3-demo-bucket', validate=False)
exists = s3_connection.lookup('amzn-s3-demo-bucket')

# Boto3
import botocore
bucket = s3.Bucket('amzn-s3-demo-bucket')
exists = True
try:
    s3.meta.client.head_bucket(Bucket='amzn-s3-demo-bucket')
except botocore.exceptions.ClientError as e:
    # If a client error is thrown, then check that it was a 404 error.
    # If it was a 404 error, then the bucket does not exist.
    error_code = e.response['Error']['Code']
    if error_code == '404':
        exists = False
    else:
        raise
```

### Deleting a bucket
All of the keys in a bucket must be deleted before the bucket itself can be deleted:

```
# Boto 2.x
for key in bucket:
    key.delete()
bucket.delete()

# Boto3
for key in bucket.objects.all():
    key.delete()
bucket.delete()
```

### Iteration of buckets and keys
Bucket and key objects are no longer iterable, but now provide collection attributes which can be iterated:

```
# Boto 2.x
for bucket in s3_connection:
    for key in bucket:
        print(key.name)

# Boto3
for bucket in s3.buckets.all():
    for key in bucket.objects.all():
        print(key.key)
```

### Access controls
Getting and setting canned access control values in Boto3 operates on an ``ACL`` resource object:

```
# Boto 2.x
bucket.set_acl('public-read')
key.set_acl('public-read')

# Boto3
bucket.Acl().put(ACL='public-read')
obj.Acl().put(ACL='public-read')
```

It's also possible to retrieve the policy grant information:

Adapted (not in the official docs): the Boto3 loop reads `DisplayName`, `URI` or `ID` with `.get`, because Group grantees (such as the `public-read` grant) have no `DisplayName`.

```
# Boto 2.x
acp = bucket.get_acl()
for grant in acp.acl.grants:
    print(grant.display_name, grant.permission)

# Boto3
acl = bucket.Acl()
for grant in acl.grants:
    grantee = grant['Grantee']
    print(grantee.get('DisplayName') or grantee.get('URI') or grantee.get('ID'), grant['Permission'])
```

Boto3 lacks the grant shortcut methods present in Boto 2.x, but it is still fairly simple to add grantees:

Adapted (not in the official docs): `bucket.Acl().put(...)` instead of `bucket.Acl.put(...)`.

```
# Boto 2.x
bucket.add_email_grant('READ', 'user@domain.tld')

# Boto3
bucket.Acl().put(GrantRead='emailAddress=user@domain.tld')
```

### Key metadata
It's possible to set arbitrary metadata on keys:

Adapted (not in the official docs): the Boto3 example updates metadata with `copy_from` and `MetadataDirective='REPLACE'`, because `Object.put` without `Body` replaces the object contents with an empty body.

```
# Boto 2.x
key.set_metadata('meta1', 'This is my metadata value')
print(key.get_metadata('meta1'))

# Boto3
key = s3.Object('amzn-s3-demo-bucket', 'hello.txt')
key.copy_from(
    CopySource={'Bucket': 'amzn-s3-demo-bucket', 'Key': 'hello.txt'},
    Metadata={'meta1': 'This is my metadata value'},
    MetadataDirective='REPLACE')
print(key.metadata['meta1'])
```

### Managing CORS configurations
Allows you to manage the cross-origin resource sharing configuration for S3 buckets:

```
# Boto 2.x
cors = bucket.get_cors()

config = CORSConfiguration()
config.add_rule('GET', '*')
bucket.set_cors(config)

bucket.delete_cors()

# Boto3
cors = bucket.Cors()

config = {
    'CORSRules': [
        {
            'AllowedMethods': ['GET'],
            'AllowedOrigins': ['*']
        }
    ]
}
cors.put(CORSConfiguration=config)

cors.delete()
```

## Notes

- Source: https://docs.aws.amazon.com/boto3/latest/guide/migrations3.html (reStructuredText source https://github.com/boto/boto3/blob/1.44.15/docs/source/guide/migrations3.rst, tag 1.44.15; retrieved 2026-12-02)
- `bucket.delete()`, `key.delete()`, `delete_cors()` and `cors.delete()` in the examples delete the bucket, object or CORS configuration; run them only against resources you intend to remove.
- The `public-read` ACL examples make an object publicly readable on purpose; restrict the ACL in real use.
- S3 here is Amazon S3; Cloudflare R2 is covered by cloudflare-storage, Google Cloud Storage by gcp-storage, Supabase Storage by supabase.
- Adapted from the official docs: the grant listing uses `.get` on `Grantee` because Group grantees are identified by `URI` and have no `DisplayName`; Boto 2 `Key(bucket, name)` and `set_contents_from_filename` (the original passed a path string to `set_contents_from_file`); `bucket.Acl().put(...)` (the original called `Acl.put` on the attribute without instantiating it); metadata is updated with `copy_from(..., MetadataDirective='REPLACE')` because `Object.put` without `Body` overwrites the object with an empty body; the `head_bucket` check treats only `404` as "does not exist" and re-raises other errors (for example `403`).
- Caution: the email-grant examples (`add_email_grant`, `GrantRead='emailAddress=...'`) are kept as a historical migration example; the Amazon S3 API Reference (https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObjectAcl.html, retrieved 2026-12-03) says "As of October 1, 2025, Amazon S3 has discontinued support for Email Grantee Access Control Lists (ACLs)" and that such a request "will receive an `HTTP 405` (Method Not Allowed) error". Specify the grantee by canonical user ID instead (for example, `GrantRead='id=<canonical-user-id>'`; see "Finding an AWS account canonical user ID" in https://docs.aws.amazon.com/AmazonS3/latest/userguide/acl-overview.html, retrieved 2026-12-03).

## Related

- [boto3-developer-guide](./README.md)
- [migration](./migration.md)
