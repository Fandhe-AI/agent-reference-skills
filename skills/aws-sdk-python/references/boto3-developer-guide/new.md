---
source: https://docs.aws.amazon.com/boto3/latest/guide/new.html
---

# What's new

## Signature / Usage

Boto3 is a ground-up rewrite of Boto. It uses a data-driven approach to
generate classes at runtime from JSON description files that are shared
between SDKs in various languages. This includes descriptions for a
high level, object oriented interface similar to those available in
previous versions of Boto.

Because Boto3 is generated from these shared JSON files, we get
fast updates to the latest services and features and a consistent
API across services. Community contributions to JSON description
files in other SDKs also benefit Boto3, just as contributions to
Boto3 benefit the other SDKs.

### Major features
Boto3 consists of the following major features:

- **Resources**: a high level, object oriented interface
- **Collections**: a tool to iterate and manipulate groups of resources
- **Clients**: low level service connections
- **Paginators**: automatic paging of responses
- **Waiters**: a way to block until a certain state has been reached

Along with these major features, Boto3 also provides *sessions* and
per-session *credentials* & *configuration*, as well as basic
components like *authentication*, *parameter* & *response* handling,
an *event system* for customizations and logic to *retry* failed
requests.

#### Botocore
Boto3 is built atop of a library called
`Botocore <https://pypi.python.org/pypi/botocore>`_, which is shared by the
`AWS CLI <http://aws.amazon.com/cli/>`_. Botocore provides the low level
clients, session, and credential & configuration data. Boto3 builds on top
of Botocore by providing its own session, resources and collections.

Snippet taken from https://docs.aws.amazon.com/boto3/latest/guide/clients.html

```python
import boto3

# Create a low-level client with the service name
sqs = boto3.client('sqs')
```

## Notes

- Source: https://docs.aws.amazon.com/boto3/latest/guide/new.html (reStructuredText source https://github.com/boto/boto3/blob/1.44.15/docs/source/guide/new.rst, tag 1.44.15; retrieved 2026-12-02)
- Snippet taken from https://docs.aws.amazon.com/boto3/latest/guide/clients.html (retrieved 2026-12-02): creating a client, one of the major features listed on this page.
<!-- markdownlint-disable-file MD049 -->

## Related

- [boto3-developer-guide](./README.md)
- [quickstart](./quickstart.md)
