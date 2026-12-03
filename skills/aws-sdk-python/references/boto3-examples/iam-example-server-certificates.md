---
source: https://docs.aws.amazon.com/boto3/latest/guide/iam-example-server-certificates.html
---

# Working with IAM server certificates

## Signature / Usage

This Python example shows you how to carry out basic tasks in managing server certificates for HTTPS connections.

### The scenario

To enable HTTPS connections to your website or application on AWS, you need an SSL/TLS server certificate.
To use a certificate that you obtained from an external provider with your website or application on AWS,
you must upload the certificate to IAM or import it into AWS Certificate Manager.

In this example, python code is used to handle server certificates in IAM. The code uses the
Amazon Web Services (AWS) SDK for Python to manage server certificates using these methods of the
IAM client class:

- `get_paginator('list_server_certificates') <https://docs.aws.amazon.com/boto3/latest/reference/services/iam/client/update_access_key.html>`_.

- `get_server_certificate <https://docs.aws.amazon.com/boto3/latest/reference/services/iam/client/get_server_certificate.html>`_.

- `update_server_certificate <https://docs.aws.amazon.com/boto3/latest/reference/services/iam/client/update_server_certificate.html>`_.

- `delete_server_certificate <https://docs.aws.amazon.com/boto3/latest/reference/services/iam/client/delete_server_certificate.html>`_.

All the example code for the Amazon Web Services (AWS) SDK for Python is available `here on GitHub <https://github.com/awsdocs/aws-doc-sdk-examples/tree/master/python/example_code>`_.

For more information about server certificates, see `Working with Server Certificates <http://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_server-certs.html>`_
in the *IAM User Guide*.

### Prerequisite tasks

To set up and run this example, you must first configure your AWS credentials, as described in :doc:`quickstart`.

### List your server certificates

List the server certificates stored in IAM. If none exist, the action returns an empty list.

The example below shows how to:

- List server certificates using
  `get_paginator('list_server_certificates') <https://docs.aws.amazon.com/boto3/latest/reference/services/iam/client/get_paginator.html>`_.

For more information about paginators see, :doc:`paginators`

#### Example

```python
import boto3

# Create IAM client
iam = boto3.client('iam')

# List server certificates through the pagination interface
paginator = iam.get_paginator('list_server_certificates')
for response in paginator.paginate():
    print(response['ServerCertificateMetadataList'])
```

### Get a server certificate

Get information about the specified server certificate stored in IAM.

The example below shows how to:

- Get a server certificate using
  `get_server_certificate <https://docs.aws.amazon.com/boto3/latest/reference/services/iam/client/get_server_certificate.html>`_.

#### Example

```python
import boto3


# Create IAM client
iam = boto3.client('iam')

# Get the server certificate
response = iam.get_server_certificate(ServerCertificateName='CERTIFICATE_NAME')
print(response['ServerCertificate'])
```

### Update a server certificate

Update the name and/or the path of the specified server certificate stored in IAM.

The example below shows how to:

- Update a server certificate using
  `update_server_certificate <https://docs.aws.amazon.com/boto3/latest/reference/services/iam/client/update_server_certificate.html>`_.

#### Example

```python
import boto3

# Create IAM client
iam = boto3.client('iam')

# Update the name of the server certificate
iam.update_server_certificate(
    ServerCertificateName='CERTIFICATE_NAME',
    NewServerCertificateName='NEW_CERTIFICATE_NAME'
)
```

### Delete a server certificate

Delete the specified server certificate.

The example below shows how to:

- Delete a server certificate using
  `delete_server_certificate <https://docs.aws.amazon.com/boto3/latest/reference/services/iam/client/delete_server_certificate.html>`_.

#### Example

```python
import boto3


# Create IAM client
iam = boto3.client('iam')

# Delete the server certificate
iam.delete_server_certificate(
    ServerCertificateName='CERTIFICATE_NAME'
)
```

## Notes

- Source: https://docs.aws.amazon.com/boto3/latest/guide/iam-example-server-certificates.html (reStructuredText source https://github.com/boto/boto3/blob/1.44.15/docs/source/guide/iam-example-server-certificates.rst, tag 1.44.15; retrieved 2026-12-02)
- `delete_server_certificate` in the example deletes the server certificate; run it only against a certificate you intend to remove.

## Related

- [boto3-examples](./README.md)
- [iam-examples](./iam-examples.md)
- [paginators](../boto3-developer-guide/paginators.md)
