---
source: https://docs.aws.amazon.com/lambda/latest/dg/snapstart-best-practices.html
---

# Maximize Lambda SnapStart performance

## Signature / Usage

### Performance tuning

To maximize the benefits of SnapStart, consider the following code optimization recommendations for your runtime.

> [!NOTE]
> SnapStart works best when used with function invocations at scale. Functions that are invoked infrequently might not experience the same performance improvements.

#### Python

To maximize the benefits of SnapStart, focus on efficient code organization and resource management within your Python functions. As a general guideline, perform heavy computational tasks during the [initialization phase](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtime-environment.html#runtimes-lifecycle-ib). This approach moves time-consuming operations out of the invocation path, improving overall function performance. To implement this strategy effectively, we recommend the following best practices:
- Import dependencies outside of the function handler.
- Create `boto3` instances outside of the handler.
- Initialize static resources or configurations before the handler is invoked.
- Consider using a before-snapshot [runtime hook](https://docs.aws.amazon.com/lambda/latest/dg/snapstart-runtime-hooks-python.html) for resource-intensive tasks such as downloading external files, pre-loading frameworks like Django, or loading machine learning models.

**Example — Optimize Python Event Function for SnapStart**  

```python
# Import all dependencies outside of Lambda handler
from snapshot_restore_py import register_before_snapshot
import boto3
import pandas
import pydantic

# Create S3 and SSM clients outside of Lambda handler
s3_client = boto3.client("s3")

# Register the function to be called before snapshot
@register_before_snapshot
def download_llm_models():
    # Download an object from S3 and save to tmp
    # This files will persist in this snapshot
    with open('/tmp/FILE_NAME', 'wb') as f:
        s3_client.download_fileobj('amzn-s3-demo-bucket', 'OBJECT_NAME', f)
    ...

def lambda_handler(event, context):
    ...
```

### Networking best practices

The state of connections that your Event Function establishes during the initialization phase isn't guaranteed when Lambda resumes your function from a snapshot. In most cases, network connections that an AWS SDK establishes automatically resume. For other connections, we recommend the following best practices.

**Re-establish network connections**  
Always re-establish your network connections when your function resumes from a snapshot. We recommend that you re-establish network connections in the function handler. Alternatively, you can use an after-restore [runtime hook](https://docs.aws.amazon.com/lambda/latest/dg/snapstart-runtime-hooks.html).

**Don't use hostname as a unique execution environment identifier**  
We recommend against using `hostname` to identify your execution environment as a unique node or container in your applications. With SnapStart, a single snapshot is used as the initial state for multiple execution environments. All execution environments return the same `hostname` value for `InetAddress.getLocalHost()` (Java), `socket.gethostname()` (Python), and `Dns.GetHostName()` (.NET). For applications that require a unique execution environment identity or `hostname` value, we recommend that you generate a unique ID in the function handler. Or, use an after-restore [runtime hook](https://docs.aws.amazon.com/lambda/latest/dg/snapstart-runtime-hooks.html) to generate a unique ID, and then use the unique ID as the identifier for the execution environment.

**Avoid binding connections to fixed source ports**  
We recommend that you avoid binding network connections to fixed source ports. Connections are re-established when a function resumes from a snapshot, and network connections that are bound to a fixed source port might fail.

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/snapstart-best-practices.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/snapstart-best-practices.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Dropped languages: Java, .NET (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only). The Java-specific section "Avoid using Java DNS cache" (its Java code block and the `networkaddress.cache.ttl` settings) was also omitted.

## Related

- [README](./README.md)
- [Handling uniqueness with Lambda SnapStart](./snapstart-uniqueness.md)
- [Troubleshooting SnapStart errors for Lambda Event Functions](./snapstart-troubleshooting.md)
